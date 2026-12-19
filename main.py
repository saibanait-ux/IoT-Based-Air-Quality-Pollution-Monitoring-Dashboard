
import json
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="IoT Air Quality Monitoring Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🌍 IoT-Based Air Quality & Pollution Monitoring")
st.caption(
    "An educational, simulated multi-node air-quality monitoring dashboard "
    "built with Python and Streamlit."
)


# ============================================================
# 2. NODE CONFIGURATION
# ============================================================
NODES = [
    {"id": "NODE-01", "name": "Main Entrance", "x": 1, "y": 3},
    {"id": "NODE-02", "name": "College Campus", "x": 2, "y": 2},
    {"id": "NODE-03", "name": "Parking Area", "x": 3, "y": 3},
    {"id": "NODE-04", "name": "Industrial Zone", "x": 4, "y": 1},
]


# ============================================================
# 3. INDICATIVE PARTICULATE INDEX
#    This is a simplified learning aid, NOT official CPCB AQI.
# ============================================================
def calculate_sub_index(value, pollutant):
    value = max(0.0, float(value))

    if pollutant == "PM2.5":
        breakpoints = [
            (0, 30, 0, 50),
            (31, 60, 51, 100),
            (61, 90, 101, 200),
            (91, 120, 201, 300),
            (121, 250, 301, 400),
            (251, 500, 401, 500),
        ]
    else:
        breakpoints = [
            (0, 50, 0, 50),
            (51, 100, 51, 100),
            (101, 250, 101, 200),
            (251, 350, 201, 300),
            (351, 430, 301, 400),
            (431, 600, 401, 500),
        ]

    for low, high, index_low, index_high in breakpoints:
        if low <= value <= high:
            result = index_low + (value - low) * (
                (index_high - index_low) / (high - low)
            )
            return int(round(result))

    return 500


def get_aqi_category(index_value):
    if index_value <= 50:
        return "Good"
    if index_value <= 100:
        return "Satisfactory"
    if index_value <= 200:
        return "Moderately Polluted"
    if index_value <= 300:
        return "Poor"
    if index_value <= 400:
        return "Very Poor"
    return "Severe"


# ============================================================
# 4. SIMULATED SENSOR READINGS
# ============================================================
def generate_reading(node, timestamp=None):
    if timestamp is None:
        timestamp = datetime.now()

    pm25 = round(float(np.random.uniform(8, 180)), 2)
    pm10 = round(float(np.random.uniform(15, 300)), 2)
    gas_index = round(float(np.random.uniform(40, 420)), 2)
    temperature = round(float(np.random.uniform(22, 40)), 2)
    humidity = round(float(np.random.uniform(30, 85)), 2)

    pm25_index = calculate_sub_index(pm25, "PM2.5")
    pm10_index = calculate_sub_index(pm10, "PM10")
    particulate_index = max(pm25_index, pm10_index)

    return {
        "Timestamp": timestamp,
        "Node ID": node["id"],
        "Location": node["name"],
        "PM2.5": pm25,
        "PM10": pm10,
        "Gas Index": gas_index,
        "Temperature": temperature,
        "Humidity": humidity,
        "Particulate Index": particulate_index,
        "Category": get_aqi_category(particulate_index),
    }


def create_initial_history():
    rows = []
    now = datetime.now()
    for node in NODES:
        for hours_ago in range(48, 0, -1):
            rows.append(
                generate_reading(
                    node,
                    now - timedelta(hours=hours_ago),
                )
            )
    return pd.DataFrame(rows)


# ============================================================
# 5. SESSION STATE
# ============================================================
if "history" not in st.session_state:
    st.session_state.history = create_initial_history()

if "alerts" not in st.session_state:
    st.session_state.alerts = []


# ============================================================
# 6. SIDEBAR CONTROLS
# ============================================================
st.sidebar.header("⚙️ Monitoring Controls")
st.sidebar.subheader("Alert Thresholds")

pm25_threshold = st.sidebar.slider(
    "PM2.5 Threshold (µg/m³)",
    min_value=25,
    max_value=250,
    value=100,
    step=5,
)

gas_threshold = st.sidebar.slider(
    "Gas Index Threshold",
    min_value=50,
    max_value=500,
    value=250,
    step=10,
)

st.sidebar.divider()

