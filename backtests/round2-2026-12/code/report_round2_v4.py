"""Round 2 REPORTING ADDENDUM (written and locked while the train run was running, before any result was read).
The locked driver (run_round2.py) saves controls, p-values, Holm, cluster t and slices, but not the trade lists or daily series, and it does not compute DSR, PBO or the G1-G6 gates.
This script: (1) re-executes ONLY the primary books (no controls) with the same locked code and Amendment-4 config. That is deterministic, with no parameter change, and it checks that pass/fail-row n and mean equal results-<block>.json exactly. (2) Computes the pre-registered DSR (n_trials 9 and 76, var of Sharpe across the 9 block series), PBO (CSCV S=16 over the 9 series), and gates G1-G6 (P-veto: FILTER-PASS bar, Amendment 2 D3).
(3) Computes descriptive stats: win rate, net $ and %, max drawdown, daily Sharpe, per coin, and slices across both blocks. (4) Writes results.json, results.md and charts. Usage: report_round2_v4.py train|final"""
import sys, json, math
import round2_v4  # noqa: F401  (must be first)
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import common_v2 as C, engine as E, variants as V, pipeline as PL, stats as ST
BASE = Path(__file__).resolve().parent.parent
LABEL = {"W-4h": "INFORMATION-ONLY", "W-1d": "INFORMATION-ONLY", "W-1w": "SCREEN", "F-4h": "INFORMATION-ONLY", "F-1d": "INFORMATION-ONLY", "F-1w": "INFORMATION-ONLY", "P-4h": "SCREEN", "P-1d": "SCREEN", "P-veto": "SCREEN (RESEARCH-ONLY; mechanics-checked, effect untested; feeds no S1 decision)"}
POWER = {"W-1d": "UNDERPOWERED-BY-COUNT", "W-1w": "UNDERPOWERED-BY-COUNT", "F-1d": "UNDERPOWERED-BY-COUNT", "F-1w": "UNDERPOWERED-BY-COUNT", "P-1d": "AT-RISK"}
SURV = "SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results)"
MIXED = "Block A mixed: 2022-23 seen, pre-2022 not verified"
cost = E.CostModel.from_csv(BASE / "data-snapshot-10y" / "aux" / "kraken_touch_spread_2026-12-03.csv")
mkt = E.Market.from_snapshot()

def f(x, d=6):
    return "not measured" if x is None or (isinstance(x, float) and not math.isfinite(x)) else (f"{x:.{d}f}" if isinstance(x, float) else str(x))

def book(name, block, row):
    t0, t1 = E.block_bounds(block); return E.run_book(mkt, PL.signals_for(mkt, name), t0, t1, row, cost)

def pveto_gated(block):
    t0, t1 = E.block_bounds(block); sigs = V.s1_signals(mkt, elig_from=C.TRAIN_START)
    R = E.run_book(mkt, sigs, t0, t1, "pf", cost, mode="signal"); d = R.scored().reset_index(drop=True)
    v = PL.veto_label(mkt, d) if len(d) else np.array([], bool)
    return d, v, R

def daily_from_trades(d, t0, t1, bank=1000.0):
    idx = [int(x.strftime("%Y%m%d")) for x in pd.date_range(pd.Timestamp(str(E.day_of(t0))), pd.Timestamp(str(E.day_of(t1 - 1))), freq="D")]
    s = pd.Series(0.0, index=idx)
    if len(d):
        pnl = d.groupby([E.day_of(int(t) - 1) for t in d.exit_t]).net.sum() / bank; k = pnl.index.intersection(s.index); s.loc[k] += pnl.loc[k]
    return s

def maxdd_from_equity(eq):
    if len(eq) == 0: return None
    e = np.asarray(eq, float); pk = np.maximum.accumulate(e); return float(((e - pk) / pk).min())

