"""Step 1 (winter-2 context): buy instants for W2-A-DCA-PHASE (M-0009) and W2-B-FIBGAP-g (M-0010) using the LOCKED winter-2 modules unchanged
(w2_dca.eligible_cm / fill / fib_instants, w2_signals.phase_turn / phase_day), on this folder's data overlay. Writes outputs/w2_schedules.json.
Month range 2016-12 .. 2026-12 (all months; the window filter is applied in step 2). Validation: python w2_schedules.py validate."""
import os, sys, json, calendar
sys.dont_write_bytecode = True
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["PHI_SNAP"] = f"{BASE}/data"; os.environ["ROUND2_SNAP"] = f"{BASE}/data"
import pandas as pd
END = int(pd.read_parquet(f"{BASE}/data/1h/BTC.parquet").ts.max()) + 3600
os.environ["ROUND2_END_EXCL"] = str(END)
sys.path.insert(0, "<brain-root>/backtests/2026-12-05-winter-2/code")
import wc_common as WCC
import w2_signals as G, w2_dca as DD
import numpy as np
E = WCC.E; DAY = 86400
mkt = E.Market.from_snapshot()
COINS = ("BTC", "ETH", "SOL")
def months_all():
    y, m = 2016, 12
    while (y, m) <= (2026, 12):
        yield y, m, calendar.timegm((y, m, 1, 0, 0, 0)); m += 1
        if m == 13: y, m = y + 1, 1
out = {"end": END, "phase": {}, "fib": {g: {} for g in (13, 21, 34, 55)}, "ineligible_months": {}}
for coin in COINS:
    df, cond = G.phase_turn(mkt, coin); ph = []; fb = {g: [] for g in out["fib"]}; inel = 0
    for (y, m, mt) in months_all():
        if not DD.eligible_cm(mkt, coin, mt): inel += 1; continue
        nd = DD.month_len(y, m)
        d, q = G.phase_day(df, cond, mt); inst = mt + (d - 1) * DAY
        f = DD.fill(mkt, coin, inst)
        ph.append(dict(month_ts=mt, day=d, qualified=bool(q), instant=inst, fill_t=(None if f is None else f[0]), fill_px=(None if f is None else f[1])))
        for g in out["fib"]:
            for t in DD.fib_instants(g):
                t = int(t)
                if mt <= t < mt + nd * DAY:
                    f = DD.fill(mkt, coin, t); fb[g].append(dict(month_ts=mt, instant=t, fill_t=(None if f is None else f[0]), fill_px=(None if f is None else f[1])))
    out["phase"][coin] = ph; out["ineligible_months"][coin] = inel
    for g in fb: out["fib"][g][coin] = fb[g]
if len(sys.argv) > 1 and sys.argv[1] == "validate":
    pr = pd.read_csv("<brain-root>/backtests/2026-12-05-winter-2/results/W2-A-DCA-PHASE/pairs-train.csv"); pr = pr[pr.coin.isin(COINS)]
    bad = 0; n = 0
    for r in pr.itertuples():
        mine = [x for x in out["phase"][r.coin] if x["month_ts"] == r.mt]
        n += 1
        if not mine or mine[0]["day"] - 1 != r.day or (mine[0]["fill_t"] != r.t_x): bad += 1
    print("pairs-train rows", n, "mismatching", bad)
    pf = pd.read_csv("<brain-root>/backtests/2026-12-05-winter-2/results/W2-B-FIBGAP-21/pairs-train.csv"); pf = pf[pf.coin.isin(COINS)]; bad = 0
    for r in pf.itertuples():
        if not any(x["fill_t"] == r.t_x for x in out["fib"][21][r.coin]): bad += 1
    print("fibgap-21 pairs-train rows", len(pf), "buys not in my schedule", bad)
else:
    json.dump(out, open(f"{BASE}/outputs/w2_schedules.json", "w")); print("wrote", {c: len(out["phase"][c]) for c in COINS}, out["ineligible_months"])
