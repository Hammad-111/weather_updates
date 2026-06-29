import requests


class WeatherAPI:
    URL = "https://archive-api.open-meteo.com/v1/archive"

    def __init__(self, lat, lon, start, end):
        self.lat = lat
        self.lon = lon
        self.start = start
        self.end = end

    def get_data(self):
        params = {
            "latitude": self.lat,
            "longitude": self.lon,
            "start_date": self.start,
            "end_date": self.end,
            "hourly": "temperature_2m,wind_speed_10m,soil_temperature_0_to_7cm",
        }

        try:
            res = requests.get(self.URL, params=params, timeout=30)
            res.raise_for_status()
            return res.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data: {e}")
            return None
