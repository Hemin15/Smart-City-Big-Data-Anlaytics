from pyspark import SparkContext

sc = SparkContext(appName="RDD Job 1 - Traffic Condition Count")

# Load data from HDFS
data = sc.textFile("hdfs://localhost:9000/smartcity/traffic/traffic_data.csv")

# Remove header
header = data.first()
data = data.filter(lambda x: x != header)

# Split CSV and extract fields
def parse_line(line):
    fields = line.split(",")
    try:
        traffic_condition = fields[-1]   # last column
        vehicle_count = int(fields[3])  # Vehicle_Count column
        return (traffic_condition, vehicle_count)
    except:
        return ("Invalid", 0)

parsed = data.map(parse_line)

# Aggregate
result = parsed.reduceByKey(lambda a, b: a + b)

# Collect and print
output = result.collect()

for item in output:
    print(item)

sc.stop()
