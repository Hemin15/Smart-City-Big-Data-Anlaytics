from pyspark import SparkContext

sc = SparkContext(appName="RDD Job 3 - Weather Speed")

data = sc.textFile("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv")

header = data.first()
data = data.filter(lambda x: x != header)

def parse(line):
    fields = line.split(",")
    try:
        weather = fields[7]
        speed = float(fields[4])
        return (weather, (speed, 1))
    except:
        return ("Unknown", (0, 0))

mapped = data.map(parse)

reduced = mapped.reduceByKey(lambda a, b: (a[0]+b[0], a[1]+b[1]))

avg = reduced.mapValues(lambda x: x[0]/x[1] if x[1] != 0 else 0)

for r in avg.collect():
    print(r)

sc.stop()