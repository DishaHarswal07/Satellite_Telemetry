
from streamlit_autorefresh import st_autorefresh
import streamlit as st
import pandas as pd
import os
import csv
import requests
from datetime import datetime, timedelta, timezone

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Satellite Telemetry Dashboard",
    page_icon="🛰️",
    layout="wide"
)
# ==========================================
# DARK MISSION CONTROL THEME
# ==========================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #07111F;
    color: #E6F1FF;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0D1B2A;
}

/* Main headings */
h1, h2, h3 {
    color: #55D6FF !important;
    font-family: 'Arial', sans-serif;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #10243A;
    border: 1px solid #1B4965;
    padding: 18px;
    border-radius: 12px;
}

/* Metric labels */
div[data-testid="stMetricLabel"] {
    color: #A9C5DD !important;
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #55D6FF !important;
}

/* Buttons */
.stButton button {
    background-color: #087EAB;
    color: white;
    border-radius: 8px;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #1B4965;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #1B4965;
}

/* Caption */
.stCaption {
    color: #91AFC7;
}

</style>
""", unsafe_allow_html=True)

st_autorefresh(interval=5000, key="telemetry_refresh")

WARNING_FILE = "warning_history.csv"

# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("🛰️ SATELLITE TELEMETRY MONITORING SYSTEM")

st.markdown("""
<div style="
    background: linear-gradient(90deg, #10243A, #123B56);
    padding: 18px;
    border-left: 4px solid #55D6FF;
    border-radius: 10px;
    margin-bottom: 20px;
">

<h3 style="color:#55D6FF; margin:0;">
SAT-01 | MISSION CONTROL
</h3>

<p style="color:#A9C5DD; margin:5px 0 0 0;">
Real-Time Telemetry Monitoring and Satellite Health Analysis
</p>

</div>
""", unsafe_allow_html=True)

# ==========================================
# SENSOR THRESHOLDS
# ==========================================

st.sidebar.header("⚙️ Sensor Thresholds")

battery_limit = st.sidebar.number_input(
    "Minimum Battery Voltage (V)",
    value=14.0
)

temperature_limit = st.sidebar.number_input(
    "Maximum Temperature (°C)",
    value=40.0
)

signal_limit = st.sidebar.number_input(
    "Minimum Signal Strength (dBm)",
    value=-80.0
)

st.divider()

# ==========================================
# LOAD TELEMETRY DATA
# ==========================================

try:
    data = pd.read_csv("telemetry.csv")

    if data.empty:
        st.warning("No telemetry records available.")
        st.stop()

except FileNotFoundError:
    st.error("telemetry.csv was not found!")
    st.stop()

# ==========================================
# LATEST TELEMETRY RECORD
# ==========================================


# ==========================================
# DATA VALIDATION
# ==========================================

required_columns = [
    "Timestamp",
    "Cycle",
    "Battery",
    "Temperature",
    "SolarPower",
    "SignalStrength"
]

# Check required columns
missing_columns = [
    column for column in required_columns
    if column not in data.columns
]

if missing_columns:
    st.error(f"Missing CSV columns: {missing_columns}")
    st.stop()

# Convert sensor columns to numeric values
numeric_columns = [
    "Cycle",
    "Battery",
    "Temperature",
    "SolarPower",
    "SignalStrength"
]

for column in numeric_columns:
    data[column] = pd.to_numeric(
        data[column],
        errors="coerce"
    )

# Check missing or invalid values
if data[required_columns].isnull().any().any():
    st.error("Invalid or missing telemetry values detected.")
    st.stop()

# Check duplicate cycles
if data["Cycle"].duplicated().any():
    st.error("Duplicate telemetry cycles detected.")
    st.stop()

# Check physically plausible simulated sensor ranges
if not data["Battery"].between(0, 20).all():
    st.error("Invalid battery voltage detected.")
    st.stop()

if not data["Temperature"].between(-100, 150).all():
    st.error("Invalid temperature detected.")
    st.stop()

if not data["SolarPower"].between(0, 100).all():
    st.error("Invalid solar power level detected.")
    st.stop()

if not data["SignalStrength"].between(-150, 0).all():
    st.error("Invalid signal strength detected.")
    st.stop()

st.success("Telemetry data validation passed.")


latest = data.iloc[-1]

timestamp = latest["Timestamp"]
battery = latest["Battery"]
temperature = latest["Temperature"]
solar = latest["SolarPower"]
signal = latest["SignalStrength"]
cycle = latest["Cycle"]

# ==========================================
# SATELLITE HEALTH CHECK
# ==========================================

if battery < battery_limit:
    battery_status = "LOW"
else:
    battery_status = "NORMAL"

if temperature > temperature_limit:
    temperature_status = "HIGH"
else:
    temperature_status = "NORMAL"

if signal < signal_limit:
    signal_status = "WEAK"
else:
    signal_status = "NORMAL"

if (
    battery_status != "NORMAL"
    or temperature_status != "NORMAL"
    or signal_status != "NORMAL"
):
    status = "WARNING"
else:
    status = "NORMAL"

# ==========================================
# WARNING HISTORY - SAVE ONLY NEW WARNINGS
# ==========================================

if not os.path.exists(WARNING_FILE):
    with open(WARNING_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Cycle", "Warning"])

# Read the last recorded warning cycle
last_warning_cycle = None

try:
    warning_data = pd.read_csv(WARNING_FILE)

    if not warning_data.empty:
        last_warning_cycle = warning_data.iloc[-1]["Cycle"]

except pd.errors.EmptyDataError:
    pass

# Record warning only once per telemetry cycle
if status == "WARNING" and cycle != last_warning_cycle:

    warning_message = (
        f"Battery: {battery_status}, "
        f"Temperature: {temperature_status}, "
        f"Signal: {signal_status}"
    )

    with open(WARNING_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            cycle,
            warning_message
        ])

# ==========================================
# TELEMETRY OVERVIEW
# ==========================================

st.subheader("Telemetry Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Battery Voltage", f"{battery:.1f} V")
col2.metric("Temperature", f"{temperature:.1f} °C")
col3.metric("Solar Power Level", f"{solar:.1f} %")
col4.metric("Signal Strength", f"{signal:.1f} dBm")

# ==========================================
# SATELLITE HEALTH
# ==========================================

st.subheader("🛡️ SATELLITE SYSTEM STATUS")

if status == "WARNING":

    st.markdown("""
    <div style="
        background-color:#421D27;
        border:1px solid #FF5C70;
        padding:18px;
        border-radius:12px;
    ">
    <h3 style="color:#FF7185; margin:0;">
    ⚠ SYSTEM WARNING
    </h3>
    <p style="color:#FFD6DC;">
    SAT-01 requires attention. Abnormal sensor readings detected.
    </p>
    </div>
    """, unsafe_allow_html=True)

else:

    st.markdown("""
    <div style="
        background-color:#12372D;
        border:1px solid #36C98F;
        padding:18px;
        border-radius:12px;
    ">
    <h3 style="color:#36C98F; margin:0;">
    ✓ ALL SYSTEMS NORMAL
    </h3>
    <p style="color:#C6F5E3;">
    SAT-01 telemetry is within configured thresholds.
    </p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# SATELLITE INFORMATION
# ==========================================

st.subheader("Satellite Overview")

col1, col2 = st.columns(2)

col1.metric("Satellite ID", "SAT-01")
col2.metric("Monitoring Cycle", int(cycle))

st.divider()

# ==========================================
# CURRENT TELEMETRY
# ==========================================

st.subheader("Current Telemetry")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🔋 Battery Voltage", f"{battery:.1f} V")
c2.metric("🌡️ Temperature", f"{temperature:.1f} °C")
c3.metric("☀️ Solar Power", f"{solar:.1f} %")
c4.metric("📡 Signal Strength", f"{signal:.1f} dBm")

st.divider()

# ==========================================
# DETAILED HEALTH REPORT
# ==========================================

st.subheader("Satellite Health Report")

h1, h2, h3 = st.columns(3)

with h1:
    if battery_status == "LOW":
        st.error("LOW BATTERY")
    else:
        st.success("BATTERY NORMAL")

with h2:
    if temperature_status == "HIGH":
        st.error("HIGH TEMPERATURE")
    else:
        st.success("TEMPERATURE NORMAL")

with h3:
    if signal_status == "WEAK":
        st.error("WEAK SIGNAL")
    elif signal <= -50:
        st.warning("ACCEPTABLE SIGNAL")
    else:
        st.success("STRONG SIGNAL")

if status == "WARNING":
    st.error("🚨 OVERALL STATUS: WARNING")
else:
    st.success("✅ OVERALL STATUS: ALL SYSTEMS NORMAL")

st.divider()


# ==========================================
# HISTORICAL TELEMETRY ANALYSIS
# ==========================================

st.divider()

st.header("📊 TELEMETRY PERFORMANCE ANALYSIS")

st.caption(
    "Showing the latest 100 telemetry readings. "
    "Complete historical records are preserved."
)

# Select the latest 100 readings for visualization
chart_data = data.tail(100).copy()

chart_data["Cycle"] = pd.to_numeric(
    chart_data["Cycle"]
)

chart_data = chart_data.set_index("Cycle")

# Two-column graph layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("🔋 Battery Voltage")
    st.line_chart(
        chart_data[["Battery"]],
        height=300,
        y_label="Voltage (V)"
    )

with col2:
    st.subheader("🌡️ Temperature")
    st.line_chart(
        chart_data[["Temperature"]],
        height=300,
        y_label="Temperature (°C)"
    )

col3, col4 = st.columns(2)

with col3:
    st.subheader("☀️ Solar Power Level")
    st.line_chart(
        chart_data[["SolarPower"]],
        height=300,
        y_label="Power Level (%)"
    )

with col4:
    st.subheader("📡 Signal Strength")
    st.line_chart(
        chart_data[["SignalStrength"]],
        height=300,
        y_label="Signal Strength (dBm)"
    )


# ==========================================
# TELEMETRY STATISTICS
# ==========================================

st.header("Telemetry Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Battery",
    f"{data['Battery'].mean():.2f} V"
)

col2.metric(
    "Maximum Temperature",
    f"{data['Temperature'].max():.2f} °C"
)

col3.metric(
    "Average Solar Power",
    f"{data['SolarPower'].mean():.2f} %"
)

col4.metric(
    "Weakest Signal",
    f"{data['SignalStrength'].min():.2f} dBm"
)

# ==========================================
# WARNING HISTORY
# ==========================================

st.divider()
st.subheader("⚠️ Warning History")

warning_data = pd.read_csv(WARNING_FILE)

if not warning_data.empty:
    st.dataframe(
        warning_data,
        use_container_width=True
    )
else:
    st.info("No warnings recorded yet.")

# ==========================================
# RAW TELEMETRY DATA
# ==========================================

with st.expander("View Raw Telemetry Data"):
    st.dataframe(data, use_container_width=True)

# ==========================================
# FOOTER
# ==========================================

st.divider()

# ==========================================
# NASA DONKI - SPACE WEATHER INTEGRATION
# ==========================================

st.divider()
st.header("☀️ NASA Space Weather Monitoring")
st.caption("External data source: NASA CCMC DONKI")

# Fetch and cache data for one hour
@st.cache_data(ttl=3600)
def fetch_solar_flares(start_date, end_date):

    url = "https://ccmc.gsfc.nasa.gov/DONKI-API/get/FLR"

    response = requests.get(
        url,
        params={
            "startDate": start_date,
            "endDate": end_date
        },
        timeout=20
    )

    response.raise_for_status()

    return response.json()


# Last seven days
end_date = datetime.now(timezone.utc).date()
start_date = end_date - timedelta(days=7)

try:
    flare_data = fetch_solar_flares(
        start_date.isoformat(),
        end_date.isoformat()
    )

    if flare_data:

        flare_records = []

        for event in flare_data:
            flare_records.append({
                "Start Time": event.get("beginTime", "N/A"),
                "Peak Time": event.get("peakTime", "N/A"),
                "End Time": event.get("endTime", "N/A"),
                "Flare Class": event.get("classType", "N/A"),
                "Source Location": event.get("sourceLocation", "N/A"),
                "Active Region": event.get("activeRegionNum", "N/A")
            })

        flare_df = pd.DataFrame(flare_records)

        st.metric("Solar Flares Detected", len(flare_df))

        st.subheader("Recent Solar Flare Events")

        st.dataframe(
            flare_df,
            use_container_width=True
        )

    else:
        st.info("No solar flare events found in this date range.")

except requests.exceptions.RequestException as error:
    st.error(f"NASA data connection failed: {error}")

except ValueError:
    st.error("NASA returned data in an unexpected format.")

st.caption("Source: NASA CCMC DONKI | Solar flare records")

st.markdown("""
<hr>

<div style="text-align:center; padding:15px;">

<h4 style="color:#55D6FF;">
🛰️ SAT-01 MISSION CONTROL
</h4>

<p style="color:#91AFC7; font-size:13px;">
Satellite Telemetry Monitoring System
<br>
Developed using C++ | Python | Streamlit
<br>
Educational Satellite Simulation Project
<br>
Disha Harswal
</p>

</div>
""", unsafe_allow_html=True)
