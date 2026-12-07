"""CB-23 data loader. Coinbase daily (and hourly) BTC and ETH from round2-2026-12/data-snapshot-10y, every file verified against
MANIFEST-10y.tsv (sha 4fdab7a7...). Volume is Coinbase's own single-venue volume. Series start after the last gap (ETH: 2016-05-21);
pre-window bars are used for indicator warm-up only; entries need a fill at or after WIN0. Block A = bars whose open is before SPLIT.
truncate_a=True drops every bar whose open is at or after SPLIT (used by the counts-only appendix, so no Block B bar is read)."""
import sys, hashlib
import numpy as np, pandas as pd
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_core as H
BT = "<brain-root>/backtests"
SNAP = BT + "/round2-2026-12/data-snapshot-10y"
MANIFEST = SNAP + "/MANIFEST-10y.tsv"; MANIFEST_SHA = "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb"
SPREAD_CSV = BT + "/paper-fleet/data/kraken_touch_spread_2026-12-03.csv"
SPREAD_SHA = "fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581"
WIN0 = 1483228800    # 2017-01-01 00:00 UTC
SPLIT = 1704067200   # 2024-01-01 00:00 UTC
COINS = ("BTC", "ETH")

def sha(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()

def _manifest():
    assert sha(MANIFEST) == MANIFEST_SHA, "MANIFEST-10y.tsv sha mismatch"
    return pd.read_csv(MANIFEST, sep="\t")

def meas_rt_bps():
    assert sha(SPREAD_CSV) == SPREAD_SHA, "spread csv sha mismatch"
    df = pd.read_csv(SPREAD_CSV); out = {}
    for s, g in df.groupby("symbol"): out[s] = float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max())
    return out

def load(tf="1d", truncate_a=False):
    m = _manifest(); m = m[m.tf == tf]; mb = meas_rt_bps(); out = {}
    step = 86400 if tf == "1d" else 3600
    for coin in COINS:
        r = m[m.coin == coin].iloc[0]; p = f"{SNAP}/{r.file}"
        assert sha(p) == r.sha256, f"parquet sha mismatch {p}"
        d = pd.read_parquet(p).sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
        ts = d.ts.values.astype(np.int64); brk = np.where(np.diff(ts) != step)[0]
        s0 = int(brk[-1] + 1) if len(brk) else 0          # start after the last gap
        if tf == "1h":
            s0 = 0                                         # 1h gaps are kept; placeholder flag carried
        d = d.iloc[s0:].reset_index(drop=True)
        if truncate_a: d = d[d.ts < SPLIT].reset_index(drop=True)
        rt = H.rt_cost(mb.get(coin))
        out[coin] = dict(ts=d.ts.values.astype(np.int64), o=d.o.values.astype(float), h=d.h.values.astype(float),
                         l=d.l.values.astype(float), c=d.c.values.astype(float), v=d.v.values.astype(float),
                         ph=d.placeholder.values.astype(bool), rt=rt, cs=H.c_side(rt), coin=coin)
    return out
