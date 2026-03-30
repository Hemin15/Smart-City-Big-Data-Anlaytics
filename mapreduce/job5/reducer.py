#!/usr/bin/env python3
import sys

current_key = None
count = 0

for line in sys.stdin:
    try:
        key, value = line.strip().split("\t")
        value = int(value)

        if current_key == key:
            count += value
        else:
            if current_key is not None:
                city, bucket = current_key.split("|")
                print(f"{city}\t{bucket}\t{count}")
            current_key = key
            count = value
    except:
        continue

if current_key is not None:
    city, bucket = current_key.split("|")
    print(f"{city}\t{bucket}\t{count}")
