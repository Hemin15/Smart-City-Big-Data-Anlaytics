import pandas as pd
import matplotlib.pyplot as plt

# load datasets
traffic = pd.read_csv("/home/hemin/smartcity_project/datasets/traffic_data.csv")
aqi = pd.read_csv("/home/hemin/smartcity_project/datasets/air_quality_data.csv")

# ---------- 1. TRAFFIC BY HOUR ----------
traffic['hour'] = pd.to_datetime(traffic['Timestamp']).dt.hour
hourly = traffic.groupby('hour')['Vehicle_Count'].sum()

plt.figure()
hourly.plot(kind='bar')
plt.title("Traffic by Hour")
plt.savefig("/home/hemin/smartcity_project/charts/traffic_by_hour.png")

# ---------- 2. WEATHER VS SPEED ----------
weather_speed = traffic.groupby('Weather_Condition')['Traffic_Speed_kmh'].mean()

plt.figure()
weather_speed.plot(kind='bar')
plt.title("Weather vs Avg Speed")
plt.savefig("/home/hemin/smartcity_project/charts/weather_speed.png")

# ---------- 3. TOP POLLUTED CITIES ----------
top_cities = aqi.groupby('City')['AQI'].mean().sort_values(ascending=False).head(10)

plt.figure()
top_cities.plot(kind='bar')
plt.title("Top Polluted Cities")
plt.savefig("/home/hemin/smartcity_project/charts/top_polluted_cities.png")

# ---------- 4. AQI BUCKET DISTRIBUTION ----------
bucket_dist = aqi['AQI_Bucket'].value_counts()

plt.figure()
bucket_dist.plot(kind='bar')
plt.title("AQI Bucket Distribution")
plt.savefig("/home/hemin/smartcity_project/charts/aqi_bucket.png")

print("✅ All charts generated successfully")
