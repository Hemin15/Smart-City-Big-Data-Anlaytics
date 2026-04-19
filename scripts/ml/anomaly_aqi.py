from pyspark.sql import SparkSession
from pyspark.sql.functions import col, mean, stddev

spark = SparkSession.builder.appName("AQI Anomaly").getOrCreate()

df = spark.read.csv(
"hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
header=True,
inferSchema=True
).dropna()

stats = df.groupBy("City").agg(
mean("AQI").alias("mean"),
stddev("AQI").alias("std")
)

df = df.join(stats,"City")

anomaly = df.filter(
(col("AQI") > col("mean")+1.5*col("std")) |
(col("AQI") < col("mean")-1.5*col("std"))
)

print("CITY-WISE AQI ANOMALIES")
anomaly.select("City","AQI","AQI_Bucket").show(20)
print("TOTAL:", anomaly.count())

spark.stop()