if st.sidebar.button("🔄 Generate New Sensor Readings", use_container_width=True):
    new_rows = []
    for node in NODES:
        reading = generate_reading(node)
        new_rows.append(reading)

        if reading["PM2.5"] > pm25_threshold:
            st.session_state.alerts.append(
                {
                    "Timestamp": reading["Timestamp"],
                    "Node": reading["Location"],
                    "Parameter": "PM2.5",
                    "Value": reading["PM2.5"],
                    "Threshold": pm25_threshold,
                    "Message": "PM2.5 exceeded the configured threshold.",
                }
            )

        if reading["Gas Index"] > gas_threshold:
            st.session_state.alerts.append(
                {
                    "Timestamp": reading["Timestamp"],
                    "Node": reading["Location"],
                    "Parameter": "Gas Index",
                    "Value": reading["Gas Index"],
                    "Threshold": gas_threshold,
                    "Message": "Gas index exceeded the configured threshold.",
                }
            )

    st.session_state.history = pd.concat(
        [st.session_state.history, pd.DataFrame(new_rows)],
        ignore_index=True,
    )
    st.sidebar.success("New simulated readings generated.")
    st.rerun()

if st.sidebar.button("🗑️ Reset Monitoring Data", use_container_width=True):
    st.session_state.history = create_initial_history()
    st.session_state.alerts = []
    st.rerun()

st.sidebar.info(
    "Simulation only: this dashboard is not connected to physical sensors."
)


# ============================================================
# 7. PREPARE DATA
# ============================================================
history = st.session_state.history.copy()
history["Timestamp"] = pd.to_datetime(history["Timestamp"])
latest = (
    history.sort_values("Timestamp")
    .groupby("Node ID", as_index=False)
    .tail(1)
    .sort_values("Node ID")
    .reset_index(drop=True)
)


# ============================================================
# 8. DASHBOARD TABS
# ============================================================
tab_overview, tab_network, tab_analytics, tab_alerts, tab_forecast, tab_health, tab_data = st.tabs(
    [
        "📊 Overview",
        "📍 Multi-Node Network",
        "📈 Analytics",
        "🚨 Alerts",
        "🔮 Forecasting",
        "🛠️ Sensor Health",
        "📁 Data Explorer",
    ]
)


