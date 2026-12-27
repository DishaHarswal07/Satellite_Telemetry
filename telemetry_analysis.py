
import pandas as pd
import matplotlib.pyplot as plt

# Read satellite telemetry data
data = pd.read_csv("telemetry.csv")

# Display the recorded data
print("\nSATELLITE TELEMETRY DATA")
print(data)

# Battery voltage graph
plt.figure(figsize=(8, 4))
plt.plot(data["Cycle"], data["Battery"], marker="o")
plt.title("Satellite Battery Voltage")
plt.xlabel("Monitoring Cycle")
plt.ylabel("Battery Voltage (V)")
plt.grid(True)
plt.show()

# Temperature graph
plt.figure(figsize=(8, 4))
plt.plot(data["Cycle"], data["Temperature"], marker="o")
plt.title("Satellite Internal Temperature")
plt.xlabel("Monitoring Cycle")
plt.ylabel("Temperature (C)")
plt.grid(True)
plt.show()

# Communication signal graph
plt.figure(figsize=(8, 4))
plt.plot(data["Cycle"], data["SignalStrength"], marker="o")
plt.title("Satellite Communication Signal")
plt.xlabel("Monitoring Cycle")
plt.ylabel("Signal Strength (dBm)")
plt.grid(True)
plt.show()

# Basic statistics
print("\nTELEMETRY STATISTICS")
print("Average battery:", data["Battery"].mean())
print("Maximum temperature:", data["Temperature"].max())
print("Minimum signal:", data["SignalStrength"].min())
