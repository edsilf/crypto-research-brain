"""DCA runner: parent plan + amendments 1–3. No outcomes existed when those files were hashed."""
import os, sys, json, math
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
os.environ["LB_RUN_START"] = "2022-01-01"
os.environ["LB_DATA"] = str(ROOT / "five-year" / "data")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
import lookback as L
import engine as E
import numpy as np
OUT = HERE / "outputs"; OUT.mkdir(exist_ok=True)
END = L.latest_end(); RS = L.den(2022, 1, 1); YS = L.den(2026, 1, 1); DEC = L.den(2025, 12, 1)
SPLIT = RS + int(round(0.7 * (END - RS) / L.H)) * L.H
WINDOWS = {
    "five_year": (RS, END),
    "y2026": (YS, END),
    "dec2025_onward": (DEC, END),
    "y2022": (L.den(2022, 1, 1), L.den(2023, 1, 1)),
    "y2023": (L.den(2023, 1, 1), L.den(2024, 1, 1)),
    "y2024": (L.den(2024, 1, 1), L.den(2025, 1, 1)),
    "y2025": (L.den(2025, 1, 1), L.den(2026, 1, 1)),
    "block_A": (RS, SPLIT),
    "block_B": (SPLIT, END),
}
ASSETS = ("BTC", "ETH", "SOL", "basket")
ROWS = ("pf", "maker")
BH = json.loads((ROOT / "benchmarks" / "bh_results.json").read_text())
# B&H books are computed once per (asset, window, row) and reused (includes daily path for CIs).
sys.path.insert(0, str(ROOT / "benchmarks"))
import bh as BHMOD
BH_BOOKS = {}
def bh_book(asset, wname, row):
    k = (asset, wname, row)
    if k not in BH_BOOKS:
        a, b = WINDOWS[wname]
        res = BHMOD.book_basket(a, b, row) if asset == "basket" else BHMOD.book_one(asset, a, b, row)
        if res is not None:
            res = dict(res)
            res.setdefault("n_scheduled", 1)
            res.setdefault("n_filled", 1)
        BH_BOOKS[k] = res
    return BH_BOOKS[k]

def strip(d):
    if d is None: return None
    return {k: v for k, v in d.items() if k != "daily"}

def month_pnl(daily, start, end, eq0=1000.0):
    """List of (month_start_ts, pnl) from a daily equity series (ts, eq) plus start equity."""
    if not daily: return []
    pts = [(start, eq0)] + list(daily)
    # bucket by Denver month of the *end* of each step
    buckets = defaultdict(float)
    for (t0, e0), (t1, e1) in zip(pts, pts[1:]):
        dt = datetime.fromtimestamp(t1, L.DEN)
        key = int(datetime(dt.year, dt.month, 1, tzinfo=L.DEN).timestamp())
        buckets[key] += (e1 - e0)
    return sorted(buckets.items())

def boot_ci_and_p(pnl_x, pnl_y, seed_s, n=1000):
    """Paired monthly block bootstrap 95% CI and paired-sign p on sum(x-y)."""
    mx = dict(pnl_x); my = dict(pnl_y)
    keys = sorted(set(mx) | set(my))
    if not keys:
        return dict(delta=None, ci95=None, p=None, n_months=0)
    d = np.array([mx.get(k, 0.0) - my.get(k, 0.0) for k in keys], dtype=float)
    obs = float(d.sum())
    r = E.rng(seed_s)
    boots = np.empty(n)
    for i in range(n):
        idx = r.randint(0, len(d), size=len(d))
        boots[i] = d[idx].sum()
    lo, hi = np.percentile(boots, [2.5, 97.5])
    r2 = E.rng("sign|" + seed_s)
    ge = 0
    abs_obs = abs(obs)
    for i in range(n):
        signs = r2.choice(np.array([-1.0, 1.0]), size=len(d))
        if abs(float((d * signs).sum())) >= abs_obs - 1e-15:
            ge += 1
    p = (ge + 1) / (n + 1)
    return dict(delta=round(obs, 6), ci95=[round(float(lo), 6), round(float(hi), 6)],
                p=round(p, 6), n_months=len(d))

