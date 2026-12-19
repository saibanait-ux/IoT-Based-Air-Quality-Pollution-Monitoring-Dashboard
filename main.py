import json
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="IoT Air Quality Monitoring",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌍 IoT-Based Air Quality & Pollution Monitoring")
st.caption(
    "A simulated multi-node environmental monitoring "
    "dashboard with analytics, alerts and forecasting."
)


# ---------------------------------------------------------
# SENSOR NODE CONFIGURATION
# ---------------------------------------------------------

NODES = [
    {
        "node_id": "NODE-01",
        "location": "Main Entrance",
        "x": 1,
        "y": 3,
        "pm25_base": 42,
        "pm10_base": 75,
        "gas_base": 130
    },
    {
        "node_id": "NODE-02",
        "location": "College Campus",
        "x": 3,
        "y": 4,
        "pm25_base": 25,
        "pm10_base": 48,
        "gas_base": 90
    },
    {
        "node_id": "NODE-03",
        "location": "Parking Area",
        "x": 4,
        "y": 1,
        "pm25_base": 68,
        "pm10_base": 115,
        "gas_base": 210
    },
    {
        "node_id": "NODE-04",
        "location": "Industrial Zone",
        "x": 6,
        "y": 3,
        "pm25_base": 88,
        "pm10_base": 165,
        "gas_base": 260
    }
]


# ---------------------------------------------------------
# INDICATIVE PARTICULATE SUB-INDEX
# ---------------------------------------------------------

def calculate_sub_index(concentration, pollutant):
    """
    Educational interpolation for a particulate sub-index.
    This is not a complete official CPCB AQI calculation.
    """

    if concentration is None or concentration < 0:
        return None

    breakpoints = {
        "PM2.5": [
            (0, 30, 0, 50),
            (30, 60, 51, 100),
            (60, 90, 101, 200),
            (90, 120, 201, 300),
            (120, 250, 301, 400),
            (250, float("inf"), 401, 500)
        ],
        "PM10": [
            (0, 50, 0, 50),
            (50, 100, 51, 100),
            (100, 250, 101, 200),
            (250, 350, 201, 300),
            (350, 430, 301, 400),
            (430, float("inf"), 401, 500)
        ]
    }

    for low, high, index_low, index_high in breakpoints[pollutant]:
        if low <= concentration <= high:
            if np.isinf(high):
                return 500

            if concentration == low:
                return index_low

            result = (
                ((index_high - index_low) / (high - low))
                * (concentration - low)
                + index_low
            )
            return int(round(result))

    return 500


def get_aqi_category(value):
    if value <= 50:
        return "Good"
    elif value <= 100:
        return "Satisfactory"
    elif value <= 200:
        return "Moderately Polluted"
    elif value <= 300:
        return "Poor"
    elif value <= 400:
        return "Very Poor"
    return "Severe"


# ---------------------------------------------------------
# SIMULATED SENSOR READINGS
# ---------------------------------------------------------

def generate_reading(node, timestamp=None, historical=False):
    if timestamp is None:
        timestamp = datetime.now()

    hour_factor = np.sin(timestamp.hour / 24 * 2 * np.pi)

    pm25 = (
        node["pm25_base"]
        + hour_factor * 8
        + np.random.normal(0, 5)
    )

    pm10 = (
        node["pm10_base"]
        + hour_factor * 12
        + np.random.normal(0, 8)
    )

    gas = (
        node["gas_base"]
        + np.random.normal(0, 18)
    )

    temperature = 29 + hour_factor * 4 + np.random.normal(0, 1.5)
    humidity = 58 - hour_factor * 8 + np.random.normal(0, 4)

    pm25 = max(2, round(pm25, 1))
    pm10 = max(5, round(pm10, 1))
    gas = max(10, round(gas, 1))
    temperature = round(temperature, 1)
    humidity = round(min(100, max(10, humidity)), 1)

    pm25_index = calculate_sub_index(pm25, "PM2.5")
    pm10_index = calculate_sub_index(pm10, "PM10")

    particulate_index = max(pm25_index, pm10_index)

    return {
        "Timestamp": timestamp,
        "Node ID": node["node_id"],
        "Location": node["location"],
        "PM2.5": pm25,
        "PM10": pm10,
        "Gas Index": gas,
        "Temperature": temperature,
        "Humidity": humidity,
        "PM2.5 Sub-Index": pm25_index,
        "PM10 Sub-Index": pm10_index,
        "Indicative Particulate Index": particulate_index,
        "Category": get_aqi_category(particulate_index)
    }


