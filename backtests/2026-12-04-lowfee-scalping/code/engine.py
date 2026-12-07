#!/usr/bin/env python3
"""Low-fee 1m scalping engine (BACKTEST ONLY). Implements PREREG.md sections 4-10. Pure functions: no file or network access,
so it can be run on synthetic data (selftest.py) and, only after clearance, on real data (run_lowfee.py)."""
import math, numpy as np, numba as nb

SIGNALS = ["a1", "a2", "b1", "b2", "c1", "c2", "r1"]   # r1 added by AMENDMENT-1 (Kalman z-score reversal)
EXITS = {"x1": ("t", 1), "x3": ("t", 3), "x5": ("t", 5), "x15": ("t", 15), "xB": ("b", 15), "xR": ("b", 15)}  # xR added by AMENDMENT-1 (R2-X shape)
BRACKET = {"xB": (1.0, 1.5), "xR": (1.0, 1.875)}   # (stop_mult, target_mult) x R ; xR uses constant R=0.004 -> stop 0.40%, target 0.75%
XR_R = 0.004
KALMAN_K = 0.10; KALMAN_W = 60; KALMAN_THR = 2.0
PRIMARY_ROW = "HL_TT_SLIP"
MIN_TRADES = 100
HL_TAKER, HL_MAKER, KRK_TAKER, KRK_MAKER = 0.00045, 0.00015, 0.0080, 0.0040
MAX_LATE = 60
CONTROL_ROWS = ("HL_TT_SLIP", "HL_TT_SLIP_2X")   # AMENDMENT 2

TEAM_FLOOR_SIDE = 0.0035            # AMENDMENT 3: team floor 0.70% round trip (0.35% per side)
WINS_CLIP = 0.05                    # AMENDMENT 3: winsorised sensitivity, per-trade net clipped to +/-5%
LABEL = ("RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a new prereg on an approved venue "
         "(Coinbase, Kraken, Binance.US)")
NOTES = ["viewed window (price-path level; Block B/holdout is not unseen)", "survivorship: 3 majors only",
         "split = 70% of the frozen span (BTC/ETH 2023-12-13 11:18Z, SOL 2025-04-15 01:44Z), not 2024-01-01 17:00Z as in round 2",
         "costs measured on train (2017-2023 for BTC/ETH) and applied to holdout; zero-latency next-open fills; base-tier fees only",
         "funding covered share: BTC/ETH train 8.5% holdout 100%, SOL train 50% holdout 100% (primary gate row excludes funding)",
         "trade-level screen: no 2% daily stop, no 5-position cap, no 0.5% sizing modelled (loss days reported instead)",
         "pulse bursts (c1/c2) widen real spreads beyond the flat Corwin-Schultz allowance; random-entry control is not volatility-matched",
         "ETH 2017 is 7.6% zero-volume bars (2019: 2.3%); BTC Roll estimate is dominated by one 2017-04-15 23:02Z bar at $0.06",
         "SOL venue-noise caution: Coinbase-vs-Kraken SOL closes diverged 22:48-22:57 UTC on 2026-12-04 (corr 0.840 vs 0.969 without 9 bars); a SOL-only pass is information-only",
         "this family adds 126 trials (m=126) to the team's cumulative trial count"]
NONCOMPLIANT_EXITS = ("x1", "x3", "x5", "x15")
NONCOMPLIANT_LABEL = "NON-COMPLIANT SCREEN (no stop)"

def cost_rows(s_cs, s_rng):
    return {"HL_TT": HL_TAKER, "HL_MM": HL_MAKER, "HL_TT_SLIP": HL_TAKER + s_cs, "HL_TT_SLIP_2X": 2 * (HL_TAKER + s_cs),
            "HL_TT_RANGE": HL_TAKER + s_rng, "TEAM_FLOOR": TEAM_FLOOR_SIDE, "TEAM_FLOOR_2X": 2 * TEAM_FLOOR_SIDE,
            "KRK_TT": KRK_TAKER, "KRK_TT_2X": 2 * KRK_TAKER, "KRK_MM": KRK_MAKER}

