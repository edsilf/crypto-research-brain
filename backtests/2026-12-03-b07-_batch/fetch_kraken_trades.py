#!/usr/bin/env python3
"""Kraken public trades (GET /0/public/Trades) for item 6 Arm T. Window fixed in the plan: 2026-11-02 00:00 -> 2026-12-02 00:00 UTC.
Output data/kraken_trades_<PAIR>.csv: time,price,volume,side (side b = taker buy, s = taker sell). Resumable."""
import sys, os, time, csv, requests
PAIR = sys.argv[1]; START = 1793577600; END = 1796169600  # 2026-11-02, 2026-12-02 UTC
out = f"data/kraken_trades_{PAIR}.csv"; since = START * 10**9
if os.path.exists(out):
    last = None
    for line in open(out): last = line
    if last and not last.startswith("time"): since = int(float(last.split(",")[0]) * 1e9) + 1
f = open(out, "a", newline=""); w = csv.writer(f)
if os.path.getsize(out) == 0: w.writerow(["time", "price", "volume", "side"])
calls = 0
while True:
    for a in range(10):
        try:
            r = requests.get("https://api.kraken.com/0/public/Trades", params=dict(pair=PAIR, since=since, count=1000), timeout=30).json()
            if r.get("error"):
                if any("Too many" in e or "limit" in e.lower() for e in r["error"]): time.sleep(5 + 5 * a); continue
                raise RuntimeError(r["error"])
            break
        except requests.RequestException: time.sleep(3 + 3 * a)
    res = r["result"]; key = [k for k in res if k != "last"][0]; rows = res[key]; calls += 1
    stop = False
    for p, v, t, side, *_ in rows:
        if float(t) >= END: stop = True; break
        w.writerow([t, p, v, side])
    f.flush(); since = int(res["last"])
    if stop or not rows: break
    if calls % 50 == 0: print(PAIR, calls, time.strftime('%Y-%m-%d %H:%M', time.gmtime(float(rows[-1][2]))), flush=True)
    time.sleep(1.1)
print("done", PAIR, calls, flush=True)
