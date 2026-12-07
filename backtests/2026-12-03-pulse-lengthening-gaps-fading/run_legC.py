"""Leg C: Researcher's locked 'fading' definition (spec 7) on the MELT substitute cohort (buy events only). Implements test_plan-amendment-20261203-2215.md item 3. Rerun: bash run.sh (runs after run_fading.py)"""
import sys, os, json, datetime as dt, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(B, "_shared"))
from stats_utils import *; from results_base import make_base; import cost_rules as cr
TX = os.path.join(B, "2026-12-03-rug-deployer-graveyard", "data", "pre_migration_tx")
coh = pd.read_parquet(os.path.join(B, "2026-12-03-pulse-fresh-token-auc-unique-buyers", "data", "cohort_features.parquet"))
days = sorted(coh.day.unique()); train_days = days[:7]; hold_days = days[7:]
ALPHA = 1 - 0.5 ** (1 / 3.0); HOR = (5, 15, 60)
def tokenrows(mint, mint_ts):
    buys = []; px = []
    for l in open(os.path.join(TX, mint + ".jsonl")):
        r = json.loads(l)
        if "swap" not in r["type"]: continue
        t = r["timestamp"] - mint_ts
        if r.get("price") is not None: px.append((t, abs(r["price"])))
        tm = r["trader_map"]
        if any(v > 0 for v in tm.values()): buys.append(t)
    px.sort(); return np.array(sorted(buys), float), np.array([p[0] for p in px], float), np.array([p[1] for p in px], float)
def first_flag(b, life):
    """first minute index m (end of minute) at which A or B holds; returns (m, trailing10_count, ewma, kind) or None. minutes counted from first trade."""
    if len(b) < 3: return None
    t0 = b[0]; nm = int((life - t0) // 60) + 1; cnt = np.bincount(((b - t0) // 60).astype(int), minlength=nm + 1).astype(float); e = 0.0; peak = 0.0; below = 0
    for m in range(nm):
        e = ALPHA * cnt[m] + (1 - ALPHA) * e; peak = max(peak, e); below = below + 1 if (peak > 0 and e < 0.4 * peak) else 0
        end = t0 + (m + 1) * 60; w = b[(b > end - 600) & (b <= end)]; a = False
        if len(w) >= 21:
            g = np.diff(w); y = np.log1p(g); x = (w[1:] - (end - 600)) / 60.0; xc = x - x.mean(); den = (xc ** 2).sum(); a = bool(den > 0 and (xc * (y - y.mean())).sum() / den > 0.10)
        if a or below >= 3: return end, float(len(w)), float(e), ("A" if a else "B")
    return None
rows = []; ctrl = []
rng = np.random.default_rng(20261203)
for r in coh.itertuples():
    b, pt, pp = tokenrows(r.mint, r.mint_ts)
    if len(b) < 5 or len(pt) < 2: continue
    life = pt[-1]; ff = first_flag(b, life)
    def fwd(t):
        i = np.searchsorted(pt, t, side="right") - 1
        if i < 0: return None
        e = {}
        for H in HOR:
            j = np.searchsorted(pt, t + H * 60, side="right") - 1; e[H] = float(pp[j] / pp[i] - 1) if j >= i else np.nan
        return e
    base = dict(mint=r.mint, day=r.day, train=r.is_train, label=r.label, ret_ratio=r.return_ratio, life_min=life / 60)
    if ff is not None:
        end, c10, e, kind = ff; f = fwd(end)
        if f is not None: rows.append(dict(base, kind=kind, age_min=(end) / 60, c10=c10, ewma=e, **{f"r{H}": f[H] for H in HOR}))
    # control minutes: sampled minute-ends from the token before its first flag (age >= 10 min), up to 3 per token
    lim = ff[0] if ff is not None else life - 3600 * 0
    cand = np.arange(600, max(601, int(lim)), 60)
    if len(cand):
        for t in rng.choice(cand, min(3, len(cand)), replace=False):
            f = fwd(float(t))
            if f is None: continue
            w = b[(b > t - 600) & (b <= t)]
            ctrl.append(dict(mint=r.mint, day=r.day, train=r.is_train, age_min=t / 60, c10=float(len(w)), **{f"r{H}": f[H] for H in HOR}))
F = pd.DataFrame(rows); C = pd.DataFrame(ctrl)
for _d in (F, C):
    for _H in HOR: _d[f'lr{_H}'] = np.log1p(_d[f'r{_H}'].clip(lower=-0.999999))
def stats_for(seg_days, H=15, nboot=1000):
    f = F[F.day.isin(seg_days)].dropna(subset=[f"lr{H}"]); c = C[C.day.isin(seg_days)].dropna(subset=[f"lr{H}"])
    if len(f) < 2 or len(c) < 2: return dict(n_flags=len(f))
    ab = lambda d: np.minimum((d.age_min // 10).astype(int), 6); cuts = np.quantile(C.c10, np.linspace(0.1, 0.9, 9)); cd = lambda d: np.digitize(d.c10, cuts)
    f = f.assign(k=ab(f) * 100 + cd(f)); c = c.assign(k=ab(c) * 100 + cd(c)); cm = c.groupby("k")[f"lr{H}"].mean(); gm = c[f"lr{H}"].mean()
    exp_ = f.k.map(cm).fillna(gm); diff = float((f[f"lr{H}"] - exp_).mean())
    # token-cluster bootstrap of flagged tokens (controls fixed)
    d = (f[f"lr{H}"] - exp_).values; dd = f.day.values; groups = [np.where(dd == k)[0] for k in np.unique(dd)]; bs = []
    for _ in range(nboot):
        ix = np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))]); bs.append(d[ix].mean())
    lo, hi = np.percentile(bs, [2.5, 97.5]); se = float(np.std(bs))
    return dict(raw_mean_flag=float(f[f'r{H}'].mean()), raw_median_flag=float(f[f'r{H}'].median()), raw_mean_control=float(c[f'r{H}'].mean()), raw_median_control=float(c[f'r{H}'].median()), n_flags=int(len(f)), mean_flag=float(f[f"lr{H}"].mean()), mean_control_matched=float(exp_.mean()), diff=diff, diff_ci=[float(lo), float(hi)], t_day_bootstrap=float(diff / se) if se > 0 else None, welch_t_vs_all_controls=welch_t(f[f"lr{H}"], c[f"lr{H}"]), n_controls=int(len(c)),
                share_A=float((f.kind == "A").mean()))
