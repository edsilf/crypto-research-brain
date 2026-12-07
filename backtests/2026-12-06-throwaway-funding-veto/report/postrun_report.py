"""POST-RUN REPORT writer (not part of the locked runner; run AFTER the single `run`, reads ONLY results.json and results/per-trade-flags.csv (the runner's own output) and SOL daily closes for the mood label; changes no number).
Appends the O3 post-lock conditions F1-F6 wording, results tables, a plain 'why it failed' line and the market-conditions split to results.md. Idempotent: refuses if the marker is present."""
import json, os, datetime as dt, pandas as pd, numpy as np
D = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); MD = os.path.join(D, "results.md"); R = json.load(open(os.path.join(D, "results.json"))); H = R["results"]["hyp"]
MARK = "## POST-RUN REPORT (added by report/postrun_report.py"; txt = open(MD).read(); assert MARK not in txt
nlog = R["n_cum_at_launch"]; fl = pd.read_csv(os.path.join(D, "results", "per-trade-flags.csv"))
def pc(x, nd=1): return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x*100:.{nd}f}%"
L = ["", "---", MARK + "; reads results.json, results/per-trade-flags.csv and SOL daily closes; no number above was changed) ", "",
     "### Conditions from Overseer 3 post-lock review 52b0e5ffe31b6cf1 (F1 to F6)",
     "- F1 Disclosures. The Helius pass: 85 too-active dev wallets (more than 3,000 signatures on the public RPC) were re-traced with the Helius free plan, label-blind, before any label opened; 66 wallets moved from unknown to measured (unknown for F1 went from 88 to 22; 16 devs stay incomplete past 60,000 signatures and 3 have no SOL-increasing transaction). Helius use was 4,970 calls in total, assumed at 1 credit per call and NOT checked on the Helius dashboard. The exclusion of very active wallets (public RPC 3,000 signatures; Helius 60,000) is a HINDSIGHT selection: activity is counted as of the pull date, after launch. The earlier '95' was the Dec 3 hindsight union on the old 376-dev sample, not a v2 count; v2 counts are in COUNTS-v2.json (F1 147, F2 9, VETO 152, unknown for F1 22).",
     f"- F2 G1 needs 100 flagged and 100 unflagged in the measured sample AND in the holdout. Holdout flagged is {H['VETO']['holdout']['flagged']} for VETO ({H['F1']['holdout']['flagged']} for F1, {H['F2']['holdout']['flagged']} for F2), under 100, so every row prints INSUFFICIENT SAMPLE (no verdict, no risk ratio as a claim). G1 was not lowered. Risk ratios in results.json are descriptive numbers only.",
     f"- F3 Unknown stays its own row: F1 {H['F1']['unknown_row']['count']}, F2 {H['F2']['unknown_row']['count']}, VETO {H['VETO']['unknown_row']['count']} ({pc(H['VETO']['unknown_row']['share'])} of the 565 traced devs; F2 and VETO are unknown when the funding chain is incomplete). Unknown is never counted clean; the VETO+UNKNOWN row (every unknown treated as flagged) is descriptive only.",
     f"- F4 DSR N read from PREREG-LOG at launch: N_log = {nlog} (not 371); N_log + own configs ({R['n_trials']}) = {nlog + R['n_trials']} (not 374). DSR is not applicable to a classification study (no return series); the N is printed because the log value moves with every set launched.",
     "- F5 What-if: NOT APPLICABLE (above): a classification study of launches, no position, no equity curve, no number invented.",
     "- F6 `bash run.sh run` was the first and only label read (results/RUN.LOCK); the label join happened only after the two-key guard and code-lock check passed.", ""]
