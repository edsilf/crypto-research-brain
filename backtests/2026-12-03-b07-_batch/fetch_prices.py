#!/usr/bin/env python3
"""Coinbase Exchange public candles (no Binance). Usage: fetch_prices.py daily_all | majors
Rows from API: [time, low, high, open, close, volume]; time = bar open UTC. Saved data/cb_<gran>_<product>.csv (ts,open,high,low,close,volume).
END = 2026-12-04 00:00 UTC exclusive (last full daily bar 2026-12-03 only if closed at fetch; incomplete bars dropped by the analysis loader)."""
import sys, os, time, csv, json, datetime as dt, requests
BASE = "https://api.exchange.coinbase.com"; END = dt.datetime(2026, 12, 4, tzinfo=dt.timezone.utc)
S = requests.Session()
def fetch(product, gran, start, d="data"):
    out = f"{d}/cb_{gran}_{product}.csv"
    if os.path.exists(out): return "cached"
    rows = {}; t = start; step = dt.timedelta(seconds=gran * 300); empty = 0
    while t < END:
        e = min(t + step, END)
        p = dict(granularity=gran, start=t.strftime("%Y-%m-%dT%H:%M:%SZ"), end=(e - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ"))
        for a in range(8):
            try:
                r = S.get(f"{BASE}/products/{product}/candles", params=p, timeout=30)
                if r.status_code == 200: break
                if r.status_code in (400, 404): return f"http {r.status_code}"
            except requests.RequestException: pass
            time.sleep(1 + a)
        else: return "failed"
        for ts, lo, hi, op, cl, vol in r.json(): rows[ts] = (ts, op, hi, lo, cl, vol)
        t = e; time.sleep(0.11)
    if not rows: return "empty"
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ts", "open", "high", "low", "close", "volume"])
        for ts in sorted(rows): w.writerow(rows[ts])
    return f"{len(rows)} bars {dt.datetime.fromtimestamp(min(rows), dt.timezone.utc):%Y-%m-%d} -> {dt.datetime.fromtimestamp(max(rows), dt.timezone.utc):%Y-%m-%d %H:%M}"
if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    if sys.argv[1] == "majors":
        for p in ("BTC-USD", "ETH-USD", "SOL-USD"):
            print(p, 86400, fetch(p, 86400, dt.datetime(2015, 1, 1, tzinfo=dt.timezone.utc)), flush=True)
            print(p, 3600, fetch(p, 3600, dt.datetime(2018, 1, 1, tzinfo=dt.timezone.utc)), flush=True)
            print(p, 900, fetch(p, 900, dt.datetime(2023, 1, 1, tzinfo=dt.timezone.utc)), flush=True)
    else:
        prods = json.load(open("data/coinbase_products.json")); u = sorted(p["id"] for p in prods if p["quote_currency"] == "USD")
        for p in u: print(p, fetch(p, 86400, dt.datetime(2019, 1, 1, tzinfo=dt.timezone.utc), "data/xs"), flush=True)
