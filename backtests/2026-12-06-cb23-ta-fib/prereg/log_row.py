#!/usr/bin/env python3
"""append one row to backtests/PREREG-LOG.md under flock. usage: log_row.py <file-to-hash or -> "<description>" "<note>" [path-override]
Refuses a description/note containing '|' or newline, or the word 'amendment' (any case), or 'clearance'/'CLEARED' (key rows are not mine to write).
chmod a-w on the hashed file. Prints the sha256."""
import sys, os, re, fcntl, hashlib, subprocess, datetime
BR = "<brain-root>"; LOG = BR + "/backtests/PREREG-LOG.md"; LK = LOG + ".lock"
f, desc, note = sys.argv[1], sys.argv[2], sys.argv[3]
for t in (desc, note):
    if "|" in t or "\n" in t: sys.exit("REFUSED: pipe or newline in a field")
    if re.search(r"amendment|clearance|cleared", t, re.I): sys.exit("REFUSED: reserved word in a field")
path = os.path.realpath(f); rel = path[len(BR) + 1:]
os.chmod(path, 0o444); h = hashlib.sha256(open(path, "rb").read()).hexdigest()
ts = subprocess.check_output(["date", "+%Y-%m-%d %H:%M %Z"]).decode().strip()
with open(LK, "a") as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    with open(LOG, "a") as L: L.write(f"| {ts} | {desc} | {rel} | {h} | {note} |\n")
print(h)
