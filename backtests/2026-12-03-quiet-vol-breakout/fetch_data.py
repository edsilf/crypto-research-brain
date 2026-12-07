#!/usr/bin/env python3
"""Fetch Coinbase Exchange public hourly candles (BTC-USD, ETH-USD) -> data/coinbase_<PRODUCT>_1h.csv

Endpoint: GET https://api.exchange.coinbase.com/products/{product}/candles?granularity=3600&start=..&end=..
(300 candles max per call; response rows are [time, low, high, open, close, volume]; time = bar open, UTC epoch s).
Range: 2018-01-01T00:00:00Z (inclusive) -> 2026-12-04T00:00:00Z (exclusive).
No Binance data is used anywhere. Usage: python3 fetch_data.py [--force]
"""
import sys, time, os, csv, datetime as dt, requests
START = dt.datetime(2018, 1, 1, tzinfo=dt.timezone.utc)
END = dt.datetime(2026, 12, 4, tzinfo=dt.timezone.utc)
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://api.exchange.coinbase.com"

def fetch(product):
    out = os.path.join(HERE, "data", f"coinbase_{product}_1h.csv")
    if os.path.exists(out) and "--force" not in sys.argv:
        print("cached", out); return
    rows = {}
    t = START
    step = dt.timedelta(hours=300)
    while t < END:
        e = min(t + step, END)
        params = dict(granularity=3600, start=t.strftime("%Y-%m-%dT%H:%M:%SZ"),
                      end=(e - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ"))
        for attempt in range(6):
            r = requests.get(f"{BASE}/products/{product}/candles", params=params, timeout=30)
            if r.status_code == 200:
                break
            time.sleep(1 + attempt)
        else:
            raise RuntimeError(f"{product} {params} -> {r.status_code} {r.text[:200]}")
        for ts, lo, hi, op, cl, vol in r.json():
            rows[ts] = (ts, op, hi, lo, cl, vol)
        t = e
        time.sleep(0.12)
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ts", "open", "high", "low", "close", "volume"])
        for ts in sorted(rows): w.writerow(rows[ts])
    print(product, len(rows), "bars", dt.datetime.fromtimestamp(min(rows), dt.timezone.utc), "->", dt.datetime.fromtimestamp(max(rows), dt.timezone.utc))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    for p in ("BTC-USD", "ETH-USD"):
        fetch(p)
