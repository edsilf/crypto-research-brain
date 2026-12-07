#!/usr/bin/env python3
"""B07 item 3: cross-sectional momentum, long-only weekly, Coinbase USD universe. Co-primaries J/K=(1,1),(2,2) pre-committed. Plan: test_plan.md."""
import sys, os, glob, json, math, datetime as dt, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07port as BP
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE, "exports"), exist_ok=True)
FIT_ONLY = bool(os.environ.get("FIT_ONLY")); PFc = 160.0 / 1e4   # batch Amendment 1: Kraken taker 160 RT for every name (lower bound: alts spread not measured; BTC/ETH true PF 162.6-165.0)
STABLE = {"USDT", "USDC", "DAI", "PYUSD", "EURC", "GUSD", "PAX", "BUSD", "USDS"}; WRAP = {"WBTC", "CBETH", "CBBTC", "WETH", "STETH"}
O, C, Q = {}, {}, {}; excl = {}
for f in sorted(glob.glob(os.path.join(L.DATA, "xs", "cb_86400_*-USD.csv"))):
    base = os.path.basename(f)[9:-8]
    if base in STABLE or base in WRAP: excl[base] = "plan list"; continue
    df = L.load_cb(f"{base}-USD", 86400, sub="xs")
    if len(df) < 30: continue
    med = df.close.median(); cv = df.close.std() / df.close.mean()
    if 0.97 <= med <= 1.03 and cv < 0.02: excl[base] = f"pegged-USD (median {med:.4f}, cv {cv:.4f})"; continue
    O[base], C[base], Q[base] = df.open, df.close, df.close * df.volume
O = pd.DataFrame(O); C = pd.DataFrame(C); Q = pd.DataFrame(Q)
days = pd.date_range(O.index.min(), O.index.max(), freq="D", tz="UTC"); O, C, Q = O.reindex(days), C.reindex(days), Q.reindex(days)
nbars = C.notna().cumsum(); q30 = Q.rolling(30, min_periods=1).sum()
lastc = C.ffill()   # last available close (for delisting exits)
def hold_ret(names, s, e):
    """open(s)->open(e); if no open at e (delisted/missing), exit at last available close before e"""
    out = {}
    for n_ in names:
        o0 = O.at[s, n_]; o1 = O.at[e, n_] if e in O.index else np.nan
        if np.isnan(o1): o1 = lastc.at[e - pd.Timedelta(days=1), n_]
        out[n_] = o1 / o0 - 1
    return out
def universe(s):
    eve = s - pd.Timedelta(days=1)
    if eve not in C.index: return []
    ok = (nbars.loc[eve] >= 365) & C.loc[eve].notna() & O.loc[s].notna()
    cand = q30.loc[eve][ok].sort_values(ascending=False); return list(cand.index[:20])
def form_ret(names, s, J):
    eve = s - pd.Timedelta(days=1); b = eve - pd.Timedelta(days=7 * J)
    return {n_: C.at[eve, n_] / C.at[b, n_] - 1 for n_ in names if b in C.index and not np.isnan(C.at[b, n_])}
def simulate(J, K, phase=6, side="top", rand=None, rng=None):
    """phase = weekday of rank day (6 = Sunday). Returns weekly DataFrame: strat_g, strat_n, bench_g, bench_n, entries."""
    rdays = [d for d in days if d.weekday() == phase and d + pd.Timedelta(days=7) <= days[-1]]
    sleeves = [dict(w={}, last=None) for _ in range(K)]; bw = {}; rows = []
    for wi, s in enumerate(rdays):
        e = s + pd.Timedelta(days=7); U = universe(s)
        if len(U) < 10: 
            rows.append(dict(week=s, valid=False)); sleeves = [dict(w={}, last=None) for _ in range(K)]; bw = {}; continue
        cost = 0.0; entries = 0
        k = wi % K; sl = sleeves[k]
        fr = form_ret(U, s, J); ranked = sorted(fr, key=fr.get, reverse=(side == "top")); nq = math.ceil(len(U) / 5)
        pick = list(rng.choice(list(fr), nq, replace=False)) if rand else ranked[:nq]
        neww = {n_: 1.0 / nq for n_ in pick}; old = sl["w"]
        turn = sum(abs(neww.get(n_, 0) - old.get(n_, 0)) for n_ in set(neww) | set(old)); cost += turn / K * PFc / 2
        entries += sum(1 for n_ in neww if n_ not in old); sl["w"] = neww
        g = 0.0; newsl = []
        for sl_ in sleeves:
            if not sl_["w"]: newsl.append(sl_); continue
            r = hold_ret(list(sl_["w"]), s, e); tot = sum(sl_["w"][n_] * (1 + r[n_]) for n_ in sl_["w"]); g += (tot - 1) / K
            sl_["w"] = {n_: sl_["w"][n_] * (1 + r[n_]) / tot for n_ in sl_["w"]}; newsl.append(sl_)
        live = sum(1 for sl_ in sleeves if sl_["w"]); g = g * K / max(live, 1) if live < K else g   # before all sleeves are filled, scale to invested capital
        nb = {n_: 1.0 / len(U) for n_ in U}; bturn = sum(abs(nb.get(n_, 0) - bw.get(n_, 0)) for n_ in set(nb) | set(bw))
        rb = hold_ret(U, s, e); bg = sum(nb[n_] * rb[n_] for n_ in U); totb = 1 + bg; bw = {n_: nb[n_] * (1 + rb[n_]) / totb for n_ in U}
        rows.append(dict(week=s, valid=True, strat_g=g, strat_n=g - cost, bench_g=bg, bench_n=bg - bturn * PFc / 2, entries=entries, n_univ=len(U), picks=",".join(pick)))
    return pd.DataFrame(rows).set_index("week")
