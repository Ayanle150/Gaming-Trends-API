# Game Explorer
# Made by: Ayanle Mohamed
# Date: 2025-08-16
# Game data from RAWG API (https://rawg.io/apidocs)
# Uses requests, pandas, duckdb, seaborn, matplotlib
 
import requests
import pandas as pd
import duckdb
import seaborn as sns
import matplotlib.pyplot as plt
 
# Step 1: Get game data from RAWG API
api_key = "your_api_key_here"  # You can get one free from rawg.io
url = "https://api.rawg.io/api/games"
params = {
    "key": api_key,
    "page_size": 40
}
 
response = requests.get(url, params=params)
data = response.json()
 
# Step 2: Make a DataFrame from the results
games = pd.DataFrame(data["results"])

# Ensure the 'name' column exists and is used
if "name" not in games.columns:
    print("Game name not found in API response.")
    exit(1)
 
# Step 3: Clean up the data a bit
games["released"] = pd.to_datetime(games["released"], errors="coerce")
games["year"] = games["released"].dt.year
games["rating"] = games["rating"].fillna(0)
 
# Platforms and genres are lists of dicts; extract names
games["platforms"] = games["platforms"].apply(
    lambda x: [p["platform"]["name"] for p in x] if isinstance(x, list) else []
)
games["genres"] = games["genres"].apply(
    lambda x: [g["name"] for g in x] if isinstance(x, list) else []
)
 
# Step 4: Use DuckDB for SQL queries
con = duckdb.connect()
con.register("games", games)
 
# Top 5 highest-rated games
top_games = con.execute("""
SELECT name, rating, released
FROM games
ORDER BY rating DESC
LIMIT 5;
""").fetchdf()
 
print("\nTop 5 games by rating:")
for idx, row in top_games.iterrows():
    print(f"{idx+1}. {row['name']} (Rating: {row['rating']}, Released: {row['released'].date() if pd.notnull(row['released']) else 'N/A'})")

# Chart: Top 5 games by rating
plt.figure(figsize=(10, 6))
barplot = sns.barplot(data=top_games, x="name", y="rating", palette="viridis")
plt.title("Top 5 Highest-Rated Games", fontsize=16, weight="bold")
plt.xlabel("Game Name", fontsize=12)
plt.ylabel("Rating", fontsize=12)
plt.xticks(rotation=30, ha="right")

# Add value labels on top of each bar
for index, row in top_games.iterrows():
    barplot.text(index, row["rating"] + 0.05, f"{row['rating']:.2f}", color='black', ha="center", fontsize=9)

plt.tight_layout()
plt.show()
 
# Step 5: Count games per year
yearly = con.execute("""
SELECT year, COUNT(*) AS count
FROM games
WHERE year IS NOT NULL
GROUP BY year
ORDER BY year;
""").fetchdf()

# Top-rated game for each year
top_by_year = con.execute("""
SELECT year, name, rating
FROM (
    SELECT year, name, rating,
           ROW_NUMBER() OVER (PARTITION BY year ORDER BY rating DESC) as rn
    FROM games
    WHERE year IS NOT NULL
)
WHERE rn = 1
ORDER BY year;
""").fetchdf()

print("\nTop-rated game by year:")
for idx, row in top_by_year.iterrows():
    print(f"{row['year']}: {row['name']} (Rating: {row['rating']})")

# Chart: Top-rated game by year
plt.figure(figsize=(14, 7))
barplot = sns.barplot(data=top_by_year, x="year", y="rating", color="skyblue")

# Add game names as labels on top of each bar
for index, row in top_by_year.iterrows():
    barplot.text(index, row["rating"] + 0.05, row["name"], color='black', ha="center", fontsize=8, rotation=90)

plt.title("Top-Rated Game by Year", fontsize=16, weight="bold")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Rating", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
 
# Step 6: Make a chart
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 6))
barplot = sns.barplot(data=yearly, x="year", y="count", palette="viridis")
 
# Add value labels on top of each bar
for index, row in yearly.iterrows():
    barplot.text(row.name, row["count"] + 0.5, str(row["count"]), color='black', ha="center", fontsize=9)
 
plt.title("Popular Games Released Per Year", fontsize=16, weight="bold")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Games", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()