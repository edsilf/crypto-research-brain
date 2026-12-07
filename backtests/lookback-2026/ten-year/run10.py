"""Ten-year lookback (Amendment 5, sha in PREREG-LOG): 8 frozen strategies + lump-sum B&H. hindsight lookback, NOT a gate pass.
python run10.py -> results.json, bh_results10.json, charts/, outputs/ (rebuildable from data/ = engine view of raw/history10y)."""
import os, sys, json, csv, time
from pathlib import Path
from datetime import datetime, timedelta
from multiprocessing import Pool
HERE = Path(__file__).resolve().parent
os.environ["LB_RUN_START"] = "2017-01-01"; os.environ["LB_DATA"] = str(HERE / "data")
sys.path[:0] = [str(HERE.parent), str(HERE)]
import numpy as np, pandas as pd
from scipy import stats as ST
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import lookback as L, bh10
OUT = HERE / "outputs"; CH = HERE / "charts"; OUT.mkdir(exist_ok=True); CH.mkdir(exist_ok=True)
T0 = time.time(); END = L.latest_end(); RS = L.RUN_START; SPLIT = 1704128400   # fixed 2024-01-01 17:00 UTC
AM = dict(file="ten-year/AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md", sha256="3ea453ed10188a07d4410f9cc87ba033a11dc0911b19493be309b2f819c10ac7")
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
YEARS = {str(y): (L.den(y, 1, 1), min(L.den(y + 1, 1, 1), END)) for y in range(2017, 2027)}
SL = {**{f"y{y}": v for y, v in YEARS.items()}, "full_run": (RS, END), "y2022_2027": (L.den(2022, 1, 1), END), "y2026": (L.den(2026, 1, 1), END),
      "dec2025_onward": (L.den(2025, 12, 1), END), "pre2022_unseen": (RS, L.den(2022, 1, 1)), "block_A": (RS, SPLIT), "block_B": (SPLIT, END)}
FRESH = {"pf": [k for k in SL if k != "full_run"], "maker": [k for k in SL if k != "full_run"], "pf2x": ["block_A", "block_B", "pre2022_unseen"], "gross": [f"y{y}" for y in YEARS] + ["y2022_2027"]}
GATE_BLOCKS = ("block_B", "block_A", "pre2022_unseen")
d1 = L.s1_signals(); d2 = L.s2_data()
def sim(v, row, a, b):
    if v["strat"] == "s1": bk, daily, marks = L.run_s1(d1, a, b, row, v["sides"], v["opt"]); return bk, daily, None
    bk, daily, marks, weeks = L.run_s2(d2, a, b, row, True, v["opt"]); return bk, daily, weeks
def pval(t, n): return None if (t is None or n < 3) else float(ST.t.sf(t, n - 1))
def per_coin(trades):
    r = {}
    for t in trades:
        if t["gap_overlap"]: continue
        x = r.setdefault(t["sym"], dict(coin=t["sym"], trades=0, net_usd=0.0, gross_usd=0.0, first_entry_mst=L.iso(t["entry_ts"])))
        x["trades"] += 1; x["net_usd"] += t["net_usd"]; x["gross_usd"] += t["gross_usd"]
    return sorted([dict(x, net_usd=round(x["net_usd"], 4), gross_usd=round(x["gross_usd"], 4)) for x in r.values()], key=lambda x: -x["net_usd"])
