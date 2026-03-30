from pyspark.sql import SparkSession
from pyspark.sql.functions import col, mean, stddev

spark = SparkSession.builder.appName("Traffic Anomaly").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/traffic/traffic_data.csv",
    header=True, inferSchema=True
).dropna()

stats = df.groupBy("Traffic_Condition").agg(
    mean("Vehicle_Count").alias("mean"),
    stddev("Vehicle_Count").alias("std")
)

df = df.join(stats, "Traffic_Condition")

df = df.withColumn("upper", col("mean") + 1.5 * col("std")) \
       .withColumn("lower", col("mean") - 1.5 * col("std"))

anomalies = df.filter(
    (col("Vehicle_Count") > col("upper")) |
    (col("Vehicle_Count") < col("lower"))
)

print("TRAFFIC ANOMALIES:")
anomalies.select("Timestamp","Vehicle_Count","Traffic_Condition").show(20)

print("TOTAL:", anomalies.count())

spark.stop()