#!/usr/bin/env python3
"""B07 item 11: rebound after liquidation-style hours (price/volume proxy). Data: Coinbase 1h candles."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
variants = []
for asset in ("BTC", "ETH", "SOL"):
    px = L.load_cb(f"{asset}-USD", 3600, fill=True); T = px.index; n = len(T)
    r = px.close / px.close.shift(1) - 1
    p1 = r.rolling(2160, min_periods=2160).quantile(0.01).shift(1); vm = px.volume.rolling(24, min_periods=24).median().shift(1)
    trig = ((r <= p1) & (px.volume >= 3 * vm) & (px.volume > 0)).values; okd = (p1.notna() & vm.notna()).values
    e = np.r_[False, trig[:-1]]; okk = np.r_[False, okd[:-1]]
    tr = E.machine(e, np.zeros(n, bool), 24, n)
    variants.append(dict(name=f"{asset}_liq_proxy_24h", asset=asset, times=T, opn=px.open.values, trades=tr, elig=list(np.where(okk)[0]), cond=(e, np.zeros(n, bool)), max_hold=24))
notes = "Trigger: 1h return <= trailing 2160-bar 1st percentile (prior bars only) AND volume >= 3x prior-24-bar median; long next open, exit +24 bars; non-overlapping. Empty Coinbase hours filled flat (volume 0). Proxy only: no liquidation data."
r = E.evaluate(HERE, "B07 item 11: rebound after liquidation-style hours (price/volume proxy, 24h hold)", variants, notes, placebo=E.shift_placebo(n_shift=300, min_shift=720))
if r:
    rows = pd.read_csv(os.path.join(HERE, "exports", "trades_all_variants.csv")); out = {}
    for seg in ("fit", "holdout"):
        x = rows[rows.segment == seg].net_bps_PF.values; t = L.tstat(x)
        out[seg] = dict(n=int(len(x)), net_bps=float(x.mean()) if len(x) else None, gross_bps=float(rows[rows.segment == seg].gross_bps.mean()) if len(x) else None, t=t)
    j = json.load(open(os.path.join(HERE, "results.json"))); j["pooled_all_assets"] = dict(note="BTC+ETH+SOL pooled, PF cost, not cluster-adjusted (cross-asset triggers coincide)", **out)
    L.write_json(HERE, j); open(os.path.join(HERE, "results.md"), "a").write("\nPooled BTC/ETH/SOL: " + json.dumps(out) + "\n")
    print(r["primary"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"], out)
