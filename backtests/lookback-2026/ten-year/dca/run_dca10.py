"""Ten-year DCA (Amendment 4, sha in PREREG-LOG; builds on dca plan + Amendments 1-3 + C3 label note). PAPER/BACKTEST ONLY.
Controls M1, M2, C3 (lump-sum B&H). Deltas vs each with paired monthly block-bootstrap CI + paired-sign p; K-matched random tests; Holm."""
import os, sys, json, math, time
from pathlib import Path
from datetime import datetime
from collections import defaultdict
HERE = Path(__file__).resolve().parent; TY = HERE.parent; LB = TY.parent
os.environ["LB_RUN_START"] = "2017-01-01"; os.environ["LB_DATA"] = str(TY / "data")
sys.path[:0] = [str(LB), str(LB / "dca"), str(TY)]
import numpy as np
import lookback as L, engine as E, bh10
T0 = time.time(); OUT = HERE / "outputs"; OUT.mkdir(exist_ok=True)
RS = L.den(2017, 1, 1); END = L.latest_end(); SPLIT = 1704128400   # fixed: 2024-01-01 17:00 UTC (Amendment 4)
TAG = "2026-12-04-dca-amend4"; NPERM = 1000; NBOOT = 1000
WINDOWS = {"ten_year": (RS, END), "y2022_2027": (L.den(2022, 1, 1), END), "y2026": (L.den(2026, 1, 1), END), "dec2025_onward": (L.den(2025, 12, 1), END)}
for y in range(2017, 2027): WINDOWS[f"y{y}"] = (L.den(y, 1, 1), min(L.den(y + 1, 1, 1), END))
WINDOWS.update(pre2022_unseen=(RS, L.den(2022, 1, 1)), block_A=(RS, SPLIT), block_B=(SPLIT, END))
ASSETS = ("BTC", "ETH", "SOL", "basket", "basket_btceth")
SYMS = {"basket": ("BTC", "ETH", "SOL"), "basket_btceth": ("BTC", "ETH")}
def syms(a): return SYMS.get(a, (a,))
ROWS = ("pf", "maker"); C3 = "C3 (lump-sum B&H)"
# ---- prices (placeholder bars cannot be filled) ----
PX = {}
for s in ("BTC", "ETH", "SOL"):
    d = L.load("1h", s).reset_index(drop=True); ph = d.placeholder.astype(bool).values if "placeholder" in d else np.zeros(len(d), bool)
    ts = d.ts.values.astype(np.int64)
    PX[s] = dict(ts=ts, o=d.o.values.astype(float), c=d.c.values.astype(float),
                 omap={int(t): float(o) for t, o, p in zip(ts, d.o, ph) if not p}, cmap={})
first_sol = int(PX["SOL"]["ts"][0]); dsol = datetime.fromtimestamp(first_sol, L.DEN).date()
from datetime import timedelta
_d1 = dsol + timedelta(days=1); SOL_START = int(datetime(_d1.year, _d1.month, _d1.day, tzinfo=L.DEN).timestamp())  # civil-date step (DST-safe)
ASTART = dict(BTC=RS, ETH=RS, SOL=SOL_START, basket=SOL_START, basket_btceth=RS)
def eff(asset, w):
    a, b = WINDOWS[w]; a2 = max(a, ASTART[asset]); return (a2, b) if a2 < b else None
def sim(buys, asset, w, row):
    ab = eff(asset, w)
    if ab is None: return None
    E.ASSETS = syms(asset); return E._simulate_with_marks(PX, buys, "basket", ab[0], ab[1], row)
def sim_net(buys, asset, ab, row):
    E.ASSETS = syms(asset); return E.simulate_net(PX, buys, "basket", ab[0], ab[1], row)
BHC = {}
def bh(asset, w, row):
    k = (asset, w, row)
    if k not in BHC:
        ab = eff(asset, w); BHC[k] = None if ab is None else bh10.book(list(syms(asset)), ab[0], ab[1], row)
    return BHC[k]
def strip(d): return None if d is None else {k: v for k, v in d.items() if k != "daily"}
def month_pnl(daily, start, eq0=1000.0):
    pts = [(start, eq0)] + list(daily); bk = defaultdict(float)
    for (t0, e0), (t1, e1) in zip(pts, pts[1:]):
        dt = datetime.fromtimestamp(t1 - 1, L.DEN); bk[(dt.year, dt.month)] += e1 - e0
    return bk
