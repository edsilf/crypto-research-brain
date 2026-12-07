"""Throwaway funding-chain / funded-<10min-before-launch veto on a sample of MELT devs traced via Solana public RPC. Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, datetime as dt, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(B, "_shared"))
from stats_utils import *; from results_base import make_base; import cost_rules as cr
tok = pd.read_parquet(os.path.join(B, "_shared", "token_table.parquet")); lab = pd.read_csv(os.path.join(B, "2026-12-03-rug-deployer-graveyard", "data", "label.csv"))
tok = tok.merge(lab, left_on="mint", right_on="mint_address"); d0 = tok[tok.dev.notna()].sample(frac=1, random_state=20261203)
first = {}
for dev, mt, lb, t10, mint in zip(d0.dev, d0.mint_ts, d0.label, d0.top10_raw_pct, d0.mint):
    if dev not in first: first[dev] = (float(mt), lb, t10, mint)
rows = []; status = {"total_traced": 0}
for l in open(os.path.join(HERE, "data", "trace.jsonl")):
    r = json.loads(l); dev = r["dev"]; mt, lb, t10, mint = first[dev]; h = r["hops"]; status["total_traced"] += 1
    h0 = h[0] if h else {}; ok0 = h0.get("status") == "ok" and h0.get("funding"); 
    f1 = bool(ok0 and 0 <= mt - h0["funding"]["block_time"] <= 600)
    f2 = False
    if len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") and x.get("sigs_seen", 99) <= 15 for x in h[:3]):
        fs = [x["first_seen"] for x in h[:3]]; f2 = bool(max(fs) - min(fs) <= 600)
    rows.append(dict(dev=dev, mint_ts=mt, label=lb, top10=t10, measured=bool(ok0), high_activity=h0.get("status") == "high_activity_not_traced", n_hops_ok=sum(1 for x in h if x.get("status") == "ok"), F1=f1, F2=f2, any=f1 or f2,
                     h1_status=(h[1].get("status") if len(h) > 1 else None), h1_sigs=(h[1].get("sigs_seen") if len(h) > 1 else None)))
D = pd.DataFrame(rows); M = D[D.measured].copy(); M["high"] = (M.label == "high").values; M = M.sort_values("mint_ts").reset_index(drop=True)
M["week"] = ((M.mint_ts - M.mint_ts.min()) // (7 * 86400)).astype(int); M["terc"] = pd.qcut(M.top10.fillna(M.top10.median()), 3, labels=False, duplicates="drop")
ex = set(l.strip() for l in open(os.path.join(B, "2026-12-03-launch-bundle-screen", "data", "bundle", "exchange_account.txt")))
res = {}; rng = np.random.default_rng(20261203); NP = 2000
def analyse(f, nm, sub=None):
    S = M if sub is None else M[sub]; ff = S[f].values; y = S.high.values; c = confusion(ff, y); rr, lo, hi = lift_ci(ff, y); mh = mantel_haenszel(ff, y, S.terc.values) if ff.sum() and (~ff).sum() else (float("nan"),) * 3
    wk = S.week.values; gr = [np.where(wk == w)[0] for w in np.unique(wk)]; pl = []
    for _ in range(NP):
        yy = y.copy()
        for g in gr: yy[g] = rng.permutation(yy[g])
        pl.append(int((yy & ff).sum()))
    pp = float((np.sum(np.array(pl) >= c["tp"]) + 1) / (NP + 1))
    return dict(name=nm, n=int(len(S)), cm=c, rr=[rr, lo, hi], mh=list(mh), placebo_p=pp, placebo_mean_tp=float(np.mean(pl)), wilson=list(wilson(c["tp"], c["flagged"])))
cut = int(0.7 * len(M)); first70 = M.index < cut
for f in ("F1", "F2", "any"):
    res[f] = dict(all=analyse(f, f), first70=analyse(f, f + " first70", first70), last30=analyse(f, f + " last30", ~first70))
base_rate = float(M.high.mean()); nflag = {f: int(M[f].sum()) for f in ("F1", "F2", "any")}
crit = {f: dict(flagged_ge_100=nflag[f] >= 100, rr_lo_gt_1=bool(res[f]["all"]["rr"][1] > 1) if res[f]["all"]["rr"][1] == res[f]["all"]["rr"][1] else False, placebo_p_lt_0p01=res[f]["all"]["placebo_p"] < 0.01, mh_lo_gt_1=bool(res[f]["all"]["mh"][1] > 1) if res[f]["all"]["mh"][1] == res[f]["all"]["mh"][1] else False) for f in res}
cpass = {f: all(v.values()) for f, v in crit.items()}
cex = float(np.mean([r["h1_status"] is not None for _, r in D.iterrows()]))
shares = dict(traced_devs=int(len(D)), measured_first_funding=int(D.measured.sum()), high_activity_not_traced=int(D.high_activity.sum()), no_sol_increasing_tx_in_first_2=int(((~D.measured) & ~D.high_activity).sum()),
              hop1_funder_high_activity=int((D.h1_status == "high_activity_not_traced").sum()), three_hops_ok=int((D.n_hops_ok >= 3).sum()))
now = dt.datetime.now().astimezone().isoformat(); tsd = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%d")
def f3(x): return "not measured" if x is None or x != x else f"{x:.3f}"
md = ["# Results — throwaway funding-chain / funded-<10-min-before-launch VETO (MELT dev sample traced on Solana public RPC)", f"Run: {now}", "",
      "**Hypothesis:** new coins whose dev wallet was funded within 10 minutes of the mint (F1), or through a chain of fresh wallets (<=15 signatures each, within 10 minutes of each other; F2), are high-risk more often than other coins, so vetoing them helps. Veto only.",
      "**Source note:** `raw/research/2026-12-03-backup-batch-whale-deep.md` (ranked item 2) and `2026-12-03-backup-whale-worked-lineage-traces.md`; plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      f"**Data:** MELT token table + labels (public) and Solana public RPC `https://api.mainnet-beta.solana.com` (getSignaturesForAddress, getTransaction; no Helius key available, ~1-2 calls/s). Sample: random devs (seed 20261203, one token per dev), {len(D)} traced in the time cap (target 400); mint dates {tsd(M.mint_ts.min())} to {tsd(M.mint_ts.max())} in the measured set.",
      "**Venue:** DEX (Solana pump.fun). **cost_model:** not measured (DEX floor 2%/side applies only to return metrics; this study reports classification only, no returns). **Rerun:** `bash run.sh` (resumes the RPC cache, then reruns).", "",
      "## Coverage (what the free RPC allowed)", f"- devs traced: {shares['traced_devs']}; first funding found (measured): {shares['measured_first_funding']}; dev wallet high-activity (>3,000 signatures, not traced, treated as UNMEASURED not clean): {shares['high_activity_not_traced']}; no SOL-increasing tx in the 2 oldest transactions: {shares['no_sol_increasing_tx_in_first_2']}.",
      f"- hop-1 funder itself high-activity (chain stops, F2 undefined): {shares['hop1_funder_high_activity']}; three wallets fully traced: {shares['three_hops_ok']}. Devs not measured and the remainder of the MELT population: 'not measured'.", "",
      f"Measured set n = {len(M)}; base high-risk rate {base_rate:.3f}. Flagged: F1 {nflag['F1']}, F2 {nflag['F2']}, F1 or F2 {nflag['any']}.", "",
      "## Confusion matrices and lift (measured set)", "| flag | segment | n | flagged | rugs caught (TP) | good/medium wrongly flagged (FP) | precision (Wilson) | recall | FPR | risk ratio (95% CI) | MH OR by top10 tercile (95% CI) | placebo p (label perm within week) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for f, d in res.items():
    for sg, a in d.items():
        c = a["cm"]; md.append(f"| {f} | {sg} | {a['n']} | {c['flagged']} | {c['tp']} | {c['fp']} | {f3(c['precision'])} ({f3(a['wilson'][0])}-{f3(a['wilson'][1])}) | {f3(c['recall'])} | {f3(c['fpr'])} | {f3(a['rr'][0])} ({f3(a['rr'][1])}-{f3(a['rr'][2])}) | {f3(a['mh'][0])} ({f3(a['mh'][1])}-{f3(a['mh'][2])}) | {a['placebo_p']:.4f} |")
md += ["", "## Pass bars (classification; sample = all measured devs, no parameter fitted)", "| flag | >=100 flagged | RR CI lower > 1 | placebo p < 0.01 | MH CI lower > 1 | all met |", "|---|---|---|---|---|---|"]
for f, v in crit.items(): md.append(f"| {f} | {v['flagged_ge_100']} | {v['rr_lo_gt_1']} | {v['placebo_p_lt_0p01']} | {v['mh_lo_gt_1']} | {cpass[f]} |")
anyp = cpass["any"]; md += ["", f"**Classification verdict (F1 or F2 veto): {'PASS' if anyp else 'FAIL'}**" + ("" if nflag['any'] >= 100 else f" — insufficient sample: {nflag['any']} flagged tokens (<100) because public RPC throughput limited the sample to {len(D)} devs; with Helius Free this would scale to ~2,000"), "Money verdict: BLOCKED (no returns scored; DEX measured costs unavailable). Pending Overseer review (not self-approved).", "",
       "Limits: heuristic funding trace (first SOL-increasing transaction; relayers, bridges, CEX hot wallets can fool it); wallets with >3,000 signatures untraced; MELT labels are a post-migration heuristic and cover migrated tokens only; dev wallet = mint&swap trader."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
led = [dict(date=now[:16].replace("T", " "), test="Throwaway funding-chain / funded<10min veto (MELT devs, Solana public RPC)", folder="2026-12-03-throwaway-funding-chain-veto", data_range=f"mints {tsd(M.mint_ts.min())}..{tsd(M.mint_ts.max())}", n=f"{len(M)} measured devs; flagged F1 {nflag['F1']}, F2 {nflag['F2']}, any {nflag['any']}",
            metrics=f"any-flag precision {f3(res['any']['all']['cm']['precision'])} vs base {base_rate:.3f}; RR {f3(res['any']['all']['rr'][0])} ({f3(res['any']['all']['rr'][1])}-{f3(res['any']['all']['rr'][2])}); placebo p {res['any']['all']['placebo_p']:.3f}", t_stat="n/a (classification)", verdict=("classification PASS" if anyp else "FAIL" + (" (insufficient sample <100 flagged)" if nflag['any'] < 100 else "")) + "; money BLOCKED - pending Overseer")]
cm = res["any"]["all"]["cm"]
base = make_base("Funding-chain veto flags (F1 funded <=10 min before mint; F2 three fresh wallets within 10 min) vs MELT high-risk label on a Solana-public-RPC traced dev sample", "experimental", "backtested", tsd(M.mint_ts.min()), tsd(M.mint_ts.max()), "DEX (Solana pump.fun to Raydium)",
                 "DEX pass/fail = max(measured all-in, 2%/side); no returns scored; measured components unavailable", 3, "FAIL" if not anyp else "BLOCKED", [] if not anyp else ["money claim blocked: DEX measured costs unavailable"],
                 classification_verdict=("PASS" if anyp else "FAIL") + ("" if nflag["any"] >= 100 else " (insufficient sample)"), holdout_pass=bool(anyp), cost_passfail=dict(dex=cr.dex(None), note="no returns scored"), cost_sensitivity=dict(note="not applicable (no returns scored)"),
                 rugs_caught=cm["tp"], good_tokens_wrongly_flagged=cm["fp"], total_rugs=int(M.high.sum()), total_good_tokens=int((~M.high).sum()), precision=cm["precision"], recall=cm["recall"], false_positive_rate=cm["fpr"], criteria=crit, coverage=shares, summary=dict(base_rate=base_rate, nflag=nflag))
append_results_json(os.path.join(HERE, "results.json"), base, dict(date=now, results=res, coverage=shares, ledger=led, rerun="bash run.sh")); print("\n".join(md[10:34]))
