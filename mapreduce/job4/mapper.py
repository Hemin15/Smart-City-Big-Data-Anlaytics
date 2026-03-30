#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        weather = row[7].strip()
        speed = float(row[4].strip())

        if weather:
            print(f"{weather}\t{speed}")
    except:
        continue
