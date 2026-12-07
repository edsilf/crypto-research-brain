"""Batch 04 v2 Fibonacci/phi crypto test.
Pre-registered in prereg-v2.md (sha256 hashed before this run).
Uses the same Coinbase CSVs as v1; Kraken daily is a secondary replication.
"""
from __future__ import annotations
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CB_DATA = ROOT / "data"
KR_DATA = ROOT / "data-kraken"
SEED = 20261203
rng = np.random.default_rng(SEED)

PAIRS = ["BTC-USD", "ETH-USD", "SOL-USD"]
GRID = {"1d": [0.10, 0.15, 0.20, 0.25, 0.30], "1h": [0.03, 0.05, 0.08]}
CANON = {"1d": 0.20, "1h": 0.05}
FIB = [0.382, 0.5, 0.618, 0.786]
NONFIB = [0.33, 0.45, 0.55, 0.70]
K = 0.075
MAXSCAN = 400
NDRAW = 2000
NDRAW_ROBUST = 1000
TRAIN = 0.70
# costs: name -> round-trip percent
COSTS = {
    "gross": 0.0,
    "binanceus_fees_0.02pct": 0.02,
    "binanceus_fees_plus_slip_0.12pct": 0.12,
    "kraken_t3_plus_slip_0.70pct": 0.70,
    "kraken_t1_plus_slip_1.30pct": 1.30,
}
RG = np.round(np.arange(0.30, 0.9001, 0.0025), 4)
T3_FIB = [0.618, 1.0, 1.618]
T3_NBR = [0.5, 0.8, 1.25]
T3_EXTRA = [2.0]

def load(pair, tf, src="coinbase"):
    folder = CB_DATA if src == "coinbase" else KR_DATA
    d = pd.read_csv(folder / f"{pair}_{tf}.csv").sort_values("time").reset_index(drop=True)
    d = d[(d.high > 0) & (d.low > 0)].reset_index(drop=True)
    bl = d[["open", "close"]].min(axis=1)
    bh = d[["open", "close"]].max(axis=1)
    badl = d.low < 0.5 * bl
    badh = d.high > 1.5 * bh
    d.loc[badl, "low"] = bl[badl]
    d.loc[badh, "high"] = bh[badh]
    d.attrs["clipped"] = int(badl.sum() + badh.sum())
    return d

def zigzag(h, l, X):
    piv = []
    n = len(h)
    trend = 0
    hi, hii, lo, loi = h[0], 0, l[0], 0
    for t in range(1, n):
        if trend >= 0:
            if h[t] > hi:
                hi, hii = h[t], t
            if l[t] <= hi * (1 - X) and hii < t:
                piv.append((hii, hi, +1, t))
                trend = -1
                lo, loi = l[t], t
                continue
        if trend <= 0:
            if l[t] < lo:
                lo, loi = l[t], t
            if h[t] >= lo * (1 + X) and loi < t:
                piv.append((loi, lo, -1, t))
                trend = 1
                hi, hii = h[t], t
                continue
    out = []
    for p in piv:
        if out and out[-1][2] == p[2]:
            if (p[2] == 1 and p[1] > out[-1][1]) or (p[2] == -1 and p[1] < out[-1][1]):
                out[-1] = p
        else:
            out.append(p)
    return out

def legs_from(piv):
    L = []
    for a, b in zip(piv[:-1], piv[1:]):
        L.append(dict(ai=a[0], A=a[1], bi=b[0], B=b[1], dirn=b[2], ci=b[3]))
    return L

def norm_paths(h, l, c, leg, scan_end):
    D = leg["B"] - leg["A"]
    s = leg["bi"]
    e = min(scan_end, leg["ci"] + 1 + MAXSCAN + 3 * max(1, leg["bi"] - leg["ai"]))
    e = max(e, s + 1)
    if D > 0:
        deep = (leg["B"] - l[s:e]) / D
        shal = (leg["B"] - h[s:e]) / D
    else:
        deep = (leg["B"] - h[s:e]) / D
        shal = (leg["B"] - l[s:e]) / D
    cl = (leg["B"] - c[s:e]) / D
    return deep, shal, cl, leg["ci"] - s, e

