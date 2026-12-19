🌍 IoT-Based Air Quality & Pollution Monitoring Dashboard

A Smart Environmental Monitoring Simulation Using Python, Streamlit & Data Analytics

<p align="center">Monitor • Analyse • Visualize • Predict

An interactive IoT-inspired dashboard demonstrating how multiple monitoring nodes can collect environmental readings, identify pollution hotspots, generate alerts, and analyse pollution trends.

</p>---

📌 Project Overview

Air pollution is a major environmental challenge affecting urban areas, industries, schools, hospitals, and communities.

Traditional monitoring stations can be expensive to deploy across large areas. IoT-based monitoring architectures offer a way to explore distributed environmental sensing and centralized data visualization.

This project demonstrates a multi-node air quality monitoring system through a Python-based software simulation.

It generates synthetic sensor readings for multiple locations and processes them through an interactive Streamlit dashboard featuring pollution classification, historical analytics, threshold-based alerts, and trend forecasting.

«Project Type: IoT Software Simulation | Environmental Data Analytics | Interactive Dashboard»

---

🎯 Project Objectives

Objective| Description
Multi-node monitoring| Simulate air quality readings from multiple locations.
Environmental analysis| Monitor PM2.5, PM10, gas index, temperature, and humidity.
Pollution classification| Calculate indicative particulate sub-indices.
Centralized dashboard| Display readings from all monitoring nodes in one interface.
Alert management| Identify readings that exceed configurable thresholds.
Historical analytics| Analyse pollution patterns and daily averages.
Predictive analytics| Demonstrate basic pollution trend forecasting.
Data accessibility| Export monitoring data in CSV and JSON formats.

---

🚀 Key Features

1. 📊 Interactive Monitoring Dashboard

- Centralized monitoring overview.
- Latest readings from all simulated nodes.
- Average environmental measurements.
- Pollution category distribution.
- Location-wise monitoring summaries.

2. 📍 Multi-Node Monitoring Network

The application simulates four monitoring locations.

Node ID| Monitoring Zone| Purpose
NODE-01| Main Entrance| Demonstrates roadside pollution monitoring.
NODE-02| College Campus| Demonstrates campus air quality monitoring.
NODE-03| Parking Area| Demonstrates vehicle-related pollution monitoring.
NODE-04| Industrial Zone| Demonstrates industrial-area monitoring.

Each node generates independent readings with its own unique identifier.

3. 🌫️ Environmental Parameter Monitoring

Parameter| Unit| Purpose
PM2.5| µg/m³| Measures fine particulate concentration in the simulation.
PM10| µg/m³| Measures coarse and fine particulate concentration in the simulation.
Gas Index| Illustrative index| Represents a simulated gas sensor response.
Temperature| °C| Displays simulated environmental temperature.
Humidity| %| Displays simulated relative humidity.

Important: The gas index is not a measured gas concentration and should not be interpreted as direct CO₂ measurement.

4. 🟢 Pollution Classification

The application calculates simplified PM2.5 and PM10 sub-indices using concentration breakpoints.

Indicative Index| Category
0–50| 🟢 Good
51–100| 🟡 Satisfactory
101–200| 🟠 Moderately Polluted
201–300| 🔴 Poor
301–400| 🟣 Very Poor
401–500| ⚫ Severe

The application displays the higher of the two particulate sub-indices as an Indicative Particulate Index.

This is an educational demonstration, not an official CPCB AQI calculation. Official AQI reporting requires prescribed pollutant coverage, averaging periods, data completeness, and calculation procedures.

5. 🔔 Smart Pollution Alert System

The dashboard provides configurable alert thresholds.

Alert Parameter| Default Threshold
PM2.5| 100 µg/m³
Gas Index| 250

Features:

- Configurable threshold settings.
- Current pollution warnings.
- Location-specific alerts.
- Timestamped alert history.
- Downloadable alert reports.

Alerts are generated when a new simulated sensor reading is requested.

6. 📈 Historical Data Analytics

The analytics section provides:

- Historical PM2.5 and PM10 trends.
- Gas index visualization.
- Temperature and humidity trends.
- Location-wise comparisons.
- Daily average calculations.
- Statistical summaries.

Interactive Plotly charts make it easier to explore changes in environmental readings.

7. 🧠 Predictive Analytics

The forecasting section demonstrates how historical readings can be used to estimate future trends.

Component| Implementation
Input data| Historical simulated readings
Technique| Linear regression
Parameters| PM2.5 and PM10
Forecast horizon| Illustrative next 6 hours
Visualization| Interactive Plotly chart

