from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 7").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/station_day.csv",
    header=True,
    inferSchema=True
)

df.createOrReplaceTempView("station")

result = spark.sql("""
SELECT StationId, AVG(AQI) AS avg_aqi
FROM station
GROUP BY StationId
ORDER BY avg_aqi DESC
LIMIT 10
""")

result.show()

spark.stop()