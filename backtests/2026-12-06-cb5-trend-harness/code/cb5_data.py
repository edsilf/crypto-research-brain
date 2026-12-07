"""CB-5 data loader (PREREG-HX-COMMON section 3 and 4). Verifies every 1d parquet against MANIFEST-10y.tsv, cuts at the window start, splits series at gaps > 1 day,
assigns Block A / Block B by bar open time, attaches the per-side Kraken-primary cost. Reads prices; used by the counts-only Appendix A and (later, after two keys) the run driver."""
import os, sys, hashlib
import numpy as np, pandas as pd
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_core as H
BT = "<brain-root>/backtests"
SNAP = BT + "/round2-2026-12/data-snapshot-10y"
MANIFEST = SNAP + "/MANIFEST-10y.tsv"; MANIFEST_SHA = "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb"
SPREAD_CSV = BT + "/paper-fleet/data/kraken_touch_spread_2026-12-03.csv"
SPREAD_SHA = "fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581"
WIN0 = 1483228800            # 2017-01-01 00:00 UTC
SPLIT = 1704067200           # 2024-01-01 00:00 UTC: first Block B daily bar open

def sha(p): 
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()

def verify():
    assert sha(MANIFEST) == MANIFEST_SHA, "MANIFEST-10y.tsv sha mismatch"
    assert sha(SPREAD_CSV) == SPREAD_SHA, "spread csv sha mismatch"
    m = pd.read_csv(MANIFEST, sep="\t"); m = m[m.tf == "1d"]
    for _, r in m.iterrows():
        assert sha(f"{SNAP}/{r.file}") == r.sha256, f"parquet sha mismatch {r.file}"
    return len(m)

def meas_rt_bps():
    df = pd.read_csv(SPREAD_CSV); out = {}
    for s, g in df.groupby("symbol"): out[s] = float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max())
    return out

def load_series(do_verify=True):
    """-> dict name -> dict(o, c, ts, a_end, cs, coin, rt, measured)"""
    if do_verify: verify()
    mb = meas_rt_bps(); coins = {}
    m = pd.read_csv(MANIFEST, sep="\t"); m = m[m.tf == "1d"]
    for coin in sorted(m.coin):
        d = pd.read_parquet(f"{SNAP}/1d/{coin}.parquet").sort_values("ts").drop_duplicates("ts")
        d = d[d.ts >= WIN0].reset_index(drop=True)
        if not len(d): continue
        ts = d.ts.values.astype(np.int64); brk = np.where(np.diff(ts) != 86400)[0] + 1
        segs = np.split(np.arange(len(d)), brk)
        rt = H.rt_cost(mb.get(coin)); 
        for i, ix in enumerate(segs):
            name = coin if len(segs) == 1 else f"{coin}-{i + 1}"
            t = ts[ix]; a_end = int((t < SPLIT).sum())
            coins[name] = dict(o=d.o.values[ix].astype(float), c=d.c.values[ix].astype(float), ts=t, a_end=a_end, cs=H.c_side(rt), coin=coin, rt=rt, measured=coin in mb)
    return coins