def bounce_outcome(deep, shal, off, r):
    if deep[: off + 1].max() >= r:
        return (0, 0)
    end = min(len(deep), off + 1 + MAXSCAN)
    dw = deep[off + 1 : end]
    sw = shal[off + 1 : end]
    if len(dw) == 0:
        return (0, 0)
    newext = np.where(sw < 0)[0]
    tou = np.where(dw >= r)[0]
    if len(tou) == 0:
        return (0, 0)
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return (0, 0)
    d2 = deep[off + 1 + t0 + 1 :]
    s2 = shal[off + 1 + t0 + 1 :]
    if len(d2) == 0:
        return (0, 0)
    up = np.where(s2 <= r - K)[0]
    dn = np.where(d2 >= r + K)[0]
    fu = up[0] if len(up) else 10**9
    fd = dn[0] if len(dn) else 10**9
    if fu == 10**9 and fd == 10**9:
        return (0, 0)
    return (1, 1 if fu < fd else 0)

def first_touch_offset(deep, shal, off, r):
    """index of first touch within deep, or None"""
    if deep[: off + 1].max() >= r:
        return None
    end = min(len(deep), off + 1 + MAXSCAN)
    dw = deep[off + 1 : end]
    sw = shal[off + 1 : end]
    if len(dw) == 0:
        return None
    tou = np.where(dw >= r)[0]
    newext = np.where(sw < 0)[0]
    if len(tou) == 0:
        return None
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return None
    return off + 1 + t0

def trade_outcome(deep, shal, cl, off, r, rs, dur, B, A, allow_open=False):
    if deep[: off + 1].max() >= r:
        return None, None
    end = min(len(deep), off + 1 + MAXSCAN)
    dw = deep[off + 1 : end]
    sw = shal[off + 1 : end]
    tou = np.where(dw >= r)[0]
    newext = np.where(sw < 0)[0]
    if len(tou) == 0:
        return None, None
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return None, None
    ei = off + 1 + t0
    D = B - A
    L = B - r * D
    up = D > 0
    if deep[ei] >= rs:
        exit_p = B - rs * D
        exit_i = ei
    else:
        T = 3 * max(1, dur)
        d2 = deep[ei + 1 : ei + 1 + T]
        s2 = shal[ei + 1 : ei + 1 + T]
        c2 = cl[ei + 1 : ei + 1 + T]
        if len(d2) == 0:
            return (None, None) if not allow_open else (None, None)
        st = np.where(d2 >= rs)[0]
        tg = np.where(s2 <= 0)[0]
        fs = st[0] if len(st) else 10**9
        ft = tg[0] if len(tg) else 10**9
        if fs == 10**9 and ft == 10**9:
            if len(d2) < T:
                return None, None  # censored / data ended before time stop
            exit_p = B - c2[-1] * D
            exit_i = ei + len(d2)
        elif fs <= ft:
            exit_p = B - rs * D
            exit_i = ei + 1 + fs
        else:
            exit_p = B
            exit_i = ei + 1 + ft
    gross = 100 * ((exit_p / L - 1) if up else (L - exit_p) / L)
    return gross, ei  # ei is offset in the path; caller maps to bar

def prep(tf, X, src="coinbase"):
    legs, pivs = [], []
    for p in PAIRS:
        path = (CB_DATA if src == "coinbase" else KR_DATA) / f"{p}_{tf}.csv"
        if not path.exists():
            continue
        d = load(p, tf, src)
        h, l, c = d.high.values, d.low.values, d.close.values
        times = d.time.values
        piv = zigzag(h, l, X)
        raw_legs = legs_from(piv)
        cut = int(len(d) * TRAIN)
        for g in raw_legs:
            hold = g["ci"] >= cut
            scan_end = cut if (not hold) else len(d)
            deep, shal, cl, off, _ = norm_paths(h, l, c, g, scan_end)
            is_long = g["B"] > g["A"]  # up leg -> long retracement buy
            legs.append(dict(
                pair=p, hold=hold, deep=deep, shal=shal, cl=cl, off=off,
                dur=g["bi"] - g["ai"], A=g["A"], B=g["B"], ci=g["ci"],
                bi=g["bi"], is_long=is_long, time_ci=int(times[g["ci"]]),
                time_bi=int(times[g["bi"]]),
            ))
        pivs.append(dict(pair=p, piv=piv, cut=cut, n=len(d), times=times))
    return legs, pivs

