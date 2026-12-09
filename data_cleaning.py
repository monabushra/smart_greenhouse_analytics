import pandas as pd
from pathlib import Path

RAW_FILE = Path("data/raw/greenhouse_sensor_data.csv")
CLEAN_FILE = Path("data/processed/cleaned_sensor_data.csv")

SENSOR_RANGES = {
    "temperature": (-40, 80),
    "humidity": (0, 100),
    "soil_moisture": (0, 100),
    "light_intensity": (0, 100)
}


def clean_sensor_data(df):
    if df.empty:
        raise ValueError("The dataset is empty.")

    required_columns = [
        "id", "timestamp", "temperature",
        "humidity", "soil_moisture",
        "light_intensity", "source"
    ]

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()

    initial_count = len(data)

    data = data.drop_duplicates(subset=["id"])

    data["timestamp"] = pd.to_datetime(
        data["timestamp"], errors="coerce", utc=True
    )

    sensor_columns = list(SENSOR_RANGES.keys())

    for column in sensor_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data = data.dropna(
        subset=["timestamp"] + sensor_columns
    )

    for column, (minimum, maximum) in SENSOR_RANGES.items():
        data = data[
            data[column].between(minimum, maximum)
        ]

    data = data.sort_values("timestamp").reset_index(drop=True)

    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(CLEAN_FILE, index=False)

    print(f"Rows before cleaning: {initial_count}")
    print(f"Rows after cleaning: {len(data)}")
    print(f"Removed rows: {initial_count - len(data)}")
    print(f"Cleaned data saved to: {CLEAN_FILE}")

    return data


if __name__ == "__main__":
    raw_data = pd.read_csv(RAW_FILE)
    clean_sensor_data(raw_data)
