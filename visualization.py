import matplotlib.pyplot as plt
from pathlib import Path

FIGURES_DIR = Path("reports/figures")

SENSORS = [
    "temperature",
    "humidity",
    "soil_moisture",
    "light_intensity"
]


def create_visualizations(df, correlation):
    if df.empty:
        raise ValueError("No data available for visualization.")

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    data = df.sort_values("timestamp")

    # Sensor readings over time
    for sensor in SENSORS:
        plt.figure(figsize=(12, 5))
        plt.plot(data["timestamp"], data[sensor])
        plt.title(f"{sensor.replace('_', ' ').title()} Over Time")
        plt.xlabel("Time")
        plt.ylabel(sensor.replace("_", " ").title())
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig(FIGURES_DIR / f"{sensor}_over_time.png")
        plt.close()

    # Correlation heatmap
    plt.figure(figsize=(8, 6))

    plt.imshow(correlation, vmin=-1, vmax=1)
    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(correlation.columns)),
        correlation.columns,
        rotation=45
    )
    plt.yticks(
        range(len(correlation.index)),
        correlation.index
    )

    plt.title("Sensor Correlation Matrix")
    plt.tight_layout()

    plt.savefig(FIGURES_DIR / "sensor_correlation.png")
    plt.close()

    print(f"Visualizations saved in: {FIGURES_DIR}")


if __name__ == "__main__":
    import pandas as pd

    data = pd.read_csv("data/processed/cleaned_sensor_data.csv")
    data["timestamp"] = pd.to_datetime(data["timestamp"], utc=True)

    create_visualizations(data, data[SENSORS].corr())
