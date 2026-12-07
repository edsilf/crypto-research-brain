"""WINTER-2 signal generation (PREREG secs 3c, 3d, 3e) and DCA day choices (secs 3a, 3b). SIGNALS ONLY: nothing here reads or computes a
return, P&L or outcome (DCA fill PRICES are looked up in w2_dca.py, not here). Every feature at native bar t uses bars <= t only (rolling windows
ending at t; zigzag pivots only from their confirmation bar's close)."""
import wc_common as WCC                       # MUST be first: verifies the 9 locked round-2 modules, applies round-2 Amendment 4
import json
from pathlib import Path
import numpy as np
import wc_spectral as WS
import phi_signals as X                       # byte-identical copy of the locked phi-designs / winter-cycle zigzag code
C, E, PHI = WCC.C, WCC.E, WCC.PHI
BAR = C.BAR; DAY = 86400; HR = 3600
STOP = 0.05; NO_TARGET = 1e6                  # 5% stop; no profit target (time exit)
NULL_W2 = json.loads((Path(__file__).resolve().parent / "null_tables_w2.json").read_text())
W200 = 200                                    # ideas A and D: the WINTER-CYCLE 200-day window
FW_W = (40, 50, 60, 70, 80, 90)               # idea C windows, ascending (the smallest firing W sets the hold)
FW_PMIN, FW_PMAX = 9.0, 19.0                  # FractalWave cycle lengths (days), inclusive
FW_WARM = 90
RANK_N = {"W2-D-RANK-TOP3": 3, "W2-D-RANK-TOP5": 5}
COMP_R = 0.618; COMP_TOL = 0.10; COMP_LOOK = 30; COMP_HOLD = 30; COMP_COOL = 6; COMP_WARM = 40
FIB_GAPS = {"W2-B-FIBGAP-13": 13, "W2-B-FIBGAP-21": 21, "W2-B-FIBGAP-34": 34, "W2-B-FIBGAP-55": 55}
DCA_VARIANTS = ["W2-A-DCA-PHASE"] + list(FIB_GAPS)
TRADE_VARIANTS = ["W2-C-FW-STRONG", "W2-C-FW-PHI", "W2-D-RANK-TOP3", "W2-D-RANK-TOP5", "W2-E-COMP-4h"]
VARIANTS = DCA_VARIANTS + TRADE_VARIANTS      # Holm m = 10 (PREREG sec 3), index = seed variant index
assert len(VARIANTS) == 10
PHASE_DAYS = 7                                # idea A: days 1..7 of the month

def g_of(W):
    s = str(W)
    return np.asarray(NULL_W2["g"][s], float) if s in NULL_W2["g"] else WS.null_g(W)

def _cache(mkt): return mkt.__dict__.setdefault("_w2cache", {})

def feats(mkt, coin, W, tf="1d"):
    key = ("F", coin, W, tf); cc = _cache(mkt)
    if key not in cc:
        df = mkt.native(coin, tf); sp = WS.window_spectra(np.log(df.c.values), W, g=g_of(W))
        cc[key] = dict(df=df, sp=sp, ks=WS.peaks(sp, True), ka=WS.peaks(sp, False))
    return cc[key]

def _sig(coin, tf, df, p, hold, tag, cooldown_bars=1, stop_frac=STOP, tgt_frac=NO_TARGET):
    return E.Sig(coin, 1, int(df.index[p] + BAR[tf]), "market", stop_frac=float(stop_frac), tgt_frac=float(tgt_frac), hold_s=int(hold) * BAR[tf],
                 cooldown_s=int(cooldown_bars) * BAR[tf], tag=tag)

def turning_up(sp, kept, W, delta=None):
    """rule 9 on the rebuilt wave of `kept`: rising one bar ahead AND still below the midline. Returns (cond, A, th)."""
    A, th = WS.amp_phase(sp, kept, delta)
    redge = WS.rebuilt(A, th, kept, W, np.array([W - 1]))[:, 0]
    return sp["valid"] & (kept[:, 0] > 0) & (WS.edge_slope(A, th, kept, W) > 0) & (redge < 0), A, th

