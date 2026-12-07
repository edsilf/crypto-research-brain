"""REPORT-ONLY addendum for WINTER-2 (not locked code, reads saved results-train/holdout.json and per-trade CSVs only; no prices, no strategy run).
DSR at 340 is recomputed from the saved sr, T, skew, kurt and group var_sr with the same formula as round-2 stats.dsr."""
import json, math, sys, hashlib
from pathlib import Path
import pandas as pd, scipy.stats as sps
B = Path(__file__).resolve().parent.parent
R = {b: json.load(open(B / f"results-{b}.json")) for b in ("train", "holdout")}
names = list(R["train"]["variants"]); DCA = [n for n in names if "DCA" in n or "FIBGAP" in n]
f = lambda x, d=5: "not measured" if x is None else f"{x:.{d}f}"
def dsr_at(p, N, var_sr):
    if p is None or p.get("dsr") is None and "skew" not in p: return None
    g = 0.5772156649015329
    sr0 = 0.0 if N <= 1 else math.sqrt(max(var_sr, 0)) * ((1 - g) * sps.norm.ppf(1 - 1 / N) + g * sps.norm.ppf(1 - 1 / (N * math.e)))
    den = 1 - p["skew"] * p["sr"] + (p["kurt"] - 1) / 4 * p["sr"] ** 2
    return None if den <= 0 else float(sps.norm.cdf((p["sr"] - sr0) * math.sqrt(p["T"] - 1) / math.sqrt(den)))
out = []; A = out.append
A("\n---\n# REPORT ADDENDUM (report-only; built by report/build_addendum.py from the saved results JSON; locked code untouched)\n")
A(f"Runs: train --cum-trials {R['train']['n_cum']} (highest on PREREG-LOG when it launched 13:34 MST), holdout --cum-trials {R['holdout']['n_cum']} (highest on PREREG-LOG at its 13:56 MST launch; the log gained N_CUM 371 from shorts-futures between the two launches), final {R['holdout']['n_cum']}. Review prefix passed to the guard: 23af8ccf (the 8-hex prefix both clearance rows quote). The first attempt with the 16-hex prefix 23af8ccfdb220ec1 was REFUSED by the guard (Lead Brain row quotes only 23af8ccf in its description/note); nothing was read or written. Binance.US taker (BINANCEUS-FEES, sha f4f003b1...): BUS_BASE_TAKER_PCT 0.02% (BUS_TT = 2 x 0.02% + the Kraken measured spread RT; BUS_TT_2X = 2 x that).\n")
A("## 1. Headline table per block (Kraken pass/fail row = primary cost)\nTrading rows: trades, win rate, total return and max drawdown of the $1,000 book, daily Sharpe x sqrt(365), cluster t (14-day clusters for 1d, 7-day for 4h). DCA rows: pairs, share of pairs with g > 0 (win rate), total return on invested and max drawdown of the marked X book ($100 per coin-month), MONTHLY Sharpe of the X book (not annualised), month-cluster t of paired g. Labels in the last column per C1/C2/C4.\n")
A("| block | variant | n | win rate | total return | max DD | Sharpe | t (clusters) | label |\n|---|---|---|---|---|---|---|---|---|")
lab = lambda n, nn: ("INSUFFICIENT SAMPLE (no verdict)" if nn < 100 else ("DCA TIMING STUDY" if n in DCA else "R:R-NON-COMPLIANT SCREEN" if "COMP" not in n else "SCREEN"))
for b in ("train", "holdout"):
    for n in names:
        v = R[b]["variants"][n]
        if n in DCA:
            s = v["stats"]; X = v["book"]["pf"]["X"]
            A(f"| {b} | {n} | {s['n']} | {f(s['win'],4)} | {f(X['ret_on_invested'],4)} | {f(X['max_dd'],4)} | {f(X['sharpe_monthly'],3)} (monthly) | {f(s['t'],2)} ({s['n_clusters']}) | {lab(n,s['n'])}; DCA TIMING STUDY |".replace("DCA TIMING STUDY; DCA TIMING STUDY","DCA TIMING STUDY"))
        else:
            s = v["rows"]["pf"]; bk = v["book"]["pf"]
            A(f"| {b} | {n} | {s['n']} | {f(s.get('win'),4)} | {f(bk['total_return'],4)} | {f(bk['max_dd'],4)} | {f(v.get('sharpe_ann365_pf'),2)} | {f(s.get('t'),2)} ({s.get('n_clusters')}) | {lab(n,s['n'])} |")
