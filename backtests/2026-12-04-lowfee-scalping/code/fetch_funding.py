#!/usr/bin/env python3
"""Hyperliquid public info API fundingHistory (read-only market data, no auth, no orders). 500 rows/request, hourly rows.
POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":C,"startTime":ms,"endTime":ms}
Saves data/hl_funding/<COIN>-fundingHistory.parquet; raw pages kept in data/hl_funding/raw/ (never deleted)."""
import json, os, time, urllib.request, sys
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://api.hyperliquid.xyz/info"
out = os.path.join(ROOT, "data", "hl_funding"); os.makedirs(os.path.join(out, "raw"), exist_ok=True)
log = open(os.path.join(out, "request-log.jsonl"), "a")
def post(body):
    for a in range(8):
        try:
            req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "lowfee-scalping-backtest-fetch/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r: return r.status, json.loads(r.read())
        except Exception as ex:
            time.sleep(min(60, 2 ** a))
    return None, None
end_ms = int(time.time() * 1000)
for coin in ["BTC", "ETH", "SOL"]:
    rows = []; start = 0; page = 0
    while True:
        st, js = post({"type": "fundingHistory", "coin": coin, "startTime": start, "endTime": end_ms})
        n = len(js) if js else 0
        log.write(json.dumps({"coin": coin, "start": start, "http": st, "n": n, "wall": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n"); log.flush()
        if not js: break
        json.dump(js, open(os.path.join(out, "raw", f"{coin}-p{page:04d}-{start}.json"), "w"))
        rows += js; page += 1
        if n < 500: break
        start = js[-1]["time"] + 1; time.sleep(0.5)
    df = pd.DataFrame(rows).drop_duplicates("time").sort_values("time").reset_index(drop=True)
    df["fundingRate"] = df["fundingRate"].astype(float); df["premium"] = df["premium"].astype(float)
    df.to_parquet(os.path.join(out, f"{coin}-fundingHistory.parquet"), index=False)
    print(coin, len(df), pd.to_datetime(df.time.iloc[0], unit="ms", utc=True), pd.to_datetime(df.time.iloc[-1], unit="ms", utc=True), "requests", page, flush=True)
