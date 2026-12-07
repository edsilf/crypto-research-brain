"""Pulse VETO baseline (BTC/ETH Kraken aggressor flow). Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, glob, datetime as dt
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "_shared"))
from stats_utils import *
from results_base import make_base
import cost_rules as cr
import pulse_engine as pe
START = os.environ.get('START', '2026-11-19'); END = os.environ.get('END', '2026-12-02')
COSTROWS = {'BTC': cr.cex_rows('BTC'), 'ETH': cr.cex_rows('ETH')}
DATA = os.path.join(HERE, "data"); B_DRAW = 2000; C = COSTROWS['BTC']['binance_us']['passfail_rt'] / 2  # primary net columns: Binance.US row, pass/fail cost (0.70% RT floor binds), per side
PAIRS = ("XBTUSD", "ETHUSD")
QS = (0.90, 0.95, 0.99)
def pctf(x, nd=3): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{100*x:.{nd}f}%"

def build_configs(fl):
    cfgs = []  # (cond, params, stat array, side cond array, direction 'ge'|'le')
    for W in (30, 60, 300):
        f = fl.feat_counts(W); n_ok = f["all"] >= 5
        for q in QS:
            cfgs.append(("BUY_BURST", dict(W=W, q=q), f["ratio_buy"], n_ok & (f["buy_share"] >= 0.65), "ge"))
            cfgs.append(("SELL_BURST", dict(W=W, q=q), f["ratio_sell"], n_ok & ((1 - f["buy_share"]) >= 0.65), "ge"))
            cfgs.append(("ANY_BURST", dict(W=W, q=q), f["ratio_all"], np.ones(fl.n, bool), "ge"))
    for N in (50, 100, 200):
        cv = fl.feat_cv(N)
        for q in QS: cfgs.append(("CLOCKWORK", dict(N=N, q=q), cv, ~np.isnan(cv), "le"))
    for tau in (10, 30):
        h = fl.feat_hawkes(tau)
        for q in QS: cfgs.append(("HAWKES_INTENSITY", dict(tau=tau, q=q), h, np.ones(fl.n, bool), "ge"))
    for W in (60, 300):
        c = fl.feat_conc(W)
        for q in QS: cfgs.append(("CONCENTRATION", dict(W=W, q=q), c, ~np.isnan(c), "ge"))
    return cfgs

def make_flag(cfg, fit_mask):
    cond, p, stat, ok, direction = cfg; q = p["q"]
    v = stat[fit_mask & ok & ~np.isnan(stat)]
    thr = np.quantile(v, q) if direction == "ge" else np.quantile(v, 1 - q)
    flag = ok & ~np.isnan(stat) & ((stat >= thr) if direction == "ge" else (stat <= thr))
    return flag, float(thr)

def matched_p(fl, ev, pool_mask, key, outcome, worse="low", B=B_DRAW, seed=3):
    rng = np.random.default_rng(seed); keys = key[ev]; res = np.zeros(B); tot = len(ev)
    for k in np.unique(keys):
        pool = np.where(pool_mask & (key == k))[0]; m = int((keys == k).sum())
        if len(pool) == 0: return float("nan"), float("nan")
        vals = outcome[pool]; res += vals[rng.integers(0, len(pool), (B, m))].sum(axis=1)
    res /= tot; obs = float(np.nanmean(outcome[ev]))
    p = (1 + (res <= obs).sum()) / (B + 1) if worse == "low" else (1 + (res >= obs).sum()) / (B + 1)
    return float(p), float(res.mean())

def evaluate(fl, flag, seg_mask, vol_dec):
    n = fl.n; idx = np.where(flag & seg_mask)[0]; ev = pe.declust(idx, fl.D, 900)
    grid = np.where(seg_mask & ~flag & (np.arange(n) % 90 == 0))[0]
    mae5 = fl.out[300]["mae"]; rng5 = fl.out[300]["range"]
    r = dict(n_events=int(len(ev)), n_flag_decisions=int(len(idx)), flag_share=float((flag & seg_mask).sum() / max(1, seg_mask.sum())), n_grid=int(len(grid)))
    if len(ev) < 2: return r, ev, grid
    hour = fl.hour; volkey = hour * 100 + vol_dec
    out = {}
    for H in (300, 900):
        o = fl.out[H]
        net = net_multiple(o["ret"], C) - 1
        out[H] = dict(mae_flag=float(np.nanmean(o["mae"][ev])), mae_grid=float(np.nanmean(o["mae"][grid])), range_flag=float(np.nanmean(o["range"][ev])), range_grid=float(np.nanmean(o["range"][grid])),
                      netret_flag=float(np.nanmean(net[ev])), netret_grid=float(np.nanmean(net[grid])))
    r["h"] = out
    r["t_mae5"] = welch_t(mae5[ev], mae5[grid]); r["t_range5"] = welch_t(rng5[ev], rng5[grid])
    pm = seg_mask & ~flag
    r["p_mae5_hour"], r["mae5_hour_matched_mean"] = matched_p(fl, ev, pm, hour, mae5, "low")
    r["p_mae5_vol"], r["mae5_vol_matched_mean"] = matched_p(fl, ev, pm, volkey, mae5, "low")
    r["p_range5_hour"], _ = matched_p(fl, ev, pm, hour, rng5, "high")
    r["p_range5_vol"], _ = matched_p(fl, ev, pm, volkey, rng5, "high")
    return r, ev, grid

def run_pair(pair):
    cw = [d for d in pe.common_window(DATA, PAIRS) if START <= d <= END]; o, meta = pe.load_orders(DATA, pair, cw)
    fl = pe.Flow(o); ins = fl.seg == 0; hold = fl.seg == 1
    cuts = np.quantile(fl.trail_range5[ins], np.linspace(0.1, 0.9, 9)); vol_dec = np.digitize(fl.trail_range5, cuts)
    cfgs = build_configs(fl)
    # in-sample selection per condition
    table = []; best = {}
    for cfg in cfgs:
        flag, thr = make_flag(cfg, ins)
        idx = np.where(flag & ins)[0]; ev = pe.declust(idx, fl.D, 900)
        if len(ev) < 100: table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n_events=int(len(ev)), t_mae5=float("nan"))); continue
        grid = np.where(ins & ~flag & (np.arange(fl.n) % 90 == 0))[0]
        t = welch_t(fl.out[300]["mae"][ev], fl.out[300]["mae"][grid])
        table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n_events=int(len(ev)), t_mae5=t))
        if cfg[0] not in best or t < best[cfg[0]][0]: best[cfg[0]] = (t, cfg, thr)
    results = {}
    for cond, (t, cfg, thr) in best.items():
        flag_f, thr_ins = make_flag(cfg, ins)   # frozen thresholds from in-sample; applied to all decisions
        r_in, ev_in, grid_in = evaluate(fl, flag_f, ins, vol_dec)
        r_ho, ev_ho, grid_ho = evaluate(fl, flag_f, hold, vol_dec)
        # walk-forward inside in-sample: fit thresholds on first 50% (purged), test on 50%-70%
        fit = ins & (fl.D < fl.cut50 - 3700); test = ins & (fl.D >= fl.cut50)
        flag_wf, thr_wf = make_flag(cfg, fit)
        r_wf, _, _ = evaluate(fl, flag_wf, test, vol_dec)
        # veto evaluation on 15-min grid reference entries
        ref = lambda m: np.where(m & (np.arange(fl.n) % 90 == 0))[0]
        vet = {}
        for nm_, m in (("in_sample", ins), ("holdout", hold)):
            rr = ref(m); net = net_multiple(fl.out[900]["ret"][rr], C) - 1; fv = flag_f[rr]
            dd = pd.to_datetime(fl.D[rr], unit="s", utc=True).strftime("%Y-%m-%d").values
            diff = day_block_bootstrap_diff(net, fv, dd, 1000) if fv.sum() else (float("nan"),) * 3
            byrow = {}
            asset = 'BTC' if pair == 'XBTUSD' else 'ETH'
            for rn, rw_ in COSTROWS[asset].items():
                for mult in (1, 2):
                    c_ = mult * rw_['passfail_rt'] / 2; nn = net_multiple(fl.out[900]['ret'][rr], c_) - 1
                    byrow[f'{rn}_x{mult}'] = dict(rt_cost=2 * c_, mean_all=float(nn.mean()), mean_kept=float(nn[~fv].mean()), mean_vetoed=float(nn[fv].mean()) if fv.sum() else float('nan'))
            vet[nm_] = dict(by_cost_row=byrow, n_ref=int(len(rr)), n_vetoed=int(fv.sum()), mean_all=float(net.mean()), mean_kept=float(net[~fv].mean()), mean_vetoed=float(net[fv].mean()) if fv.sum() else float("nan"), diff_kept_minus_all=diff[0], diff_ci=[diff[1], diff[2]])
        pass_ho = bool(r_ho["n_events"] >= 100 and r_ho.get("t_mae5", np.nan) < -3 and r_ho.get("p_mae5_hour", 1) < 0.01 and r_ho.get("p_mae5_vol", 1) < 0.05)
        flags_per_day = float((flag_f & (ins | hold)).sum() / max(1, (ins | hold).sum()) * 8640)
        results[cond] = dict(params=cfg[1], thr=thr_ins, in_sample=r_in, holdout=r_ho, walk_forward=r_wf, veto=vet, passed=pass_ho, flag_decisions_per_day=flags_per_day)
        results[cond]["_flag"] = flag_f
    # buy and hold over the whole decision span (net one round trip 15bps/side)
    bh = float(net_multiple(fl.price[-1] / fl.price[0] - 1, C) - 1) if False else float((fl.p0[-1] / fl.p0[0]) * (1 - C) / (1 + C) - 1)
    bh_hold = float(net_multiple(fl.p0[hold][-1] / fl.p0[hold][0] - 1, C) - 1)
    hawk = pe.hawkes_branching(o, 60) + pe.hawkes_branching(o, 10)
    return dict(pair=pair, meta=meta, results=results, table=table, buyhold=dict(full=bh, holdout=bh_hold), hawkes=hawk, n_dec=fl.n, n_ins=int(ins.sum()), n_hold=int(hold.sum()),
                span=[float(fl.D[0]), float(fl.D[-1]), float(fl.cut)], fl=fl, ins=ins, hold=hold)

def main():
    run_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"); P = {p: run_pair(p) for p in PAIRS}
    ts = lambda x: dt.datetime.fromtimestamp(x, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    L = ["# Pulse VETO baseline — BTC / ETH aggressor-order flow (Kraken public trades)\n",
         f"Run: {run_date}. Rerun on fresh data with ONE command: `bash run.sh` (fetches any missing UTC days from Kraken, reruns every number below, rewrites this file and results.json, appends to ../LEDGER.md). To roll the window, edit START/END in run.sh.\n",
         "## Hypothesis\nBurst / clockwork-gap / Hawkes-intensity / concentration conditions in public order flow precede WORSE short-term outcomes (larger adverse move, higher volatility) than matched random windows, so vetoing entries under those conditions would help. Veto-only: no entry strategy is built (the Owner/CFO scope). Pre-registered in `test_plan.md` before any outcome was computed; deviations/implementation notes in `deviations.md`.\n",
         "## Source notes\n`raw/research/2026-12-03-batch-03-pulse-theories.md`, `pulse-inter-trade-gaps.md`, `pulse-hawkes-intensity.md`; Overseer reviews (REJECT as buy signal; SHRINK to veto/manipulation-screen use).\n"]
    L.append("## Data\nKraken spot public trades, `GET https://api.kraken.com/0/public/Trades?pair=XBTUSD|ETHUSD&since=<ns>&count=1000` (side = taker/aggressor side). Never Binance. Fetched by `fetch_kraken_trades.py`; cached in `data/` (csv.gz per pair-day).\n")
    L.append("| pair | UTC days | raw trades | aggressor orders (merged) | zero-gap share raw → merged | first order | last order |\n|---|---|---|---|---|---|---|")
    for p in PAIRS:
        m = P[p]["meta"]; L.append(f"| {p} | {m['days']} | {m['raw_trades']:,} | {m['orders']:,} | {100*m['zero_gap_share_raw']:.1f}% → {100*m['zero_gap_share_merged']:.1f}% | {ts(m['first_t'])} | {ts(m['last_t'])} |")
    L.append("\nTimestamp audit: Kraken timestamps carry sub-microsecond float precision but many trades of one taker order share one timestamp (zero-gap share above); trades with identical (timestamp, side) are merged into one aggressor order.\n")
    L.append(f"## Method\nSee `test_plan.md` for the exact definitions. Decisions every 10 s after a 24 h warm-up; entry fill = first aggressor order ≥ 1 s after the decision; forward 5/15 min outcomes; flagged events declustered by 15 min; net figures use the binding cost rule (Binance.US row = 0.70% RT floor; Kraken T1 1.60% RT + measured spread/slippage; Coinbase Advanced Intro 1.80% RT + measured; each also at 2x; see cost_model.json); chronological split at the 70% mark of the time span: in-sample {ts(P['XBTUSD']['span'][0])} → purge → cut {ts(P['XBTUSD']['span'][2])}, holdout after the cut (BTC dates; ETH uses its own span). Parameters chosen in-sample only (min Welch t of 5-min MAE vs unflagged 15-min grid, ≥100 declustered events); frozen; ONE holdout run.\n")
    for p in PAIRS:
        R = P[p]; L.append(f"## {p}: chosen configurations (in-sample) and results\n")
        L.append(f"Decisions: {R['n_dec']:,} (in-sample {R['n_ins']:,}; holdout {R['n_hold']:,}). Buy-and-hold net of one round trip at the Binance.US-row pass/fail cost over the decision span: {pctf(R['buyhold']['full'],2)}; over the holdout span: {pctf(R['buyhold']['holdout'],2)}.\n")
        L.append("| condition | chosen params | threshold | flags/day (decisions) | in-sample events | in-sample t (MAE5) | holdout events | holdout t (MAE5) | holdout p hour-matched | holdout p vol-matched | holdout verdict |\n|---|---|---|---|---|---|---|---|---|---|---|")
        for cond, r in R["results"].items():
            i, h = r["in_sample"], r["holdout"]
            L.append(f"| {cond} | {r['params']} | {r['thr']:.4g} | {r['flag_decisions_per_day']:.0f} | {i['n_events']} | {fnum(i.get('t_mae5'),2)} | {h['n_events']} | {fnum(h.get('t_mae5'),2)} | {fnum(h.get('p_mae5_hour'),4)} | {fnum(h.get('p_mae5_vol'),4)} | {'PASS' if r['passed'] else ('insufficient sample' if h['n_events'] < 100 else 'FAIL')} |")
        L.append("\n### Outcome means: flagged (declustered) vs unflagged 15-min grid vs matched-random (5-min horizon; MAE = min forward price / entry − 1, gross; negative = worse for a long)\n")
        L.append("| condition | segment | events | MAE5 flagged | MAE5 unflagged grid | MAE5 hour-matched random | MAE5 vol-matched random | RANGE5 flagged | RANGE5 grid | t (RANGE5) | net RET15 flagged | net RET15 grid |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
        for cond, r in R["results"].items():
            for nm_ in ("in_sample", "holdout", "walk_forward"):
                x = r[nm_ if nm_ != "walk_forward" else "walk_forward"]
                if "h" not in x: L.append(f"| {cond} | {nm_} | {x['n_events']} | not measured (<2 events) | | | | | | | | |"); continue
                h5 = x["h"][300]; h15 = x["h"][900]
                L.append(f"| {cond} | {nm_} | {x['n_events']} | {pctf(h5['mae_flag'])} | {pctf(h5['mae_grid'])} | {pctf(x['mae5_hour_matched_mean'])} | {pctf(x['mae5_vol_matched_mean'])} | {pctf(h5['range_flag'])} | {pctf(h5['range_grid'])} | {fnum(x['t_range5'],2)} | {pctf(h15['netret_flag'])} | {pctf(h15['netret_grid'])} |")
        L.append("\n### Veto evaluation on the reference set (every 15-min-grid decision as a hypothetical long, 15-min hold, net of the Binance.US-row pass/fail cost (0.70% RT floor binding); other rows and 2x in results.json; not a strategy)\n")
        L.append("| condition | segment | reference entries | vetoed | mean net RET15 all | kept | vetoed | kept − all (day-block 95% CI) |\n|---|---|---|---|---|---|---|---|")
        for cond, r in R["results"].items():
            for nm_ in ("in_sample", "holdout"):
                v = r["veto"][nm_]; L.append(f"| {cond} | {nm_} | {v['n_ref']} | {v['n_vetoed']} | {pctf(v['mean_all'])} | {pctf(v['mean_kept'])} | {pctf(v['mean_vetoed'])} | {pctf(v['diff_kept_minus_all'],4)} ({pctf(v['diff_ci'][0],4)} to {pctf(v['diff_ci'][1],4)}) |")
        hk = pd.DataFrame(R["hawkes"]); 
        L.append(f"\n### Descriptive Hawkes branching ratio (count-statistics estimator, per UTC day; descriptive only — regime shifts bias n upward, Filimonov & Sornette)\n")
        L.append("| bin | side | days | median n̂ | min | max |\n|---|---|---|---|---|---|")
        for (b_, s_), g in hk.groupby(["bin_s", "side"]): L.append(f"| {b_} s | {s_} | {len(g)} | {g.n_hat.median():.3f} | {g.n_hat.min():.3f} | {g.n_hat.max():.3f} |")
        L.append("")
    nP = sum(1 for p in PAIRS for r in P[p]["results"].values() if r["passed"]); nT = sum(len(P[p]["results"]) for p in PAIRS)
    L.append(f"## Verdict (pre-registered bar: ≥100 declustered events, Welch t < −3 on 5-min MAE, hour-matched permutation p < 0.01, vol-matched p < 0.05, in the HOLDOUT)\n")
    L.append("| pair | condition | verdict | Bonferroni-adjusted hour-matched p (×" + str(nT) + ") |\n|---|---|---|---|")
    for p in PAIRS:
        for cond, r in P[p]["results"].items():
            h = r["holdout"]; pa = h.get("p_mae5_hour"); L.append(f"| {p} | {cond} | {'PASS' if r['passed'] else ('insufficient sample' if h['n_events'] < 100 else 'FAIL')} | {fnum(min(1, pa*nT) if pa is not None and pa == pa else None, 4)} |")
    L.append(f"\n**{nP} of {nT} pair×condition tests pass the pre-registered holdout bar.**\n")
    L.append("## Limits\nSingle venue (Kraken), one 14-day window, one regime; volatility clustering means any activity flag mechanically precedes bigger moves — the vol-matched baseline is the fair comparison; second-resolution price extremes; thresholds in-sample-selected from 48 configurations per pair (holdout is the clean test). 1-s decision latency assumed; manual execution on a retail venue would be slower, which only weakens a veto's usefulness at these horizons. No stop/sizing/risk-limit simulation (flag study).")
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(L) + "\n")
    # results.json: headline = BUY_BURST on XBTUSD (the CFO's question)
    hp = P["XBTUSD"]; hr = hp["results"].get("BUY_BURST"); fl = hp["fl"]
    rr = np.where((np.arange(fl.n) % 90 == 0))[0]; net = net_multiple(fl.out[900]["ret"][rr], C) - 1
    flg = hr["_flag"][rr] if hr else np.zeros(len(rr), bool)
    dd = pd.to_datetime(fl.D[rr], unit="s", utc=True).strftime("%Y-%m-%d").values
    eq_b = pd.Series(100 * net).groupby(dd).sum().cumsum(); eq_s = pd.Series(100 * np.where(flg, 0.0, net)).groupby(dd).sum().cumsum()
    allres = {p: {c: {k: v for k, v in r.items() if k != "_flag"} for c, r in P[p]["results"].items()} for p in PAIRS}
    ho = hr["holdout"] if hr else {}
    base = dict(method="Pulse VETO baseline: do aggressor-buy bursts (and sell-burst, any-burst, clockwork-gap, Hawkes-intensity, concentration controls) precede worse 5-min outcomes than matched random windows in BTC/ETH (Kraken)? Veto-only, no entry strategy.",
        category="experimental", status="backtested", test_window=dict(start=ts(hp["span"][0]), end=ts(hp["span"][1])), holdout_window=dict(start=ts(hp["span"][2]), end=ts(hp["span"][1])),
        trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None, t_stat=ho.get("t_mae5"), baseline_return_pct=None, holdout_pass=bool(hr["passed"]) if hr else None,
        headline="BUY_BURST on XBTUSD; t_stat = holdout Welch t of 5-min MAE (flagged vs unflagged); negative = flagged worse",
        tests_passed=nP, tests_total=nT, per_condition=allres, buy_and_hold_net={p: P[p]["buyhold"] for p in PAIRS},
        equity_curve=dict(strategy=[[d, float(v)] for d, v in eq_s.items()], baseline=[[d, float(v)] for d, v in eq_b.items()],
                          note="BTC reference entries every 15 min (long, 15-min hold, 15 bps/side), cumulative sum of per-entry net return in % points, non-compounding; baseline = all entries, strategy = entries vetoed when the frozen BUY_BURST flag was on; not a trading strategy"),
        notes="trade metrics null: veto/filter study, not a strategy; see results.md")
    gates = {p: {c: dict(g1_in_sample_permutation_p=r["in_sample"].get("p_mae5_hour"), g2_walk_forward_t_mae5=r["walk_forward"].get("t_mae5"), g3_walk_forward_permutation_p=r["walk_forward"].get("p_mae5_hour"), g4_holdout_t_mae5=r["holdout"].get("t_mae5"), g4_holdout_p=r["holdout"].get("p_mae5_hour")) for c, r in P[p]["results"].items()} for p in PAIRS}
    base.update(make_base(base["method"], "experimental", "backtested", ts(hp["span"][0]), ts(hp["span"][1]), "Kraken spot public trades (flow data); cost rows Binance.US / Kraken T1 / Coinbase Advanced Intro",
        "binding rule 2026-12-03 22:20: CEX pass/fail = max(taker both legs + measured spread + slippage, 0.70% RT), also at 2x; measured spread/slippage from live Kraken books (cost_model.json)", 96,
        "PASS" if nP else "FAIL", [], classification_verdict="PASS" if nP else "FAIL", holdout_pass=bool(hr["passed"]) if hr else None,
        cost_passfail=dict(btc=COSTROWS["BTC"], eth=COSTROWS["ETH"], note="gross MAE/RANGE outcomes are cost-free; only the veto-evaluation net columns use these costs (report-only secondary)"), cost_sensitivity=cr.sensitivity("BTC"),
        dsr_pbo_reason="veto/flag study: no strategy return series; n_trials = 48 configs x 2 pairs", permutation_gates=gates, rugs_caught=None, good_tokens_wrongly_flagged=None))
    base["test_window"] = dict(start=ts(hp["span"][0]), end=ts(hp["span"][1])); base["t_stat"] = ho.get("t_mae5")
    ledger = [dict(date=run_date, test="Pulse veto baseline (BTC/ETH Kraken, buy-burst headline)", folder=os.path.basename(HERE), data_range=f"{ts(hp['span'][0])} to {ts(hp['span'][1])}",
                   n=f"{hp['n_dec']:,} decisions/pair; BUY_BURST BTC holdout events {ho.get('n_events','not measured')}",
                   metrics=f"{nP}/{nT} pair×condition tests pass holdout bar; BUY_BURST BTC holdout MAE5 flagged {pctf(ho['h'][300]['mae_flag']) if 'h' in ho else 'not measured'} vs grid {pctf(ho['h'][300]['mae_grid']) if 'h' in ho else 'not measured'}; vol-matched p {fnum(ho.get('p_mae5_vol'),4)}",
                   t_stat=fnum(ho.get("t_mae5"), 2), verdict=("PASS" if nP else "FAIL") + " vs bar (pending Overseer)")]
    append_results_json(os.path.join(HERE, "results.json"), base, dict(ledger=ledger, date=run_date, tests_passed=nP, tests_total=nT, t_stat=ho.get("t_mae5")))
    print("done", nP, nT)
if __name__ == "__main__": main()
