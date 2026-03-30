from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SQL Job 3").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("traffic")

result = spark.sql("""
SELECT Weather_Condition, AVG(Traffic_Speed_kmh)
FROM traffic
GROUP BY Weather_Condition
""")

result.show()

spark.stop()