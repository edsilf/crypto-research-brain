"""HEDGE engine (PREREG-HEDGE.md secs 3-6). Spot buy-and-hold of the unit's coins (Coinbase 1h, bought at the block's first hour, sold at
its last, Kraken-primary cost on both trades), plus a short perp overlay of equal notional while the coin's confirmed four-mood regime
(locked fm_regime.py, BASE params) at the signal bar is in the hedge set; the hedge fills at the next 1h open (OKX swap price) and is closed
at the next open after the regime leaves the set. Real OKX funding received/paid per settlement. Overlay accounting: the perp margin is not
taken from the spot capital (margin funding cost NOT MEASURED). Pure functions of the arrays passed in."""
import numpy as np
import sf_params as P
H = P.H
NERVOUS, FREE_FALL = 3, 4
SETS = {"NF": (NERVOUS, FREE_FALL), "FF": (FREE_FALL,)}
MIN_SHIFT_H = 30 * 24

class HCoin:
    """grid G (hourly, common to the unit), Coinbase spot o/c, OKX swap o/h, confirmed regime conf (label at bar close), funding (T, r)."""
    def __init__(s, coin, G, so, sc, fo, fh, conf, T, r):
        s.coin = coin; s.G = np.asarray(G, np.int64); s.so, s.sc, s.fo, s.fh = so, sc, fo, fh; s.conf = np.asarray(conf, np.int8)
        s.T = np.asarray(T, np.int64); s.r = np.asarray(r, float)

def hedge_mask(hc, hset, ga, gb):
    """desired hedge state for hour g in [ga, gb): conf at bar g-1 in hset (signal at close of g-1, fill at open of g)."""
    m = np.zeros(gb - ga, bool); c = hc.conf
    for g in range(max(ga, 1), gb): m[g - ga] = c[g - 1] in hset
    return m

def segments(mask):
    v = np.concatenate([[False], mask, [False]]).astype(np.int8); d = np.diff(v)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))       # [start, end) in mask positions

def run_unit(coins, ga, gb, masks, rt_spot, rt_perp, fund_mode="perp"):
    """coins: list of HCoin sharing G; [ga, gb) hour indices of the block; masks: {coin: bool array len gb-ga} (hedge on during hour);
    rt_spot / rt_perp: {coin: RT}. Returns dict(eq_unhedged, eq_hedged (hourly closes), segments [...]). Weight 1/len(coins) per coin at start."""
    n = gb - ga; w = 1.0 / len(coins); eq_u = np.zeros(n); overlay = np.zeros(n); segs = []
    for hc in coins:
        # spot buy-and-hold: first hour with a Coinbase open, liquidation cost at the last hour
        i0 = next((g for g in range(ga, gb) if not np.isnan(hc.so[g])), None)
        if i0 is None: eq_u += 1000.0 * w; continue
        cap = 1000.0 * w; units = cap / (hc.so[i0] * (1 + rt_spot[hc.coin] / 2))
        sc = hc.sc[ga:gb].copy(); sc[: i0 - ga] = np.nan
        last = np.copy(sc)
        for k in range(1, n):
            if np.isnan(last[k]): last[k] = last[k - 1]
        val = np.where(np.isnan(last), cap, units * last)
        val[-1] -= rt_spot[hc.coin] / 2 * units * (last[-1] if not np.isnan(last[-1]) else 0.0)
        eq_u += val
        # hedge overlay
        m = masks[hc.coin].copy(); m[: i0 - ga + 1] = False
        for s0, s1 in segments(m):
            gi = ga + s0
            while gi < ga + s1 and (np.isnan(hc.fo[gi]) or np.isnan(hc.so[gi])): gi += 1
            if gi >= ga + s1: continue
            ge = ga + s1
            while ge < gb and np.isnan(hc.fo[ge]): ge += 1
            if ge >= gb: ge = gb - 1
            F0 = hc.fo[gi]; notional = units * hc.so[gi]; q = notional / F0
            t_in, t_out = int(hc.G[gi]), int(hc.G[ge])
            a = np.searchsorted(hc.T, t_in, side="right"); b = np.searchsorted(hc.T, t_out, side="right")
            fund = 0.0; fund_path = np.zeros(ge - gi + 1)
            if fund_mode == "perp":
                for k in range(a, b):
                    gk = int((hc.T[k] - hc.G[0]) // H); mk = hc.fo[gk] if 0 <= gk < len(hc.G) and not np.isnan(hc.fo[gk]) else F0
                    v = hc.r[k] * q * mk; fund += v; fund_path[max(0, gk - gi):] += v
            F1 = hc.fo[ge]; cost = rt_perp[hc.coin] / 2 * (notional + q * F1)
            pnl = q * (F0 - F1) + fund - cost
            fc = hc.fo[gi:ge + 1].copy()
            for k in range(1, len(fc)):
                if np.isnan(fc[k]): fc[k] = fc[k - 1]
            path = q * (F0 - fc) + fund_path - rt_perp[hc.coin] / 2 * notional
            ov_seg = np.zeros(n); ov_seg[gi - ga: ge - ga + 1] = path; ov_seg[ge - ga + 1:] = pnl
            overlay += ov_seg
            mae = float(np.nanmax(q * (hc.fh[gi:ge + 1] - F0))) / notional if ge >= gi else 0.0
            segs.append(dict(coin=hc.coin, entry_ts=t_in, exit_ts=t_out, hours=ge - gi, notional=notional, F0=float(F0), F1=float(F1),
                             perp=q * (F0 - F1), funding=fund, cost=cost, net=pnl, ret=pnl / notional, max_adverse=mae))
    return dict(eq_unhedged=eq_u, eq_hedged=eq_u + overlay, segments=segs)

def mdd(eq):
    eq = np.asarray(eq, float); pk = np.maximum.accumulate(eq); return float(((eq - pk) / pk).min())

def random_masks(base_masks, ga, gb, rng, mode, elig_from=None):
    """controls: 'random' = same segment count and durations per coin, random non-overlapping placement (uniform over admissible starts,
    sequential rejection); 'shift' = circular shift of the mask by a uniform offset, excluding offsets within 30 days of zero."""
    out = {}
    for c, m in base_masks.items():
        n = len(m); lo = 0 if elig_from is None else max(0, elig_from.get(c, ga) - ga)
        if mode == "shift":
            L_ = n - lo; ms = MIN_SHIFT_H if L_ > 2 * MIN_SHIFT_H + 1 else 0      # offsets within +-30 days of zero are excluded
            k = int(rng.integers(ms, L_ - ms)) if L_ > 2 * ms and L_ > 1 else 0; mm = m.copy(); mm[lo:] = np.roll(m[lo:], k); out[c] = mm; continue
        durs = [e - s for s, e in segments(m)]; mm = np.zeros(n, bool)
        for dlen in sorted(durs, reverse=True):
            for _ in range(200):
                s = int(rng.integers(lo, max(lo + 1, n - dlen)))
                if not mm[max(0, s - 1): s + dlen + 1].any(): mm[s:s + dlen] = True; break
        out[c] = mm
    return out
