"""What-if 1/5/10: M-0011..M-0018 (locked S1 / S2 rules and variant options from lookback-2026/ten-year/run10.py STRATS, unchanged).
Fresh $1,000 book at each trailing-window start, cost row 'pf'. End value = last daily mark MINUS the exit-side fee still owed on positions open at the end.
Usage: python run_active.py validate | run"""
import sys, json, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import whatif_lib as W
L = W.L
from multiprocessing import Pool
STRATS = {  # copied verbatim from the locked run10.py
 "S1_combined": ("M-0011", dict(strat="s1", sides=("long", "short"), opt={})),
 "S2_J1K1_stop2ATR": ("M-0012", dict(strat="s2", sides=("long",), opt={})),
 "V1_S1_short_only": ("M-0013", dict(strat="s1", sides=("short",), opt={})),
 "V2_S1_min_move_3x": ("M-0014", dict(strat="s1", sides=("long", "short"), opt=dict(min_move_mult=3.0))),
 "V3_S1_wide_slow": ("M-0015", dict(strat="s1", sides=("long", "short"), opt=dict(target_atr=6.0, max_hold_h=96))),
 "V4_S1_fee_cap_0.1pct": ("M-0016", dict(strat="s1", sides=("long", "short"), opt=dict(fee_cap_eq=0.001))),
 "V5_S2_biweekly": ("M-0017", dict(strat="s2", sides=("long",), opt=dict(biweekly=True))),
 "V6_S1_short_only_min_move_3x": ("M-0018", dict(strat="s1", sides=("short",), opt=dict(min_move_mult=3.0))),
}
_D = {}
import tradeio
def data():
    if not _D: _D["d1"] = L.s1_signals(); _D["d2"] = L.s2_data()
    return _D
def run(name, a, b):
    v = STRATS[name][1]; D = data()
    if v["strat"] == "s1": bk, daily, marks = L.run_s1(D["d1"], a, b, "pf", v["sides"], v["opt"])
    else: bk, daily, marks, _ = L.run_s2(D["d2"], a, b, "pf", True, v["opt"])
    s = L.stats(bk.closed, daily, L.BANK, a, b)
    owed = 0.0
    for p in bk.open:   # exit-side fee on positions still open at the end (half of round trip on exit notional)
        owed += p["size"] * marks[p["sym"]] * p["rt"] / 2
    allp = bk.closed + bk.open; s["first_entry_mst"] = (W.iso(min(x["entry_ts"] for x in allp)) if allp else None)
    s["_trades"] = [dict(t) for t in bk.closed] + [dict(t, still_open_at_end=True) for t in bk.open]; s["open_at_end"] = len(bk.open); s["exit_fee_owed_on_open_usd"] = round(owed, 6)
    last = daily[-1][1]
    s["end_value_marked"] = round(last, 6); s["end_value"] = round(last - owed, 6)
    return s
def job(x):
    name, w = x; t = time.time()
    a = W.WINDOWS[w]; b = W.END
    r = run(name, a, b); r.update(window=[W.iso(a), W.iso(b)], start_ts=a, end_ts=b, runtime_s=round(time.time() - t, 1)); return name, w, r
if __name__ == "__main__":
    if sys.argv[1] == "validate":     # reproduce locked fresh_1000 'y2022_2027' pf (2022-01-01 .. 2026-12-04 00:00 MST) for V5 and S1
        a, b = L.den(2022, 1, 1), L.den(2026, 12, 4)
        R = json.load(open(f"{W.LB}/ten-year/results.json"))
        for n in ("V5_S2_biweekly", "S1_combined"):
            r = run(n, a, b); lk = R["strategies"][n]["rows"]["pf"]["fresh_1000"]["y2022_2027"] if "strategies" in R else None
            print(n, "mine", r["trades"], r["equity_end"], r["net_usd"], "| locked", None if lk is None else (lk["trades"], lk["equity_end"], lk["net_usd"]))
    else:
        jobs = [(n, w) for n in STRATS for w in W.WINDOWS]; out = {}
        with Pool(6) as p:
            for n, w, r in p.imap_unordered(job, jobs): out.setdefault(n, {})[w] = r; print(n, w, r["trades"], r["end_value"], r["runtime_s"], flush=True)
        tradeio.dump(f"{W.BASE}/outputs/trades-active.csv", out)
        json.dump(dict(end=W.iso(W.END), cost_row="pf", strategies={n: dict(method=STRATS[n][0], windows=out[n]) for n in out}), open(f"{W.BASE}/outputs/active.json", "w"), indent=1)
