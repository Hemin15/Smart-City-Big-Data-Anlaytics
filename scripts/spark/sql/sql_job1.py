from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 1").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("traffic")

result = spark.sql("""
SELECT Traffic_Condition, SUM(Vehicle_Count) as total
FROM traffic
GROUP BY Traffic_Condition
""")

result.show()

spark.stop()
