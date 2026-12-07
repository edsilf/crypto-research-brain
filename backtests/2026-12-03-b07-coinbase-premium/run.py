#!/usr/bin/env python3
"""B07 item 2: Coinbase premium regime filter. Reference = OKX BTC-USDT 1Dutc (Binance substitution, see plan)."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
okx = json.load(open(os.path.join(L.DATA, "okx_BTC-USDT_1Dutc.json")))
ok = pd.Series({pd.Timestamp(int(x[0]), unit="ms", tz="UTC"): float(x[4]) for x in okx if x[8] == "1"}).sort_index()
ok = ok[ok.index + pd.Timedelta(days=1) <= L.CUT]
px = L.load_cb("BTC-USD"); T = px.index; n = len(T)
P_ = (px.close / ok.reindex(T) - 1)           # NaN where OKX missing
sma = px.close.rolling(200, min_periods=200).mean()
variants = []
for W in (7, 14, 30):
    pb = P_.rolling(W, min_periods=W).mean(); mu = pb.rolling(365, min_periods=365).mean(); sd = pb.rolling(365, min_periods=365).std()
    z = (pb - mu) / sd
    for rule in ("A", "B"):
        C = (pb > 0) & (px.close > sma) if rule == "A" else (z < -2) & (px.close < sma)
        okd = (sma.notna() & pb.notna()) if rule == "A" else (sma.notna() & z.notna())
        cond = np.r_[False, (C & okd).values[:-1]]; okk = np.r_[False, okd.values[:-1]]   # known at close D -> held from open D+1
        enter = cond; exitc = ~cond
        tr = E.machine(enter, exitc, 0, n)
        variants.append(dict(name=f"{rule}_W{W}", asset="BTC", times=T, opn=px.open.values, trades=tr, elig=list(np.where(okk)[0]), cond=(enter, exitc), max_hold=0))
notes = ("P_D = Coinbase BTC-USD close / OKX BTC-USDT close - 1 (1Dutc bars, OKX confirmed bars only), W-day mean; Rule A long while Pbar>0 and close>SMA200; Rule B long while z(Pbar, 365d)<-2 and close<SMA200; "
         "positions from open D+1. CryptoQuant's index uses Binance; this is a Coinbase-vs-OKX premium, not identical. OKX history starts 2018-01-11.")
r = E.evaluate(HERE, "B07 item 2: Coinbase premium regime filter (Coinbase vs OKX BTC-USDT; long-only BTC)", variants, notes, placebo=E.shift_placebo())
if r: print(r["primary"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"])
