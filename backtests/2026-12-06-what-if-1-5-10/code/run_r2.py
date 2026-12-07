"""What-if 1/5/10: round-2 variants W-4h/1d/1w (M-0019/20/21), F-4h/1d/1w (M-0035/36/37), P-4h/1d (M-0040/41).
Locked round-2 modules imported unchanged from backtests/round2-2026-12/code (read-only); data = this folder's overlay (same values as the
round-2 ten-year snapshot on every overlapping bar, verified by bar-by-bar compare), END_EXCL = latest closed 1h bar close. Fresh $1,000 book at each
window start, cost row 'pf' (Kraken-primary). Universe = the 27-coin round-2 universe (same as the locked runs).
Usage: python run_r2.py validate | run"""
import os, sys, json, time
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"; sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
R2 = "<brain-root>/backtests/round2-2026-12"
sys.path.insert(0, HERE)
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
DEN = ZoneInfo("America/Denver")
def den(y, m, d): return int(datetime(y, m, d, tzinfo=DEN).timestamp())
class W:   # same windows / end as whatif_lib.py (not imported: its 'engine' name would shadow round-2's engine)
    WINDOWS = {"1y": den(2025, 12, 6), "2.5y": den(2024, 6, 6), "5y": den(2021, 12, 6), "10y": den(2016, 12, 6)}
    @staticmethod
    def iso(t): return datetime.fromtimestamp(t, DEN).strftime("%Y-%m-%d %H:%M %Z")
END = int(pd.read_parquet(f"{BASE}/data/1h/BTC.parquet").ts.max()) + 3600
if sys.argv[1] == "validate":
    os.environ["ROUND2_SNAP"] = f"{R2}/data-snapshot-10y"; os.environ["ROUND2_END_EXCL"] = "1796367600"
else:
    os.environ["ROUND2_SNAP"] = f"{BASE}/data"; os.environ["ROUND2_END_EXCL"] = str(END)
sys.path.insert(0, f"{R2}/code")
import numpy as np, pandas as pd
import round2_v4   # locked Amendment-4 overrides (window, SPLIT, f_setups segments); must be first
import common_v2 as C, engine as E, pipeline as PP
from multiprocessing import Pool
NAMES = ["W-4h", "W-1d", "W-1w", "F-4h", "F-1d", "F-1w", "P-4h", "P-1d"]
METHOD = {"W-4h": "M-0019", "W-1d": "M-0020", "W-1w": "M-0021", "F-4h": "M-0035", "F-1d": "M-0036", "F-1w": "M-0037", "P-4h": "M-0040", "P-1d": "M-0041"}
COST = E.CostModel.from_csv(f"{R2}/data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv")
_M = {}
_LAST = {}
import tradeio
tradeio.install(E)
def mkt():
    if "m" not in _M: _M["m"] = E.Market.from_snapshot()
    return _M["m"]
def go(name, t0, t1):
    m = mkt(); sigs = PP.signals_for(m, name); R = E.run_book(m, sigs, t0, t1, "pf", COST)
    tr = R.trades_df(); sc = R.scored() if len(tr) else tr; _LAST['tr'] = tr; _LAST['R'] = R
    return R, tr, sc
def job(x):
    n_, w_, o_ = job0(x); o_['_trades'] = tradeio.rows(_LAST['tr'], _LAST['R']); return n_, w_, o_
def job0(x):
    name, w, t0, t1 = x; t = time.time(); R, tr, sc = go(name, t0, t1)
    n = int(len(sc)); wins = int((sc.net > 0).sum()) if n else 0
    return name, w, dict(trades=n, wins=wins, win_rate=(wins / n if n else None), net_closed_usd=(float(sc.net.sum()) if n else 0.0), final_equity=R.final_equity,
                         open_at_end=len(R.open_at_end), window=[W.iso(t0), W.iso(t1)], start_ts=t0, end_ts=t1, runtime_s=round(time.time() - t, 1),
                         first_fill_mst=(W.iso(int(tr.fill_t.min())) if len(tr) else None), skips=R.skips)
if __name__ == "__main__":
    if sys.argv[1] == "validate":
        r = json.load(open(f"{R2}/results-train.json")); t0, t1 = E.block_bounds("train")
        for nm in ("W-1d", "F-1d", "P-1d"):
            n, w, o = job((nm, "blockA", t0, t1)); lk = r["variants"][nm]["rows"]["pf"]
            print(nm, "mine n", o["trades"], "win", o["win_rate"], "| locked n", lk["n"], "win", lk["win"], "| final equity", o["final_equity"])
    else:
        jobs = [(n, w, W.WINDOWS[w], END) for n in NAMES for w in W.WINDOWS]; out = {}
        with Pool(4) as p:
            for n, w, o in p.imap_unordered(job, jobs): out.setdefault(n, {})[w] = o; print(n, w, o["trades"], round(o["final_equity"], 2), o["runtime_s"], flush=True)
        tradeio.dump(f"{BASE}/outputs/trades-r2.csv", out)
        json.dump(dict(end=W.iso(END), cost_row="pf", variants={n: dict(method=METHOD[n], windows=out[n]) for n in out}), open(f"{BASE}/outputs/r2.json", "w"), indent=1, default=str)
