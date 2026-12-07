#!/usr/bin/env python3
"""Kraken Fib retracement test + two alternative swing/bounce definitions.
Pre-registered: test_plan.md (written before this script was run for results).
Run: ./run.sh
"""
from __future__ import annotations
import json, math, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
import bt_common as bt

DATA = HERE / "data"
PAIRS = bt.PAIRS
SEED = bt.SEED
RNG = np.random.default_rng(SEED)
TRAIN = bt.TRAIN_FRAC
FIB = [0.382, 0.5, 0.618, 0.786]
NONFIB = [0.33, 0.45, 0.55, 0.70]
K = 0.075
MAXSCAN = 400
NDRAW = 2000
COST = bt.COST_RT  # 40 bps, subtracted from fractional? we work in percent
COST_PCT = COST * 100.0
RG = np.round(np.arange(0.30, 0.9001, 0.0025), 4)
GRID_X = {"1d": [0.10, 0.15, 0.20, 0.25, 0.30], "1h": [0.03, 0.05, 0.08]}
GRID_N = {"1d": [2.0, 3.0, 4.0], "1h": [2.0, 3.0, 4.0]}
WF_CUTS = [0.40, 0.55, 0.70]


def load_all(tf):
    out = {}
    for p in PAIRS:
        d = bt.load_ohlc(DATA, p, tf)
        d.attrs["pair"] = p
        out[p] = d
    return out


def zigzag_pct(h, l, X):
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


def atr14(h, l, c):
    n = len(c)
    tr = np.empty(n)
    tr[0] = h[0] - l[0]
    for i in range(1, n):
        tr[i] = max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1]))
    atr = np.full(n, np.nan)
    if n >= 14:
        atr[13] = tr[:14].mean()
        for i in range(14, n):
            atr[i] = (atr[i - 1] * 13 + tr[i]) / 14
    return atr


def zigzag_atr(h, l, c, N):
    atr = atr14(h, l, c)
    piv = []
    n = len(h)
    trend = 0
    hi, hii, lo, loi = h[0], 0, l[0], 0
    for t in range(1, n):
        thresh = atr[t - 1] * N
        ok = np.isfinite(thresh)
        if trend >= 0:
            if h[t] > hi:
                hi, hii = h[t], t
            if ok and hii < t and (hi - l[t]) >= thresh:
                piv.append((hii, hi, +1, t))
                trend = -1
                lo, loi = l[t], t
                continue
        if trend <= 0:
            if l[t] < lo:
                lo, loi = l[t], t
            if ok and loi < t and (h[t] - lo) >= thresh:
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
        L.append(dict(ai=a[0], A=a[1], bi=b[0], B=b[1], dirn=b[2], ci=b[3], dur=b[0] - a[0]))
    return L


def path_arrays(h, l, o, c, leg, max_end):
    D = leg["B"] - leg["A"]
    s = leg["bi"]
    e = min(max_end, len(h), leg["ci"] + 1 + MAXSCAN + 3 * max(1, leg["bi"] - leg["ai"]))
    if e <= s:
        return None
    if D > 0:
        deep = (leg["B"] - l[s:e]) / D
        shal = (leg["B"] - h[s:e]) / D
        dopn = (leg["B"] - o[s:e]) / D
    else:
        deep = (leg["B"] - h[s:e]) / D
        shal = (leg["B"] - l[s:e]) / D
        dopn = (leg["B"] - o[s:e]) / D
    cl = (leg["B"] - c[s:e]) / D
    off = leg["ci"] - s
    if off < 0 or off >= len(deep):
        return None
    return dict(deep=deep, shal=shal, dopn=dopn, cl=cl, off=off, D=D, A=leg["A"], B=leg["B"],
                dur=leg["dur"], ci=leg["ci"], bi=leg["bi"], s=s)


def bounce_k(g, r, k=K):
    deep, shal, off = g["deep"], g["shal"], g["off"]
    if deep[: off + 1].max() >= r:
        return (0, 0)
    end = min(len(deep), off + 1 + MAXSCAN)
    dw, sw = deep[off + 1:end], shal[off + 1:end]
    if len(dw) == 0:
        return (0, 0)
    newext = np.where(sw < 0)[0]
    tou = np.where(dw >= r)[0]
    if len(tou) == 0:
        return (0, 0)
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return (0, 0)
    d2, s2 = deep[off + 1 + t0 + 1:], shal[off + 1 + t0 + 1:]
    if len(d2) == 0:
        return (0, 0)
    up = np.where(s2 <= r - k)[0]
    dn = np.where(d2 >= r + k)[0]
    fu = up[0] if len(up) else 10**9
    fd = dn[0] if len(dn) else 10**9
    if fu == 10**9 and fd == 10**9:
        return (0, 0)
    return (1, 1 if fu < fd else 0)


def bounce_close(g, r, close_pct=0.005, horizon=10):
    deep, cl, off, D, B = g["deep"], g["cl"], g["off"], g["D"], g["B"]
    if deep[: off + 1].max() >= r:
        return (0, 0)
    end = min(len(deep), off + 1 + MAXSCAN)
    dw = deep[off + 1:end]
    if len(dw) == 0:
        return (0, 0)
    shal = g["shal"][off + 1:end]
    tou = np.where(dw >= r)[0]
    newext = np.where(shal < 0)[0]
    if len(tou) == 0:
        return (0, 0)
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return (0, 0)
    # L = B - r*D; close-depth vs r; 0.5% of price at the touch close
    ei = off + 1 + t0
    if ei >= len(cl):
        return (0, 0)
    # touch close price
    L = B - r * D
    touch_close = B - cl[ei] * D
    if touch_close == 0:
        return (0, 0)
    k_depth = close_pct * abs(touch_close) / abs(D)  # depth units for 0.5% of price
    cwin = cl[ei: ei + 1 + horizon]
    if len(cwin) == 0:
        return (0, 0)
    # same-bar close already 0.5% through L -> fail; already 0.5% back -> bounce
    through = cwin >= (r + k_depth)
    back = cwin <= (r - k_depth)
    if through[0]:
        return (1, 0)
    if back[0]:
        return (1, 1)
    if len(cwin) == 1:
        return (1, 0)
    th = np.where(through[1:])[0]
    bk = np.where(back[1:])[0]
    ft = th[0] if len(th) else 10**9
    fb = bk[0] if len(bk) else 10**9
    if ft == 10**9 and fb == 10**9:
        return (1, 0)
    return (1, 1 if fb < ft else 0)


