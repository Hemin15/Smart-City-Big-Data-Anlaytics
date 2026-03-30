from pyspark import SparkContext

sc = SparkContext(appName="RDD Job 4 - City AQI")

data = sc.textFile("hdfs://localhost:9000/smartcity/pollution/air_quality_data.csv")

header = data.first()
data = data.filter(lambda x: x != header)

def parse(line):
    fields = line.split(",")
    try:
        city = fields[0]
        aqi = float(fields[14])
        return (city, (aqi, 1))
    except:
        return ("Unknown", (0, 0))

mapped = data.map(parse)

reduced = mapped.reduceByKey(lambda a, b: (a[0]+b[0], a[1]+b[1]))

avg = reduced.mapValues(lambda x: x[0]/x[1] if x[1] != 0 else 0)

for r in avg.collect():
    print(r)

sc.stop()