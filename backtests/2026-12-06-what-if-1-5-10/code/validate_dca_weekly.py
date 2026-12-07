"""Validation: reproduce locked DCA / weekly-dow numbers on this folder's data overlay (windows and end as in the locked runs)."""
import sys, json
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import whatif_lib as W
L = W.L; E = W.E
R = json.load(open(f"{W.LB}/ten-year/dca/results.json")); end = L.den(2026, 12, 4)
for asset in ("BTC", "ETH", "basket_btceth", "SOL"):
    ab = (max(L.den(2017, 1, 1), W.ASTART[asset]), end); W.E.ASSETS = W.syms(asset)
    r = W.E._simulate_with_marks(W.PX, E.buys_M1(*ab), "basket", ab[0], ab[1], "pf"); b = W.bh10.book(list(W.syms(asset)), ab[0], ab[1], "pf")
    lk = R["control_levels"]["M1"][asset]["ten_year"]["pf"]["equity_end"]; lb = R["bh_levels"][asset]["ten_year"]["pf"]["equity_end"]
    print(f"M1 {asset} ten_year: mine {r['equity_end']:.6f} locked {lk}  {'MATCH' if abs(r['equity_end']-lk)<1e-6 else 'DIFF'} | B&H mine {b['equity_end']:.6f} locked {lb} {'MATCH' if abs(b['equity_end']-lb)<1e-6 else 'DIFF'}")
RW = json.load(open("<brain-root>/backtests/2026-12-05-weekly-dow/results/results-holdout.json"))
for nm, dow in (("W-Mon", 0), ("W-Fri", 4)):
    for coin in ("BTC", "ETH", "SOL"):
        lk = RW["ten_year"]["variants"][nm]["coins"][coin]["rows"]["pf"]; a = max(L.den(2017, 1, 1), W.ASTART[coin]); W.E.ASSETS = (coin,)
        r = E._simulate_with_marks(W.PX, E.every_n_days_denver(E.first_denver(a, dow, 1), end, 7, 1), "basket", a, end, "pf")
        print(f"weekly-dow {nm} {coin} ten_year net_usd: mine {r['net_usd']:.6f} locked {lk}  {'MATCH' if abs(r['net_usd']-lk)<1e-6 else 'DIFF'}")
