import streamlit as st
from PIL import Image

st.title("🚦 Smart City Analytics Dashboard")

st.header("Traffic Insights")
st.image("/home/hemin/smartcity_project/charts/traffic_by_hour.png")

st.header("Weather Impact")
st.image("/home/hemin/smartcity_project/charts/weather_speed.png")

st.header("Pollution Insights")
st.image("/home/hemin/smartcity_project/charts/top_polluted_cities.png")

st.header("AQI Distribution")
st.image("/home/hemin/smartcity_project/charts/aqi_bucket.png")

st.success("System: Data-driven smart city decision platform")
