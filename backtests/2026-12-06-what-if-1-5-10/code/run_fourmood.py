"""What-if 1/5/10: four-mood FM members (M-0082): FM-FULL, FM-CALM, FM-RANGE, FM-NERV on BTC, ETH, SOL and BASKET (BTC+ETH+SOL).
Locked four-mood CODE LOCK v3 modules (fm_engine, fm_params BASE, fm_regime, fm_pipeline.run_fm) imported unchanged; data = this folder's overlay;
cost row KRK_PF (Kraken fees + measured Kraken spread proxy), the study's primary row. Fresh $1,000 book at each window start.
Usage: python run_fourmood.py validate | run"""
import os, sys, json, time
sys.dont_write_bytecode = True
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FM = "<brain-root>/backtests/2026-12-04-four-mood"
sys.path.insert(0, f"{FM}/code")
import numpy as np, pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
DEN = ZoneInfo("America/Denver")
def den(y, m, d): return int(datetime(y, m, d, tzinfo=DEN).timestamp())
def iso(t): return datetime.fromtimestamp(t, DEN).strftime("%Y-%m-%d %H:%M %Z")
VAL = len(sys.argv) > 1 and sys.argv[1] == "validate"
END = int(pd.read_parquet(f"{BASE}/data/1h/BTC.parquet").ts.max()) + 3600
import fm_params as PR
if not VAL: PR.END_EXCL = END
import fm_pipeline as FP
SNAP = f"{FM}/data-snapshot" if VAL else f"{BASE}/data"
WINDOWS = {"1y": den(2025, 12, 6), "2.5y": den(2024, 6, 6), "5y": den(2021, 12, 6), "10y": den(2016, 12, 6)}
native = {}
for nm in ("BTC", "ETH", "SOL"):
    d = pd.read_parquet(f"{SNAP}/1h/{nm}.parquet").sort_values("ts")
    native[nm] = (d.ts.values.astype(np.int64), d.o.values, d.h.values, d.l.values, d.c.values, d.v.values, d.placeholder.values.astype(bool))
G = np.arange(min(v[0][0] for v in native.values()), PR.END_EXCL, PR.H, dtype=np.int64)
ROW = "KRK_PF"
import tradeio
def run(variant, unit, a, b):
    cs = FP.build_coins(native, PR.UNITS[unit], dict(PR.BASE), G)
    r = FP.run_fm(cs, dict(PR.BASE), ROW, a, b, variant, unit)
    tr = r["trades"]; n = len(tr); wins = sum(1 for t in tr if t["net"] > 0)
    eq_end = float(r["daily"][-1][1]) if len(r["daily"]) else 1000.0
    return dict(trades=n, wins=wins, win_rate=(wins / n if n else None), total_net_usd=float(sum(t["net"] for t in tr)), final_equity=eq_end,
                open_at_end=len(r["censored"]), _trades=tr, window=[iso(a), iso(b)], start_ts=a, end_ts=b,
                first_entry_mst=(iso(min(int(t["entry_ts"]) for t in tr)) if n else None))
if __name__ == "__main__":
    if VAL:
        a, b = PR.WINDOW_START, PR.SPLIT; o = run("FM-CALM", "BASKET", a, b); print("FM-CALM|BASKET train mine n", o["trades"], "net", o["total_net_usd"], "| locked n=246 net -455.74551702480807", o["final_equity"])
    else:
        out = {}
        for v in ("FM-FULL", "FM-CALM", "FM-RANGE", "FM-NERV"):
            for u in ("BTC", "ETH", "SOL", "BASKET"):
                t = time.time()
                for w, a in WINDOWS.items():
                    out.setdefault(f"{v}|{u}", {})[w] = run(v, u, a, END)
                print(v, u, {w: (out[f"{v}|{u}"][w]["trades"], round(out[f"{v}|{u}"][w]["final_equity"], 2)) for w in WINDOWS}, round(time.time() - t, 1), flush=True)
        tradeio.dump(f"{BASE}/outputs/trades-fourmood.csv", out)
        json.dump(dict(end=iso(END), cost_row=ROW, members=out), open(f"{BASE}/outputs/fourmood.json", "w"), indent=1, default=str)
