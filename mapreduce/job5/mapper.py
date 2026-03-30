#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        city = row[0].strip()
        aqi_bucket = row[15].strip()

        if city and aqi_bucket and aqi_bucket.upper() != "NULL":
            print(f"{city}|{aqi_bucket}\t1")
    except:
        continue