def freq_flag(n_x, n_ctrl, ctrl_name):
    if n_x == n_ctrl:
        return f"frequency-matched vs {ctrl_name} ({n_ctrl} buys)"
    return f"frequency mixed with timing vs {ctrl_name} ({n_x} vs {n_ctrl} buys)"

print("loading prices...", flush=True)
PX = E.load_px()
print("prices ok", flush=True)

# ---- build buy lists ----
def grid_id(S, K, timing):
    return f"{S}_K{K}_{timing}"

grid_buys = {}  # (S,K,timing) -> function(start,end)->buys
for dow, name in enumerate(E.DOW):
    for hour in (0, 6, 12, 18):
        timing = f"{name}{hour:02d}UTC"
        for K in (1, 2, 3):
            grid_buys[("biweekly", K, timing)] = (lambda d=dow, h=hour, k=K: (lambda a, b: E.buys_biweekly(a, b, d, h, k)))()
for md in (1, 8, 15, 22):
    for hour in (0, 6, 12, 18):
        timing = f"D{md:02d}_{hour:02d}UTC"
        for K in (1, 2, 3):
            grid_buys[("monthly", K, timing)] = (lambda m=md, h=hour, k=K: (lambda a, b: E.buys_monthly(a, b, m, h, k)))()

# ---- simulate cache: (kind, asset, window, row) -> result
cache = {}

def run_sched(buys, asset, wname, row, save_daily=False, tag=""):
    a, b = WINDOWS[wname]
    res = E.simulate(PX, buys, asset, a, b, row)  # engine.simulate calls _simulate_with_marks at end... wait, simulate() exists
    return res

# Fix: use _simulate_with_marks directly
def sim(buys, asset, wname, row):
    a, b = WINDOWS[wname]
    return E._simulate_with_marks(PX, buys, asset, a, b, row)

def sim_net(buys, asset, wname, row):
    a, b = WINDOWS[wname]
    return E.simulate_net(PX, buys, asset, a, b, row)


print("simulating controls and priors...", flush=True)
named = {}  # name -> asset -> window -> row -> result
for name, fn in E.PRIORS.items():
    named[name] = {}
    for asset in ASSETS:
        named[name][asset] = {}
        for wname in WINDOWS:
            named[name][asset][wname] = {}
            for row in ROWS:
                a, b = WINDOWS[wname]
                buys = fn(a, b)
                res = sim(buys, asset, wname, row)
                named[name][asset][wname][row] = res
                if row == "pf" and wname in ("five_year", "y2026", "dec2025_onward", "block_A", "block_B") and res:
                    path = OUT / f"{name}_{asset}_{wname}_pf_daily.csv"
                    with open(path, "w") as f:
                        f.write("day_end_mst,equity_usd\n")
                        f.write(f"{L.iso(a)},1000.000000\n")
                        for t, e in res["daily"]:
                            f.write(f"{L.iso(t)},{e:.6f}\n")
    print(" ", name, "ok", flush=True)

# ---- grid on block A for selection + heatmaps (pf only)
print("grid block A (net only, for selection + heatmaps)...", flush=True)
grid_A_net = {}  # (S,K,timing,asset) -> net or None
heat = {asset: {"biweekly": {}, "monthly": {}} for asset in ASSETS}
best = {}  # (S,K,asset) -> timing
for i, ((S, K, timing), fn) in enumerate(grid_buys.items()):
    buys = fn(*WINDOWS["block_A"])
    for asset in ASSETS:
        net = sim_net(buys, asset, "block_A", "pf")
        grid_A_net[(S, K, timing, asset)] = net
        heat[asset][S].setdefault(K, {})[timing] = None if net is None else round(float(net), 6)
    if (i + 1) % 50 == 0:
        print(f"  grid {i+1}/{len(grid_buys)}", flush=True)
