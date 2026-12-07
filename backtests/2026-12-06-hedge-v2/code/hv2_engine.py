"""HEDGE v2 engine (PREREG-HEDGE-V2-R1.md sec 2-8, R2 venue wording; base text PREREG-HEDGE-V2 prefix 95379f7bbae11314).
One unit = 1-3 coins sharing one $1,000 book: 0.5 spot sleeve (split equally across the unit's coins) + 0.5 cash that is the ONLY perp collateral.
Hedge = stopped, risk-sized short on a Kraken spot-margin-style isolated 1x collateral, while the coin's confirmed four-mood regime is in the hedge set.
Pure functions of the arrays passed in; no data access, no outcome statistic. The kernel `_sim` is plain numpy-style code that numba compiles; with
NUMBA_DISABLE_JIT=1 the same source runs as pure python (self-test S18 compares the two)."""
import numpy as np
try:
    import numba
    jit = numba.njit(cache=False)
except Exception:                      # pure-python fallback (slow, identical source)
    def jit(f): return f
H = 3600; D = 86400
NERVOUS, FREE_FALL = 3, 4
SETS = {"NF": (NERVOUS, FREE_FALL), "FF": (FREE_FALL,)}
MIN_SHIFT_H = 30 * 24
FUND_NONE, FUND_PAID_ONLY, FUND_TWO_WAY = 0, 1, 2          # HV1: PRIMARY = PAID_ONLY
STOP, TARGET, REGIME, DAILY, LIQ, BLOCKEND = 1, 2, 3, 4, 5, 6
REASON = {1: "stop", 2: "target", 3: "regime", 4: "daily_stop", 5: "liquidation", 6: "block_end"}
SEGCOLS = ["coin", "entry_h", "exit_h", "notional", "F0", "Fx", "q", "s", "price_pnl", "funding", "margin_fees", "trade_cost", "liq_fee", "net",
           "equity_open", "reason", "max_adverse"]
CTRNAMES = ["n_seg", "skip_size", "skip_cash", "skip_max_open", "skip_day_block", "skip_no_bar", "conv_events", "conv_fee_total",
            "leftover_deficiency", "max_gross", "hours_gt_1x", "daily_stop_closes", "seg_overflow"]
# par vector indices
P_CASH0, P_LIQ_LEVEL, P_LIQ_FEE, P_RISK, P_RR, P_ATRM, P_DSTOP, P_MIN_N, P_MAX_OPEN, P_WAIT_H, P_FUND = range(11)

@jit
def _me(st, k, F):
    return st[k, 4] + st[k, 3] * (st[k, 2] - F) + st[k, 8] - st[k, 10] - st[k, 9]

@jit
def _close(st, k, h, Fx, reason, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K):
    q = st[k, 3]; F0 = st[k, 2]; C = st[k, 4]
    pnl = q * (F0 - Fx); liq_fee = 0.0
    if reason == 5:
        liq_fee = par[P_LIQ_FEE] * q * Fx; close_cost = liq_fee          # 2% of notional, no taker fee (base sec 5)
    else:
        close_cost = perp_rt[k] / 2.0 * q * Fx
    me = C + pnl + st[k, 8] - st[k, 10] - st[k, 9] - close_cost
    net = me - C
    cash[0] += me
    idx = int(ctr[0])
    if idx < seg.shape[0]:
        seg[idx, 0] = k; seg[idx, 1] = st[k, 1]; seg[idx, 2] = h; seg[idx, 3] = C; seg[idx, 4] = F0; seg[idx, 5] = Fx; seg[idx, 6] = q
        seg[idx, 7] = st[k, 5]; seg[idx, 8] = pnl; seg[idx, 9] = st[k, 8]; seg[idx, 10] = st[k, 9]
        seg[idx, 11] = st[k, 10] + (close_cost if reason != 5 else 0.0); seg[idx, 12] = liq_fee; seg[idx, 13] = net
        seg[idx, 14] = st[k, 12]; seg[idx, 15] = reason; seg[idx, 16] = st[k, 11]
    else:
        ctr[12] += 1
    ctr[0] += 1
    st[k, 0] = 0.0
    if reason == 1 or reason == 2 or reason == 4 or reason == 5:
        st[k, 14] = 1.0; st[k, 15] = 0.0; st[k, 13] = h
    if reason == 4: ctr[11] += 1
    if cash[0] < 0.0:                                  # conversion (base sec 5; HV4 order set by conv_order)
        D_ = -cash[0]; did = 0
        for j in range(K):
            k2 = conv_order[j]
            if h < i0[k2] or units[k2] <= 0.0 or D_ <= 0.0: continue
            avail = units[k2] * sc[k2, h]; f = conv_fee[k2]
            need = D_ / (1.0 - f)
            did = 1
            if need <= avail:
                units[k2] -= need / sc[k2, h]; ctr[7] += need * f; cash[0] += D_; D_ = 0.0
            else:
                units[k2] = 0.0; ctr[7] += avail * f; cash[0] += avail * (1.0 - f); D_ = -cash[0]
        if did == 1: ctr[6] += 1
        if cash[0] < 0.0: ctr[8] += -cash[0]

