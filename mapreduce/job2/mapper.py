#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header_skipped = False

for row in reader:
    if not header_skipped:
        header_skipped = True
        continue

    try:
        city = row[0].strip()
        aqi = row[14].strip()

        if city and aqi and aqi.upper() != "NULL":
            print(f"{city}\t{aqi}")
    except:
        continue