def bounce_table(legs):
    Tg = np.zeros((len(legs), len(RG)), int)
    Bg = np.zeros_like(Tg)
    touch_off = np.full((len(legs), len(RG)), -1, int)
    ex = {r: np.zeros((len(legs), 2), int) for r in FIB + NONFIB}
    ex_off = {r: np.full(len(legs), -1, int) for r in FIB + NONFIB}
    for i, g in enumerate(legs):
        for j, r in enumerate(RG):
            Tg[i, j], Bg[i, j] = bounce_outcome(g["deep"], g["shal"], g["off"], r)
            to = first_touch_offset(g["deep"], g["shal"], g["off"], r)
            if to is not None:
                touch_off[i, j] = to
        for r in ex:
            ex[r][i] = bounce_outcome(g["deep"], g["shal"], g["off"], r)
            to = first_touch_offset(g["deep"], g["shal"], g["off"], r)
            if to is not None:
                ex_off[r][i] = to
    return Tg, Bg, ex, touch_off, ex_off

def event_times_t1(legs, ex_off, mask):
    """unix time of first Fib touch (any of 4), fallback confirm time"""
    out = []
    idx = np.where(mask)[0]
    for i in idx:
        offs = [ex_off[r][i] for r in FIB if ex_off[r][i] >= 0]
        if offs:
            # path index 0 is bi; time approx: use confirm time (same week almost always)
            out.append(legs[i]["time_ci"])
        else:
            out.append(legs[i]["time_ci"])
    return np.array(out, dtype=np.int64)

def week_id(ts):
    return ts // (7 * 86400)

def test1(Tg, Bg, ex, mask, draws=NDRAW):
    tf = sum(int(ex[r][mask, 0].sum()) for r in FIB)
    bf = sum(int(ex[r][mask, 1].sum()) for r in FIB)
    tn = sum(int(ex[r][mask, 0].sum()) for r in NONFIB)
    bn = sum(int(ex[r][mask, 1].sum()) for r in NONFIB)
    rate = bf / tf if tf else np.nan
    Tm = Tg[mask].sum(0)
    Bm = Bg[mask].sum(0)
    lo, hi = np.searchsorted(RG, 0.33), np.searchsorted(RG, 0.83)
    null = []
    for _ in range(draws):
        js = rng.integers(lo, hi + 1, 4)
        t = Tm[js].sum()
        null.append(Bm[js].sum() / t if t else np.nan)
    null = np.array(null)
    null = null[~np.isnan(null)]
    p = (1 + (null >= rate).sum()) / (1 + len(null)) if len(null) else np.nan
    per = {r: (int(ex[r][mask, 0].sum()), int(ex[r][mask, 1].sum())) for r in FIB + NONFIB}
    return dict(
        touches=int(tf), bounces=int(bf), fib_rate=float(rate) if tf else np.nan,
        nonfib_rate=(bn / tn if tn else np.nan), nonfib_touches=int(tn),
        null_mean=float(null.mean()) if len(null) else np.nan,
        null_p95=float(np.percentile(null, 95)) if len(null) else np.nan,
        fib_minus_null=float(rate - null.mean()) if tf and len(null) else np.nan,
        p=float(p), per_level=per,
    ), null

def test2(pivs, which):
    depths, times = [], []
    for pv in pivs:
        P = pv["piv"]
        for a, b, c in zip(P[:-2], P[1:-1], P[2:]):
            hold = c[3] >= pv["cut"]
            if (which == "hold") != hold:
                continue
            depths.append(abs(c[1] - b[1]) / abs(b[1] - a[1]))
            times.append(int(pv["times"][c[3]]))
    depths = np.array(depths)
    times = np.array(times, dtype=np.int64)
    mid = side = 0
    per = {}
    for f in FIB:
        m = ((depths >= f - 0.02) & (depths <= f + 0.02)).sum()
        s = (((depths >= f - 0.06) & (depths < f - 0.02)) | ((depths > f + 0.02) & (depths <= f + 0.06))).sum()
        mid += int(m); side += int(s)
        per[f] = (int(m), int(s))
    n = mid + side
    p = stats.binomtest(mid, n, 1 / 3, alternative="greater").pvalue if n else np.nan
    return dict(
        n_retracements=len(depths), mid=int(mid), side=int(side),
        share=(mid / n if n else np.nan), expected=1 / 3, p=float(p) if n else np.nan,
        per_level=per,
    ), depths, times

