from pyspark import SparkContext

sc = SparkContext(appName="RDD Job 4 - City Peak AQI")

data = sc.textFile("hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv")

header = data.first()
data = data.filter(lambda x: x != header)

def parse(line):
    f=line.split(",")
    try:
        return (f[0], float(f[14]))
    except:
        return ("Unknown",0)

result=data.map(parse).reduceByKey(max)

for r in result.takeOrdered(10,key=lambda x:-x[1]):
    print(r)

sc.stop()