def compare(x, c, xn, cn, asset, w):
    if x is None or c is None: return dict(status="not measured")
    a = eff(asset, w)[0]; mx, my = month_pnl(x["daily"], a), month_pnl(c["daily"], a)
    keys = sorted(set(mx) | set(my)); d = np.array([mx.get(k, 0.0) - my.get(k, 0.0) for k in keys])
    seed = f"boot|{xn}|{cn}|{asset}|{w}|{TAG}"; r = E.rng(seed)
    boots = d[r.randint(0, len(d), size=(NBOOT, len(d)))].sum(axis=1); lo, hi = np.percentile(boots, [2.5, 97.5])
    r2 = E.rng("sign|" + seed); sg = r2.choice(np.array([-1.0, 1.0]), size=(NBOOT, len(d)))
    obs = float(d.sum()); p = (int((np.abs((sg * d).sum(axis=1)) >= abs(obs) - 1e-12).sum()) + 1) / (NBOOT + 1)
    dl = x["net_usd"] - c["net_usd"]; nx, nc = int(x.get("n_scheduled", 1)), int(c.get("n_scheduled", 1))
    return dict(delta_net_usd=round(dl, 6), delta_pct=round(dl / 10.0, 6), ci95_delta_net_usd=[round(float(lo), 6), round(float(hi), 6)],
                paired_sign_p=round(p, 6), n_months=len(d), n_buys_x=nx, n_buys_ctrl=nc,
                frequency=(f"frequency-matched vs {cn} ({nc} buys)" if nx == nc else f"frequency mixed with timing vs {cn} ({nx} vs {nc} buys)"),
                x_net=x["net_usd"], ctrl_net=c["net_usd"])
# ---- grid ----
grid = {}
for dow, nm in enumerate(E.DOW):
    for hr in (0, 6, 12, 18):
        for K in (1, 2, 3): grid[("biweekly", K, f"{nm}{hr:02d}UTC")] = (lambda d=dow, h=hr, k=K: (lambda a, b: E.buys_biweekly(a, b, d, h, k)))()
for md in (1, 8, 15, 22):
    for hr in (0, 6, 12, 18):
        for K in (1, 2, 3): grid[("monthly", K, f"D{md:02d}_{hr:02d}UTC")] = (lambda m=md, h=hr, k=K: (lambda a, b: E.buys_monthly(a, b, m, h, k)))()
def tkey(S, t): return (E.DOW.index(t[:3]), int(t[3:5])) if S == "biweekly" else (int(t[1:3]), int(t[4:6]))
print("named...", flush=True)
named = {n: {a: {w: {r: (sim(fn(*eff(a, w)), a, w, r) if eff(a, w) else None) for r in ROWS} for w in WINDOWS} for a in ASSETS} for n, fn in E.PRIORS.items()}
for n in named:
    for a in ASSETS:
        for w in ("ten_year", "y2022_2027", "y2026", "dec2025_onward", "pre2022_unseen", "block_A", "block_B"):
            res = named[n][a][w]["pf"]
            if res:
                with open(OUT / f"{n}_{a}_{w}_pf_daily.csv", "w") as f:
                    f.write("day_end_mst,equity_usd\n"); f.write(f"{L.iso(eff(a, w)[0])},1000.000000\n"); [f.write(f"{L.iso(t)},{e:.6f}\n") for t, e in res["daily"]]
for a in ASSETS:
    for w in WINDOWS:
        x = bh(a, w, "pf")
        if x and w in ("ten_year", "y2022_2027", "y2026", "dec2025_onward", "pre2022_unseen", "block_A", "block_B"):
            with open(OUT / f"C3_{a}_{w}_pf_daily.csv", "w") as f:
                f.write("day_end_mst,equity_usd\n"); f.write(f"{L.iso(eff(a, w)[0])},1000.000000\n"); [f.write(f"{L.iso(t)},{e:.6f}\n") for t, e in x["daily"]]
print("grid on block A...", round(time.time() - T0), flush=True)
heat = {a: {"biweekly": {}, "monthly": {}} for a in ASSETS}; best = {}
for (S, K, t), fn in grid.items():
    for a in ASSETS:
        ab = eff(a, "block_A"); n = sim_net(fn(*ab), a, ab, "pf"); heat[a][S].setdefault(str(K), {})[t] = None if n is None else round(float(n), 6)
for S in ("biweekly", "monthly"):
    for K in (1, 2, 3):
        for a in ASSETS:
            c = sorted([(tkey(S, t), t, heat[a][S][str(K)][t]) for (s, k, t) in grid if s == S and k == K and heat[a][S][str(K)][t] is not None], key=lambda z: (-z[2], z[0]))
            best[(S, K, a)] = c[0][1]
