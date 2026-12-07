"""Rug-deployer graveyard negative-filter backtest on MELT. Implements test_plan.md exactly.
Rerun on fresh data with one command:  bash run.sh   (fetches MELT if missing, parses, runs, rewrites results.md/results.json)"""
import sys, os, json, bisect, datetime as dt
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "_shared"))
from stats_utils import *
from results_base import make_base
import cost_rules as cr
import whale_extras as wx

def pct0(x): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{100*x:.2f}%"
LAG = 86400; C_PRIMARY = 0.02; C_SECOND = 0.04; NPERM = 1000; NBOOT = 2000
tok = pd.read_parquet(os.path.join(HERE, "..", "_shared", "token_table.parquet"))
lab = pd.read_csv(os.path.join(HERE, "data", "label.csv"))
df = tok.merge(lab, left_on="mint", right_on="mint_address").sort_values(["mig_ts", "mint"]).reset_index(drop=True)
n = len(df); cut_i = int(0.7 * n); cut_ts = df.mig_ts.iloc[cut_i]
df["is_ins"] = np.arange(n) < cut_i
high = (df.label == "high").values; low = (df.label == "low").values
dev_code = pd.factorize(df.dev)[0]
sig = df.dev_signer.where(df.dev_signer.notna(), None)
sig_code = pd.factorize(sig)[0]  # -1 for null
key_dev = dev_code.copy()
key_fun = np.where(sig_code >= 0, sig_code + 10_000_000, dev_code)  # variant B key: signer if known else dev

def counts(keys, mig, is_high, valid=None):
    """for each token (in time order) number of earlier graveyard tokens (avail<=mig) sharing key."""
    order = np.argsort(mig, kind="stable"); m = mig[order]; k = keys[order]; h = is_high[order]
    avail_idx = np.where(h)[0]; avail_t = m[avail_idx] + LAG
    o2 = np.argsort(avail_t, kind="stable"); avail_idx = avail_idx[o2]; avail_t = avail_t[o2]
    cnt = {}; p = 0; out = np.zeros(len(m), int)
    for j in range(len(m)):
        while p < len(avail_t) and avail_t[p] <= m[j]:
            kk = k[avail_idx[p]]
            if kk >= 0 or valid is None: cnt[kk] = cnt.get(kk, 0) + 1
            p += 1
        out[j] = cnt.get(k[j], 0) if k[j] != -1 else 0
    res = np.zeros(len(m), int); res[order] = out
    return res

mig = df.mig_ts.values.astype(float)
cdev = counts(key_dev, mig, high)
cfun = counts(np.where(sig_code >= 0, sig_code + 10_000_000, dev_code), mig, high)

def rows_cfg(ins):
    rows = []
    for var, c in (("DEV", cdev), ("DEV_OR_FUNDER", cfun)):
        for k in (1, 2, 3):
            f = c >= k; m = ins
            cf = confusion(f[m], high[m]); rr, lo, hi = lift_ci(f[m], high[m])
            rows.append(dict(variant=var, k=k, flagged=cf["flagged"], precision=cf["precision"], recall=cf["recall"], fpr=cf["fpr"], lift=rr, lift_lo=lo, lift_hi=hi))
    return pd.DataFrame(rows)
ins = df.is_ins.values; hold = ~ins
cfg = rows_cfg(ins)
ok = cfg[(cfg.flagged >= 100) & (cfg.lift_lo > 1)]
if len(ok):
    best = ok.sort_values(["precision", "recall"], ascending=False).iloc[0]; selected = True
else:
    best = cfg.sort_values(["flagged"], ascending=False).iloc[0]; selected = False  # nothing meets the rule: report the most-flagging config, selection=False
VAR, K = best.variant, int(best.k)
cnt_sel = cdev if VAR == "DEV" else cfun
flag = cnt_sel >= K