The current model is a basic educational trend demonstration. It is not a validated pollution forecasting model or a deployed TinyML/TensorFlow Lite solution.

8. ⚙️ Sensor Health & Calibration Concept

The dashboard demonstrates:

- Simulated sensor status.
- Monitoring node status.
- Calibration concepts.
- Comparison between illustrative sensor and reference readings.
- Maintenance and reliability considerations.

No physical sensor diagnostics or actual calibration are performed.

9. 📁 Data Export & JSON Payload

Users can:

- Download historical readings as CSV.
- Export readings as JSON.
- Download alert history.
- Explore an example IoT JSON payload.

Example simulated payload:

{
  "node_id": "NODE-01",
  "location": "Main Entrance",
  "pm25": 45.2,
  "pm10": 78.5,
  "gas_index": 135,
  "temperature": 30.5,
  "humidity": 58.2
}

This demonstrates the structure of data that a future ESP32-based monitoring node could transmit.

---

🏗️ System Architecture

Proposed Real-World IoT Architecture

┌───────────────────────────┐
│      SENSOR LAYER         │
│ MQ-135 | PMS5003 | DHT22  │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│       ESP32 NODES         │
│ Multiple Monitoring Zones│
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│     CONNECTIVITY          │
│       Wi-Fi / MQTT        │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│      CLOUD PLATFORM       │
│ Storage & Data Processing │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│     ANALYTICS ENGINE      │
│ Trends | Alerts | Forecast│
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│    STREAMLIT DASHBOARD    │
│ Monitoring & Visualization│
└───────────────────────────┘

Current Software Implementation

The present project simulates the sensor and multi-node data layers in Python. It implements the data generation, analytics, alerts, visualization, and export functionality within Streamlit.

---
📸 Project Screenshots

1. Dashboard Overview

"Dashboard Overview" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_111806.jpg?raw=true)

2. Multi-Node Monitoring Network

"Monitoring Network" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_111842.jpg?raw=true)

3. Air Quality Analytics

"Air Quality Analytics" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112031.jpg?raw=true)

4. Pollution Monitoring

"Pollution Monitoring" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112046.jpg?raw=true)

5. Pollution Alerts

"Pollution Alerts" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112103.jpg?raw=true)

6. Air Quality Forecasting

"Air Quality Forecasting" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112117.jpg?raw=true)

7. Sensor Health Monitoring

"Sensor Health" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112130.jpg?raw=true)

8. Sensor Data Explorer

"Sensor Data Explorer" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112256.jpg?raw=true)

9. Monitoring Dashboard

"Monitoring Dashboard" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112309.jpg?raw=true)

10. Environmental Analytics

"Environmental Analytics" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112323.jpg?raw=true)

11. Sensor Performance

"Sensor Performance" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112334.jpg?raw=true)

12. Pollution Distribution

"Pollution Distribution" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/IMG_20261219_112349.jpg?raw=true)

13. Distribution Across Monitoring Nodes

"Distribution Across Monitoring Nodes" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/blob/main/distribution-across-monitoring-nodes.png?raw=true)

🛠️ Technology Stack

Technology| Role in Project
Python| Core application development
Streamlit| Interactive dashboard and user interface
Pandas| Data processing and historical analysis
NumPy| Numerical operations and calculations
Plotly| Interactive data visualization
CSV| Historical data export
JSON| Simulated IoT payload representation
GitHub| Source code management
Streamlit Community Cloud| Application deployment

---

🔄 Project Workflow

1. Generate synthetic readings for four monitoring nodes.
2. Assign each reading a unique node ID and location.
3. Calculate particulate sub-indices.
4. Classify the indicative particulate pollution category.
5. Compare readings against configured thresholds.
6. Generate and display alerts.
7. Store readings temporarily in Streamlit session state.
8. Analyse historical trends and daily averages.
9. Demonstrate basic linear regression forecasting.
10. Export historical data and JSON payloads.

---

📂 Repository Structure

IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/
│
├── main.py
│   └── Complete Streamlit application
│
├── requirements.txt
│   └── Required Python libraries
│
├── README.md
│   └── Project documentation
│
└── .gitignore
    └── Git ignored files and folders

---

⚙️ Installation & Execution

Step 1: Clone the repository

git clone https://github.com/YOUR-USERNAME/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard.git

Step 2: Open the project directory

cd IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Run the application

streamlit run main.py

The dashboard will open in your web browser.

---

