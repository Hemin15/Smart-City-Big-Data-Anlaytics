from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import RandomForestRegressor
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder.appName("AQI Prediction").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
    header=True, inferSchema=True
)

df = df.withColumnRenamed("PM2.5", "PM25").dropna()

features = [
    "PM25","PM10","NO","NO2","NOx",
    "NH3","CO","SO2","O3",
    "Benzene","Toluene","Xylene"
]

assembler = VectorAssembler(inputCols=features, outputCol="features")

rf = RandomForestRegressor(labelCol="AQI", featuresCol="features", numTrees=20)

pipeline = Pipeline(stages=[assembler, rf])

train, test = df.randomSplit([0.8, 0.2])
model = pipeline.fit(train)

predictions = model.transform(test)

evaluator = RegressionEvaluator(
    labelCol="AQI",
    predictionCol="prediction",
    metricName="rmse"
)

rmse = evaluator.evaluate(predictions)

print("=================================")
print("AQI MODEL RMSE:", rmse)
print("=================================")

spark.stop()