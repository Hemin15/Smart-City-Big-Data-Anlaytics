from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 7").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/pollution/station_day.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("station")

result = spark.sql("""
SELECT station_id, AVG(AQI) as avg_aqi
FROM station
GROUP BY station_id
ORDER BY avg_aqi DESC
LIMIT 10
""")

result.show()

spark.stop()
