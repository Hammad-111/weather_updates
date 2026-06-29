import csv


class CSVExport:
    def __init__(self, filename="weather_data.csv"):
        self.filename = filename

    def save(self, time, temp, wind, soil):
        with open(self.filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "temperature", "wind_speed", "soil_temperature"])
            for row in zip(time, temp, wind, soil):
                writer.writerow(row)

        print(f"CSV saved: {self.filename}")