out = {}
for nm, sd in (("train", train_days), ("holdout", hold_days)):
    out[nm] = {H: stats_for(sd, H) for H in HOR}
H15 = out["holdout"][15]
claim = bool(H15.get("n_flags", 0) >= 100 and H15.get("diff") is not None and H15["diff"] < 0 and H15["diff_ci"][1] < 0 and (H15.get("t_day_bootstrap") or 0) < -3)
now = dt.datetime.now().astimezone().isoformat()
def f3(x): return "not measured" if x is None or x != x else f"{x:.4f}"
sec = ["", "## Leg C — Researcher's locked fading definition (spec 7) on the MELT cohort (GROSS, migrated-only, DEX)", f"Cohort: creation days {days[0]}..{days[-1]} (train {train_days[0]}..{train_days[-1]}, holdout {hold_days[0]}..{hold_days[-1]}), {len(coh)} tokens with >=50 curve trades in the first 60 minutes (substitute for the spec's fresh RPC cohort). Flag = first token-minute with (A) trailing-10-min OLS slope of ln(1+gap seconds) on minutes > 0.10 with >= 20 gaps, or (B) EWMA(half-life 3 min) of per-minute buy count < 40% of its peak for 3 consecutive minutes. Forward return = last pre-migration trade price at t+H vs at t (exit at the last pre-migration trade if the token migrates first). Controls = up to 3 random pre-flag minute-ends per token (age >= 10 min) matched on age bucket (10-min) x trailing-10-min buy-count decile (the spec's trailing-count baseline). (primary statistic is the mean of ln(1+gross return) because raw means are dominated by a few huge bonding-curve jumps; raw means/medians are in results_legC.json; this primary-variable choice was made after seeing a raw-mean outlier-driven result and is logged in deviations.md) 'diff' = flagged mean − matched control mean (negative = flagged tokens do worse = fading carries information).", "",
       "| segment | horizon | flags | mean ln(1+ret) flagged | matched control | diff (ln units) (95% CI, day-block bootstrap) | t (diff/bootstrap se) | Welch t vs all controls | share flagged by slope rule |", "|---|---|---|---|---|---|---|---|---|"]
