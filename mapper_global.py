#!/usr/bin/env python3
import sys
for line in sys.stdin:
    p = line.strip().split()
    if len(p) == 2:
        print(f"TOTAL\t{p[1]}")
