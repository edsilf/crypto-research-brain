"""Spec 4 jittered-bot simulation. Rerun: bash run.sh (no data needed). Seed fixed."""
import numpy as np, json, sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from stats_utils import wilson, jclean, append_results_json
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(20261203)
N_TR = 200; RUNS = 500
def modal_gap(g):
    g = g[g > 0]
    if len(g) == 0: return 0.0
    lg = np.log(g); edges = np.arange(lg.min() - 1e-9, lg.max() + np.log(1.10), np.log(1.10))
    h, e = np.histogram(lg, bins=edges); k = int(np.argmax(h)); return float(np.exp((e[k] + e[k + 1]) / 2))
def rule(times):
    g = np.diff(times); cv = g.std(ddof=1) / g.mean(); m = modal_gap(g)
    ms = float(np.mean(np.abs(g - m) <= 0.05 * m)) if m > 0 else 0.0
    return cv, ms, (cv < 0.35) and (ms > 0.30), cv < 0.35, ms > 0.30
def bot(sigma):
    g = 4.0 * np.exp(rng.normal(0, sigma, N_TR - 1)); return np.concatenate([[0.0], np.cumsum(g)])
def poisson(): return np.concatenate([[0.0], np.cumsum(rng.exponential(1 / 0.25, N_TR - 1))])
def hawkes(n=0.5, decay=2.0, mu=0.125, burn=100.0, T=2500.0):
    k = rng.poisson(mu * T); par = rng.uniform(0, T, k); ev = [par]; cur = par
    while len(cur):
        c = rng.poisson(n, len(cur)); child = np.repeat(cur, c) + rng.exponential(decay, c.sum()); child = child[child < T]; ev.append(child); cur = child
    t = np.sort(np.concatenate(ev)); t = t[t > burn]
    return t[:N_TR] if len(t) >= N_TR else None
def summarize(res): 
    a = np.array(res, float); k = int(a[:, 2].sum()); n = len(a)
    return dict(n_runs=n, flag_rate=k / n, flag_ci95=wilson(k, n), cv_only_rate=float(a[:, 3].mean()), metronome_only_rate=float(a[:, 4].mean()), median_cv=float(np.median(a[:, 0])), median_metronome_share=float(np.median(a[:, 1])))
out = {"bot": {}, "human": {}}
for sigma in (0, 0.05, 0.15, 0.30, 0.50):
    for wallets in (6, 20):
        for sj in (0, 0.01, 0.05, 0.10):
            res = [rule(bot(sigma)) for _ in range(RUNS)]  # wallets and size jitter do not enter a timing-only rule; each cell is an independent set of draws
            out["bot"][f"sigma={sigma}|wallets={wallets}|size_jitter={sj}"] = summarize(res)
out["human"]["poisson"] = summarize([rule(poisson()) for _ in range(RUNS)])
hh = []; 
while len(hh) < RUNS:
    t = hawkes()
    if t is not None: hh.append(rule(t))
out["human"]["hawkes_n0.5_2s"] = summarize(hh)
# success rule
lowj = [v for k, v in out["bot"].items() if ("sigma=0|" in k or "sigma=0.05|" in k or "sigma=0.15|" in k) and k.endswith(("size_jitter=0", "size_jitter=0.01")) and "wallets=6" in k]
bot_min = min(v["flag_rate"] for v in lowj); bot15 = [v["flag_rate"] for k, v in out["bot"].items() if "sigma=0.15|wallets=6" in k]
pois = out["human"]["poisson"]["flag_rate"]; hawk = out["human"]["hawkes_n0.5_2s"]["flag_rate"]
success = bool(bot_min >= 0.80 and pois <= 0.05 and hawk <= 0.05)
summ = dict(min_bot_flag_rate_sigma_le_0p15_6wallets_size_0_1pct=bot_min, bot_flag_rate_sigma_0p15_6wallets=bot15, poisson_flag_rate=pois, hawkes_flag_rate=hawk,
            rule_usable_as_skip_flag=success, evades_at_sigma_0p15=bool(min(bot15) < 0.80))
