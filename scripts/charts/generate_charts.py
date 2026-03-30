import pandas as pd
import matplotlib.pyplot as plt

# load dataset
df = pd.read_csv("/home/hemin/smartcity_project/datasets/traffic_data.csv")

# extract hour
df['hour'] = pd.to_datetime(df['Timestamp']).dt.hour

# aggregate
hourly = df.groupby('hour')['Vehicle_Count'].sum()

# plot
plt.figure()
hourly.plot(kind='bar')
plt.title("Traffic by Hour")
plt.xlabel("Hour")
plt.ylabel("Vehicle Count")

# save
plt.savefig("/home/hemin/smartcity_project/charts/traffic_by_hour.png")

print("✅ Chart saved at charts/traffic_by_hour.png")
