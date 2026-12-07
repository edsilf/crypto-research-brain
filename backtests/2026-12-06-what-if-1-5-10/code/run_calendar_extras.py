"""What-if 1/5/10 step 2: WEEKLY-DOW (M-0123: W-Mon..W-Sun every 7 days, B-Mon..B-Sun every 14 days, 01:00 America/Denver; rules identical to
2026-12-05-weekly-dow/code/wd_common.py buys_weekly / buys_biweekly), W2-A-DCA-PHASE (M-0009) and W2-B-FIBGAP-13/21/34/55 (M-0010; schedules from step 1).
$1,000 per coin per window split evenly over the scheduled buys (locked M-0008 convention), cost row 'pf'."""
import json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import whatif_lib as W
E = W.E
S = json.load(open(f"{W.BASE}/outputs/w2_schedules.json")); assert S["end"] == W.END
COINS = ("BTC", "ETH", "SOL")
out = dict(end=W.iso(W.END), cost_row="pf", weekly={}, biweekly={}, phase={}, fib={})
dn = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
for dow, nm in enumerate(dn):
    out["weekly"][nm] = {c: {w: W.sim_dca(lambda a, b, d=dow: E.every_n_days_denver(E.first_denver(a, d, 1), b, 7, 1), c, w, label='W-'+nm) for w in W.WINDOWS} for c in COINS}
    out["biweekly"][nm] = {c: {w: W.sim_dca(lambda a, b, d=dow: E.every_n_days_denver(E.first_denver(a, d, 1), b, 14, 1), c, w, label='B-'+nm) for w in W.WINDOWS} for c in COINS}
def from_sched(rows):
    def fn(a, b):
        return [r["fill_t"] for r in rows if a <= r["instant"] < b and r["fill_t"] is not None]
    return fn
out["phase"] = {c: {w: W.sim_dca(from_sched(S["phase"][c]), c, w, label="W2-A-DCA-PHASE") for w in W.WINDOWS} for c in COINS}
for g in ("13", "21", "34", "55"):
    out["fib"][g] = {c: {w: W.sim_dca(from_sched(S["fib"][g][c]), c, w, label="W2-B-FIBGAP-"+g) for w in W.WINDOWS} for c in COINS}
W.dump_fills(f"{W.BASE}/outputs/per-buy-calendar-extras.csv")
json.dump(out, open(f"{W.BASE}/outputs/calendar_extras.json", "w"), indent=1, default=str)
for c in COINS:
    print(c, "phase", {w: None if out["phase"][c][w] is None else (out["phase"][c][w]["n_filled"], round(out["phase"][c][w]["end_value"], 2)) for w in W.WINDOWS},
          "fib21", {w: None if out["fib"]["21"][c][w] is None else (out["fib"]["21"][c][w]["n_filled"], round(out["fib"]["21"][c][w]["end_value"], 2)) for w in W.WINDOWS},
          "W-Mon", {w: round(out["weekly"]["Mon"][c][w]["end_value"], 2) for w in W.WINDOWS})