# ---------------------------------------------------------------- grid
def make_grid(times, o, h, l, c, v, start_ts, end_ts):
    """Minute grid [start_ts, end_ts); missing minutes are NaN (never filled)."""
    n = int((end_ts - start_ts) // 60)
    g = {k: np.full(n, np.nan) for k in ("O", "H", "L", "C", "V")}
    idx = (np.asarray(times, dtype=np.int64) - start_ts) // 60
    m = (idx >= 0) & (idx < n)
    idx = idx[m]
    for k, a in (("O", o), ("H", h), ("L", l), ("C", c), ("V", v)):
        g[k][idx] = np.asarray(a, dtype=float)[m]
    g["t0"] = int(start_ts); g["n"] = n
    return g

# ---------------------------------------------------------------- numba kernels
@nb.njit(cache=True)
def rolling_mean_std(x, W):
    n = len(x); m = np.full(n, np.nan); s = np.full(n, np.nan)
    for i in range(W - 1, n):
        acc = 0.0; ok = True
        for j in range(i - W + 1, i + 1):
            v = x[j]
            if not np.isfinite(v): ok = False; break
            acc += v
        if not ok: continue
        mu = acc / W; ss = 0.0
        for j in range(i - W + 1, i + 1):
            d = x[j] - mu; ss += d * d
        m[i] = mu; s[i] = math.sqrt(ss / W)
    return m, s

@nb.njit(cache=True)
def win_mean(x, W, incl):
    """mean over i-W+1..i (incl) or i-W..i-1 (not incl); NaN if any bar missing"""
    n = len(x); m = np.full(n, np.nan)
    off = 0 if incl else 1
    for i in range(W - 1 + off, n):
        acc = 0.0; ok = True
        for j in range(i - W + 1 - off, i + 1 - off):
            v = x[j]
            if not np.isfinite(v): ok = False; break
            acc += v
        if ok: m[i] = acc / W
    return m

@nb.njit(cache=True)
def prior_max_min(x, N):
    n = len(x); mx = np.full(n, np.nan); mn = np.full(n, np.nan)
    for i in range(N, n):
        hi = -1e300; lo = 1e300; ok = True
        for j in range(i - N, i):
            v = x[j]
            if not np.isfinite(v): ok = False; break
            if v > hi: hi = v
            if v < lo: lo = v
        if ok: mx[i] = hi; mn[i] = lo
    return mx, mn

@nb.njit(cache=True)
def next_open(O, maxlate):
    n = len(O); nxt = np.full(n, -1, np.int64); cur = -1
    for j in range(n - 1, -1, -1):
        if np.isfinite(O[j]): cur = j
        if cur >= 0 and cur - j <= maxlate: nxt[j] = cur
    return nxt

@nb.njit(cache=True)
def exit_table(O, H, L, nxt, side, bracket, hold, R, stop_mult, tgt_mult):
    """For every bar i as SIGNAL bar: fill at O[i+1]. Returns ex_free (earliest bar index a next fill may use), ex_time (bar index used for
    timestamping the exit), ratio = exit price / entry price. -1/NaN when invalid."""
    n = len(O)
    ex_free = np.full(n, -1, np.int64); ex_time = np.full(n, -1, np.int64); ratio = np.full(n, np.nan)
    for i in range(n - 1):
        f = i + 1; E = O[f]
        if not np.isfinite(E): continue
        done = False
        if bracket:
            r = R[i]
            if not (np.isfinite(r) and r > 0): continue
            if side > 0:
                stop = E * (1 - stop_mult * r); tgt = E * (1 + tgt_mult * r)
            else:
                stop = E * (1 + stop_mult * r); tgt = E * (1 - tgt_mult * r)
            for j in range(f, f + hold):
                if j >= n: break
                if not (np.isfinite(H[j]) and np.isfinite(L[j])): continue
                if side > 0:
                    hs = L[j] <= stop; ht = H[j] >= tgt
                    if hs:
                        px = min(stop, O[j]) if np.isfinite(O[j]) else stop
                    elif ht:
                        px = tgt
                    else: continue
                else:
                    hs = H[j] >= stop; ht = L[j] <= tgt
                    if hs:
                        px = max(stop, O[j]) if np.isfinite(O[j]) else stop
                    elif ht:
                        px = tgt
                    else: continue
                ex_free[i] = j + 1; ex_time[i] = j; ratio[i] = px / E; done = True
                break
        if done: continue
        tgt_i = f + hold
        if tgt_i >= n: continue
        x = nxt[tgt_i]
        if x < 0: continue
        ex_free[i] = x; ex_time[i] = x; ratio[i] = O[x] / E
    return ex_free, ex_time, ratio

@nb.njit(cache=True)
def greedy(side, lag, a, b, elig, exL_free, exL_time, exS_free, exS_time):
    """One position at a time. Signal bar i, fill f=i+1 in [a,b), exit time bar < b. lag>0 circularly shifts the signal array INSIDE [a,b)."""
    span = b - a; cap = max(span, 1)
    oi = np.empty(cap, np.int64); osd = np.empty(cap, np.int8); k = 0; free = 0
    for i in range(max(a - 1, 0), b - 1):
        if lag > 0:
            j = a + ((i - a - lag) % span)
            s = side[j]
        else:
            s = side[i]
        if s == 0 or not elig[i]: continue
        f = i + 1
        if f < a or f < free: continue
        if s > 0:
            xf = exL_free[i]; xt = exL_time[i]
        else:
            xf = exS_free[i]; xt = exS_time[i]
        if xf < 0 or xt >= b: continue
        oi[k] = i; osd[k] = s; k += 1; free = xf
    return oi[:k], osd[:k]

@nb.njit(cache=True)
def greedy_mean_net(side, lag, a, b, elig, exL_free, exL_time, exS_free, exS_time, netL, netS):
    span = b - a; free = 0; tot = 0.0; cnt = 0
    for i in range(max(a - 1, 0), b - 1):
        if lag > 0:
            j = a + ((i - a - lag) % span)
            s = side[j]
        else:
            s = side[i]
        if s == 0 or not elig[i]: continue
        f = i + 1
        if f < a or f < free: continue
        if s > 0:
            xf = exL_free[i]; xt = exL_time[i]
        else:
            xf = exS_free[i]; xt = exS_time[i]
        if xf < 0 or xt >= b: continue
        tot += netL[i] if s > 0 else netS[i]; cnt += 1; free = xf
    return tot, cnt

@nb.njit(cache=True)
def random_entry_means(popL, popS, nL, nS, B, seed):
    """Mean net per trade of nL random LONG + nS random SHORT entries drawn WITHOUT replacement from the eligible populations (partial Fisher-Yates)."""
    np.random.seed(seed)
    out = np.empty(B)
    pl = np.arange(len(popL)); ps = np.arange(len(popS))
    for b in range(B):
        s = 0.0
        for k in range(nL):
            j = k + np.random.randint(0, len(popL) - k)
            t = pl[k]; pl[k] = pl[j]; pl[j] = t
            s += popL[pl[k]]
        for k in range(nS):
            j = k + np.random.randint(0, len(popS) - k)
            t = ps[k]; ps[k] = ps[j]; ps[j] = t
            s += popS[ps[k]]
        out[b] = s / (nL + nS)
    return out

@nb.njit(cache=True)
def kalman_z(C, K, W):
    """R1: Est_t = Est_{t-1} + K (C_t - Est_{t-1}) (fixed gain K, initialised at the first close after any missing bar);
    e_t = C_t - Est_t; sigma_t = population std of e over the last W bars (all present); Z_t = e_t / sigma_t."""
    n = len(C); e = np.full(n, np.nan); z = np.full(n, np.nan)
    est = np.nan
    for i in range(n):
        c = C[i]
        if not np.isfinite(c):
            est = np.nan; continue
        if not np.isfinite(est): est = c
        else: est = est + K * (c - est)
        e[i] = c - est
    for i in range(W - 1, n):
        acc = 0.0; ok = True
        for j in range(i - W + 1, i + 1):
            if not np.isfinite(e[j]): ok = False; break
            acc += e[j]
        if not ok: continue
        mu = acc / W; ss = 0.0
        for j in range(i - W + 1, i + 1):
            d = e[j] - mu; ss += d * d
        sd = math.sqrt(ss / W)
        if sd > 0: z[i] = e[i] / sd
    return z

# ---------------------------------------------------------------- features and signals
def build_signals(g):
    O, H, L, C, V = g["O"], g["H"], g["L"], g["C"], g["V"]
    n = g["n"]
    with np.errstate(invalid="ignore"):
        flat = (O == H) & (H == L) & (L == C)
        ok = np.isfinite(C) & np.isfinite(O) & np.isfinite(H) & np.isfinite(L) & ~flat
        sig = {}
        for name, N in (("a1", 10), ("a2", 30)):
            mx, mn = prior_max_min(C, N); s = np.zeros(n, np.int8)
            s[ok & (C > mx)] = 1; s[ok & (C < mn)] = -1; sig[name] = s
        for name, W, thr in (("b1", 20, 2.0), ("b2", 60, 2.5)):
            m, sd = rolling_mean_std(C, W); s = np.zeros(n, np.int8)
            z = (C - m) / sd
            good = ok & (sd > 0)
            s[good & (z < -thr)] = 1; s[good & (z > thr)] = -1; sig[name] = s
        rng = H - L
        rm = win_mean(rng, 60, False); vm = win_mean(V, 60, False)
        burst = ok & (rm > 0) & (vm > 0) & (rng >= 3.0 * rm) & (V >= 3.0 * vm)
        d = np.sign(C - O).astype(np.int8)
        s = np.zeros(n, np.int8); s[burst] = d[burst]; sig["c1"] = s
        sig["c2"] = (-s).astype(np.int8)
        zk = kalman_z(C, KALMAN_K, KALMAN_W)
        zp = np.r_[np.nan, zk[:-1]]
        s = np.zeros(n, np.int8)
        s[ok & (zk > KALMAN_THR) & (zk < zp)] = -1     # above +2 and turning lower -> short
        s[ok & (zk < -KALMAN_THR) & (zk > zp)] = 1     # below -2 and turning higher -> long
        sig["r1"] = s
        R = 3.0 * win_mean(rng, 30, True) / C
        Rvalid = np.isfinite(R) & (R > 0)
    return sig, R, Rvalid, ok

# ---------------------------------------------------------------- statistics
def _day_index(ts):
    return (ts // 86400).astype(np.int64)

def trade_stats(f_idx, x_time, net, t0, a, b, sides=None):
    n = len(net)
    d0 = (t0 + 60 * a) // 86400; d1 = (t0 + 60 * (b - 1)) // 86400; days = int(d1 - d0 + 1)
    out = {"n": int(n), "days": days, "trades_per_hour": n / ((b - a) / 60.0)}
    if n == 0:
        out.update(win_rate=None, mean_net=None, total_return=0.0, max_dd=0.0, sharpe=None, t_trade=None, t_day=None, t_gate=None, time_in_market=0.0, ruin=False)
        return out
    net = np.asarray(net, float)
    mean = net.mean(); sd = net.std(ddof=1) if n > 1 else 0.0
    t_trade = mean / (sd / math.sqrt(n)) if sd > 0 else None
    ts_x = t0 + 60 * np.asarray(x_time, np.int64)
    daily = np.bincount(np.clip(_day_index(ts_x) - d0, 0, days - 1), weights=net, minlength=days)
    dm = daily.mean(); dsd = daily.std(ddof=1) if days > 1 else 0.0
    sharpe = dm / dsd * math.sqrt(365) if dsd > 0 else None
    t_day = dm / (dsd / math.sqrt(days)) if dsd > 0 else None
    eq = 1.0 + np.cumsum(net); peak = np.maximum.accumulate(np.concatenate([[1.0], eq]))[1:]
    tg = None if (t_trade is None or t_day is None) else min(t_trade, t_day)
    inm = float((np.asarray(x_time) - np.asarray(f_idx)).sum()) / (b - a)
    out.update(win_rate=float((net > 0).mean()), mean_net=float(mean), total_return=float(net.sum()), max_dd=float((peak - eq).max()),
               sharpe=None if sharpe is None else float(sharpe), t_trade=None if t_trade is None else float(t_trade),
               t_day=None if t_day is None else float(t_day), t_gate=None if tg is None else float(tg), time_in_market=inm,
               ruin=bool(eq.min() <= 0), equity_end=float(eq[-1]), worst_trade=float(net.min()), p1_trade=float(np.quantile(net, 0.01)),
               loss_days_ge_2pct=int((daily <= -0.02).sum()))
    if sides is not None:
        sd_ = np.asarray(sides)
        out["by_side"] = {nm: ({"n": int((sd_ == v).sum()), "mean_net": float(net[sd_ == v].mean()), "total_return": float(net[sd_ == v].sum())} if (sd_ == v).any() else {"n": 0, "mean_net": None, "total_return": 0.0})
                          for nm, v in (("long", 1), ("short", -1))}
    return out

def buy_hold(g, a, b):
    O, C = g["O"], g["C"]; t0 = g["t0"]
    seg_o = O[a:b]; seg_c = C[a:b]
    fo = np.flatnonzero(np.isfinite(seg_o)); fc = np.flatnonzero(np.isfinite(seg_c))
    if len(fo) == 0: return {"ret": None}
    ret = seg_c[fc[-1]] / seg_o[fo[0]] - 1.0
    ts = t0 + 60 * (a + fc); day = ts // 86400
    last = np.flatnonzero(np.r_[day[1:] != day[:-1], True])
    dc = seg_c[fc][last]
    dr = dc[1:] / dc[:-1] - 1.0
    sh = dr.mean() / dr.std(ddof=1) * math.sqrt(365) if len(dr) > 2 and dr.std(ddof=1) > 0 else None
    pk = np.maximum.accumulate(dc); dd = float(((pk - dc) / pk).max())
    return {"ret": float(ret), "max_dd_frac": dd, "sharpe": None if sh is None else float(sh)}

def holm(pvals):
    p = np.asarray(pvals, float); m = len(p); order = np.argsort(p); adj = np.empty(m); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * p[i])); adj[i] = run
    return adj

