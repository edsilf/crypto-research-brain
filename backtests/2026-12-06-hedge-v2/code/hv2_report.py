"""Post-run report writer for HEDGE v2: reads results/results-train.json, results-holdout.json and per-trade CSVs; writes results.md (R1 sec 6-7).
Run ONLY after the one holdout. Every number is read from the result files; nothing is computed from outside them except sums and grouping.
Usage: python3 code/hv2_report.py"""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
import os
HV = Path(os.environ.get("HV2_ROOT") or Path(__file__).resolve().parent.parent)
LABEL = ("NOT EXECUTABLE BY the Owner, research only. FUNDING: paid-only (no funding received), OKX rates as proxy for paid funding. Rates of 2026-12-06 applied to 2022-2026 (assumption); "
         "one 2% liquidation charge, not stacked; opening/rollover at the Pro-range top; 1h swap high as index proxy (OKX swap, not CF Benchmarks); conversion order-of-preference page not fetched; assumption.")
def pct(x): return "n/a" if x is None else f"{x*100:.2f}%"
def f2(x): return "n/a" if x is None else f"{x:.2f}"
def f3(x): return "n/a" if x is None else f"{x:.3f}"
def usd(x): return "n/a" if x is None else (f"${x:,.2f}" if x >= 0 else f"-${abs(x):,.2f}")
def tbl(head, rows): return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])

