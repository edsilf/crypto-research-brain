"""Fee-aware pass: 6 frozen variants (PLAN-2026-12-04-1205-fee-aware.md). hindsight lookback, NOT a gate pass.
python run_fa.py -> results.json, results.md, charts/, outputs/ (rebuildable from ../data)."""
import sys, json, csv, math, time
from pathlib import Path
from datetime import datetime
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
from scipy import stats as ST
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import lookback as L
HERE = Path(__file__).resolve().parent; OUT = HERE / "outputs"; CH = HERE / "charts"; OUT.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)
T0 = time.time(); END = L.latest_end(); RS, YS = L.RUN_START, L.YEAR_START
SPLIT = RS + int(round(0.7 * (END - RS) / L.H)) * L.H
PLAN = dict(file="fee-aware/PLAN-2026-12-04-1205-fee-aware.md", sha256="1ae3c6fcffa7b4bf4a7374ade0656e5913d87d4b9b8676d334b01be3523abff7")
LABEL = "hindsight lookback, NOT a gate pass"
VARIANTS = {  # frozen by the plan
 "V1_S1_short_only": dict(strat="s1", sides=("short",), opt={}, desc="S1 short-only, registered rules"),
 "V2_S1_min_move_3x": dict(strat="s1", sides=("long", "short"), opt=dict(min_move_mult=3.0), desc="S1 long+short, skip if target distance < 3x pf round-trip cost"),
 "V3_S1_wide_slow": dict(strat="s1", sides=("long", "short"), opt=dict(target_atr=6.0, max_hold_h=96), desc="S1 long+short, stop 2 ATR, target 6 ATR, time stop 96 h"),
 "V4_S1_fee_cap_0.1pct": dict(strat="s1", sides=("long", "short"), opt=dict(fee_cap_eq=0.001), desc="S1 long+short, position notional capped so pf round-trip fee <= 0.1% of equity"),
 "V5_S2_biweekly": dict(strat="s2", sides=("long",), opt=dict(biweekly=True), desc="S2 J1K1 (2xATR stop overlay) ranked every 2nd Sunday (anchor 2025-12-07 UTC)"),
 "V6_S1_short_only_min_move_3x": dict(strat="s1", sides=("short",), opt=dict(min_move_mult=3.0), desc="V1 + V2 combined"),
}
ROWS = ("pf", "pf2x", "maker", "gross")
PER = {"dec2025": (RS, YS), "headline_2026_continuous": (YS, END), "full_run": (RS, END), "block_A_first70": (RS, SPLIT), "block_B_last30_slice": (SPLIT, END)}
d1 = L.s1_signals(); d2 = L.s2_data()
def sim(v, row, a, b):
    if v["strat"] == "s1": bk, daily, marks = L.run_s1(d1, a, b, row, v["sides"], v["opt"])
    else: bk, daily, marks, _ = L.run_s2(d2, a, b, row, True, v["opt"])
    return bk, daily, marks
def pval(t, n):
    return None if (t is None or n < 3) else float(ST.t.sf(t, n - 1))
def fresh(v, row, a, b):
    bk, daily, marks = sim(v, row, a, b); s = L.stats(bk.closed, daily, L.BANK, a, b)
    s["open_at_end"] = len(bk.open); s["p_one_sided"] = pval(s["t_stat"], s["trades"]); return s, bk, daily
def holm(ps):
    items = sorted([(p if p is not None else 1.0, k) for k, p in ps.items()]); m = len(items); out = {}; run = 0.0
    for i, (p, k) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p)); out[k] = run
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
        f.write("day_end_mst,equity_usd,period\n")
        for t, e in daily: f.write(f"{L.iso(t)},{e:.6f},{'dec2025' if t <= YS else '2026'}\n")
R = dict(headline=LABEL.upper() if False else f"FEE-AWARE PASS — {LABEL}", status="INTERIM until data covers to 2027-01-01", run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
         plan=PLAN, base_plan_sha="3022c7f2b916beb08b49696ed91f0a4229a1d5459277b235b4b3a73a347de4c9", window_amendment_sha="4aecc922171dd5bd6413448167fb5991128f89ef1178d056b264c7f2ce282173",
         window=dict(run_start=L.iso(RS), headline_year_start=L.iso(YS), end_exclusive=L.iso(END), split_70_30=L.iso(SPLIT), block_B=f"{L.iso(SPLIT)} to {L.iso(END)}"),
         disclosure="Motivation (S1 short-side gross +$476, t 2.36) was seen on the full window including the holdout block. Short-only variants (V1, V6) are holdout-informed; V2-V5 were chosen with knowledge of the full window too. Block B results are a time-split report, NOT clean out-of-sample evidence.",
         cost_rows=dict(pf="Kraken taker pass/fail (MAIN)", pf2x="2x pf (hurdle)", maker="Kraken maker-maker 0.80% RT + measured spread proxy: SENSITIVITY ONLY, maker fills not demonstrated", gross="no costs"),
         n_trials=len(VARIANTS), options="NOT MEASURED (Deribit terms; no data pulled)", variants={})