picks = {k: dict(timing=t, windows={w: {r: (sim(grid[(k[0], k[1], t)](*eff(k[2], w)), k[2], w, r) if eff(k[2], w) else None) for r in ROWS} for w in WINDOWS}) for k, t in best.items()}
print("picks done", round(time.time() - T0), flush=True)
def rand_buys(S, K, asset, ab, seed):
    a, b = ab
    if S == "biweekly": iv = E.biweekly_intervals(a, b, E.first_utc(a, 0, 0))
    else: iv = E.denver_month_intervals(a, b)
    return E.random_in_intervals(iv, K, a, b, seed)
KIND = dict(B1=("biweekly", 1), B1u=("biweekly", 1), C0=("biweekly", 1), B2=("biweekly", 2), M1=("monthly", 1), M2=("monthly", 2))
def perm(obs, S, K, asset, w, prefix, ctrl):
    ab = eff(asset, w)
    if ab is None or obs is None: return dict(status="not measured")
    nets = [n for n in (sim_net(rand_buys(S, K, asset, ab, f"{prefix}|{i}|{TAG}"), asset, ab, "pf") for i in range(NPERM)) if n is not None]
    ge = sum(1 for z in nets if z >= obs - 1e-12)
    out = dict(vs_random_net=dict(p=round((ge + 1) / (len(nets) + 1), 6), n=len(nets), median=round(float(np.median(nets)), 6), ge=ge,
                                  p05=round(float(np.percentile(nets, 5)), 6), p95=round(float(np.percentile(nets, 95)), 6)))
    for cn, cv in ctrl.items():
        out[f"random_median_minus_{cn}"] = None if cv is None else round(float(np.median(nets)) - cv, 6)
    return out
print("permutations...", flush=True)
PERM = {}
for n in ("B1", "B1u", "B2", "C0"):
    S, K = KIND[n]
    for a in ASSETS:
        for w in ("block_A", "block_B", "pre2022_unseen"):
            x = named[n][a][w]["pf"]
            ctrl = {"M1": (named["M1"][a][w]["pf"] or {}).get("net_usd"), "M2": (named["M2"][a][w]["pf"] or {}).get("net_usd"), "C3": (bh(a, w, "pf") or {}).get("net_usd")}
            PERM.setdefault(n, {}).setdefault(a, {})[w] = perm(None if x is None else x["net_usd"], S, K, a, w, f"{n}|{a}|{w}", ctrl)
    print(" perm", n, round(time.time() - T0), flush=True)
for (S, K, a), info in picks.items():
    key = f"{S}_K{K}_{a}"
    for w in ("block_A", "block_B"):
        x = info["windows"][w]["pf"]
        PERM.setdefault("grid_picks", {}).setdefault(key, {})[w] = perm(None if x is None else x["net_usd"], S, K, a, w, f"{key}|{w}", {})
print(" perm grid", round(time.time() - T0), flush=True)
R = dict(headline="TEN-YEAR DCA BENCHMARKS — hindsight lookback, NOT a gate pass", status="INTERIM until data covers to 2027-01-01",
         run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
         amendment=dict(file="ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md", sha256="86773ad80d79e2561be4a36134527ba69ef39f6c40c26f02fb7abafba18512ce"),
         builds_on=["dca/PLAN-2026-12-04-1232-DCA.md a393e42a…5b84", "dca/AMENDMENT-2026-12-04-1233 6b5813cc…45dd", "dca/AMENDMENT-2026-12-04-1237 50f47971…f48e",
                    "dca/AMENDMENT-2026-12-04-1239 2088eebc…4b15", "dca/NOTE-2026-12-04-C3-LABEL.md 04985993…4bcc"],
         controls=["M1", "M2", "C3"], C3_label=C3, labels={"M1": "M1 (control)", "M2": "M2 (control)", "C3": C3, "BH": C3},
         window=dict(run_start=L.iso(RS), end_exclusive=L.iso(END), split_fixed=L.iso(SPLIT), split_utc="2024-01-01 17:00 UTC", split_unix=SPLIT,
                     windows={w: [L.iso(a), L.iso(b)] for w, (a, b) in WINDOWS.items()}),
         asset_starts={a: dict(effective_start=L.iso(ASTART[a]), note=("window start (listed before 2017)" if ASTART[a] == RS else
                       f"first full America/Denver day after the first Coinbase SOL-USD hourly bar ({L.iso(first_sol)}); SOL earlier history (~2020) only on venues we do not use: not measured")) for a in ASSETS},
         effective_windows={a: {w: (None if eff(a, w) is None else [L.iso(eff(a, w)[0]), L.iso(eff(a, w)[1])]) for w in WINDOWS} for a in ASSETS},
         disclosure="All schedules and the grid were already run on 2022-01-01..2026-12-04. Block B (2024-01-01 onward) lies inside that seen period; block A includes the seen 2022-2023. pre2022_unseen (2017-2021) is the least-contaminated line. Not a gate pass.",
         fill_convention="Buy at the OPEN of the Coinbase 1h bar whose open equals the scheduled instant; missing or placeholder (flat zero-volume) bars are skipped and their cash stays undeployed. Sell at the CLOSE of the last 1h bar closing at or before end.")