# ============================================================
# TAB 1: OVERVIEW
# ============================================================
with tab_overview:
    st.subheader("Air Quality Overview")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Average PM2.5", f"{latest['PM2.5'].mean():.1f} µg/m³")
    col2.metric("Average PM10", f"{latest['PM10'].mean():.1f} µg/m³")
    col3.metric("Temperature", f"{latest['Temperature'].mean():.1f} °C")
    col4.metric("Humidity", f"{latest['Humidity'].mean():.1f}%")

    col5, col6 = st.columns(2)
    col5.metric("Monitoring Nodes", str(len(NODES)))
    col6.metric(
        "Average Particulate Index",
        f"{latest['Particulate Index'].mean():.0f}",
    )

    st.divider()
    st.subheader("Latest Sensor Readings")
    overview_columns = [
        "Node ID",
        "Location",
        "PM2.5",
        "PM10",
        "Gas Index",
        "Temperature",
        "Humidity",
        "Particulate Index",
        "Category",
    ]
    st.dataframe(
        latest[overview_columns],
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Current Particulate Category Distribution")
    category_counts = (
        latest["Category"].value_counts().rename_axis("Category").reset_index(name="Nodes")
    )
    category_fig = px.pie(
        category_counts,
        names="Category",
        values="Nodes",
        hole=0.45,
        title="Distribution Across Monitoring Nodes",
    )
    st.plotly_chart(category_fig, use_container_width=True)
    st.caption(
        "The particulate index is a simplified educational indicator, "
        "not an official CPCB AQI calculation."
    )


# ============================================================
# TAB 2: MULTI-NODE NETWORK
# ============================================================
with tab_network:
    st.subheader("Multi-Node Monitoring Network")
    st.write(
        "A schematic view of four simulated monitoring locations. "
        "Node positions are illustrative and are not GPS coordinates."
    )

    node_layout = pd.DataFrame(NODES)
    node_layout = node_layout.merge(
        latest[["Node ID", "PM2.5", "Particulate Index"]],
        left_on="id",
        right_on="Node ID",
        how="left",
    )
    network_fig = px.scatter(
        node_layout,
        x="x",
        y="y",
        color="Particulate Index",
        size="PM2.5",
        text="name",
        hover_name="id",
        color_continuous_scale="RdYlGn_r",
        title="Illustrative Sensor Node Network",
    )
    network_fig.update_traces(textposition="top center")
    network_fig.update_layout(
        xaxis_title="Illustrative X Position",
        yaxis_title="Illustrative Y Position",
        height=480,
    )
    st.plotly_chart(network_fig, use_container_width=True)

    st.subheader("Node Details")
    for node in NODES:
        node_rows = latest[latest["Node ID"] == node["id"]]
        if not node_rows.empty:
            row = node_rows.iloc[0]
            with st.expander(f"{node['id']} — {node['name']}"):
                c1, c2, c3 = st.columns(3)
                c1.metric("PM2.5", f"{row['PM2.5']:.1f} µg/m³")
                c2.metric("PM10", f"{row['PM10']:.1f} µg/m³")
                c3.metric("Gas Index", f"{row['Gas Index']:.1f}")


# ============================================================
# TAB 3: ANALYTICS
# ============================================================
with tab_analytics:
    st.subheader("Historical Air Quality Analytics")

    node_options = ["All Nodes"] + [node["id"] for node in NODES]
    selected_node = st.selectbox("Select Monitoring Node", node_options)
    parameter = st.selectbox(
        "Select Parameter",
        ["PM2.5", "PM10", "Gas Index", "Temperature", "Humidity", "Particulate Index"],
    )

    if selected_node == "All Nodes":
        analytics_df = history.copy()
    else:
        analytics_df = history[history["Node ID"] == selected_node].copy()

    analytics_df = analytics_df.sort_values("Timestamp")
    trend_fig = px.line(
        analytics_df,
        x="Timestamp",
        y=parameter,
        color="Location",
        markers=True,
        title=f"{parameter} Trend Over Time",
    )
    st.plotly_chart(trend_fig, use_container_width=True)

    analytics_df["Date"] = analytics_df["Timestamp"].dt.date
    daily_df = (
        analytics_df.groupby(["Date", "Location"], as_index=False)[parameter]
        .mean()
    )
    daily_fig = px.bar(
        daily_df,
        x="Date",
        y=parameter,
        color="Location",
        barmode="group",
        title=f"Daily Average {parameter}",
    )
    st.plotly_chart(daily_fig, use_container_width=True)

    st.subheader("Statistical Summary")
    summary_columns = ["PM2.5", "PM10", "Gas Index", "Temperature", "Humidity"]
    st.dataframe(
        analytics_df[summary_columns].describe().round(2),
        use_container_width=True,
    )


# ============================================================
# TAB 4: ALERTS
# ============================================================
with tab_alerts:
    st.subheader("🚨 Pollution Alert Center")
    st.write(
        "Current alerts compare the latest simulated reading at each node "
        "with the thresholds selected in the sidebar."
    )

    current_alerts = []
    for _, row in latest.iterrows():
        if row["PM2.5"] > pm25_threshold:
            current_alerts.append(
                {
                    "Node": row["Location"],
                    "Parameter": "PM2.5",
                    "Reading": row["PM2.5"],
                    "Threshold": pm25_threshold,
                }
            )
        if row["Gas Index"] > gas_threshold:
            current_alerts.append(
                {
                    "Node": row["Location"],
                    "Parameter": "Gas Index",
                    "Reading": row["Gas Index"],
                    "Threshold": gas_threshold,
                }
            )

    if current_alerts:
        st.warning(f"{len(current_alerts)} current threshold alert(s) detected.")
        st.dataframe(pd.DataFrame(current_alerts), use_container_width=True, hide_index=True)
    else:
        st.success("No current threshold violations detected.")

    st.divider()
    st.subheader("Alert History")
    if st.session_state.alerts:
        alert_df = pd.DataFrame(st.session_state.alerts)
        st.dataframe(alert_df, use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download Alert History (CSV)",
            data=alert_df.to_csv(index=False),
            file_name="air_quality_alert_history.csv",
            mime="text/csv",
        )
        if st.button("Clear Alert History"):
            st.session_state.alerts = []
            st.rerun()
    else:
        st.info(
            "No historical alerts recorded yet. Generate new readings "
            "to test the alert history."
        )

    st.caption(
        "Alerts are shown in this dashboard only. No SMS, email, or "
        "external notification service is connected."
    )


# ============================================================
# TAB 5: FORECASTING
# ============================================================
with tab_forecast:
    st.subheader("🔮 Air Quality Trend Forecasting")
    forecast_node = st.selectbox(
        "Choose Node",
        [node["id"] for node in NODES],
        key="forecast_node",
    )
    forecast_parameter = st.selectbox(
        "Choose Parameter",
        ["PM2.5", "PM10", "Gas Index"],
        key="forecast_parameter",
    )

    forecast_df = (
        history[history["Node ID"] == forecast_node]
        .sort_values("Timestamp")
        .tail(48)
        .copy()
    )

    if len(forecast_df) >= 3:
        forecast_df["Step"] = np.arange(len(forecast_df))
        x_values = forecast_df["Step"].to_numpy(dtype=float)
        y_values = forecast_df[forecast_parameter].to_numpy(dtype=float)
        slope, intercept = np.polyfit(x_values, y_values, 1)

        future_steps = np.arange(len(forecast_df), len(forecast_df) + 6)
        predicted = np.maximum(slope * future_steps + intercept, 0)
        future_times = [
            forecast_df["Timestamp"].max() + timedelta(hours=step)
            for step in range(1, 7)
        ]

        actual_plot = pd.DataFrame(
            {
                "Timestamp": forecast_df["Timestamp"],
                "Value": y_values,
                "Series": "Historical readings",
            }
        )
        predicted_plot = pd.DataFrame(
            {
                "Timestamp": future_times,
                "Value": predicted,
                "Series": "Illustrative forecast",
            }
        )
        plot_df = pd.concat([actual_plot, predicted_plot], ignore_index=True)

        forecast_fig = px.line(
            plot_df,
            x="Timestamp",
            y="Value",
            color="Series",
            markers=True,
            title=f"{forecast_parameter}: Historical and Forecast Trend",
        )
        st.plotly_chart(forecast_fig, use_container_width=True)

        st.subheader("Next Six Hours — Illustrative Forecast")
        forecast_table = pd.DataFrame(
            {
                "Forecast Time": future_times,
                "Predicted Value": np.round(predicted, 2),
            }
        )
        st.dataframe(forecast_table, use_container_width=True, hide_index=True)
    else:
        st.warning("Not enough historical data to create a forecast.")

    st.info(
        "This demonstration uses simple linear regression on synthetic data. "
        "It is not a validated air-quality prediction model or a TinyML system."
    )


# ============================================================
# TAB 6: SENSOR HEALTH
# ============================================================
with tab_health:
    st.subheader("🛠️ Sensor Health Monitoring")
    st.write(
        "Illustrative sensor-status information for a proposed monitoring network. "
        "These statuses are simulated, not readings from physical devices."
    )

    health_rows = []
    for index, node in enumerate(NODES):
        online = index != 3
        health_rows.append(
            {
                "Node ID": node["id"],
                "Location": node["name"],
                "Connection Status": "Online" if online else "Needs Inspection",
                "Battery Level (%)": int(np.random.randint(65, 100)),
                "Signal Strength (%)": int(np.random.randint(60, 100)),
                "Sensor Status": "Normal" if online else "Check Sensor",
            }
        )

    health_df = pd.DataFrame(health_rows)
    st.dataframe(health_df, use_container_width=True, hide_index=True)

    st.subheader("Illustrative Calibration Comparison")
    calibration_node = st.selectbox(
        "Select Node for Calibration Demonstration",
        [node["id"] for node in NODES],
        key="calibration_node",
    )
    measured = float(
        latest.loc[latest["Node ID"] == calibration_node, "PM2.5"].iloc[0]
    )
    reference = st.number_input(
        "Illustrative reference PM2.5 value (µg/m³)",
        min_value=0.0,
        max_value=500.0,
        value=round(measured, 2),
        step=1.0,
    )
    difference = measured - reference

    cal1, cal2, cal3 = st.columns(3)
    cal1.metric("Simulated Sensor Reading", f"{measured:.2f}")
    cal2.metric("Reference Value", f"{reference:.2f}")
    cal3.metric("Difference", f"{difference:.2f}")
    st.caption(
        "This is a conceptual comparison only; no physical sensor calibration "
        "or reference instrument is connected."
    )


# ============================================================
# TAB 7: DATA EXPLORER
# ============================================================
with tab_data:
    st.subheader("📁 Sensor Data Explorer")
    st.write("Filter, inspect, and export the simulated sensor readings.")

    data_node = st.selectbox(
        "Filter by Monitoring Node",
        ["All Nodes"] + [node["id"] for node in NODES],
        key="data_node",
    )

    if data_node == "All Nodes":
        export_df = history.copy()
    else:
        export_df = history[history["Node ID"] == data_node].copy()

    export_df = export_df.sort_values("Timestamp", ascending=False)
    st.metric("Total Records", len(export_df))
    st.dataframe(export_df, use_container_width=True, hide_index=True)

    csv_content = export_df.to_csv(index=False)
    st.download_button(
        "⬇️ Download Sensor Data (CSV)",
        data=csv_content,
        file_name="air_quality_sensor_data.csv",
        mime="text/csv",
        use_container_width=True,
    )

    json_df = export_df.copy()
    json_df["Timestamp"] = json_df["Timestamp"].astype(str)
    json_content = json.dumps