def hit_at(rat, targets, tol=0.075):
    if len(rat) == 0:
        return {t: np.nan for t in targets}
    return {t: float(np.mean(np.abs(rat / t - 1) <= tol)) for t in targets}

def test3(pivs, which, draws=NDRAW):
    rat, times = [], []
    for pv in pivs:
        P = pv["piv"]
        for a, b, c in zip(P[:-2], P[1:-1], P[2:]):
            hold = c[3] >= pv["cut"]
            if (which == "hold") != hold:
                continue
            d1 = b[0] - a[0]
            d2 = c[0] - b[0]
            if d1 >= 3 and d2 >= 3:
                rat.append(d2 / d1)
                times.append(int(pv["times"][c[3]]))
    rat = np.array(rat)
    times = np.array(times, dtype=np.int64)
    ht_fib = hit_at(rat, T3_FIB)
    ht_nbr = hit_at(rat, T3_NBR)
    ht_x = hit_at(rat, T3_EXTRA)
    avg_fib = float(np.mean(list(ht_fib.values()))) if len(rat) else np.nan
    avg_nbr = float(np.mean(list(ht_nbr.values()))) if len(rat) else np.nan
    diff = avg_fib - avg_nbr if len(rat) else np.nan
    # biased v1-style null, labelled as such
    def v1hit(ms):
        return np.mean(np.any(np.abs(rat[:, None] / np.array(ms)[None, :] - 1) <= 0.075, axis=1))
    obs_v1 = float(v1hit(T3_FIB)) if len(rat) else np.nan
    null_v1 = np.array([v1hit(np.exp(rng.uniform(np.log(0.4), np.log(2.6), 3))) for _ in range(min(draws, 1000))]) if len(rat) else np.array([])
    p_v1 = (1 + (null_v1 >= obs_v1).sum()) / (1 + len(null_v1)) if len(null_v1) else np.nan
    return dict(
        n_ratios=len(rat),
        hit_fib=ht_fib, hit_nbr=ht_nbr, hit_extra=ht_x,
        avg_fib=avg_fib, avg_nbr=avg_nbr, diff=diff,
        hit_1_only=ht_fib.get(1.0, np.nan),
        v1_biased_hit=obs_v1,
        v1_biased_null_mean=float(null_v1.mean()) if len(null_v1) else np.nan,
        v1_biased_p=(float(p_v1) if (isinstance(p_v1, (int, float, np.floating)) and not np.isnan(p_v1)) else np.nan),
    ), rat, times

def test4(legs, mask, long_only=True, draws=NDRAW):
    idx = np.array([i for i in np.where(mask)[0] if (legs[i]["is_long"] or not long_only)])
    def run(r, rs):
        out = []  # (gross, entry_time or None)
        for i in idx:
            g = legs[i]
            v, ei = trade_outcome(g["deep"], g["shal"], g["cl"], g["off"], r, rs, g["dur"], g["B"], g["A"])
            if v is None:
                out.append((None, None))
            else:
                # map path offset to time: path 0 = bi
                bar = g["bi"] + ei
                # we don't have per-bar times on the leg; use ci as week-level proxy plus offset in seconds
                # Better: store nothing; use time_ci (same week for daily; hourly may spill). Use time_ci.
                out.append((v, g["time_ci"]))
        return out
    fib = run(0.618, 0.806)
    fibv = np.array([v for v, t in fib if v is not None])
    fibt = np.array([t for v, t in fib if v is not None], dtype=np.int64)
    res = dict(
        n_trades=len(fibv),
        gross_mean=float(fibv.mean()) if len(fibv) else np.nan,
        win_rate=float((fibv > 0).mean()) if len(fibv) else np.nan,
        long_only=long_only,
    )
    for nm, cst in COSTS.items():
        net = fibv - cst
        res[f"net_mean_{nm}"] = float(net.mean()) if len(net) else np.nan
        res[f"t_p_vs0_{nm}"] = float(stats.ttest_1samp(net, 0, alternative="greater").pvalue) if len(net) > 2 else np.nan
    for r, rs in [(0.55, 0.738), (0.70, 0.888)]:
        v = np.array([x for x, t in run(r, rs) if x is not None])
        res[f"nonfib_{r}_n"] = len(v)
        res[f"nonfib_{r}_gross_mean"] = float(v.mean()) if len(v) else np.nan
    rg = RG[(RG >= 0.45) & (RG <= 0.75)]
    M = np.full((len(idx), len(rg)), np.nan)
    for j, r in enumerate(rg):
        for k, (v, t) in enumerate(run(r, r + 0.188)):
            if v is not None:
                M[k, j] = v
    null = []
    for _ in range(draws):
        js = rng.integers(0, len(rg), len(idx))
        vals = M[np.arange(len(idx)), js]
        vals = vals[~np.isnan(vals)]
        null.append(vals.mean() if len(vals) else np.nan)
    null = np.array(null)
    null = null[~np.isnan(null)]
    res["placebo_gross_mean"] = float(null.mean()) if len(null) else np.nan
    res["placebo_p95"] = float(np.percentile(null, 95)) if len(null) else np.nan
    if len(fibv) and len(null):
        res["p_vs_placebo"] = float((1 + (null >= res["gross_mean"]).sum()) / (1 + len(null)))
    else:
        res["p_vs_placebo"] = np.nan
    res["profile"] = {float(r): float(np.nanmean(M[:, j])) for j, r in enumerate(rg)}
    return res, null, fibv, fibt