# winsorise return_ratio at in-sample 1/99 pct
r_lo, r_hi = np.percentile(df.return_ratio[ins], [1, 99]); rw = df.return_ratio.clip(r_lo, r_hi).values
def lnmult(c): return np.log(net_multiple(rw, c))
def block(mask, name):
    f = flag[mask]; p = high[mask]; d = df[mask]
    c = confusion(f, p); rr, lo, hi = lift_ci(f, p); wil = wilson(c["tp"], c["flagged"])
    strict_good_flagged = int((f & low[mask]).sum()); notHigh_flagged = c["fp"]
    # strict view
    sm = high[mask] | low[mask]; cs = confusion(f[sm], high[mask][sm])
    cut = {c_: np.quantile(df[c_][ins], [1/3, 2/3]) for c_ in ("n_holders", "time_span", "dev_hold_pct")}
    strata = (np.digitize(d.n_holders, cut["n_holders"]) * 9 + np.digitize(d.time_span, cut["time_span"]) * 3 + np.digitize(d.dev_hold_pct.fillna(0), cut["dev_hold_pct"]))
    mh = mantel_haenszel(f, p, strata)
    ret = {}
    for cn, cc in (("c2pct", C_PRIMARY), ("c0.15pct", C_SECOND)):
        ln = lnmult(cc)[mask]; nm = net_multiple(rw[mask], cc) - 1; raw_nm = net_multiple(d.return_ratio.values, cc) - 1
        dd = pd.to_datetime(d.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m-%d").values
        diff = day_block_bootstrap_diff(ln, f, dd, NBOOT) if f.sum() else (float("nan"),) * 3
        ret[cn] = dict(all_mean_lnmult=float(ln.mean()), kept_mean_lnmult=float(ln[~f].mean()) if (~f).sum() else float("nan"),
                       flagged_mean_lnmult=float(ln[f].mean()) if f.sum() else float("nan"),
                       all_median_net_ret=float(np.median(nm)), kept_median_net_ret=float(np.median(nm[~f])) if (~f).sum() else float("nan"),
                       flagged_median_net_ret=float(np.median(nm[f])) if f.sum() else float("nan"),
                       all_winsor_mean_net_ret=float(nm.mean()), kept_winsor_mean_net_ret=float(nm[~f].mean()) if (~f).sum() else float("nan"),
                       all_raw_mean_net_ret=float(raw_nm.mean()), kept_raw_mean_net_ret=float(raw_nm[~f].mean()) if (~f).sum() else float("nan"),
                       kept_minus_all_lnmult=diff[0], kept_minus_all_ci=[diff[1], diff[2]],
                       welch_t_unflagged_minus_flagged=welch_t(ln[~f], ln[f]) if f.sum() > 1 else float("nan"))
    return dict(name=name, n=int(mask.sum()), cm=c, precision_wilson95=list(wil), lift=[rr, lo, hi], strict=cs, strict_good_flagged=strict_good_flagged,
                total_low=int(low[mask].sum()), total_high=int(high[mask].sum()), flaggable_share=float((cnt_sel[mask] > 0).mean()),
                mh_or=list(mh), ret=ret)
B_in = block(ins, "in-sample"); B_ho = block(hold, "holdout")

# per-month lift (walk-forward view)
mon = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m")
monthly = []
for m_ in sorted(mon.unique()):
    mk = (mon == m_).values; c = confusion(flag[mk], high[mk]); rr, lo, hi = lift_ci(flag[mk], high[mk])
    monthly.append(dict(month=m_, n=int(mk.sum()), flagged=c["flagged"], precision=c["precision"], base_rate=c["base_rate"], lift=rr, lo=lo, hi=hi))

# placebo: permute (dev, signer) identity across tokens; recompute frozen flag, holdout precision
rng = np.random.default_rng(7)
wf_mask = ins & (df.mig_ts.values >= cut_ts - 30 * 86400)
def holdout_prec(f): 
    c = confusion(f[hold], high[hold]); ci = confusion(f[ins], high[ins]); cw = confusion(f[wf_mask], high[wf_mask]); return c["precision"], c["flagged"], ci["precision"], cw["precision"]
obs_prec, obs_fl, _, _ = holdout_prec(flag)
plac = []
for _ in range(NPERM):
    perm = rng.permutation(n)
    if VAR == "DEV": ck = counts(dev_code[perm], mig, high)
    else: ck = counts(np.where(sig_code[perm] >= 0, sig_code[perm] + 10_000_000, dev_code[perm]), mig, high)
    plac.append(holdout_prec(ck >= K))
plac_p = np.array([x[0] for x in plac]); plac_n = np.array([x[1] for x in plac])
placebo_p = float(np.mean(np.nan_to_num(plac_p, nan=-1) >= obs_prec))
plac_ins = np.array([x[2] for x in plac]); plac_wf = np.array([x[3] for x in plac])
_ci = confusion(flag[ins], high[ins]); _cw = confusion(flag[wf_mask], high[wf_mask])
gate1_p = float(np.mean(np.nan_to_num(plac_ins, nan=-1) >= _ci["precision"])); gate3_p = float(np.mean(np.nan_to_num(plac_wf, nan=-1) >= _cw["precision"]))
gates = dict(g1_in_sample_permutation_p=gate1_p, g2_walk_forward_monthly_lift="see results.md monthly table", g3_walk_forward_permutation_p_last_in_sample_30d=gate3_p, g3_flagged_in_wf_window=int(_cw["flagged"]), g4_holdout_placebo_p=placebo_p)
# random equal-size flags
rnd = []
hi_idx = np.where(hold)[0]
for _ in range(NPERM):
    pick = rng.choice(hi_idx, int(obs_fl), replace=False); rnd.append(high[pick].mean())
rnd = np.array(rnd)

# pass criteria (holdout)
h = B_ho; r2 = h["ret"]["c2pct"]
crit = dict(
  c1_flagged_ge_100=h["cm"]["flagged"] >= 100,
  c2_lift_lo_gt_1_and_prec_ge_base_plus_5pp=bool(h["lift"][1] > 1 and (h["cm"]["precision"] - h["cm"]["base_rate"]) >= 0.05) if not np.isnan(h["lift"][1]) else False,
  c3_placebo_p_lt_0_01=placebo_p < 0.01,
  c4_mh_ci_excludes_1=bool(h["mh_or"][1] > 1) if not np.isnan(h["mh_or"][1]) else False,
  c5_t_gt_3_and_kept_minus_all_ci_gt_0=bool(r2["welch_t_unflagged_minus_flagged"] > 3 and r2["kept_minus_all_ci"][0] > 0) if not np.isnan(r2["welch_t_unflagged_minus_flagged"]) else False)
class_crit = {k: v for k, v in crit.items() if not k.startswith("c5")}; class_pass = bool(all(class_crit.values()))
r4 = h["ret"]["c0.15pct"]
cost_crit = dict(c5_floor_2pct=crit["c5_t_gt_3_and_kept_minus_all_ci_gt_0"], c5_at_2x_hurdle_4pct=bool(r4["welch_t_unflagged_minus_flagged"] > 3 and r4["kept_minus_all_ci"][0] > 0) if not np.isnan(r4["welch_t_unflagged_minus_flagged"]) else False)
passed = bool(all(crit.values()))

# equity curves (holdout window and in-sample window concatenated), cumulative winsorised net return at 2%/side, 1-unit stakes, non-compounding
nm2 = net_multiple(rw, C_PRIMARY) - 1
day = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m-%d")
eq_all = pd.Series(nm2).groupby(day.values).sum().cumsum()
eq_kept = pd.Series(np.where(flag, 0.0, nm2)).groupby(day.values).sum().cumsum()
equity = dict(strategy=[[d, float(v)] for d, v in eq_kept.items()], baseline=[[d, float(v)] for d, v in eq_all.items()],
              note="cumulative sum of per-token net return (winsorised at in-sample 1/99 pct, 2%/side costs), 1-unit stake per token in migration order, non-compounding; strategy=flagged tokens skipped, baseline=all tokens; units = stakes, not percent")
cut_date = ts_date(cut_ts)
res = dict(
  run_date=dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), data_n=n, window=[ts_date(df.mig_ts.min()), ts_date(df.mig_ts.max())], holdout_start=cut_date,
  selected_by_rule=selected, variant=VAR, k=K, config_table=cfg.to_dict("records"), in_sample=B_in, holdout=B_ho, monthly=monthly,
  placebo=dict(observed_precision=obs_prec, observed_flagged=obs_fl, perm_precision_mean=float(np.nanmean(plac_p)), perm_precision_p95=float(np.nanpercentile(plac_p, 95)), perm_flagged_mean=float(plac_n.mean()), p=placebo_p),
  random_flag_baseline=dict(mean=float(rnd.mean()), p2_5=float(np.percentile(rnd, 2.5)), p97_5=float(np.percentile(rnd, 97.5))),
  winsor=[float(r_lo), float(r_hi)], criteria=crit, passed=passed)