# select best timing per (S,K,asset) on block A net $, ties: earlier weekday/month-day then earlier hour (timing string sorts that way if we use a key)
def timing_key(S, timing):
    if S == "biweekly":
        # Mon00UTC ...
        dow = E.DOW.index(timing[:3]); hour = int(timing[3:5]); return (dow, hour)
    # D01_00UTC
    return (int(timing[1:3]), int(timing[4:6]))

for S in ("biweekly", "monthly"):
    for K in (1, 2, 3):
        for asset in ASSETS:
            cands = [(timing_key(S, t), t, grid_A_net[(S, K, t, asset)])
                     for (s, k, t) in grid_buys if s == S and k == K]
            cands = [(k, t, r) for k, t, r in cands if r is not None]
            cands.sort(key=lambda x: (-x[2], x[0]))
            best[(S, K, asset)] = cands[0][1] if cands else None
print("selected", len(best), flush=True)

# evaluate selected picks on all windows
picks = {}
for (S, K, asset), timing in best.items():
    fn = grid_buys[(S, K, timing)]
    picks[(S, K, asset)] = {"timing": timing, "windows": {}}
    for wname in WINDOWS:
        picks[(S, K, asset)]["windows"][wname] = {}
        for row in ROWS:
            buys = fn(*WINDOWS[wname])
            picks[(S, K, asset)]["windows"][wname][row] = sim(buys, asset, wname, row)

# ---- permutation / frequency-matched random (pf, block A and B) ----
print("permutations...", flush=True)
NPERM = 1000

def perm_random_buys(kind, asset, wname, seed_s):
    a, b = WINDOWS[wname]
    if kind in ("B1", "B1u", "C0") or (isinstance(kind, tuple) and kind[0] == "biweekly" and kind[1] == 1):
        # K=1 biweekly intervals from first Monday 00:00 UTC (neutral anchor; random day/hour inside each 14d)
        t0 = E.first_utc(a, 0, 0)
        iv = E.biweekly_intervals(a, b, t0)
        return E.random_in_intervals(iv, 1, a, b, seed_s)
    if kind in ("B2",) or (isinstance(kind, tuple) and kind[0] == "biweekly" and kind[1] == 2):
        t0 = E.first_utc(a, 0, 0)
        iv = E.biweekly_intervals(a, b, t0)
        return E.random_in_intervals(iv, 2, a, b, seed_s)
    if isinstance(kind, tuple) and kind[0] == "biweekly":
        t0 = E.first_utc(a, 0, 0)
        iv = E.biweekly_intervals(a, b, t0)
        return E.random_in_intervals(iv, kind[1], a, b, seed_s)
    if kind == "M1" or (isinstance(kind, tuple) and kind[0] == "monthly" and kind[1] == 1):
        iv = E.denver_month_intervals(a, b)
        return E.random_in_intervals(iv, 1, a, b, seed_s)
    if kind == "M2" or (isinstance(kind, tuple) and kind[0] == "monthly" and kind[1] == 2):
        iv = E.denver_month_intervals(a, b)
        return E.random_in_intervals(iv, 2, a, b, seed_s)
    if isinstance(kind, tuple) and kind[0] == "monthly":
        iv = E.denver_month_intervals(a, b)
        return E.random_in_intervals(iv, kind[1], a, b, seed_s)
    return []

