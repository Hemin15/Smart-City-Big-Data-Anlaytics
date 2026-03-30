#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        timestamp = row[0].strip()
        vehicle_count = int(row[3].strip())

        hour = timestamp.split(" ")[1].split(":")[0]
        print(f"{hour}\t{vehicle_count}")
    except:
        continue