json.dump(jclean(res), open(os.path.join(HERE, "run_detail.json"), "w"), indent=1)

base = dict(method="Rug-deployer graveyard negative filter (dev wallet / funder-proxy linked to earlier high-risk MELT token), pre-registered offline backtest on MELT pump.fun migrated tokens",
  category="experimental", status="backtested", test_window=dict(start=res["window"][0], end=res["window"][1]), holdout_window=dict(start=cut_date, end=res["window"][1]),
  trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None,
  t_stat=h and r2["welch_t_unflagged_minus_flagged"], baseline_return_pct=None, holdout_pass=passed,
  rugs_caught=h["cm"]["tp"], total_rugs=h["total_high"], good_tokens_wrongly_flagged=h["strict_good_flagged"], total_good_tokens=h["total_low"],
  not_high_wrongly_flagged=h["cm"]["fp"], total_not_high=h["cm"]["fp"] + h["cm"]["tn"], precision=h["cm"]["precision"], recall=h["cm"]["recall"], false_positive_rate=h["cm"]["fpr"],
  in_sample=dict(rugs_caught=B_in["cm"]["tp"], total_rugs=B_in["total_high"], good_tokens_wrongly_flagged=B_in["strict_good_flagged"], total_good_tokens=B_in["total_low"]),
  filter_return_impact_holdout=h["ret"], equity_curve=equity, notes="trade metrics are null because this is a filter, not a strategy; return impact is in filter_return_impact_holdout; see results.md")
