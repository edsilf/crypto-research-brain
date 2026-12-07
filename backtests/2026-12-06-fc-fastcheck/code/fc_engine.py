"""FUNDING-CARRY engine (PREREG-FUNDING-CARRY.md secs 3-6). Delta-neutral pair = long spot + short perp of equal notional, OKX spot and swap
1h prices (same USDT quote on both legs), real OKX funding received/paid at each settlement while open. Pure functions of the arrays passed in.
Decision at each UTC midnight d from settlements with T <= d only; both legs fill at the open of the 1h bar starting d + 1 h (next bar)."""
import math
import numpy as np
import sf_params as P
H, D = P.H, P.D
APR_WIN = 7 * D; MIN_HOLD_BE = {"FC-BE30": 30.0, "FC-BE15": 15.0}; MARGIN_FRAC = 0.8; FILL_TOL = 6
RULES = ("FC-SIGN", "FC-BE30", "FC-BE15")

class Pair:
    """one coin: hourly grid G (int64 open times, step 1 h) with spot (s*) and swap (f*) arrays (NaN = missing) and funding (T, r)."""
    def __init__(s, coin, G, so, sh, sl, sc, fo, fh, fl, fc, T, r):
        s.coin = coin; s.G = np.asarray(G, np.int64); s.so, s.sh, s.sl, s.sc = so, sh, sl, sc; s.fo, s.fh, s.fl, s.fc = fo, fh, fl, fc
        s.T = np.asarray(T, np.int64); s.r = np.asarray(r, float); s.cr = np.concatenate([[0.0], np.cumsum(s.r)])
        fo = np.asarray(fo, float); s.fo_ff = fo.copy()                  # swap open, forward-filled (funding mark when the settlement hour is missing)
        for i in range(1, len(fo)):
            if np.isnan(s.fo_ff[i]): s.fo_ff[i] = s.fo_ff[i - 1]
        gi = ((s.T - s.G[0]) // H).astype(np.int64); ok = (gi >= 0) & (gi < len(s.G))
        per_h = np.zeros(len(s.G))                                         # funding per unit qty settled at hour index (T on the hour)
        np.add.at(per_h, gi[ok], s.r[ok] * np.nan_to_num(s.fo_ff[gi[ok]]))
        s.cumF = np.cumsum(per_h)                                          # cumF[h] = sum over settlements T <= G[h] of r_T x mark_T
    def with_funding(s, T, r):
        return Pair(s.coin, s.G, s.so, s.sh, s.sl, s.sc, s.fo, s.fh, s.fl, s.fc, T, r)
    def gi(s, t): return int((t - s.G[0]) // H)
    def apr7(s, d):
        """annualised sum of realized funding with T in (d - 7d, d]; None if coverage fails (first record > d - 7d + 24h, last record < d - 24h,
        or any gap > 24 h inside the window)."""
        a = np.searchsorted(s.T, d - APR_WIN, side="right"); b = np.searchsorted(s.T, d, side="right")
        if b - a < 2: return None
        seg = s.T[a:b]
        if seg[0] > d - APR_WIN + 24 * H or seg[-1] < d - 24 * H or np.diff(seg).max() > 24 * H: return None
        return float((s.cr[b] - s.cr[a]) * 365.0 / 7.0)
    def funding(s, t0, t1, q, fallback):
        """sum r_T * q * swap_mark(T) for t0 < T <= t1 (USD received by the short)"""
        a = np.searchsorted(s.T, t0, side="right"); b = np.searchsorted(s.T, t1, side="right"); tot = 0.0
        for k in range(a, b):
            i = s.gi(int(s.T[k])); m = s.fo_ff[i] if 0 <= i < len(s.G) and not np.isnan(s.fo_ff[i]) else fallback
            tot += s.r[k] * q * m
        return tot, b - a

def rt_legs(row, meas_rt, bus_pct=None):
    """(spot RT, perp RT) per pair leg. PF: spot max(2x0.80%+meas, 0.70%); perp max(2x0.05%+meas, 0.70%) (team floor). 2X = both doubled.
    KRF (sensitivity): spot PF, perp 2x0.05%+meas (no floor). BUS (sensitivity): spot 2 x Binance.US base taker + meas, perp KRF. GROSS 0."""
    pf_s = max(2 * P.KRK_TAKER + meas_rt, P.TEAM_FLOOR_RT); krf = 2 * P.KRF_TAKER + meas_rt; pf_f = max(krf, P.TEAM_FLOOR_RT)
    if row == "PF": return pf_s, pf_f
    if row == "PF_2X": return 2 * pf_s, 2 * pf_f
    if row == "KRF": return pf_s, krf
    if row == "BUS":
        if bus_pct is None: return None
        return 2 * bus_pct / 100 + meas_rt, krf
    if row == "GROSS": return 0.0, 0.0
    raise ValueError(row)

def decision_days(t0, t1):
    d = int(math.ceil(t0 / D) * D); out = []
    while d < t1: out.append(d); d += D
    return np.array(out, np.int64)

def rule_mask(pair, days, rule, rt_pf_total):
    """desired state (1 in / 0 out / -1 not eligible) per decision day; hysteresis: enter above threshold, exit when APR7 <= 0."""
    thr = 0.0 if rule == "FC-SIGN" else rt_pf_total * 365.0 / MIN_HOLD_BE[rule]
    st = np.zeros(len(days), np.int8); cur = 0
    for k, d in enumerate(days):
        a = pair.apr7(int(d))
        if a is None: st[k] = -1; cur = 0; continue
        if cur == 0 and ((a > thr) if rule == "FC-SIGN" else (a >= thr)): cur = 1
        elif cur == 1 and a <= 0: cur = 0
        st[k] = cur
    return st

def _fill_index(pair, t):
    """first hour at or after t (within FILL_TOL hours) with both spot and swap opens present"""
    i0 = pair.gi(t)
    for i in range(i0, min(i0 + FILL_TOL, len(pair.G))):
        if i >= 0 and not (np.isnan(pair.so[i]) or np.isnan(pair.fo[i])): return i
    return None

def simulate(pair, days, mask, rows, meas_rt, block_end, bus_pct=None, funding_override=None):
    """mask (per decision day, 1 = hold) -> trades. Entry when the mask turns 1, exit fill when it turns 0 (or ineligible), forced margin exit
    if the perp leg's loss at any 1h high reaches 80% of its collateral (N + funding received); re-entry needs the mask to be 1 at a later
    decision day. A pair still open at block_end is right-censored (reported, not scored). Each trade: N = 1 per leg (unit notional);
    ret = net / 2 (return on the capital of both legs). Returns dict(trades=[...], censored=[...], skips={})."""
    F = funding_override or pair
    trades = []; censored = []; skips = {}; k = 0; n = len(days)
    def sk(w): skips[w] = skips.get(w, 0) + 1
    while k < n:
        if mask[k] != 1: k += 1; continue
        i = _fill_index(pair, int(days[k]) + H)
        if i is None: sk("no_fill_bar"); k += 1; continue
        S0, F0 = float(pair.so[i]), float(pair.fo[i]); q = 1.0 / F0; t_in = int(pair.G[i])
        j = k + 1
        while j < n and mask[j] == 1: j += 1
        t_plan = int(days[j]) + H if j < n else None                          # planned exit fill time (mask turns 0) or none in block
        i_end = pair.gi(t_plan) if t_plan is not None else pair.gi(min(block_end, int(pair.G[-1]) + H)) - 1
        exit_i = None; why = "rule"
        # margin check on swap highs, hour by hour (funding received counted as collateral)
        hh = min(i_end, len(pair.G) - 1) + 1
        if hh > i:                                                          # vectorised: funding received through hour h = q x (cumF[h] - cumF[i_in])
            base = F.cumF[i]                                                # settlements with T <= t_in are excluded (T > t_in counts)
            recv = q * (F.cumF[i:hh] - base)
            with np.errstate(invalid="ignore"): hit = np.flatnonzero(q * (pair.fh[i:hh] - F0) >= MARGIN_FRAC * (1.0 + recv))
            if len(hit): exit_i = i + int(hit[0]) + 1; why = "margin_exit"
        if exit_i is None and t_plan is not None:
            exit_i = _fill_index(pair, t_plan)
            if exit_i is None: exit_i = pair.gi(t_plan); why = "rule_late"
        if exit_i is None or exit_i >= len(pair.G) or int(pair.G[min(exit_i, len(pair.G) - 1)]) >= block_end:
            censored.append(dict(coin=pair.coin, entry_ts=t_in)); break
        while exit_i < len(pair.G) and (np.isnan(pair.so[exit_i]) or np.isnan(pair.fo[exit_i])): exit_i += 1
        if exit_i >= len(pair.G) or int(pair.G[exit_i]) >= block_end: censored.append(dict(coin=pair.coin, entry_ts=t_in)); break
        S1, F1 = float(pair.so[exit_i]), float(pair.fo[exit_i]); t_out = int(pair.G[exit_i])
        fund, nset = F.funding(t_in, t_out, q, F0)
        spot = S1 / S0 - 1.0; perp = q * (F0 - F1); gross = spot + perp + fund
        tr = dict(coin=pair.coin, entry_ts=t_in, exit_ts=t_out, reason=why, S0=S0, S1=S1, F0=F0, F1=F1, basis0=F0 / S0 - 1, basis1=F1 / S1 - 1,
                  spot=spot, perp=perp, funding=fund, n_settle=int(nset), gross=gross, hold_days=(t_out - t_in) / D)
        for row in rows:
            rl = rt_legs(row, meas_rt, bus_pct)
            if rl is None: tr[f"net_{row}"] = None; continue
            rs, rf = rl; cost = rs / 2 * (1 + S1 / S0) + rf / 2 * (1 + q * F1)
            tr[f"net_{row}"] = (gross - cost) / 2.0                        # return on 2 units of capital
        trades.append(tr)
        # resume at the first decision day whose fill is after the exit
        k = j if why != "margin_exit" else int(np.searchsorted(days, t_out - H, side="right"))
        if k < n and int(days[k]) + H <= t_out: k += 1
    return dict(trades=trades, censored=censored, skips=skips)

def daily_book(pair_trades, days_all, row):
    """per-coin book equity on decision days (start 1,000): each trade compounds the full book at its exit day (ret = net per 2 units)."""
    eq = 1000.0; out = []; ex = sorted(pair_trades, key=lambda t: t["exit_ts"]); j = 0
    for d in days_all:
        while j < len(ex) and ex[j]["exit_ts"] <= d:
            v = ex[j].get(f"net_{row}")
            if v is not None: eq *= (1 + v)
            j += 1
        out.append(eq)
    return np.array(out)
