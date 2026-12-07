"""Launch bundle / insider-cluster negative-filter backtest on MELT. Implements test_plan.md exactly.
Rerun: bash run.sh"""
import sys, os, json, datetime as dt
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, average_precision_score
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "_shared"))
from stats_utils import *
from results_base import make_base
import cost_rules as cr
import whale_extras as wx
def pct(x): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{100*x:.2f}%"
C_PRIMARY = 0.02; C_SECOND = 0.04; NPERM = 1000; NBOOT = 2000
tok = pd.read_parquet(os.path.join(HERE, "..", "_shared", "token_table.parquet"))
lab = pd.read_csv(os.path.join(HERE, "..", "2026-12-03-rug-deployer-graveyard", "data", "label.csv"))
df = tok.merge(lab, left_on="mint", right_on="mint_address").sort_values(["mig_ts", "mint"]).reset_index(drop=True)
n = len(df); cut_i = int(0.7 * n); cut_ts = df.mig_ts.iloc[cut_i]; ins = np.arange(n) < cut_i; hold = ~ins
high = (df.label == "high").values; low = (df.label == "low").values
day = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m-%d").values
r_lo, r_hi = np.percentile(df.return_ratio[ins], [1, 99]); rw = df.return_ratio.clip(r_lo, r_hi).values
cutq = {c_: np.quantile(df[c_][ins], [1/3, 2/3]) for c_ in ("n_holders", "time_span", "dev_hold_pct")}
strata_all = (np.digitize(df.n_holders, cutq["n_holders"]) * 9 + np.digitize(df.time_span, cutq["time_span"]) * 3 + np.digitize(df.dev_hold_pct.fillna(0), cutq["dev_hold_pct"]))

def choose(col, grid):
    rows = []
    for X in grid:
        f = df[col].values >= X; c = confusion(f[ins], high[ins]); rr, lo, hi = lift_ci(f[ins], high[ins])
        rows.append(dict(col=col, X=X, flagged=c["flagged"], precision=c["precision"], recall=c["recall"], fpr=c["fpr"], youden=c["recall"] - c["fpr"], lift=rr, lift_lo=lo, lift_hi=hi))
    t = pd.DataFrame(rows); ok = t[t.flagged >= 100]
    best = (ok if len(ok) else t).sort_values("youden", ascending=False).iloc[0]
    return t, float(best.X), bool(len(ok))
GRID = [0.2, 0.3, 0.4, 0.5, 0.6]
cfg, X, sel_ok = choose("bundled_all", GRID)
flag = df.bundled_all.values >= X

def block(mask, name, flag):
    f = flag[mask]; p = high[mask]; d = df[mask]
    c = confusion(f, p); rr, lo, hi = lift_ci(f, p); wil = wilson(c["tp"], c["flagged"])
    sm = high[mask] | low[mask]; cs = confusion(f[sm], high[mask][sm]); mh = mantel_haenszel(f, p, strata_all[mask])
    ret = {}
    for cn, cc in (("c2pct", C_PRIMARY), ("c0.15pct", C_SECOND)):
        ln = np.log(net_multiple(rw, cc))[mask]; nm = net_multiple(rw[mask], cc) - 1; raw_nm = net_multiple(d.return_ratio.values, cc) - 1
        diff = day_block_bootstrap_diff(ln, f, day[mask], NBOOT) if f.sum() else (float("nan"),) * 3
        g = lambda a, m: float(a[m].mean()) if m.sum() else float("nan")
        ret[cn] = dict(all_mean_lnmult=float(ln.mean()), kept_mean_lnmult=g(ln, ~f), flagged_mean_lnmult=g(ln, f),
                       all_median_net_ret=float(np.median(nm)), kept_median_net_ret=float(np.median(nm[~f])) if (~f).sum() else float("nan"), flagged_median_net_ret=float(np.median(nm[f])) if f.sum() else float("nan"),
                       all_winsor_mean_net_ret=float(nm.mean()), kept_winsor_mean_net_ret=g(nm, ~f), all_raw_mean_net_ret=float(raw_nm.mean()), kept_raw_mean_net_ret=g(raw_nm, ~f),
                       kept_minus_all_lnmult=diff[0], kept_minus_all_ci=[diff[1], diff[2]], welch_t_unflagged_minus_flagged=welch_t(ln[~f], ln[f]) if f.sum() > 1 else float("nan"))
    return dict(name=name, n=int(mask.sum()), cm=c, precision_wilson95=list(wil), lift=[rr, lo, hi], strict=cs, strict_good_flagged=int((f & low[mask]).sum()),
                total_low=int(low[mask].sum()), total_high=int(high[mask].sum()), mh_or=list(mh), ret=ret)
