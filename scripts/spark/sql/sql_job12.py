from pyspark.sql import SparkSession
from pyspark.sql.functions import avg

spark = SparkSession.builder.appName("SQL Job 12").getOrCreate()

day = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/station_day.csv",
    header=True,
    inferSchema=True
)

meta = spark.read.csv(
    "hdfs://localhost:9000/smartcity/reference/stations.csv",
    header=True,
    inferSchema=True
)

day = day.withColumnRenamed("PM2.5", "PM25").dropna()
meta = meta.dropna()

joined = day.join(meta, "StationId")

result = joined.groupBy("City").agg(
    avg("AQI").alias("avg_aqi")
).orderBy("avg_aqi", ascending=False)

print("CITY WISE AVG AQI USING STATION METADATA")
result.show()

spark.stop()