def block_bootstrap_rate(values, times, n_boot=NDRAW, stat=np.mean):
    """values aligned with unix times; joint week blocks. returns (lo, hi, boot_mean) 95% CI"""
    if len(values) < 3:
        return (np.nan, np.nan, np.nan)
    w = week_id(times)
    weeks = np.unique(w)
    buckets = {ww: values[w == ww] for ww in weeks}
    keys = np.array(list(buckets.keys()))
    boots = []
    for _ in range(n_boot):
        samp = rng.choice(keys, size=len(keys), replace=True)
        parts = [buckets[k] for k in samp]
        if not parts:
            continue
        arr = np.concatenate(parts)
        if len(arr) == 0:
            continue
        boots.append(stat(arr))
    boots = np.array(boots)
    if len(boots) < 20:
        return (np.nan, np.nan, np.nan)
    return (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5)), float(boots.mean()))

def t1_block_ci(legs, ex, ex_off, mask, n_boot=NDRAW):
    """CI for fib bounce rate and fib-minus-a-fixed-null is hard; do CI on fib rate using touch-level bounce indicators.
    Each Fib level touch is an event at time_ci (week-level). We pool the 4 levels' bounce 0/1."""
    ev_b, ev_t = [], []
    for i in np.where(mask)[0]:
        for r in FIB:
            if ex[r][i, 0] == 1:
                ev_b.append(ex[r][i, 1])
                ev_t.append(legs[i]["time_ci"])
    ev_b = np.array(ev_b, float)
    ev_t = np.array(ev_t, dtype=np.int64)
    return block_bootstrap_rate(ev_b, ev_t, n_boot)

def t2_block_ci(depths, times, n_boot=NDRAW):
    if len(depths) == 0:
        return (np.nan, np.nan, np.nan)
    mid = ((depths[:, None] >= np.array(FIB) - 0.02) & (depths[:, None] <= np.array(FIB) + 0.02)).any(axis=1)
    # actually share is mid/(mid+side) among those in any band. Recompute per event:
    in_mid = np.zeros(len(depths), dtype=bool)
    in_side = np.zeros(len(depths), dtype=bool)
    for f in FIB:
        in_mid |= (depths >= f - 0.02) & (depths <= f + 0.02)
        in_side |= ((depths >= f - 0.06) & (depths < f - 0.02)) | ((depths > f + 0.02) & (depths <= f + 0.06))
    use = in_mid | in_side
    if use.sum() < 3:
        return (np.nan, np.nan, np.nan)
    y = in_mid[use].astype(float)
    t = times[use]
    return block_bootstrap_rate(y, t, n_boot)

