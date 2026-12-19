
import json
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Air Quality Monitoring Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 IoT-Based Air Quality & Pollution Monitoring")
st.caption(
    "A simulated multi-node air quality monitoring system "
    "built using Python and Streamlit."
)


# --------------------------------------------------
# 2. SENSOR NODE CONFIGURATION
# --------------------------------------------------

NODES = [
    {
        "id": "NODE-01",
        "name": "Main Entrance",
        "x": 1,
        "y": 3
    },
    {
        "id": "NODE-02",
        "name": "College Campus",
        "x": 2,
        "y": 2
    },
    {
        "id": "NODE-03",
        "name": "Parking Area",
        "x": 3,
        "y": 3
    },
    {
        "id": "NODE-04",
        "name": "Industrial Zone",
        "x": 4,
        "y": 1
    }
]

NODE_NAMES = {
    node["id"]: node["name"] for node in NODES
}


# --------------------------------------------------
# 3. AIR QUALITY CLASSIFICATION
# --------------------------------------------------

def calculate_sub_index(value, pollutant):
    """
    Simplified educational particulate sub-index.
    This is not an official CPCB AQI calculation.
    """

    if pollutant == "PM2.5":
        breakpoints = [
            (0, 30, 0, 50),
            (31, 60, 51, 100),
            (61, 90, 101, 200),
            (91, 120, 201, 300),
            (121, 250, 301, 400),
            (251, 500, 401, 500)
        ]
    else:
        breakpoints = [
            (0, 50, 0, 50),
            (51, 100, 51, 100),
            (101, 250, 101, 200),
            (251, 350, 201, 300),
            (351, 430, 301, 400),
            (431, 600, 401, 500)
        ]

    value = max(0, float(value))

    for low, high, index_low, index_high in breakpoints:
        if low <= value <= high:
            result = (
                (index_high - index_low)
                / (high - low)
            ) * (value - low) + index_low

            return round(result)

    return 500


def get_aqi_category(index):
    if index <= 50:
        return "Good"
    elif index <= 100:
        return "Satisfactory"
    elif index <= 200:
        return "Moderately Polluted"
    elif index <= 300:
        return "Poor"
    elif index <= 400:
        return "Very Poor"
    else:
        return "Severe"


# --------------------------------------------------
# 4. SIMULATED SENSOR DATA GENERATION
# --------------------------------------------------

def generate_reading(node, timestamp=None):

    if timestamp is None:
        timestamp = datetime.now()

    pm25 = round(float(np.random.uniform(10, 180)), 2)
    pm10 = round(float(np.random.uniform(20, 300)), 2)
    gas_index = round(float(np.random.uniform(50, 400)), 2)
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
        "Category": get_aqi_category(particulate_index)
    }


# --------------------------------------------------
# 5. INITIAL HISTORICAL DATA
# --------------------------------------------------

def create_initial_history():

    records = []
    current_time = datetime.now()

    for node in NODES:

        for hour in range(48, 0, -1):

            timestamp = current_time - timedelta(hours=hour)

            reading = generate_reading(
                node,
                timestamp
            )

            records.append(reading)

    return pd.DataFrame(records)


if "history" not in st.session_state:
    st.session_state.history = create_initial_history()

if "alerts" not in st.session_state:
    st.session_state.alerts = []


# --------------------------------------------------
# 6. SIDEBAR CONTROLS
# --------------------------------------------------

st.sidebar.title("⚙️ Monitoring Controls")

st.sidebar.subheader("Alert Thresholds")

pm25_threshold = st.sidebar.slider(
    "PM2.5 Threshold (µg/m³)",
    min_value=25,
    max_value=250,
    value=100
)

gas_threshold = st.sidebar.slider(
    "Gas Index Threshold",
    min_value=50,
    max_value=500,
    value=250
)

st.sidebar.divider()