vm = H["VETO"]["full"]; c = vm["confusion"]; ho = H["VETO"]["holdout"]; fi = H["VETO"]["first70"]
L += ["### Classification table (measured sample; positive = MELT label 'high' (high-risk); not-high = medium or low; INSUFFICIENT SAMPLE, so descriptive, no verdict)", "",
      "| flag | segment | measured n | flagged / unflagged | high-risk tokens flagged (TP) | not-high tokens wrongly flagged (FP) | high-risk missed (FN) | not-high correctly kept (TN) | base rate high | high rate flagged | high rate unflagged | risk ratio (95% CI) | placebo p | Holm p (m=3) | status |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for h in ("F1", "F2", "VETO"):
    for seg in ("full", "holdout", "first70"):
        v = H[h][seg]; cf = v["confusion"]; ci = v.get("rr_ci") or [None, None]
        hf = cf["tp"] / v["flagged"] if v["flagged"] else None; hu = cf["fn"] / v["unflagged"] if v["unflagged"] else None
        L.append(f"| {h} | {seg} | {v['n']} | {v['flagged']} / {v['unflagged']} | {cf['tp']} | {cf['fp']} | {cf['fn']} | {cf['tn']} | {pc(v['base_rate'])} | {pc(hf)} | {pc(hu)} | {v['risk_ratio']:.3f} ({ci[0]:.3f} to {ci[1]:.3f}) | {v.get('placebo_p') if v.get('placebo_p') is not None else 'n/a'} | {H[h]['holm_adj_p']:.3g} | INSUFFICIENT SAMPLE |")
L += ["", "Unknown rows (own row, never clean): " + "; ".join(f"{h}: {H[h]['unknown_row']['count']} devs, high rate after join {pc(H[h]['unknown_row']['high_rate_after_join'])}" for h in ("F1", "F2", "VETO")) + ".",
      f"VETO+UNKNOWN sensitivity (descriptive): {R['results']['descriptive']['VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)']['flagged']} flagged of {R['results']['descriptive']['VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)']['n']}, risk ratio {R['results']['descriptive']['VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)']['risk_ratio']:.3f}.",
      f"Rugs avoided vs good tokens wrongly flagged (VETO, full measured sample): {c['tp']} high-risk tokens flagged out of {c['tp']+c['fn']} high-risk in the sample ({pc(c['recall'])} recall); {c['fp']} not-high tokens flagged out of {c['fp']+c['tn']} ({pc(c['fpr'])} of the not-high tokens); precision {pc(c['precision'])} against a base rate of {pc(vm['base_rate'])}. 'Rug' here means the MELT label 'high', a post-migration rule, not a verified rug list.",
      "Trade metrics (win rate, total return, max drawdown, Sharpe, t) are NOT APPLICABLE: classification study, nothing trades. Before-and-after-fee and cheapest-five-venue tables are NOT APPLICABLE: no equity curve or trade P&L exists (DEX costs were not measured; money verdict BLOCKED).", ""]
# market conditions: SOL mood on mint day
s = pd.read_parquet(os.path.join(D, "..", "..", "raw", "history10y", "1d", "SOL.parquet")); s = s[~s.placeholder.astype(bool)]; s["day"] = pd.to_datetime(s.ts, unit="s").dt.date; s = s.set_index("day").c
def mood(day):
    d1 = day - dt.timedelta(days=1); d91 = day - dt.timedelta(days=91)
    if d1 not in s.index or d91 not in s.index: return "Unlabeled"
    r = s[d1] / s[d91] - 1; return "Rising" if r > .15 else "Falling" if r < -.15 else "Sideways"
fl["day"] = pd.to_datetime(fl.mint_ts, unit="s").dt.date; fl["mood"] = fl.day.map(mood); fl["month"] = pd.to_datetime(fl.mint_ts, unit="s").dt.strftime("%Y-%m")
m = fl[fl.k_veto.astype(bool)].copy(); m["high"] = m.label.eq("high")
def split(col):
    rows = ["| " + col + " | measured n | flagged | unflagged | high rate flagged | high rate unflagged | difference (flagged minus unflagged) |", "|---|---|---|---|---|---|---|"]
    for k, g in m.groupby(col):
        f = g[g.veto.astype(bool)]; u = g[~g.veto.astype(bool)]
        hf = f.high.mean() if len(f) else None; hu = u.high.mean() if len(u) else None
        rows.append(f"| {k} | {len(g)} | {len(f)} | {len(u)} | {pc(hf)} | {pc(hu)} | {'n/a' if hf is None or hu is None else f'{(hf-hu)*100:+.1f} points'} |")
    return rows
alld = fl.copy(); cnt = alld.mood.value_counts().to_dict()
L += ["### Why it failed (one line)",
      f"The flag does not separate bad from good launches: in this MELT sample {pc(vm['base_rate'])} of measured tokens are labelled high-risk, so the {vm['flagged']} flagged tokens are {pc(c['tp']/vm['flagged'])} high-risk against {pc(c['fn']/vm['unflagged'])} of the {vm['unflagged']} unflagged (risk ratio {vm['risk_ratio']:.2f}, interval {vm['rr_ci'][0]:.2f} to {vm['rr_ci'][1]:.2f}, placebo p {vm['placebo_p']:.2f}); the holdout tilts the other way ({ho['risk_ratio']:.2f}) and the first 70% tilts below 1 ({fi['risk_ratio']:.2f}), so the direction is not stable, and the holdout has only {ho['flagged']} flagged (needs 100). {H['VETO']['unknown_row']['share']*100:.0f}% of devs have no complete funding chain, so the measured sample is {vm['n']} of 565. Nothing here supports using the flag.", "",
      "### Market conditions (hindsight labels, REGIME-RULE view 1 on SOL: trailing 90-day move of SOL's Coinbase daily close up to the day before the mint; Rising > +15%, Sideways within +/-15%, Falling < -15%)",
      "Mood labels of all 565 traced devs' mint days: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) + ". Measured VETO sample only, split by mint-day mood and by mint month:", ""] + split("mood") + [""] + split("month") + [
      "", "The split tables count 246 measured devs against 245 in the main table: one measured dev has no label row in the join and is dropped by the runner but kept in this file. Fees are not mood-split: a classification study has no trade P&L. Cells under about 30 tokens are noise and are shown only so nothing is hidden.", ""]
open(MD, "w").write(txt.rstrip("\n") + "\n" + "\n".join(L) + "\n"); print("appended", len(L))
