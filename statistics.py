class WeatherStatistics:
    def __init__(self, data):
        hourly = data["hourly"]
        self.time = hourly["time"]
        self.temp = hourly["temperature_2m"]
        self.wind = hourly["wind_speed_10m"]
        self.soil = hourly["soil_temperature_0_to_7cm"]

    def temp_stats(self):
        high = max(self.temp)
        low = min(self.temp)
        avg = round(sum(self.temp) / len(self.temp), 2)
        return {
            "max_temperature": high,
            "min_temperature": low,
            "average_temperature": avg,
            "max_temperature_date": self.time[self.temp.index(high)],
            "min_temperature_date": self.time[self.temp.index(low)],
        }

    def wind_stats(self):
        high = max(self.wind)
        low = min(self.wind)
        avg = round(sum(self.wind) / len(self.wind), 2)
        return {
            "max_wind_speed": high,
            "min_wind_speed": low,
            "average_wind_speed": avg,
            "max_wind_date": self.time[self.wind.index(high)],
            "min_wind_date": self.time[self.wind.index(low)],
        }

    def soil_stats(self):
        high = max(self.soil)
        low = min(self.soil)
        avg = round(sum(self.soil) / len(self.soil), 2)
        return {
            "max_soil_temperature": high,
            "min_soil_temperature": low,
            "average_soil_temperature": avg,
            "max_date": self.time[self.soil.index(high)],
            "min_date": self.time[self.soil.index(low)],
        }