def desc(trades, daily, equity=None, bank=1000.0):
    d = trades[trades.scored] if len(trades) else trades
    sr = float(daily.mean() / daily.std(ddof=1)) if len(daily) > 2 and daily.std(ddof=1) > 0 else None
    eqc = np.asarray([e for _, e in equity]) if equity is not None and len(equity) else (bank * (1 + daily).cumprod().values if len(daily) else np.array([]))
    return dict(n=int(len(d)), win_rate=(float((d.net > 0).mean()) if len(d) else None), net_usd=(float(d.net.sum()) if len(d) else None),
                net_pct_of_1000=(float(d.net.sum() / bank * 100) if len(d) else None), mean_ret_on_eq=(float(d.ret_on_eq.mean()) if len(d) else None),
                max_drawdown_pct=(None if maxdd_from_equity(eqc) is None else maxdd_from_equity(eqc) * 100), sharpe_daily=sr, sharpe_annualised_sqrt365=(sr * math.sqrt(365) if sr is not None else None),
                days=int(len(daily)))

def per_coin(trades):
    d = trades[trades.scored] if len(trades) else trades
    if not len(d): return {}
    g = d.groupby("coin"); return {c: dict(n=int(len(x)), win_rate=float((x.net > 0).mean()), net_usd=float(x.net.sum()), mean_ret_on_eq=float(x.ret_on_eq.mean())) for c, x in g}

def block_report(block):
    res = json.load(open(BASE / f"results-{block}.json")); t0, t1 = E.block_bounds(block); out = {}; series = {}; trades_all = {}
    for name in PL.VARS[:-1]:
        r = res["variants"][name]; Rpf = book(name, block, "pf"); d = Rpf.trades_df(); daily = Rpf.daily_returns(); series[name] = daily; trades_all[name] = d
        sc = Rpf.scored(); n_chk = int(len(sc)); m_chk = float(sc.ret_on_eq.mean()) if len(sc) else None
        consistent = (n_chk == r["rows"]["pf"]["n"]) and ((m_chk is None and r["rows"]["pf"]["mean"] is None) or (m_chk is not None and r["rows"]["pf"]["mean"] is not None and m_chk == r["rows"]["pf"]["mean"]))
        R2 = book(name, block, "pf2x"); d2 = R2.scored()
        o = dict(label=(LABEL[name] if block == "train" else "INFORMATION-ONLY (Block B fully seen)"), power_flag=POWER.get(name, "ok"), consistency_with_driver=consistent,
                 pf=desc(d, daily, Rpf.equity), pf2x=dict(n=int(len(d2)), net_usd=(float(d2.net.sum()) if len(d2) else None), mean_ret_on_eq=(float(d2.ret_on_eq.mean()) if len(d2) else None)),
                 rows_means={k: v["mean"] for k, v in r["rows"].items()}, cluster_t=r["rows"]["pf"]["t"], n_clusters=r["rows"]["pf"]["n_clusters"], trade_t=r["rows"]["pf"]["trade_t"],
                 ctrl_ps=r["ctrl_ps"], holm12=res["holm12"][name], holm9_report_only=res["holm9_report_only"][name], bootstrap=r.get("bootstrap"),
                 btc_eth_sol=r["BTC_ETH_SOL"], ex_lowerbound8=r["ex_lowerbound8"], skips=r["skips"], open_at_end=r["open_at_end"], per_coin=per_coin(d),
                 right_censored_or_open=int(len(Rpf.open_at_end)), gap_overlap_excluded=(int((~d.scored).sum()) if len(d) else 0))
        out[name] = o
    d, v, Rs = pveto_gated(block); g = d[~v] if len(d) else d; series["P-veto"] = daily_from_trades(g, t0, t1); trades_all["P-veto"] = g
    pv = res["variants"]["P-veto"]
    out["P-veto"] = dict(label=(LABEL["P-veto"] if block == "train" else "INFORMATION-ONLY (Block B fully seen); RESEARCH-ONLY; mechanics-checked, effect untested"), power_flag="ok",
                         consistency_with_driver=(int(len(d)) == pv["pf"]["n"] and int(v.sum()) == pv["pf"]["n_vetoed"]),
                         signal_level=pv["pf"], D_2x=pv["D_2x"], holm12=res["holm12"]["P-veto"], holm9_report_only=res["holm9_report_only"]["P-veto"],
                         gated_series=desc(g, series["P-veto"]), ungated_series=desc(d, daily_from_trades(d, t0, t1)), rc_rerun=res.get("pveto_rc", {}).get(block), per_coin_gated=per_coin(g))
    M = np.column_stack([series[n].reindex(series["W-4h"].index).fillna(0.0).values for n in PL.VARS])
    srs = [float(x.mean() / x.std(ddof=1)) if x.std(ddof=1) > 0 else 0.0 for x in M.T]; vsr = float(np.var(srs, ddof=1))
    pbo = ST.pbo_cscv(M)
    for i, n in enumerate(PL.VARS):
        x = M[:, i]; d9 = ST.dsr(x, 9, vsr); d76 = ST.dsr(x, 76, vsr); out[n]["dsr9"] = d9["dsr"]; out[n]["dsr76"] = d76["dsr"]; out[n]["daily_sharpe_for_dsr"] = d9["sr"]
        if n != "P-veto":
            o = out[n]; gg = ST.gates(dict(n=o["pf"]["n"], t=o["cluster_t"], mean_pf=o["rows_means"]["pf"], mean_2x=o["rows_means"]["pf2x"], p_holm12=o["holm12"], ctrl_ps=o["ctrl_ps"], dsr76=d76["dsr"]))
            o["gates"] = {k: bool(v) for k, v in gg.items()}
        else:
            s = out[n]["signal_level"]; D = s.get("D"); D2 = out[n]["D_2x"]
            gg = {"n_vetoed>=100": (s.get("n_vetoed") or 0) >= 100, "t_D<=-3": s.get("t_D") is not None and s["t_D"] <= -3, "holm12<0.05": out[n]["holm12"] < 0.05,
                  "D<0_pf_and_2x": D is not None and D < 0 and D2 is not None and D2 < 0, "shift_p<=0.05": s.get("p_shift") is not None and s["p_shift"] <= 0.05}
            gg["passed"] = all(gg.values()); out[n]["gates"] = gg
    meta = dict(block=block, t0=t0, t1=t1, var_sharpe_across_9=vsr, pbo=pbo, n_trials_dsr=(9, 76))
    return out, meta, series, trades_all

