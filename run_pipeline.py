from datetime import datetime, timedelta, timezone

from data_extraction import extract_sensor_data
from data_cleaning import clean_sensor_data
from data_analysis import analyze_sensor_data
from visualization import create_visualizations


def main():
    print("Starting Smart Greenhouse Analytics...")

    # 1. Extract data from the backend
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(days=7)

    raw_data = extract_sensor_data(
        start_time,
        end_time,
        source="simulation"
    )

    if raw_data.empty:
        print("Pipeline stopped: no readings available.")
        return

    # 2. Clean data
    clean_data = clean_sensor_data(raw_data)

    if clean_data.empty:
        print("Pipeline stopped: no valid readings after cleaning.")
        return

    # 3. Analyze data
    summary, daily, correlation, thresholds = (
        analyze_sensor_data(clean_data)
    )

    # 4. Create visualizations
    create_visualizations(clean_data, correlation)

    print("\nAnalytics pipeline completed successfully.")


if __name__ == "__main__":
    main()
