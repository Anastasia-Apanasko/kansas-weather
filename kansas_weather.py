import csv
from datetime import datetime
from matplotlib import pyplot as plt
from pathlib import Path


def load_weather_data(filepath: str):
    """Load weather data from a CSV file (date, high, low temperatures)."""
    dates, highs, lows = [], [], []

    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    with open(filepath, encoding="utf-8") as f:
        reader = csv.reader(f)
        header_row = next(reader)

        for row in reader:
            try:
                current_date = datetime.strptime(row[2], "%Y-%m-%d")
                high = float(row[3])
                low = float(row[4])
            except ValueError:
                print(f"Missing data for {row}")
                continue
            else:
                dates.append(current_date)
                highs.append(high)
                lows.append(low)

    return dates, highs, lows


def plot_weather(dates, highs, lows, title: str, output_file: str = None):
    """Plot daily high and low temperatures and optionally save to file."""
    plt.style.use("fast")
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(dates, highs, c="red", alpha=0.5, label="Highs")
    ax.plot(dates, lows, c="blue", alpha=0.5, label="Lows")
    plt.fill_between(dates, highs, lows, facecolor="blue", alpha=0.1)

    ax.set_title(title, fontsize=20)
    ax.set_xlabel("", fontsize=14)
    ax.set_ylabel("Temperature (°C)", fontsize=14)
    ax.tick_params(axis="both", which="major", labelsize=12)
    ax.legend()

    fig.autofmt_xdate()

    if output_file:
        plt.savefig(output_file, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    FILE_PATH = "kansas_weather_01.25.csv"
    TITLE = "Daily High and Low Temperatures - January 2025\nKansas"

    dates, highs, lows = load_weather_data(FILE_PATH)
    plot_weather(dates, highs, lows, TITLE, output_file="kansas_weather.png")