def create_initial_history():
    records = []
    now = datetime.now().replace(minute=0, second=0, microsecond=0)

    for node in NODES:
        for hours_ago in range(47, -1, -1):
            timestamp = now - timedelta(hours=hours_ago)
            records.append(
                generate_reading(node, timestamp, historical=True)
            )

    return pd.DataFrame(records)


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = create_initial_history()

if "alerts" not in st.session_state:
    st.session_state.alerts = []


# ---------------------------------------------------------
# SIDEBAR SETTINGS
# ---------------------------------------------------------

st.sidebar.header("⚙️ Monitoring Settings")

pm25_threshold = st.sidebar.slider(
    "PM2.5 alert threshold (µg/m³)",
    min_value=20,
    max_value=200,
    value=100
)

gas_threshold = st.sidebar.slider(
    "Gas index alert threshold",
    min_value=50,
    max_value=400,
    value=250
)

st.sidebar.markdown("---")
st.sidebar.subheader("Network Information")
st.sidebar.write("**Monitoring nodes:** 4")
st.sidebar.write("**Data mode:** Simulated")
st.sidebar.write("**Transmission concept:** MQTT / Wi-Fi")
st.sidebar.write("**Storage:** Session-based CSV history")

if st.sidebar.button("Generate New Sensor Readings", use_container_width=True):
    new_records = []

    for node in NODES:
        reading = generate_reading(node)
        new_records.append(reading)

        if (
            reading["PM2.5"] > pm25_threshold
            or reading["Gas Index"] > gas_threshold
        ):
            st.session_state.alerts.append({
                "Timestamp": reading["Timestamp"],
                "Node ID": reading["Node ID"],
                "Location": reading["Location"],
                "Message": (
                    "High pollution reading detected"
                ),
                "PM2.5": reading["PM2.5"],
                "Gas Index": reading["Gas Index"]
            })

    st.session_state.history = pd.concat(
        [
            st.session_state.history,
            pd.DataFrame(new_records)
        ],
        ignore_index=True
    )

    st.rerun()


# ---------------------------------------------------------
# CURRENT READINGS
# ---------------------------------------------------------

history = st.session_state.history.copy()

latest = (
    history.sort_values("Timestamp")
    .groupby("Node ID")
    .tail(1)
    .sort_values("Node ID")
)

avg_pm25 = latest["PM2.5"].mean()
avg_pm10 = latest["PM10"].mean()
avg_temp = latest["Temperature"].mean()
avg_humidity = latest["Humidity"].mean()

high_pollution_nodes = latest[
    (latest["PM2.5"] > pm25_threshold)
    | (latest["Gas Index"] > gas_threshold)
]

# ---------------------------------------------------------
# TOP METRICS
# ---------------------------------------------------------

st.subheader("📊 Network Overview")

m1, m2, m3, m4 = st.columns(4)

m1.metric("Active Simulated Nodes", len(latest), "4 configured")
m2.metric("Average PM2.5", f"{avg_pm25:.1f} µg/m³")
m3.metric("Average PM10", f"{avg_pm10:.1f} µg/m³")
m4.metric("Average Temperature", f"{avg_temp:.1f} °C")

st.caption(
    f"Average humidity across nodes: {avg_humidity:.1f}%"
)

if len(high_pollution_nodes) > 0:
    st.warning(
        f"{len(high_pollution_nodes)} monitoring location(s) "
        "currently exceed at least one configured alert threshold."
    )
else:
    st.success("No current readings exceed the configured alert thresholds.")


# ---------------------------------------------------------
# TABS
# ---------------------------------------------------------

tabs = st.tabs([
    "🏠 Overview",
    "📍 Multi-Node Network",
    "📈 Analytics",
    "🔔 Alerts",
    "🧠 Forecasting",
    "⚙️ Sensor Health",
    "📁 Data Explorer"
])


# ---------------------------------------------------------
# TAB 1: OVERVIEW
# ---------------------------------------------------------

