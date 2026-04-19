import os, sys
from pyspark.sql import SparkSession, functions as F

sys.path.append(os.path.dirname(__file__))
from sql_utils import normalize_columns, choose_col

spark = SparkSession.builder.appName("SQL Job 11 - State Wise Station Count").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/reference/stations.csv",
    header=True,
    inferSchema=True
).dropna()

df = normalize_columns(df)

state_col = choose_col(df.columns, "state")
station_col = choose_col(df.columns, "stationname", "stationid", "station")

if state_col is None:
    raise ValueError(f"State column not found. Available: {df.columns}")

result = df.groupBy(state_col).agg(
    F.count("*").alias("station_count")
).orderBy(F.col("station_count").desc())

print("STATE WISE STATION COUNT")
result.show(50, False)

spark.stop()