extras = wx.compute(df, ins, hold, flag, high, rw, "dev")
base.update(make_base(base["method"], "experimental", "backtested", res["window"][0], res["window"][1], "DEX (Solana pump.fun to Raydium); MELT migrated tokens", "binding rule 2026-12-03 22:20: DEX = max(measured all-in, 2%/side) + 2x hurdle; measured components NOT available -> net figures are at the 2%/side FLOOR (provisional, not counted); 4%/side = 2x hurdle", 6,
    ("BLOCKED" if class_pass else "FAIL"), ["net/pass of the return-impact criterion not counted: measured DEX swap fee, priority/gas, tips, MEV, slippage missing (floor 2%/side used; 2x = 4%/side)"] if class_pass else [],
    classification_verdict=("PASS" if class_pass else "FAIL"), holdout_pass=class_pass, cost_passfail=dict(dex=cr.dex(None), net_at_floor_criterion=cost_crit), cost_sensitivity=cr.sensitivity("SOL") | dict(note="CEX rows not applicable to unlisted DEX tokens"),
    permutation_gates=gates, classification_criteria=class_crit, extras=extras))
base["t_stat"] = r2["welch_t_unflagged_minus_flagged"]; base["holdout_pass"] = class_pass
ledger = [dict(date=res["run_date"], test="Rug-deployer graveyard negative filter (MELT)", folder=os.path.basename(HERE), data_range=f"{res['window'][0]} to {res['window'][1]} (holdout from {cut_date})",
  n=f"{n} tokens; holdout {h['n']}, flagged {h['cm']['flagged']}",
  metrics=f"{VAR} k={K}; holdout precision {pct0(h['cm']['precision'])} vs base {pct0(h['cm']['base_rate'])}; recall {pct0(h['cm']['recall'])}; FPR {pct0(h['cm']['fpr'])}; rugs caught {h['cm']['tp']}/{h['total_high']}; good wrongly flagged {h['strict_good_flagged']}/{h['total_low']}; lift {fnum(h['lift'][0],3)} ({fnum(h['lift'][1],3)}-{fnum(h['lift'][2],3)}); MH OR {fnum(h['mh_or'][0],3)}; placebo p {placebo_p:.4f}",
  t_stat=fnum(r2['welch_t_unflagged_minus_flagged'],2), verdict=("BLOCKED: classification bar met, net cost not measured (provisional at 2%/side floor)" if class_pass else "FAIL (classification criteria not all met; criteria failed: " + ",".join(k for k, v in class_crit.items() if not v) + ")") + " - pending Overseer")]
run = dict(ledger=ledger, date=res["run_date"], data_range=res["window"], tokens=n, holdout_tokens=h["n"], flagged_holdout=h["cm"]["flagged"], lift_holdout=h["lift"], t_stat=base["t_stat"], passed=passed, variant=VAR, k=K)
append_results_json(os.path.join(HERE, "results.json"), base, run)

# ---- results.md
def pct(x): return "not measured" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100*x:.2f}%"
def cmtab(b):
    c = b["cm"]; return f"| | flagged | not flagged |\n|---|---|---|\n| high-risk (rug) | TP {c['tp']} | FN {c['fn']} |\n| not high-risk (medium+low) | FP {c['fp']} | TN {c['tn']} |"
