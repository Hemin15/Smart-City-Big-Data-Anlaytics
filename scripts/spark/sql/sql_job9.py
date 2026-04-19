from pyspark.sql import SparkSession
from pyspark.sql.functions import avg

spark = SparkSession.builder.appName("SQL Job 9").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/station_day.csv",
    header=True,
    inferSchema=True
)

df = df.withColumnRenamed("PM2.5", "PM25").dropna()

result = df.groupBy("StationId").agg(
    avg("AQI").alias("avg_aqi")
).orderBy("avg_aqi", ascending=False).limit(10)

print("TOP POLLUTED STATIONS")
result.show()

spark.stop()