☁️ Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push all project files to GitHub.
2. Visit https://share.streamlit.io/
3. Sign in with GitHub.
4. Select Create App.
5. Choose the project repository.
6. Select the main branch.
7. Set the main file path to "main.py".
8. Click Deploy.

The application will install the dependencies from "requirements.txt" and launch the dashboard.

---

🌍 Real-World Applications

Industry / Sector| Potential Application
Smart Cities| Distributed air quality monitoring and pollution hotspot identification.
Industrial Areas| Environmental monitoring and workplace awareness.
Educational Institutions| Monitoring air quality across campuses.
Healthcare Facilities| Indoor environmental monitoring.
Environmental Research| Collection and analysis of environmental data.
Public Awareness| Sharing understandable pollution information with communities.

Connected air quality monitoring solutions are relevant to the smart-city and environmental technology sectors. Organizations such as Bosch, Siemens, and Honeywell work in broader connected monitoring and industrial technology markets.

---

📊 Project Facts & Industry Relevance

📈 Market Opportunity

Air quality monitoring is a growing market supported by environmental regulations, smart-city development, and demand for connected monitoring solutions.

Grand View Research has projected the global air quality monitoring system market to reach approximately USD 8.89 billion by 2030.

💰 Cost-Effective Monitoring

Low-cost sensor networks can make distributed monitoring more accessible and complement reference-grade monitoring stations.

⚙️ Maintenance & Reliability

Sensor performance depends on sensor quality, environmental exposure, calibration, and maintenance. Proper inspection and periodic validation are important for reliable measurements.

🌍 Environmental Impact

Distributed monitoring architectures can help identify pollution hotspots, improve environmental awareness, and support data-driven monitoring decisions.

---

🔮 Future Enhancements

Planned Enhancement| Expected Benefit
Physical ESP32 integration| Collect actual sensor readings.
MQTT communication| Enable real device-to-dashboard transmission.
Cloud database| Store historical readings permanently.
Geographic mapping| Display monitoring nodes on a real map.
Machine learning forecasting| Develop and validate better prediction models.
TensorFlow Lite / TinyML| Explore lightweight edge inference.
Mobile application| Improve access to monitoring information.
Email / SMS integration| Deliver external notifications.
Public display boards| Share air quality information with citizens.

---

⚠️ Project Scope & Limitations

This project is currently a software simulation.

Component| Current Status
ESP32 hardware| Not connected
MQ-135 / PMS5003 / DHT22| Simulated readings
Wi-Fi / MQTT| Architecture demonstrated, not connected
Cloud database| Not implemented
Multi-node network| Simulated using four virtual nodes
Dashboard| Implemented
Pollution alerts| Implemented within the application
Historical analytics| Implemented using simulated data
Trend forecasting| Basic linear regression demonstration
Physical calibration| Not performed
CSV / JSON export| Implemented

Historical data is stored in session state and is temporary. It is not permanent database storage and may reset when the application session restarts.

The application must not be used for regulatory reporting, medical decisions, or real-time public safety monitoring.

---

🎓 Learning Outcomes

This project demonstrates practical concepts in:

- IoT system architecture.
- Environmental monitoring concepts.
- Multi-node data simulation.
- Python programming.
- Data cleaning and processing.
- Interactive dashboard development.
- Pollution threshold logic.
- Particulate sub-index calculations.
- Historical data analytics.
- Basic predictive modeling.
- CSV and JSON data handling.
- GitHub project management.
- Streamlit deployment.

---
🚀 Live Demo

Explore the deployed IoT-Based Air Quality & Pollution Monitoring Dashboard:

🔗 "Open Live Dashboard" (https://iot-based-air-quality-pollution-monitoring-dashboard-ceqdn3vxf.streamlit.app/)

GitHub Repository:
🔗 "View Source Code" (https://github.com/saibanait-ux/IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard)

🏁 Conclusion

The IoT-Based Air Quality & Pollution Monitoring Dashboard demonstrates how environmental monitoring concepts can be combined with Python, data analytics, and interactive visualization.

By simulating multiple monitoring nodes, analysing pollution readings, generating alerts, and exploring predictive trends, this project provides a practical foundation for understanding scalable IoT-based environmental monitoring systems.

The project also creates a pathway for future development involving physical sensors, ESP32 devices, MQTT communication, cloud storage, and machine learning.

---

👨‍💻 Developed as an IoT, Python & Environmental Data Analytics Project

Built with Python | Streamlit | Pandas | NumPy | Plotly

⭐ If you find this project interesting, consider giving the repository a star!
