"""Five-year lookback (Amendment 2, sha in PREREG-LOG): 8 frozen strategies, no retuning. hindsight lookback, NOT a gate pass.
python run5.py -> results.json, charts/, outputs/ (rebuildable from data/)."""
import os, sys, json, csv, time
from pathlib import Path
from datetime import datetime
HERE = Path(__file__).resolve().parent
os.environ["LB_RUN_START"] = "2022-01-01"; os.environ["LB_DATA"] = str(HERE / "data")
sys.path.insert(0, str(HERE.parent))
import numpy as np, pandas as pd
from scipy import stats as ST
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import lookback as L
OUT = HERE / "outputs"; CH = HERE / "charts"; OUT.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)
T0 = time.time(); END = L.latest_end(); RS = L.RUN_START
SPLIT = RS + int(round(0.7 * (END - RS) / L.H)) * L.H
AM = dict(file="five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md", sha256="7a811e3355b6f2dc87e27b0193bcca92036b9bd1e58a341c7bdf7c37ebaa4c30")
LABEL = "hindsight lookback, NOT a gate pass"
STRATS = {
 "S1_combined": dict(strat="s1", sides=("long", "short"), opt={}, desc="S1 trend_momentum v1 long+short, registered"),
 "S2_J1K1_stop2ATR": dict(strat="s2", sides=("long",), opt={}, desc="S2 xs-momentum J1K1 long, lookback 2xATR14 stop overlay"),
 "V1_S1_short_only": dict(strat="s1", sides=("short",), opt={}, desc="S1 short-only (holdout-informed)"),
 "V2_S1_min_move_3x": dict(strat="s1", sides=("long", "short"), opt=dict(min_move_mult=3.0), desc="S1, skip if target distance < 3x pf RT cost"),
 "V3_S1_wide_slow": dict(strat="s1", sides=("long", "short"), opt=dict(target_atr=6.0, max_hold_h=96), desc="S1, target 6 ATR, hold 96 h"),
 "V4_S1_fee_cap_0.1pct": dict(strat="s1", sides=("long", "short"), opt=dict(fee_cap_eq=0.001), desc="S1, notional capped so pf RT fee <= 0.1% equity"),
 "V5_S2_biweekly": dict(strat="s2", sides=("long",), opt=dict(biweekly=True), desc="S2 J1K1 ranked every 2nd Sunday"),
 "V6_S1_short_only_min_move_3x": dict(strat="s1", sides=("short",), opt=dict(min_move_mult=3.0), desc="V1+V2 (holdout-informed)"),
}
YEARS = {str(y): (L.den(y, 1, 1), min(L.den(y + 1, 1, 1), END)) for y in range(2022, 2027)}
SLICES = {**{f"y{y}": v for y, v in YEARS.items()}, "full_run": (RS, END), "block_A_first70": (RS, SPLIT), "block_B_last30": (SPLIT, END)}
d1 = L.s1_signals(); d2 = L.s2_data()
def sim(v, row, a, b):
    if v["strat"] == "s1": bk, daily, marks = L.run_s1(d1, a, b, row, v["sides"], v["opt"])
    else: bk, daily, marks, _ = L.run_s2(d2, a, b, row, True, v["opt"])
    return bk, daily, marks
def pval(t, n): return None if (t is None or n < 3) else float(ST.t.sf(t, n - 1))
def fresh(v, row, a, b):
    bk, daily, marks = sim(v, row, a, b); s = L.stats(bk.closed, daily, L.BANK, a, b); s["open_at_end"] = len(bk.open); s["p_one_sided"] = pval(s["t_stat"], s["trades"]); return s, daily
def holm(ps):
    items = sorted([(p if p is not None else 1.0, k) for k, p in ps.items()]); m = len(items); out = {}; run = 0.0
    for i, (p, k) in enumerate(items): run = max(run, min(1.0, (m - i) * p)); out[k] = run
    return out
def per_coin(trades):
    r = {}
    for t in trades:
        if t["gap_overlap"]: continue
        x = r.setdefault(t["sym"], dict(coin=t["sym"], trades=0, net_usd=0.0, gross_usd=0.0)); x["trades"] += 1; x["net_usd"] += t["net_usd"]; x["gross_usd"] += t["gross_usd"]
    return sorted([dict(x, net_usd=round(x["net_usd"], 4), gross_usd=round(x["gross_usd"], 4)) for x in r.values()], key=lambda x: -x["net_usd"])
