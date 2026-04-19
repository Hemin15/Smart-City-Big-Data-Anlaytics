import streamlit as st
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "charts"

st.set_page_config(
    page_title="Smart City Analytics",
    page_icon="🚦",
    layout="wide"
)

def show_img(name):
    img = BASE / name
    if img.exists():
        st.image(str(img), width="content")
    else:
        st.warning(f"{name} not found")

st.sidebar.title("🚦 Smart City Analytics")
page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "Traffic Analytics",
        "Pollution Analytics",
        "Station Analytics",
        "Machine Learning",
        "Streaming Alerts",
        "SQL Insights",
        "Architecture"
    ]
)

st.title("🚦 Smart City Big Data Analytics Platform")
st.caption("Real-Time Smart City Analytics and Predictive Intelligence System")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Datasets", "6")
m2.metric("SQL Queries", "12")
m3.metric("ML Modules", "5")
m4.metric("Charts", "12+")

st.divider()

if page == "Overview":
    st.subheader("Project Summary")
    st.write(
        "This platform analyzes urban traffic and pollution data using Hadoop, Spark, "
        "and machine learning to support smart city decision-making."
    )

    c1, c2, c3 = st.columns(3)
    c1.success("Distributed Storage")
    c2.success("Fast Analytics")
    c3.success("Predictive Intelligence")

    st.write("""
- HDFS for storage
- MapReduce for batch processing
- Spark RDD and Spark SQL for analytics
- MLlib for prediction and anomaly detection
- Structured Streaming for live alerts
""")

elif page == "Traffic Analytics":
    st.subheader("Traffic Intelligence")
    left, right = st.columns(2)
    with left:
        show_img("traffic_by_hour.png")
    with right:
        show_img("weather_speed.png")

elif page == "Pollution Analytics":
    st.subheader("Pollution Intelligence")
    c1, c2 = st.columns(2)
    with c1:
        show_img("top_polluted_cities.png")
        show_img("aqi_bucket.png")
    with c2:
        show_img("hourly_aqi_trend.png")
        show_img("peak_pollution_hour.png")

elif page == "Station Analytics":
    st.subheader("Station-Level Insights")
    c1, c2 = st.columns(2)
    with c1:
        show_img("top_polluted_stations.png")
    with c2:
        show_img("state_station_count.png")

elif page == "Machine Learning":
    st.subheader("Machine Learning Results")

    a, b, c = st.columns(3)
    a.metric("Traffic Accuracy", "98.64%")
    b.metric("Traffic F1", "98.63%")
    c.metric("AQI Classification", "81.93%")

    d, e, f = st.columns(3)
    d.metric("AQI RMSE", "22.31")
    e.metric("AQI MAE", "15.04")
    f.metric("AQI R²", "0.94")

    st.write("Feature importance for traffic prediction:")
    show_img("feature_importance.png")

    c1, c2 = st.columns(2)
    with c1:
        show_img("model_metrics.png")
    with c2:
        show_img("anomaly_summary.png")

elif page == "Streaming Alerts":
    st.subheader("Streaming Alert Logic")

    s1, s2, s3 = st.columns(3)
    s1.error("HIGH ALERT")
    s2.warning("MEDIUM ALERT")
    s3.success("NORMAL FLOW")

    st.write("""
- HIGH ALERT → Vehicle_Count >= 300
- MEDIUM ALERT → Vehicle_Count >= 200
- NORMAL FLOW → Vehicle_Count < 200
""")

elif page == "SQL Insights":
    st.subheader("Key SQL Findings")

    i1, i2 = st.columns(2)
    with i1:
        st.info("Peak Pollution Hour: 17:00")
        st.info("Most Polluted City: Ahmedabad")
    with i2:
        st.info("Top Station: DL001")
        st.info("Most Stations State: Delhi")

elif page == "Architecture":
    st.subheader("System Workflow")
    st.code("""
Data Sources
↓
HDFS
↓
MapReduce
↓
Spark RDD
↓
Spark SQL / DataFrames
↓
MLlib
↓
Structured Streaming
↓
Dashboard
""")

st.divider()
st.success("Smart City Decision Support System Active")
