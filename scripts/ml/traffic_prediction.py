from pyspark.sql import SparkSession
from pyspark.sql.functions import hour
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

spark = SparkSession.builder.appName("Traffic Prediction").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/traffic/traffic_data.csv",
    header=True, inferSchema=True
).dropna()

# add hour feature
df = df.withColumn("hour", hour(df["Timestamp"]))

# encode labels
traffic_indexer = StringIndexer(inputCol="Traffic_Condition", outputCol="label")

# features
features = [
    "Vehicle_Count", "Traffic_Speed_kmh", "Road_Occupancy_%",
    "Accident_Report", "Ride_Sharing_Demand",
    "Parking_Availability", "Emission_Levels_g_km",
    "Energy_Consumption_L_h", "hour"
]

assembler = VectorAssembler(inputCols=features, outputCol="features")

rf = RandomForestClassifier(labelCol="label", featuresCol="features", numTrees=20)

pipeline = Pipeline(stages=[traffic_indexer, assembler, rf])

train, test = df.randomSplit([0.8, 0.2])
model = pipeline.fit(train)

predictions = model.transform(test)

evaluator = MulticlassClassificationEvaluator(metricName="accuracy")
accuracy = evaluator.evaluate(predictions)

print("TRAFFIC ACCURACY:", accuracy)

# feature importance
rf_model = model.stages[-1]
importances = rf_model.featureImportances

print("FEATURE IMPORTANCE:")
for i, col_name in enumerate(features):
    print(f"{col_name}: {importances[i]}")

spark.stop()