def _entry_fill(g, r):
    """Return (entry_index_in_path, entry_price) or None."""
    deep, shal, dopn, off, D, B = g["deep"], g["shal"], g["dopn"], g["off"], g["D"], g["B"]
    if deep[: off + 1].max() >= r:
        return None
    end = min(len(deep), off + 1 + MAXSCAN)
    dw, sw = deep[off + 1:end], shal[off + 1:end]
    tou = np.where(dw >= r)[0]
    newext = np.where(sw < 0)[0]
    if len(tou) == 0:
        return None
    t0 = tou[0]
    if len(newext) and newext[0] <= t0:
        return None
    ei = off + 1 + t0
    L = B - r * D
    # if open already through L in retracement direction (dopn[ei] >= r), fill at open
    if dopn[ei] >= r:
        entry = B - dopn[ei] * D
    else:
        entry = L
    return ei, float(entry), float(L)


def trade_def0(g, r, rs, ts_arr):
    got = _entry_fill(g, r)
    if got is None:
        return None
    ei, entry, L = got
    D, B, dur = g["D"], g["B"], max(1, g["dur"])
    up = D > 0
    stop_p = B - rs * D
    target_p = B
    # same-bar after entry
    if g["deep"][ei] >= rs:
        # if open also through stop, exit at open (already in entry if gapped past stop)
        if g["dopn"][ei] >= rs:
            exit_p = B - g["dopn"][ei] * D
        else:
            exit_p = stop_p
        xj = ei
    else:
        T = 3 * dur
        d2 = g["deep"][ei + 1: ei + 1 + T]
        s2 = g["shal"][ei + 1: ei + 1 + T]
        c2 = g["cl"][ei + 1: ei + 1 + T]
        o2 = g["dopn"][ei + 1: ei + 1 + T]
        if len(d2) == 0:
            return None
        st = np.where(d2 >= rs)[0]
        tg = np.where(s2 <= 0)[0]
        fs = st[0] if len(st) else 10**9
        ft = tg[0] if len(tg) else 10**9
        if fs == 10**9 and ft == 10**9:
            if len(d2) < T:
                return None
            exit_p = B - c2[-1] * D
            xj = ei + 1 + (len(d2) - 1)
        elif fs <= ft:
            # gap through stop -> fill at open
            if o2[fs] >= rs:
                exit_p = B - o2[fs] * D
            else:
                exit_p = stop_p
            xj = ei + 1 + fs
        else:
            if o2[ft] <= 0:  # open already through target
                exit_p = B - o2[ft] * D
            else:
                exit_p = target_p
            xj = ei + 1 + ft
    if entry == 0:
        return None
    gross = (exit_p / entry - 1.0) if up else (entry - exit_p) / entry
    net = gross - 2 * bt.COST_PER_FILL
    entry_ts = int(ts_arr[g["s"] + ei])
    exit_ts = int(ts_arr[g["s"] + xj])
    return dict(gross=gross, net=net, entry_px=float(entry), exit_px=float(exit_p),
                stop_px=float(stop_p), target_px=float(B), side=(1 if up else -1),
                entry_ts=entry_ts, exit_ts=exit_ts, entry_i=g["s"] + ei, exit_i=g["s"] + xj)


def trade_def2(g, r, ts_arr, close_pct=0.005, horizon=10):
    got = _entry_fill(g, r)
    if got is None:
        return None
    ei, entry, L = got
    D, B = g["D"], g["B"]
    up = D > 0
    # stop: close 0.5% of entry through L
    if entry == 0:
        return None
    k = close_pct * abs(entry)
    # in price space
    stop_p = (L - k) if up else (L + k)
    # depth of stop relative
    cwin = g["cl"][ei: ei + 1 + horizon]
    owin = g["dopn"][ei: ei + 1 + horizon]
    if len(cwin) == 0:
        return None
    # convert close path to prices
    closes = B - cwin * D
    opens = B - owin * D
    # evaluate from entry bar: stop if close through stop; target if close at/through B
    xj_rel = None
    exit_p = None
    for j in range(len(closes)):
        op, cl = opens[j], closes[j]
        hit_stop = (cl <= stop_p) if up else (cl >= stop_p)
        hit_tgt = (cl >= B) if up else (cl <= B)
        if j == 0:
            # entry bar: if open gapped through stop, exit at open
            if (op <= stop_p) if up else (op >= stop_p):
                exit_p, xj_rel = float(op), 0
                break
        if hit_stop and hit_tgt:
            # assume stop; if open through stop, open
            if (op <= stop_p) if up else (op >= stop_p):
                exit_p = float(op)
            else:
                exit_p = float(stop_p)  # plan says filled at that close for stop... "Exit on a close 0.5% ... (stop, filled at that close)"
                exit_p = float(cl)
            xj_rel = j
            break
        if hit_stop:
            exit_p, xj_rel = float(cl), j
            break
        if hit_tgt:
            # fill at max(B, open) longs / min(B, open) shorts; if open through target, open
            if up:
                exit_p = float(op if op >= B else B)
            else:
                exit_p = float(op if op <= B else B)
            xj_rel = j
            break
    if xj_rel is None:
        if len(closes) < horizon + 1 and (ei + len(closes)) < len(g["cl"]):
            # data ended before time stop and before max_end consumed a full horizon
            # if we simply ran out of path because of censor, exclude
            return None
        if len(closes) == 0:
            return None
        # time stop at last available close within horizon
        exit_p = float(closes[-1])
        xj_rel = len(closes) - 1
        # if the path ended early (censor / data end) before 10 bars: exclude
        if xj_rel < horizon and (g["s"] + ei + xj_rel + 1) >= (g["s"] + len(g["cl"])):
            # might be data end
            # if we had a full horizon of closes, time stop is valid
            if len(closes) < horizon + 1:
                return None
    gross = (exit_p / entry - 1.0) if up else (entry - exit_p) / entry
    net = gross - 2 * bt.COST_PER_FILL
    xj = ei + xj_rel
    return dict(gross=gross, net=net, entry_px=float(entry), exit_px=float(exit_p),
                stop_px=float(stop_p), target_px=float(B), side=(1 if up else -1),
                entry_ts=int(ts_arr[g["s"] + ei]), exit_ts=int(ts_arr[g["s"] + xj]),
                entry_i=g["s"] + ei, exit_i=g["s"] + xj)