B_in = block(ins, "in-sample", flag); B_ho = block(hold, "holdout", flag)

# per month
mon = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m")
monthly = []
for m_ in sorted(mon.unique()):
    mk = (mon == m_).values; c = confusion(flag[mk], high[mk]); rr, lo, hi = lift_ci(flag[mk], high[mk])
    monthly.append(dict(month=m_, n=int(mk.sum()), flagged=c["flagged"], precision=c["precision"], base_rate=c["base_rate"], lift=rr, lo=lo, hi=hi))

# raw early-state baseline flag at same in-sample flagged share
share_in = flag[ins].mean(); Y = float(np.quantile(df.top10_raw_pct[ins], 1 - share_in)); rawflag = df.top10_raw_pct.values >= Y
R_ho = confusion(rawflag[hold], high[hold]); R_in = confusion(rawflag[ins], high[ins])
# single-source descriptive variants
src = []
for col in ("bundled_copurchase", "bundled_signer", "bundled_jito"):
    t_, X_, ok_ = choose(col, GRID); f_ = df[col].values >= X_; c_h = confusion(f_[hold], high[hold]); c_i = confusion(f_[ins], high[ins])
    src.append(dict(source=col, X=X_, in_precision=c_i["precision"], in_recall=c_i["recall"], in_flagged=c_i["flagged"], ho_precision=c_h["precision"], ho_recall=c_h["recall"], ho_fpr=c_h["fpr"], ho_flagged=c_h["flagged"]))

# incremental logistic
raw_feats = ["dev_hold_pct", "top10_raw_pct", "early10_initial_pct", "n_holders", "ln_ts", "ln_ntx"]
df["ln_ts"] = np.log1p(df.time_span); df["ln_ntx"] = np.log(df.n_tx)
bnd_feats = raw_feats + ["bundled_all", "bundled_max_cluster"]
def fitpred(cols):
    Xm = df[cols].fillna(0).values; sc = StandardScaler().fit(Xm[ins]); m = LogisticRegression(max_iter=2000).fit(sc.transform(Xm[ins]), high[ins])
    return m.predict_proba(sc.transform(Xm))[:, 1]
p_raw = fitpred(raw_feats); p_bnd = fitpred(bnd_feats)
auc_raw = roc_auc_score(high[hold], p_raw[hold]); auc_bnd = roc_auc_score(high[hold], p_bnd[hold])
ap_raw = average_precision_score(high[hold], p_raw[hold]); ap_bnd = average_precision_score(high[hold], p_bnd[hold])
rng = np.random.default_rng(11); hd = day[hold]; hi_idx = np.where(hold)[0]
dgroups = [np.where(hd == k)[0] for k in np.unique(hd)]; diffs = []
for _ in range(1000):
    pick = rng.integers(0, len(dgroups), len(dgroups)); ii = hi_idx[np.concatenate([dgroups[i] for i in pick])]
    y = high[ii]
    if y.min() == y.max(): continue
    diffs.append(roc_auc_score(y, p_bnd[ii]) - roc_auc_score(y, p_raw[ii]))
dci = [float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))]

