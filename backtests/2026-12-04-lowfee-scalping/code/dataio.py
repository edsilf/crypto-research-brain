#!/usr/bin/env python3
"""Real-data loader for the lowfee-scalping job. Only run_lowfee.py (after the guard) and cost_proxies.py (cost constants, no strategy) import this."""
import os, glob, datetime as dt, numpy as np, pandas as pd
import engine as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def epoch(s): return int(dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).timestamp())
CUTOFF = epoch("2026-12-04T23:00:00Z")
START = {"BTC-USD": epoch("2017-01-01T00:00:00Z"), "ETH-USD": epoch("2017-01-01T00:00:00Z"), "SOL-USD": None}
def load_grid(coin):
    fs = sorted(glob.glob(os.path.join(ROOT, "data", "coinbase", coin, f"{coin}-1m-*.parquet")))
    d = pd.concat([pd.read_parquet(f) for f in fs]).drop_duplicates("time").sort_values("time")
    d = d[d.time < CUTOFF]
    start = START[coin] if START[coin] is not None else int(d.time.iloc[0] // 60 * 60)
    d = d[d.time >= start]
    g = E.make_grid(d.time.values, d.open.values, d.high.values, d.low.values, d.close.values, d.volume.values, start, CUTOFF)
    n = g["n"]; t_split = start + int(0.70 * (CUTOFF - start)); t_split -= t_split % 60
    sp = (t_split - start) // 60
    return g, int(sp), int(n), start, int(t_split)
def load_funding(coin):
    c = coin.split("-")[0]
    d = pd.read_parquet(os.path.join(ROOT, "data", "hl_funding", f"{c}-fundingHistory.parquet"))
    hours = np.round(d.time.values / 3.6e6).astype(np.int64)
    d2 = pd.DataFrame({"h": hours, "r": d.fundingRate.values}).drop_duplicates("h").sort_values("h")
    return d2.h.values, d2.r.values