base = {(J, K): simulate(J, K) for J, K in ((1, 1), (2, 2))}
W0 = base[(1, 1)]; v = W0[W0.valid]; start, end = v.index[0], v.index[-1]; split = L.split_time(start, end)
def seg(df, part):
    d = df[df.valid]; return d[(d.index < split)] if part == "fit" else d[(d.index >= split)]
fitinfo = {f"J{J}K{K}": dict(fit_gross_excess_t=L.tstat((seg(df, "fit").strat_g - seg(df, "fit").bench_g).values)) for (J, K), df in base.items()}
json.dump(dict(selected_at=dt.datetime.now().astimezone().isoformat(), rule="no selection: J/K (1,1) and (2,2) are pre-committed co-primaries", split=str(split), fit=fitinfo, universe_excluded=excl), open(os.path.join(HERE, "fit_selection.json"), "w"), indent=1, default=str)
if FIT_ONLY:
    print(split, fitinfo, len(O.columns), "names"); sys.exit()
rng = np.random.default_rng(L.SEED)
sec = {}
for (J, K) in ((1, 1), (2, 2)):
    sec[f"REV_J{J}K{K}"] = simulate(J, K, side="bottom")
    for ph in range(6): sec[f"J{J}K{K}_phase{ph}"] = simulate(J, K, phase=ph)
res_rows = {}; prim_p = {}; gates_all = {}
for (J, K), df in base.items():
    nm = f"J{J}K{K}"; F, H = seg(df, "fit"), seg(df, "holdout")
    exF, exH = (F.strat_n - F.bench_n).values, (H.strat_n - H.bench_n).values
    # random-quintile baseline (same universe, random ceil(N/5) names), 200 draws (each draw is a full re-simulation)
    sims_f, sims_h = [], []
    for b in range(200):
        R = simulate(J, K, rand=True, rng=rng); sims_f.append((seg(R, "fit").strat_g - seg(R, "fit").bench_g).mean()); sims_h.append((seg(R, "holdout").strat_g - seg(R, "holdout").bench_g).mean())
    pf_ = float((1 + (np.array(sims_f) >= (F.strat_g - F.bench_g).mean()).sum()) / 201); ph_ = float((1 + (np.array(sims_h) >= (H.strat_g - H.bench_g).mean()).sum()) / 201)
    wf = []
    for y in range(F.index[0].year, split.year + 1):
        x = F[(F.index.year == y)]; 
        if len(x): wf.append(dict(year=y, weeks=len(x), mean_excess_net_bps=float((x.strat_n - x.bench_n).mean() * 1e4)))
    wf_mean = float(np.mean([w["mean_excess_net_bps"] for w in wf])) if wf else None
    entriesH = int(H.entries.sum())
    def bar(mult):
        ex = (H.strat_g - H.bench_g).values - ((H.strat_g - H.strat_n) - (H.bench_g - H.bench_n)).values * mult; return BP.gate_bar(entriesH, ex, ph_)
    gates = dict(G1_fit_permutation=bool(pf_ < 0.05), G2_walk_forward_net_mean_gt0=None if wf_mean is None else bool(wf_mean > 0), G3_holdout_bar_PF=bar(1), G4_holdout_bar_PF2x=bar(2), G5_batch_holm=None)
    sens = {}
    for k_, c in dict(PF2x=320.0, **L.cost_rows("SOL")["sens"]).items():
        if c is None: sens[k_] = dict(rt_bps=None, net_excess_bps=None, t=None, note="not measured for alts"); continue
        ex = (H.strat_g - H.bench_g).values - ((H.strat_g - H.strat_n) - (H.bench_g - H.bench_n)).values * (c / 160.0); sens[k_] = dict(rt_bps=c, net_excess_bps=float(ex.mean() * 1e4), t=L.tstat(ex))
    res_rows[nm] = dict(fit=dict(strategy=BP.wstats(F.strat_n.values), excess=BP.wstats(exF), benchmark=BP.wstats(F.bench_n.values), entries=int(F.entries.sum()), weeks=len(F), rand_p=pf_),
                        holdout=dict(strategy=BP.wstats(H.strat_n.values), excess=BP.wstats(exH), benchmark=BP.wstats(H.bench_n.values), entries=entriesH, weeks=len(H), rand_p=ph_,
                                     gross_excess_bps=float((H.strat_g - H.bench_g).mean() * 1e4), turnover_cost_bps_wk=float(((H.strat_g - H.strat_n)).mean() * 1e4), cost_rows=sens),
                        walk_forward=dict(unit="year (no selection; yearly fit excess)", mean_net_bps=wf_mean, periods=wf), gates=gates)
    prim_p[nm] = BP.wstats(exH)["p_one"]; gates_all[nm] = gates
    df.reset_index().assign(variant=nm, segment=np.where(df.index < split, "fit", "holdout")).to_csv(os.path.join(HERE, "exports", f"weeks_{nm}.csv"), index=False)