# placebo: permute labels within migration week
wk = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%G-%V").values
obs_prec = B_ho["cm"]["precision"]; fl_h = flag[hold]; plac = []
wk_h = wk[hold]; y_h = high[hold]; wgroups = [np.where(wk_h == w)[0] for w in np.unique(wk_h)]
for _ in range(NPERM):
    yy = y_h.copy()
    for g in wgroups: yy[g] = rng.permutation(yy[g])
    plac.append(yy[fl_h].mean())
plac = np.array(plac); placebo_p = float(np.mean(plac >= obs_prec))
def plac_for(mask):
    y0 = high[mask]; f0 = flag[mask]; wk0 = wk[mask]; gr = [np.where(wk0 == w)[0] for w in np.unique(wk0)]; ob = confusion(f0, y0)["precision"]; pl = []
    for _ in range(NPERM):
        yy = y0.copy()
        for g in gr: yy[g] = rng.permutation(yy[g])
        pl.append(yy[f0].mean() if f0.sum() else np.nan)
    pl = np.array(pl); return float(np.mean(pl >= ob)), int(f0.sum())
wf_mask = ins & (df.mig_ts.values >= cut_ts - 30 * 86400)
g1p, g1n = plac_for(ins); g3p, g3n = plac_for(wf_mask)
gates = dict(g1_in_sample_permutation_p=g1p, g2_walk_forward_monthly_lift="see monthly table", g3_walk_forward_permutation_p_last_in_sample_30d=g3p, g3_flagged_in_wf_window=g3n, g4_holdout_placebo_p=placebo_p)
rnd = np.array([y_h[rng.choice(len(y_h), int(fl_h.sum()), replace=False)].mean() for _ in range(NPERM)])

h = B_ho; r2 = h["ret"]["c2pct"]
crit = dict(
  c1_flagged_ge_100=h["cm"]["flagged"] >= 100,
  c2_lift_lo_gt_1_and_prec_ge_base_plus_5pp=bool(h["lift"][1] > 1 and (h["cm"]["precision"] - h["cm"]["base_rate"]) >= 0.05) if h["lift"][1] == h["lift"][1] else False,
  c3_placebo_p_lt_0_01=placebo_p < 0.01,
  c4_mh_ci_excludes_1=bool(h["mh_or"][1] > 1) if h["mh_or"][1] == h["mh_or"][1] else False,
  c5_t_gt_3_and_kept_minus_all_ci_gt_0=bool(r2["welch_t_unflagged_minus_flagged"] > 3 and r2["kept_minus_all_ci"][0] > 0) if r2["welch_t_unflagged_minus_flagged"] == r2["welch_t_unflagged_minus_flagged"] else False,
  c6_incremental_auc_ci_lo_gt_0=bool(dci[0] > 0))
class_crit = {k: v for k, v in crit.items() if not k.startswith("c5")}; class_pass = bool(all(class_crit.values()))
r4 = h["ret"]["c0.15pct"]
cost_crit = dict(c5_floor_2pct=crit["c5_t_gt_3_and_kept_minus_all_ci_gt_0"], c5_at_2x_hurdle_4pct=bool(r4["welch_t_unflagged_minus_flagged"] > 3 and r4["kept_minus_all_ci"][0] > 0) if r4["welch_t_unflagged_minus_flagged"] == r4["welch_t_unflagged_minus_flagged"] else False)
passed = bool(all(crit.values()))

nm2 = net_multiple(rw, C_PRIMARY) - 1
eq_all = pd.Series(nm2).groupby(day).sum().cumsum(); eq_kept = pd.Series(np.where(flag, 0.0, nm2)).groupby(day).sum().cumsum()
equity = dict(strategy=[[d, float(v)] for d, v in eq_kept.items()], baseline=[[d, float(v)] for d, v in eq_all.items()],
              note="cumulative sum of per-token net return (winsorised at in-sample 1/99 pct, 2%/side), 1-unit stake per token in migration order, non-compounding; strategy = flagged tokens skipped, baseline = all tokens; units = stakes not percent")
