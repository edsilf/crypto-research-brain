"""GROSS-SIX adapter for the lookback engine (S1, S2, V3 and their -SP twins) and the lookback DCA / buy-and-hold engines used by the controls
(PREREG sections 4, 5, 7). lookback.py, fetch_data.py, dca/engine.py, ten-year/bh10.py and ops/gap_intervals.py are imported IN PLACE, read-only,
after a sha256 check; no file there is edited and no bytecode is written. The only run-time change is a wrapper around lookback.rt_frac that adds
the BUS_TT row ("bus_tt" = 2 x Binance.US base taker + measured Kraken RT); every other row is passed to the original function unchanged."""
import os, sys, importlib.util
import gs_common as GC
L = None; DE = None; BH = None; BUS_TAKER = None; _ORIG_RT = None

def setup(data_dir=None, check=True, bus_taker=None):
    """import the lookback stack once. data_dir: price folder with 1h/ and 1d/ parquet (default: the round-2 snapshot)."""
    global L, DE, BH, BUS_TAKER, _ORIG_RT
    BUS_TAKER = bus_taker
    if L is not None: return L
    if check: GC.verify_inplace()
    os.environ["LB_DATA"] = str(data_dir or GC.SNAP); os.environ["LB_RUN_START"] = "2017-01-01"
    if str(GC.LB_DIR) not in sys.path: sys.path.insert(0, str(GC.LB_DIR))
    import lookback as _L
    L = _L; _ORIG_RT = L.rt_frac
    def rt_frac(sym, row):
        if row == "bus_tt":
            if BUS_TAKER is None: raise ValueError("BUS_TT not measured")
            m = L.COSTS.get(sym)
            return 2 * BUS_TAKER + (m["meas_rt_bps"] / 1e4 if m else 0.0)
        return _ORIG_RT(sym, row)
    L.rt_frac = rt_frac
    def _load(name, path):
        spec = importlib.util.spec_from_file_location(name, str(path)); mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod; spec.loader.exec_module(mod); return mod
    DE = _load("lb_dca_engine", GC.LB_DIR / "dca" / "engine.py")
    BH = _load("bh10", GC.LB_DIR / "ten-year" / "bh10.py")
    return L

def set_bus(t):
    global BUS_TAKER
    BUS_TAKER = t

def thin_s1(d1, spacing_h):
    """SP2 on the S1 signal dicts {fill_ts: (side, atr)}: per coin, a signal is kept only if >= spacing after the previous kept one (any side)."""
    out = {}
    for sym, x in d1.items():
        items = sorted(x["sig"].items())
        kept = GC.thin_sp2(items, lambda it, s=sym: s, lambda it: int(it[0]), lambda it: spacing_h * GC.H / 2.0)
        y = dict(x); y["sig"] = dict(kept); out[sym] = y
    return out

def trades_from_closed(closed, book, row, block):
    rows = []
    for t in closed:
        rows.append(dict(book=book, row=row, block=block, coin=t["sym"], side=t["side"], entry_t=int(t["entry_ts"]), exit_t=int(t["exit_ts"]),
                         entry_px=float(t["entry"]), exit_px=float(t["exit"]), notional=float(t["notional"]), eq_entry=float(t["eq_entry"]),
                         gross_usd=float(t["gross_usd"]), cost_usd=float(t["cost_usd"]), net_usd=float(t["net_usd"]), reason=t["reason"],
                         scored=not bool(t["gap_overlap"])))
    return rows

class LBData:
    def __init__(s): s.d1 = None; s.d2 = None
    def s1(s):
        if s.d1 is None: s.d1 = L.s1_signals()
        return s.d1
    def s2(s):
        if s.d2 is None: s.d2 = L.s2_data()
        return s.d2

def run(book, row, block, a, b, data):
    """one fresh $1,000 book. Returns dict(trades=list of schema rows, points=[(t, equity)], open_at_end, skips, extra)."""
    s = book[:-3] if book.endswith("-SP") else book; sp = book.endswith("-SP"); r = GC.ROW_LB[row]
    if s in ("S1", "V3"):
        opt = {} if s == "S1" else dict(target_atr=6.0, max_hold_h=96)
        d1 = data.s1(); d1 = thin_s1(d1, GC.SP_SPACING_H[s]) if sp else d1
        bk, daily, marks = L.run_s1(d1, a, b, r, ("long", "short"), opt); extra = dict(n_signals=sum(1 for x in d1.values() for t in x["sig"] if a <= t < b))
    elif s == "S2":
        bk, daily, marks, weeks = L.run_s2(data.s2(), a, b, r, True, dict(biweekly=True) if sp else {})
        extra = dict(rank_dates=len(weeks), rank_dates_without_ranking=sum(1 for w in weeks if not w["picks"]))
    else: raise ValueError(book)
    return dict(trades=trades_from_closed(bk.closed, book, row, block), points=[(a, GC.BANK)] + [(t, e) for t, e in daily], open_at_end=len(bk.open),
                skips=dict(bk.skips), extra=extra)
