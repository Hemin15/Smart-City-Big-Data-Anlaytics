from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Traffic Streaming").getOrCreate()

df = spark.readStream.csv(
    "hdfs://localhost:9000/smartcity/live_traffic",
    header=True,
    inferSchema=True
)

# simple alert logic
alerts = df.filter(col("Vehicle_Count") > 250)

query = alerts.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()
