"""Funding / borrow carry for short legs (all three studies). Reads raw funding files in data/funding/ (MANIFEST-verified by the driver).
Conventions (PREREG common sec C3):
- A position pays/receives the funding settlement at time T iff entry_ts < T <= t_now (opened before T and still open at T).
- Perp funding: rate r_T > 0 -> longs pay shorts. Carry COST in USD for a short of qty q = -r_T * q * mark_T (negative = received); for a
  perp long (FUNDING-CARRY never uses one) = +r_T * q * mark_T. Spot longs carry nothing.
- Margin short (Kraken spot margin): opening fee o * q * entry_px once; rollover o_r * q * mark at entry_ts + 4h*k (k >= 1) while open.
- mark_T: the price series passed in (Coinbase 1h open for SHORT-ALLOWED; OKX swap 1h open for FUNDING-CARRY / HEDGE); if no bar at T, the last
  open at or before T.
No outcome statistic is computed here."""
import csv, json, math
from bisect import bisect_right, bisect_left
import numpy as np
import sf_params as P
FDIR = P.SET_DIR / "data" / "funding"

def _num(x):
    try:
        v = float(x); return v if v == v else None
    except (TypeError, ValueError): return None

def load_okx(coin):
    """merged OKX realized funding: monthly archive rows, then the recent-API rows after the archive's last settlement. -> (T sec int64, rate float)"""
    rows = {}
    p = FDIR / "okx" / f"{coin}.csv"
    if p.exists():
        for r in csv.DictReader(open(p)):
            v = _num(r["funding_rate"])
            if v is not None: rows[int(r["funding_time_ms"]) // 1000] = v      # non-numeric archive rows (e.g. 'None' at the MATIC->POL switch) = missing
    last = max(rows) if rows else 0
    q = FDIR / "okx" / f"{coin}.recent.csv"
    if q.exists():
        for r in csv.DictReader(open(q)):
            T = int(r["funding_time_ms"]) // 1000
            v = _num(r["realized_rate"])
            if T > last and v is not None: rows[T] = v
    T = np.array(sorted(rows), dtype=np.int64); return T, np.array([rows[t] for t in T], float)

def load_hl(coin):
    rows = {}
    p = FDIR / "hyperliquid" / f"{coin}.csv"
    if p.exists():
        for r in csv.DictReader(open(p)): rows[int(r["time_ms"]) // 1000 // 3600 * 3600] = float(r["funding_rate"])
    T = np.array(sorted(rows), dtype=np.int64); return T, np.array([rows[t] for t in T], float)

def load_kraken(coin):
    p = FDIR / "kraken" / f"{coin}.json"
    if not p.exists(): return np.array([], np.int64), np.array([], float)
    from datetime import datetime
    d = json.loads(p.read_text()); rows = {}
    for r in d.get("rates", []):
        T = int(datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).timestamp()); rows[T] = float(r["relativeFundingRate"])
    T = np.array(sorted(rows), dtype=np.int64); return T, np.array([rows[t] for t in T], float)

LOADERS = {"okx": load_okx, "hl": load_hl, "kraken": load_kraken}

class Funding:
    """per-coin funding series for one source; coverage rule for SHORT_OK."""
    MAX_GAP = 24 * P.H
    def __init__(s, source, coins, loader=None):
        s.source = source; s.T = {}; s.r = {}; s.cum = {}
        for c in coins:
            T, r = (loader or LOADERS[source])(c)
            s.T[c] = T; s.r[c] = r
    def covered(s, coin, t):
        """True if the coin has a settlement record within the last MAX_GAP before t, its first record is <= t - 1 day, and the
        series has no gap > MAX_GAP in [t - 1 day, t] (a short may only open on measured carry)."""
        T = s.T.get(coin)
        if T is None or len(T) == 0 or t < T[0] + P.D: return False
        i = bisect_right(T, t) - 1
        if i < 0 or t - T[i] > s.MAX_GAP: return False
        j = bisect_left(T, t - P.D)
        if j > 0: j -= 1
        seg = T[j:i + 1]
        return len(seg) < 2 or int(np.diff(seg).max()) <= s.MAX_GAP
    def events(s, coin, t0, t1):
        """settlements with t0 < T <= t1 -> (T array, rate array)"""
        T = s.T.get(coin)
        if T is None or len(T) == 0: return T, None
        a = bisect_right(T, t0); b = bisect_right(T, t1)
        return T[a:b], s.r[coin][a:b]

class Marks:
    """price lookup: last 1h open at or before T (dict coin -> (ts int64 sorted, open float))"""
    def __init__(s, series): s.s = series
    def at(s, coin, T, fallback):
        ts, o = s.s.get(coin, (None, None))
        if ts is None or len(ts) == 0: return fallback
        i = int(np.searchsorted(ts, T, side="right")) - 1
        return float(o[i]) if i >= 0 else fallback

def due(state, coin, side, qty, entry_ts, entry_px, t, mode, F=None, marks=None):
    """USD carry cost due for one position from state['carry_upto'] (default entry_ts) up to t; updates state. side +1 / -1.
    mode: 'none' | 'perp' (F = Funding) | 'margin_gate' | 'margin_lo'. Longs: 0 for every mode except FUNDING-CARRY's explicit perp-long (not used)."""
    upto = state.get("carry_upto", entry_ts)
    if t <= upto: return 0.0
    state["carry_upto"] = t
    if side > 0 or mode == "none": return 0.0
    if mode == "perp":
        T, r = F.events(coin, max(upto, entry_ts), t)
        if T is None or len(T) == 0: return 0.0
        c = 0.0
        for Ti, ri in zip(T, r): c += -ri * qty * marks.at(coin, int(Ti), entry_px)
        state["n_settle"] = state.get("n_settle", 0) + len(T)
        return c
    if mode in ("margin_gate", "margin_lo"):
        rate = (P.MARGIN_GATE.get(coin, P.MARGIN_GATE_DEFAULT) if mode == "margin_gate" else P.MARGIN_LO.get(coin, P.MARGIN_LO_DEFAULT))
        c = 0.0
        if not state.get("m_open"):
            state["m_open"] = True; c += rate * qty * entry_px
        k0 = int(max(upto, entry_ts) - entry_ts) // P.ROLL_S + 1; k1 = int(t - entry_ts) // P.ROLL_S
        for k in range(k0, k1 + 1):
            Tk = entry_ts + k * P.ROLL_S; c += rate * qty * marks.at(coin, Tk, entry_px)
        state["n_roll"] = state.get("n_roll", 0) + max(0, k1 - k0 + 1)
        return c
    raise ValueError(mode)

# ---- adapters for the three engines (each engine stores positions differently) ----
def carry_lb(mode, F=None, marks=None):
    def f(p, t):
        return due(p, p["sym"], 1 if p["side"] == "long" else -1, p["size"], p["entry_ts"], p["entry"], t, mode, F, marks)
    return f
def carry_r2(mode, F=None, marks=None):
    def f(p, t):
        return due(p, p["coin"], p["side"], p["qty"], p["fill_t"], p["entry"], t, mode, F, marks)
    return f
def carry_fm(mode, G, F=None, marks=None):
    def f(p, coin, t):
        return due(p, coin, 1 if p["units"] > 0 else -1, abs(p["units"]), int(G[p["g"]]), p["E"], t, mode, F, marks)
    return f
def short_ok_from(F):
    return (lambda coin, t: F.covered(coin, t)) if F is not None else None