sigma_tab = {s: float(np.mean([v["flag_rate"] for k, v in out["bot"].items() if k.startswith(f"sigma={s}|wallets=6")])) for s in (0, 0.05, 0.15, 0.3, 0.5)}
now = dt.datetime.now().astimezone().isoformat()
md = ["# Results — jittered-bot simulation (spec 4)", f"Run: {now}", "", "**Hypothesis:** a timing-only MACHINE rule (CV<0.35 and metronome share>30%) flags jittered bots but not human-like flow.",
      "**Source:** Researcher spec 4 (`raw/research/2026-12-03-pulse-backtest-specs.md`); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      "**Venue:** n/a (simulation). **cost_model:** none (no returns). **Data:** synthetic, seed 20261203, 200 trades/run, 500 runs/cell.", "**Rerun:** `bash run.sh`", "",
      "## Flag rate of the MACHINE rule", "| process | flag rate (95% Wilson) | CV<0.35 alone | metronome>30% alone | median CV | median metronome share |", "|---|---|---|---|---|---|"]
for s in (0, 0.05, 0.15, 0.30, 0.50):
    k = f"sigma={s}|wallets=6|size_jitter=0"; v = out["bot"][k]
    md.append(f"| bot sigma={s} (6 wallets, 0% size jitter) | {v['flag_rate']:.3f} ({v['flag_ci95'][0]:.3f}-{v['flag_ci95'][1]:.3f}) | {v['cv_only_rate']:.3f} | {v['metronome_only_rate']:.3f} | {v['median_cv']:.3f} | {v['median_metronome_share']:.3f} |")
for k in ("poisson", "hawkes_n0.5_2s"):
    v = out["human"][k]; md.append(f"| human null {k} | {v['flag_rate']:.3f} ({v['flag_ci95'][0]:.3f}-{v['flag_ci95'][1]:.3f}) | {v['cv_only_rate']:.3f} | {v['metronome_only_rate']:.3f} | {v['median_cv']:.3f} | {v['median_metronome_share']:.3f} |")
md += ["", "All 40 bot cells (5 sigma x 2 wallet counts x 4 size-jitter settings) are in `results.json`; wallets and size jitter cannot change a timing-only rule and the cells agree within sampling noise.", "",
       "## Spec-4 success rule", f"- Minimum bot flag rate at sigma<=0.15, 6 wallets, 0-1% size jitter: {bot_min:.3f} (bar >= 0.80)", f"- Poisson false-flag rate: {pois:.3f} (bar <= 0.05)", f"- Hawkes-human false-flag rate: {hawk:.3f} (bar <= 0.05)",
       f"- Rule usable as a skip flag: **{'PASS' if success else 'FAIL'}** vs spec-4 bar; evades at sigma=0.15: {summ['evades_at_sigma_0p15']}", "", "**Verdict:** " + ("PASS" if success else "FAIL") + " against the locked spec-4 bar, pending Overseer review (not self-approved).",
       "", "Notes: metronome share uses a modal-gap estimate from log-spaced bins (ratio 1.10, plan). Synthetic data only; no market calibration run (optional in spec)."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
run = dict(date=now, cells=out, summary=summ, rerun="bash run.sh")
base = dict(method="Monte Carlo jittered-bot vs human-null false-flag test of CV<0.35 & metronome>30% rule", category="experimental", status="backtested", venue="n/a (simulation)", cost_model="none (no returns scored)",
            test_window=dict(start=None, end=None), trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None, t_stat=None, baseline_return_pct=None, holdout_pass=None,
            equity_curve=dict(strategy=[], baseline=[]), dsr=None, pbo=None, dsr_pbo_null_reason="simulation of a flag rule; no return series", n_trials=5 * 2 * 4 + 2,
            verdict=("PASS" if success else "FAIL"), verdict_note="vs locked spec-4 bar; pending Overseer review", blocked_reasons=[], summary=summ, bot_flag_by_sigma_6wallets=sigma_tab,
            results_note="filter/flag simulation: trade metrics not applicable (null)")
append_results_json(os.path.join(HERE, "results.json"), base, run)
row = f"| {now[:10]} | pulse-jittered-bot-sim (spec 4) | 2026-12-03-pulse-jittered-bot-sim | synthetic (seed 20261203) | {RUNS} runs/cell, 42 cells | min bot flag {bot_min:.2f}; Poisson FP {pois:.3f}; Hawkes FP {hawk:.3f} | n/a | {'PASS' if success else 'FAIL'} vs spec-4 bar (pending Overseer) |"
open(os.path.join(HERE, "ledger_row.txt"), "w").write(row + "\n"); print(json.dumps(summ, indent=1)); print(sigma_tab)