def perm_bundle(obs_net, kind, asset, wname, seed_prefix, m1_net, m2_net):
    """One 1,000-draw frequency-matched random set; p vs random net and vs (random-control) deltas."""
    nets = []
    for i in range(NPERM):
        buys = perm_random_buys(kind, asset, wname, f"{seed_prefix}|{i}|2026-12-04-dca")
        n = sim_net(buys, asset, wname, "pf")
        if n is not None:
            nets.append(n)
    if not nets or obs_net is None:
        return dict(vs_random_net=dict(p=None, n=len(nets), median=None, ge=None),
                    vs_random_delta_M1=dict(p=None, n=len(nets)),
                    vs_random_delta_M2=dict(p=None, n=len(nets)))
    ge = sum(1 for x in nets if x >= obs_net - 1e-12)
    vs_net = dict(p=round((ge + 1) / (len(nets) + 1), 6), n=len(nets),
                  median=round(float(np.median(nets)), 6), ge=ge)
    def p_delta(ctrl_net):
        if ctrl_net is None:
            return dict(p=None, n=0)
        obs_d = obs_net - ctrl_net
        ge2 = sum(1 for x in nets if (x - ctrl_net) >= obs_d - 1e-12)
        # identically ge, since (x-ctrl) >= (obs-ctrl) iff x >= obs; kept explicit
        return dict(p=round((ge2 + 1) / (len(nets) + 1), 6), n=len(nets), ge=ge2,
                    obs_delta=round(obs_d, 6))
    return dict(vs_random_net=vs_net, vs_random_delta_M1=p_delta(m1_net), vs_random_delta_M2=p_delta(m2_net))

# comparisons for named + picks
def pack_res(res):
    return None if res is None else strip(res)

def compare(xres, cres, xname, cname, asset, wname):
    if xres is None or cres is None:
        return dict(status="not measured")
    dlt = xres["net_usd"] - cres["net_usd"]
    seed = f"boot|{xname}|{cname}|{asset}|{wname}|2026-12-04-dca-amend3"
    a, b = WINDOWS[wname]
    ci = boot_ci_and_p(month_pnl(xres["daily"], a, b), month_pnl(cres["daily"], a, b, cres.get("equity_start", 1000.0)), seed)
    # ci['delta'] should match dlt; use observed dlt as official
    nx = int(xres.get("n_scheduled", 1))
    nc = int(cres.get("n_scheduled", 1))
    return dict(
        delta_net_usd=round(dlt, 6),
        delta_pct=round(dlt / 10.0, 6),  # 100 * dlt / 1000
        ci95_delta_net_usd=ci["ci95"],
        paired_sign_p=ci["p"],
        n_months=ci["n_months"],
        n_buys_x=nx, n_buys_ctrl=nc,
        frequency=freq_flag(nx, nc, cname),
        x_net=xres["net_usd"], ctrl_net=cres["net_usd"],
    )

# Build result object
print("precomputing B&H books...", flush=True)
for asset in ASSETS:
    for wname in WINDOWS:
        for row in ROWS:
            bh_book(asset, wname, row)
print("building comparisons...", flush=True)
R = dict(
    headline="DCA BENCHMARKS — hindsight lookback, NOT a gate pass",
    status="INTERIM until data covers to 2027-01-01",
    run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
    plan=dict(file="dca/PLAN-2026-12-04-1232-DCA.md", sha256="a393e42ad3e317087763c9c03e8cdc6b498f420cb590514a294f4ea0f5fb5b84"),
    amendments=[
        dict(file="dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md", sha256="6b5813cc47eb44f7fd07b05ac7ae024c822d17754b217e10ea94f9d0d68945dd"),
        dict(file="dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md", sha256="50f47971e35e79274e854dd4b51eb6b290af75811ce6117365733479e6aef48e"),
        dict(file="dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md", sha256="2088eebc384883ff27fafdd039f7cfbee1777499cd268bffffca158d0d134b15",
             note="M1 and M2 are the two CONTROLS; others reported as deltas vs M1, M2 and B&H."),
    ],
    fill_convention="Buy at the OPEN of the Coinbase 1h bar whose open time equals the scheduled buy instant. Sell at the CLOSE of the last 1h bar that closes at or before window end.",
    window=dict(run_start=L.iso(RS), end_exclusive=L.iso(END), split_70_30=L.iso(SPLIT),
                block_A=f"{L.iso(RS)} to {L.iso(SPLIT)}", block_B=f"{L.iso(SPLIT)} to {L.iso(END)}"),
    disclosure="M1 and M2 are the pre-registered CONTROLS (the Owner t124u), not discovery candidates. B1/B1u/B2 were named without our data. Grid picks were selected on block A only. This is not a gate pass.",
    controls=["M1", "M2"],
    C3_label="C3 (lump-sum B&H)",
    labels={"M1": "M1 (control)", "M2": "M2 (control)", "C3": "C3 (lump-sum B&H)", "BH": "C3 (lump-sum B&H)"},
    n_grid_series=528,
)
# control levels
R["control_levels"] = {}
for name in ("M1", "M2"):
    R["control_levels"][name] = {}
    for asset in ASSETS:
        R["control_levels"][name][asset] = {}
        for wname in WINDOWS:
            R["control_levels"][name][asset][wname] = {row: pack_res(named[name][asset][wname][row]) for row in ROWS}

