#!/usr/bin/env python3
"""Fetch funding history + spot hourly candles (NO Binance data).  Usage: python3 fetch_data.py [--force]

Funding (perp):
  A) Kraken Futures: GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD | PF_ETHUSD
     (public; returns hourly rows; the endpoint only returns ~the last 365 days: 2025-12-03 -> present)
     -> data/kraken_fut_<symbol>_funding.json
  B) Hyperliquid: POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH","startTime":ms}
     (public; hourly; 500 rows per call; BTC/ETH history starts 2023-05-12) -> data/hyperliquid_<coin>_funding.json
Spot prices (traded instrument): Coinbase Exchange GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600
     2023-05-01T00:00Z -> 2026-12-04T00:00Z -> data/coinbase_<product>_1h.csv   (rows: ts=bar open UTC epoch s)
"""
import sys, time, os, csv, json, datetime as dt, requests
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
START = dt.datetime(2023, 5, 1, tzinfo=dt.timezone.utc); END = dt.datetime(2026, 12, 4, tzinfo=dt.timezone.utc)
force = "--force" in sys.argv

def get(url, **kw):
    for a in range(6):
        r = requests.request(kw.pop("method", "GET"), url, timeout=40, **kw)
        if r.status_code == 200: return r
        time.sleep(1 + a)
    raise RuntimeError(f"{url} {r.status_code} {r.text[:200]}")

def kraken():
    for sym in ("PF_XBTUSD", "PF_ETHUSD"):
        out = os.path.join(D, f"kraken_fut_{sym}_funding.json")
        if os.path.exists(out) and not force: print("cached", out); continue
        j = get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={sym}").json()
        assert j["result"] == "success"
        json.dump(j["rates"], open(out, "w")); print(sym, len(j["rates"]), j["rates"][0]["timestamp"], j["rates"][-1]["timestamp"])

def hyperliquid():
    for coin in ("BTC", "ETH"):
        out = os.path.join(D, f"hyperliquid_{coin}_funding.json")
        if os.path.exists(out) and not force: print("cached", out); continue
        rows = {}; st = int(START.timestamp() * 1000); end_ms = int(END.timestamp() * 1000)
        while st < end_ms:
            r = get("https://api.hyperliquid.xyz/info", method="POST", json={"type": "fundingHistory", "coin": coin, "startTime": st}).json()
            if not r: break
            for x in r: rows[x["time"]] = x
            nst = max(x["time"] for x in r) + 1
            if nst <= st: break
            st = nst; time.sleep(0.2)
        rows = [rows[k] for k in sorted(rows) if rows[k]["time"] < end_ms]
        json.dump(rows, open(out, "w")); print(coin, len(rows), rows[0]["time"], rows[-1]["time"])

def coinbase(product):
    out = os.path.join(D, f"coinbase_{product}_1h.csv")
    if os.path.exists(out) and not force: print("cached", out); return
    rows = {}; t = START
    while t < END:
        e = min(t + dt.timedelta(hours=300), END)
        r = get(f"https://api.exchange.coinbase.com/products/{product}/candles", params=dict(
            granularity=3600, start=t.strftime("%Y-%m-%dT%H:%M:%SZ"), end=(e - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ")))
        for ts, lo, hi, op, cl, vol in r.json(): rows[ts] = (ts, op, hi, lo, cl, vol)
        t = e; time.sleep(0.12)
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ts", "open", "high", "low", "close", "volume"])
        for ts in sorted(rows): w.writerow(rows[ts])
    print(product, len(rows))

if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    kraken(); hyperliquid()
    for p in ("BTC-USD", "ETH-USD"): coinbase(p)
