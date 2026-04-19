from pyspark.sql import SparkSession
from pyspark.sql.functions import hour
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

spark = SparkSession.builder.appName("Traffic Prediction").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/traffic/traffic_data.csv",
    header=True,
    inferSchema=True
).dropna()

df = df.withColumn("hour", hour("Timestamp"))

label_indexer = StringIndexer(
    inputCol="Traffic_Condition",
    outputCol="label"
)

features = [
    "Vehicle_Count",
    "Traffic_Speed_kmh",
    "Road_Occupancy_%",
    "Accident_Report",
    "Ride_Sharing_Demand",
    "Parking_Availability",
    "Emission_Levels_g_km",
    "Energy_Consumption_L_h",
    "hour"
]

assembler = VectorAssembler(
    inputCols=features,
    outputCol="features"
)

rf = RandomForestClassifier(
    labelCol="label",
    featuresCol="features",
    numTrees=50,
    maxDepth=10,
    seed=42
)

pipeline = Pipeline(stages=[label_indexer, assembler, rf])

train, test = df.randomSplit([0.8,0.2], seed=42)

model = pipeline.fit(train)

pred = model.transform(test)

for metric in ["accuracy","f1","weightedPrecision","weightedRecall"]:
    score = MulticlassClassificationEvaluator(
        labelCol="label",
        predictionCol="prediction",
        metricName=metric
    ).evaluate(pred)

    print(metric.upper(), ":", score)

print("\nCONFUSION MATRIX:")
pred.groupBy("label","prediction").count().show()

rf_model = model.stages[-1]

print("FEATURE IMPORTANCE:")
for i,f in enumerate(features):
    print(f, ":", rf_model.featureImportances[i])

spark.stop()
