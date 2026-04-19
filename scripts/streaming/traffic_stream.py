from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import col,when

spark = SparkSession.builder \
    .appName("Traffic Streaming") \
    .config("spark.sql.shuffle.partitions","2") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

schema = StructType([
StructField("Timestamp",StringType(),True),
StructField("Latitude",DoubleType(),True),
StructField("Longitude",DoubleType(),True),
StructField("Vehicle_Count",IntegerType(),True),
StructField("Traffic_Speed_kmh",DoubleType(),True),
StructField("Road_Occupancy_%",DoubleType(),True),
StructField("Traffic_Light_State",StringType(),True),
StructField("Weather_Condition",StringType(),True),
StructField("Accident_Report",IntegerType(),True),
StructField("Sentiment_Score",DoubleType(),True),
StructField("Ride_Sharing_Demand",IntegerType(),True),
StructField("Parking_Availability",IntegerType(),True),
StructField("Emission_Levels_g_km",DoubleType(),True),
StructField("Energy_Consumption_L_h",DoubleType(),True),
StructField("Traffic_Condition",StringType(),True)
])

df = spark.readStream.schema(schema).option("header",True).csv(
"hdfs://localhost:9000/smartcity/live_traffic"
)

alerts = df.withColumn(
"Alert_Level",
when(col("Vehicle_Count")>=300,"HIGH")
.when(col("Vehicle_Count")>=200,"MEDIUM")
.otherwise("NORMAL")
)

query = alerts.select(
"Timestamp",
"Vehicle_Count",
"Traffic_Condition",
"Alert_Level"
).writeStream \
.outputMode("append") \
.format("console") \
.option("truncate",False) \
.option("numRows",20) \
.option("checkpointLocation","/home/hemin/smartcity_project/results/final/stream_checkpoint") \
.trigger(processingTime="10 seconds") \
.start()

query.awaitTermination()
