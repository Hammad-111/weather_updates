import argparse


class ArgParser:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="Weather Data Analyzer")
        self.parser.add_argument("--start-date", required=True, help="Start date YYYY-MM-DD")
        self.parser.add_argument("--end-date", required=True, help="End date YYYY-MM-DD")
        self.parser.add_argument("--latitude", type=float, required=True, help="Latitude")
        self.parser.add_argument("--longitude", type=float, required=True, help="Longitude")

    def get_arguments(self):
        return self.parser.parse_args()
