#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        traffic_condition = row[14].strip()
        vehicle_count = int(row[3].strip())

        if traffic_condition:
            print(f"{traffic_condition}\t{vehicle_count}")
    except:
        continue