@jit
def _sim(so, sc, fo, fh, fl, fc, swap_ok, mask, atr, frate, units0, pre_cap, i0, par, spot_half, perp_rt, m_open, m_roll,
         conv_fee, conv_order, day_idx, seg, ctr, eq):
    K, n = so.shape
    units = units0.copy(); cash = np.zeros(1); cash[0] = par[P_CASH0]
    st = np.zeros((K, 16)); 
    for k in range(K): st[k, 13] = -1.0e9
    E_ref = par[P_CASH0]
    for k in range(K): E_ref += pre_cap[k]
    block_day = -1; daily_flag = False
    for h in range(n):
        if h > 0 and day_idx[h] != day_idx[h - 1]: E_ref = eq[h - 1]
        # (i) settlement and rollover for hedges entered earlier
        for k in range(K):
            if st[k, 0] > 0.5:
                r = frate[k, h]; q = st[k, 3]
                if par[P_FUND] > 1.5: st[k, 8] += r * q * fo[k, h]
                elif par[P_FUND] > 0.5:
                    if r < 0.0: st[k, 8] += r * q * fo[k, h]            # funding paid is charged; funding received is not credited (HV1)
                if (h - int(st[k, 1])) % 4 == 0: st[k, 9] += m_roll[k] * q * fo[k, h]
        # (ii) regime-exit / daily-stop closes at the swap open
        for k in range(K):
            if st[k, 0] > 0.5:
                if daily_flag: _close(st, k, h, fo[k, h], 4, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
                elif not mask[k, h]: _close(st, k, h, fo[k, h], 3, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
        daily_flag = False
        # re-entry cycle tracking
        for k in range(K):
            if st[k, 14] > 0.5 and not mask[k, h]: st[k, 15] = 1.0
        # entries
        for k in range(K):
            if st[k, 0] > 0.5 or not mask[k, h] or h <= i0[k] or units[k] <= 0.0: continue
            if st[k, 14] > 0.5 and not (st[k, 15] > 0.5 and h >= st[k, 13] + par[P_WAIT_H]): continue
            if not swap_ok[k, h]: ctr[5] += 1; continue
            if day_idx[h] <= block_day: ctr[4] += 1; continue
            nopen = 0
            for j in range(K):
                if st[j, 0] > 0.5: nopen += 1
            if nopen >= par[P_MAX_OPEN]: ctr[3] += 1; continue
            spot_tot = 0.0; E = cash[0]; openN = 0.0
            for j in range(K):
                sv = pre_cap[j] if h < i0[j] else units[j] * so[j, h]
                spot_tot += sv; E += sv
                if st[j, 0] > 0.5: E += _me(st, j, fo[j, h]); openN += st[j, 3] * fo[j, h]
            F0 = fo[k, h]; a = atr[k, h]
            if not (a > 0.0) or not (F0 > 0.0): ctr[1] += 1; continue
            s = par[P_ATRM] * a / F0
            N1 = E * par[P_RISK] / (s + perp_rt[k])
            spot_k = units[k] * so[k, h]; head = E - spot_tot - openN
            N = min(min(spot_k, N1), min(cash[0], head))
            if N < par[P_MIN_N]:
                if cash[0] < par[P_MIN_N]: ctr[2] += 1
                else: ctr[1] += 1
                continue
            q = N / F0
            st[k, 0] = 1.0; st[k, 1] = h; st[k, 2] = F0; st[k, 3] = q; st[k, 4] = N; st[k, 5] = s
            st[k, 6] = F0 * (1.0 + s); st[k, 7] = F0 * (1.0 - par[P_RR] * s); st[k, 8] = 0.0
            st[k, 9] = m_open[k] * N; st[k, 10] = perp_rt[k] / 2.0 * N; st[k, 11] = 0.0; st[k, 12] = E
            cash[0] -= N
        # (iii) intrabar adverse first, then target
        for k in range(K):
            if st[k, 0] < 0.5 or not swap_ok[k, h]: continue
            q = st[k, 3]; F0 = st[k, 2]
            adv = (fh[k, h] - F0) / F0
            if adv > st[k, 11]: st[k, 11] = adv
            S = st[k, 6]
            L = (st[k, 4] + st[k, 8] - st[k, 10] - st[k, 9] + q * F0) / ((1.0 + par[P_LIQ_LEVEL]) * q)
            if L < 0.0: L = 0.0
            stop_hit = fo[k, h] >= S or fh[k, h] >= S; liq_hit = fh[k, h] >= L
            if stop_hit and liq_hit:
                if S <= L: stop_hit = True; liq_hit = False
                else: stop_hit = False
            if liq_hit: _close(st, k, h, fh[k, h], 5, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
            elif stop_hit:
                fx = fo[k, h] if fo[k, h] >= S else S
                _close(st, k, h, fx, 1, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
            elif fl[k, h] <= st[k, 7]:
                fx = fo[k, h] if fo[k, h] <= st[k, 7] else st[k, 7]
                _close(st, k, h, fx, 2, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
        # block end: close what is open at the swap close
        if h == n - 1:
            for k in range(K):
                if st[k, 0] > 0.5: _close(st, k, h, fc[k, h], 6, cash, units, sc, i0, perp_rt, conv_fee, conv_order, par, seg, ctr, K)
        # hourly close marks
        spot_v = 0.0; E = cash[0]; gross_n = 0.0
        for k in range(K):
            if h < i0[k]: sv = pre_cap[k]
            else:
                sv = units[k] * sc[k, h]
                if h == n - 1: sv = sv * (1.0 - spot_half[k])
            spot_v += sv; E += sv
            if st[k, 0] > 0.5: E += _me(st, k, fc[k, h]); gross_n += st[k, 3] * fc[k, h]
        eq[h] = E
        if E > 0.0:
            g = (spot_v + gross_n) / E
            if g > ctr[9]: ctr[9] = g
            if g > 1.0 + 1e-9: ctr[10] += 1
        if E <= E_ref * (1.0 - par[P_DSTOP]):
            daily_flag = True
            if day_idx[h] > block_day: block_day = day_idx[h]
    return 0

# ----------------------------------------------------------------------------------------------------------------------------
class HCoin:
    """grid G (hourly, common to the unit), Coinbase spot o/c, OKX swap o/h/l/c (+ present flag), ATR14d (price units, last complete day before
    each hour), confirmed regime conf (label at bar close), funding (T, r) of one source."""
    def __init__(s, coin, G, so, sc, fo, fh, fl, fc, ok, atr, conf, T, r):
        s.coin = coin; s.G = np.asarray(G, np.int64); s.so, s.sc = so, sc; s.fo, s.fh, s.fl, s.fc = fo, fh, fl, fc
        s.ok = np.asarray(ok, bool); s.atr = atr; s.conf = np.asarray(conf, np.int8); s.T = np.asarray(T, np.int64); s.r = np.asarray(r, float)

def hedge_mask(hc, hset, ga, gb):
    """hedge desired at hour g in [ga, gb): conf at bar g-1 in hset (signal at close of g-1, fill at open of g)."""
    c = hc.conf; g = np.arange(max(ga, 1), gb)
    m = np.zeros(gb - ga, bool); m[g - ga] = np.isin(c[g - 1], hset); return m

def segments(mask):
    v = np.concatenate([[False], mask, [False]]).astype(np.int8); d = np.diff(v)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))       # [start, end) in mask positions

def ffill(a):
    a = np.array(a, float); bad = np.isnan(a)
    if not bad.any(): return a
    idx = np.where(~bad, np.arange(len(a)), 0); np.maximum.accumulate(idx, out=idx); out = a[idx]
    first = np.flatnonzero(~bad)
    if len(first): out[: first[0]] = np.nan
    return out

def row_params(row, meas, bus_pct, conv_order_name="A", spot_fees=None, margin="gate"):
    """cost row -> per-coin vectors. rows: PF, PF_2X, GROSS, BUS (spot sleeve at Binance.US taker, hedge leg stays PF), PF_ROLL_LO (support-article margin rates).
    spot_fees: {coin: taker per side} overrides the spot RT for venue repricing (spot RT = 2 x taker + measured RT, no floor)."""
    import sf_params as P
    pf_s = max(2 * P.KRK_TAKER + meas, P.TEAM_FLOOR_RT); krf = 2 * P.KRF_TAKER + meas; pf_f = max(krf, P.TEAM_FLOOR_RT)
    if row == "PF": s_rt, p_rt = pf_s, pf_f
    elif row == "PF_2X": s_rt, p_rt = 2 * pf_s, 2 * pf_f
    elif row == "GROSS": s_rt, p_rt = 0.0, 0.0
    elif row == "BUS": s_rt, p_rt = 2 * bus_pct / 100 + meas, pf_f
    else: s_rt, p_rt = pf_s, pf_f
    if spot_fees is not None: s_rt = 2 * spot_fees + meas
    return s_rt, p_rt

def margin_rates(coin, row):
    import sf_params as P
    if row == "GROSS": return 0.0, 0.0
    if row == "PF_ROLL_LO": r = P.MARGIN_LO.get(coin, P.MARGIN_LO_DEFAULT)
    else: r = P.MARGIN_GATE.get(coin, P.MARGIN_GATE_DEFAULT)
    return r, r

CONV_FEE = {"BTC": 0.025, "ETH": 0.025}; CONV_DEFAULT = 0.05
CONV_ORDERS = {"A": ["SOL", "ETH", "BTC"], "B": ["BTC", "ETH", "SOL"]}      # A = highest fee first (PRIMARY), B = lowest fee first (HV4)

def run_unit(coins, ga, gb, masks, rt_spot, rt_perp, row="GROSS", fund_mode=FUND_PAID_ONLY, order="A", maxseg=4000,
             atr_mult=2.0, liq_fee=0.02, cash_frac=0.5, light=False):
    """coins: list of HCoin on one grid; [ga, gb) hour block; masks {coin: bool[n]}; rt_spot / rt_perp {coin: RT}; row selects margin rates and GROSS zeroing.
    -> dict(eq_hedged, eq_unhedged, segments [dict], ctr {..}, units, ...)"""
    K = len(coins); n = gb - ga; w = 1.0 / K
    def A(name): return np.ascontiguousarray(np.vstack([ffill(getattr(c, name)[ga:gb]) for c in coins]))
    so, sc, fo, fh, fl, fc = A("so"), A("sc"), A("fo"), A("fh"), A("fl"), A("fc")
    ok = np.vstack([c.ok[ga:gb] for c in coins]); atr = np.vstack([np.nan_to_num(np.asarray(c.atr[ga:gb], float), nan=0.0) for c in coins])
    mk = np.vstack([np.asarray(masks[c.coin], bool) for c in coins]); G0 = coins[0].G[0]
    frate = np.zeros((K, n))
    for j, c in enumerate(coins):
        gk = (c.T - G0) // H - ga; m_ = (gk >= 0) & (gk < n); np.add.at(frate[j], gk[m_], c.r[m_])
    spot_cap = (1.0 - cash_frac) * 1000.0 / K
    units0 = np.zeros(K); pre_cap = np.full(K, spot_cap); i0 = np.full(K, n + 1, np.int64); half = np.zeros(K)
    for j, c in enumerate(coins):
        i = next((g for g in range(n) if not np.isnan(c.so[ga + g])), None)
        half[j] = rt_spot[c.coin] / 2
        if i is None: continue
        i0[j] = i; units0[j] = spot_cap / (c.so[ga + i] * (1 + rt_spot[c.coin] / 2))
        for arr in (so, sc):                           # before the first Coinbase bar the sleeve is cash at its cap
            arr[j, :i] = c.so[ga + i]
    mrates = [margin_rates(c.coin, row) for c in coins]
    par = np.array([1000.0 * cash_frac, 0.40, liq_fee if row != "GROSS" else 0.0, 0.005, 1.5, atr_mult, 0.02, 10.0, 3.0, 24.0, float(fund_mode)])
    perp = np.array([rt_perp[c.coin] for c in coins]); mo = np.array([m[0] for m in mrates]); mr = np.array([m[1] for m in mrates])
    cf = np.array([0.0 if row == "GROSS" else CONV_FEE.get(c.coin, CONV_DEFAULT) for c in coins])
    names = [c.coin for c in coins]; co = np.array([names.index(x) for x in CONV_ORDERS[order] if x in names] + [j for j, x in enumerate(names) if x not in CONV_ORDERS[order]], np.int64)
    day_idx = (coins[0].G[ga:gb] // D).astype(np.int64)
    seg = np.zeros((maxseg, len(SEGCOLS))); ctr = np.zeros(16); eq = np.zeros(n)
    _sim(so, sc, fo, fh, fl, fc, ok, mk, atr, frate, units0, pre_cap, i0, par, half, perp, mo, mr, cf, co, day_idx, seg, ctr, eq)
    ns = min(int(ctr[0]), maxseg); sg = []
    if light:      # controls: no per-segment dicts, no unhedged book
        return dict(eq_hedged=eq, rets=seg[:ns, 13] / seg[:ns, 3] if ns else np.zeros(0), n=ns, ctr=dict(zip(CTRNAMES, ctr[:len(CTRNAMES)].tolist())))
    for r_ in seg[:ns]:
        d = dict(zip(SEGCOLS, r_.tolist())); d["coin"] = names[int(d["coin"])]; d["reason"] = REASON[int(d["reason"])]
        d["entry_ts"] = int(coins[0].G[ga + int(d["entry_h"])]); d["exit_ts"] = int(coins[0].G[ga + int(d["exit_h"])])
        d["hours"] = int(d["exit_h"] - d["entry_h"]); d["ret"] = d["net"] / d["notional"]; d["loss_frac_equity"] = (-d["net"] / d["equity_open"]) if d["net"] < 0 else 0.0
        sg.append(d)
    eq_u = unhedged(coins, ga, gb, rt_spot, cash_frac)
    return dict(eq_hedged=eq, eq_unhedged=eq_u, segments=sg, ctr=dict(zip(CTRNAMES, ctr[:len(CTRNAMES)].tolist())), ga=ga, gb=gb, order=order,
                masks=masks, units=units0)

def unhedged(coins, ga, gb, rt_spot, cash_frac=0.5):
    """same-sleeve unhedged book (0.5 spot split over the coins + 0.5 cash), spot bought at the first Coinbase open, sold at the last close, same costs."""
    K = len(coins); n = gb - ga; cap = (1.0 - cash_frac) * 1000.0 / K; eq = np.full(n, 1000.0 * cash_frac)
    for c in coins:
        i0 = next((g for g in range(n) if not np.isnan(c.so[ga + g])), None)
        if i0 is None: eq += cap; continue
        u = cap / (c.so[ga + i0] * (1 + rt_spot[c.coin] / 2)); sc = ffill(c.sc[ga:gb]); sc[:i0] = np.nan
        v = np.where(np.isnan(sc), cap, u * sc); v[-1] -= rt_spot[c.coin] / 2 * u * (sc[-1] if not np.isnan(sc[-1]) else 0.0)
        eq = eq + v
    return eq

def full_bh(coins, ga, gb, rt_spot):
    """full-equity buy-and-hold of the unit's coins (reference): all $1,000 spot, same costs."""
    return unhedged(coins, ga, gb, rt_spot, cash_frac=0.0)

def mdd(eq):
    eq = np.asarray(eq, float); pk = np.maximum.accumulate(eq); return float(((eq - pk) / pk).min())

def random_masks(base_masks, ga, gb, rng, mode, elig_from=None):
    """controls: 'random' = same segment count and durations per coin, random non-overlapping placement; 'shift' = circular shift by a uniform offset,
    offsets within 30 days of zero excluded."""
    out = {}
    for c, m in base_masks.items():
        n = len(m); lo = 0 if elig_from is None else max(0, elig_from.get(c, ga) - ga)
        if mode == "shift":
            L_ = n - lo; ms = MIN_SHIFT_H if L_ > 2 * MIN_SHIFT_H + 1 else 0
            k = int(rng.integers(ms, L_ - ms)) if L_ > 2 * ms and L_ > 1 else 0; mm = m.copy(); mm[lo:] = np.roll(m[lo:], k); out[c] = mm; continue
        durs = [e - s for s, e in segments(m)]; mm = np.zeros(n, bool)
        for dlen in sorted(durs, reverse=True):
            for _ in range(200):
                s = int(rng.integers(lo, max(lo + 1, n - dlen)))
                if not mm[max(0, s - 1): s + dlen + 1].any(): mm[s:s + dlen] = True; break
        out[c] = mm
    return out
