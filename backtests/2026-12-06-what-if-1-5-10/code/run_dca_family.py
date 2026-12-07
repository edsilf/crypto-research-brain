"""What-if 1/5/10: M-0001..M-0008 (locked DCA family rules, unchanged) + buy-and-hold (C3 lump sum, M-0003). Cost row 'pf' (Kraken-primary: 1.60% round trip + measured Kraken spread; half per fill)."""
import json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import whatif_lib as W
E = W.E
LB = W.LB
sel = json.load(open(f"{LB}/ten-year/dca/results.json"))["grid_selection"]     # picks made on block A (2017-01-01..2024-01-01) in the locked run
def grid_fn(S, K, timing):
    if S == "biweekly":
        d, h = E.DOW.index(timing[:3]), int(timing[3:5]); return lambda a, b: E.buys_biweekly(a, b, d, h, K)
    m, h = int(timing[1:3]), int(timing[4:6]); return lambda a, b: E.buys_monthly(a, b, m, h, K)
out = dict(end=W.iso(W.END), end_ts=W.END, cost_row="pf", windows={w: W.iso(t) for w, t in W.WINDOWS.items()}, bh={}, named={}, grid={})
for a in W.ASSETS:
    out["bh"][a] = {w: W.sim_bh(a, w) for w in W.WINDOWS}
for n, fn in E.PRIORS.items():
    out["named"][n] = {a: {w: W.sim_dca(fn, a, w, label=n) for w in W.WINDOWS} for a in W.ASSETS}
for key, timing in sel.items():
    S = "biweekly" if key.startswith("biweekly") else "monthly"; K = int(key.split("_K")[1][0]); a = key.split("_", 2)[2]
    out["grid"][key] = dict(S=S, K=K, asset=a, timing=timing, windows={w: W.sim_dca(grid_fn(S, K, timing), a, w, label='GRID:'+key) for w in W.WINDOWS})
W.dump_fills(f"{W.BASE}/outputs/per-buy-dca-family.csv")
json.dump(out, open(f"{W.BASE}/outputs/dca_family.json", "w"), indent=1, default=str)
for a in W.ASSETS:
    print(a, {w: (None if out["bh"][a][w] is None else round(out["bh"][a][w]["end_value"], 2)) for w in W.WINDOWS},
          "M1", {w: (None if out["named"]["M1"][a][w] is None else round(out["named"]["M1"][a][w]["end_value"], 2)) for w in W.WINDOWS})