def build_legs(data, swing, param, cut_of):
    """swing is 'pct' or 'atr'. cut_of[pair] is the train cut index (also used as max_end switch later)."""
    legs = []
    pivs = []
    for p, d in data.items():
        h, l, o, c = d.high.values, d.low.values, d.open.values, d.close.values
        ts = d.timestamp.values.astype("int64")
        piv = zigzag_pct(h, l, param) if swing == "pct" else zigzag_atr(h, l, c, param)
        lg = legs_from(piv)
        cut = cut_of[p]
        for g0 in lg:
            legs.append(dict(pair=p, **g0, ts=ts, h=h, l=l, o=o, c=c, n=len(d), cut=cut))
        pivs.append(dict(pair=p, piv=piv, cut=cut, n=len(d), ts=ts))
    return legs, pivs


def materialize(leg, period):
    """Build path arrays with the right censor."""
    cut = leg["cut"]
    max_end = cut if period == "train" else leg["n"]
    # train-assigned legs only may use max_end=cut; holdout legs use full length
    g = path_arrays(leg["h"], leg["l"], leg["o"], leg["c"], leg, max_end)
    if g is None:
        return None
    g["pair"] = leg["pair"]
    g["ts"] = leg["ts"]
    g["cut"] = cut
    g["hold"] = leg["ci"] >= cut
    return g


def eligible(legs, period):
    out = []
    for leg in legs:
        hold = leg["ci"] >= leg["cut"]
        if (period == "hold") != hold:
            continue
        g = materialize(leg, period)
        if g is not None:
            out.append(g)
    return out


def test1(gs, bounce_fn, draws=NDRAW):
    ex = {r: np.zeros((len(gs), 2), int) for r in FIB + NONFIB}
    Tg = np.zeros((len(gs), len(RG)), int)
    Bg = np.zeros_like(Tg)
    for i, g in enumerate(gs):
        for j, r in enumerate(RG):
            Tg[i, j], Bg[i, j] = bounce_fn(g, r)
        for r in ex:
            ex[r][i] = bounce_fn(g, r)
    tf_ = sum(int(ex[r][:, 0].sum()) for r in FIB)
    bf = sum(int(ex[r][:, 1].sum()) for r in FIB)
    tn = sum(int(ex[r][:, 0].sum()) for r in NONFIB)
    bn = sum(int(ex[r][:, 1].sum()) for r in NONFIB)
    rate = (bf / tf_) if tf_ else np.nan
    Tm, Bm = Tg.sum(0), Bg.sum(0)
    lo, hi = int(np.searchsorted(RG, 0.33)), int(np.searchsorted(RG, 0.83))
    null = []
    for _ in range(draws):
        js = RNG.integers(lo, hi + 1, 4)
        t = Tm[js].sum()
        null.append(Bm[js].sum() / t if t else np.nan)
    null = np.array(null, dtype=float)
    null = null[np.isfinite(null)]
    p = float((1 + (null >= rate).sum()) / (1 + len(null))) if (np.isfinite(rate) and len(null)) else None
    per = {str(r): {"touches": int(ex[r][:, 0].sum()), "bounces": int(ex[r][:, 1].sum())} for r in FIB + NONFIB}
    return dict(touches=int(tf_), bounces=int(bf), fib_rate=(float(rate) if np.isfinite(rate) else None),
                nonfib_rate=(float(bn / tn) if tn else None), nonfib_touches=int(tn),
                null_mean=(float(null.mean()) if len(null) else None),
                null_p95=(float(np.percentile(null, 95)) if len(null) else None),
                p=p, per_level=per), null


def test2(pivs, period):
    depths = []
    for pv in pivs:
        P = pv["piv"]
        for a, b, c in zip(P[:-2], P[1:-1], P[2:]):
            hold = c[3] >= pv["cut"]
            if (period == "hold") != hold:
                continue
            den = abs(b[1] - a[1])
            if den == 0:
                continue
            depths.append(abs(c[1] - b[1]) / den)
    depths = np.array(depths, dtype=float)
    mid = side = 0
    per = {}
    for f in FIB:
        m = int(((depths >= f - 0.02) & (depths <= f + 0.02)).sum()) if len(depths) else 0
        s = int((((depths >= f - 0.06) & (depths < f - 0.02)) | ((depths > f + 0.02) & (depths <= f + 0.06))).sum()) if len(depths) else 0
        mid += m
        side += s
        per[str(f)] = {"mid": m, "side": s}
    n = mid + side
    p = float(stats.binomtest(mid, n, 1 / 3, alternative="greater").pvalue) if n else None
    return dict(n_retracements=int(len(depths)), mid=int(mid), side=int(side),
                share=(float(mid / n) if n else None), expected=1 / 3, p=p, per_level=per)


def test3(pivs, period, draws=NDRAW):
    rat = []
    for pv in pivs:
        P = pv["piv"]
        for a, b, c in zip(P[:-2], P[1:-1], P[2:]):
            hold = c[3] >= pv["cut"]
            if (period == "hold") != hold:
                continue
            d1 = b[0] - a[0]
            d2 = c[0] - b[0]
            if d1 >= 3 and d2 >= 3:
                rat.append(d2 / d1)
    rat = np.array(rat, dtype=float)
    if len(rat) == 0:
        return dict(n_ratios=0, hit_rate=None, null_mean=None, null_p95=None, p=None)
    def hit(ms):
        return np.mean(np.any(np.abs(rat[:, None] / np.array(ms)[None, :] - 1) <= 0.075, axis=1))
    obs = float(hit([0.618, 1.0, 1.618]))
    null = np.array([hit(np.exp(RNG.uniform(np.log(0.4), np.log(2.6), 3))) for _ in range(draws)])
    p = float((1 + (null >= obs).sum()) / (1 + draws))
    return dict(n_ratios=int(len(rat)), hit_rate=obs, null_mean=float(null.mean()),
                null_p95=float(np.percentile(null, 95)), p=p)


def run_trades(gs, trade_fn, r, rs=None):
    out = []
    for g in gs:
        v = trade_fn(g, r, rs) if rs is not None else trade_fn(g, r)
        if v is not None:
            v["pair"] = g["pair"]
            out.append(v)
    return out


