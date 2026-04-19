from pyspark.sql import SparkSession
from pyspark.sql.functions import hour, avg, col

spark = SparkSession.builder.appName("SQL Job 8").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/city_hour.csv",
    header=True,
    inferSchema=True
)

df = df.withColumnRenamed("PM2.5", "PM25")
df = df.withColumn("hour", hour(col("Datetime"))).dropna()

result = df.groupBy("hour").agg(
    avg("AQI").alias("avg_aqi")
).orderBy("avg_aqi", ascending=False)

print("PEAK POLLUTION HOURS")
result.show(24)

spark.stop()