window = [ts_date(df.mig_ts.min()), ts_date(df.mig_ts.max())]; cut_date = ts_date(cut_ts); run_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z")
detail = dict(X=X, selected_by_rule=sel_ok, config=cfg.to_dict("records"), in_sample=B_in, holdout=B_ho, monthly=monthly, raw_baseline=dict(Y=Y, in_sample=R_in, holdout=R_ho),
              sources=src, auc=dict(raw=auc_raw, bundle=auc_bnd, ap_raw=ap_raw, ap_bundle=ap_bnd, diff_ci=dci, diff_mean=float(np.mean(diffs))), placebo=dict(p=placebo_p, mean=float(plac.mean()), p95=float(np.percentile(plac, 95)), observed=obs_prec),
              random=dict(mean=float(rnd.mean()), lo=float(np.percentile(rnd, 2.5)), hi=float(np.percentile(rnd, 97.5))), criteria=crit, passed=passed)
json.dump(jclean(detail), open(os.path.join(HERE, "run_detail.json"), "w"), indent=1)
base = dict(method="Launch bundle/insider-cluster screen negative filter (bundled supply share at migration >= X; co-purchase + funder-proxy signer + Jito bundle links), pre-registered offline backtest on MELT",
  category="experimental", status="backtested", test_window=dict(start=window[0], end=window[1]), holdout_window=dict(start=cut_date, end=window[1]),
  trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None, t_stat=r2["welch_t_unflagged_minus_flagged"], baseline_return_pct=None, holdout_pass=passed,
  rugs_caught=h["cm"]["tp"], total_rugs=h["total_high"], good_tokens_wrongly_flagged=h["strict_good_flagged"], total_good_tokens=h["total_low"], not_high_wrongly_flagged=h["cm"]["fp"], total_not_high=h["cm"]["fp"] + h["cm"]["tn"],
  precision=h["cm"]["precision"], recall=h["cm"]["recall"], false_positive_rate=h["cm"]["fpr"], threshold_X=X,
  in_sample=dict(rugs_caught=B_in["cm"]["tp"], total_rugs=B_in["total_high"], good_tokens_wrongly_flagged=B_in["strict_good_flagged"], total_good_tokens=B_in["total_low"]),
  filter_return_impact_holdout=h["ret"], equity_curve=equity, notes="trade metrics null: filter not strategy; return impact in filter_return_impact_holdout; see results.md")
extras = wx.compute(df, ins, hold, flag, high, rw, "bundle")
base.update(make_base(base["method"], "experimental", "backtested", window[0], window[1], "DEX (Solana pump.fun to Raydium); MELT migrated tokens", "binding rule 2026-12-03 22:20: DEX = max(measured all-in, 2%/side) + 2x hurdle; measured components NOT available -> net figures are at the 2%/side FLOOR (provisional, not counted); 4%/side = 2x hurdle", 5,
    ("BLOCKED" if class_pass else "FAIL"), ["net/pass of the return-impact criterion not counted: measured DEX swap fee, priority/gas, tips, MEV, slippage missing (floor 2%/side used; 2x = 4%/side)"] if class_pass else [],
    classification_verdict=("PASS" if class_pass else "FAIL"), holdout_pass=class_pass, cost_passfail=dict(dex=cr.dex(None), net_at_floor_criterion=cost_crit), cost_sensitivity=cr.sensitivity("SOL") | dict(note="CEX rows not applicable to unlisted DEX tokens"),
    permutation_gates=gates, classification_criteria=class_crit, extras=extras))
