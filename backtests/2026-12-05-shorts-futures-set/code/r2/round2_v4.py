"""Amendment 4 overrides, applied at import time. IMPORT THIS FIRST (before common_v2/engine/variants/controls/pipeline).
- window: start 2017-01-01 07:00 UTC, cap 2027-01-01 07:00 UTC, SPLIT 2024-01-01 17:00 UTC, END_EXCL 2026-12-04 07:00 UTC (env ROUND2_END_EXCL may override for synthetic use)
- snapshot: data-snapshot-10y (env ROUND2_SNAP may override)
- variants.f_setups: zigzag per contiguous segment, 40-bar warm-up per segment (sec 6.1)
- controls.phi_placebo_rho: exclusion [phi*0.97/1.03, phi*1.03/0.97] (sec 6.2)
- pipeline.slices: full / 2022-01-01 00:00 MST / 2026-01-01 00:00 MST (sec 3)"""
import os, sys
from pathlib import Path
for m in ("common_v2", "engine", "variants", "controls", "pipeline", "synthetic"):
    assert m not in sys.modules, f"round2_v4 must be imported before {m}"
BASE = Path(__file__).resolve().parent.parent
os.environ.setdefault("ROUND2_SNAP", str(BASE / "data-snapshot-10y"))
os.environ.setdefault("ROUND2_END_EXCL", "1796367600")
import numpy as np
import common_v2 as C
C.WINDOW_START = 1483254000; C.CAP_END = 1798786800; C.SPLIT = 1704128400
C.TRAIN_START = C.WINDOW_START; C.TRAIN_END_EXCL = C.SPLIT; C.END_EXCL = int(os.environ["ROUND2_END_EXCL"])
assert C.END_EXCL <= C.CAP_END
import signals as S, engine as E, variants as V, controls as K, pipeline as PL
assert E.block_bounds("train") == (1483254000, 1704128400)

PHI = 1.6180339887; EXCL = (PHI * 0.97 / 1.03, PHI * 1.03 / 0.97)
def phi_placebo_rho(rng, phi=PHI):
    lo, hi = phi * 0.97 / 1.03, phi * 1.03 / 0.97
    while True:
        r = rng.uniform(1.30, 2.00)
        if not (lo <= r <= hi): return r
K.phi_placebo_rho = phi_placebo_rho

def segments(valid):
    """[start, end) index pairs of runs of True"""
    v = np.concatenate([[False], valid, [False]]).astype(int); d = np.diff(v)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))

def f_setups(mkt, tf):
    cache = mkt.__dict__.setdefault("_vcache", {}); key = ("F", tf)
    if key not in cache:
        d = {}
        for coin in mkt.coins:
            df = mkt.native(coin, tf); h, l, c = df.h.values, df.l.values, df.c.values
            atr = C.atr_wilder(h, l, c, 14); elig = C.eligible_from(df, V.WARM["F"][tf], tf); legs = []
            for s0, s1 in segments(~np.isnan(c)):
                if s1 - s0 < V.WARM["F"][tf]: continue
                seg_elig = max(elig, s0 + V.WARM["F"][tf] - 1)
                for conf, ia, A, ib, B in S.zigzag_up_setups(h[s0:s1], l[s0:s1], atr[s0:s1]):
                    conf += s0; ia += s0; ib += s0
                    if ia < seg_elig or B <= A: continue
                    ml = l[ib + 1:conf + 1].min() if conf >= ib + 1 else np.inf
                    legs.append(dict(conf=conf, ia=ia, ib=ib, A=A, B=B, D=max(ib - ia, 1), minlow=ml))
            d[coin] = (df, elig, legs)
        cache[key] = d
    return cache[key]
V.f_setups = f_setups

S2022 = 1641020400; S2026 = 1767250800
def slices(trades, end_excl=None):
    end_excl = C.END_EXCL if end_excl is None else end_excl; out = {}
    for name, lo in (("full", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
        d = trades[(trades.fill_t >= lo) & (trades.fill_t < end_excl) & trades.scored] if len(trades) else trades
        out[name] = dict(n=int(len(d)), mean=float(d.ret_on_eq.mean()) if len(d) else None)
    return out
PL.slices = slices
