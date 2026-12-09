import pandas as pd
from pathlib import Path

SUMMARY_FILE = Path("reports/sensor_summary.csv")
DAILY_FILE = Path("reports/daily_summary.csv")
CORRELATION_FILE = Path("reports/correlation_matrix.csv")
THRESHOLD_FILE = Path("reports/threshold_analysis.csv")

THRESHOLDS = {
    "temperature_min": 18,
    "temperature_max": 30,
    "humidity_min": 40,
    "humidity_max": 80,
    "soil_moisture_min": 35,
    "light_intensity_min": 40
}

SENSORS = [
    "temperature",
    "humidity",
    "soil_moisture",
    "light_intensity"
]


def analyze_sensor_data(df):
    if df.empty:
        raise ValueError("No data available for analysis.")

    data = df.copy()

    # General statistical summary
    summary = data[SENSORS].agg(
        ["mean", "median", "min", "max", "std"]
    ).T

    SUMMARY_FILE.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(SUMMARY_FILE)

    # Daily statistics
    data["date"] = data["timestamp"].dt.date

    daily = data.groupby("date")[SENSORS].agg(
        ["mean", "min", "max"]
    )

    daily.to_csv(DAILY_FILE)

    # Correlation between sensors
    correlation = data[SENSORS].corr()
    correlation.to_csv(CORRELATION_FILE)

    # Threshold analysis
    threshold_results = {
        "temperature_below_min": (
            data["temperature"] < THRESHOLDS["temperature_min"]
        ).sum(),

        "temperature_above_max": (
            data["temperature"] > THRESHOLDS["temperature_max"]
        ).sum(),

        "humidity_below_min": (
            data["humidity"] < THRESHOLDS["humidity_min"]
        ).sum(),

        "humidity_above_max": (
            data["humidity"] > THRESHOLDS["humidity_max"]
        ).sum(),

        "soil_moisture_below_min": (
            data["soil_moisture"] <
            THRESHOLDS["soil_moisture_min"]
        ).sum(),

        "light_intensity_below_min": (
            data["light_intensity"] <
            THRESHOLDS["light_intensity_min"]
        ).sum()
    }

    threshold_df = pd.DataFrame(
        list(threshold_results.items()),
        columns=["condition", "number_of_readings"]
    )

    threshold_df.to_csv(THRESHOLD_FILE, index=False)

    print("Analysis completed.")
    print("\nStatistical Summary:")
    print(summary)

    print("\nThreshold Analysis:")
    print(threshold_df)

    return summary, daily, correlation, threshold_df
