from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 5").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("aqi")

result = spark.sql("""
SELECT City, AVG(AQI) as avg_aqi
FROM aqi
GROUP BY City
ORDER BY avg_aqi DESC
LIMIT 10
""")

result.show()

spark.stop()