 
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Satellite Telemetry Dashboard",
    page_icon="🛰️",
    layout="wide"
)

# Dashboard heading
st.title("🛰️ Satellite Telemetry Monitoring System")
st.caption("SAT-01 | Mission Control Interface")

st.divider()

# Load telemetry data
try:
    data = pd.read_csv("telemetry.csv")
   

    if data.empty: 
        st.warning("No telemetry records available.")
        st.stop()

except FileNotFoundError:
    st.error("telemetry.csv was not found!")
    st.stop()

# Latest telemetry record
latest = data.iloc[-1]

battery = latest["Battery"]
temperature = latest["Temperature"]
solar = latest["SolarPower"]
signal = latest["SignalStrength"]
cycle = latest["Cycle"]

# Overall satellite health
if battery < 11 or temperature > 40 or signal < -80:
    status = "WARNING"
else:
    status = "NORMAL"
st.subheader("Telemetry Overview")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Battery Voltage", battery)

with col2:
    st.metric("Temperature", temperature)

with col3:
    st.metric("Solar Power", solar)

with col4:
    st.metric("Signal Strength", signal)
    st.subheader("Satellite Health")

if status == "WARNING":
    st.error("SAT-01: WARNING — Attention Required")
else:
    st.success("SAT-01: NORMAL — All Systems Operational")

# Satellite information
st.subheader("Satellite Overview")

col1, col2 = st.columns(2)

col1.metric("Satellite ID", "SAT-01")
col2.metric("Monitoring Cycle", int(cycle))

st.divider()

# Sensor readings
st.subheader("Current Telemetry")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🔋 Battery Voltage", f"{battery:.1f} V")
c2.metric("🌡️ Temperature", f"{temperature:.1f} °C")
c3.metric("☀️ Solar Power", f"{solar:.1f} W")
c4.metric("📡 Signal Strength", f"{signal:.1f} dBm")

st.divider()

# Health report
st.subheader("Satellite Health Report")

h1, h2, h3 = st.columns(3)

with h1:
    if battery < 11:
        st.error("LOW BATTERY")
    else:
        st.success("BATTERY NORMAL")

with h2:
    if temperature > 40:
        st.error("HIGH TEMPERATURE")
    else:
        st.success("TEMPERATURE NORMAL")

with h3:
    if signal < -80:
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

# Historical telemetry graphs
st.header("Historical Telemetry Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Battery Voltage")
    st.line_chart(data.set_index("Cycle")[["Battery"]])

with col2:
    st.subheader("Temperature")
    st.line_chart(data.set_index("Cycle")[["Temperature"]])

col3, col4 = st.columns(2)

with col3:
    st.subheader("Solar Power")
    st.line_chart(data.set_index("Cycle")[["SolarPower"]])

with col4:
    st.subheader("Signal Strength")
    st.line_chart(data.set_index("Cycle")[["SignalStrength"]])

    st.header("Telemetry Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Average Battery",
        f"{data['Battery'].mean():.2f} V"
    )

with col2:
    st.metric(
        "Maximum Temperature",
        f"{data['Temperature'].max():.2f} °C"
    )

with col3:
    st.metric(
        "Average Solar Power",
        f"{data['SolarPower'].mean():.2f} %"
    )

with col4:
    st.metric(
        "Weakest Signal",
        f"{data['SignalStrength'].min():.2f} dBm"
    )

    
# Raw telemetry records
with st.expander("View Raw Telemetry Data"):
    st.dataframe(data, use_container_width=True)

st.caption("Satellite Telemetry Simulator | Educational Project")
