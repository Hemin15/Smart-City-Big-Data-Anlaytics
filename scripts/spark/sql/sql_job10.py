from pyspark.sql import SparkSession
from pyspark.sql.functions import max

spark = SparkSession.builder.appName("SQL Job 10").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/station_hour.csv",
    header=True,
    inferSchema=True
)

df = df.withColumnRenamed("PM2.5", "PM25").dropna()

result = df.groupBy("StationId").agg(
    max("AQI").alias("peak_aqi")
).orderBy("peak_aqi", ascending=False).limit(10)

print("STATION PEAK AQI")
result.show()

spark.stop()