def verdict(name, o, block):
    g = o["gates"]; lab = o["label"]
    if name == "P-veto":
        s = o["signal_level"]
        core = f"FILTER {'PASS' if g['passed'] else 'FAIL'} (signal-level): vetoed {s.get('n_vetoed')}, D {f(s.get('D'))}, t_D {f(s.get('t_D'),3)} ({s.get('n_clusters')} clusters), perm p {f(s.get('p_perm'))}, shift p {f(s.get('p_shift'))}, Holm12 {f(o['holm12'])}"
        return f"{name} [{lab}] {core}; {SURV}; {MIXED if block=='train' else 'Block B fully seen'}"
    fails = [k for k, v in g.items() if k != "passed" and not v]
    words = []
    for k in fails:
        if k.startswith("G3"): words.append("not robust to cost doubling" if (o["rows_means"]["pf"] or 0) > 0 else "net <= 0 at pass/fail cost (and not robust to cost doubling)")
        elif k.startswith("G5"): words.append("failed G5 (not every control p <= 0.05)")
        else: words.append("failed " + k)
    st = "PASS (best status: candidate, viewed window, forward confirmation required)" if g["passed"] else "FAIL: " + "; ".join(words)
    if block != "train": st = ("info-only: gates would be met" if g["passed"] else "info-only: " + "; ".join(words))
    if lab.startswith("INFORMATION-ONLY") and g["passed"] and block == "train": st = "information-only pass: no weight; forward or paper confirmation required (paper only with the Owner’s approval)"
    b = o["btc_eth_sol"]
    return (f"{name} [{lab}; {o['power_flag']}] {st}. n {o['pf']['n']}, mean net/trade on equity {f(o['rows_means']['pf'])}, cluster t {f(o['cluster_t'],3)} ({o['n_clusters']} clusters), Holm12 {f(o['holm12'])}, DSR76 {f(o['dsr76'])}; "
            f"BTC/ETH/SOL: n {b['n']}, mean {f(b['mean'])}, t {f(b['t'],3)} ({b['n_clusters']} clusters); {SURV}; {MIXED if block=='train' else 'Block B fully seen'}")

