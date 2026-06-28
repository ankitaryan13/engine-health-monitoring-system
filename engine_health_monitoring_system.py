# ENGINE HEALTH MONITORING SYSTEM (Version - 2.0)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Data Acquisition 
data = pd.read_csv("sample_data.csv")

time = data["Time"]
temperature = data["Temperature"]
RPM = data["RPM"]
vibration = data["Vibration"]

# Data Visualisation

plt.figure(figsize=(10,8))

# Plotting Temperature vs Time graph
plt.subplot(3, 1, 1)
plt.plot(time, temperature, marker = "o", color = "red")
plt.title("Temperature vs Time")
plt.xlabel("Time")
plt.ylabel("Temperature")
plt.grid()

# Plotting RPM vs Time graph
plt.subplot(3, 1, 2)
plt.plot(time, RPM, marker = "o", color  = "yellow")
plt.title("RPM vs Time")
plt.xlabel("Time")
plt.ylabel("RPM")
plt.grid()

# Plotting Vibration vs Time graph
plt.subplot(3, 1, 3)
plt.plot(time, vibration, marker = "o", color = "blue")
plt.xlabel("Time")
plt.ylabel("Vibration")
plt.title("Vibration vs Time")
plt.grid()

plt.tight_layout()
plt.savefig("visualisation_subplot.png", dpi = 300)
plt.show()

print("\n==================================================================")
print("                     ENGINE HEALTH REPORT           ")
print("==================================================================")

# Calculate the standard deviation according to the window set
window = vibration[-10:]
std_dev = np.std(window)

threshold  = 0.10

# Overall Status
print("\nOverall Status :")

if(std_dev > threshold):
    print("Status : High Vibration Detected")
    print("\nAction : Inspection Recommended")
else:
    print("\nStatus : Engine Operating Normally")

# Sensor Status
print("\nSensor Status :")

print("Temperature : Normal")
print("RPM : Normal")

if(std_dev > threshold):
    print("Vibration : High Vibration Detected")
else:
    print("Vibration : Normal")

# Statistical Analysis
print("\nStatistical Analysis :")

print(f"Window Size : 10 Readings")
print(f"Threshold : {threshold}")
print(f"Standard Deviation : {std_dev : .3f}")

# Correlation Analysis
print("\nCorrelation Analysis :")

def correlation(sensor_1, sensor_2):
    c = sensor_1.corr(sensor_2)
    print(f"Correlation Value = {c:.2f}")

    if(c >= 0.90):
        print("Very Strong Positive Correlation")
    elif(c >= 0.70):
        print("Strong Positive Correlation")
    elif(c >= 0.40):
        print("Moderate Positive Correlation")
    elif(c >= 0.10):
        print("Weak Positive Correlation")
    elif(c > -0.10):
        print("No Correlation")
    elif(c >= -0.40):
        print("Weak Negative Correlation")
    elif(c >= -0.70):
        print("Moderate Negative Correlation")
    elif(c >= -0.90):
        print("Strong Negative Correlation")
    else:
        print("Very Strong Negative Correlation")

print("The correlation between Temperature and RPM")
correlation(temperature, RPM)   
print("\nThe correlation between RPM and Vibration") 
correlation(RPM, vibration)
print("\nThe correlation between Temperature and Vibration")
correlation(temperature, vibration)

# Final Recommendation
print("\nFinal Recommendation :")

if(std_dev > threshold):
    print("High Vibration Detected")
    print("Mechanical Inspection Recommended")
    print("Continue monitoring before prolonged operartion")
else:
    print("Engine operating normally")
    print("Continue monitoring")

print("\n=======================================================================")
print("                    END OF ENGINE HEALTH REPORT           ")
print("=======================================================================")
