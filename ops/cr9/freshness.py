#!/usr/bin/env python3
"""Hours since last write for CR-9 and forward collectors (Lead Technician, 2026-12-06, SA-02c).
Read-only on data files (mtime). Used by coverage_watch.py and box-watchdog.
CLI: python3 freshness.py   -> prints the one-line status and a short table.
"""
from __future__ import annotations
import glob, os, time, datetime as dt

MST = dt.timezone(dt.timedelta(hours=-7))
# (short name, glob or path, note)  note is shown in the table, e.g. 'daily' or '5-min REST'
TARGETS = [
    ("pulse_L1", "<brain-root>/raw/quotes/binanceus/20*.csv.gz", "CR-9 L1, Binance.US"),
    ("pulse_depth10", "<brain-root>/raw/quotes/binanceus/depth10/20*.csv.gz", "CR-9 depth10, Binance.US"),
    ("spread_logger", "<brain-root>/backtests/_shared/spread_log.csv", "5-min REST, Coinbase+Kraken"),
    ("depth_logger", "<brain-root>/backtests/2026-12-03-b07-_batch/forward/depth10_log.csv", "5-min REST, Coinbase+Kraken"),
    ("item1_defillama", "<brain-root>/backtests/2026-12-03-b07-_batch/forward/item1_defillama_daily/*-manifest.json", "daily, 08:15 MST"),
    ("whale_snapshot", "<brain-root>/forward/whales/whale_snapshots.csv", "daily, 08:00 MST check-in"),
    ("live_macro", "<brain-root>/backtests/2026-12-03-macro-fomc-cpi-nfp/live_log.md", "event rows; loop may be up with no new event"),
]

def newest(pattern: str):
    best = None
    for f in glob.glob(pattern):
        if not os.path.isfile(f):
            continue
        m = os.path.getmtime(f)
        if best is None or m > best[0]:
            best = (m, f)
    return best

def hours(age_s: float) -> str:
    h = age_s / 3600.0
    if h < 1:
        return f"{h:.2f}h ({int(round(age_s / 60.0))} min)"
    return f"{h:.2f}h"

def collect(now=None):
    now = now if now is not None else time.time()
    rows = []
    for name, pat, note in TARGETS:
        hit = newest(pat)
        if hit is None:
            rows.append({"name": name, "hours_s": None, "age_s": None, "mtime": None, "path": None, "note": note, "display": "missing"})
            continue
        m, path = hit
        age = max(0.0, now - m)
        rows.append({"name": name, "hours_s": age / 3600.0, "age_s": age, "mtime": m, "path": path, "note": note, "display": hours(age)})
    return rows

def one_line(rows=None, now=None):
    now = now if now is not None else time.time()
    rows = rows if rows is not None else collect(now)
    ts = dt.datetime.fromtimestamp(now, MST).strftime("%Y-%m-%d %H:%M:%S")
    parts = [f"{r['name']} {r['display']}" for r in rows]
    return f"Hours since last write ({ts} MST): " + ", ".join(parts) + "."

def table_md(rows=None, now=None):
    now = now if now is not None else time.time()
    rows = rows if rows is not None else collect(now)
    L = ["## Hours since last write", "",
         "Generated with the coverage watch (every 2 min). A continuous collector (pulse_L1, pulse_depth10, spread_logger, depth_logger) should stay well under 1 hour; daily pulls (item1, whales) are expected to sit at several hours after their slot.",
         "",
         "| collector | hours since last write | last write (MST) | note |",
         "|---|---|---|---|"]
    for r in rows:
        when = "—" if r["mtime"] is None else dt.datetime.fromtimestamp(r["mtime"], MST).strftime("%Y-%m-%d %H:%M:%S")
        L.append(f"| {r['name']} | {r['display']} | {when} | {r['note']} |")
    L.append("")
    L.append(one_line(rows, now))
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    rows = collect()
    print(one_line(rows))
    print()
    print(table_md(rows), end="")