if st.sidebar.button(
    "🔄 Generate New Sensor Readings",
    use_container_width=True
):

    new_records = []

    for node in NODES:

        reading = generate_reading(node)
        new_records.append(reading)

        if reading["PM2.5"] > pm25_threshold:

            st.session_state.alerts.append({
                "Timestamp": reading["Timestamp"],
                "Node": reading["Location"],
                "Parameter": "PM2.5",
                "Value": reading["PM2.5"],
                "Message": "PM2.5 level exceeded the configured threshold."
            })

        if reading["Gas Index"] > gas_threshold:

            st.session_state.alerts.append({
                "Timestamp": reading["Timestamp"],
                "Node": reading["Location"],
                "Parameter": "Gas Index",
                "Value": reading["Gas Index"],
                "Message": "Gas index exceeded the configured threshold."
            })

    new_df = pd.DataFrame(new_records)

    st.session_state.history = pd.concat(
        [st.session_state.history, new_df],
        ignore_index=True
    )

    st.success("New simulated sensor readings generated.")
    st.rerun()


if st.sidebar.button(
    "🗑️ Reset Monitoring Data",
    use_container_width=True
):

    st.session_state.history = create_initial_history()
    st.session_state.alerts = []

    st.rerun()


st.sidebar.info(
    "This dashboard uses simulated data. "
    "It is not connected to physical sensors."
)


# --------------------------------------------------
# 7. PREPARE LATEST DATA
# --------------------------------------------------

history = st.session_state.history.copy()

history["Timestamp"] = pd.to_datetime(
    history["Timestamp"]
)

latest = (
    history.sort_values("Timestamp")
    .groupby("Node ID")
    .tail(1)
    .reset_index(drop=True)
)

average_pm25 = latest["PM2.5"].mean()
average_pm10 = latest["PM10"].mean()
average_temperature = latest["Temperature"].mean()
average_humidity = latest["Humidity"].mean()

average_index = latest["Particulate Index"].mean()


# --------------------------------------------------
# 8. DASHBOARD TABS
# --------------------------------------------------

tabs = st.tabs([
    "📊 Overview",
    "📍 Multi-Node Network",
    "📈 Analytics",
    "🚨 Alerts",
    "🔮 Forecasting",
    "🛠️ Sensor Health",
    "📁 Data Explorer"
])


# --------------------------------------------------
# TAB 1: OVERVIEW
# --------------------------------------------------