def t3_block_ci(rat, times, n_boot=NDRAW):
    if len(rat) < 3:
        return (np.nan, np.nan, np.nan)
    def diff_stat(arr):
        hf = np.mean([np.mean(np.abs(arr / t - 1) <= 0.075) for t in T3_FIB])
        hn = np.mean([np.mean(np.abs(arr / t - 1) <= 0.075) for t in T3_NBR])
        return hf - hn
    return block_bootstrap_rate(rat, times, n_boot, stat=diff_stat)

def holm(ps):
    ks = sorted(ps, key=lambda k: ps[k])
    m = len(ks)
    adj, run = {}, 0.0
    for i, k in enumerate(ks):
        run = max(run, min(1.0, (m - i) * ps[k]))
        adj[k] = run
    return adj

def pack_t4(res):
    return {k: v for k, v in res.items() if k != "profile"}

def run_one(tf, X, src, draws):
    legs, pivs = prep(tf, X, src)
    Tg, Bg, ex, touch_off, ex_off = bounce_table(legs)
    out = {}
    for per in ["train", "hold"]:
        mask = np.array([g["hold"] == (per == "hold") for g in legs])
        r1, n1 = test1(Tg, Bg, ex, mask, draws=draws)
        r2, dep, t2t = test2(pivs, per)
        r3, rat, t3t = test3(pivs, per, draws=draws)
        r4L, n4L, v4L, t4L = test4(legs, mask, long_only=True, draws=draws)
        r4B, n4B, v4B, t4B = test4(legs, mask, long_only=False, draws=draws)
        # block-bootstrap CIs (hold and train)
        c1 = t1_block_ci(legs, ex, ex_off, mask, n_boot=draws)
        c2 = t2_block_ci(dep, t2t, n_boot=draws)
        c3 = t3_block_ci(rat, t3t, n_boot=draws)
        c4g = block_bootstrap_rate(v4L, t4L, n_boot=draws) if len(v4L) else (np.nan, np.nan, np.nan)
        c4n = block_bootstrap_rate(v4L - COSTS["binanceus_fees_plus_slip_0.12pct"], t4L, n_boot=draws) if len(v4L) else (np.nan, np.nan, np.nan)
        r1["fib_rate_ci95_block"] = [c1[0], c1[1]]
        r2["share_ci95_block"] = [c2[0], c2[1]]
        r3["diff_ci95_block"] = [c3[0], c3[1]]
        # one-sided p for T3 from bootstrap: share of boot diffs <= 0
        # approximate using CI: if we stored boots we'd compute; use a quick rerun? skip stored. Use CI crossing 0.
        # Compute p as fraction via a second function — already have only percentiles. Do a dedicated p.
        r3["p_neighbour"] = t3_bootstrap_p(rat, t3t, draws)
        r4L["gross_ci95_block"] = [c4g[0], c4g[1]]
        r4L["net_0.12_ci95_block"] = [c4n[0], c4n[1]]
        pa = {}
        for p in PAIRS:
            m = mask & np.array([g["pair"] == p for g in legs])
            a1, _ = test1(Tg, Bg, ex, m, draws=min(draws, 500))
            a4, _, _, _ = test4(legs, m, long_only=True, draws=min(draws, 500))
            pa[p] = dict(
                t1_fib_rate=a1["fib_rate"], t1_touches=a1["touches"], t1_null_mean=a1["null_mean"], t1_p=a1["p"],
                t4_n=a4["n_trades"], t4_gross=a4["gross_mean"],
                t4_net_0_12=a4.get("net_mean_binanceus_fees_plus_slip_0.12pct"),
                t4_net_0_70=a4.get("net_mean_kraken_t3_plus_slip_0.70pct"),
                t4_placebo=a4["placebo_gross_mean"], t4_p=a4["p_vs_placebo"],
            )
        out[per] = dict(
            n_legs=int(mask.sum()),
            test1=r1, test2=r2, test3=r3,
            test4_long=pack_t4(r4L), test4_both=pack_t4(r4B),
            per_asset=pa, t4_profile_long=r4L.get("profile", {}),
        )
        if per == "hold" and src == "coinbase" and abs(X - CANON[tf]) < 1e-12:
            # charts
            fig, ax = plt.subplots(1, 3, figsize=(16, 4.2))
            ax[0].hist(n1, bins=40, color="#999")
            ax[0].axvline(r1["fib_rate"], color="goldenrod", lw=3, label=f"Fib {r1['fib_rate']:.3f}")
            ax[0].axvline(r1["nonfib_rate"], color="steelblue", ls="--", label=f"non-Fib {r1['nonfib_rate']:.3f}")
            ax[0].set_title(f"{tf} HOLDOUT T1 bounce vs random sets (p={r1['p']:.3f})", fontsize=9)
            ax[0].legend(fontsize=8)
            if len(dep):
                ax[1].hist(dep[(dep > 0.15) & (dep < 1.0)], bins=np.arange(0.15, 1.0, 0.01), color="#999")
            for f in FIB:
                ax[1].axvline(f, color="goldenrod")
            ax[1].set_title(f"{tf} HOLDOUT depths (n={len(dep)})", fontsize=9)
            prof = r4L.get("profile", {})
            if prof:
                ax[2].plot(list(prof.keys()), list(prof.values()), color="#555", label="long-only gross by entry")
            ax[2].axvline(0.618, color="goldenrod")
            ax[2].axhline(0.12, color="red", ls=":", label="Binance.US+slip 0.12%")
            ax[2].axhline(0.70, color="purple", ls=":", label="Kraken 0.70%")
            ax[2].set_title(f"{tf} T4 long-only gross {r4L['gross_mean']:.3f}% n={r4L['n_trades']} p={r4L['p_vs_placebo']:.3f}", fontsize=8)
            ax[2].legend(fontsize=7)
            plt.tight_layout()
            plt.savefig(HERE / f"chart_holdout_{tf}.png", dpi=110)
            plt.close()
    return out

