"""GROSS-SIX adapter for FM-CALM on BASKET (and FM-CALM-SP) using byte-identical copies of the four-mood CODE LOCK v3 engine
(fm_engine / fm_params / fm_regime / fm_pipeline / fm_stats / r2_stats_copy / killswitch). Team-limits parameters fm_params.BASE.
SP2 is applied through the engine's own intent_override input (CALM intent bars thinned per coin); nothing in the engine changes."""
import numpy as np, pandas as pd
import gs_common as GC
import fm_params as PR, fm_pipeline as FP
UNIT = "BASKET"; VARIANT = "FM-CALM"; S2_NAMES = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE",
                                                  "NEAR","FIL","ETC","APT","HBAR","SHIB","SUI","BONK","WIF","TRUMP","PEPE"]

def load_native(snap=None, names=None):
    """same loader as four-mood run_fourmood.load_ctx (grid start = earliest first bar of the 27 coins)."""
    snap = snap or GC.FM_SNAP; native = {}
    for nm in (names or S2_NAMES):
        p = snap / "1h" / f"{nm}.parquet"
        if not p.exists(): continue
        d = pd.read_parquet(p).sort_values("ts")
        native[nm] = (d.ts.values.astype(np.int64), d.o.values, d.h.values, d.l.values, d.c.values, d.v.values, d.placeholder.values.astype(bool))
    g0 = min(v[0][0] for v in native.values()); G = np.arange(g0, PR.END_EXCL, PR.H, dtype=np.int64)
    return native, G

def coins(native, G):
    return FP.build_coins(native, PR.UNITS[UNIT], dict(PR.BASE), G)

def thin_intents(cs, spacing_bars):
    """SP2: per coin keep a CALM intent bar s only if s >= previous kept CALM bar + spacing; every other bar 0 (FM-CALM uses CALM only)."""
    out = {}
    for c in cs:
        ib = c.intent_base; new = np.zeros_like(ib); last = None
        for s in np.flatnonzero(ib == 1):
            if last is None or s >= last + spacing_bars: new[s] = 1; last = s
        out[c.name] = new
    return out

def run(book, row, block, a, b, cs, sp_cache):
    if GC.ROW_FM[row] == "BUS_TT" and not row_bus_ok(): raise ValueError("BUS_TT not measured for FM (fee file != 0.02%)")
    ov = None
    if book.endswith("-SP"):
        if "ov" not in sp_cache: sp_cache["ov"] = thin_intents(cs, GC.SP_SPACING_H["FM-CALM"])
        ov = sp_cache["ov"]
    r = FP.run_fm(cs, dict(PR.BASE), GC.ROW_FM[row], a, b, VARIANT, UNIT, intent_override=ov)
    rows = [dict(book=book, row=row, block=block, coin=t["coin"], side="long", entry_t=int(t["entry_ts"]), exit_t=int(t["exit_ts"]), entry_px=float(t["E"]),
                 exit_px=float(t["X"]), notional=float(t["notional"]), eq_entry=float(t["eq_entry"]), gross_usd=float(t["gross"]), cost_usd=float(t["cost"]),
                 net_usd=float(t["net"]), reason=t["reason"], scored=True) for t in r["trades"]]
    nsig = sum(int(((ov[c.name] if ov else (c.intent_base == 1)).astype(bool)[max(0, (a - c.G[0]) // GC.H):max(0, (b - c.G[0]) // GC.H)]).sum()) for c in cs)
    return dict(trades=rows, points=[(int(t), float(e)) for t, e in r["daily"]], open_at_end=len(r["censored"]), skips=dict(r["skips"]),
                extra=dict(n_signal_bars=nsig, killswitch_events=len(r["events"])))

BUS_OK = {"v": None}
def set_bus(taker): BUS_OK["v"] = (taker is not None and abs(2 * taker - 0.0004) < 1e-12)
def row_bus_ok(): return bool(BUS_OK["v"])
