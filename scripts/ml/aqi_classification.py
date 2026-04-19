from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

spark = SparkSession.builder.appName("AQI Classification").getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv",
    header=True, inferSchema=True
)

df = df.withColumnRenamed("PM2.5","PM25").dropna()

label_indexer = StringIndexer(inputCol="AQI_Bucket", outputCol="label")

features = [
    "PM25","PM10","NO","NO2","NOx",
    "NH3","CO","SO2","O3",
    "Benzene","Toluene","Xylene"
]

assembler = VectorAssembler(inputCols=features, outputCol="features")

rf = RandomForestClassifier(
    labelCol="label",
    featuresCol="features",
    numTrees=60,
    maxDepth=12,
    seed=42
)

pipeline = Pipeline(stages=[label_indexer, assembler, rf])

train, test = df.randomSplit([0.8, 0.2])
model = pipeline.fit(train)

predictions = model.transform(test)

accuracy = MulticlassClassificationEvaluator(metricName="accuracy").evaluate(predictions)

print("AQI BUCKET ACCURACY:", accuracy)

spark.stop()