curves = {}
for name, v in VARIANTS.items():
    V = dict(desc=v["desc"], rows={})
    for row in ROWS:
        bk, daily, marks = sim(v, row, RS, END)
        e = {k: L.stats(bk.closed, daily, L.eq_at(daily, a) if a > RS else L.BANK, a, b) for k, (a, b) in PER.items()}
        e = dict(continuous_from_dec1=e, open_at_end=len(bk.open), skips=bk.skips)
        if row == "pf":
            write_trades(OUT / f"{name}_pf_trades.csv", bk.closed); write_daily(OUT / f"{name}_pf_daily.csv", daily); V["per_coin_pf"] = per_coin(bk.closed)
        curves[(name, row, "cont")] = daily
        s, _, fd = fresh(v, row, YS, END); e["headline_2026_rebased_1000"] = s; curves[(name, row, "reb")] = fd
        sa, _, _ = fresh(v, row, RS, SPLIT); sb, _, _ = fresh(v, row, SPLIT, END); e["block_A_fresh_1000"] = sa; e["block_B_fresh_1000"] = sb
        fs, _, _ = fresh(v, row, RS, END); e["full_window_fresh_1000_p"] = dict(t_stat=fs["t_stat"], p_one_sided=fs["p_one_sided"], trades=fs["trades"])
        V["rows"][row] = e
    R["variants"][name] = V
holm_hold = holm({k: V["rows"]["pf"]["block_B_fresh_1000"]["p_one_sided"] for k, V in R["variants"].items()})
holm_full = holm({k: V["rows"]["pf"]["full_window_fresh_1000_p"]["p_one_sided"] for k, V in R["variants"].items()})
for k, V in R["variants"].items():
    b = V["rows"]["pf"]["block_B_fresh_1000"]; b2 = V["rows"]["pf2x"]["block_B_fresh_1000"]
    conds = dict(n_ge_100=bool(b["trades"] >= 100), t_gt_3=bool(b["t_stat"] is not None and b["t_stat"] > 3), net_gt_0=bool(b["net_usd"] > 0),
                 holm_p_lt_0_05=bool(holm_hold[k] < 0.05), pf2x_net_gt_0=bool(b2["net_usd"] > 0))
    V["gate_check_block_B"] = dict(conditions=conds, holm_adjusted_p=round(holm_hold[k], 6), raw_p=b["p_one_sided"],
        verdict="PASS (mechanical; NOT clean evidence, see disclosure)" if all(conds.values()) else ("FAIL (insufficient sample: n < 100)" if not conds["n_ge_100"] else "FAIL"))
    V["holm_adjusted_p_full_window_hindsight"] = round(holm_full[k], 6)
    V["clean_evidence"] = False
    if k.startswith(("V1", "V6")): V["note"] = "HOLDOUT-INFORMED: short-only choice came from a result seen on the full window incl. block B."
# charts
def xy(d): return [datetime.fromtimestamp(t, L.DEN) for t, _ in d], [e for _, e in d]
def deco(ax):
    ax.axvspan(datetime.fromtimestamp(RS, L.DEN), datetime.fromtimestamp(YS, L.DEN), color="grey", alpha=0.2, label="Dec 2025")
    ax.axvline(datetime.fromtimestamp(SPLIT, L.DEN), color="k", ls=":", label=f"70/30 split {L.iso(SPLIT)}"); ax.axhline(1000, color="grey", lw=0.5); ax.set_ylabel("USD")
for name in VARIANTS:
    fig, ax = plt.subplots(figsize=(11, 5.5))
    for row, st, lb in (("pf", "-", "pf taker, continuous from $1,000 on 2025-12-01"), ("pf", "--", "pf taker, 2026 rebased to $1,000 on 2026-01-01"), ("maker", "-", "maker 0.80% RT SENSITIVITY, continuous"), ("gross", ":", "gross, continuous")):
        d = curves[(name, row, "reb" if "rebased" in lb else "cont")]; x, y = xy(d); ax.plot(x, y, st, label=lb)
    deco(ax); ax.set_title(f"{name}: {VARIANTS[name]['desc']}\n{LABEL} — INTERIM through {L.iso(END)}", fontsize=9); ax.legend(fontsize=7); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / f"{name}.png", dpi=110); plt.close(fig)
fig, axs = plt.subplots(1, 2, figsize=(16, 6))
for name in VARIANTS:
    axs[0].plot(*xy(curves[(name, "pf", "cont")]), label=name); axs[1].plot(*xy(curves[(name, "pf", "reb")]), label=name)
axs[0].set_title("pf taker, continuous from $1,000 on 2025-12-01"); axs[1].set_title("pf taker, 2026 rebased to $1,000 on 2026-01-01")
for ax in axs: deco(ax); ax.legend(fontsize=6)
fig.suptitle(f"Fee-aware variants overlay — {LABEL} — INTERIM through {L.iso(END)}"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
R["runtime_s"] = round(time.time() - T0, 1)
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=str)); print("done", R["runtime_s"])