def write_trades(path, trades):
    keys = ["sym","side","entry_mst","entry","stop","target","notional","exit_mst","exit","reason","gross_usd","cost_usd","net_usd","eq_entry","ret_on_eq","equity_after","gap_overlap"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore"); w.writeheader()
        for r in trades: w.writerow(dict(r, entry_mst=L.iso(r["entry_ts"]), exit_mst=L.iso(r["exit_ts"])))
def write_daily(path, daily):
    with open(path, "w") as f:
        f.write("day_end_mst,equity_usd\n"); [f.write(f"{L.iso(t)},{e:.6f}\n") for t, e in daily]
def side_split(trades, side):
    out = {}
    for k, (a, b) in SLICES.items():
        s = L.stats([r for r in trades if r["side"] == side], [], None, a, b)
        for q in ("equity_start", "equity_end", "equity_change_pct", "max_dd_pct", "sharpe", "net_pct_of_start"): s[q] = None
        out[k] = s
    return out
firsts = pd.read_csv(HERE / "coin-first-dates.csv") if (HERE / "coin-first-dates.csv").exists() else None
R = dict(headline=f"FIVE-YEAR LOOKBACK — {LABEL}", status="INTERIM until data covers to 2027-01-01", run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
         amendment=AM, base_plan_sha="3022c7f2b916beb08b49696ed91f0a4229a1d5459277b235b4b3a73a347de4c9", fee_aware_plan_sha="1ae3c6fcffa7b4bf4a7374ade0656e5913d87d4b9b8676d334b01be3523abff7",
         window=dict(run_start=L.iso(RS), end_exclusive=L.iso(END), split_70_30=L.iso(SPLIT), block_A=f"{L.iso(RS)} to {L.iso(SPLIT)}", block_B=f"{L.iso(SPLIT)} to {L.iso(END)}",
                     years={y: f"{L.iso(a)} to {L.iso(b)}" for y, (a, b) in YEARS.items()}),
         disclosure="S1, S2 and the six fee-aware variants were chosen after seeing 2025-12 to 2026-12 data, which falls inside block B (the new 30% holdout). Block B is CONTAMINATED by that selection (reported mechanically, not clean evidence). Block A (2022 to mid-2025) is the less-contaminated evidence. Universe is a frozen 2026 snapshot (survivorship bias); Kraken spread proxy is the 2026-12-03 snapshot for all years.",
         cost_rows=dict(pf="Kraken taker pass/fail (MAIN)", pf2x="2x hurdle", maker="maker 0.80% RT + spread proxy: SENSITIVITY ONLY", gross="no costs"), n_trials=len(STRATS),
         options="NOT MEASURED (Deribit terms; no data pulled)", coin_first_dates=(firsts.to_dict("records") if firsts is not None else None), strategies={})
curves = {}
for name, v in STRATS.items():
    V = dict(desc=v["desc"], rows={})
    for row in ("pf", "pf2x", "maker", "gross"):
        bk, daily, marks = sim(v, row, RS, END)
        cont = {k: L.stats(bk.closed, daily, L.eq_at(daily, a) if a > RS else L.BANK, a, b) for k, (a, b) in SLICES.items()}
        full = cont["full_run"]; full["p_one_sided"] = pval(full["t_stat"], full["trades"])
        e = dict(continuous_slices=cont, open_at_end=len(bk.open), skips=bk.skips); curves[(name, row)] = daily
        if row == "pf":
            write_trades(OUT / f"{name}_pf_trades.csv", bk.closed); write_daily(OUT / f"{name}_pf_daily.csv", daily); V["per_coin_pf"] = per_coin(bk.closed)
            if name == "S1_combined": V["long_trades_of_combined_pf"] = side_split(bk.closed, "long"); V["short_trades_of_combined_pf"] = side_split(bk.closed, "short")
        fr = {}
        for k in ("block_A_first70", "block_B_last30"):
            if row != "gross": fr[k], _ = fresh(v, row, *SLICES[k])
        yrs = ("2022", "2023", "2024", "2025", "2026") if row in ("pf", "maker", "gross") else ()
        for y in yrs:
            fr["fresh_y" + y], fd = fresh(v, row, *YEARS[y])
            if y == "2026" and row == "pf": curves[(name, "pf_2026_fresh")] = fd
        e["fresh_1000"] = fr; V["rows"][row] = e
    R["strategies"][name] = V
    print(name, round(time.time() - T0, 1), flush=True)
fam = {}
for blk in ("block_A_first70", "block_B_last30"):
    fam[blk] = holm({k: V["rows"]["pf"]["fresh_1000"][blk]["p_one_sided"] for k, V in R["strategies"].items()})
fam["full_run"] = holm({k: V["rows"]["pf"]["continuous_slices"]["full_run"]["p_one_sided"] for k, V in R["strategies"].items()})
for k, V in R["strategies"].items():
    V["gate_check"] = {}
    for blk in ("block_A_first70", "block_B_last30"):
        b = V["rows"]["pf"]["fresh_1000"][blk]; b2 = V["rows"]["pf2x"]["fresh_1000"][blk]
        c = dict(n_ge_100=bool(b["trades"] >= 100), t_gt_3=bool(b["t_stat"] is not None and b["t_stat"] > 3), net_gt_0=bool(b["net_usd"] > 0), holm_p_lt_0_05=bool(fam[blk][k] < 0.05), pf2x_net_gt_0=bool(b2["net_usd"] > 0))
        V["gate_check"][blk] = dict(conditions=c, raw_p=b["p_one_sided"], holm_adjusted_p=round(fam[blk][k], 6),
            verdict="PASS (mechanical)" if all(c.values()) else ("FAIL (insufficient sample: n < 100)" if not c["n_ge_100"] else "FAIL"),
            contamination=("CONTAMINATED holdout (selection saw 2025-12..2026-12)" if blk == "block_B_last30" else "less-contaminated in-sample block"))
    V["holm_adjusted_p_full_window_context"] = round(fam["full_run"][k], 6)
    if k.startswith(("V1", "V6")): V["note"] = "Short-only choice is holdout-informed (seen on 2025-12..2026-12)."
def xy(d): return [datetime.fromtimestamp(t, L.DEN) for t, _ in d], [e for _, e in d]
def deco(ax):
    ax.axvline(datetime.fromtimestamp(SPLIT, L.DEN), color="k", ls=":", label=f"70/30 split {L.iso(SPLIT)}")
    for y in range(2023, 2027): ax.axvline(datetime.fromtimestamp(L.den(y, 1, 1), L.DEN), color="grey", lw=0.4)
    ax.axvspan(datetime.fromtimestamp(SPLIT, L.DEN), datetime.fromtimestamp(END, L.DEN), color="orange", alpha=0.08, label="block B (contaminated holdout)"); ax.axhline(1000, color="grey", lw=0.5); ax.set_ylabel("USD")
for name in STRATS:
    fig, ax = plt.subplots(figsize=(12, 5.5))
    for row, st, lb in (("pf", "-", "pf taker (MAIN), continuous from $1,000 on 2022-01-01"), ("maker", "-", "maker 0.80% RT (SENSITIVITY)"), ("gross", ":", "gross")): ax.plot(*xy(curves[(name, row)]), st, label=lb)
    ax.plot(*xy(curves[(name, "pf_2026_fresh")]), "--", label="pf taker, 2026-only fresh $1,000 at 2026-01-01")
    deco(ax); ax.set_title(f"{name}: {STRATS[name]['desc']}\nFIVE-YEAR {LABEL} — INTERIM through {L.iso(END)}", fontsize=9); ax.legend(fontsize=7); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / f"{name}.png", dpi=110); plt.close(fig)
fig, axs = plt.subplots(1, 2, figsize=(17, 6))
for name in STRATS: axs[0].plot(*xy(curves[(name, "pf")]), label=name); axs[1].plot(*xy(curves[(name, "pf_2026_fresh")]), label=name)
axs[0].set_title("pf taker, continuous from $1,000 on 2022-01-01"); axs[1].set_title("pf taker, 2026-only fresh $1,000 on 2026-01-01")
for ax in axs: ax.legend(fontsize=6); ax.axhline(1000, color="grey", lw=0.5)
deco(axs[0]); fig.suptitle(f"Five-year overlay — {LABEL} — INTERIM through {L.iso(END)}"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
R["runtime_s"] = round(time.time() - T0, 1); (HERE / "results.json").write_text(json.dumps(R, indent=1, default=str)); print("done", R["runtime_s"])
