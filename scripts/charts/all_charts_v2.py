import re
import pandas as pd
import matplotlib.pyplot as plt

BASE = "/home/hemin/smartcity_project"

def norm(name):
    return re.sub(r"[^a-z0-9]+", "", str(name).lower())

def normalize_df(df):
    df.columns = [norm(c) for c in df.columns]
    return df

# =========================
# CITY HOUR DATASET
# =========================
city_hour = normalize_df(pd.read_csv(f"{BASE}/datasets/city_hour.csv"))

if "datetime" in city_hour.columns:
    city_hour["datetime"] = pd.to_datetime(city_hour["datetime"], errors="coerce")
    city_hour["hour"] = city_hour["datetime"].dt.hour

if "hour" in city_hour.columns and "aqi" in city_hour.columns:
    hourly = city_hour.groupby("hour")["aqi"].mean()

    plt.figure(figsize=(10,5))
    hourly.plot(marker="o")
    plt.title("Hourly AQI Trend")
    plt.xlabel("Hour")
    plt.ylabel("Average AQI")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"{BASE}/charts/hourly_aqi_trend.png")
    plt.close()

    plt.figure(figsize=(10,5))
    hourly.plot(kind="bar")
    plt.title("Peak Pollution Hour")
    plt.xlabel("Hour")
    plt.ylabel("Average AQI")
    plt.tight_layout()
    plt.savefig(f"{BASE}/charts/peak_pollution_hour.png")
    plt.close()

# =========================
# STATION DAY DATASET
# =========================
station_day = normalize_df(pd.read_csv(f"{BASE}/datasets/station_day.csv"))

if "stationid" in station_day.columns and "aqi" in station_day.columns:
    top = station_day.groupby("stationid")["aqi"].mean().sort_values(ascending=False).head(10)

    plt.figure(figsize=(10,5))
    top.plot(kind="bar")
    plt.title("Top Polluted Stations")
    plt.xlabel("Station ID")
    plt.ylabel("Average AQI")
    plt.tight_layout()
    plt.savefig(f"{BASE}/charts/top_polluted_stations.png")
    plt.close()

# =========================
# STATIONS DATASET
# =========================
stations = normalize_df(pd.read_csv(f"{BASE}/datasets/stations.csv"))

if "state" in stations.columns:
    state = stations.groupby("state").size().sort_values(ascending=False).head(15)

    plt.figure(figsize=(10,5))
    state.plot(kind="bar")
    plt.title("State-wise Station Count")
    plt.xlabel("State")
    plt.ylabel("Stations")
    plt.tight_layout()
    plt.savefig(f"{BASE}/charts/state_station_count.png")
    plt.close()

print("✅ All charts generated successfully")
