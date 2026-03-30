#!/usr/bin/env python3
import sys

current_city = None
total_aqi = 0.0
count = 0

for line in sys.stdin:
    try:
        city, aqi = line.strip().split("\t")
        aqi = float(aqi)

        if current_city == city:
            total_aqi += aqi
            count += 1
        else:
            if current_city is not None:
                avg_aqi = total_aqi / count
                print(f"{current_city}\t{avg_aqi:.2f}")

            current_city = city
            total_aqi = aqi
            count = 1
    except:
        continue

if current_city is not None:
    avg_aqi = total_aqi / count
    print(f"{current_city}\t{avg_aqi:.2f}")
