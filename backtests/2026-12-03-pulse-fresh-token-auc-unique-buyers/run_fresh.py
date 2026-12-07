"""Spec 3 (gap vs netting/size AUC) and spec 5 (raw vs cluster-adjusted unique buyers) on the MELT substitute cohort. Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, glob, math, datetime as dt, numpy as np, pandas as pd
from collections import defaultdict
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(B, "_shared"))
from stats_utils import *; from results_base import make_base; import cost_rules as cr; import melt_parse as mp
from sklearn.linear_model import LogisticRegression; from sklearn.preprocessing import StandardScaler; from sklearn.metrics import roc_auc_score
TX = os.path.join(B, "2026-12-03-rug-deployer-graveyard", "data", "pre_migration_tx"); BD = os.path.join(B, "2026-12-03-launch-bundle-screen", "data", "bundle")
W15 = 900; W60 = 3600
tok = pd.read_parquet(os.path.join(B, "_shared", "token_table.parquet")); lab = pd.read_csv(os.path.join(B, "2026-12-03-rug-deployer-graveyard", "data", "label.csv"))
tok = tok.merge(lab, left_on="mint", right_on="mint_address"); tok["day"] = pd.to_datetime(tok.mint_ts, unit="s", utc=True).dt.strftime("%Y-%m-%d")
mp.init(TX, BD)
def one(mint):
    rows = [json.loads(l) for l in open(os.path.join(TX, mint + ".jsonl"))]; rows.sort(key=lambda r: (r["timestamp"], r.get("block_slot", 0), r.get("block_index", 0)))
    t0 = rows[0]["timestamp"]; n60 = 0; wt1 = 0; legs = []; ev = []   # ev: (t, sol_gross, sol_net_in, signature, wallets, dir)
    for r in rows:
        dtm = r["timestamp"] - t0
        if dtm > W60: break
        if r["type"] == "zero": wt1 += 1; n60 += 1; continue
        if "swap" not in r["type"]: continue
        n60 += 1
        if dtm > W15: continue
        tm = r["trader_map"]; tot = sum(abs(v) for v in tm.values()) or 1.0
        for w, v in tm.items(): legs.append((dtm, w, v, abs(r["sol_amount"]) * abs(v) / tot, abs(r["sol_amount"]) + r["fee_amount"], r["signature"], len(tm)))
        ev.append((dtm, r["sol_amount"], r["signature"], list(tm), sum(tm.values())))
    return mint, n60, wt1, legs, ev
def ent(g):
    c = np.array([np.sum(g == k) for k in range(10)] + [np.sum(g >= 10)], float); p = c / c.sum(); p = p[p > 0]; return float(-(p * np.log(p)).sum())
def feats(legs, ev):
    buys = [l for l in legs if l[2] > 0]; sells = [l for l in legs if l[2] < 0]
    bt = np.array(sorted({l[0] for l in buys}), float)
    f = dict(n_buy_events=len(bt), n_buyers=len({l[1] for l in buys}))
    if len(bt) >= 11:
        g = np.diff(bt); m = pd.Series(g).value_counts().sort_index(); mode = m.index[m.values.argmax()]
        f["gap_cv"] = float(g.std(ddof=1) / g.mean()) if g.mean() > 0 else np.nan
        f["metronome"] = float(np.mean(np.abs(g - mode) <= 0.05 * mode)) if mode > 0 else float(np.mean(g == 0))
        f["gap_entropy"] = ent(g); x = bt[1:] / 60.0; y = np.log1p(g); xc = x - x.mean(); f["gap_slope"] = float((xc * (y - y.mean())).sum() / (xc ** 2).sum()) if (xc ** 2).sum() > 0 else np.nan
    else: f.update(gap_cv=np.nan, metronome=np.nan, gap_entropy=np.nan, gap_slope=np.nan)
    if buys:
        gross = np.array([l[4] for l in buys]); z = gross / 0.01; f["unrounded"] = float(np.mean(np.abs(z - np.round(z)) > 0.02))
        s = defaultdict(float)
        for l in buys: s[l[1]] += l[3]
        v = np.array(sorted(s.values(), reverse=True)); sh = v / v.sum() if v.sum() > 0 else v; f["hhi"] = float((sh ** 2).sum()) if len(sh) else np.nan; f["top4"] = float(sh[:4].sum()) if len(sh) else np.nan
    else: f.update(unrounded=np.nan, hhi=np.nan, top4=np.nan)
    bw = defaultdict(float); sw = defaultdict(float)
    for l in buys: bw[l[1]] += l[2]
    for l in sells: sw[l[1]] += -l[2]
    both = [w for w in bw if w in sw]; allw = set(bw) | set(sw)
    f["netting"] = float(sum(abs(bw[w] - sw[w]) <= 0.02 * max(bw[w], sw[w]) for w in both) / len(allw)) if allw else np.nan
    f["n_both"] = len(both)
    
    # spec 5
    uf = mp.UF(); bw_set = {l[1] for l in buys}
    for e in ev:
        ws = [w for w in e[3] if w in bw_set]
        for w in ws: uf.f(w)
        for w in ws[1:]: uf.u(ws[0], w)
    sg = {}; bj = {}
    for l in buys:
        w = l[1]; s_ = mp.ACCOUNT2SIGNER.get(w)
        if s_ is not None:
            if s_ in sg: uf.u(w, sg[s_])
            else: sg[s_] = w
        b = mp.SIG2BUNDLE.get(l[5])
        if b is not None:
            if b in bj: uf.u(w, bj[b])
            else: bj[b] = w
    raw = len(bw_set); cl = len({uf.f(w) for w in bw_set}) if raw else 0
    f["raw_buyers"] = raw; f["cluster_buyers"] = cl; f["share_removed"] = (1 - cl / raw) if raw else np.nan
    f["curve_sol15"] = float(-sum(e[1] for e in ev)); f["curve_ge20"] = float(f["curve_sol15"] >= 20)
    return f
def build(mints):
    with Pool(6) as p: res = p.map(one, mints, chunksize=20)
    out = []
    for mint, n60, wt1, legs, ev in res:
        d = dict(mint=mint, n60=n60, wt1=int(wt1 > 0), wt1n=wt1); d.update(feats(legs, ev)); out.append(d)
    return pd.DataFrame(out)
last = sorted(tok.day.unique())[-14:]; ext_log = []
def cohort(days):
    t = tok[tok.day.isin(days)]; return t
t = cohort(last); ft = build(list(t.mint)); ft = t.merge(ft, on="mint"); coh = ft[ft.n60 >= 50]; step = 0
alldays = sorted(tok.day.unique())
while len(coh) < 2000 and len(last) < 28:
    ext = alldays[max(0, len(alldays) - len(last) - 7): len(alldays) - len(last)]; last = ext + last; step += 1; ext_log.append(f"extended by 7 days to {last[0]} (cohort was {len(coh)})")
    t = cohort(last); ft = t.merge(build(list(t.mint)), on="mint"); coh = ft[ft.n60 >= 50]
days = sorted(coh.day.unique()); train_days = days[:7]; hold_days = days[7:]
coh = coh.copy(); coh["is_train"] = coh.day.isin(train_days)
GAP = ["gap_cv", "metronome", "gap_entropy", "gap_slope"]; SIZE = ["unrounded", "netting", "hhi", "top4"]
use = coh.dropna(subset=GAP + SIZE).copy(); excl = len(coh) - len(use)
tr = use[use.is_train]; ho = use[~use.is_train]
def fit_auc(cols):
    sc = StandardScaler().fit(tr[cols]); m = LogisticRegression(max_iter=2000).fit(sc.transform(tr[cols]), tr.wt1)
    return m, sc, m.predict_proba(sc.transform(ho[cols]))[:, 1], m.predict_proba(sc.transform(tr[cols]))[:, 1]
sets = {"gap": GAP, "size_netting": SIZE, "combined": GAP + SIZE}; P = {}; AUC = {}
for k, c in sets.items():
    m, sc, ph, ptr = fit_auc(c); P[k] = ph; AUC[k] = dict(holdout=float(roc_auc_score(ho.wt1, ph)), train=float(roc_auc_score(tr.wt1, ptr)))
rng = np.random.default_rng(20261203); hd = ho.day.values; grp = [np.where(hd == d)[0] for d in hold_days if (hd == d).any()]; y = ho.wt1.values; diffs = []; gaps_only = []
for _ in range(1000):
    ix = np.concatenate([grp[i] for i in rng.integers(0, len(grp), len(grp))])
    if y[ix].min() == y[ix].max(): continue
    diffs.append(roc_auc_score(y[ix], P["combined"][ix]) - roc_auc_score(y[ix], P["size_netting"][ix])); gaps_only.append(roc_auc_score(y[ix], P["gap"][ix]))
d_lo, d_hi = np.percentile(diffs, [2.5, 97.5]); g_lo, g_hi = np.percentile(gaps_only, [2.5, 97.5])
adds = bool(d_lo > 0 or d_hi < 0)

# EXPLORATORY (post-hoc, NOT pre-registered; logged in deviations.md): the pre-registered WT1 label is degenerate on this cohort, so repeat the AUC study with a graded label = zero-type records / curve trades in first 60 min >= training median
use = use.assign(wt1rate=use.wt1n / use.n60); tr = use[use.is_train]; ho = use[~use.is_train]; med = tr.wt1rate.median()
tr = tr.assign(y2=(tr.wt1rate >= med).astype(int)); ho = ho.assign(y2=(ho.wt1rate >= med).astype(int)); AUC2 = {}; P2 = {}
for k, c in sets.items():
    sc = StandardScaler().fit(tr[c]); m = LogisticRegression(max_iter=2000).fit(sc.transform(tr[c]), tr.y2); P2[k] = m.predict_proba(sc.transform(ho[c]))[:, 1]; AUC2[k] = float(roc_auc_score(ho.y2, P2[k]))
y2 = ho.y2.values; diffs2 = []
for _ in range(1000):
    ix = np.concatenate([grp[i] for i in rng.integers(0, len(grp), len(grp))])
    if y2[ix].min() == y2[ix].max(): continue
    diffs2.append(roc_auc_score(y2[ix], P2["combined"][ix]) - roc_auc_score(y2[ix], P2["size_netting"][ix]))
d2_lo, d2_hi = np.percentile(diffs2, [2.5, 97.5])
# spec 5
ho5 = coh[~coh.is_train].dropna(subset=["raw_buyers", "cluster_buyers", "curve_sol15"]); tr5 = coh[coh.is_train].dropna(subset=["raw_buyers", "cluster_buyers", "curve_sol15"])
r_lo, r_hi = np.percentile(tr5.return_ratio, [1, 99]); lnr_ho = np.log1p(ho5.return_ratio.clip(r_lo, r_hi).values); high_ho = (ho5.label == "high").values
rules = {}
thrA = np.quantile(tr5.raw_buyers, 0.9); thrB = np.quantile(tr5.cluster_buyers, 0.9); thrC = np.quantile(tr5.curve_sol15, 0.9)
Xc = ["curve_sol15", "curve_ge20", "cluster_buyers"]; sc5 = StandardScaler().fit(tr5[Xc]); m5 = LogisticRegression(max_iter=2000).fit(sc5.transform(tr5[Xc]), (tr5.label != "high").astype(int))
thrD = np.quantile(m5.predict_proba(sc5.transform(tr5[Xc]))[:, 1], 0.9); sD = m5.predict_proba(sc5.transform(ho5[Xc]))[:, 1]
sel = dict(A=(ho5.raw_buyers.values >= thrA), B=(ho5.cluster_buyers.values >= thrB), C=(ho5.curve_sol15.values >= thrC), D=(sD >= thrD))
for k, s in sel.items():
    rules[k] = dict(n_signals=int(s.sum()), high_risk_rate=float(high_ho[s].mean()) if s.sum() else None, base_high_risk_rate=float(high_ho.mean()), gross_mean_ln=float(lnr_ho[s].mean()) if s.sum() else None,
                    gross_mean_ln_all=float(lnr_ho.mean()), gross_welch_t_vs_rest=welch_t(lnr_ho[s], lnr_ho[~s]) if s.sum() > 1 else None)
sr = coh.share_removed.dropna()
now = dt.datetime.now().astimezone().isoformat()
def f3(x): return "not measured" if x is None or x != x else f"{x:.3f}"
md = ["# Results — fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster-adjusted unique buyers (spec 5), MELT substitute cohort", f"Run: {now}", "",
      "**Hypothesis (spec 3):** inter-buy gap features add detection value for WT1 wash-like tokens beyond size/netting features. **(spec 5):** cluster-adjusted unique buyers add predictive value beyond early-curve state.",
      "**Source:** Researcher specs 3 and 5 (`raw/research/2026-12-03-pulse-backtest-specs.md`); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      f"**Data:** MELT pre-migration pump.fun transactions (public, CC BY-NC 4.0); cohort = creation days {days[0]} to {days[-1]} ({len(days)} days; train {train_days[0]}..{train_days[-1]}, holdout {hold_days[0]}..{hold_days[-1]}); {len(coh)} tokens with >= 50 curve trades in first 60 min; extension steps: {ext_log or 'none needed'}.",
      "**Venue:** DEX (Solana pump.fun bonding curve), migrated tokens only. **cost_model:** binding rule 2026-12-03 22:20 — DEX pass/fail = max(measured all-in, 2%/side), also at 2x (4%/side); measured components (swap fee, priority/gas, tips, MEV, slippage) are NOT available, so no net result is counted; return figures are GROSS and labelled so. CEX rows (Binance.US/Kraken/Coinbase): not applicable (unlisted tokens).", "**Rerun:** `bash run.sh`", "",
      f"Tokens used for AUC (>= 11 buys in first 15 min, all features defined): {len(use)} (train {len(tr)}, holdout {len(ho)}); excluded for undefined features: {excl}. WT1-positive share: train {tr.wt1.mean():.3f}, holdout {ho.wt1.mean():.3f}.", "",
      "## Spec 3 detection (WT1 label), holdout ROC-AUC", "| feature set | train AUC | holdout AUC |", "|---|---|---|"]
for k in sets: md.append(f"| {k} | {AUC[k]['train']:.3f} | {AUC[k]['holdout']:.3f} |")
md += ["", "**The pre-registered WT1 label is degenerate on this cohort** (>=99.8% of tokens with >= 50 curve trades have at least one MELT 'zero' record in 60 min; the holdout has only a couple of negatives), so the AUCs above are not interpretable as a detection test.", f"- Gap-only holdout AUC {AUC['gap']['holdout']:.3f} (bootstrap 95% {g_lo:.3f}-{g_hi:.3f}).", f"- Combined − size/netting AUC: {AUC['combined']['holdout']-AUC['size_netting']['holdout']:.4f}, day-block bootstrap 95% interval {d_lo:.4f} to {d_hi:.4f} (1,000 draws) → gap features {'ADD' if adds and d_lo > 0 else 'do NOT add'} detection value on this holdout.",
       "", f"### EXPLORATORY (post-hoc, not pre-registered) graded label: zero-record share of curve trades >= training median ({med:.3f})", f"Holdout AUC: gap {AUC2['gap']:.3f}, size/netting {AUC2['size_netting']:.3f}, combined {AUC2['combined']:.3f}; combined − size/netting 95% bootstrap interval {d2_lo:.4f} to {d2_hi:.4f}. Exploratory only: not counted toward any verdict.", "", "- Return test (paper buy at 15 min, exits +15 min/+60 min/+24 h): **not measured** (MELT has migrated tokens only, no price path after migration, no measured DEX costs).", "",
       "## Spec 5 unique buyers", f"- Median share of raw unique buyers removed by clustering (co-sign, same first-signature signer, same Jito bundle; one-hop funder only): {sr.median():.3f} (IQR {sr.quantile(.25):.3f}-{sr.quantile(.75):.3f}), over {len(sr)} tokens.",
       "", "| rule (top 10% of training) | holdout signals | high-risk rate (base) | GROSS mean ln(1+ret) vs all | GROSS Welch t vs rest |", "|---|---|---|---|---|"]
for k, v in rules.items(): md.append(f"| {k} | {v['n_signals']} | {f3(v['high_risk_rate'])} ({f3(v['base_high_risk_rate'])}) | {f3(v['gross_mean_ln'])} vs {f3(v['gross_mean_ln_all'])} | {f3(v['gross_welch_t_vs_rest'])} |")
md += ["", "Spec-5 success (t > 3 on NET 60-minute return and D beats C): **not measured** (no net return or 60-minute path available; no measured DEX costs). Gross columns are survivorship-biased (all MELT tokens migrated), ln(1+return_ratio) horizon undocumented in MELT, winsorised at training 1/99 pct.", "",
       f"**Verdict:** detection leg: NOT EVALUABLE (pre-registered WT1 label degenerate; exploratory graded label: combined−size/netting interval {d2_lo:.4f} to {d2_hi:.4f}, i.e. {'gap adds' if d2_lo>0 else 'no measured gain from gap features'}); trading legs: BLOCKED (returns/costs not measured). n_trials = 3 models (spec 3) + 4 rules (spec 5). DSR/PBO: null (detection/filter study). Pending Overseer review."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
led = [dict(date=now[:16].replace("T", " "), test="Fresh-token gap vs netting/size AUC (spec 3, MELT cohort)", folder="2026-12-03-pulse-fresh-token-auc-unique-buyers", data_range=f"creation days {days[0]}..{days[-1]} (holdout from {hold_days[0]})", n=f"{len(use)} tokens (holdout {len(ho)})",
            metrics=f"holdout AUC gap {AUC['gap']['holdout']:.3f}, size/netting {AUC['size_netting']['holdout']:.3f}, combined {AUC['combined']['holdout']:.3f}; combined-size diff CI {d_lo:.4f}..{d_hi:.4f}", t_stat="n/a (AUC study)", verdict=f"detection NOT EVALUABLE (WT1 label degenerate); exploratory graded label: {'gap adds' if d2_lo>0 else 'no gain from gap'}; trading BLOCKED - pending Overseer"),
       dict(date=now[:16].replace("T", " "), test="Raw vs cluster-adjusted unique buyers (spec 5, MELT cohort)", folder="2026-12-03-pulse-fresh-token-auc-unique-buyers", data_range=f"holdout {hold_days[0]}..{hold_days[-1]}", n=f"{len(ho5)} holdout tokens",
            metrics=f"median share of buyers removed by clustering {sr.median():.3f}; gross only", t_stat="not measured (net return not measurable)", verdict="BLOCKED (net return/costs not measured) - pending Overseer")]
run = dict(date=now, auc=AUC, incremental_auc_ci=[float(d_lo), float(d_hi)], exploratory_graded_label=dict(median=float(med), auc=AUC2, incremental_ci=[float(d2_lo), float(d2_hi)]), label_degenerate=True, gap_auc_ci=[float(g_lo), float(g_hi)], rules=rules, share_removed=dict(median=float(sr.median()), q25=float(sr.quantile(.25)), q75=float(sr.quantile(.75)), n=len(sr)), cohort=dict(days=days, n=len(coh), n_used=len(use), extension=ext_log), ledger=led, rerun="bash run.sh")
base = make_base("MELT first-15-min features: logistic AUC (gap vs size/netting vs combined) for WT1; raw vs cluster-adjusted unique buyer rules", "experimental", "backtested", days[0], days[-1], "DEX (Solana pump.fun bonding curve; MELT migrated tokens)", "DEX: max(measured all-in, 2%/side) and 2x; measured components unavailable; returns not measured", 7, "BLOCKED",
                 ["spec-3/5 return tests not measured: no price path after migration in MELT, migrated-only survivorship, no measured DEX swap fee/priority/MEV/slippage"], classification_verdict="detection not evaluable: pre-registered WT1 label degenerate (>=99.8% positive)", blocked_reasons_extra=None, holdout_pass=None, cost_passfail=dict(dex=cr.dex(None)), cost_sensitivity=dict(note='not applicable to unlisted DEX tokens'), summary=dict(auc=AUC, incremental_auc_ci=[float(d_lo), float(d_hi)]))
append_results_json(os.path.join(HERE, "results.json"), base, run)
coh.to_parquet(os.path.join(HERE, "data", "cohort_features.parquet")); print("\n".join(md[:40]))