def slices_all(trA, trB):
    out = {}
    for n in trA:
        d = pd.concat([x for x in (trA[n], trB.get(n, pd.DataFrame())) if len(x)], ignore_index=True) if (len(trA[n]) or len(trB.get(n, []))) else pd.DataFrame()
        res = {}
        for nm, lo in (("full_ten_years", C.WINDOW_START), ("2022_2027", 1641020400), ("2026_only", 1767250800)):
            x = d[(d.fill_t >= lo) & (d.fill_t < C.END_EXCL) & d.scored] if len(d) else d
            res[nm] = dict(n=int(len(x)), win_rate=(float((x.net > 0).mean()) if len(x) else None), net_usd=(float(x.net.sum()) if len(x) else None), mean_ret_on_eq=(float(x.ret_on_eq.mean()) if len(x) else None))
        out[n] = res
    return out

def chart(series, block, tag):
    fig, ax = plt.subplots(figsize=(11, 6))
    for n, s in series.items():
        idx = pd.to_datetime([str(i) for i in s.index]); ax.plot(idx, 1000 * (1 + s.values).cumprod(), label=n, lw=1)
    ax.set_title(f"Round 2 {tag} - pass/fail cost row, $1,000 book per variant (P-veto: gated signal-level, fixed $1,000 ref). BACKTEST ONLY"); ax.set_ylabel("$"); ax.legend(fontsize=8); ax.grid(alpha=.3)
    p = BASE / "charts" / f"equity-{block}.png"; fig.tight_layout(); fig.savefig(p, dpi=110); plt.close(fig); return str(p)