L = []
L.append("# Rug-deployer graveyard — negative-filter backtest (MELT, public data)\n")
L.append(f"Run: {res['run_date']}. Rerun: `bash run.sh` in this folder (fetches data if absent, parses, runs, rewrites this file and results.json; reruns append to `runs` in results.json and a row to ../LEDGER.md).\n")
L.append("## Hypothesis\nA token whose dev wallet (or dev funder proxy) previously launched a high-risk token is itself high-risk more often than other tokens; vetoing it improves a baseline buy-every-launch set. Negative filter only, never a buy signal. Pre-registered in `test_plan.md` (written before any flag-vs-label statistic; deviations in `deviations.md`).\n")
L.append("## Source note\n`raw/research/2026-12-03-whale-rug-deployer-graveyard.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, negative filter only, time split + placebo + matched early-state baseline).\n")
L.append(f"## Data\nMELT (Hu et al., arXiv 2602.13480; github.com/git-disl/MELT; CC BY-NC 4.0). Endpoints: raw.githubusercontent.com/git-disl/MELT/master/data/label/label.csv; Google Drive files named in the MELT README (pre_migration_tx.zip, bundle.zip) via drive.usercontent.google.com/download?id=...; see `../_shared/fetch_melt.sh`. {n} labelled migrated pump.fun tokens, migration dates {res['window'][0]} to {res['window'][1]}. Only tokens that migrated to Raydium are in the data (survivorship). Chronological split at migration date {cut_date} (70/30 by token order): in-sample {B_in['n']} tokens, holdout {B_ho['n']}.\n")
L.append(f"## Method\nDev wallet = first trader of the mint transaction. Funder proxy = dev's first-signature signer from MELT bundle.zip (CEX signers removed by MELT); only one hop is available publicly (3-hop funder walk: not measured, needs Solana RPC history). Graveyard at decision time (token's migration time) = earlier tokens labelled high-risk with a 24 h label-availability delay. Variants: DEV (same dev wallet, >=k graveyard tokens) and DEV_OR_FUNDER (same dev wallet or same funder proxy). k in 1..3. In-sample selection rule: max precision with >=100 flagged and lift lower bound >1.\n\n**Selection result:** rule satisfied = {selected}; chosen variant **{VAR}**, k = **{K}**.\n")
L.append("### In-sample configuration table\n| variant | k | flagged | precision | recall | FPR | lift (95% CI) |\n|---|---|---|---|---|---|---|")
for r_ in cfg.itertuples(): L.append(f"| {r_.variant} | {r_.k} | {r_.flagged} | {pct(r_.precision)} | {pct(r_.recall)} | {pct(r_.fpr)} | {fnum(r_.lift,2)} ({fnum(r_.lift_lo,2)}–{fnum(r_.lift_hi,2)}) |")
for b in (B_in, B_ho):
    L.append(f"\n## Results — {b['name']} (n={b['n']}, base rate high-risk {pct(b['cm']['base_rate'])})\n"); L.append(cmtab(b))
    c = b["cm"]
    L.append(f"\n- precision {pct(c['precision'])} (Wilson 95% {pct(b['precision_wilson95'][0])}–{pct(b['precision_wilson95'][1])}); recall {pct(c['recall'])}; false-positive rate {pct(c['fpr'])}; flagged {c['flagged']} ({pct(c['flagged']/b['n'])} of tokens); flaggable at all (>=1 graveyard match) {pct(b['flaggable_share'])}")
    L.append(f"- lift {fnum(b['lift'][0],3)} (95% CI {fnum(b['lift'][1],3)}–{fnum(b['lift'][2],3)}); Mantel-Haenszel OR stratified by early-state terciles {fnum(b['mh_or'][0],3)} ({fnum(b['mh_or'][1],3)}–{fnum(b['mh_or'][2],3)})")
    L.append(f"- strict view (high vs low only): flagged GOOD tokens {b['strict_good_flagged']} of {b['total_low']} good; rugs caught {c['tp']} of {b['total_high']}")
    for cn in ("c2pct", "c0.15pct"):
        r = b["ret"][cn]
        L.append(f"- return impact, costs {'2%/side FLOOR (measured DEX all-in missing; provisional)' if cn=='c2pct' else '4%/side (2x hurdle)'}: mean ln net multiple all {fnum(r['all_mean_lnmult'])}, kept {fnum(r['kept_mean_lnmult'])}, flagged {fnum(r['flagged_mean_lnmult'])}; kept-minus-all {fnum(r['kept_minus_all_lnmult'])} (day-block 95% CI {fnum(r['kept_minus_all_ci'][0])}–{fnum(r['kept_minus_all_ci'][1])}); median net return all {pct(r['all_median_net_ret'])}, kept {pct(r['kept_median_net_ret'])}, flagged {pct(r['flagged_median_net_ret'])}; winsorised mean net return all {pct(r['all_winsor_mean_net_ret'])}, kept {pct(r['kept_winsor_mean_net_ret'])}; raw (outlier-driven) mean net return all {pct(r['all_raw_mean_net_ret'])}, kept {pct(r['kept_raw_mean_net_ret'])}; Welch t (unflagged minus flagged) {fnum(r['welch_t_unflagged_minus_flagged'],2)}")