secrows = {}
for k_, df in sec.items():
    F, H = seg(df, "fit"), seg(df, "holdout"); secrows[k_] = dict(fit_excess=BP.wstats((F.strat_n - F.bench_n).values), holdout_excess=BP.wstats((H.strat_n - H.bench_n).values))
    df.reset_index().assign(variant=k_).to_csv(os.path.join(HERE, "exports", f"weeks_secondary_{k_}.csv"), index=False)
fam_fit = {**{nm: seg(base[(int(nm[1]), int(nm[3]))], "fit") for nm in res_rows}, **{k_: seg(df, "fit") for k_, df in sec.items()}}
idx = sorted(set().union(*[set(x.index) for x in fam_fit.values()]))
M = np.column_stack([(x.strat_n - x.bench_n).reindex(idx, fill_value=0).values for x in fam_fit.values()]); pbo_v, pbo_r = L.pbo_cscv(M, S=8)
trial = [ (x.strat_n - x.bench_n).mean() / (x.strat_n - x.bench_n).std(ddof=1) for x in fam_fit.values()]
for nm in res_rows:
    H = seg(base[(int(nm[1]), int(nm[3]))], "holdout"); d, r_ = L.dsr((H.strat_n - H.bench_n).values, trial, len(fam_fit)); res_rows[nm]["dsr"] = d; res_rows[nm]["dsr_reason"] = r_
