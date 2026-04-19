import matplotlib.pyplot as plt

# -----------------------------
# chart 1 : model metrics
# -----------------------------
metrics = {
    "Traffic Acc": 98.64,
    "AQI Class": 81.93,
    "AQI R2": 94.18,
    "AQI RMSE": 22.31
}

plt.figure(figsize=(10,5))
plt.bar(metrics.keys(), metrics.values())
plt.title("Model Performance Metrics")
plt.ylabel("Score")
plt.tight_layout()
plt.savefig("/home/hemin/smartcity_project/charts/model_metrics.png")
plt.close()

# -----------------------------
# chart 2 : anomaly summary
# -----------------------------
labels = ["Traffic", "AQI"]
vals = [599, 654]

plt.figure(figsize=(8,5))
plt.bar(labels, vals)
plt.title("Anomaly Detection Summary")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("/home/hemin/smartcity_project/charts/anomaly_summary.png")
plt.close()

# -----------------------------
# chart 3 : system comparison
# -----------------------------
eng = ["MapReduce", "Spark RDD", "Spark SQL", "ML Models"]
jobs = [5,5,12,5]

plt.figure(figsize=(10,5))
plt.bar(eng, jobs)
plt.title("System Module Comparison")
plt.ylabel("Jobs / Modules")
plt.tight_layout()
plt.savefig("/home/hemin/smartcity_project/charts/system_comparison.png")
plt.close()

print("done")
