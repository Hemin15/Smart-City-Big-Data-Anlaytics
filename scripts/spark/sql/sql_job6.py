from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 6").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/pollution/city_hour.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("city_hour")

result = spark.sql("""
SELECT City, MAX(AQI) as peak_aqi
FROM city_hour
GROUP BY City
ORDER BY peak_aqi DESC
""")

result.show()

spark.stop()