R["bh_levels"] = {}
for asset in ASSETS:
    R["bh_levels"][asset] = {}
    for wname in WINDOWS:
        R["bh_levels"][asset][wname] = {}
        for row in ROWS:
            s = bh_book(asset, wname, row)
            R["bh_levels"][asset][wname][row] = None if s is None else {k: s[k] for k in s if k != "daily"}

# named priors stand-alone + deltas
schedules_vs_ctrl = ["B1", "B1u", "B2", "C0"]
R["named"] = {}
for name in schedules_vs_ctrl:
    R["named"][name] = {}
    for asset in ASSETS:
        R["named"][name][asset] = {}
        for wname in WINDOWS:
            cell = {row: pack_res(named[name][asset][wname][row]) for row in ROWS}
            # deltas on pf
            x = named[name][asset][wname]["pf"]
            cell["vs"] = {}
            for cname in ("M1", "M2"):
                cell["vs"][cname] = compare(x, named[cname][asset][wname]["pf"], name, cname, asset, wname)
            bhs = bh_book(asset, wname, "pf")
            cell["vs"]["BH"] = compare(x, bhs, name, "BH", asset, wname) if bhs is not None else dict(status="not measured")
            R["named"][name][asset][wname] = cell

# M1/M2 vs B&H only
R["controls_vs_bh"] = {}
for name in ("M1", "M2"):
    R["controls_vs_bh"][name] = {}
    for asset in ASSETS:
        R["controls_vs_bh"][name][asset] = {}
        for wname in WINDOWS:
            x = named[name][asset][wname]["pf"]
            bhs = bh_book(asset, wname, "pf")
            R["controls_vs_bh"][name][asset][wname] = compare(x, bhs, name, "BH", asset, wname) if (x and bhs) else dict(status="not measured")

# M2 vs M1 (control vs control, frequency flag)
R["M2_vs_M1"] = {}
for asset in ASSETS:
    R["M2_vs_M1"][asset] = {}
    for wname in WINDOWS:
        R["M2_vs_M1"][asset][wname] = compare(named["M2"][asset][wname]["pf"], named["M1"][asset][wname]["pf"], "M2", "M1", asset, wname)

# grid picks
R["grid_picks"] = {}
for (S, K, asset), info in picks.items():
    key = f"{S}_K{K}_{asset}"
    R["grid_picks"][key] = {"S": S, "K": K, "asset": asset, "timing": info["timing"], "windows": {}}
    for wname in WINDOWS:
        cell = {row: pack_res(info["windows"][wname][row]) for row in ROWS}
        x = info["windows"][wname]["pf"]
        cell["vs"] = {}
        for cname in ("M1", "M2"):
            cell["vs"][cname] = compare(x, named[cname][asset][wname]["pf"], key, cname, asset, wname)
        bhs = bh_book(asset, wname, "pf")
        cell["vs"]["BH"] = compare(x, bhs, key, "BH", asset, wname) if (x and bhs) else dict(status="not measured")
        R["grid_picks"][key]["windows"][wname] = cell

