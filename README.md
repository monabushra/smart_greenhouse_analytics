# Smart Greenhouse Analytics

A Python-based analytics module for the Smart Greenhouse
Climate Digital Twin project.

## Project Overview

This module collects sensor readings from the backend,
cleans and processes the data, performs statistical analysis,
and generates visualizations.

## Sensor Variables

- Temperature
- Humidity
- Soil Moisture
- Light Intensity

## Project Structure

- data_extraction.py: Retrieves historical sensor readings.
- data_cleaning.py: Cleans and validates sensor data.
- data_analysis.py: Performs statistical and threshold analysis.
- visualization.py: Generates charts.
- run_pipeline.py: Runs the complete analytics pipeline.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Requests

## Backend Integration

The module uses the backend endpoint:

GET /sensors/history

Default source: simulation.

## Installation

Install dependencies:

pip install -r requirements.txt

## Running the Project

1. Start the Smart Greenhouse backend.
2. Make sure the backend is accessible at:
   http://127.0.0.1:8000
3. Run:

python run_pipeline.py

## Generated Outputs

- Raw sensor data CSV
- Cleaned sensor data CSV
- Statistical summary
- Daily summary
- Sensor correlation matrix
- Threshold analysis
- Sensor time-series charts
- Correlation heatmap

## Notes

The analytics module uses the existing backend API.
It does not create or modify the backend database.

Threshold values are initial project settings and
should be confirmed with the team before final evaluation.
