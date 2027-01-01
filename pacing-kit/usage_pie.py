#!/usr/bin/env python3
"""Build the standard usage-report pie chart (Mermaid) from the weekly usage report.
Each slice is a seat's share of the WHOLE weekly limit = (seat's share of usage) x (percent used),
plus a "Left" slice = 100 - percent used.
Usage: usage_pie.py <percent_used> "Seat=share%" ["Seat=share%" ...]
Example (example data): usage_pie.py 60 "Backtester=40" "Researcher=25" "Lead Brain=15" "CEO=10" "Overseer=10"
"""
import sys
if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
    print(__doc__); sys.exit(0)
used = float(sys.argv[1]); slices = []
for a in sys.argv[2:]:
    name, pct = a.rsplit("=", 1); slices.append((name.strip(), float(pct.rstrip("%")) / 100 * used))
print(f"Used {used:.1f}%, left {100 - used:.1f}%\n")
print("```mermaid\npie showData\n    title Weekly limit\n" + f'    "Left" : {100 - used:.1f}')
for n, v in slices: print(f'    "{n}" : {v:.1f}')
print("```")
