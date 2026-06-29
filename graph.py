import matplotlib.pyplot as plt
from datetime import datetime
import matplotlib.dates as mdates


def _to_datetime(time):
    return [datetime.fromisoformat(t) for t in time]


def _format_time_axis(ax):
    # Show one tick per day so labels don't overlap
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))
    plt.xticks(rotation=45)


class WeatherGraphs:
    def plot_temperature(self, time, temperature):
        time = _to_datetime(time)
        plt.figure()
        plt.plot(time, temperature)
        plt.title("Temperature vs Time")
        plt.xlabel("Time")
        plt.ylabel("Temperature (°C)")
        _format_time_axis(plt.gca())
        plt.tight_layout()
        plt.show()

    def plot_wind(self, time, wind):
        time = _to_datetime(time)
        plt.figure()
        plt.plot(time, wind)
        plt.title("Wind Speed vs Time")
        plt.xlabel("Time")
        plt.ylabel("Wind Speed (m/s)")
        _format_time_axis(plt.gca())
        plt.tight_layout()
        plt.show()

    def plot_soil(self, time, soil):
        time = _to_datetime(time)
        plt.figure()
        plt.plot(time, soil)
        plt.title("Soil Temperature vs Time")
        plt.xlabel("Time")
        plt.ylabel("Soil Temperature (°C)")
        _format_time_axis(plt.gca())
        plt.tight_layout()
        plt.show()
