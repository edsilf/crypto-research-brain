"""What-if 1/5/10-year trailing-window re-simulation helper. PAPER/BACKTEST ONLY.
Imports the LOCKED lookback-2026 engine files unchanged (read-only), points them at this folder's data overlay
(locked ten-year Coinbase 1h + bars appended to the latest closed bar), and runs the locked rules over three
true trailing windows. No lookahead: every fill uses the OPEN of the scheduled bar; marks use closes of closed bars."""
import os, sys, json
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"; sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
LB = "<brain-root>/backtests/lookback-2026"
os.environ["LB_RUN_START"] = "2016-12-01"; os.environ["LB_DATA"] = os.path.join(BASE, "data")
sys.path[:0] = [LB, os.path.join(LB, "dca"), os.path.join(LB, "ten-year")]
from datetime import datetime, timedelta
import numpy as np
import lookback as L, engine as E, bh10
H = L.H; DEN = L.DEN; BANK = 1000.0
PXB = {s: L.load("1h", s).reset_index(drop=True) for s in ("BTC", "ETH", "SOL")}
END = int(PXB["BTC"].ts.max()) + H            # close of the latest available closed BTC bar (all three coins end on the same bar)
assert all(int(PXB[s].ts.max()) + H == END for s in PXB)
class _Rec(dict):
    """omap that records every lookup the locked DCA engine makes (one lookup per scheduled buy per coin) so fills can be exported."""
    log = None
    def get(self, k, default=None):
        v = dict.get(self, k, default)
        if _Rec.log is not None: _Rec.log.append((int(k), self.sym, v))
        return v
FILLS = []   # per-buy rows, written by the runners with tradeio-style CSV
PX = {}
for s, d in PXB.items():
    ph = d.placeholder.astype(bool).values; ts = d.ts.values.astype(np.int64)
    PX[s] = dict(ts=ts, o=d.o.values.astype(float), c=d.c.values.astype(float), omap=_Rec({int(t): float(o) for t, o, p in zip(ts, d.o, ph) if not p}), cmap={})
    PX[s]['omap'].sym = s
first_sol = int(PX["SOL"]["ts"][0]); _d = datetime.fromtimestamp(first_sol, DEN).date() + timedelta(days=1)
SOL_START = int(datetime(_d.year, _d.month, _d.day, tzinfo=DEN).timestamp())   # same convention as locked run_dca10.py
ASSETS = ("BTC", "ETH", "SOL", "basket", "basket_btceth")
SYMS = {"basket": ("BTC", "ETH", "SOL"), "basket_btceth": ("BTC", "ETH")}
ASTART = dict(BTC=L.den(2016, 12, 1), ETH=L.den(2016, 12, 1), SOL=SOL_START, basket=SOL_START, basket_btceth=L.den(2016, 12, 1))
NOW = datetime.fromtimestamp(END, DEN)
WINDOWS = {"1y": L.den(2025, 12, 6), "2.5y": L.den(2024, 6, 6), "5y": L.den(2021, 12, 6), "10y": L.den(2016, 12, 6)}
def syms(a): return SYMS.get(a, (a,))
def eff(asset, w, end=None):
    a = max(WINDOWS[w] if isinstance(w, str) else w, ASTART[asset]); e = END if end is None else end
    return (a, e) if a < e else None
def iso(t): return datetime.fromtimestamp(t, DEN).strftime("%Y-%m-%d %H:%M %Z")
def sim_dca(buys_fn, asset, w, row="pf", label=""):
    ab = eff(asset, w)
    if ab is None: return None
    E.ASSETS = syms(asset); bt = sorted(int(t) for t in buys_fn(*ab) if ab[0] <= int(t) < ab[1]); _Rec.log = []
    r = E._simulate_with_marks(PX, bt, "basket", ab[0], ab[1], row); lg, _Rec.log = _Rec.log, None
    if r is None: return None
    per = BANK / len(bt); share = 1.0 / len(syms(asset))
    for t, c, o in lg:
        if o is None: FILLS.append(dict(rule=label, asset=asset, window=w, scheduled_ts=t, scheduled_mst=iso(t), coin=c, filled=0)); continue
        rt = L.rt_frac(c, row); notional = per * share / (1 + rt / 2)
        FILLS.append(dict(rule=label, asset=asset, window=w, scheduled_ts=t, scheduled_mst=iso(t), coin=c, filled=1, open_price=o, notional_usd=notional, entry_fee_usd=notional * rt / 2, units=notional / o))
    r = dict(r); r.pop("daily", None); r["window"] = [iso(ab[0]), iso(ab[1])]; r["start_ts"], r["end_ts"] = ab; r["start_value"] = BANK
    r["end_value"] = r["equity_end"]; return r
def sim_bh(asset, w, row="pf"):
    ab = eff(asset, w)
    if ab is None: return None
    r = bh10.book(list(syms(asset)), ab[0], ab[1], row)
    if r is None: return None
    r = {k: v for k, v in r.items() if k != "daily"}; r["window"] = [iso(ab[0]), iso(ab[1])]; r["start_ts"], r["end_ts"] = ab; r["end_value"] = r["equity_end"]; return r

def dump_fills(path):
    import csv
    cols = ["rule", "asset", "window", "scheduled_ts", "scheduled_mst", "coin", "filled", "open_price", "notional_usd", "entry_fee_usd", "units"]
    with open(path, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols); wr.writeheader(); wr.writerows(FILLS)
    print("wrote", path, len(FILLS), "buy rows")
