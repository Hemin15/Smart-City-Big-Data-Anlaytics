from pyspark import SparkContext
from datetime import datetime

sc = SparkContext(appName="RDD Job 5 - Peak Pollution Hour")

data = sc.textFile("hdfs://localhost:9000/smartcity/pollution/city_hour.csv")

header = data.first()
data = data.filter(lambda x:x!=header)

def parse(line):
    f=line.split(",")
    try:
        hour=datetime.strptime(f[1],"%Y-%m-%d %H:%M:%S").hour
        aqi=float(f[14])
        return (hour,(aqi,1))
    except:
        return (0,(0,0))

mapped=data.map(parse)

reduced=mapped.reduceByKey(lambda a,b:(a[0]+b[0],a[1]+b[1]))

avg=reduced.mapValues(lambda x:x[0]/x[1])

for r in avg.sortBy(lambda x:x[1],ascending=False).collect():
    print(r)

sc.stop()