A("\n## 2. DCA paired differences against M1 (same coin, same month, 00:00 UTC day-1 buy; g = ln(P_M1/P_X); positive g = X bought cheaper)\n")
A("| block | variant | pairs | mean g | median g | 95% CI of mean g (month-cluster bootstrap) | t | g=0 pairs | X return on invested | M1 return on invested | delta | X monthly Sharpe | M1 monthly Sharpe |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for b in ("train", "holdout"):
    for n in DCA:
        v = R[b]["variants"][n]; s = v["stats"]; bk = v["book"]["pf"]; ci = v["bootstrap"]["ci95"]
        A(f"| {b} | {n} | {s['n']} | {f(s['mean'])} | {f(s['median'])} | [{f(ci[0])}, {f(ci[1])}] | {f(s['t'],2)} | {s['ties_zero']} | {f(bk['X']['ret_on_invested'],4)} | {f(bk['M1']['ret_on_invested'],4)} | {f(bk['delta_ret_on_invested'],4)} | {f(bk['X']['sharpe_monthly'],3)} | {f(bk['M1']['sharpe_monthly'],3)} |")
A("\nBTC/ETH/SOL secondary (mean g, pairs): " + "; ".join(f"{b} {n.split('-',2)[2]} {f(R[b]['variants'][n]['BTC_ETH_SOL']['mean'],5)} ({R[b]['variants'][n]['BTC_ETH_SOL']['n']})" for b in ("train","holdout") for n in DCA) + "\n")
A("## 3. Controls (1,000 draws, one-sided p), Holm (m = 10), DSR, PBO\nDSR columns: at the run's cumulative count, at 340, 330 and 10 (340 recomputed from saved sr/T/skew/kurt/group var_sr, same formula as round-2 stats.dsr). Per C4, no control p-value is quoted as evidence for a block with n < 100 (shown as 'n<100: not quoted'). PBO (CSCV, S = 16) is per group: DCA set and TRADING set.\n")
A("| block | variant | controls p (primary first) | Holm p | DSR cum (N) | DSR 340 | DSR 330 | DSR 10 | gates passed | PBO (group) |\n|---|---|---|---|---|---|---|---|---|---|")
for b in ("train", "holdout"):
    ss = R[b]["set"]
    for n in names:
        v = R[b]["variants"][n]; per = ss["per"][n]; g = "DCA" if n in DCA else "TRADING"; var = ss["groups"][g]["var_sr"]
        nn = v["stats"]["n"] if n in DCA else v["rows"]["pf"]["n"]
        ps = v["ctrl_ps"]; prim = v["primary"]
        ctl = "n<100: not quoted" if nn < 100 else "; ".join(f"{k}{'*' if k==prim else ''} {ps[k]:.4f}" for k in ps)
        d = lambda x: "not measured" if x is None else f"{x:.4f}"
        A(f"| {b} | {n} | {ctl} | {'n<100: not quoted' if nn<100 else f(ss['holm_adj'][n],4)} | {d(per['dsr_cum'].get('dsr'))} (N={ss['n_trials_cum']}) | {d(dsr_at(per['dsr_cum'],340,var))} | {d(per['dsr_ref330'].get('dsr'))} | {d(per['dsr_set10'].get('dsr'))} | {sum(1 for k,x in per['gates'].items() if k!='passed' and x)}/7 | {g} {f(ss['groups'][g]['pbo']['pbo'],4)} |")
A("\n(* = primary control.) Gate letters per variant and block are in the Gates section above.\n")
A("## 4. Cost rows (Kraken primary + Binance.US sensitivity)\nTrading: mean net return on equity per trade and book total return per cost row: GROSS, KRK pass/fail (primary; max(2 x 0.80% + measured spread, 0.70%)), KRK 2x, KRK maker (0.80% + spread, sensitivity), BUS_TT, BUS_TT_2X. DCA: paired g is identical on every row (both legs pay the same percentage); the book return on invested per row is shown for X.\n")
rows = [("gross","GROSS"),("pf","KRK pass/fail (primary)"),("pf2x","KRK 2x"),("maker","KRK maker"),("bus","BUS_TT"),("bus2x","BUS_TT_2X")]
A("| block | variant | " + " | ".join(l for _, l in rows) + " |\n|---|---|" + "---|" * len(rows))
for b in ("train", "holdout"):
    for n in names:
        v = R[b]["variants"][n]
        if n in DCA: A(f"| {b} | {n} | " + " | ".join(f"X ret {f(v['book'][k]['X']['ret_on_invested'],4)}; g {f(v['stats']['mean'],5)}" for k,_ in rows) + " |")
        else: A(f"| {b} | {n} | " + " | ".join(f"mean {f(v['rows'][k].get('mean'),5)}; book {f(v['book'][k]['total_return'],4)}; t {f(v['rows'][k].get('t'),2)}" for k,_ in rows) + " |")
# C6 extras
A("\n## 5. Report items C1 to C7 (conditions of Overseer 3's review 23af8ccfdb220ec1, accepted by Lead Brain) and paperwork\n")
tr = {b: R[b]["variants"] for b in R}
rk = {}
for n in ("W2-D-RANK-TOP3", "W2-D-RANK-TOP5"):
    ds = []
    for b in ("train", "holdout"):
        d = pd.read_csv(B / "results" / n / f"per-trade-{b}.csv"); ds.append(d["entry_utc"].min())
    rk[n] = ds
A("- **C1 R:R label.** W2-C-FW-STRONG, W2-C-FW-PHI, W2-D-RANK-TOP3 and W2-D-RANK-TOP5 carry: R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned reward = projected move >= 3% vs 5% stop). This replaces the code's 'engine R:R check passes trivially' wording above. No variant passed, so the 'not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross' line is stated for completeness only.")
A("- **C2 DCA label.** W2-A-DCA-PHASE and W2-B-FIBGAP-13/21/34/55 carry: DCA TIMING STUDY: per-buy stop and 0.5% risk sizing not modelled; paired g is cost-invariant. Any pass would be a timing finding for the recurring-buys track, not the trading path.")
A(f"- **C3 DSR.** Train N = {R['train']['n_cum']} (log max at its launch), holdout and final N = {R['holdout']['n_cum']} (log max at the holdout launch; the log rose from 359 to 371 between the two). The train/holdout N differ for that reason; DSR at 340, 330 and 10 are in section 3. No de-duplication of twin or overlapping sets.")
cnt = lambda b, n: (tr[b][n]["stats"]["n"] if n in DCA else tr[b][n]["rows"]["pf"]["n"])
ins = [f"{n} ({b}: {cnt(b,n)})" for b in ("train","holdout") for n in names if cnt(b,n) < 100]
A("- **C4 Insufficient sample.** Blocks under 100 observations read INSUFFICIENT SAMPLE (no verdict): " + "; ".join(ins) + ". Never a fail of Winter, no p-value from them quoted as evidence. W2-C-FW-STRONG has 102 (train) and 240 (holdout), so the registered verdict logic gives FAIL; it carries UNDERPOWERED-BY-COUNT (Appendix A: 240 needed) and its train count is only just above 100.")
A("- **C5 FW notes.** W2-C-FW-STRONG and W2-C-FW-PHI: controls not power-tested on a planted cycle (self-test checks detection only); registered full-cycle hold captures little of a stationary cycle by construction (planted: full 0.0218 vs half 0.0375 gross mean); a fail is a fail of the registered hold only.")
A("- **C6 Headers and extras.** BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it. The mixed Block A, split-move and SURVIVORSHIP tags are in the header above. Historical Kraken spread = one 2026-12-03 snapshot (proxy) used for every year.")
A(f"  - First RANK trade entry (UTC; first ranking date itself was not saved separately, so this is the first TRADE after ranking began; counts only): TOP3 {rk['W2-D-RANK-TOP3'][0]}; TOP5 {rk['W2-D-RANK-TOP5'][0]}.")
v = tr["train"]["W2-A-DCA-PHASE"]; h = tr["holdout"]["W2-A-DCA-PHASE"]
A(f"  - DCA-PHASE day-7 fallback share (1 - share of coin-months where the rule qualified): train {1-v['share_qualified']:.4f} ({v['n_months_qualified']} qualified coin-months), holdout {1-h['share_qualified']:.4f} ({h['n_months_qualified']} qualified). Pairs with g = 0 exactly (day-1 buys and any equal fills): train {v['stats']['ties_zero']}, holdout {h['stats']['ties_zero']}.")
A("- **C7 Twin / overlap and paperwork.**")
A("  - RANK-TOP3/TOP5, DCA-PHASE and FW-STRONG/FW-PHI: same spectral rule as WINTER-CYCLE (0 of 13 CANDIDATE, read before this prereg); not independent confirmation. W2-E-COMP-4h: phi-designs zigzag pivots.")
A("  - No variant is a CANDIDATE, so the Holm-over-23 (WINTER-CYCLE 13 + WINTER-2 10) requirement for a RANK pass is not triggered (not computed).")
A("  - SOURCES.md is now `references/SOURCES.md` sha256 " + hashlib.sha256(Path('<brain-root>/references/SOURCES.md').read_bytes()).hexdigest() + " (332 lines at this report). The Dec 5 Winter section header is on line 306 (lines 306-314 as cited in the PREREG); line 332 now names the WINTER-2 set (added after the lock; the dated SOURCES line C7 asked Brain Architect for exists).")
A("  - PREREG header-time fix: the PREREG header says 'Written 12:20-12:45 MST'; the file was locked and logged at 12:22 MST (sha c854a44b...). The log row and sha govern. PREREG.md is locked and unchanged.")
A("  - decisions.md carries '2026-12-05 12:14 MST - WINTER-2 approved (the Owner) [logged 13:14]' (decisions.md sha256 " + hashlib.sha256(Path('<brain-root>/decisions.md').read_bytes()).hexdigest() + " at this report).")
A("  - Firecrawl approval cited in SOURCES line 306 (t328u/t329u): Lead Brain to confirm or deny; not verified by me. No scraped content enters the run.")
print("\n".join(out))
