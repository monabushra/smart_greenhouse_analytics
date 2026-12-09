import requests
import pandas as pd
from datetime import datetime, timedelta, timezone

BASE_URL = "http://127.0.0.1:8000"
OUTPUT_FILE = "greenhouse_sensor_data.csv"


def extract_sensor_data(start_time, end_time, source="simulation"):
    all_readings = []
    current_start = start_time

    while current_start <= end_time:
        response = requests.get(
            f"{BASE_URL}/sensors/history",
            params={
                "source": source,
                "start": current_start.isoformat(),
                "end": end_time.isoformat(),
                "limit": 1000,
                "order": "asc"
            },
            timeout=30
        )

        response.raise_for_status()
        readings = response.json()["items"]

        if not readings:
            break

        all_readings.extend(readings)

        if len(readings) < 1000:
            break

        last_timestamp = datetime.fromisoformat(
            readings[-1]["timestamp"].replace("Z", "+00:00")
        )

        if last_timestamp.tzinfo is None:
            last_timestamp = last_timestamp.replace(tzinfo=timezone.utc)

        current_start = last_timestamp + timedelta(microseconds=1)

    df = pd.DataFrame(all_readings)

    if not df.empty:
        df = df.drop_duplicates(subset=["id"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp")
        df.to_csv(OUTPUT_FILE, index=False)

    return df


if name == "main":
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=7)

    data = extract_sensor_data(start, end)

    print("Data extraction completed.")
    print(f"Total readings: {len(data)}")
    print(f"Saved file: {OUTPUT_FILE}")
