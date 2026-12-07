"""What-if 1/5/10: PULSE-SET variants VS (volume spike while price holds, M-0043), QL (quiet then loud, M-0044), DV (volume divergence, M-0045), 4h and 1d. TK (taker imbalance) not measured.
Locked pulse-set module pulse_engine.signals and the locked round-2 engine (run_book), unchanged; data = this folder's overlay; Kraken-primary 'pf' costs.
Usage: python run_w2_trading.py validate | run"""
import os, sys, json, time
sys.dont_write_bytecode = True
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
DEN = ZoneInfo("America/Denver")
def den(y, m, d): return int(datetime(y, m, d, tzinfo=DEN).timestamp())
def iso(t): return datetime.fromtimestamp(t, DEN).strftime("%Y-%m-%d %H:%M %Z")
WINDOWS = {"1y": den(2025, 12, 6), "2.5y": den(2024, 6, 6), "5y": den(2021, 12, 6), "10y": den(2016, 12, 6)}
END = int(pd.read_parquet(f"{BASE}/data/1h/BTC.parquet").ts.max()) + 3600
VAL = len(sys.argv) > 1 and sys.argv[1] == "validate"
SNAP = "<brain-root>/backtests/round2-2026-12/data-snapshot-10y"
os.environ["PHI_SNAP"] = os.environ["ROUND2_SNAP"] = SNAP if VAL else f"{BASE}/data"
os.environ["ROUND2_END_EXCL"] = "1796367600" if VAL else str(END)
sys.path.insert(0, "<brain-root>/backtests/2026-12-04-pulse-set/code")
import pulse_engine as PE
E = PE.E
from multiprocessing import Pool
NAMES = ["VS-4h", "VS-1d", "QL-4h", "QL-1d", "DV-4h", "DV-1d"]
METHOD = {n: {"VS": "M-0043", "QL": "M-0044", "DV": "M-0045"}[n[:2]] for n in NAMES}
COST = PE.PulseCost.from_csv(SNAP + '/aux/kraken_touch_spread_2026-12-03.csv')
_M = {}
_LAST = {}
import tradeio
tradeio.install(E)
def go(name, t0, t1):
    if "m" not in _M: _M["m"] = E.Market.from_snapshot()
    m = _M["m"]; sigs = PE.signals(m, name); R = E.run_book(m, sigs, t0, t1, "pf", COST)
    tr = R.trades_df(); _LAST['tr'] = tr; _LAST['R'] = R; sc = R.scored() if len(tr) else tr; n = int(len(sc)); wins = int((sc.net > 0).sum()) if n else 0
    return dict(trades=n, wins=wins, win_rate=(wins / n if n else None), final_equity=R.final_equity, open_at_end=len(R.open_at_end), window=[iso(t0), iso(t1)],
                start_ts=t0, end_ts=t1, first_fill_mst=(iso(int(tr.fill_t.min())) if len(tr) else None), n_signals_all=len(sigs))
def job(x):
    name, w, t0, t1 = x; t = time.time(); o = go(name, t0, t1); o["runtime_s"] = round(time.time() - t, 1); o['_trades'] = tradeio.rows(_LAST['tr'], _LAST['R']); return name, w, o
if __name__ == "__main__":
    if VAL:
        r = json.load(open("<brain-root>/backtests/2026-12-04-pulse-set/results-train.json")); t0, t1 = E.block_bounds("train")
        for nm in NAMES:
            _, _, o = job((nm, "blockA", t0, t1)); lk = r["variants"][nm]["rows"]["pf"]
            print(nm, "mine n", o["trades"], "win", o["win_rate"], "| locked n", lk["n"], "win", lk.get("win"), "| final", o["final_equity"], o["runtime_s"], flush=True)
    else:
        jobs = [(n, w, WINDOWS[w], END) for n in NAMES for w in WINDOWS]; out = {}
        with Pool(3) as p:
            for n, w, o in p.imap_unordered(job, jobs): out.setdefault(n, {})[w] = o; print(n, w, o["trades"], round(o["final_equity"], 2), o["runtime_s"], flush=True)
        tradeio.dump(f"{BASE}/outputs/trades-pulse.csv", out)
        json.dump(dict(end=iso(END), cost_row="pf", variants={n: dict(method=METHOD[n], windows=out[n]) for n in out}), open(f"{BASE}/outputs/pulse_trading.json", "w"), indent=1, default=str)