def random_deltas(rng, coins, Ws):
    return {coin: {W: rng.uniform(0, 2 * np.pi, (W - 1) // 2 + 2) for W in Ws} for coin in coins}

# ---------------- idea A: day choice inside days 1..7 (no price outcome here) ----------------
def phase_turn(mkt, coin, delta=None):
    """bool array over the coin's daily bars: the 200-day window ending at this bar has >= 1 strong cycle and is turning up (rules 5, 6, 9)."""
    f = feats(mkt, coin, W200); cond, _, _ = turning_up(f["sp"], f["ks"], W200, None if delta is None else delta[W200])
    return f["df"], cond

def phase_day(df, cond, month_ts):
    """first d in 1..7 whose decision bar (the daily bar of day d-1, closing at 00:00 UTC of day d) qualifies; else 7. Returns (d, qualified)."""
    idx = df.index.values
    for d in range(1, PHASE_DAYS + 1):
        tb = month_ts + (d - 1) * DAY - DAY; p = int(np.searchsorted(idx, tb))
        if p < len(idx) and idx[p] == tb and cond[p]: return d, True
    return PHASE_DAYS, False

# ---------------- idea C: FractalWave-length windows ----------------
def fw_cond(mkt, coin, phi_mode, q=PHI, delta=None):
    """(df, pos, hold) entry bars; the smallest window that fires (all of rules 5, 6, 9, 10 and the 9-19 d band; + rule 7 if phi_mode) sets the hold."""
    df = feats(mkt, coin, FW_W[0])["df"]; T = len(df); fire = np.zeros(T, bool); hold = np.zeros(T, int)
    for W in FW_W:
        f = feats(mkt, coin, W); ks = f["ks"]; k0 = ks[:, 0]
        per = W / np.where(k0 > 0, k0, 1).astype(float)
        cond, A, th = turning_up(f["sp"], ks, W, None if delta is None else delta[W])
        cond &= (k0 > 0) & (per >= FW_PMIN) & (per <= FW_PMAX)
        if phi_mode: cond &= WS.phi_pair(ks, q)
        h = WS.hold_bars(k0, W, 1.0)
        rows = np.flatnonzero(cond & ~fire)
        if len(rows):
            rise = WS.proj_rise(A[rows], th[rows], ks[rows], W, h[rows]); rows = rows[rise >= WS.MOVE_MIN]
        fire[rows] = True; hold[rows] = h[rows]
    fire[:C.eligible_from(df, FW_WARM, "1d")] = False
    pos = np.flatnonzero(fire); return df, pos, hold[pos]

def fw_eligible(mkt, coin, block):
    """bars where some window is valid with a dominant local peak (no threshold) of period 9-19 d; hold = one full period of the smallest such window."""
    df = feats(mkt, coin, FW_W[0])["df"]; T = len(df); ok = np.zeros(T, bool); hold = np.zeros(T, int)
    for W in FW_W:
        f = feats(mkt, coin, W); k = f["ka"][:, 0]; per = W / np.where(k > 0, k, 1).astype(float)
        c = f["sp"]["valid"] & (k > 0) & (per >= FW_PMIN) & (per <= FW_PMAX) & ~ok
        hold[c] = WS.hold_bars(k, W, 1.0)[c]; ok |= c
    pos = C.block_slice(df, C.eligible_from(df, FW_WARM, "1d"), block); pos = pos[ok[pos]]
    return df, pos, hold

def fw_signals(mkt, name, q=PHI, deltas=None, coins=None):
    out = []; phi_mode = name.endswith("PHI")
    for coin in (coins or mkt.coins):
        df, pos, hold = fw_cond(mkt, coin, phi_mode, q, None if deltas is None else deltas[coin])
        out += [_sig(coin, "1d", df, int(p), int(h), name) for p, h in zip(pos, hold)]
    return out

# ---------------- idea D: cross-coin harmonic ranking ----------------
def rank_table(mkt, coins=None):
    """day grid x coins: score (whitened power of the dominant local peak, no threshold) where eligible, else NaN. Coins in ticker order."""
    key = ("RANK", tuple(coins or mkt.coins)); cc = _cache(mkt)
    if key in cc: return cc[key]
    cs = sorted(coins or mkt.coins); per = {}; lo, hi = None, None
    for c in cs:
        f = feats(mkt, c, W200); df = f["df"]; ka = f["ka"]; k = ka[:, 0]
        sc = np.where(f["sp"]["valid"] & (k > 0), np.take_along_axis(f["sp"]["e"], np.clip(k - 1, 0, None)[:, None], axis=1)[:, 0], np.nan)
        sc[:C.eligible_from(df, W200, "1d")] = np.nan
        per[c] = (df, sc); a, b = int(df.index[0]), int(df.index[-1]); lo = a if lo is None else min(lo, a); hi = b if hi is None else max(hi, b)
    grid = np.arange(lo, hi + 1, DAY, dtype=np.int64); S = np.full((len(grid), len(cs)), np.nan)
    for j, c in enumerate(cs):
        df, sc = per[c]; i0 = int((int(df.index[0]) - lo) // DAY); S[i0:i0 + len(sc), j] = sc
    cc[key] = (grid, cs, S); return cc[key]

def top_sets(S, N, rng=None):
    """bool matrix: coin j is in day i's top N (score desc, ties by ticker order = column order); rows with < 2N eligible coins: none.
    rng given -> N coins drawn uniformly among the eligible (random-rank control)."""
    T, K = S.shape; out = np.zeros((T, K), bool); elig = ~np.isnan(S); n = elig.sum(axis=1)
    for i in np.flatnonzero(n >= 2 * N):
        cand = np.flatnonzero(elig[i])
        if rng is None: pick = cand[np.argsort(-S[i, cand], kind="stable")[:N]]
        else: pick = rng.choice(cand, size=N, replace=False)
        out[i, pick] = True
    return out

def rank_coin_cond(mkt, coin, delta=None):
    """turning up on the top-3 local peaks (no threshold) + 3% filter with the half-period hold. Returns (df, cond, hold)."""
    f = feats(mkt, coin, W200); ka = f["ka"]; cond, A, th = turning_up(f["sp"], ka, W200, None if delta is None else delta[W200])
    hold = WS.hold_bars(ka[:, 0], W200, 0.5); rows = np.flatnonzero(cond)
    if len(rows):
        rise = WS.proj_rise(A[rows], th[rows], ka[rows], W200, hold[rows]); cond[rows[rise < WS.MOVE_MIN]] = False
    cond[:C.eligible_from(f["df"], W200, "1d")] = False
    return f["df"], cond, hold

def rank_signals(mkt, name, deltas=None, coins=None, rng=None):
    N = RANK_N[name]; grid, cs, S = rank_table(mkt); top = top_sets(S, N, rng); out = []
    for j, c in enumerate(cs):
        if coins is not None and c not in coins: continue
        df, cond, hold = rank_coin_cond(mkt, c, None if deltas is None else deltas[c])
        i0 = int((int(df.index[0]) - int(grid[0])) // DAY); tp = top[i0:i0 + len(df), j]
        for p in np.flatnonzero(cond[:len(tp)] & tp): out.append(_sig(c, "1d", df, int(p), int(hold[p]), name))
    return out

def rank_eligible(mkt, coin, block):
    f = feats(mkt, coin, W200); df = f["df"]; ok = f["sp"]["valid"] & (f["ka"][:, 0] > 0)
    pos = C.block_slice(df, C.eligible_from(df, W200, "1d"), block); pos = pos[ok[pos]]
    return df, pos, WS.hold_bars(f["ka"][:, 0], W200, 0.5)

# ---------------- idea E: phi-damped compression run (4h) ----------------
def comp_scan(piv, c, se, elig, s1, r=COMP_R, tol=COMP_TOL):
    """pure function on one contiguous segment. piv: list of (kind, pivot_pos, value, conf_pos) (absolute positions); c: closes.
    Returns (entries, downs): entries = list of (t, L, h1) upside breakouts; downs = count of downside breakouts (not traded)."""
    ent = []; downs = 0
    for j in range(3, len(piv)):
        p = piv[j - 3:j + 1]
        if p[0][1] < se or p[3][3] < elig: continue
        v = [x[2] for x in p]; h = [abs(v[1] - v[0]), abs(v[2] - v[1]), abs(v[3] - v[2])]
        if min(h) <= 0: continue
        if not (abs(h[1] / h[0] - r) / r <= tol and abs(h[2] / h[1] - r) / r <= tol): continue
        U = [x[2] for x in p if x[0] == "H"][-1]; L = [x[2] for x in p if x[0] == "L"][-1]
        cf = p[3][3]; nxt = piv[j + 1][3] if j + 1 < len(piv) else None
        for t in range(cf, min(cf + COMP_LOOK, s1 - 1) + 1):
            if nxt is not None and t > cf and t >= nxt: break
            if np.isnan(c[t]): break
            if c[t] < L: downs += 1; break
            if c[t] > U: ent.append((t, L, h[0])); break
    return ent, downs

def comp_signals(mkt, name="W2-E-COMP-4h", r=COMP_R, coins=None, with_downs=False):
    out = []; downs = {}
    for coin in (coins or mkt.coins):
        df, elig, atr, segs = X.coin_swings(mkt, coin, "4h", COMP_WARM); c = df.c.values; last = -10 ** 9
        for s0, s1, se, piv in segs:
            ent, dn = comp_scan(piv, c, se, elig, s1, r); downs[coin] = downs.get(coin, 0) + dn
            for t, L, h1 in ent:
                out.append(_sig(coin, "4h", df, int(t), COMP_HOLD, name, COMP_COOL, stop_frac=(c[t] - L) / c[t], tgt_frac=h1 / c[t]))
    return (out, downs) if with_downs else out

def comp_eligible(mkt, coin, block):
    df, elig, atr, segs = X.coin_swings(mkt, coin, "4h", COMP_WARM)
    pos = C.block_slice(df, elig, block); return df, pos[~np.isnan(df.c.values[pos])]

# ---------------- registry ----------------
def signals_for(mkt, name, q=PHI, r=COMP_R, deltas=None, coins=None, rng=None):
    if name.startswith("W2-C-"): return fw_signals(mkt, name, q, deltas, coins)
    if name.startswith("W2-D-"): return rank_signals(mkt, name, deltas, coins, rng)
    if name == "W2-E-COMP-4h": return comp_signals(mkt, name, r, coins)
    raise ValueError(name)

def tf_of(name): return "4h" if name.endswith("4h") else "1d"
