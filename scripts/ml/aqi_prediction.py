from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import RandomForestRegressor
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder.appName("AQI Prediction").getOrCreate()

df = spark.read.csv(
"hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
header=True,
inferSchema=True
)

df = df.withColumnRenamed("PM2.5","PM25").dropna()

features = [
"PM25","PM10","NO","NO2","NOx",
"NH3","CO","SO2","O3",
"Benzene","Toluene","Xylene"
]

assembler = VectorAssembler(inputCols=features, outputCol="features")

rf = RandomForestRegressor(
labelCol="AQI",
featuresCol="features",
numTrees=50,
maxDepth=10
)

pipeline = Pipeline(stages=[assembler,rf])

train,test = df.randomSplit([0.8,0.2], seed=42)

model = pipeline.fit(train)

pred = model.transform(test)

for metric in ["rmse","mae","r2"]:
    score = RegressionEvaluator(
        labelCol="AQI",
        predictionCol="prediction",
        metricName=metric
    ).evaluate(pred)

    print(metric.upper(),":",score)

print("\nSample Predictions:")
pred.select("AQI","prediction").show(10)

spark.stop()
