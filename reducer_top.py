#!/usr/bin/env python3
import sys
current, total = None, 0
best_city, best = None, -1
def check(c, t):
    global best_city, best
    if t > best:
        best_city, best = c, t
for line in sys.stdin:
    c, a = line.strip().split("\t")
    a = float(a)
    if c == current:
        total += a
    else:
        if current is not None:
            check(current, total)
        current, total = c, a
if current is not None:
    check(current, total)
print(f"{best_city}\t{best:.0f}")
