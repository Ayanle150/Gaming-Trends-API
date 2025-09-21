# Game Explorer with RAWG API

This project fetches and analyzes video game data from the RAWG API, then visualizes trends using Python.

## Features

- Retrieves game data from the RAWG API
- Cleans and processes data with pandas
- Runs SQL queries using DuckDB
- Visualizes game release trends with seaborn and matplotlib

## Setup

1. Clone the repository  
2. Create a virtual environment  
   python3 -m venv .venv  
   source .venv/bin/activate  
3. Install dependencies  
   pip install -r requirements.txt  
4. Get a RAWG API key  
   - Sign up at https://rawg.io/apidocs and obtain your free API key.
   - Replace "your_api_key_here" in gaming_trends_rawg.py with your actual key.

## Usage

python gaming_trends_rawg.py

## Output

- Prints the top 5 highest-rated games
- Shows a bar chart of games released per year

## License

MIT