def block_section(name, J, trades):
    V = J["variants"]; S = J["set"]; m = J["meta"]; out = [f"## {name}: block {time.strftime('%Y-%m-%d', time.gmtime(m['block'][0]))} to {time.strftime('%Y-%m-%d', time.gmtime(m['block'][1]))} (UTC)",
        f"DSR n_trials = {m['dsr_n_trials']} (raise-only, read from the log at launch). Holm m = {S['holm_m']}. Every control p-value: bar-level permutation ignores volatility clustering; the circular-shift control is the clustering-preserving check. {LABEL}", ""]
    h = ["variant", "segments", "win rate", "after-fee return", "before-fee return", "max DD", "Sharpe", "cluster t", "trade t", "unhedged same-sleeve return / MDD", "d_MDD (A / B / worse)", "verdict"]
    rows = []
    for v, r in V.items():
        g = S["gates"][v]; gr = r["rows"]["GROSS_before_fee"]
        rows.append([v, r["n"], pct(r["win_rate"]), pct(r["total_return"]), pct(gr["total_return"]), pct(r["max_dd"]), f2(r["sharpe_ann"]), f2(r["t_cluster"]), f2(r["t_trade"]),
                     f"{pct(r['unhedged_total'])} / {pct(r['unhedged_mdd'])}", f"{pct(r['d_mdd_A'])} / {pct(r['d_mdd_B'])} / {pct(r['d_mdd_worse'])}", g["verdict"]])
    out += [tbl(h, rows), ""]
    out += ["### Gates (G1 n>=100, G2 cluster t>3, G3 2x cost mean>0, G4 Holm p<=0.05, G5 all controls p<=0.05, G6 DSR>=0.95, G7 PBO<=0.5, G8 d_MDD>0 under the worse order)", ""]
    rows = []
    for v, r in V.items():
        g = S["gates"][v]; rows.append([v] + ["met" if g[k] else "not met" for k in ("G1_n", "G2_t>3", "G3_2x>0", "G4_holm<=0.05", "G5_controls", "G6_dsr>=0.95", "G7_pbo<=0.5", "G8_dmdd_worse_order>0")]
                                         + [f3(S["holm_adj"][v]), f3(S["dsr"].get(v)), ", ".join(f"{k} {f3(p)}" for k, p in r["ctrl_p"].items())])
    out += [tbl(["variant", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "Holm adj p", "DSR", "control p"], rows), "", f"PBO: {S['pbo']}", ""]
    out += ["### Sensitivity rows (descriptive; none feeds a gate): funding modes, support-article margin rates, Binance.US spot sleeve, order B conversion", ""]
    rows = []
    for v, r in V.items():
        for k, x in r["rows"].items(): rows.append([v, k, x["n"], pct(x["win_rate"]), f3(x["mean"]), pct(x["total_return"]), pct(x["max_dd"]), pct(x["d_mdd"]), usd(x["net_usd"])])
        b = r["order_B"]; rows.append([v, "CONVERSION_ORDER_B_lowest_fee_first", b["n"], "n/a", f3(b["mean"]), pct(b["total_return"]), pct(b["max_dd"]), pct(b["d_mdd"]), "n/a"])
    out += [tbl(["variant", "row", "segments", "win rate", "mean seg net frac", "return", "max DD", "d_MDD", "segment net USD"], rows), ""]
    out += ["### Exits, realised losses above 0.5% of equity, conversions, exposure, refused signal-hours", ""]
    rows = []
    for v, r in V.items():
        c = r["ctr"]; rows.append([v, json.dumps(r["reasons"]), r["loss_gt_0p5pct"], json.dumps(r["loss_gt_0p5pct_reasons"]), r["loss_gt_0p55pct"], int(c["conv_events"]), f2(c["conv_fee_total"]), f2(c["leftover_deficiency"]),
                                   f3(c["max_gross"]), int(c["hours_gt_1x"]), f"size {int(c['skip_size'])}, cash {int(c['skip_cash'])}, max-open {int(c['skip_max_open'])}, day-block {int(c['skip_day_block'])}, no-bar {int(c['skip_no_bar'])}",
                                   "orders identical (no conversion occurred)" if r["orders_identical"] else "orders differ"])
    out += [tbl(["variant", "exit reasons", "segments losing >0.5% equity (literal)", "of those by reason", "losing >0.55% (beyond the margin-fee allowance)", "conversions", "conversion fees $", "leftover deficiency $", "max gross ratio", "hours >1.0x", "refused signal-hours", "HV4"], rows), ""]
    out += ["### Five-venue table (spot sleeve repriced on the same segment log; hedge leg stays on Kraken margin / PF; jurisdiction-usable venues ranked by taker fee, then venues not confirmed for the Owner’s jurisdiction)", "",
            "Kraken stays the pass/fail venue. The Binance.US row is a full fee and net row, labelled 'status per owner'; it prices the spot sleeve only (shorts, margin and perps are not available to the Owner on Binance.US) and is never used for selection or as a gate.", ""]
    vs = next(iter(V.values()))["venues"]; mt = sorted([x for x in vs if x["jurisdiction"].startswith("yes")], key=lambda x: x["taker"])[:5]; nmt = sorted([x for x in vs if not x["jurisdiction"].startswith("yes")], key=lambda x: x["taker"])
    order = [x["venue"] for x in mt] + [x["venue"] for x in nmt]
    rows = []
    for v, r in V.items():
        d = {x["venue"]: x for x in r["venues"]}
        rows.append([v, "hedged"] + [usd(d[o]["hedged"]) if d[o]["hedged"] is not None else "not computed: conversion occurred" for o in order])
        rows.append([v, "unhedged same-sleeve"] + [usd(d[o]["unhedged"]) for o in order]); rows.append([v, "full buy-and-hold"] + [usd(d[o]["buy_hold"]) for o in order])
    def lab(x, i):
        s = f"{x['venue']} ({x['taker']*100:.3f}%)"
        if x["venue"].startswith("Binance.US"): s += " [status per owner]"
        return f"#{i} {s}" if i else s + " [the Owner’s jurisdiction not confirmed, unranked]"
    out += [tbl(["variant", "book"] + [lab(x, i + 1) for i, x in enumerate(mt)] + [lab(x, 0) for x in nmt], rows), "",
            "Values are what a starting $1,000 is worth at the block end after the venue's spot fee (2 x taker + the coin's measured Kraken spread, no 0.70% floor) with the Kraken margin/PF cost on the hedge leg.", ""]
    # market-conditions split
    out += ["### Market-conditions split (descriptive, no gate)", ""]
    T = trades
    if len(T):
        T = T.copy(); T["trend_l"] = T.trend.map({1: "above 200d mean", -1: "below 200d mean", 0: "not available"})
        for key, ttl in (("year", "by calendar year of entry"), ("trend_l", "by the coin's trend state at entry"), ("reason", "by exit reason")):
            g = T.groupby(["variant", key]).agg(n=("net", "size"), win=("net", lambda s: (s > 0).mean()), mean_net=("ret", "mean"), sum_net=("net", "sum"), hours=("hours", "sum")).reset_index()
            rows = [[r.variant, getattr(r, key), r.n, pct(r.win), f"{r.mean_net:.4f}", usd(r.sum_net), int(r.hours)] + (["n < 10, descriptive"] if r.n < 10 else [""]) for r in g.itertuples()]
            out += [f"{ttl}:", tbl(["variant", key, "segments", "win rate", "mean seg net frac", "sum net USD", "hedged hours", "note"], rows), ""]
    yrs = []
    for v, r in V.items():
        ts = pd.to_datetime(np.array(r["daily_ts"]), unit="s", utc=True); eh = np.array(r["daily_eq"]); eu = np.array(r["daily_eq_unhedged"])
        for y in sorted(set(ts.year)):
            k = np.flatnonzero(ts.year == y); k = np.arange(max(k[0] - 1, 0), k[-1] + 1)
            if len(k) < 3: continue
            def mdd_(e): pk = np.maximum.accumulate(e); return float(((e - pk) / pk).min())
            yrs.append([v, int(y), pct(eh[k[-1]] / eh[k[0]] - 1), pct(eu[k[-1]] / eu[k[0]] - 1), pct(mdd_(eh[k]) - mdd_(eu[k]))])
    out += ["hedged vs unhedged same-sleeve by calendar year of the block (daily marks):", tbl(["variant", "year", "hedged return", "unhedged return", "d_MDD in year"], yrs), ""]
    return out

