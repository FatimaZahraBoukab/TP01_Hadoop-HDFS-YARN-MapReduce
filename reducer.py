#!/usr/bin/env python3
import sys
current, total = None, 0
for line in sys.stdin:
    city, amount = line.strip().split("\t")
    amount = float(amount)
    if city == current:
        total += amount
    else:
        if current is not None:
            print(f"{current}\t{total:.0f}")
        current, total = city, amount
if current is not None:
    print(f"{current}\t{total:.0f}")