verd = {nm: ("FAIL" if any(v is False for v in g.values()) else "BLOCKED") for nm, g in gates_all.items()}
overall = "FAIL" if all(v == "FAIL" for v in verd.values()) else "BLOCKED"
P = res_rows["J1K1"]["holdout"]; cpf, cse = L.cost_json(["BTC", "ETH", "SOL"])
res = dict(method="B07 item 3: cross-sectional momentum, long-only top quintile, weekly, Coinbase USD top-20 by 30d quote volume (co-primaries J/K=(1,1),(2,2))", category="standard",
           status="rejected-for-money" if overall == "FAIL" else "blocked", venue="Coinbase daily opens (proxy); cost = 80 bps per unit one-way turnover (half of 160 RT Kraken taker, batch Amendment 1); alts' measured book not measured",
           cost_model=dict(source="_shared/cost_model.json", measured_at=L.COST_MODEL["measured_at"], floor_rt_bps=70.0, fee_verification=L.COST_MODEL.get("fee_verification")),
           cost_rt_bps_used={"PF": 160.0, "PF2x": 320.0}, cost_passfail=cpf, cost_sensitivity=cse, sensitivity_results={nm: res_rows[nm]["holdout"]["cost_rows"] for nm in res_rows},
           test_window=dict(start=str(split.date()), end=str(end.date())), fit_window=dict(start=str(start.date()), end=str(split.date())),
           metrics_basis="top-level = HOLDOUT of co-primary J1K1 (J2K2 in rows); trade_count = position entries; t_stat = weekly net excess vs EW benchmark; Sharpe weekly x sqrt(52)",
           trade_count=P["entries"], weeks=P["weeks"], win_rate=P["excess"]["win"], total_return_pct=P["strategy"]["total_pct"], max_drawdown_pct=P["strategy"]["dd"], sharpe=P["strategy"]["sharpe"],
           t_stat=P["excess"]["t"], mean_net_bps=P["excess"]["mean_bps"], mean_gross_bps=P["gross_excess_bps"], p_one_sided=P["excess"]["p_one"],
           baseline_return_pct=P["benchmark"]["total_pct"], baseline_definition="equal-weight all eligible names (top-20 universe), weekly rebalanced, turnover charged; random-quintile baseline p in rows",
           holdout_pass=False, equity_curve=dict(strategy=[[str(d.date()), float(x)] for d, x in zip(seg(base[(1, 1)], "holdout").index, np.cumprod(1 + seg(base[(1, 1)], "holdout").strat_n.values))],
                                                 baseline=[[str(d.date()), float(x)] for d, x in zip(seg(base[(1, 1)], "holdout").index, np.cumprod(1 + seg(base[(1, 1)], "holdout").bench_n.values))]),
           dsr=res_rows["J1K1"]["dsr"], dsr_reason=res_rows["J1K1"]["dsr_reason"], pbo=pbo_v, pbo_reason=pbo_r, n_trials=len(fam_fit),
           gates=gates_all, verdict=overall, verdict_by_coprimary=verd, blocked_reasons=[], verdict_note="provisional until batch Holm (G5); random-quintile baseline uses 200 full re-simulations per co-primary",
           primary="J1K1 and J2K2 (co-primaries)", coprimary_p_one=prim_p, within_item_holm_holdout=dict(zip(prim_p, L.holm(list(prim_p.values())))), rows=res_rows, secondary=secrows,
           universe=dict(n_products_used=int(len(O.columns)), excluded=excl, note="all Coinbase USD products incl. 98 'delisted' status; delisted names exit at last close"), assets=sorted(O.columns), folder=os.path.basename(HERE),
           runs=[dict(run_at=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), kind="backtest_b07", data_end="2026-12-03", trade_count=P["entries"], total_return_pct=P["strategy"]["total_pct"], t_stat=P["excess"]["t"], verdict=overall)],
           paper_promotion="none")
L.write_json(HERE, res)
md = [f"# {res['method']}", "", f"**Verdict: {overall}** (by co-primary {verd}; provisional until batch Holm).", "", "| co-primary | segment | weeks | entries | strat net bps/wk | EW bench net bps/wk | excess net bps/wk | excess t | strat total % | max DD % | Sharpe | random-quintile p |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for nm, r in res_rows.items():
    for sg in ("fit", "holdout"):
        x = r[sg]; md.append(f"| {nm} | {sg} | {x['weeks']} | {x['entries']} | {x['strategy']['mean_bps']:.2f} | {x['benchmark']['mean_bps']:.2f} | {x['excess']['mean_bps']:.2f} | {x['excess']['t']:.2f} | {x['strategy']['total_pct']:.2f} | {x['strategy']['dd']:.2f} | {x['strategy']['sharpe']:.2f} | {x['rand_p']:.4f} |")
md += ["", "Holdout cost rows (weekly excess): " + json.dumps({nm: res_rows[nm]["holdout"]["cost_rows"] for nm in res_rows}), "", "Gates: " + json.dumps(gates_all), f"PBO {pbo_v} ({pbo_r or 'ok'}; CSCV S=8 over {len(fam_fit)} variants incl. phases and reversal). DSR J1K1 {res_rows['J1K1']['dsr']}, J2K2 {res_rows['J2K2']['dsr']}.",
       "", "## Secondary (reported, not primary): reversal and 7-phase sensitivity (net excess bps/wk, t)"] + [f"- {k_}: fit {v_['fit_excess'].get('mean_bps')} (t {v_['fit_excess'].get('t')}); holdout {v_['holdout_excess'].get('mean_bps')} (t {v_['holdout_excess'].get('t')})" for k_, v_ in secrows.items()] + \
     ["", f"Universe: {len(O.columns)} Coinbase USD products after exclusions ({len(excl)} excluded: stablecoins/wrapped by plan list, plus pegged-USD by median 0.97-1.03 and CV<2%). Weeks with <10 eligible names are skipped. Exports: exports/weeks_*.csv (weekly series with picks)."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md) + "\n")
print(verd, {nm: (res_rows[nm]["holdout"]["entries"], res_rows[nm]["holdout"]["excess"]) for nm in res_rows})