for nm in ("train", "holdout"):
    for H in HOR:
        s = out[nm][H]
        sec.append(f"| {nm} | {H} min | {s.get('n_flags')} | {f3(s.get('mean_flag'))} | {f3(s.get('mean_control_matched'))} | {f3(s.get('diff'))} ({f3(s.get('diff_ci',[None,None])[0])} to {f3(s.get('diff_ci',[None,None])[1])}) | {f3(s.get('t_day_bootstrap'))} | {f3(s.get('welch_t_vs_all_controls'))} | {f3(s.get('share_A'))} |")
sec += ["", f"Spec-7 success needs >= 100 holdout flags, t > 3 on NET 'exit/skip vs stay' at 15 min after 2%/side, and incremental value over trailing count / EWMA level. Gross result (holdout, 15 min): flags {H15.get('n_flags')}, diff {f3(H15.get('diff'))}, CI {f3(H15.get('diff_ci',[None,None])[0])} to {f3(H15.get('diff_ci',[None,None])[1])}: gross information bar {'MET' if claim else 'NOT MET'}. Net: DEX pass/fail cost = max(measured all-in, 2%/side) with measured components missing → floor only; exit-vs-stay is a difference of two same-cost holds so the gross difference does not change at the floor, but a pass cannot be counted until measured costs exist (results.json Leg C verdict: " + ("BLOCKED (gross bar met, costs unmeasured)" if claim else "FAIL (gross bar not met)") + "). Majors descriptive version: the flag rates on BTC/ETH are reported in the Leg A fire-rate table above (descriptive only).", "", "Reading note: a positive diff means flagged tokens did BETTER than matched controls (the opposite of fading). Every MELT token migrated and a bonding-curve price rises with net buying, so prices measured in the minutes before a known migration drift upward by construction; matching on age and trailing buy count does not remove that selection. Treat the sign as survivorship-driven, not as evidence that fading is good news.", "", "Confounds (spec-required commentary): MELT timestamps are whole seconds (zero gaps; ln(1+gap) used); clock-aligned bursts and bots lengthening delays on purpose are not separable here; every token in MELT migrated (survivorship: flagged tokens that died before migration are absent), so fading flags can only be tested on tokens that later succeeded."]
open(os.path.join(HERE, "results.md"), "a").write("\n".join(sec) + "\n")
led = [dict(date=now[:16].replace("T", " "), test="Lengthening-gaps=fading, Leg C locked spec-7 definition (MELT cohort)", folder="2026-12-03-pulse-lengthening-gaps-fading", data_range=f"creation days {days[0]}..{days[-1]} (holdout {hold_days[0]}..)", n=f"holdout flags {H15.get('n_flags')}",
            metrics=f"15-min GROSS diff flagged − matched control {f3(H15.get('diff'))} (CI {f3(H15.get('diff_ci',[None,None])[0])} to {f3(H15.get('diff_ci',[None,None])[1])})", t_stat=f3(H15.get("t_day_bootstrap")), verdict=("gross bar met, net BLOCKED (DEX costs unmeasured)" if claim else "FAIL (gross bar not met)") + " - pending Overseer")]
base = make_base("Locked spec-7 fading definition (log-gap slope / EWMA below peak) on a MELT pump.fun cohort vs trailing-count-matched controls", "experimental", "backtested", days[0], days[-1], "DEX (Solana pump.fun, MELT migrated tokens)", "DEX pass/fail = max(measured all-in, 2%/side); measured components unavailable; gross only", 2, "BLOCKED" if claim else "FAIL",
                 ["net-of-cost result not countable: measured DEX swap fee, priority/gas, tips, MEV, slippage missing"] if claim else [], classification_verdict=("gross bar met" if claim else "gross bar not met"), holdout_pass=claim, cost_passfail=dict(dex=cr.dex(None)), cost_sensitivity=dict(note="not applicable to unlisted DEX tokens"), t_stat=H15.get("t_day_bootstrap"), summary=out)
append_results_json(os.path.join(HERE, "results_legC.json"), base, dict(date=now, results=out, ledger=led))
print("\n".join(sec[:20]))
