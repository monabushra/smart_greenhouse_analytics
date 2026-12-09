import requests
import pandas as pd
from pathlib import Path
from datetime import datetime, timedelta, timezone

BASE_URL = "http://127.0.0.1:8000"
OUTPUT_FILE = Path("data/raw/greenhouse_sensor_data.csv")
MAX_LIMIT = 1000


def fetch_interval(start_time, end_time, source):
    response = requests.get(
        f"{BASE_URL}/sensors/history",
        params={
            "source": source,
            "start": start_time.isoformat(),
            "end": end_time.isoformat(),
            "limit": MAX_LIMIT,
            "order": "asc"
        },
        timeout=60
    )
    response.raise_for_status()

    readings = response.json()["items"]

    if len(readings) < MAX_LIMIT:
        return readings

    midpoint = start_time + (end_time - start_time) / 2

    if midpoint <= start_time or midpoint >= end_time:
        raise RuntimeError(
            "Cannot safely split this time interval. "
            "The API may contain too many readings at the same timestamp."
        )

    first_half = fetch_interval(start_time, midpoint, source)
    second_half = fetch_interval(midpoint, end_time, source)

    return first_half + second_half


def extract_sensor_data(start_time, end_time, source="simulation"):
    readings = fetch_interval(start_time, end_time, source)

    df = pd.DataFrame(readings)

    if df.empty:
        print("No sensor readings found.")
        return df

    df = df.drop_duplicates(subset=["id"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Extracted readings: {len(df)}")
    print(f"Saved to: {OUTPUT_FILE}")

    return df


if __name__ == "__main__":
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=7)

    extract_sensor_data(start, end)
