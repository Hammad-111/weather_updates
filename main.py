from arg_parser import ArgParser
from weather_api import WeatherAPI
from statistics import WeatherStatistics
from csv_export import CSVExport
from graph import WeatherGraphs


def main():
    args = ArgParser().get_arguments()

    api = WeatherAPI(args.latitude, args.longitude, args.start_date, args.end_date)
    data = api.get_data()

    if data is None:
        print("Failed to fetch weather data.")
        return

    hourly = data["hourly"]
    time = hourly["time"]
    temp = hourly["temperature_2m"]
    wind = hourly["wind_speed_10m"]
    soil = hourly["soil_temperature_0_to_7cm"]

    # Stats
    stats = WeatherStatistics(data)
    print("\nTEMPERATURE STATS:")
    print(stats.temp_stats())
    print("\nWIND STATS:")
    print(stats.wind_stats())
    print("\nSOIL STATS:")
    print(stats.soil_stats())

    # Save CSV
    CSVExport().save(time, temp, wind, soil)

    # Graphs
    print("\nGenerating graphs...")
    graphs = WeatherGraphs()
    graphs.plot_temperature(time, temp)
    graphs.plot_wind(time, wind)
    graphs.plot_soil(time, soil)


if __name__ == "__main__":
    main()