# ---------------------------------------------------------------- cost proxies (computed on TRAIN only)
def cs_halfspread(g, a, b):
    H, L, O, C = g["H"][a:b], g["L"][a:b], g["O"][a:b], g["C"][a:b]
    with np.errstate(invalid="ignore", divide="ignore"):
        flat = (O == H) & (H == L) & (L == C)
        ok = np.isfinite(H) & np.isfinite(L) & ~flat & (L > 0)
        pair = ok[:-1] & ok[1:]
        h0, l0, h1, l1 = H[:-1][pair], L[:-1][pair], H[1:][pair], L[1:][pair]
        beta = np.log(h0 / l0) ** 2 + np.log(h1 / l1) ** 2
        gamma = np.log(np.maximum(h0, h1) / np.minimum(l0, l1)) ** 2
        k = 3 - 2 * math.sqrt(2)
        alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / k - np.sqrt(gamma / k)
        S = 2 * (np.exp(alpha) - 1) / (1 + np.exp(alpha))
    Sc = np.maximum(S, 0.0)
    return {"s_cs": float(Sc.mean() / 2), "zero_share": float((S <= 0).mean()), "pairs": int(pair.sum())}

def roll_halfspread(g, a, b):
    C = g["C"][a:b]
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.diff(np.log(C)); ok = np.isfinite(r[:-1]) & np.isfinite(r[1:])
        cov = np.cov(r[:-1][ok], r[1:][ok])[0, 1] if ok.sum() > 10 else float("nan")
    return {"roll_half": float(math.sqrt(-cov)) if cov < 0 else 0.0, "cov": float(cov), "pairs": int(ok.sum())}