def summarize_trades(tr):
    if not tr:
        return dict(n_trades=0, gross_mean=None, net_mean=None, win_rate=None, t_stat=None,
                    t_p_vs0=None, nets=[])
    nets = np.array([t["net"] for t in tr], dtype=float)
    gross = np.array([t["gross"] for t in tr], dtype=float)
    tstat = bt.tstat_vs0(nets)
    p = float(stats.ttest_1samp(nets, 0, alternative="greater").pvalue) if len(nets) > 2 else None
    return dict(n_trades=len(tr), gross_mean=float(gross.mean()), net_mean=float(nets.mean()),
                win_rate=float((nets > 0).mean()), t_stat=tstat, t_p_vs0=p, nets=nets.tolist())


def test4(gs, defn, draws=NDRAW):
    if defn in ("def0", "def1"):
        def tfn(g, r, rs):
            return trade_def0(g, r, rs, g["ts"])
        fib = run_trades(gs, tfn, 0.618, 0.806)
        non = {}
        for r, rs in ((0.55, 0.738), (0.70, 0.888)):
            non[r] = summarize_trades(run_trades(gs, tfn, r, rs))
        rg = RG[(RG >= 0.45) & (RG <= 0.75)]
        M = np.full((len(gs), len(rg)), np.nan)
        for j, r in enumerate(rg):
            for i, g in enumerate(gs):
                v = tfn(g, r, r + 0.188)
                if v is not None:
                    M[i, j] = v["net"]  # compare net; costs identical per fill count so same p as gross
    else:
        def tfn2(g, r, rs=None):
            return trade_def2(g, r, g["ts"])
        fib = run_trades(gs, lambda g, r, rs=None: tfn2(g, r), 0.618, None)
        non = {}
        for r in (0.55, 0.70):
            non[r] = summarize_trades(run_trades(gs, lambda g, rr, rs=None, r=r: tfn2(g, r), r, None))
        rg = RG[(RG >= 0.45) & (RG <= 0.75)]
        M = np.full((len(gs), len(rg)), np.nan)
        for j, r in enumerate(rg):
            for i, g in enumerate(gs):
                v = tfn2(g, r)
                if v is not None:
                    M[i, j] = v["net"]
    sm = summarize_trades(fib)
    null = []
    for _ in range(draws):
        js = RNG.integers(0, len(rg), len(gs))
        vals = M[np.arange(len(gs)), js]
        vals = vals[np.isfinite(vals)]
        null.append(vals.mean() if len(vals) else np.nan)
    null = np.array(null, dtype=float)
    null = null[np.isfinite(null)]
    gm = sm["net_mean"]
    p = float((1 + (null >= gm).sum()) / (1 + len(null))) if (gm is not None and len(null)) else None
    sm.update(dict(
        placebo_net_mean=(float(null.mean()) if len(null) else None),
        placebo_p95=(float(np.percentile(null, 95)) if len(null) else None),
        p_vs_placebo=p,
        nonfib={str(k): {kk: vv for kk, vv in v.items() if kk != "nets"} for k, v in non.items()},
        trades=fib,
    ))
    return sm, null


def period_window(data, period):
    # start = min first hold/train bar across pairs, end = max last
    starts, ends = [], []
    for p, d in data.items():
        cut = int(len(d) * TRAIN)
        sl = d.iloc[cut:] if period == "hold" else d.iloc[:cut]
        if len(sl):
            starts.append(int(sl["timestamp"].iloc[0]))
            ends.append(int(sl["timestamp"].iloc[-1]))
    return (min(starts), max(ends)) if starts else (None, None)


def random_entry_p(tr, data, period, draws=NDRAW):
    if not tr:
        return None, None
    # pre-extract arrays
    arrs = {}
    for p, d in data.items():
        cut = int(len(d) * TRAIN)
        sl = d.iloc[cut:] if period == "hold" else d.iloc[:cut]
        arrs[p] = dict(o=sl.open.values, h=sl.high.values, l=sl.low.values, c=sl.close.values,
                       ts=sl.timestamp.values.astype("int64"))
    def one_trade(template, pair_arr, rng):
        o, h, l, c, ts = pair_arr["o"], pair_arr["h"], pair_arr["l"], pair_arr["c"], pair_arr["ts"]
        n = len(c)
        if n < 5:
            return None
        # same stop/target distances as a fraction of entry, same holding bars
        hold_bars = max(1, template["exit_i"] - template["entry_i"]) if "exit_i" in template else 10
        stop_frac = abs(template["entry_px"] - template["stop_px"]) / template["entry_px"]
        # target distance from the actual move if we can infer it; use |B-entry| unknown. Use 1x stop as fallback? 
        # For def0 target is B, we don't store B. Use the realized target if exit was a win at a round number... 
        # Better: store target distance in the trade. We'll use gross/net path simulation with stop_frac and a target_frac
        # equal to the stop_frac * (average R of template if we have exit toward profit).
        # Pre-register in spirit: "same stop distance in percent of entry, the same target distance, and the same time stop"
        # We did not store target_px. Reconstruct: side, entry, exit, stop.
        # target distance: for def0 it's |B-entry|/entry, unknown. Approximate from stop: def0 target is not a fixed R.
        # I'll store target_px on trades. For now, use abs(template exit if profitable else 2*stop) — NO, don't invent per trade from outcome (lookahead in the control!).
        # Use stop distance as the target distance (1R) if target not stored — not as pre-registered.
        # I'll add target_px to trade dicts... they're already computed. I'll patch trade_def0 to include target B as target_px.
        tgt = template.get("target_px")
        if tgt is None:
            tgt_frac = stop_frac  # documented fallback, only if missing
        else:
            tgt_frac = abs(tgt - template["entry_px"]) / template["entry_px"]
        side = template["side"]
        i0 = int(rng.integers(0, max(1, n - hold_bars)))
        entry = float(o[i0])
        if entry <= 0:
            return None
        if side == 1:
            stop_p = entry * (1 - stop_frac)
            tgt_p = entry * (1 + tgt_frac)
        else:
            stop_p = entry * (1 + stop_frac)
            tgt_p = entry * (1 - tgt_frac)
        exit_p = None
        xj = None
        # entry bar
        if side == 1:
            if o[i0] <= stop_p:
                exit_p, xj = float(o[i0]), 0
            elif l[i0] <= stop_p and h[i0] >= tgt_p:
                exit_p, xj = stop_p, 0
            elif l[i0] <= stop_p:
                exit_p, xj = stop_p, 0
            elif h[i0] >= tgt_p:
                exit_p, xj = (float(o[i0]) if o[i0] >= tgt_p else tgt_p), 0
        else:
            if o[i0] >= stop_p:
                exit_p, xj = float(o[i0]), 0
            elif h[i0] >= stop_p and l[i0] <= tgt_p:
                exit_p, xj = stop_p, 0
            elif h[i0] >= stop_p:
                exit_p, xj = stop_p, 0
            elif l[i0] <= tgt_p:
                exit_p, xj = (float(o[i0]) if o[i0] <= tgt_p else tgt_p), 0
        if exit_p is None:
            end = min(n, i0 + 1 + hold_bars)
            for j in range(i0 + 1, end):
                if side == 1:
                    if o[j] <= stop_p:
                        exit_p, xj = float(o[j]), j - i0
                        break
                    hit_s, hit_t = l[j] <= stop_p, h[j] >= tgt_p
                    if hit_s and hit_t:
                        exit_p, xj = stop_p, j - i0
                        break
                    if hit_s:
                        exit_p, xj = stop_p, j - i0
                        break
                    if hit_t:
                        exit_p, xj = (float(o[j]) if o[j] >= tgt_p else tgt_p), j - i0
                        break
                else:
                    if o[j] >= stop_p:
                        exit_p, xj = float(o[j]), j - i0
                        break
                    hit_s, hit_t = h[j] >= stop_p, l[j] <= tgt_p
                    if hit_s and hit_t:
                        exit_p, xj = stop_p, j - i0
                        break
                    if hit_s:
                        exit_p, xj = stop_p, j - i0
                        break
                    if hit_t:
                        exit_p, xj = (float(o[j]) if o[j] <= tgt_p else tgt_p), j - i0
                        break
            if exit_p is None:
                if end - (i0 + 1) < hold_bars:
                    return None
                exit_p = float(c[end - 1])
        gross = (exit_p / entry - 1.0) if side == 1 else (entry - exit_p) / entry
        return gross - 2 * bt.COST_PER_FILL

    obs = float(np.mean([t["net"] for t in tr]))
    null = []
    for _ in range(draws):
        vals = []
        for t in tr:
            a = arrs.get(t["pair"])
            if a is None or len(a["c"]) < 5:
                continue
            v = one_trade(t, a, RNG)
            if v is not None:
                vals.append(v)
        if vals:
            null.append(np.mean(vals))
    null = np.array(null, dtype=float)
    if not len(null) or not np.isfinite(obs):
        return None, None
    p = float((1 + (null >= obs).sum()) / (1 + len(null)))
    return p, float(null.mean())


