"""Extras required by the whale cost/validation amendment: largest-winner-removed gross check, CEX dead-end and invisibility shares, hop-depth note, not-measured items."""
import os, json, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); BD = os.path.join(HERE, "..", "2026-12-03-launch-bundle-screen", "data", "bundle")
def compute(df, ins, hold, flag, high, rw, kind):
    ret = df.return_ratio.values.astype(float); out = {}
    for nm, seg in (("holdout", hold), ("in_sample", ins)):
        r = ret[seg]; f = flag[seg]; order = np.argsort(-r)
        def mean_wo(vals, k):
            if len(vals) <= k: return float("nan")
            v = np.sort(vals)[::-1][k:]; return float(v.mean())
        out[nm] = dict(gross_mean_return_all=float(r.mean()), gross_mean_return_kept=float(r[~f].mean()) if (~f).sum() else float("nan"), gross_mean_return_flagged=float(r[f].mean()) if f.sum() else float("nan"),
                       all_minus_top1=mean_wo(r, 1), kept_minus_top1=mean_wo(r[~f], 1), all_minus_top5=mean_wo(r, 5), kept_minus_top5=mean_wo(r[~f], 5), top1_return_ratio=float(r.max()), top1_is_flagged=bool(f[order[0]]),
                       kept_beats_all_gross=bool(r[~f].mean() > r.mean()) if (~f).sum() else None, kept_beats_all_gross_without_top1=bool(mean_wo(r[~f], 1) > mean_wo(r, 1)) if (~f).sum() > 1 else None,
                       label="GROSS (no costs); raw return_ratio, not winsorised; migrated tokens only")
    ex = set(l.strip() for l in open(os.path.join(BD, "exchange_account.txt")))
    sig = {}
    for l in open(os.path.join(BD, "first_sig_signer.jsonl")):
        d = json.loads(l)
        if d.get("account"): sig[d["account"]] = d.get("signer")
    devs = pd.Series(df.dev.dropna().unique()); recs = devs.map(lambda a: sig.get(a, "__none__"))
    out["cex_dead_end_share_devs"] = float((recs.isin(ex)).mean()); out["no_signer_record_share_devs"] = float((recs == "__none__").mean()); out["signer_known_non_cex_share_devs"] = float(((recs != "__none__") & ~recs.isin(ex)).mean()); out["n_unique_devs"] = int(len(devs))
    out["hop_depth"] = dict(hop1_first_signature_signer="measured (MELT)", hop2="not measured (needs Solana RPC history; see throwaway-chain test for a bounded RPC sample)", hop3="not measured")
    out["verified_label_subset_chen_benchmark"] = "not measured (not in MELT)"; out["hits_already_rugged_before_60s_delay"] = "not measured (decision at migration; MELT min_ratio is a 20-min post-migration statistic)"
    return out
def f3(x): return "not measured" if x is None or x != x else f"{x:.3f}"
def md_section(ex, gates, cost_crit, class_pass):
    L = ["", "## Amendment additions (cost rule, extras, gates)", "",
         "**Cost basis:** DEX pass/fail cost = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2%/side). Measured components are NOT available, so every net figure is at the 2%/side FLOOR (provisional, never counted as a pass); 4%/side is the 2x hurdle column. Gross figures below are labelled GROSS. Binance.US/Kraken/Coinbase rows: not applicable (unlisted tokens).", "",
         "### Gross return check with the largest winner(s) removed (holdout)", "| set | GROSS mean return all | kept | flagged | all minus top-1 | kept minus top-1 | all minus top-5 | kept minus top-5 | top-1 return_ratio (flagged?) |", "|---|---|---|---|---|---|---|---|---|"]
    for nm in ("holdout", "in_sample"):
        e = ex[nm]; L.append(f"| {nm} | {f3(e['gross_mean_return_all'])} | {f3(e['gross_mean_return_kept'])} | {f3(e['gross_mean_return_flagged'])} | {f3(e['all_minus_top1'])} | {f3(e['kept_minus_top1'])} | {f3(e['all_minus_top5'])} | {f3(e['kept_minus_top5'])} | {f3(e['top1_return_ratio'])} ({e['top1_is_flagged']}) |")
    L += ["", f"Kept beats all (gross) in holdout: {ex['holdout']['kept_beats_all_gross']}; without the single largest winner: {ex['holdout']['kept_beats_all_gross_without_top1']}.", "",
          f"### Linkability shares (dev wallets, {ex['n_unique_devs']} unique): first-signature signer is a CEX account (dead end) {f3(ex['cex_dead_end_share_devs'])}; signer known and not CEX {f3(ex['signer_known_non_cex_share_devs'])}; no signer record (invisible) {f3(ex['no_signer_record_share_devs'])}.",
          f"Hop depth: hop 1 measured; hop 2 and 3 not measured. Verified-label subset: {ex['verified_label_subset_chen_benchmark']}. Hits already rugged before a 60 s delay: {ex['hits_already_rugged_before_60s_delay']}.", "",
          "### Permutation stack (gates)", f"- Gate 1 in-sample permutation p: {gates.get('g1_in_sample_permutation_p', gates.get('g1_in_sample_permutation_p', 'not run'))}", f"- Gate 2 walk-forward: monthly lift table above", f"- Gate 3 walk-forward permutation p (last in-sample 30 days): {gates.get('g3_walk_forward_permutation_p_last_in_sample_30d', 'not run')}", f"- Gate 4 holdout placebo p: {gates.get('g4_holdout_placebo_p')}", "",
          f"### Verdict structure", f"- Classification criteria (cost-independent): **{'ALL MET' if class_pass else 'NOT ALL MET'}**.", f"- Cost-dependent criterion at 2%/side floor: {'met' if cost_crit['c5_floor_2pct'] else 'not met'}; at 2x (4%/side): {'met' if cost_crit['c5_at_2x_hurdle_4pct'] else 'not met'}. A pass at the floor is provisional and not counted until measured DEX costs exist.",
          f"- results.json verdict: **{'BLOCKED' if class_pass else 'FAIL'}**{' (classification met; net cost unmeasured)' if class_pass else ''}. DSR/PBO: null (filter confusion-matrix study, no strategy return series); n_trials recorded in results.json. Pending Overseer review (never self-approved)."]
    return L