# heatmaps (block A nets)
R["heatmap_block_A_net_usd"] = heat
R["grid_selection"] = {f"{S}_K{K}_{asset}": t for (S, K, asset), t in best.items()}

# permutations for holdout and block A
print("running 1000-draw permutations (named + picks)...", flush=True)
R["permutation"] = {}
# named B1, B1u, B2, C0 frequency-matched
for name, kind in (("B1", "B1"), ("B1u", "B1u"), ("B2", "B2"), ("C0", "C0")):
    R["permutation"][name] = {}
    for asset in ASSETS:
        R["permutation"][name][asset] = {}
        for wname in ("block_A", "block_B"):
            obs = named[name][asset][wname]["pf"]
            if obs is None:
                R["permutation"][name][asset][wname] = dict(status="not measured"); continue
            m1 = named["M1"][asset][wname]["pf"]
            m2 = named["M2"][asset][wname]["pf"]
            R["permutation"][name][asset][wname] = perm_bundle(
                obs["net_usd"], kind, asset, wname, f"{name}|{asset}|{wname}",
                m1["net_usd"] if m1 else None, m2["net_usd"] if m2 else None)
        print(f"  perm {name} {asset}", flush=True)

R["permutation"]["grid_picks"] = {}
for (S, K, asset), info in picks.items():
    key = f"{S}_K{K}_{asset}"
    R["permutation"]["grid_picks"][key] = {}
    for wname in ("block_A", "block_B"):
        obs = info["windows"][wname]["pf"]
        if obs is None:
            R["permutation"]["grid_picks"][key][wname] = dict(status="not measured"); continue
        m1 = named["M1"][asset][wname]["pf"]
        m2 = named["M2"][asset][wname]["pf"]
        R["permutation"]["grid_picks"][key][wname] = perm_bundle(
            obs["net_usd"], (S, K), asset, wname, f"{key}|{wname}",
            m1["net_usd"] if m1 else None, m2["net_usd"] if m2 else None)
    print("  perm", key, flush=True)

# Holm families
def holm_from(items):
    return E.holm({k: v for k, v in items.items()})

fam_rand = {}
fam_m1 = {}
fam_m2 = {}
for name in ("B1", "B1u", "B2"):
    for asset in ASSETS:
        k = f"{name}_{asset}"
        pb = R["permutation"][name][asset]["block_B"]
        fam_rand[k] = (pb.get("vs_random_net") or {}).get("p")
        fam_m1[k] = R["named"][name][asset]["block_B"]["vs"]["M1"].get("paired_sign_p")
        fam_m2[k] = R["named"][name][asset]["block_B"]["vs"]["M2"].get("paired_sign_p")
R["holm"] = dict(
    named_priors_holdout_vs_random_Kmatched=E.holm(fam_rand),
    named_priors_holdout_delta_vs_M1=E.holm(fam_m1),
    named_priors_holdout_delta_vs_M2=E.holm(fam_m2),
)
fam_g = {}
for key, blk in R["permutation"]["grid_picks"].items():
    fam_g[key] = (blk.get("block_B", {}).get("vs_random_net") or {}).get("p")
R["holm"]["grid_picks_holdout_vs_random"] = E.holm(fam_g)

# verdicts
def plain(p):
    if p is None: return "not measured"
    return "does not beat the stated baseline on the holdout (Holm-adjusted p is not < 0.05)" if p >= 0.05 else "Holm-adjusted p < 0.05 on the holdout (still not a gate pass; see disclosure)"

R["holdout_plain_language"] = {
    k: plain(p) for k, p in R["holm"]["named_priors_holdout_vs_random_Kmatched"].items()
}

(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str))
print("wrote results.json", flush=True)
