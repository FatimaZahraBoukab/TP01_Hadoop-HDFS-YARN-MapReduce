#!/usr/bin/env python3
import sys
mode = sys.argv[1]   # count | max | min | avg | sum
current, vals = None, []
def out(c, v):
    if mode == "count": r = len(v)
    elif mode == "max": r = max(v)
    elif mode == "min": r = min(v)
    elif mode == "avg": r = sum(v)/len(v)
    else: r = sum(v)
    print(f"{c}\t{r:g}")
for line in sys.stdin:
    c, a = line.strip().split("\t")
    if c != current and current is not None:
        out(current, vals); vals = []
    current = c
    vals.append(float(a))
if current is not None:
    out(current, vals)