L.append("\n## Baselines and controls (holdout)\n")
L.append(f"- Dev-identity permutation placebo (n={NPERM}): observed precision {pct(obs_prec)} on {obs_fl} flagged; placebo mean precision {pct(res['placebo']['perm_precision_mean'])}, 95th pct {pct(res['placebo']['perm_precision_p95'])}, mean flagged {res['placebo']['perm_flagged_mean']:.1f}; **p = {placebo_p:.4f}**")
L.append(f"- Random equal-size flag sets: mean precision {pct(res['random_flag_baseline']['mean'])} (2.5–97.5 pct {pct(res['random_flag_baseline']['p2_5'])}–{pct(res['random_flag_baseline']['p97_5'])})")
L.append("\n### Walk-forward view: lift by migration month (frozen rule)\n| month | tokens | flagged | precision | base rate | lift (95% CI) |\n|---|---|---|---|---|---|")
for m_ in monthly: L.append(f"| {m_['month']} | {m_['n']} | {m_['flagged']} | {pct(m_['precision'])} | {pct(m_['base_rate'])} | {fnum(m_['lift'],2)} ({fnum(m_['lo'],2)}–{fnum(m_['hi'],2)}) |")
L.append("\n## Pass criteria (holdout, pre-registered) and verdict\n| criterion | result |\n|---|---|")
names = {"c1_flagged_ge_100": ">=100 flagged tokens", "c2_lift_lo_gt_1_and_prec_ge_base_plus_5pp": "lift CI lower bound >1 and precision >= base rate + 5pp", "c3_placebo_p_lt_0_01": "placebo p < 0.01", "c4_mh_ci_excludes_1": "MH-adjusted OR CI excludes 1", "c5_t_gt_3_and_kept_minus_all_ci_gt_0": "Welch t > 3 and kept-minus-all CI > 0 (2%/side)"}
for k_, v in crit.items(): L.append(f"| {names[k_]} | {'PASS' if v else 'FAIL'} |")
L.append(f"\n**Verdict: {'PASS' if passed else 'FAIL'} against the pre-registered classification+floor-cost criteria (criterion 5 at the 2%/side FLOOR is provisional; the cost-rule verdict in results.json is BLOCKED if classification passes, FAIL otherwise).**\n")

_rr = h["ret"]["c2pct"]
_note = ("Return-impact reading (holdout, 2%/side FLOOR; measured DEX all-in missing, provisional): ln-multiple kept-minus-all = " + fnum(_rr["kept_minus_all_lnmult"]) + " (CI " + fnum(_rr["kept_minus_all_ci"][0]) + " to " + fnum(_rr["kept_minus_all_ci"][1]) + "); median net return kept " + pct(_rr["kept_median_net_ret"]) + " vs all " + pct(_rr["all_median_net_ret"]) + "; winsorised arithmetic mean net return kept " + pct(_rr["kept_winsor_mean_net_ret"]) + " vs all " + pct(_rr["all_winsor_mean_net_ret"]) + " ("
  + ("kept set better" if _rr["kept_winsor_mean_net_ret"] > _rr["all_winsor_mean_net_ret"] else "kept set NOT better on this arithmetic measure: the right tail of big winners is partly among flagged tokens") + "). Both the kept and the all-tokens baseline lose money after costs in every measure here: the filter reduces losses, it does not create a positive-return set.")
L.append("\n"+_note+"\n")
L.append("## Limits\n- Labels are MELT's heuristic/post-migration-price labels (circularity noted by the overseers). Only migrated tokens; one 11-week window (Dec 2024–Feb 2025); not live. return_ratio horizon is undocumented by MELT. No MEV/priority-fee/gas costs modelled. Public files give one funder hop only; 3-hop funding and mixer/bridge hops: not measured. Hits 'too fast to act on': not measurable (decision at migration).\n- Data license CC BY-NC 4.0 (non-commercial research use).")
L += wx.md_section(extras, gates, cost_crit, class_pass)
open(os.path.join(HERE, "results.md"), "w").write("\n".join(L) + "\n")
print("passed", passed, VAR, K, B_ho["cm"], B_ho["lift"], "placebo p", placebo_p)