def choose_param(data, tf, swing, bounce_fn, grid, min_touches=50, draws=500):
    sel = {}
    cache = {}
    cut_of = {p: int(len(d) * TRAIN) for p, d in data.items()}
    for param in grid:
        legs, pivs = build_legs(data, swing, param, cut_of)
        gs = eligible(legs, "train")
        r1, _ = test1(gs, bounce_fn, draws=draws)
        diff = None if r1["fib_rate"] is None or r1["null_mean"] is None else r1["fib_rate"] - r1["null_mean"]
        sel[param] = dict(diff=diff, touches=r1["touches"], legs=len(gs))
        cache[param] = (legs, pivs, r1)
        print(f"  select {swing} {tf} param={param} train_legs={len(gs)} touches={r1['touches']} fib-null={diff}", flush=True)
    eligible_params = [p for p, v in sel.items() if v["touches"] >= min_touches and v["diff"] is not None]
    if not eligible_params:
        # else the maximum available touches, then max diff
        mx = max((v["touches"] for v in sel.values()), default=0)
        eligible_params = [p for p, v in sel.items() if v["touches"] == mx and v["diff"] is not None]
        if not eligible_params:
            eligible_params = list(sel.keys())
    chosen = max(eligible_params, key=lambda p: (sel[p]["diff"] if sel[p]["diff"] is not None else -np.inf))
    return chosen, sel, cache[chosen]


def pack_trades_for_equity(tr):
    out = []
    for t in tr:
        d = dict(pair=t["pair"], side=t["side"], entry_ts=t["entry_ts"], exit_ts=t["exit_ts"],
                 entry_px=t["entry_px"], exit_px=t["exit_px"], stop_px=t["stop_px"], net_ret=t["net"])
        out.append(d)
    return out


def metrics_block(tr, data, period, sm, bh_ret, eq_dates, eq_vals, bh_dates, bh_vals, rand_p, rand_mean):
    wr = sm["win_rate"]
    tot = None
    dd = None
    sh = None
    if eq_vals:
        tot = float(eq_vals[-1] / 100.0 * 100.0 - 100.0) if False else float((eq_vals[-1] / 100.0 - 1.0) * 100.0)
        dd = bt.max_drawdown_pct(eq_vals)
        sh = bt.sharpe_daily(eq_dates, eq_vals)
    return dict(
        trade_count=sm["n_trades"],
        win_rate=wr,
        total_return_pct=tot,
        max_drawdown_pct=dd,
        sharpe=sh,
        sharpe_annualization="sqrt(365) of daily simple equity returns, rf=0",
        t_stat=sm["t_stat"],
        t_p_vs0=sm["t_p_vs0"],
        net_mean_per_trade=sm["net_mean"],
        gross_mean_per_trade=sm["gross_mean"],
        placebo_net_mean=sm.get("placebo_net_mean"),
        p_vs_placebo=sm.get("p_vs_placebo"),
        random_entry_p=rand_p,
        random_entry_mean=rand_mean,
        baseline_return_pct=bh_ret,
        equity_n=len(eq_vals),
    )


