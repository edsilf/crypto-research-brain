#!/usr/bin/env python3
"""Mechanical builder of the WEEKLY-DOW hand-off for gross-six (O3 review condition C6). Reads ONLY
backtests/2026-12-05-weekly-dow/results/picks-train.json; Block A picks only; checks its sha against the logged value; writes
backtests/2026-12-05-weekly-dow/handoff-for-gross-six.json (then chmod 444). No price is read."""
import json, hashlib, sys, os
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
sys.dont_write_bytecode = True
BT = Path(__file__).resolve().parents[2]; WD = BT / "2026-12-05-weekly-dow"
SRC = WD / "results" / "picks-train.json"; OUT = WD / "handoff-for-gross-six.json"
WANT = "329e00e6aea66280408bb17c2c3b0ce61778f5757ef41a09f59ab68254a42ce1"
DEN = ZoneInfo("America/Denver"); DOW = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
sha = hashlib.sha256(SRC.read_bytes()).hexdigest()
if sha != WANT: sys.exit(f"REFUSED: picks-train.json sha {sha} != {WANT}")
j = json.loads(SRC.read_text()); pk = j["picks_blockA"]            # Block A only
def day(label, prefix):
    assert label.startswith(prefix + "-"), label; d = label.split("-", 1)[1]; assert d in DOW, d; return d
wd = day(pk["weekly"]["best"], "W"); bd = day(pk["biweekly"]["best"], "B")
def first_occ(weekday, hour=1, start=datetime(2017, 1, 1, tzinfo=DEN)):
    d = start.date()
    while True:
        t = datetime(d.year, d.month, d.day, hour, tzinfo=DEN)
        if t.weekday() == DOW.index(weekday) and t >= start: return t
        d += timedelta(days=1)
anchor = first_occ(bd); a_ts = int(anchor.timestamp())
# calendar check (C6e): the first occurrence on or after the Block B start must sit on the 14-day lattice of the anchor
split_local = datetime.fromtimestamp(1704128400, DEN); b0 = first_occ(bd, 1, split_local); diff = (b0.date() - anchor.date()).days
if diff % 14: sys.exit(f"REFUSED: Block B first {bd} {b0.date()} is {diff} days from the anchor, not a multiple of 14 (lattice and per-block rule disagree)")
out = dict(best_weekly=dict(weekday=wd, hour=1, tz="America/Denver", period_days=7, selected_on="block_A"),
           best_biweekly=dict(weekday=bd, hour=1, tz="America/Denver", period_days=14, anchor=a_ts, selected_on="block_A"),
           source_results="backtests/2026-12-05-weekly-dow/results/picks-train.json", source_results_sha256=sha,
           note=f"built by gross-six/prereg/build_handoff_gs.py; Block A picks only; anchor = first {bd} 01:00 America/Denver on/after 2017-01-01 00:00 MST = {anchor.isoformat()}; "
                f"Block B first {bd} on/after the split = {b0.date()} = {diff} days later ({diff // 14} x 14)")
if OUT.exists():
    os.chmod(OUT, 0o644)
OUT.write_text(json.dumps(out, indent=1) + "\n"); os.chmod(OUT, 0o444)
print(json.dumps(out, indent=1)); print("sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