def t3_bootstrap_p(rat, times, n_boot):
    """one-sided p = share of block-boot diffs (fib-nbr) <= 0, plus 1/(n+1)"""
    if len(rat) < 3:
        return np.nan
    w = week_id(times)
    weeks = np.unique(w)
    buckets = {ww: rat[w == ww] for ww in weeks}
    keys = np.array(list(buckets.keys()))
    n_le = 0
    n_ok = 0
    for _ in range(n_boot):
        samp = rng.choice(keys, size=len(keys), replace=True)
        arr = np.concatenate([buckets[k] for k in samp])
        if len(arr) == 0:
            continue
        hf = np.mean([np.mean(np.abs(arr / t - 1) <= 0.075) for t in T3_FIB])
        hn = np.mean([np.mean(np.abs(arr / t - 1) <= 0.075) for t in T3_NBR])
        n_ok += 1
        if (hf - hn) <= 0:
            n_le += 1
    return float((1 + n_le) / (1 + n_ok)) if n_ok else np.nan

if __name__ == "__main__":
    t0 = time.time()
    R = dict(canonical=CANON, seed=SEED, costs=COSTS, prereg="prereg-v2.md")
    holdp = {}
    # Coinbase, all X
    for tf in ["1d", "1h"]:
        R.setdefault("coinbase", {})[tf] = {}
        for X in GRID[tf]:
            draws = NDRAW if abs(X - CANON[tf]) < 1e-12 else NDRAW_ROBUST
            print(f"CB {tf} X={X} draws={draws}", flush=True)
            R["coinbase"][tf][str(X)] = run_one(tf, X, "coinbase", draws)
            if abs(X - CANON[tf]) < 1e-12:
                h = R["coinbase"][tf][str(X)]["hold"]
                holdp[f"{tf}_T1"] = h["test1"]["p"]
                holdp[f"{tf}_T2"] = h["test2"]["p"]
                holdp[f"{tf}_T3"] = h["test3"]["p_neighbour"]
                holdp[f"{tf}_T4"] = h["test4_long"]["p_vs_placebo"]
    R["holm_adjusted_holdout"] = holm(holdp)
    R["raw_holdout_p"] = holdp
    # Kraken daily, canonical + all daily X as descriptive
    R["kraken"] = {"1d": {}}
    for X in GRID["1d"]:
        draws = NDRAW if abs(X - CANON["1d"]) < 1e-12 else NDRAW_ROBUST
        print(f"KR 1d X={X} draws={draws}", flush=True)
        R["kraken"]["1d"][str(X)] = run_one("1d", X, "kraken", draws)

    def jdefault(o):
        if hasattr(o, "item"):
            return o.item()
        return str(o)
    json.dump(R, open(HERE / "results.json", "w"), indent=1, default=jdefault)

    rows = []
    def add_row(src, tf, X, per, blk):
        t1, t2, t3, t4 = blk["test1"], blk["test2"], blk["test3"], blk["test4_long"]
        t4b = blk["test4_both"]
        rows.append(dict(
            src=src, tf=tf, X=X, period=per, n_legs=blk["n_legs"],
            t1_touches=t1["touches"], t1_fib_rate=t1["fib_rate"],
            t1_nonfib=t1["nonfib_rate"], t1_null_mean=t1["null_mean"],
            t1_fib_minus_null=t1.get("fib_minus_null"),
            t1_p=t1["p"], t1_ci_lo=(t1.get("fib_rate_ci95_block") or [np.nan, np.nan])[0],
            t1_ci_hi=(t1.get("fib_rate_ci95_block") or [np.nan, np.nan])[1],
            t2_n=t2["n_retracements"], t2_share=t2["share"], t2_p=t2["p"],
            t2_ci_lo=(t2.get("share_ci95_block") or [np.nan, np.nan])[0],
            t2_ci_hi=(t2.get("share_ci95_block") or [np.nan, np.nan])[1],
            t3_n=t3["n_ratios"], t3_avg_fib=t3["avg_fib"], t3_avg_nbr=t3["avg_nbr"],
            t3_diff=t3["diff"], t3_p=t3["p_neighbour"],
            t3_ci_lo=(t3.get("diff_ci95_block") or [np.nan, np.nan])[0],
            t3_ci_hi=(t3.get("diff_ci95_block") or [np.nan, np.nan])[1],
            t3_v1_biased_p=t3.get("v1_biased_p"),
            t4L_n=t4["n_trades"], t4L_gross=t4["gross_mean"], t4L_win=t4["win_rate"],
            t4L_net_0_02=t4.get("net_mean_binanceus_fees_0.02pct"),
            t4L_net_0_12=t4.get("net_mean_binanceus_fees_plus_slip_0.12pct"),
            t4L_net_0_70=t4.get("net_mean_kraken_t3_plus_slip_0.70pct"),
            t4L_net_1_30=t4.get("net_mean_kraken_t1_plus_slip_1.30pct"),
            t4L_placebo=t4["placebo_gross_mean"], t4L_p=t4["p_vs_placebo"],
            t4L_gross_ci_lo=(t4.get("gross_ci95_block") or [np.nan, np.nan])[0],
            t4L_gross_ci_hi=(t4.get("gross_ci95_block") or [np.nan, np.nan])[1],
            t4B_n=t4b["n_trades"], t4B_gross=t4b["gross_mean"], t4B_p=t4b["p_vs_placebo"],
            t4B_net_0_12=t4b.get("net_mean_binanceus_fees_plus_slip_0.12pct"),
            t4B_net_0_70=t4b.get("net_mean_kraken_t3_plus_slip_0.70pct"),
        ))
    for src in ["coinbase", "kraken"]:
        if src not in R:
            continue
        for tf, xd in R[src].items():
            for Xs, blk in xd.items():
                for per in ["train", "hold"]:
                    add_row(src, tf, float(Xs), per, blk[per])
    pd.DataFrame(rows).to_csv(HERE / "results_summary.csv", index=False)
    pa = []
    for src in ["coinbase", "kraken"]:
        for tf, xd in R.get(src, {}).items():
            for Xs, blk in xd.items():
                for per in ["train", "hold"]:
                    for p, v in blk[per]["per_asset"].items():
                        pa.append(dict(src=src, tf=tf, X=float(Xs), period=per, pair=p, **v))
    pd.DataFrame(pa).to_csv(HERE / "results_per_asset.csv", index=False)
    print("HOLM", R["holm_adjusted_holdout"])
    print("RAW p", holdp)
    print(pd.DataFrame(rows).query("src=='coinbase' and period=='hold'")[
        ["tf","X","t1_fib_rate","t1_null_mean","t1_p","t3_diff","t3_p","t4L_n","t4L_gross","t4L_net_0_12","t4L_net_0_70","t4L_p"]
    ].to_string(index=False))
    print("elapsed_s", round(time.time() - t0, 1))