base["t_stat"] = r2["welch_t_unflagged_minus_flagged"]; base["holdout_pass"] = class_pass
ledger = [dict(date=run_date, test="Launch bundle/insider-cluster screen negative filter (MELT)", folder=os.path.basename(HERE), data_range=f"{window[0]} to {window[1]} (holdout from {cut_date})", n=f"{n} tokens; holdout {h['n']}, flagged {h['cm']['flagged']}",
  metrics=f"bundled_all>={X}; holdout precision {pct(h['cm']['precision'])} vs base {pct(h['cm']['base_rate'])}; recall {pct(h['cm']['recall'])}; FPR {pct(h['cm']['fpr'])}; rugs caught {h['cm']['tp']}/{h['total_high']}; good wrongly flagged {h['strict_good_flagged']}/{h['total_low']}; lift {fnum(h['lift'][0],3)}; MH OR {fnum(h['mh_or'][0],3)}; AUC raw {auc_raw:.4f} -> +bundle {auc_bnd:.4f}; placebo p {placebo_p:.4f}",
  t_stat=fnum(r2["welch_t_unflagged_minus_flagged"], 2), verdict=("BLOCKED: classification bar met, net cost not measured (provisional at 2%/side floor; at 4%/side c5 " + ("met" if cost_crit["c5_at_2x_hurdle_4pct"] else "not met") + ")" if class_pass else "FAIL (classification criteria failed: " + ",".join(k for k, v in class_crit.items() if not v) + ")") + " - pending Overseer")]
append_results_json(os.path.join(HERE, "results.json"), base, dict(ledger=ledger, date=run_date, tokens=n, holdout_tokens=h["n"], flagged_holdout=h["cm"]["flagged"], t_stat=base["t_stat"], passed=passed, X=X))

def cmtab(b):
    c = b["cm"]; return f"| | flagged | not flagged |\n|---|---|---|\n| high-risk (rug) | TP {c['tp']} | FN {c['fn']} |\n| not high-risk (medium+low) | FP {c['fp']} | TN {c['tn']} |"
L = ["# Launch bundle / insider-cluster screen — negative-filter backtest (MELT, public data)\n",
 f"Run: {run_date}. Rerun: `bash run.sh` (fetches/parses MELT if absent, runs, rewrites this file and results.json, appends to ../LEDGER.md).\n",
 "## Hypothesis\nSupply concentrated in provably coordinated wallets at migration predicts high-risk outcomes beyond simple early-state features; skipping those tokens improves a buy-every-launch baseline. Negative filter only. Pre-registered in `test_plan.md` (deviations in `deviations.md`).\n",
 "## Source note\n`raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, negative filter only, must beat early-curve-state baseline).\n",
 f"## Data\nMELT (arXiv 2602.13480; github.com/git-disl/MELT; CC BY-NC 4.0): label.csv (raw.githubusercontent.com/git-disl/MELT/master/data/label/label.csv), pre_migration_tx.zip and bundle.zip (Google Drive links in the MELT README; fetched with `../_shared/fetch_melt.sh`). {n} labelled migrated pump.fun tokens, {window[0]} to {window[1]}; chronological 70/30 split at {cut_date}: in-sample {B_in['n']}, holdout {B_ho['n']}. Only migrated tokens (survivorship).\n",
 f"## Method\nPer-token union-find over co-purchase, same first-signature signer (funder proxy, CEX excluded) and same Jito bundle; bundled share = supply held at migration by accounts in clusters of >=2 / total supply. Sanity check: mean bundled share over all tokens = {100*df.bundled_all.mean():.1f}% (MELT paper: 36.5%). Flag: bundled_all >= X, X in {GRID}, chosen on in-sample max Youden J with >=100 flagged. Chosen **X = {X}** (rule satisfied: {sel_ok}).\n",
 "### In-sample threshold table\n| X | flagged | precision | recall | FPR | Youden J | lift (95% CI) |\n|---|---|---|---|---|---|---|"]