def main():
    t_start = time.time()
    all_runs = []
    hold_p = {}
    train_sign = {}
    chosen = {}
    data_notes = {"hourly_end": "2026-09-30T23:00:00Z (archive cut; Oct-Dec 2026 hourly not backfilled)",
                  "daily_end": "2026-12-02T00:00:00Z (last fully closed daily bar)",
                  "source": "Kraken official OHLCVT + public OHLC API",
                  "costs": "10 bps fee + 10 bps slippage per fill (40 bps RT)",
                  "wick_clipping": False,
                  "wick_counts": {}}
    for tf in ("1d", "1h"):
        data = load_all(tf)
        for p, d in data.items():
            data_notes["wick_counts"].setdefault(tf, {})[p] = bt.wick_stats(d)
            print(tf, p, "bars", len(d), d.date.iloc[0], d.date.iloc[-1], "cut", int(len(d)*TRAIN), flush=True)

        # Def 0 and Def 2 share pct zigzag but different bounce, so X is chosen separately
        # Def 1 ATR
        configs = [
            ("def0", "pct", GRID_X[tf], bounce_k, "Definition 0: % zigzag + k=0.075·|leg| bounce / T4 original"),
            ("def1", "atr", GRID_N[tf], bounce_k, "Definition 1: ATR zigzag + original bounce / T4 original"),
            ("def2", "pct", GRID_X[tf], bounce_close, "Definition 2: % zigzag + close-confirmation bounce / close-based T4"),
        ]
        for defn, swing, grid, bfn, label in configs:
            print(f"==== {tf} {defn} ====", flush=True)
            param, sel, (legs, pivs, _) = choose_param(data, tf, swing, bfn, grid)
            chosen.setdefault(tf, {})[defn] = param
            print(f"  CHOSEN {tf} {defn} = {param}", flush=True)
            for period in ("train", "hold"):
                gs = eligible(legs, period)
                r1, n1 = test1(gs, bfn)
                r2 = test2(pivs, period) if defn == "def0" else None
                r3 = test3(pivs, period) if defn == "def0" else None
                r4, n4 = test4(gs, defn)
                # add target_px = B for random-entry (B stored on g, attach from trades via recompute)
                for t, gmatch in zip(r4["trades"], [None]):
                    pass
                # set target_px on each trade: B is the target in def0/1; in def2 too (B)
                # recover from exit? No - add during trade functions. Patch here from path if needed.
                # trade dicts don't have B; add in trade_def0/2... I'll set from entry/side later if missing.
                for t in r4["trades"]:
                    # def0 target is B; we can recover B from... not available. Store now: look up by matching entry_ts
                    t.setdefault("target_px", None)
                # We should have stored it. I'll re-open trade functions... already written. Let's attach B by re-running a lookup:
                g_by = {(g["pair"], int(g["ts"][g["s"] + g["off"]])): g for g in gs}  # not unique
                for t in r4["trades"]:
                    # target is B. For def0, stop is at 0.806, entry near 0.618, B is in the profit direction
                    # B = entry + side * unknown. From path: A,B on g. Match entry_i
                    pass
                for g in gs:
                    for t in r4["trades"]:
                        if t.get("target_px") is not None:
                            continue
                        if t["pair"] == g["pair"] and t["entry_i"] >= g["s"] and t["entry_i"] < g["s"] + len(g["deep"]):
                            t["target_px"] = float(g["B"])
                start_ts, end_ts = period_window(data, period)
                pdata = {p: d for p, d in data.items()}
                bh_dates, bh_vals, bh_ret = bt.buy_and_hold(pdata, start_ts, end_ts)
                eq_dates, eq_vals, n_taken = bt.equity_from_trades(pack_trades_for_equity(r4["trades"]), pdata, start_ts, end_ts)
                rand_p, rand_mean = random_entry_p(r4["trades"], data, period, draws=NDRAW)
                mb = metrics_block(r4["trades"], data, period, r4, bh_ret, eq_dates, eq_vals, bh_dates, bh_vals, rand_p, rand_mean)
                # pass/fail only meaningful on holdout; still compute the ingredients
                sign_edge = None
                if r1["fib_rate"] is not None and r1["null_mean"] is not None:
                    sign_edge = r1["fib_rate"] - r1["null_mean"]
                t4_edge = None
                if r4["net_mean"] is not None and r4.get("placebo_net_mean") is not None:
                    t4_edge = r4["net_mean"] - r4["placebo_net_mean"]
                run = dict(
                    method=f"fib-{defn}-{tf}-{period}",
                    definition=defn, label=label, timeframe=tf, period=period,
                    param=param, selection=sel,
                    category="experimental",
                    test_window={"start": (pd.to_datetime(start_ts, unit="s", utc=True).strftime("%Y-%m-%dT%H:%M:%SZ") if start_ts else None),
                                 "end": (pd.to_datetime(end_ts, unit="s", utc=True).strftime("%Y-%m-%dT%H:%M:%SZ") if end_ts else None)},
                    test1=r1, test2=r2, test3=r3,
                    test4={k: v for k, v in r4.items() if k not in ("trades", "nets")},
                    metrics=mb,
                    equity_curve={"strategy": bt.equity_pairs(eq_dates, eq_vals),
                                  "baseline": bt.equity_pairs(bh_dates, bh_vals)},
                )
                all_runs.append(run)
                key = f"{tf}_{defn}"
                if period == "hold":
                    hold_p[f"{key}_T1"] = r1["p"] if r1["p"] is not None else 1.0
                    hold_p[f"{key}_T4"] = r4["p_vs_placebo"] if r4.get("p_vs_placebo") is not None else 1.0
                else:
                    train_sign[f"{key}_T1"] = sign_edge
                    train_sign[f"{key}_T4"] = t4_edge
                print(f"  {tf} {defn} {period} T1 touches={r1['touches']} fib={r1['fib_rate']} null={r1['null_mean']} p={r1['p']}  T4 n={r4['n_trades']} net={r4['net_mean']} placebo={r4.get('placebo_net_mean')} p={r4.get('p_vs_placebo')} t={r4['t_stat']}", flush=True)

            # walk-forward inside train (full-series fractions 40/55/70)
            wf = []
            full_n = {p: len(d) for p, d in data.items()}
            for i, (a, b) in enumerate(zip(WF_CUTS[:-1], WF_CUTS[1:])):
                # prefix for selection: bars [0, a*n); test: [a*n, b*n)
                # Re-choose param on prefix.
                # Temporarily pretend cut is at a*n for selection, then evaluate a*n to b*n as "hold" with max_end=b*n.
                print(f"  walk-forward fold {i+1} prefix<{a} test[{a},{b})", flush=True)
                cut_prefix = {p: int(full_n[p] * a) for p in PAIRS}
                # build legs with temporary cut for assignment, but we need custom max_end
                # selection:
                fold_sel = {}
                best = None
                best_diff = -np.inf
                for param in grid:
                    legs_f, _ = build_legs(data, swing, param, cut_prefix)
                    # eligible train relative to cut_prefix, already censored at cut_prefix
                    gs_f = eligible(legs_f, "train")
                    r1f, _ = test1(gs_f, bfn, draws=500)
                    diff = None if r1f["fib_rate"] is None or r1f["null_mean"] is None else r1f["fib_rate"] - r1f["null_mean"]
                    fold_sel[param] = dict(diff=diff, touches=r1f["touches"])
                    if r1f["touches"] >= 50 and diff is not None and diff >= best_diff:
                        best, best_diff = param, diff
                if best is None:
                    # max touches then diff
                    mx = max((v["touches"] for v in fold_sel.values()), default=0)
                    cands = [p for p, v in fold_sel.items() if v["touches"] == mx]
                    best = max(cands, key=lambda p: fold_sel[p]["diff"] if fold_sel[p]["diff"] is not None else -np.inf)
                # evaluate on [a,b): assign legs with ci in [cut_a, cut_b), censor at cut_b
                cut_b = {p: int(full_n[p] * b) for p in PAIRS}
                legs_e, pivs_e = build_legs(data, swing, best, cut_prefix)
                # override: treat as hold if ci >= cut_prefix, but only keep ci < cut_b, and set n/cut so materialize censors at cut_b
                gs_e = []
                for leg in legs_e:
                    if leg["ci"] < cut_prefix[leg["pair"]]:
                        continue
                    if leg["ci"] >= cut_b[leg["pair"]]:
                        continue
                    # monkey-patch n to cut_b for censor and cut to cut_prefix so period==hold
                    leg = dict(leg)
                    leg["cut"] = cut_prefix[leg["pair"]]
                    leg["n"] = cut_b[leg["pair"]]
                    g = materialize(leg, "hold")
                    if g is not None:
                        gs_e.append(g)
                r1e, _ = test1(gs_e, bfn, draws=500)
                r4e, _ = test4(gs_e, defn, draws=500)
                wf.append(dict(fold=i + 1, prefix=a, test_end=b, param=best, selection=fold_sel,
                               t1_touches=r1e["touches"], t1_fib_rate=r1e["fib_rate"], t1_null=r1e["null_mean"], t1_p=r1e["p"],
                               t4_n=r4e["n_trades"], t4_net=r4e["net_mean"], t4_placebo=r4e.get("placebo_net_mean"),
                               t4_p=r4e.get("p_vs_placebo"), t4_t=r4e["t_stat"]))
                print(f"    fold{i+1} param={best} T1 {r1e['fib_rate']} vs {r1e['null_mean']} p={r1e['p']} T4 n={r4e['n_trades']} net={r4e['net_mean']} p={r4e.get('p_vs_placebo')}", flush=True)
            all_runs.append(dict(method=f"fib-{defn}-{tf}-walkforward", definition=defn, timeframe=tf,
                                 period="walkforward_train", category="experimental", folds=wf,
                                 mean_t1_edge=(float(np.nanmean([((f["t1_fib_rate"] or np.nan) - (f["t1_null"] or np.nan)) for f in wf])) if wf else None),
                                 mean_t4_net=(float(np.nanmean([f["t4_net"] if f["t4_net"] is not None else np.nan for f in wf])) if wf else None)))

    holm_adj = bt.holm({k: (v if v is not None else 1.0) for k, v in hold_p.items()})
    # pass/fail per def x tf
    verdicts = {}
    for tf in ("1d", "1h"):
        for defn in ("def0", "def1", "def2"):
            key = f"{tf}_{defn}"
            hold = next((r for r in all_runs if r.get("definition") == defn and r.get("timeframe") == tf and r.get("period") == "hold"), None)
            train = next((r for r in all_runs if r.get("definition") == defn and r.get("timeframe") == tf and r.get("period") == "train"), None)
            if not hold or not train:
                verdicts[key] = dict(pass_=False, reason="missing run")
                continue
            n = hold["test4"]["n_trades"]
            tstat = hold["test4"]["t_stat"]
            net = hold["test4"]["net_mean"]
            p1 = holm_adj.get(f"{key}_T1")
            p4 = holm_adj.get(f"{key}_T4")
            # same sign as train: Fib better than placebo
            t1_train = train_sign.get(f"{key}_T1")
            t4_train = train_sign.get(f"{key}_T4")
            t1_hold_edge = None
            if hold["test1"]["fib_rate"] is not None and hold["test1"]["null_mean"] is not None:
                t1_hold_edge = hold["test1"]["fib_rate"] - hold["test1"]["null_mean"]
            t4_hold_edge = None
            if hold["test4"]["net_mean"] is not None and hold["test4"].get("placebo_net_mean") is not None:
                t4_hold_edge = hold["test4"]["net_mean"] - hold["test4"]["placebo_net_mean"]
            p_ok = False
            sign_ok = False
            if p1 is not None and p1 < 0.05 and t1_train is not None and t1_hold_edge is not None and (t1_train > 0) and (t1_hold_edge > 0):
                p_ok, sign_ok = True, True
            if p4 is not None and p4 < 0.05 and t4_train is not None and t4_hold_edge is not None and (t4_train > 0) and (t4_hold_edge > 0):
                p_ok, sign_ok = True, True
            reasons = []
            if n < 100:
                reasons.append(f"trade_count={n} < 100")
            if tstat is None or not (tstat > 3):
                reasons.append(f"t_stat={tstat} not > 3")
            if net is None or not (net > 0):
                reasons.append(f"net_mean={net} not > 0")
            if not p_ok:
                reasons.append(f"Holm p T1={p1} T4={p4} not <0.05 with same sign as train")
            passed = (n >= 100) and (tstat is not None and tstat > 3) and (net is not None and net > 0) and p_ok and sign_ok
            verdicts[key] = dict(pass_=bool(passed), trade_count=n, t_stat=tstat, net_mean=net,
                                 holm_p_T1=p1, holm_p_T4=p4, reasons=(reasons if not passed else []))
    headline = any(v["pass_"] for v in verdicts.values())

    # top-level: def0 1h holdout (largest-sample replication)
    top = next((r for r in all_runs if r.get("definition") == "def0" and r.get("timeframe") == "1h" and r.get("period") == "hold"), None)
    payload = dict(
        method="fibonacci-retracement-kraken-alt-swings",
        category="experimental",
        status="backtested",
        test_window=(top["test_window"] if top else {"start": None, "end": None}),
        trade_count=(top["test4"]["n_trades"] if top else None),
        win_rate=(top["test4"]["win_rate"] if top else None),
        total_return_pct=(top["metrics"]["total_return_pct"] if top else None),
        max_drawdown_pct=(top["metrics"]["max_drawdown_pct"] if top else None),
        sharpe=(top["metrics"]["sharpe"] if top else None),
        t_stat=(top["test4"]["t_stat"] if top else None),
        baseline_return_pct=(top["metrics"]["baseline_return_pct"] if top else None),
        holdout_pass=bool(headline),
        equity_curve=(top["equity_curve"] if top else {"strategy": [], "baseline": []}),
        sharpe_annualization="sqrt(365) of daily simple equity returns, rf=0",
        costs_per_fill_bps={"fee": 10, "slippage": 10},
        chosen_parameters=chosen,
        holm_adjusted_holdout=holm_adj,
        raw_holdout_p=hold_p,
        train_sign=train_sign,
        verdicts=verdicts,
        data_notes=data_notes,
        elapsed_sec=time.time() - t_start,
        runs=all_runs,
    )
    out_json = HERE / "results.json"
    # first write should not merge old
    if out_json.exists():
        out_json.unlink()
    (HERE / "chosen_params.json").write_text(json.dumps(bt.json_sanitize(chosen), indent=1))
    bt.append_or_write_results(out_json, payload)
    write_results_md(payload)
    print("HOLM", holm_adj)
    print("VERDICTS", verdicts)
    print("HEADLINE holdout_pass", headline)
    print("elapsed", time.time() - t_start)


