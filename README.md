# ENGINE HEALTH MONITORING SYSTEM (Version 2.0)

## Project Overview :
The Engine Health Monitoring System is a Python - based project developed to analyze engine telemetry data and assist in early fault detection. The system reads engine data from a CSV file, visualises the behavior of key parameters from the data which are Temperature, RPM and Vibration. This project performs statistical analysis using a sliding window and standard deviation, studies the relationships between sensors through correlation analysis, and generates an engine health report with further maintenance recommendations.

The primary objective of this project is to demonstrate that how basic data analysis and statistical anlysis can be applied to support predictive maintenance and engine diagnostics.

## Features :
- Reads engine telemetry data from a CSV file using Pandas.
- Extracts and analyses Temperature, RPM and Vibration data.
- Visualises sensor data using Matplotlib subplots.
- Performs sliding window analysis on recent vibration readings.
- Detects abnormal vibration using Standard Deviation.
- Generates warning messages when vibration exceeds the preset threshold.
- Performs correlation analysis between the engine parameters.
- Finally, generates an Engine Health Report with further engine diagnostic recommendations.

## Dataset :
The project uses a sample engine dataset stored in a CSV file. The dataset contains the following parameters:
- Time
- RPM
- Temperature
- Vibration

This dataset represents engine operating conditions over time and is used to demonstrate statistical analysis and fault detection techniques.

## Tools used :
- Python
- Pandas
- Numpy
- Matplotlib

## Workflow :
This system follows the workflow below:
- **Read the dataset** : Load the engine telemetry data from a CSV file using Pandas.
- **Extract sensor data** : Extract Time, Temperature, RPM and Vibration into separate variables for analysis.
- **Visualise Engine Telemetry** : Plot Temperature, RPM and Vibration against Time using Matplotlib subplots to observe sensor beahvior and identify trends.
- **Analyze recent vibration data** : Select the 10 most recent vibration readings using sliding window approach.
- **Calculate Standard Deviation** : Compute the standard deviation of the selected vibration readings to measure data spread.
- **Detect Abnormal Vibration** : Compare the calculated standard deviation with a predefined threshold. If the threshold is exceeded, generate a vibration warning and recommend inspection.
- **Perform Correlation Analysis** : Calculate the correlation between Temperature and RPM, RPM and Vibration, Temperature and Vibration. Interpret the strength of each correlation.
- **Generate Engine Health Report** : Display the Engine status step by step :
                                    - Overall Engine status
                                    - Sensor Status
                                    - Statistical Analysis
                                    - Correlation Analysis
                                    - Maintenance Recommendation

## Results :
The system successfully analysed engine telemetry data and produced the following results :
- Successfully loaded and processed engine telemetry data from a CSV file.
- Visualised the Temperature, RPM and Vibration plots against Time using Matplotlib subplots.
- Identified the abnormal vibration using a sliding window approach and standard deviation analysis.
- Generated an inspection warning when the vibration exceeded the preset threshold.
- Measured the relationship between all the parameters using correlation analysis.
- Finally, generated a comprehensive Engine Health Report summarizing the whole operating condition and maintenance recommendation.

## Future Improvements :
The current version focuses on statistical analysis for engine health monitoring. Future version of this  project may include :
- Machine Learning based on anomaly detection.
- Engine health classification (Normal, Warning, Critical).
- Remaining Useful Life (RUL) prediction.
- Real-time sensor monitoring using telemetry.
- Interactive dashboard for visualisation.
- Support for additional engine parameters such as Oil Pressure, Coolant Temperature and Fuel Pressure.

## Acknowledgements :
This project was developed as a part of my learning journey in Python, data analysis and engineering applications. It demonstrates how statistical techniques can be applied to monitor engine health and support predictive maintenance.

## Screenshots :

### Engine Telemetry Visualization
![Engine Telemetry](images/visualisation_subplot.png)
### Engine Health Report
![Engine Health Report](images/engine_health_report.png)