for r in cfg.itertuples(): L.append(f"| {r.X} | {r.flagged} | {pct(r.precision)} | {pct(r.recall)} | {pct(r.fpr)} | {r.youden:.4f} | {fnum(r.lift,2)} ({fnum(r.lift_lo,2)}–{fnum(r.lift_hi,2)}) |")
for b in (B_in, B_ho):
    c = b["cm"]; L.append(f"\n## Results — {b['name']} (n={b['n']}, base rate high-risk {pct(c['base_rate'])})\n"); L.append(cmtab(b))
    L.append(f"\n- precision {pct(c['precision'])} (Wilson 95% {pct(b['precision_wilson95'][0])}–{pct(b['precision_wilson95'][1])}); recall {pct(c['recall'])}; false-positive rate {pct(c['fpr'])}; flagged {c['flagged']} ({pct(c['flagged']/b['n'])} of tokens)")
    L.append(f"- lift {fnum(b['lift'][0],3)} (95% CI {fnum(b['lift'][1],3)}–{fnum(b['lift'][2],3)}); Mantel-Haenszel OR (early-state terciles) {fnum(b['mh_or'][0],3)} ({fnum(b['mh_or'][1],3)}–{fnum(b['mh_or'][2],3)})")
    L.append(f"- strict view (high vs low): GOOD tokens wrongly flagged {b['strict_good_flagged']} of {b['total_low']}; rugs caught {c['tp']} of {b['total_high']}")
    for cn in ("c2pct", "c0.15pct"):
        r = b["ret"][cn]
        L.append(f"- return impact, costs {'2%/side FLOOR (measured DEX all-in missing; provisional)' if cn=='c2pct' else '4%/side (2x hurdle)'}: mean ln net multiple all {fnum(r['all_mean_lnmult'])}, kept {fnum(r['kept_mean_lnmult'])}, flagged {fnum(r['flagged_mean_lnmult'])}; kept-minus-all {fnum(r['kept_minus_all_lnmult'])} (day-block 95% CI {fnum(r['kept_minus_all_ci'][0])}–{fnum(r['kept_minus_all_ci'][1])}); median net return all {pct(r['all_median_net_ret'])}, kept {pct(r['kept_median_net_ret'])}, flagged {pct(r['flagged_median_net_ret'])}; winsorised mean net return all {pct(r['all_winsor_mean_net_ret'])}, kept {pct(r['kept_winsor_mean_net_ret'])}; raw (outlier-driven) mean net return all {pct(r['all_raw_mean_net_ret'])}, kept {pct(r['kept_raw_mean_net_ret'])}; Welch t (unflagged minus flagged) {fnum(r['welch_t_unflagged_minus_flagged'],2)}")
L += ["\n## Baselines and controls (holdout)\n",
 f"- Early-state raw baseline flag (top10_raw_pct >= {Y:.4f}, set so in-sample flagged share equals the bundle flag's {pct(share_in)}): holdout flagged {R_ho['flagged']}, precision {pct(R_ho['precision'])}, recall {pct(R_ho['recall'])}, FPR {pct(R_ho['fpr'])} vs bundle flag precision {pct(B_ho['cm']['precision'])}, recall {pct(B_ho['cm']['recall'])}, FPR {pct(B_ho['cm']['fpr'])}.",
 f"- Incremental value (logistic, fit in-sample; holdout): ROC-AUC raw features {auc_raw:.4f} vs raw+bundle {auc_bnd:.4f}; AUPRC {ap_raw:.4f} vs {ap_bnd:.4f}; AUC difference mean {np.mean(diffs):.4f}, day-block 95% CI {dci[0]:.4f}–{dci[1]:.4f}.",
 f"- Label-permutation placebo within migration week (n={NPERM}): observed precision {pct(obs_prec)}; placebo mean {pct(plac.mean())}, 95th pct {pct(np.percentile(plac,95))}; **p = {placebo_p:.4f}**.",
 f"- Random equal-size flag sets: mean precision {pct(rnd.mean())} (2.5–97.5 pct {pct(np.percentile(rnd,2.5))}–{pct(np.percentile(rnd,97.5))}).",
 "\n### Single-source variants (descriptive; own in-sample-chosen X)\n| source | X | in-sample precision | in-sample recall | holdout flagged | holdout precision | holdout recall | holdout FPR |\n|---|---|---|---|---|---|---|---|"]