def s_range(g, a, b):
    with np.errstate(invalid="ignore"):
        x = (g["H"][a:b] - g["L"][a:b]) / g["C"][a:b]
    return float(0.5 * np.nanmedian(x))

# ---------------------------------------------------------------- funding
def funding_adjust(f_idx, x_time, side, t0, fund_hours, fund_rates):
    """Per trade: sum over UTC hour marks m with entry_ts <= m <= exit_ts of side*rate(m). Returns (adj, covered_mask). Before the first
    funding record or at a missing record: 0 applied and not covered."""
    ts_e = t0 + 60 * np.asarray(f_idx, np.int64); ts_x = t0 + 60 * np.asarray(x_time, np.int64)
    k0 = -(-ts_e // 3600); k1 = ts_x // 3600
    adj = np.zeros(len(ts_e)); cov = np.ones(len(ts_e), bool)
    first, last = fund_hours[0], fund_hours[-1]
    for off in range(3):
        k = k0 + off; m = k <= k1
        if not m.any(): break
        pos = np.searchsorted(fund_hours, k); pos = np.clip(pos, 0, len(fund_hours) - 1)
        hit = fund_hours[pos] == k
        r = np.where(hit, fund_rates[pos], 0.0)
        adj += np.where(m, side * r, 0.0)
        cov &= ~(m & ~hit) & ~(m & (k < first))
    cov &= ts_e // 3600 >= first
    return adj, cov

# ---------------------------------------------------------------- one slice, all variants
def run_slice(g, a, b, costs, fund=None, controls=True, B_rand=4999, B_shuf=4999, seed=1, sig_pack=None, rows_extra=None, force_controls_row=None, verbose=False, slices=None):
    """Evaluate all 6 x 5 variants on grid slice [a,b). costs: dict row->per-side c. fund: (hours, rates) or None.
    Returns list of records (one per variant), each with per-row stats and controls."""
    t0 = g["t0"]; O, H, L = g["O"], g["H"], g["L"]
    sig, R, Rvalid, ok = sig_pack if sig_pack is not None else build_signals(g)
    nxt = next_open(O, MAX_LATE)
    rng = np.random.default_rng(seed)
    rows = dict(costs)
    if rows_extra: rows.update(rows_extra)
    recs = []; span = b - a
    for ename, (kind, h) in EXITS.items():
        br = kind == "b"
        if ename == "xR":
            Rm = np.full(g["n"], XR_R); Rv_m = np.ones(g["n"], bool)
        else:
            Rm = R; Rv_m = Rvalid
        sm, tm = BRACKET.get(ename, (1.0, 1.5))
        exLf, exLt, rL = exit_table(O, H, L, nxt, 1, br, h, Rm, sm, tm)
        exSf, exSt, rS = exit_table(O, H, L, nxt, -1, br, h, Rm, sm, tm)
        elig = ok & (Rv_m if br else True)
        # populations for random-entry control
        idx = np.arange(g["n"])
        inwin = (idx + 1 >= a) & (idx + 1 < b)
        popmaskL = elig & inwin & (exLf >= 0) & (exLt < b) & (exLt >= 0)
        popmaskS = elig & inwin & (exSf >= 0) & (exSt < b) & (exSt >= 0)
        for sname in SIGNALS:
            side = sig[sname]
            oi, osd = greedy(side, 0, a, b, elig, exLf, exLt, exSf, exSt)
            f_idx = oi + 1
            isL = osd > 0
            ratio = np.where(isL, rL[oi], rS[oi]); xt = np.where(isL, exLt[oi], exSt[oi])
            rec = {"variant": f"{sname}-{ename}", "signal": sname, "exit": ename, "n_signals": int((side[a:b] != 0).sum()),
                   "n_trades": int(len(oi)), "n_long": int(isL.sum()), "n_short": int((~isL).sum()), "rows": {}}
            if len(oi):
                late = (xt - f_idx) - (h if not br else 0) if not br else None
                if not br: rec["late_exits"] = int((late > 0).sum()); rec["max_late_min"] = int(late.max())
                rec["gross_mean"] = float((osd * (ratio - 1.0)).mean())
            for rname, c in rows.items():
                net = osd * (ratio - 1.0) - c - c * ratio
                st = trade_stats(f_idx, xt, net, t0, a, b, sides=osd)
                st["controls"] = None
                screen = st["n"] >= MIN_TRADES and st["mean_net"] is not None and st["mean_net"] > 0 and st["t_gate"] is not None and st["t_gate"] > 3
                if controls and ((screen and rname in CONTROL_ROWS) or (force_controls_row == rname and len(oi) >= 20)):
                    netL_full = (rL - 1.0) - c - c * rL; netS_full = -(rS - 1.0) - c - c * rS
                    obs = net.mean()
                    nL, nS = int(isL.sum()), int(len(oi) - isL.sum())
                    popL = np.nan_to_num(netL_full[popmaskL]); popS = np.nan_to_num(netS_full[popmaskS])
                    if (nL > len(popL)) or (nS > len(popS)):
                        st["controls"] = {"error": "population smaller than trade count"}
                    else:
                        rm = random_entry_means(popL, popS, nL, nS, B_rand, int(rng.integers(1, 2**31 - 1)))
                        p_rand = (1 + int((rm >= obs - 1e-15).sum())) / (B_rand + 1)
                        if p_rand >= 0.05 and force_controls_row != rname:   # AMENDMENT 2: combined p >= p_random >= 0.05 cannot pass Holm; skip the shuffle
                            st["controls"] = {"p_random": p_rand, "p_shuffle": None, "p_combined": p_rand, "p_combined_is_lower_bound": True, "B_rand": B_rand, "B_shuf": 0,
                                              "random_mean": float(rm.mean()), "random_p95": float(np.quantile(rm, 0.95)), "obs_mean": float(obs)}
                        else:
                            lo = min(7 * 1440, span // 4); hi = span - lo
                            lags = rng.integers(lo, hi + 1, size=B_shuf)
                            nL0 = np.nan_to_num(netL_full); nS0 = np.nan_to_num(netS_full)
                            cnt_ge = 0
                            for lag in lags:
                                tot, cnt = greedy_mean_net(side, int(lag), a, b, elig, exLf, exLt, exSf, exSt, nL0, nS0)
                                if cnt > 0 and tot / cnt >= obs - 1e-15: cnt_ge += 1
                            p_shuf = (1 + cnt_ge) / (B_shuf + 1)
                            st["controls"] = {"p_random": p_rand, "p_shuffle": p_shuf, "p_combined": max(p_rand, p_shuf), "B_rand": B_rand, "B_shuf": B_shuf,
                                              "random_mean": float(rm.mean()), "random_p95": float(np.quantile(rm, 0.95)), "obs_mean": float(obs)}
                rec["rows"][rname] = st
                if slices and rname in ("HL_TT", PRIMARY_ROW, "HL_TT_SLIP_2X") and len(oi):
                    for sn, sa, sb in slices:
                        sa2, sb2 = max(sa, a), min(sb, b)
                        if sb2 <= sa2: continue
                        mk = (f_idx >= sa2) & (f_idx < sb2)
                        ss_ = trade_stats(f_idx[mk], xt[mk], net[mk], t0, sa2, sb2)
                        ss_["moments"] = {"n": int(mk.sum()), "sum": float(net[mk].sum()), "sumsq": float((net[mk] ** 2).sum()), "wins": int((net[mk] > 0).sum())}
                        rec.setdefault("slices", {}).setdefault(sn, {})[rname] = ss_
            # AMENDMENT 3 sensitivity rows on the primary cost: winsorised (+/-5%) and excluding zero-volume fill/exit bars
            if len(oi):
                cP = rows[PRIMARY_ROW]; netP = osd * (ratio - 1.0) - cP - cP * ratio
                Vv = g["V"]; zv = (Vv[f_idx] == 0) | (Vv[xt] == 0)
                rec["zero_volume_fill_or_exit_share"] = float(zv.mean())
                rec["rows"]["HL_TT_SLIP_WINS"] = trade_stats(f_idx, xt, np.clip(netP, -WINS_CLIP, WINS_CLIP), t0, a, b, sides=osd)
                rec["rows"]["HL_TT_SLIP_WINS"]["clipped_trades"] = int((np.abs(netP) > WINS_CLIP).sum())
                rec["rows"]["HL_TT_SLIP_EXZV"] = trade_stats(f_idx[~zv], xt[~zv], netP[~zv], t0, a, b, sides=osd[~zv])
                if br:
                    hit = np.where(isL, exLf[oi] != exLt[oi], exSf[oi] != exSt[oi])
                    stop = hit & (((osd > 0) & (ratio < 1.0)) | ((osd < 0) & (ratio > 1.0)))
                    tgt = hit & ~stop
                    rec["exit_reason_share"] = {"stop": float(stop.mean()), "target": float(tgt.mean()), "time": float((~hit).mean())}
            # funding sensitivity on the primary row
            if fund is not None and len(oi):
                c = rows[PRIMARY_ROW]
                adj, cov = funding_adjust(f_idx, xt, osd.astype(float), t0, fund[0], fund[1])
                net = osd * (ratio - 1.0) - c - c * ratio - adj
                st = trade_stats(f_idx, xt, net, t0, a, b, sides=osd); st["funding_covered_share"] = float(cov.mean()); st["funding_total"] = float(adj.sum())
                rec["rows"]["HL_TT_SLIP_FUND"] = st
            rec["buy_hold_ref"] = None
            recs.append(rec)
            if verbose: print(rec["variant"], rec["n_trades"], flush=True)
    return recs

def finalize_holm(all_recs, m_total, key="p_combined"):
    """all_recs: list of (coin, rec). Adds holm p to PRIMARY_ROW using combined control p (1.0 if not computed). m_total includes any added slots."""
    ps = []
    for coin, r in all_recs:
        st = r["rows"].get(PRIMARY_ROW)
        c = st.get("controls") if st else None
        ps.append(c["p_combined"] if c and "p_combined" in c else 1.0)
    ps += [1.0] * max(0, m_total - len(ps))
    adj = holm(ps)
    for (coin, r), a in zip(all_recs, adj):
        r["holm_p"] = float(a)
    return adj

def _gate(st, t_min, need_t=True):
    st = st or {}
    return (st.get("n", 0) >= MIN_TRADES and (st.get("mean_net") or 0) > 0 and st.get("total_return", 0) > 0 and
            ((st.get("t_gate") if st.get("t_gate") is not None else -99) > t_min if need_t else True))

def _pos(st):
    st = st or {}
    return (st.get("mean_net") or 0) > 0 and st.get("n", 0) > 0

def edge_verdict(rec_train, rec_hold=None, coin=None):
    """PREREG section 10 as amended (Amendment 3). Tiers: RESEARCH-ONLY (HL cost assumption) and TRADABLE-CANDIDATE (team floor).
    Every verdict carries the hard-coded LABEL, the NOTES and, for fixed-time exits, the NON-COMPLIANT label."""
    rt = rec_train["rows"]; st = rt.get(PRIMARY_ROW, {})
    g = {"n>=100": st.get("n", 0) >= MIN_TRADES, "mean_net>0": (st.get("mean_net") or 0) > 0 and st.get("total_return", 0) > 0,
         "t_gate>3": (st.get("t_gate") if st.get("t_gate") is not None else -99) > 3, "holm<0.05": rec_train.get("holm_p", 1.0) < 0.05}
    train_ok = all(g.values())
    out = {"label": LABEL, "notes": NOTES, "variant": rec_train.get("variant"), "train_gates": g, "train_pass": train_ok}
    if rec_train.get("exit") in NONCOMPLIANT_EXITS: out["compliance"] = NONCOMPLIANT_LABEL
    out["2x_train_net>0"] = _pos(rt.get("HL_TT_SLIP_2X"))
    out["range_train_net>0"] = _pos(rt.get("HL_TT_RANGE"))                       # second research gate (train)
    out["winsorised_train_gate"] = _gate(rt.get("HL_TT_SLIP_WINS"), 3)            # winsorised +/-5% must also pass (n, mean>0, t_gate>3)
    out["floor_train"] = {r: _gate(rt.get(r), 3) for r in ("TEAM_FLOOR", "TEAM_FLOOR_2X", "KRK_TT", "KRK_TT_2X")}
    if rec_hold is None:
        out["tier"] = "train-only note" if train_ok else "no edge"
        return out
    rh = rec_hold["rows"]; hs = rh.get(PRIMARY_ROW, {})
    hg = {"n>=100": hs.get("n", 0) >= MIN_TRADES, "mean_net>0": (hs.get("mean_net") or 0) > 0, "t_gate>3": (hs.get("t_gate") if hs.get("t_gate") is not None else -99) > 3}
    out["holdout_gates"] = hg; out["holdout_confirm"] = all(hg.values())
    out["2x_holdout_net>0"] = _pos(rh.get("HL_TT_SLIP_2X")); out["robust_2x"] = out["2x_train_net>0"] and out["2x_holdout_net>0"]
    out["range_holdout_net>0"] = _pos(rh.get("HL_TT_RANGE")); out["range_gate"] = out["range_train_net>0"] and out["range_holdout_net>0"]
    out["winsorised_holdout_net>0"] = _pos(rh.get("HL_TT_SLIP_WINS")); out["winsorised_gate"] = out["winsorised_train_gate"] and out["winsorised_holdout_net>0"]
    base = train_ok and out["holdout_confirm"]
    out["edge_pass_base"] = base
    out["cost_fragile"] = bool(base and not out["range_gate"])
    out["bad_print_sensitive"] = bool(base and not out["winsorised_gate"])
    out["edge_pass"] = bool(base and out["range_gate"] and out["winsorised_gate"])   # RESEARCH-ONLY pass
    out["floor_holdout"] = {r: _gate(rh.get(r), 3) for r in ("TEAM_FLOOR", "TEAM_FLOOR_2X", "KRK_TT", "KRK_TT_2X")}
    both = lambda r: out["floor_train"][r] and out["floor_holdout"][r]
    long_ok = all(((x.get(r, {}).get("by_side", {}).get("long", {}) or {}).get("mean_net") or 0) > 0 for x in (rt, rh) for r in ("TEAM_FLOOR",))
    out["team_floor_pass"] = bool(both("TEAM_FLOOR") and both("TEAM_FLOOR_2X"))
    out["kraken_floor_pass"] = bool(both("KRK_TT") and both("KRK_TT_2X"))
    has_stop = rec_train.get("exit") not in NONCOMPLIANT_EXITS
    out["long_side_floor_net>0"] = bool(long_ok)
    out["tradable_candidate"] = bool(out["edge_pass"] and out["team_floor_pass"] and has_stop and long_ok and coin != "SOL-USD")
    out["tradable_candidate_kraken_label"] = bool(out["tradable_candidate"] and out["kraken_floor_pass"])
    if out["tradable_candidate_kraken_label"]: tier = "TRADABLE-CANDIDATE (team floor + Kraken floor + 2x; still no path to paper or live without a new prereg)"
    elif out["tradable_candidate"]: tier = "TRADABLE-CANDIDATE (team floor + 2x; still no path to paper or live without a new prereg)"
    elif out["edge_pass"]: tier = "RESEARCH-ONLY pass (HL cost assumption; fails the team floor or has no stop)"
    elif out["cost_fragile"]: tier = "cost-fragile (fails the harsh half-range row)"
    elif out["bad_print_sensitive"]: tier = "bad-print sensitive (fails the winsorised row)"
    elif train_ok: tier = "train-pass, no holdout confirmation"
    elif st.get("n", 0) < MIN_TRADES: tier = "underpowered"
    else: tier = "no edge"
    if out["edge_pass"] and not out["robust_2x"]: tier += "; not robust to cost doubling"
    if out["edge_pass"] and coin == "SOL-USD": tier += "; SOL venue-noise caution (information-only unless BTC/ETH confirm)"
    out["tier"] = tier
    return out