def write_results_md(P):
    lines = []
    lines.append("# Results: Fibonacci retracements on Kraken OHLC, with two alternative definitions")
    lines.append("")
    lines.append("Test plan (pre-registered before these statistics were computed): `test_plan.md`.")
    lines.append("Data: official Kraken OHLCVT (through 2026-09-30) plus public OHLC API for daily bars through 2026-12-02.")
    lines.append("Hourly series are cut at 2026-09-30 23:00 UTC (pre-registered fallback; the Oct–Nov 2026 hourly gap was not backfilled from trades).")
    lines.append("Costs: 10 bps fee + 10 bps slippage per fill (40 bps round trip). No wick clipping. Seed 20261203.")
    lines.append("Sharpe is annualized as mean(daily simple equity returns) / sample SD × sqrt(365), risk-free rate 0.")
    lines.append("")
    lines.append(f"**Headline holdout_pass: {'PASS' if P['holdout_pass'] else 'FAIL'}** (a pass requires at least one definition × timeframe to meet the edge bar).")
    lines.append("")
    lines.append("## Chosen parameters (train only)")
    lines.append("")
    for tf, d in (P.get("chosen_parameters") or {}).items():
        lines.append(f"- {tf}: " + ", ".join(f"{k}={v}" for k, v in d.items()))
    lines.append("")
    lines.append("## Holdout verdicts")
    lines.append("")
    lines.append("| key | pass | trades | t-stat | net mean / trade | Holm p T1 | Holm p T4 | reasons |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for k, v in (P.get("verdicts") or {}).items():
        reasons = "; ".join(v.get("reasons") or []) or "—"
        lines.append(f"| {k} | {'PASS' if v['pass_'] else 'FAIL'} | {v.get('trade_count')} | {v.get('t_stat')} | {v.get('net_mean')} | {v.get('holm_p_T1')} | {v.get('holm_p_T4')} | {reasons} |")
    lines.append("")
    lines.append("## In-sample and holdout detail")
    lines.append("")
    lines.append("| def | tf | period | param | T1 touches | T1 Fib rate | T1 null | T1 p | T4 n | T4 win rate | T4 net mean | T4 placebo net | T4 p vs placebo | T4 t-stat | total return % | max DD % | Sharpe | B&H % | random-entry p |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in P.get("runs") or []:
        if r.get("period") not in ("train", "hold"):
            continue
        t1, t4, m = r["test1"], r["test4"], r["metrics"]
        lines.append(
            f"| {r['definition']} | {r['timeframe']} | {r['period']} | {r['param']} | {t1['touches']} | {t1['fib_rate']} | {t1['null_mean']} | {t1['p']} | {t4['n_trades']} | {t4['win_rate']} | {t4['net_mean']} | {t4.get('placebo_net_mean')} | {t4.get('p_vs_placebo')} | {t4['t_stat']} | {m['total_return_pct']} | {m['max_drawdown_pct']} | {m['sharpe']} | {m['baseline_return_pct']} | {m['random_entry_p']} |"
        )
    lines.append("")
    lines.append("## Definition 0 Tests 2 and 3 (descriptive, not in the Holm family)")
    lines.append("")
    for r in P.get("runs") or []:
        if r.get("definition") != "def0" or r.get("period") not in ("train", "hold"):
            continue
        t2, t3 = r.get("test2") or {}, r.get("test3") or {}
        lines.append(f"- {r['timeframe']} {r['period']}: T2 n={t2.get('n_retracements')} share={t2.get('share')} p={t2.get('p')}; T3 n={t3.get('n_ratios')} hit={t3.get('hit_rate')} null={t3.get('null_mean')} p={t3.get('p')}")
    lines.append("")
    lines.append("## Walk-forward (inside train; not used for holdout parameters)")
    lines.append("")
    for r in P.get("runs") or []:
        if r.get("period") != "walkforward_train":
            continue
        lines.append(f"### {r['definition']} {r['timeframe']} (mean T1 edge={r.get('mean_t1_edge')}, mean T4 net={r.get('mean_t4_net')})")
        for f in r.get("folds") or []:
            lines.append(f"- fold {f['fold']} prefix<{f['prefix']} test to {f['test_end']}, param={f['param']}: T1 fib={f['t1_fib_rate']} null={f['t1_null']} p={f['t1_p']}; T4 n={f['t4_n']} net={f['t4_net']} placebo={f['t4_placebo']} p={f['t4_p']} t={f['t4_t']}")
        lines.append("")
    lines.append("## Data notes")
    lines.append("")
    lines.append("```json")
    lines.append(json.dumps(bt.json_sanitize(P.get("data_notes")), indent=1))
    lines.append("```")
    lines.append("")
    lines.append("Raw holdout p-values and Holm adjustments, plus equity curves, are in `results.json`.")
    lines.append(f"Elapsed seconds: {P.get('elapsed_sec')}.")
    (HERE / "results.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