with tabs[0]:
    st.subheader("Latest Sensor Readings")

    display_columns = [
        "Node ID",
        "Location",
        "PM2.5",
        "PM10",
        "Gas Index",
        "Temperature",
        "Humidity",
        "Indicative Particulate Index",
        "Category"
    ]

    st.dataframe(
        latest[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Pollution Category Distribution")

    category_counts = (
        latest["Category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = ["Category", "Number of Nodes"]

    fig = px.pie(
        category_counts,
        names="Category",
        values="Number of Nodes",
        hole=0.45,
        title="Latest Particulate Category by Node"
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------
# TAB 2: MULTI-NODE NETWORK
# ---------------------------------------------------------

with tabs[1]:
    st.subheader("📍 Simulated Monitoring Network")

    st.info(
        "This is a schematic zone map, not a real geographic map. "
        "Node positions are illustrative."
    )

    fig = px.scatter(
        latest,
        x=latest["Node ID"].map(
            {node["node_id"]: node["x"] for node in NODES}
        ),
        y=latest["Node ID"].map(
            {node["node_id"]: node["y"] for node in NODES}
        ),
        color="Indicative Particulate Index",
        size="PM2.5",
        hover_name="Location",
        hover_data=["Node ID", "PM2.5", "PM10", "Category"],
        color_continuous_scale="RdYlGn_r",
        title="Air Quality Monitoring Zones"
    )

    fig.update_layout(
        xaxis_title="Schematic X position",
        yaxis_title="Schematic Y position"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Location-wise Comparison")

    comparison = latest[
        ["Location", "PM2.5", "PM10", "Gas Index"]
    ].set_index("Location")

    st.bar_chart(comparison)


# ---------------------------------------------------------
# TAB 3: ANALYTICS
# ---------------------------------------------------------

with tabs[2]:
    st.subheader("📈 Historical Pollution Analytics")

    selected_node = st.selectbox(
        "Select monitoring node",
        latest["Node ID"].tolist()
    )

    node_history = history[
        history["Node ID"] == selected_node
    ].sort_values("Timestamp")

    pollutant = st.selectbox(
        "Select parameter",
        ["PM2.5", "PM10", "Gas Index", "Temperature", "Humidity"]
    )

    fig = px.line(
        node_history,
        x="Timestamp",
        y=pollutant,
        markers=True,
        title=f"{pollutant} Trend — {selected_node}"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Daily Average Readings")

    daily = (
        node_history
        .set_index("Timestamp")
        .resample("D")[["PM2.5", "PM10", "Gas Index"]]
        .mean()
        .reset_index()
    )

    st.dataframe(
        daily.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Statistical Summary")

    st.dataframe(
        node_history[
            ["PM2.5", "PM10", "Gas Index", "Temperature", "Humidity"]
        ].describe().round(2),
        use_container_width=True
    )


# ---------------------------------------------------------
# TAB 4: ALERTS
# ---------------------------------------------------------

with tabs[3]:
    st.subheader("🔔 Pollution Alert Center")

    st.write(
        f"PM2.5 threshold: **{pm25_threshold} µg/m³**"
    )
    st.write(f"Gas index threshold: **{gas_threshold}**")

    if len(high_pollution_nodes) > 0:
        for _, row in high_pollution_nodes.iterrows():
            st.error(
                f"⚠️ {row['Location']} ({row['Node ID']}) — "
                f"PM2.5: {row['PM2.5']} µg/m³ | "
                f"Gas index: {row['Gas Index']}"
            )
    else:
        st.success("No active threshold alerts.")

    st.subheader("Alert History")

    if st.session_state.alerts:
        alert_df = pd.DataFrame(st.session_state.alerts)
        st.dataframe(
            alert_df.sort_values("Timestamp", ascending=False),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Alert History",
            alert_df.to_csv(index=False),
            file_name="air_quality_alerts.csv",
            mime="text/csv"
        )
    else:
        st.info(
            "No alert events recorded yet. Generate new readings "
            "to test the alert mechanism."
        )

    if st.button("Clear Alert History"):
        st.session_state.alerts = []
        st.rerun()


# ---------------------------------------------------------
# TAB 5: FORECASTING
# ---------------------------------------------------------

with tabs[4]:
    st.subheader("🧠 Pollution Trend Forecast")

    st.info(
        "This demonstration uses a simple linear regression trend "
        "on simulated historical data. It is not a trained TinyML "
        "or TensorFlow Lite model and should not be used for public "
        "health decisions."
    )

    forecast_node = st.selectbox(
        "Choose node for forecasting",
        latest["Node ID"].tolist(),
        key="forecast_node"
    )

    forecast_parameter = st.selectbox(
        "Choose parameter to forecast",
        ["PM2.5", "PM10"],
        key="forecast_parameter"
    )

    forecast_history = (
        history[history["Node ID"] == forecast_node]
        .sort_values("Timestamp")
        .tail(48)
        .copy()
    )

    forecast_history["Hour"] = (
        forecast_history["Timestamp"]
        - forecast_history["Timestamp"].min()
    ).dt.total_seconds() / 3600

    if len(forecast_history) >= 3:
        x = forecast_history["Hour"].to_numpy()
        y = forecast_history[forecast_parameter].to_numpy()

        slope, intercept = np.polyfit(x, y, 1)

        future_x = np.arange(
            x.max() + 1,
            x.max() + 7
        )

        future_y = slope * future_x + intercept
        future_y = np.maximum(future_y, 0)

        future_times = [
            forecast_history["Timestamp"].max()
            + timedelta(hours=int(i))
            for i in range(1, 7)
        ]

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=forecast_history["Timestamp"],
            y=y,
            mode="lines+markers",
            name="Historical readings"
        ))

        fig.add_trace(go.Scatter(
            x=future_times,
            y=future_y,
            mode="lines+markers",
            line=dict(dash="dash"),
            name="Illustrative trend forecast"
        ))

        fig.update_layout(
            title=f"{forecast_parameter} — 6-hour trend demonstration",
            xaxis_title="Time",
            yaxis_title=forecast_parameter
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write(
            "Estimated value after 6 hours:",
            f"**{future_y[-1]:.1f}**"
        )
    else:
        st.warning("Not enough historical data for a trend estimate.")


# ---------------------------------------------------------
# TAB 6: SENSOR HEALTH
# ---------------------------------------------------------

with tabs[5]:
    st.subheader("⚙️ Simulated Sensor Health & Maintenance")

    st.info(
        "These are demonstration statuses. No physical sensor "
        "diagnostics or calibration checks are being performed."
    )

    health_data = []

    for node in NODES:
        health_data.append({
            "Node ID": node["node_id"],
            "Location": node["location"],
            "Connection Status": "Simulated Online",
            "Sensor Status": "Demo Operational",
            "Calibration Status": "Not Physically Verified",
            "Maintenance Status": "Demo Record"
        })

    st.dataframe(
        pd.DataFrame(health_data),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Calibration Concept")

    st.write(
        "A real monitoring system should compare sensor readings "
        "with a trusted reference instrument and apply validated "
        "correction methods where appropriate."
    )

    reference_value = st.number_input(
        "Illustrative reference PM2.5 value (µg/m³)",
        min_value=0.0,
        max_value=1000.0,
        value=40.0
    )

    sensor_value = st.number_input(
        "Illustrative sensor PM2.5 value (µg/m³)",
        min_value=0.0,
        max_value=1000.0,
        value=45.0
    )

    difference = sensor_value - reference_value

    st.metric(
        "Illustrative sensor difference",
        f"{difference:.1f} µg/m³"
    )

    st.caption(
        "This comparison is educational only; it does not calibrate "
        "a real sensor."
    )


# ---------------------------------------------------------
# TAB 7: DATA EXPLORER
# ---------------------------------------------------------

with tabs[6]:
    st.subheader("📁 Historical Data Explorer")

    st.write(
        "Explore simulated readings collected by all monitoring nodes."
    )

    node_filter = st.selectbox(
        "Filter by node",
        ["All Nodes"] + latest["Node ID"].tolist(),
        key="data_node_filter"
    )

    filtered_data = history.copy()

    if node_filter != "All Nodes":
        filtered_data = filtered_data[
            filtered_data["Node ID"] == node_filter
        ]

    st.dataframe(
        filtered_data.sort_values("Timestamp", ascending=False),
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_data.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Historical Data (CSV)",
        data=csv_data,
        file_name="air_quality_monitoring_data.csv",
        mime="text/csv",
        use_container_width=True
    )

    json_data = filtered_data.copy()
    json_data["Timestamp"] = (
        json_data["Timestamp"].astype(str)
    )

    json_output = json.dumps(
        json_data.to_dict(orient="records"),
        indent=4
    )

    st.download_button(
        label="⬇️ Download Data (JSON)",
        data=json_output,
        file_name="air_quality_monitoring_data.json",
        mime="application/json",
        use_container_width=True
    )

    st.subheader("Simulated IoT JSON Payload")

    sample = latest.iloc[0]

    payload = {
        "node_id": sample["Node ID"],
        "location": sample["Location"],
        "timestamp": str(sample["Timestamp"]),
        "pm25": float(sample["PM2.5"]),
        "pm10": float(sample["PM10"]),
        "gas_index": float(sample["Gas Index"]),
        "temperature": float(sample["Temperature"]),
        "humidity": float(sample["Humidity"])
    }

    st.code(
        json.dumps(payload, indent=4),
        language="json"
    )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("---")

st.caption(
    "IoT-Based Air Quality