def write_trades(path, trades):
    keys = ["sym","side","entry_mst","entry","stop","target","notional","exit_mst","exit","reason","gross_usd","cost_usd","net_usd","eq_entry","ret_on_eq","equity_after","gap_overlap"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore"); w.writeheader()
        for r in trades: w.writerow(dict(r, entry_mst=L.iso(r["entry_ts"]), exit_mst=L.iso(r["exit_ts"])))
def write_daily(path, daily, a):
    with open(path, "w") as f:
        f.write("day_end_mst,equity_usd\n"); f.write(f"{L.iso(a)},1000.000000\n"); [f.write(f"{L.iso(t)},{e:.6f}\n") for t, e in daily]
def run_one(name):
    v = STRATS[name]; V = dict(desc=v["desc"], rows={}); curves = {}
    for row in ("pf", "pf2x", "maker", "gross"):
        bk, daily, weeks = sim(v, row, RS, END)
        cont = {k: L.stats(bk.closed, daily, L.eq_at(daily, a) if a > RS else L.BANK, a, b) for k, (a, b) in SL.items()}
        cont["full_run"]["p_one_sided"] = pval(cont["full_run"]["t_stat"], cont["full_run"]["trades"])
        e = dict(continuous_slices=cont, open_at_end=len(bk.open), skips=bk.skips); curves[(row, "cont")] = daily
        if weeks is not None:
            e["weeks_ranked"] = len(weeks); e["weeks_insufficient_universe"] = sum(1 for w in weeks if not w["picks"])
            e["first_week_with_picks_utc"] = next((w["rank_utc"] for w in weeks if w["picks"]), None)
        if row == "pf":
            write_trades(OUT / f"{name}_pf_trades.csv", bk.closed); write_daily(OUT / f"{name}_pf_daily.csv", daily, RS)
            V["per_coin_pf_ten_year_continuous"] = per_coin(bk.closed)
        fr = {}
        for k in FRESH[row]:
            a, b = SL[k]; fb, fd, _ = sim(v, row, a, b); s = L.stats(fb.closed, fd, L.BANK, a, b)
            s["open_at_end"] = len(fb.open); s["p_one_sided"] = pval(s["t_stat"], s["trades"]); fr[k] = s
            if row == "pf" and k in ("y2022_2027", "y2026"):
                V[f"per_coin_pf_fresh_{k}"] = per_coin(fb.closed); curves[(row, k)] = fd; write_daily(OUT / f"{name}_pf_fresh_{k}_daily.csv", fd, a)
        e["fresh_1000"] = fr; V["rows"][row] = e
    print(name, round(time.time() - T0, 1), flush=True)
    return name, V, curves
def holm(ps):
    items = sorted([(p if p is not None else 1.0, k) for k, p in ps.items()]); m = len(items); out = {}; run = 0.0
    for i, (p, k) in enumerate(items): run = max(run, min(1.0, (m - i) * p)); out[k] = run
    return out
if __name__ == "__main__":
    with Pool(4) as pool: res = pool.map(run_one, list(STRATS))
    starts = pd.read_csv("<brain-root>/raw/history10y/coin-start-dates.csv")
    susp = pd.read_csv(HERE / "data" / "suspensions.csv")
    R = dict(headline=f"TEN-YEAR LOOKBACK — {LABEL}", status="INTERIM until data covers to 2027-01-01", run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
             amendment=AM, window=dict(run_start=L.iso(RS), end_exclusive=L.iso(END), split_fixed=L.iso(SPLIT), split_utc="2024-01-01 17:00 UTC",
                                       slices={k: [L.iso(a), L.iso(b)] for k, (a, b) in SL.items()}),
             disclosure="S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12 and were run on 2022-01-01..2026-12-04 (five-year). Block B (2024-01-01 onward) is CONTAMINATED; block A includes seen 2022-2023; pre2022_unseen (2017-2021) is the least-contaminated line. Universe is a 2026 snapshot (heavy survivorship in early years). Kraken spread proxy is the 2026-12-03 snapshot for all years.",
             cost_rows=dict(pf="Kraken taker pass/fail (MAIN)", pf2x="2x hurdle", maker="maker 0.80% RT + spread proxy: SENSITIVITY ONLY", gross="no costs"), n_trials=len(STRATS),
             options="NOT MEASURED (Deribit terms; no data pulled)", coin_start_dates=starts.to_dict("records"), suspensions_removed=susp.to_dict("records"), strategies={})
    curves = {}
    for name, V, c in res: R["strategies"][name] = V; curves.update({(name,) + k: d for k, d in c.items()})
    fam = {blk: holm({k: V["rows"]["pf"]["fresh_1000"][blk]["p_one_sided"] for k, V in R["strategies"].items()}) for blk in GATE_BLOCKS}
    fam["full_run"] = holm({k: V["rows"]["pf"]["continuous_slices"]["full_run"]["p_one_sided"] for k, V in R["strategies"].items()})
    for k, V in R["strategies"].items():
        V["gate_check"] = {}
        for blk in GATE_BLOCKS:
            b = V["rows"]["pf"]["fresh_1000"][blk]; b2 = V["rows"]["pf2x"]["fresh_1000"][blk]
            c = dict(n_ge_100=bool(b["trades"] >= 100), t_gt_3=bool(b["t_stat"] is not None and b["t_stat"] > 3), net_gt_0=bool(b["net_usd"] > 0),
                     holm_p_lt_0_05=bool(fam[blk][k] < 0.05), pf2x_net_gt_0=bool(b2["net_usd"] > 0))
            V["gate_check"][blk] = dict(conditions=c, raw_p=b["p_one_sided"], holm_adjusted_p=round(fam[blk][k], 6),
                verdict="PASS (mechanical)" if all(c.values()) else ("FAIL (insufficient sample: n < 100)" if not c["n_ge_100"] else "FAIL"),
                contamination={"block_B": "CONTAMINATED holdout (2024+ seen in the five-year run)", "block_A": "includes seen 2022-2023", "pre2022_unseen": "least-contaminated (2017-2021 not seen before)"}[blk])
        V["holm_adjusted_p_full_window_context"] = round(fam["full_run"][k], 6)
        if k.startswith(("V1", "V6")): V["note"] = "Short-only choice is holdout-informed."
    # ---- B&H ----
    sol0 = int(L.load("1h", "SOL").ts.min()); dd = datetime.fromtimestamp(sol0, L.DEN).date() + timedelta(days=1)
    SOLS = int(datetime(dd.year, dd.month, dd.day, tzinfo=L.DEN).timestamp())
    BHA = {"BTC": (["BTC"], RS), "ETH": (["ETH"], RS), "SOL": (["SOL"], SOLS), "basket": (["BTC", "ETH", "SOL"], SOLS), "basket_btceth": (["BTC", "ETH"], RS)}
    BH = dict(plan="Amendment 5 (ten-year B&H, C3 in DCA reports)", run_at=R["run_at"], window_end=L.iso(END),
              starts={a: dict(effective_start=L.iso(s), note=("window start" if s == RS else f"first full America/Denver day after first Coinbase SOL-USD hourly bar {L.iso(sol0)}")) for a, (_, s) in BHA.items()}, books={})
    bhcurves = {}
    for k, (a, b) in SL.items():
        BH["books"][k] = {}
        for asset, (sy, s0) in BHA.items():
            a2 = max(a, s0); BH["books"][k][asset] = {}
            for row in ("pf", "maker", "gross"):
                x = bh10.book(sy, a2, b, row) if a2 < b else None
                if x is not None and row == "pf" and k in ("full_run", "y2022_2027", "y2026", "pre2022_unseen", "block_A", "block_B"):
                    bhcurves[(asset, k)] = x["daily"]; write_daily(OUT / f"BH_{asset}_{k}_pf_daily.csv", x["daily"], a2)
                BH["books"][k][asset][row] = "not measured (asset starts after window end)" if x is None else {q: w for q, w in x.items() if q != "daily"}
                if x is not None and a2 > a: BH["books"][k][asset][row]["effective_start_note"] = f"starts {L.iso(a2)} (asset start), not {L.iso(a)}"
    (HERE / "bh_results10.json").write_text(json.dumps(BH, indent=1, default=str)); R["bh"] = BH
    # ---- charts ----
    def xy(d): return [datetime.fromtimestamp(t, L.DEN) for t, _ in d], [e for _, e in d]
    BHC = {"BTC": "#c47b00", "ETH": "#4a6fa5", "SOL": "#7a4ea3", "basket": "#222222", "basket_btceth": "#2e7d4f"}
    def deco(ax, a=RS):
        if SPLIT > a: ax.axvline(datetime.fromtimestamp(SPLIT, L.DEN), color="k", ls=":", label="70/30 split 2024-01-01 17:00 UTC"); ax.axvspan(datetime.fromtimestamp(SPLIT, L.DEN), datetime.fromtimestamp(END, L.DEN), color="orange", alpha=0.07, label="block B (contaminated holdout)")
        if a < L.den(2022, 1, 1): ax.axvspan(datetime.fromtimestamp(a, L.DEN), datetime.fromtimestamp(L.den(2022, 1, 1), L.DEN), color="green", alpha=0.05, label="pre-2022 (unseen)")
        ax.axhline(1000, color="grey", lw=0.5); ax.set_ylabel("USD")
    for name in STRATS:
        fig, ax = plt.subplots(figsize=(13, 5.5))
        for row, st, lb in (("pf", "-", "pf taker (MAIN), continuous from $1,000 on 2017-01-01"), ("maker", "-", "maker SENSITIVITY, continuous"), ("gross", ":", "gross, continuous")):
            ax.plot(*xy(curves[(name, row, "cont")]), st, lw=1, label=lb)
        ax.plot(*xy(curves[(name, "pf", "y2022_2027")]), "--", label="pf, fresh $1,000 at 2022-01-01"); ax.plot(*xy(curves[(name, "pf", "y2026")]), "--", label="pf, fresh $1,000 at 2026-01-01")
        ax.set_yscale("log"); deco(ax); ax.set_title(f"{name}: {STRATS[name]['desc']}\nTEN-YEAR {LABEL} — INTERIM through {L.iso(END)} (log scale)", fontsize=9); ax.legend(fontsize=7)
        fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / f"{name}.png", dpi=110); plt.close(fig)
    fig, axs = plt.subplots(1, 3, figsize=(22, 6.5))
    for i, (k, ttl) in enumerate((("cont", "continuous from $1,000 on 2017-01-01"), ("y2022_2027", "fresh $1,000 at 2022-01-01"), ("y2026", "fresh $1,000 at 2026-01-01"))):
        for name in STRATS: axs[i].plot(*xy(curves[(name, "pf", k)]), lw=0.9, label=name)
        bk = {"cont": "full_run"}.get(k, k)
        for asset in BHC:
            if (asset, bk) in bhcurves: axs[i].plot(*xy(bhcurves[(asset, bk)]), "--", color=BHC[asset], lw=1.4, label=f"B&H {asset}" + (" (from SOL start)" if asset in ("SOL", "basket") and bk in ("full_run",) else ""))
        axs[i].set_yscale("log"); axs[i].set_title(f"pf taker, {ttl}", fontsize=9); deco(axs[i], SL[bk][0]); axs[i].legend(fontsize=6)
    fig.suptitle(f"Ten-year overlay with lump-sum B&H (dashed) — {LABEL} — INTERIM through {L.iso(END)} (log scale)"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
    R["runtime_s"] = round(time.time() - T0, 1); (HERE / "results.json").write_text(json.dumps(R, indent=1, default=str)); print("done", R["runtime_s"], flush=True)
