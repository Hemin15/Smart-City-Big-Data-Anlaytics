from pyspark.sql import SparkSession
from pyspark.sql.functions import col, mean, stddev

spark = SparkSession.builder.appName("AQI Anomaly").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
    header=True, inferSchema=True
)

df = df.withColumnRenamed("PM2.5","PM25").dropna()

stats = df.select(
    mean("AQI").alias("mean"),
    stddev("AQI").alias("std")
).collect()[0]

lower = stats["mean"] - 1.5 * stats["std"]
upper = stats["mean"] + 1.5 * stats["std"]

anomalies = df.filter((col("AQI") > upper) | (col("AQI") < lower))

print("AQI ANOMALIES:")
anomalies.select("City","AQI","AQI_Bucket").show(20)

print("TOTAL:", anomalies.count())

spark.stop()