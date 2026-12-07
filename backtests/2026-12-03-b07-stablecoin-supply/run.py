#!/usr/bin/env python3
"""B07 item 1: stablecoin supply growth regime. Plan: test_plan.md (prereg). Data: DefiLlama stablecoins + Coinbase daily."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
def supply(fn):
    d = json.load(open(os.path.join(L.DATA, fn))); out = {}
    for x in d:
        t = pd.Timestamp(int(x["date"]), unit="s", tz="UTC")
        if t >= L.CUT: continue
        v = (x.get("totalCirculatingUSD") or {}).get("peggedUSD") or (x.get("totalCirculating") or {}).get("peggedUSD")
        if v: out[t.floor("D")] = float(v)
    return pd.Series(out).sort_index().asfreq("D")
variants = []
for sname, fn in (("total", "llama_stable_all.json"), ("USDT", "llama_stable_usdt.json"), ("USDC", "llama_stable_usdc.json")):
    sup = supply(fn); S = sup / sup.shift(7) - 1
    q = S.rolling(365, min_periods=365).quantile(2 / 3); med = S.rolling(365, min_periods=365).median()
    for asset in ("BTC", "ETH", "SOL"):
        px = L.load_cb(f"{asset}-USD"); T = px.index; D = T - pd.Timedelta(days=2)
        s_, q_, m_ = S.reindex(D).values, q.reindex(D).values, med.reindex(D).values
        ok = ~np.isnan(s_) & ~np.isnan(q_)
        enter = ok & (s_ >= q_); exitc = ok & (s_ < m_) | ~ok
        n = len(T); tr = E.machine(enter, exitc, 14, n); elig = list(np.where(ok)[0])
        variants.append(dict(name=f"{sname}_{asset}", asset=asset, times=T, opn=px.open.values, trades=tr, elig=elig, cond=(enter, exitc), max_hold=14))
notes = ("Signal S_D = 7-day % change of DefiLlama circulating USD supply, used at open D+2; entry top tercile of trailing 365 S, exit below trailing median or 14 days. "
         "Coinbase daily opens (00:00 UTC). Open position at data end dropped. SOL measured all-in cost not measured (70 floor).")
r = E.evaluate(HERE, "B07 item 1: stablecoin supply growth regime (long-only, daily)", variants, notes, placebo=E.shift_placebo())
if r: print(r["primary"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"])