R["control_levels"] = {n: {a: {w: {r: strip(named[n][a][w][r]) for r in ROWS} for w in WINDOWS} for a in ASSETS} for n in ("M1", "M2")}
R["bh_levels"] = {a: {w: {r: strip(bh(a, w, r)) for r in ROWS} for w in WINDOWS} for a in ASSETS}
R["C3_levels"] = R["bh_levels"]
def vs3(x, xn, a, w): return {"M1": compare(x, named["M1"][a][w]["pf"], xn, "M1", a, w), "M2": compare(x, named["M2"][a][w]["pf"], xn, "M2", a, w), "BH": compare(x, bh(a, w, "pf"), xn, "BH", a, w)}
R["named"] = {n: {a: {w: dict(**{r: strip(named[n][a][w][r]) for r in ROWS}, vs=vs3(named[n][a][w]["pf"], n, a, w)) for w in WINDOWS} for a in ASSETS} for n in ("B1", "B1u", "B2", "C0")}
for n in R["named"]:
    for a in ASSETS:
        for w in WINDOWS: R["named"][n][a][w]["vs"]["C3"] = R["named"][n][a][w]["vs"]["BH"]
R["controls_vs_bh"] = {n: {a: {w: compare(named[n][a][w]["pf"], bh(a, w, "pf"), n, "BH", a, w) for w in WINDOWS} for a in ASSETS} for n in ("M1", "M2")}
R["M2_vs_M1"] = {a: {w: compare(named["M2"][a][w]["pf"], named["M1"][a][w]["pf"], "M2", "M1", a, w) for w in WINDOWS} for a in ASSETS}
R["grid_picks"] = {}
for (S, K, a), info in picks.items():
    key = f"{S}_K{K}_{a}"
    R["grid_picks"][key] = dict(S=S, K=K, asset=a, timing=info["timing"], windows={w: dict(**{r: strip(info["windows"][w][r]) for r in ROWS}, vs=vs3(info["windows"][w]["pf"], key, a, w)) for w in WINDOWS})
R["grid_selection"] = {f"{S}_K{K}_{a}": t for (S, K, a), t in best.items()}; R["heatmap_block_A_net_usd"] = heat; R["permutation"] = PERM
fam = {}
for blk in ("block_B", "pre2022_unseen"):
    f1, f2, f3, f4 = {}, {}, {}, {}
    for n in ("B1", "B1u", "B2"):
        for a in ASSETS:
            k = f"{n}_{a}"; p = PERM[n][a][blk]; v = R["named"][n][a][blk]["vs"]
            f1[k] = (p.get("vs_random_net") or {}).get("p"); f2[k] = v["M1"].get("paired_sign_p"); f3[k] = v["M2"].get("paired_sign_p"); f4[k] = v["BH"].get("paired_sign_p")
    fam[blk] = dict(vs_random_Kmatched=E.holm(f1), delta_vs_M1=E.holm(f2), delta_vs_M2=E.holm(f3), delta_vs_C3=E.holm(f4))
fam["block_B"]["grid_picks_vs_random"] = E.holm({k: (v["block_B"].get("vs_random_net") or {}).get("p") for k, v in PERM["grid_picks"].items()})
R["holm"] = fam
R["holdout_plain_language"] = {k: ("does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05)" if p >= 0.05 else "Holm-adjusted p < 0.05 on the holdout (still not a gate pass)")
                               for k, p in fam["block_B"]["vs_random_Kmatched"].items()}
R["runtime_s"] = round(time.time() - T0, 1)
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str)); print("wrote results.json", R["runtime_s"], flush=True)