for s_ in src: L.append(f"| {s_['source']} | {s_['X']} | {pct(s_['in_precision'])} | {pct(s_['in_recall'])} | {s_['ho_flagged']} | {pct(s_['ho_precision'])} | {pct(s_['ho_recall'])} | {pct(s_['ho_fpr'])} |")
L.append("\n### Lift by migration month (frozen rule)\n| month | tokens | flagged | precision | base rate | lift (95% CI) |\n|---|---|---|---|---|---|")
for m_ in monthly: L.append(f"| {m_['month']} | {m_['n']} | {m_['flagged']} | {pct(m_['precision'])} | {pct(m_['base_rate'])} | {fnum(m_['lift'],2)} ({fnum(m_['lo'],2)}–{fnum(m_['hi'],2)}) |")
nm = {"c1_flagged_ge_100": ">=100 flagged", "c2_lift_lo_gt_1_and_prec_ge_base_plus_5pp": "lift CI lower >1 and precision >= base + 5pp", "c3_placebo_p_lt_0_01": "placebo p < 0.01", "c4_mh_ci_excludes_1": "MH OR CI excludes 1", "c5_t_gt_3_and_kept_minus_all_ci_gt_0": "Welch t > 3 and kept-minus-all CI > 0 (2%/side)", "c6_incremental_auc_ci_lo_gt_0": "bundle adds AUC beyond raw early-state features (CI lower > 0)"}
L.append("\n## Pass criteria (holdout, pre-registered) and verdict\n| criterion | result |\n|---|---|")
for k_, v in crit.items(): L.append(f"| {nm[k_]} | {'PASS' if v else 'FAIL'} |")
L.append(f"\n**Verdict: {'PASS' if passed else 'FAIL'} against the pre-registered classification+floor-cost criteria (criterion 5 at the 2%/side FLOOR is provisional; the cost-rule verdict in results.json is BLOCKED if classification passes, FAIL otherwise).**\n")

_rr = h["ret"]["c2pct"]
_note = ("Return-impact reading (holdout, 2%/side FLOOR; measured DEX all-in missing, provisional): ln-multiple kept-minus-all = " + fnum(_rr["kept_minus_all_lnmult"]) + " (CI " + fnum(_rr["kept_minus_all_ci"][0]) + " to " + fnum(_rr["kept_minus_all_ci"][1]) + "); median net return kept " + pct(_rr["kept_median_net_ret"]) + " vs all " + pct(_rr["all_median_net_ret"]) + "; winsorised arithmetic mean net return kept " + pct(_rr["kept_winsor_mean_net_ret"]) + " vs all " + pct(_rr["all_winsor_mean_net_ret"]) + " ("
  + ("kept set better" if _rr["kept_winsor_mean_net_ret"] > _rr["all_winsor_mean_net_ret"] else "kept set NOT better on this arithmetic measure: the right tail of big winners is partly among flagged tokens") + "). Both the kept and the all-tokens baseline lose money after costs in every measure here: the filter reduces losses, it does not create a positive-return set.")
L.append("\n"+_note+"\n")
L.append("## Limits\n- MELT's own labels (post-migration price + manual check); circularity noted by overseers. Only migrated tokens, one 11-week window, not live. return_ratio horizon undocumented by MELT. No MEV/priority-fee/gas costs. The funder link is one hop only (3-hop: not measured). CC BY-NC 4.0 data license.")
L += wx.md_section(extras, gates, cost_crit, class_pass)
open(os.path.join(HERE, "results.md"), "w").write("\n".join(L) + "\n"); print("passed", passed, class_pass, X)