with tabs[0]:

    st.subheader("Air Quality Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average PM2.5",
        f"{average_pm25:.1f} µg/m³"
    )

    col2.metric(
        "Average PM10",
        f"{average_pm10:.1f} µg/m³"
    )

    col3.metric(
        "Temperature",
        f"{average_temperature:.1f} °C"
    )

    col4.metric(
        "Humidity",
        f"{average_humidity:.1f}%"
    )

    st.divider()

    col5, col6 = st.columns(2)

    col5.metric(
        "Monitoring Nodes",
        len(NODES)
    )

    col6.metric(
        "Average Particulate Index",
        f"{average_index:.0f}"
    )

    st.subheader("Latest Sensor Readings")

    display_columns = [
        "Node ID",
        "Location",
        "PM2.5",
        "PM10",
        "Gas Index",
        "Temperature",
        "Humidity",
        "Particulate Index",
        "Category"
    ]

    st.dataframe(
        latest[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Air Quality Category Distribution")

    category_counts = latest["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Number of Nodes"]

    fig = px.pie(
        category_counts,
        names="Category",
        values="Number of Nodes",
        title="Current Category Distribution",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "The particulate index is an educational indicator, "
        "not an official CPCB AQI result."
    )


# --------------------------------------------------
# TAB 2: MULTI-NODE NETWORK
# --------------------------------------------------

with tabs[1]:

    st.subheader("Multi-Node Monitoring Network")

    st.write(
        "The following diagram represents four simulated "
        "monitoring locations in a sample environment."
    )

    network_df = pd.DataFrame(NODES)

    network_df = network_df.merge(
        latest[["Node ID", "PM2.5", "Particulate Index"]],
        left_on="id",
        right_on="Node ID",
        how="left"
    )

    fig = px.scatter(
        network_df,
        x="x",
        y="y",
        color="Particulate Index",
        size="PM2.5",
        text="name",
        hover_name="id",
        color_continuous_scale="RdYlGn_r",
        title="Illustrative Sensor Node Network"
    )

    fig.update_traces(
        textposition="top center"
    )

    fig.update_layout(
        xaxis_title="Illustrative X Position",
        yaxis_title="Illustrative Y Position",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "This is a schematic visualization, not a real GPS map. "
        "Node positions are illustrative."
    )

    st.subheader("Node Details")

    for node in NODES:

        node_data = latest[
            latest["Node ID"] == node["id"]
        ]

        if not node_data.empty:

            reading = node_data.iloc[0]

            with st.expander(
                f'{node["id"]} - {node["name"]}'
            ):

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "PM2.5",
                    f'{reading["PM2.5"]:.1f}'
                )

                c2.metric(
                    "PM10",
                    f'{reading["PM10"]:.1f}'
                )

                c3.metric(
                    "Gas Index",
                    f'{reading["Gas Index"]:.1f}'
                )


# --------------------------------------------------
# TAB 3: ANALYTICS
# --------------------------------------------------

with tabs[2]:

    st.subheader("Historical Air Quality Analytics")

    selected_node = st.selectbox(
        "Select Monitoring Node",
        options=["All Nodes"] + [
            node["id"] for node in NODES
        ]
    )

    if selected_node == "All Nodes":
        analytics_df = history.copy()
    else:
        analytics_df = history[
            history["Node ID"] == selected_node
        ].copy()

    parameter = st.selectbox(
        "Select Parameter",
        options=[
            "PM2.5",
            "PM10",
            "Gas Index",
            "Temperature",
            "Humidity",
            "Particulate Index"
        ]
    )

    fig = px.line(
        analytics_df.sort_values("Timestamp"),
        x="Timestamp",
        y=parameter,
        color="Location",
        markers=True,
        title=f"{parameter} Trend Over Time"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Daily Average Readings")

    analytics_df["Date"] = (
        analytics_df["Timestamp"].dt.date
    )

    daily_data = (
        analytics_df.groupby(
            ["Date", "Location"]
        )[parameter]
        .mean()
        .reset_index()
    )

    fig2 = px.bar(
        daily_data,
        x="Date",
        y=parameter,
        color="Location",
        barmode="group",
        title=f"Daily Average {parameter}"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Statistical Summary")

    st.dataframe(
        analytics_df[[
            "PM2.5",
            "PM10",
            "Gas Index",
            "Temperature",
            "Humidity"
        ]].describe().round(2),
        use_container_width=True
    )


# --------------------------------------------------
# TAB 4: ALERT MANAGEMENT
# --------------------------------------------------

with tabs[3]:

    st.subheader("🚨 Pollution Alert Center")

    st.write(
        "Alerts are generated when new simulated readings "
        "cross the thresholds configured in the sidebar."
    )

    current_alerts = []

    for _, reading in latest.iterrows():

        if reading["PM2.5"] > pm25_threshold:

            current_alerts.append({
                "Node": reading["Location"],
                "Parameter": "PM2.5",
                "Value": reading["PM2.5"],
                "Threshold": pm25_threshold
            })

        if reading["Gas Index"] > gas_threshold:

            current_alerts.append({
                "Node": reading["Location"],
                "Parameter": "Gas Index",
                "Value": reading["Gas Index"],
                "Threshold": gas_threshold
            })

    if current_alerts:

        st.warning(
            f"{len(current_alerts)} current threshold alert(s) detected."
        )

        st.dataframe(
            pd.DataFrame(current_alerts),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success(
            "No current threshold violations detected."
        )

    st.divider()

    st.subheader("Alert History")

    if st.session_state.alerts:

        alert_df = pd.DataFrame(
            st.session_state.alerts
        )

        st.dataframe(
            alert_df,
            use_container_width=True,
            hide_index=True
        )

        alert_csv = alert_df.to_csv(index=False)

        st.download_button(
            "⬇️ Download Alert History",
            data=alert_csv,
            file_name="air_quality_alerts.csv",
            mime="text/csv"
        )

        if st.button("Clear Alert History"):

            st.session_state.alerts = []
            st.rerun()

    else:

        st.info(
            "No historical alerts have been recorded yet. "
            "Generate new readings to test the alert system."
        )

    st.caption(
        "Alerts are displayed inside this dashboard only. "
        "No SMS, email, or external notification service is connected."
    )


# --------------------------------------------------
# TAB 5: FORECASTING
# --------------------------------------------------

with tabs[4]:

    st.subheader("🔮 Air Quality Trend Forecasting")

    forecast_node = st.selectbox(
        "Choose Node for Forecast",
        options=[node["id"] for node in NODES],
        key="forecast_node"
    )

    forecast_parameter = st.selectbox(
        "Choose Forecast Parameter",
        options=["PM2.5", "PM10", "Gas Index"],
        key="forecast_parameter"
    )

    forecast_data = history[
        history["Node ID"] == forecast_node
    ].sort_values("Timestamp").tail(48).copy()

    if len(forecast_data) >= 3:

        forecast_data["Time Number"] = np.arange(
            len(forecast_data)
        )

        x = forecast_data["Time Number"].to_numpy()
        y = forecast_data[forecast_parameter].to_numpy()

        slope, intercept = np.polyfit(x, y, 1)

        future_x = np.arange(
            len(forecast_data),
            len(forecast_data) + 6
        )

        predicted_values = (
            slope * future_x + intercept
        )

        predicted_values = np.maximum(
            predicted_values,
            0
        )

        future_times = [
            forecast_data["Timestamp"].max()
            + timedelta(hours=i)
            for i in range(1, 7)
        ]

        actual_df = pd.DataFrame({
            "Timestamp": forecast_data["Timestamp"],
            "Value": y,
            "Type": "Historical"
        })

        predicted_df = pd.DataFrame({
            "Timestamp": future_times,
            "Value": predicted_values,
            "Type": "Illustrative Forecast"
        })

        combined_df = pd.concat(
            [actual_df, predicted_df],
            ignore_index=True
        )

        fig = px.line(
            combined_df,
            x="Timestamp",
            y="Value",
            color="Type",
            markers=True,
            title=f"{forecast_parameter} - Historical and Forecast Trend"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Next Six Hours: Illustrative Forecast")

        forecast_table = pd.DataFrame({
            "Forecast Time": future_times,
            "Predicted Value": np.round(
                predicted_values, 2
            )
        })

        st.dataframe(
            forecast_table,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "Not enough historical data to generate a forecast."
        )

    st.info(
        "Forecasting uses simple linear regression on simulated readings. "
        "It is an educational demonstration, not a validated prediction "
        "system or a TinyML model."
    )


# --------------------------------------------------
# TAB 6: SENSOR HEALTH
# --------------------------------------------------

with tabs[5]:

    st.subheader("🛠️ Sensor Health Monitoring")

    st.write(
        "This section demonstrates how a monitoring platform "
        "could display sensor status and calibration comparisons."
    )

    health_records = []

    for index, node in enumerate(NODES):

        status = (
            "Online" if index != 3 else "Needs Inspection"
        )

        health_records.append({
            "Node ID": node["id"],
            "Location": node["name"],
            "Connection Status": status,
            "Battery Level": np.random.randint(65, 100),
            "Signal Strength": np.random.randint(60, 100),
            "Sensor Status": (
                "Normal" if status == "Online"
                else "Check Sensor"
            )
        })

    health_df = pd.DataFrame(health_records)

    st.dataframe(
        health_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Illustrative Calibration Comparison")

    calibration_node = st.selectbox(
        "Select Node for Calibration Demo",
        options=[node["id"] for node in NODES],
        key="calibration_node"
    )

    calibration_reading = latest[
        latest["Node ID"] == calibration_node
    ].iloc[0]

    measured_value = float(
        calibration_reading["PM2.5"]
    )

    reference_value = st.number_input(
        "Enter Illustrative Reference PM2.5 Value",
        min_value=0.0,
        max_value=500.0,
        value=float(measured_value),
        step=1.0
    )

    difference = measured_value - reference_value

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Simulated Sensor Reading",
        f"{measured_value:.2f}"
    )

    c2.metric(
        "Reference Value",
        f"{reference_value:.2f}"
    )

    c3.metric(
        "Difference",
        f"{difference:.2f}"
    )

    st.caption(
        "This is only a calibration concept demonstration. "
        "No physical sensor calibration is performed."
    )


# --------------------------------------------------
# TAB 7: DATA EXPLORER
# --------------------------------------------------

w