def write_md(rep, path, final):
    L = ["# Round 2 results (BACKTEST ONLY: no paper, no live, no orders, no funds)", ""]
    L += ["Label rules: nothing is 'confirmed'. Block B is INFORMATION-ONLY (fully seen). Every verdict line carries the survivorship tag and the Block A note. Any 2x-gate failure reads 'not robust to cost doubling'. A single passing control is never a pass (G5 needs every control).", ""]
    for blk in (["train", "holdout"] if final else ["train"]):
        if blk not in rep["blocks"]: continue
        B = rep["blocks"][blk]; L += [f"## Block {'A (train)' if blk=='train' else 'B (holdout, INFORMATION-ONLY)'}", "", f"PBO (CSCV, S=16, {B['meta']['pbo']['n_splits']} splits, 9 series): {f(B['meta']['pbo']['pbo'])}; var of daily Sharpe across 9 = {f(B['meta']['var_sharpe_across_9'],8)}", ""]
        L += ["| variant | label | power | n | win | net $ | net % | maxDD % | Sharpe d (ann.) | cluster t (clusters) | p primary | p random | p shuffle | p time-shift | Holm12 | DSR9 / DSR76 | 2x mean | gates |", "|" + "---|" * 18]
        for n in PL.VARS[:-1]:
            o = B["variants"][n]; p = o["pf"]; c = o["ctrl_ps"]
            L.append(f"| {n} | {o['label']} | {o['power_flag']} | {p['n']} | {f(p['win_rate'],4)} | {f(p['net_usd'],2)} | {f(p['net_pct_of_1000'],3)} | {f(p['max_drawdown_pct'],3)} | {f(p['sharpe_daily'],5)} ({f(p['sharpe_annualised_sqrt365'],3)}) | {f(o['cluster_t'],3)} ({o['n_clusters']}) | {f(c.get('primary_placebo'))} | {f(c.get('random_entry'))} | {f(c.get('shuffle'))} | {f(c.get('time_shift')) if 'time_shift' in c else 'n/a'} | {f(o['holm12'])} | {f(o['dsr9'])} / {f(o['dsr76'])} | {f(o['rows_means']['pf2x'])} | {'PASS' if o['gates']['passed'] else 'FAIL'} |")
        L += ["", "Verdicts:"] + ["- " + x for x in B["verdicts"]] + [""]
        pv = B["variants"]["P-veto"]; L += [f"P-veto (signal-level, RESEARCH-ONLY; mechanics-checked, effect untested; feeds no S1 decision): {json.dumps(pv['signal_level'], default=str)}; D_2x {f(pv['D_2x'])}; gated series {json.dumps(pv['gated_series'], default=str)}; RC re-run (UTC calendar years) {json.dumps(pv['rc_rerun'], default=str)}", ""]
        L += ["Per-coin (pass/fail row, scored trades):", ""]
        for n in PL.VARS[:-1]:
            pc = B["variants"][n]["per_coin"]; L.append(f"- {n}: " + ("; ".join(f"{c} n {v['n']} win {v['win_rate']:.4f} net ${v['net_usd']:.2f}" for c, v in sorted(pc.items())) if pc else "no trades"))
        L.append("")
    if final and "slices" in rep:
        L += ["## Slices (Block A + Block B trades, by entry fill time; descriptive, no p-values)", "", "| variant | full ten years n / win / net $ | 2022-2027 n / win / net $ | 2026 n / win / net $ |", "|---|---|---|---|"]
        for n, s in rep["slices"].items():
            L.append("| " + n + " | " + " | ".join(f"{s[k]['n']} / {f(s[k]['win_rate'],4)} / {f(s[k]['net_usd'],2)}" for k in ("full_ten_years", "2022_2027", "2026_only")) + " |")
        L.append("")
    L += ["## Disclosures (O3 clearance condition 4)", "- Split history: Amendment 3 used 2024-01-01 00:00 UTC (Monday rule); Amendment 4 moved it to 2024-01-01 17:00 UTC at 14:16 MST, after the ten-year lookback outcomes (DCA, B&H, strategies 13:33-13:40 MST) existed. Those are different strategies; the move is 17 h.",
          "- Frozen end 2026-12-04 07:00 UTC, before the 2027-01-01 cap: Block B is 29.5% of the span, not 30%.",
          "- 1,307 short placeholder 1h bars (and 1 daily) kept as served; suspensions removed (XRP 2021-01-19..2023-07-13, BCH 2018-11-15..20).",
          "- RC re-run years are UTC calendar years. 2017-2019 universe is thin (4 to 8 coins). Survivorship bias inflates results.",
          "- Underpowered variants (W-1d, W-1w, F-1d, F-1w) are reported as UNDERPOWERED-BY-COUNT, not as failed edges; P-1d AT-RISK.",
          "- Errata: Amendment 4 sec 6.2 '23 of 1,000' = 22 of 1,000 (p 0.022977); Amendment 3 70% date string wrong (epoch right); parity files carry 'Amendment-3 (2024-01-01)' labels while the cut is 17:00 UTC; Amendment 4 header says 14:20, logged 14:16; Appendix A/count_signals.py use UNDERPOWERED-CONFIRMED and 245 (superseded by Appendix B, 240).",
          "- The locked driver ran single-process (one core). Descriptive stats, DSR, PBO and gates come from this reporting addendum (deterministic re-execution of the primary books, checked equal to the driver output).", ""]
    Path(path).write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    mode = sys.argv[1]; rep = {"blocks": {}, "config": dict(window_start=C.WINDOW_START, split=C.SPLIT, end_excl=C.END_EXCL, snapshot=str(C.SNAP))}
    blocks = ["train"] if mode == "train" else ["train", "holdout"]; trs = {}
    for blk in blocks:
        o, meta, series, tr = block_report(blk); vds = [verdict(n, o[n], blk) for n in PL.VARS]
        rep["blocks"][blk] = dict(variants=o, meta=meta, verdicts=vds, chart=chart(series, blk, "Block A (train)" if blk == "train" else "Block B (holdout, info-only)")); trs[blk] = tr
    if mode == "final": rep["slices"] = slices_all(trs["train"], trs["holdout"])
    name = "results-train-report" if mode == "train" else "results"
    json.dump(rep, open(BASE / f"{name}.json", "w"), indent=1, default=str); write_md(rep, BASE / f"{name}.md", mode == "final")
    print("\n".join(v for b in rep["blocks"].values() for v in b["verdicts"]))
