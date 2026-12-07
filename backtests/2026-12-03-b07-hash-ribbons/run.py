#!/usr/bin/env python3
"""B07 item 12: Hash Ribbons recovery buy (descriptive). Data: mempool.space hashrate/all + Coinbase daily BTC-USD."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(L.DATA, "mempool_hashrate_all.json")))["hashrates"]
hr = pd.Series({pd.Timestamp(int(x["timestamp"]), unit="s", tz="UTC").floor("D"): float(x["avgHashrate"]) for x in h}).sort_index()
hr = hr[hr.index < L.CUT].asfreq("D").ffill()
ma30 = hr.rolling(30, min_periods=30).mean(); ma60 = hr.rolling(60, min_periods=60).mean()
sig = (ma30 >= ma60) & (ma30.shift(1) < ma60.shift(1)); okd = ma60.notna() & ma60.shift(1).notna()
px = L.load_cb("BTC-USD"); T = px.index; n = len(T); Dd = T - pd.Timedelta(days=2)
e = sig.reindex(Dd).fillna(False).values.astype(bool); okk = okd.reindex(Dd).fillna(False).values.astype(bool)
tr = E.machine(e, np.zeros(n, bool), 90, n)
pre = sig[(sig) & (sig.index < T[0])]
variants = [dict(name="ribbon_H90", asset="BTC", times=T, opn=px.open.values, trades=tr, elig=list(np.where(okk)[0]), cond=(e, np.zeros(n, bool)), max_hold=90)]
notes = f"MA30/MA60 of mempool.space daily avgHashrate (forward-filled gaps); signal day = MA30 crosses back to >= MA60; enter open D+2, hold 90d, non-overlapping. Signals before Coinbase price start (2015-07-20): {len(pre)}, not measured (no price). Descriptive per spec: n cannot reach 100."
r = E.evaluate(HERE, "B07 item 12: Hash Ribbons recovery buy, 90-day hold (descriptive)", variants, notes, placebo=E.shift_placebo())
if r: print(r["primary"], r["rows"]["ribbon_H90"]["fit"]["n"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"])