def whatif_section(J):
    out = ["## What if I had started: $1,000 (HV3), holdout run only", "",
           f"Trailing windows start at Denver midnight on 2025-12-06 (1y), 2024-06-06 (2.5y), 2021-12-06 (5y), 2016-12-06 (10y) and end at the latest close in the registered data, 2026-12-04 00:00 MST (END_EXCL 2026-12-04 07:00 UTC). 5y and 10y: NOT APPLICABLE (no history before 2022-01-17), not back-filled. {LABEL}", ""]
    V = J["variants"]; rows = []
    for v, r in V.items():
        for lab, w in r["whatif"].items():
            if w["status"] != "ok": rows.append([v, lab, w["start"], "NOT APPLICABLE"] + ["n/a"] * 6); continue
            rows.append([v, lab, w["start"], w["n_segments"], usd(w["before_fee"]["hedged"]), usd(w["after_fee"]["hedged"]), usd(w["before_fee"]["unhedged"]), usd(w["after_fee"]["unhedged"]),
                         usd(w["before_fee"]["buy_hold"]), usd(w["after_fee"]["buy_hold"])])
    out += [tbl(["variant", "window", "start", "segments", "hedged before fees", "hedged after fees", "unhedged same-sleeve before", "unhedged after", "full buy-and-hold before", "full buy-and-hold after"], rows), "",
            "Venue columns (hedged / unhedged / buy-and-hold, after the venue's spot fee; Binance.US = 'status per owner', spot sleeve only, never a gate):", ""]
    vs = next(iter(V.values()))["venues"]; mt = sorted([x["venue"] for x in vs if x["jurisdiction"].startswith("yes")], key=lambda n: next(y["taker"] for y in vs if y["venue"] == n))[:5]
    nmt = [x["venue"] for x in sorted(vs, key=lambda x: x["taker"]) if not x["jurisdiction"].startswith("yes")]
    rows = []
    for v, r in V.items():
        for lab, w in r["whatif"].items():
            if w["status"] != "ok": continue
            d = {x["venue"]: x for x in w["venues"]}
            for book, key in (("hedged", "hedged"), ("unhedged", "unhedged"), ("buy-and-hold", "buy_hold")):
                rows.append([v, lab, book] + [usd(d[o][key]) if d[o][key] is not None else "not computed: conversion occurred" for o in mt + nmt])
    out += [tbl(["variant", "window", "book"] + [f"#{i+1} {o}" + (" [status per owner]" if o.startswith("Binance.US") else "") for i, o in enumerate(mt)] + [o + " [the Owner’s jurisdiction not confirmed]" for o in nmt], rows), ""]
    return out

def main():
    R = HV / "results"; tr = json.loads((R / "results-train.json").read_text()); ho = json.loads((R / "results-holdout.json").read_text())
    tt = pd.read_csv(R / "per-trade-train.csv") if (R / "per-trade-train.csv").stat().st_size > 5 else pd.DataFrame()
    th = pd.read_csv(R / "per-trade-holdout.csv") if (R / "per-trade-holdout.csv").stat().st_size > 5 else pd.DataFrame()
    md = ["# HEDGE v2 results (SCREEN): stopped, risk-sized short hedge inside a 1x book, four-mood NERVOUS / FREE FALL", "",
          f"Written {time.strftime('%Y-%m-%d %H:%M %Z')} from results/results-train.json and results/results-holdout.json (one train, one holdout). Prereg R1 sha {ho['meta']['prereg_r1_sha']}, R2 sha {ho['meta']['prereg_r2_sha']}, base prefix {ho['meta']['base_prefix']}, review prefix {ho['meta']['review']}, CODE-HASHES sha {ho['meta']['code_hashes_sha']}.",
          f"Status ceiling: CANDIDATE (SCREEN), viewed window, forward confirmation required. Block B is information-only. NOT EXECUTABLE BY the Owner, research only. A pass needs Block A AND Block B and 100+ segments in each. Segment counts below 100 read INSUFFICIENT SAMPLE (no verdict); the v1 counts (HG-FF BTC 23, ETH 25, SOL 39, BASKET 87) made that likely and the table shows the actual counts.", ""]
    md += block_section("Block A (train)", tr, tt) + block_section("Block B (holdout)", ho, th) + whatif_section(ho)
    (HV / "results.md").write_text("\n".join(md) + "\n"); print("wrote", HV / "results.md")
if __name__ == "__main__": main()
