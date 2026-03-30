#!/usr/bin/env python3
import sys

current_key = None
current_sum = 0

for line in sys.stdin:
    try:
        key, value = line.strip().split("\t")
        value = int(value)

        if current_key == key:
            current_sum += value
        else:
            if current_key is not None:
                print(f"{current_key}\t{current_sum}")
            current_key = key
            current_sum = value
    except:
        continue

if current_key is not None:
    print(f"{current_key}\t{current_sum}")
