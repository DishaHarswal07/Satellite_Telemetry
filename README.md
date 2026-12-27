# Satellite_Telemetry
# 🛰️ Satellite Telemetry Monitoring System

An educational satellite telemetry simulation and monitoring dashboard built using C++, Python, Pandas and Streamlit.

## Features
- Simulated satellite sensor readings
- Battery voltage, temperature, solar power and signal monitoring
- Satellite health warnings
- CSV-based telemetry logging
- Historical telemetry graphs
- Statistical analysis
- Interactive Streamlit dashboard

## Technologies
- C++
- Python
- Pandas
- Streamlit

## Project Structure
- `main.cpp` – Generates simulated telemetry.
- `dashboard.py` – Displays the monitoring dashboard.
- `telemetry_analysis.py` – Analyses telemetry data.
- `telemetry.csv` – Sample telemetry records.
- `requirements.txt` – Python dependencies.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run dashboard.py
```

**Note:** This project uses simulated telemetry. It is not connected to a real satellite.
