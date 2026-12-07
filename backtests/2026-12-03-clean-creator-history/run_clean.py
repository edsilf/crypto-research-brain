"""Clean-creator-history test on MELT. Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, datetime as dt, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "_shared"))
from stats_utils import *; from results_base import make_base; import cost_rules as cr
from scipy import stats
GR = os.path.join(HERE, "..", "2026-12-03-rug-deployer-graveyard", "data", "label.csv")
tok = pd.read_parquet(os.path.join(HERE, "..", "_shared", "token_table.parquet")); lab = pd.read_csv(GR)
df = tok.merge(lab, left_on="mint", right_on="mint_address"); df = df[df.dev.notna()].sort_values(["mint_ts", "mint"]).reset_index(drop=True)
n = len(df); cut_i = int(0.7 * n); ins = np.arange(n) < cut_i; hold = ~ins
high0 = (df.label == "high").values
dev = pd.factorize(df.dev)[0].astype(np.int64); mt = df.mint_ts.values.astype(np.float64); mg = df.mig_ts.values.astype(np.float64)
BIG = 1e11
order = np.lexsort((mt, dev)); keys = dev[order] * BIG + mt[order]; dev_s = dev[order]; jurisdiction_s = mt[order]
start = np.searchsorted(keys, dev_s * BIG, side="left")
pos = np.searchsorted(keys, dev_s * BIG + (jurisdiction_s - 86400.0), side="right")   # priors: same dev, mint_ts <= this mint_ts - 24h
npr_s = pos - start
def flags(high, strict_mig=False):
    h_s = high[order].astype(np.int64); ch = np.concatenate([[0], np.cumsum(h_s)])
    nh_s = ch[pos] - ch[start]
    npr = np.zeros(n, int); nh = np.zeros(n, int); npr[order] = npr_s; nh[order] = nh_s
    return npr, nh
npr, nh = flags(high0)
# diagnostic leakage: priors whose migration (label window) ends after this token's mint
def label_leak_share():
    # per token: any prior (mint_ts<=mint-24h) with mig_ts+1200 > mint_ts
    bad = 0; tot = 0
    for d_, g in pd.DataFrame(dict(d=dev, mt=mt, mg=mg)).groupby("d"):
        if len(g) < 2: continue
        a = g.mt.values; b = g.mg.values
        for i in range(len(g)):
            m = a <= a[i] - 86400
            if m.any(): tot += 1; bad += int((b[m] + 1200 > a[i]).any())
    return bad, tot
leak_bad, leak_tot = label_leak_share()
UNK = npr == 0; ROT = nh >= 1
def clean(k): return (npr >= k) & (nh == 0)
week = ((mt - mt.min()) // (7 * 86400)).astype(int)
r_lo, r_hi = np.percentile(df.return_ratio[ins], [1, 99]); lnr = np.log1p(df.return_ratio.clip(r_lo, r_hi).values)
cut = np.quantile(df.top10_raw_pct[ins].fillna(df.top10_raw_pct[ins].median()), [1/3, 2/3]); terc = np.digitize(df.top10_raw_pct.fillna(df.top10_raw_pct[ins].median()), cut)
def compare(mask, A, B, label):
    m = mask & (A | B); a = A[m]; p = high0[m]
    rA = p[a].mean() if a.sum() else float("nan"); rB = p[~a].mean() if (~a).sum() else float("nan")
    rr, lo, hi = lift_ci(a, p)   # RR of high given A vs given B(~A within m)
    mhT = mantel_haenszel(a, p, terc[m]); mhW = mantel_haenszel(a, p, week[m])
    wt = welch_t(lnr[m][a], lnr[m][~a]) if a.sum() > 1 and (~a).sum() > 1 else float("nan")
    return dict(label=label, n_A=int(a.sum()), n_B=int((~a).sum()), high_rate_A=float(rA), high_rate_B=float(rB), rr=rr, rr_lo=lo, rr_hi=hi, mh_terc=mhT, mh_week=mhW,
                gross_mean_ln_A=float(lnr[m][a].mean()) if a.sum() else float("nan"), gross_mean_ln_B=float(lnr[m][~a].mean()) if (~a).sum() else float("nan"), gross_welch_t_A_vs_B=wt)
res = {}
for k in (1, 2, 3):
    res[f"CLEAN_{k}_vs_UNKNOWN"] = {sp: compare(mk, clean(k), UNK, f"CLEAN_{k} vs UNKNOWN [{sp}]") for sp, mk in (("first70", ins), ("holdout30", hold), ("all", np.ones(n, bool)))}
res["ROTTEN_vs_UNKNOWN"] = {sp: compare(mk, ROT, UNK, f"ROTTEN vs UNKNOWN [{sp}]") for sp, mk in (("first70", ins), ("holdout30", hold), ("all", np.ones(n, bool)))}
res["CLEAN_2_vs_ROTTEN"] = {sp: compare(mk, clean(2), ROT, f"CLEAN_2 vs ROTTEN [{sp}]") for sp, mk in (("first70", ins), ("holdout30", hold))}
# placebo: permute high within week, recompute flags; statistic = holdout rate(CLEAN_2) - rate(UNKNOWN); and first70
rng = np.random.default_rng(20261203); NP = 500
def stat(h, mask):
    pn, ph = flags(h); A = (pn >= 2) & (ph == 0); B = pn == 0
    mA = mask & A; mB = mask & B
    return (h[mA].mean() - h[mB].mean()) if mA.sum() and mB.sum() else np.nan
obs_h = stat(high0, hold); obs_i = stat(high0, ins)
grp = [np.where(week == w)[0] for w in np.unique(week)]; ph_h = []; ph_i = []
for _ in range(NP):
    h = high0.copy()
    for ix in grp: h[ix] = high0[rng.permutation(ix)]
    ph_h.append(stat(h, hold)); ph_i.append(stat(h, ins))
ph_h = np.array(ph_h); ph_i = np.array(ph_i)
p_hold = float((np.sum(ph_h <= obs_h) + 1) / (NP + 1)); p_ins = float((np.sum(ph_i <= obs_i) + 1) / (NP + 1))
# monthly walk-forward style: CLEAN_2 vs UNKNOWN high-rate difference by month
month = pd.to_datetime(mt, unit="s", utc=True).strftime("%Y-%m")
wf = {}
for m_ in sorted(set(month)):
    mk = month == m_; c = compare(mk, clean(2), UNK, m_); wf[m_] = dict(n_clean=c["n_A"], n_unknown=c["n_B"], rate_clean=c["high_rate_A"], rate_unknown=c["high_rate_B"])
H = res["CLEAN_2_vs_UNKNOWN"]["holdout30"]
crit = dict(c1_holdout_clean2_ge_100=H["n_A"] >= 100, c2_rr_ci_upper_lt_1=bool(H["rr_hi"] < 1), c3_mh_terc_ci_upper_lt_1=bool(H["mh_terc"][2] < 1), c4_placebo_p_lt_0p01=bool(p_hold < 0.01))
passed = all(crit.values())
base_rate_hold = float(high0[hold].mean())
now = dt.datetime.now().astimezone().isoformat()
def f3(x): return "n/a" if x is None or x != x else f"{x:.3f}"
md = ["# Results — does a clean creator history mean anything? (MELT, veto/measurement only)", f"Run: {now}", "",
      "**Hypothesis:** tokens whose dev wallet has >=2 earlier tokens, none high-risk (CLEAN_2), have a lower high-risk rate than first-time devs (UNKNOWN). Marino et al. 2602.14860 report that creator history adds nothing; this checks it on MELT.",
      "**Source note:** `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` (CLEAN leg); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      f"**Data:** MELT (git-disl/MELT, CC BY-NC 4.0): {n} migrated pump.fun tokens with a dev wallet and label, mint dates {ts_date(mt.min())} to {ts_date(mt.max())}; split by mint time 70/30 (cut {ts_date(mt[cut_i])}); no parameter was fitted.",
      "**Venue:** DEX (Solana pump.fun to Raydium). **cost_model:** binding rule 2026-12-03 22:20 — DEX pass/fail = max(measured all-in, 2%/side), also at 2x (4%/side); measured components (swap fee, priority/gas, tips, MEV, slippage) are NOT available, so no net result is counted; return figures are GROSS and labelled so. CEX rows (Binance.US/Kraken/Coinbase): not applicable (unlisted tokens).", "**Rerun:** `bash run.sh`", "",
      f"Population: UNKNOWN (no prior token >=24h earlier) {int(UNK.sum())}; CLEAN_1 {int(clean(1).sum())}; CLEAN_2 {int(clean(2).sum())}; CLEAN_3 {int(clean(3).sum())}; ROTTEN (>=1 high-risk prior) {int(ROT.sum())}. Base high-risk rate: first70 {high0[ins].mean():.3f}, holdout {base_rate_hold:.3f}.", "",
      "## High-risk rate by history group", "| comparison | n A | n B | high-risk rate A | rate B | risk ratio A/B (95% CI) | MH OR by top10 tercile (95% CI) | MH OR by week (95% CI) | gross mean ln(1+ret) A / B | gross Welch t |", "|---|---|---|---|---|---|---|---|---|---|"]
for k, d in res.items():
    for sp, c in d.items():
        md.append(f"| {c['label']} | {c['n_A']} | {c['n_B']} | {f3(c['high_rate_A'])} | {f3(c['high_rate_B'])} | {f3(c['rr'])} ({f3(c['rr_lo'])}-{f3(c['rr_hi'])}) | {f3(c['mh_terc'][0])} ({f3(c['mh_terc'][1])}-{f3(c['mh_terc'][2])}) | {f3(c['mh_week'][0])} ({f3(c['mh_week'][1])}-{f3(c['mh_week'][2])}) | {f3(c['gross_mean_ln_A'])} / {f3(c['gross_mean_ln_B'])} | {f3(c['gross_welch_t_A_vs_B'])} |")
md += ["", f"## Placebo (label permuted within mint-week, 500 draws, all history flags recomputed)", f"- Statistic: high-risk rate(CLEAN_2) − rate(UNKNOWN). Observed holdout {f3(obs_h)}, placebo mean {f3(np.nanmean(ph_h))}, one-sided p (lower) = {p_hold:.4f}; first70 observed {f3(obs_i)}, p = {p_ins:.4f}.",
       "", "## By month (CLEAN_2 vs UNKNOWN high-risk rate)", "| month | n CLEAN_2 | n UNKNOWN | rate CLEAN_2 | rate UNKNOWN |", "|---|---|---|---|---|"]
for m_, v in wf.items(): md.append(f"| {m_} | {v['n_clean']} | {v['n_unknown']} | {f3(v['rate_clean'])} | {f3(v['rate_unknown'])} |")
md += ["", "## Pass bars (holdout, CLEAN_2 vs UNKNOWN)", *[f"- {k}: {'MET' if v else 'NOT MET'}" for k, v in crit.items()],
       f"- **Classification verdict: {'PASS' if passed else 'FAIL'}** ('clean history means something' = lower high-risk rate, all four bars).",
       "- Money verdict: **BLOCKED** (no measured DEX swap fee, priority/gas, MEV, slippage; gross return columns only; MELT holds migrated tokens only).", "",
       f"Diagnostics: {leak_bad} of {leak_tot} tokens with priors have at least one prior whose label window (migration + 20 min) ended after this token's mint (label timing leak under the plan's mint-based 24h rule); n_trials = 3 (k = 1,2,3). Prior history is censored to migrated tokens (failed launches are not in MELT), so 'clean' means 'no migrated token labelled high-risk'.", "",
       "Verdict recorded in results.json; pending Overseer review (not self-approved)."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
led = [dict(date=now[:16].replace("T", " "), test="Clean creator history (CLEAN_2 vs UNKNOWN), MELT", folder="2026-12-03-clean-creator-history", data_range=f"{ts_date(mt.min())} to {ts_date(mt.max())} (holdout from {ts_date(mt[cut_i])})",
            n=f"{n} tokens; holdout CLEAN_2 {H['n_A']}, UNKNOWN {H['n_B']}", metrics=f"holdout high-risk rate CLEAN_2 {f3(H['high_rate_A'])} vs UNKNOWN {f3(H['high_rate_B'])}; RR {f3(H['rr'])} ({f3(H['rr_lo'])}-{f3(H['rr_hi'])}); placebo p {p_hold:.3f}; returns gross only, net not measured",
            t_stat=f"gross Welch t {f3(H['gross_welch_t_A_vs_B'])}", verdict=f"classification {'PASS' if passed else 'FAIL'}; money BLOCKED (costs not measured) - pending Overseer")]
run = dict(date=now, results=res, placebo=dict(obs_holdout=obs_h, p_holdout=p_hold, obs_first70=obs_i, p_first70=p_ins, n_perm=NP), monthly=wf, criteria=crit, leak=dict(bad=leak_bad, total=leak_tot), ledger=led, rerun="bash run.sh")
base = make_base("MELT creator-history groups (CLEAN_k / UNKNOWN / ROTTEN) vs high-risk label, time split 70/30, week-permutation placebo", "experimental", "backtested", ts_date(mt.min()), ts_date(mt.max()),
                 "DEX (Solana pump.fun to Raydium)", "DEX: max(measured all-in, 2%/side) and 2x; measured components unavailable; gross only", 3, "BLOCKED", ["net-of-cost return impact not measured: no measured DEX swap fee, priority/gas, MEV, slippage for the exit"],
                 classification_verdict=("PASS" if passed else "FAIL"), holdout_pass=bool(passed), cost_passfail=dict(dex=cr.dex(None)), cost_sensitivity=dict(note='not applicable to unlisted DEX tokens'), rugs_caught=None, good_tokens_wrongly_flagged=None, total_rugs=int(high0.sum()), total_good_tokens=int((~high0).sum()),
                 criteria=crit, summary=dict(holdout_rr=H["rr"], holdout_rr_ci=[H["rr_lo"], H["rr_hi"]], placebo_p_holdout=p_hold))
append_results_json(os.path.join(HERE, "results.json"), base, run); print("\n".join(md[:30]))
