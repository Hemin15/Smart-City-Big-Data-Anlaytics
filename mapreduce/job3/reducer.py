#!/usr/bin/env python3
import sys

current_hour = None
current_total = 0

for line in sys.stdin:
    try:
        hour, count = line.strip().split("\t")
        count = int(count)

        if current_hour == hour:
            current_total += count
        else:
            if current_hour is not None:
                print(f"{current_hour}\t{current_total}")
            current_hour = hour
            current_total = count
    except:
        continue

if current_hour is not None:
    print(f"{current_hour}\t{current_total}")
