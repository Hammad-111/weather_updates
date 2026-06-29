# Weather Project

A small Python program that gets weather data from the Open-Meteo API,
shows some stats, saves it to a CSV file, and draws graphs.

## What it does

- Fetches hourly weather data (temperature, wind speed, soil temperature)
- Prints simple stats (max, min, average + dates)
- Saves the data into `weather_data.csv`
- Shows 3 graphs:
  - Temperature vs Time
  - Wind Speed vs Time
  - Soil Temperature vs Time

## Setup

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to run

```bash
python main.py --start-date 2026-06-20 --end-date 2026-06-29 --latitude 31.5 --longitude 74.3
```

### Arguments

- `--start-date` : start date (YYYY-MM-DD)
- `--end-date`   : end date (YYYY-MM-DD)
- `--latitude`   : location latitude
- `--longitude`  : location longitude

## Files

- `main.py` - runs everything
- `arg_parser.py` - reads command line arguments
- `weather_api.py` - gets data from the API
- `statistics.py` - calculates the stats
- `csv_export.py` - saves data to CSV
- `graph.py` - draws the graphs
