from pyspark import SparkContext
from datetime import datetime

sc = SparkContext(appName="RDD Job 2 - Hourly Traffic")

data = sc.textFile("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv")

header = data.first()
data = data.filter(lambda x: x != header)

def parse(line):
    fields = line.split(",")
    try:
        timestamp = fields[0]
        vehicle_count = int(fields[3])

        hour = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").hour
        return (hour, vehicle_count)
    except:
        return (0, 0)

result = data.map(parse).reduceByKey(lambda a, b: a + b)

for r in result.collect():
    print(r)

sc.stop()