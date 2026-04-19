import matplotlib.pyplot as plt

features = {
"Vehicle_Count":39.5,
"Road_Occupancy":23.9,
"Traffic_Speed":22.9,
"Accident_Report":9.7,
"Others":4
}

plt.figure(figsize=(10,5))
plt.bar(features.keys(), features.values())
plt.title("Traffic Model Feature Importance")
plt.tight_layout()
plt.savefig("/home/hemin/smartcity_project/charts/feature_importance.png")
print("done")
