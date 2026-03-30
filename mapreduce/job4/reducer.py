#!/usr/bin/env python3
import sys

current_weather = None
speed_sum = 0.0
count = 0

for line in sys.stdin:
    try:
        weather, speed = line.strip().split("\t")
        speed = float(speed)

        if current_weather == weather:
            speed_sum += speed
            count += 1
        else:
            if current_weather is not None and count != 0:
                avg_speed = speed_sum / count
                print(f"{current_weather}\t{avg_speed:.2f}")
            current_weather = weather
            speed_sum = speed
            count = 1
    except:
        continue

if current_weather is not None and count != 0:
    avg_speed = speed_sum / count
    print(f"{current_weather}\t{avg_speed:.2f}")
