from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 5").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
    header=True,
    inferSchema=True
)

df.createOrReplaceTempView("aqi")

result = spark.sql("""
SELECT AQI_Bucket, COUNT(*) AS bucket_count
FROM aqi
GROUP BY AQI_Bucket
ORDER BY bucket_count DESC
""")

result.show()

spark.stop()