from pyspark.sql import SparkSession
from pyspark.sql.functions import hour

spark = SparkSession.builder.appName("SQL Job 2").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv", header=True, inferSchema=True)

df = df.withColumn("hour", hour(df["Timestamp"]))
df.createOrReplaceTempView("traffic")

result = spark.sql("""
SELECT hour, SUM(Vehicle_Count)
FROM traffic
GROUP BY hour
ORDER BY hour
""")

result.show()

spark.stop()