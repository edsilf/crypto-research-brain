"""Generic evaluator for single-asset trade-list families (items 1,2,4,6,11,12,13). Implements test_plan-COMMON.md."""
import os, json, math, datetime as dt
import numpy as np, pandas as pd
import b07lib as L

def _seg_trades(v, a, b):
    T = v["times"]; return [(ie, ix) for ie, ix in v["trades"] if a <= T[ie] < b]
def _daily(v, tr, a, b, rt):
    T = v["times"]; r = L.trades_to_bars(v["opn"], tr, rt)
    end = max([b] + [T[ix] for _, ix in tr]); return L.daily_series(T[:-1], r, a, end)
def _bh(v, a, b):
    T = v["times"]; o = v["opn"]; m = (T >= a) & (T <= b); idx = np.where(m)[0]
    if len(idx) < 2: return None, None
    i0, i1 = idx[0], idx[-1]; r = np.zeros(len(o) - 1); r[i0:i1] = o[i0 + 1:i1 + 1] / o[i0:i1] - 1
    d = L.daily_series(T[:-1], r, a, b); return float((o[i1] / o[i0] - 1) * 100), d

def segment(v, a, b, label, n_draw=None):
    tr = _seg_trades(v, a, b); rt = L.cost_rows(v["asset"])["PF"]; g = L.gross_of(v["opn"], tr)
    d = _daily(v, tr, a, b, rt); s = L.seg_stats(g, rt, d.values)
    T = v["times"]; holds = [ix - ie for ie, ix in tr]; mx = max(holds) if holds else 1
    elig = [i for i in v["elig"] if a <= T[i] < b and i + mx < len(T)]
    nd = n_draw or (L.N_RAND if len(tr) <= 5000 else 1000)
    s["rand_p"], s["rand_mean_gross_bps"] = L.random_entry_p(v["opn"], elig, holds, g.mean() if len(g) else 0, n_draw=nd) if len(tr) else (None, None)
    s["rand_draws"] = nd
    s["bh_pct"], bhd = _bh(v, a, b); s["start"], s["end"] = a.isoformat(), b.isoformat()
    cr = L.cost_rows(v["asset"]); s["rows"] = {"PF2x": L.shifted(s, cr["PF2x"])}
    for k, c in cr["sens"].items(): s["rows"][k] = L.shifted(s, c) if c is not None else dict(rt_bps=None, n=s["n"], net_bps=None, t=None)
    return s, tr, d, bhd

def evaluate(folder, method, variants, spec_notes, n_trials_extra=0, fixed_primary=None, placebo=None, wf_unit="year", event_stat=None, extra_md="", category="experimental"):
    os.makedirs(os.path.join(folder, "exports"), exist_ok=True)
    fam = {}; 
    for v in variants:
        T = v["times"]; a = T[v["elig"][0]]; b = T[-1]; s = L.split_time(a, b); v["seg"] = (a, s, b)
        fs, ftr, fd, _ = segment(v, a, s, "fit"); fam[v["name"]] = dict(fit=fs, fit_daily=fd, fit_trades=ftr)
    cand = [k for k in fam if fam[k]["fit"]["n"] >= 2 and fam[k]["fit"]["mean_gross_bps"] is not None and fam[k]["fit"]["sd_bps"]]
    gt = {k: fam[k]["fit"]["mean_gross_bps"] / (fam[k]["fit"]["sd_bps"] / math.sqrt(fam[k]["fit"]["n"])) for k in cand}
    primary = fixed_primary or (max(gt, key=gt.get) if gt else variants[0]["name"])
    json.dump(dict(selected_at=dt.datetime.now().astimezone().isoformat(), rule="fixed by plan: " + fixed_primary if fixed_primary else "highest fit GROSS t (COMMON plan)", fit_gross_t=gt, primary=primary), open(os.path.join(folder, "fit_selection.json"), "w"), indent=1)
    if os.environ.get("FIT_ONLY"):
        for k in fam: print("FIT", k, fam[k]["fit"]["n"], round(fam[k]["fit"]["mean_gross_bps"] or 0, 2), round(gt.get(k, float("nan")), 3))
        print("PRIMARY(fit-selected)", primary); return None
    # ---- holdout: single scripted evaluation of every variant (primary decides) ----
    for v in variants:
        a, s, b = v["seg"]; hs, htr, hd, bhd = segment(v, s, b + pd.Timedelta(seconds=1), "holdout")
        fam[v["name"]].update(holdout=hs, hold_daily=hd, hold_trades=htr, bh_daily=bhd)
    V = {v["name"]: v for v in variants}; P = fam[primary]; pv = V[primary]; cr = L.cost_rows(pv["asset"])
    # ---- walk-forward (expanding, inside fit) ----
    wf = []; a, s, b = pv["seg"]
    if wf_unit == "auto": wf_unit = "year" if (s - a).days > 730 else "week"
    if wf_unit == "year": cuts = [pd.Timestamp(f"{y}-01-01", tz="UTC") for y in range(a.year + 1, s.year + 1)]
    else: cuts = list(pd.date_range(a.ceil("D") + pd.Timedelta(days=7), s, freq="7D", tz="UTC"))
    cuts = [c for c in cuts if c < s] + [s]
    for c0, c1 in zip(cuts[:-1], cuts[1:]):
        best, bt = None, -1e9
        for k in fam:
            tr = [x for x in fam[k]["fit_trades"] if V[k]["times"][x[0]] < c0]
            if len(tr) < 2: continue
            g = L.gross_of(V[k]["opn"], tr); sd = g.std(ddof=1)
            if sd > 0 and g.mean() / (sd / math.sqrt(len(g))) > bt: best, bt = k, g.mean() / (sd / math.sqrt(len(g)))
        if best is None: continue
        tr = [x for x in fam[best]["fit_trades"] if c0 <= V[best]["times"][x[0]] < c1]
        g = L.gross_of(V[best]["opn"], tr) - L.cost_rows(V[best]["asset"])["PF"] / 1e4
        wf.append(dict(period=f"{c0.date()}..{c1.date()}", chosen=best, n=len(g), net_bps=float(g.mean() * 1e4) if len(g) else None, net_sum=float(g.sum())))
    wf_net = [x for w in wf for x in [w["net_bps"]] * w["n"] if w["n"]]
    wf_mean = float(np.mean(wf_net)) if wf_net else None
    # ---- placebo (circular shift) on primary, both segments ----
    plc = None
    if placebo is not None:
        plc = placebo(pv)   # returns dict(fit_p, holdout_p, shifts)
    # ---- DSR / PBO ----
    trial = [fam[k]["fit"]["sharpe"] / math.sqrt(365) if fam[k]["fit"]["sharpe"] is not None else None for k in fam]
    n_trials = len(fam) + n_trials_extra
    dsr_v, dsr_r = L.dsr(P["hold_daily"].values, trial, n_trials) if P["holdout"]["n"] > 0 else (None, "no holdout trades")
    idx = sorted(set().union(*[set(fam[k]["fit_daily"].index) for k in fam]))
    M = np.column_stack([fam[k]["fit_daily"].reindex(idx, fill_value=0.0).values for k in fam]) if idx else np.zeros((0, 0))
    pbo_v, pbo_r = L.pbo_cscv(M)
    # ---- gates ----
    H = P["holdout"]; F = P["fit"]
    rand_h = H["rand_p"]; plc_h = plc["holdout_p"] if plc else None
    ph = max([x for x in (rand_h, plc_h) if x is not None], default=None)
    def bar(rt):
        x = L.shifted(H, rt); return bool(x["n"] >= 100 and x["t"] is not None and x["t"] > 3 and x["net_bps"] > 0 and ph is not None and ph < 0.05)
    g1p = min([x for x in (F["rand_p"], plc["fit_p"] if plc else None) if x is not None], default=None)
    gates = dict(G1_fit_permutation=None if g1p is None else bool(g1p < 0.05), G2_walk_forward_net_mean_gt0=None if wf_mean is None else bool(wf_mean > 0),
                 G3_holdout_bar_PF=bar(cr["PF"]), G4_holdout_bar_PF2x=bar(cr["PF2x"]), G5_batch_holm=None)
    prov = "FAIL" if any(x is False for x in gates.values()) else ("BLOCKED" if any(x is None for x in gates.values()) else "PASS")
    blocked = [] if prov == "FAIL" else [k for k, x in gates.items() if x is None]
    if prov == "PASS" and not cr["measured"]: prov, blocked = "BLOCKED", ["measured all-in cost not measured for " + pv["asset"]]
    within_holm = dict(zip(fam.keys(), L.holm([fam[k]["holdout"]["p_one"] for k in fam])))
    # ---- exports ----
    rows = []
    for k in fam:
        v = V[k]
        for seg in ("fit", "hold"):
            for ie, ix in fam[k][seg + "_trades"]:
                g = v["opn"][ix] / v["opn"][ie] - 1; rt = L.cost_rows(v["asset"])["PF"]
                rows.append(dict(variant=k, asset=v["asset"], segment="fit" if seg == "fit" else "holdout", entry_time=v["times"][ie].isoformat(), exit_time=v["times"][ix].isoformat(),
                                 entry_open=v["opn"][ie], exit_open=v["opn"][ix], gross_bps=g * 1e4, pf_rt_bps=rt, net_bps_PF=g * 1e4 - rt))
    pd.DataFrame(rows).to_csv(os.path.join(folder, "exports", "trades_all_variants.csv"), index=False)
    pd.DataFrame(dict(date=P["hold_daily"].index.date, strategy_net=P["hold_daily"].values)).to_csv(os.path.join(folder, "exports", "holdout_daily_primary.csv"), index=False)
    eq = np.cumprod(1 + P["hold_daily"].values); bh = np.cumprod(1 + P["bh_daily"].values) if P["bh_daily"] is not None else []
    assets = sorted(set(v["asset"] for v in variants)); cpf, cse = L.cost_json(assets)
    clean = lambda s: {k: v for k, v in s.items()}
    res = dict(method=method, category=category, status="rejected-for-money" if prov == "FAIL" else ("candidate-pending-review" if prov == "PASS" else "blocked"),
               venue="Coinbase Exchange public prices (proxy for execution); pass/fail PF = max(Kraken Pro taker 1.60% RT + measured Kraken spread/slippage, 0.70% RT) per batch Amendment 1; 2x hurdle on top",
               cost_model=dict(source="_shared/cost_model.json", measured_at=L.COST_MODEL["measured_at"], method=L.COST_MODEL["method"], floor_rt_bps=70.0, fee_verification=L.COST_MODEL.get("fee_verification")),
               cost_rt_bps_used={"PF": cr["PF"], "PF2x": cr["PF2x"]}, cost_passfail=cpf, cost_sensitivity=cse,
               sensitivity_results={k: dict(fit=fam[k]["fit"]["rows"], holdout=fam[k]["holdout"]["rows"]) for k in fam},
               test_window=dict(start=H["start"], end=H["end"]), fit_window=dict(start=F["start"], end=F["end"]),
               metrics_basis=f"top-level metrics = HOLDOUT of the primary ({primary}, {'fixed by plan' if fixed_primary else 'highest fit gross t'}), PF cost row; Sharpe on daily net returns x sqrt(365)",
               trade_count=H["n"], win_rate=H["win"], total_return_pct=H["total_pct"], max_drawdown_pct=H["dd"], sharpe=H["sharpe"], t_stat=H["t"], mean_net_bps=H["mean_net_bps"], mean_gross_bps=H["mean_gross_bps"],
               p_one_sided=H["p_one"], baseline_return_pct=H["bh_pct"], baseline_definition="buy-and-hold of the primary's asset over the holdout window; random-entry baseline in rows.primary.holdout.rand_p",
               random_entry=dict(fit_p=F["rand_p"], holdout_p=H["rand_p"], holdout_rand_mean_gross_bps=H["rand_mean_gross_bps"], draws=H["rand_draws"]),
               placebo=plc, holdout_pass=prov == "PASS", equity_curve=dict(strategy=[[str(d.date()), float(x)] for d, x in zip(P["hold_daily"].index, eq)],
               baseline=[[str(d.date()), float(x)] for d, x in zip(P["bh_daily"].index, bh)] if len(bh) else []),
               dsr=dsr_v, dsr_reason=dsr_r, pbo=pbo_v, pbo_reason=pbo_r, n_trials=n_trials, walk_forward=dict(unit=wf_unit, mean_net_bps=wf_mean, n=len(wf_net), periods=wf),
               gates=gates, verdict=prov, blocked_reasons=blocked, verdict_note="provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py",
               primary=primary, within_item_holm_holdout=within_holm,
               rows={k: dict(asset=V[k]["asset"], fit=clean({x: y for x, y in fam[k]["fit"].items()}), holdout=clean({x: y for x, y in fam[k]["holdout"].items()})) for k in fam},
               assets=assets, folder=os.path.basename(folder), spec_notes=spec_notes, event_study=event_stat,
               runs=[dict(run_at=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), kind="backtest_b07", data_end="2026-12-03", trade_count=H["n"], total_return_pct=H["total_pct"], t_stat=H["t"], verdict=prov)],
               paper_promotion="none (no test passed; paper trading needs a pass, 30 days and the Owner’s approval)")
    L.write_json(folder, res); write_md(folder, res, extra_md); return res

def f(x, d=2):
    return "not measured" if x is None else (f"{x:.{d}f}" if isinstance(x, float) else str(x))
def write_md(folder, r, extra=""):
    P = r["rows"][r["primary"]]; H, F = P["holdout"], P["fit"]
    out = [f"# {r['method']}", "", f"Folder: {r['folder']}. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.", "",
           f"**Verdict: {r['verdict']}** ({r['verdict_note']}). Primary = `{r['primary']}` (highest fit gross t).", "",
           "## Primary, PF cost (pass/fail)", "| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for nm, s in (("fit", F), ("holdout", H)):
        out.append(f"| {nm} | {s['start'][:10]}..{s['end'][:10]} | {s['n']} | {f(s['win'],3)} | {f(s['mean_gross_bps'])} | {f(s['mean_net_bps'])} | {f(s['t'])} | {f(s['p_one'],4)} | {f(s['total_pct'])} | {f(s['dd'])} | {f(s['sharpe'])} | {f(s['bh_pct'])} | {f(s['rand_p'],4)} |")
    out += ["", "## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)", "| row | RT bps | net bps | t |", "|---|---|---|---|"]
    out.append(f"| PF | {f(H['rt_bps'])} | {f(H['mean_net_bps'])} | {f(H['t'])} |")
    for k, x in H["rows"].items(): out.append(f"| {k} | {f(x['rt_bps'])} | {f(x['net_bps'])} | {f(x['t'])} |")
    out += ["", "## All variants (holdout, PF)", "| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |", "|---|---|---|---|---|---|---|---|"]
    for k, x in r["rows"].items():
        out.append(f"| {k} | {x['asset']} | {x['fit']['n']} | {f(x['fit']['mean_gross_bps'])} | {x['holdout']['n']} | {f(x['holdout']['mean_net_bps'])} | {f(x['holdout']['t'])} | {f(r['within_item_holm_holdout'][k],4)} |")
    w = r["walk_forward"]
    out += ["", f"Walk-forward ({w['unit']}, expanding, inside fit, PF): mean net {f(w['mean_net_bps'])} bps over {w['n']} trades.",
            f"Placebo: {json.dumps(r['placebo']) if r['placebo'] else 'not applicable'}.",
            f"DSR {f(r['dsr'],4)} ({r['dsr_reason'] or 'ok'}); PBO {f(r['pbo'],3)} ({r['pbo_reason'] or 'ok'}); n_trials {r['n_trials']}.",
            f"Gates: {json.dumps(r['gates'])}.", "", "## Notes", r["spec_notes"], extra, "", "Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md."]
    open(os.path.join(folder, "results.md"), "w").write("\n".join(out) + "\n")

def machine(enter, exitc, max_hold, n):
    """state machine on bar opens: enter at bar i if flat and enter[i]; exit at bar i if exitc[i] or held >= max_hold; no same-bar re-entry."""
    tr = []; ie = None
    for i in range(n):
        if ie is not None:
            if (max_hold and i - ie >= max_hold) or exitc[i]: tr.append((ie, i)); ie = None
            continue
        if enter[i]: ie = i
    return tr   # an open position at the end is dropped (not closed)

def shift_placebo(n_shift=1000, min_shift=30, seed=L.SEED):
    """circular shift of the (enter, exitc) condition arrays over the eligible range; mean gross per segment vs observed."""
    def run(v):
        rng = np.random.default_rng(seed); e, x = v["cond"]; el = np.asarray(v["elig"]); i0, i1 = el[0], el[-1] + 1; n = len(v["times"])
        a, s, b = v["seg"]; T = v["times"]; o = v["opn"]
        def segmeans(tr):
            out = {}
            for nm, lo, hi in (("fit", a, s), ("holdout", s, b + pd.Timedelta(seconds=1))):
                g = [o[ix] / o[ie] - 1 for ie, ix in tr if lo <= T[ie] < hi]; out[nm] = np.mean(g) if g else np.nan
            return out
        obs = segmeans(v["trades"]); sims = {"fit": [], "holdout": []}; L_ = i1 - i0
        for _ in range(n_shift):
            k = int(rng.integers(min_shift, max(min_shift + 1, L_ - min_shift)))
            e2 = e.copy(); x2 = x.copy(); e2[i0:i1] = np.roll(e[i0:i1], k); x2[i0:i1] = np.roll(x[i0:i1], k)
            m = segmeans(machine(e2, x2, v["max_hold"], n))
            for nm in sims: sims[nm].append(m[nm])
        res = dict(kind="circular shift of entry/exit conditions", shifts=n_shift, min_shift_bars=min_shift)
        for nm in ("fit", "holdout"):
            sm = np.array(sims[nm]); sm = sm[~np.isnan(sm)]
            res[nm + "_p"] = None if np.isnan(obs[nm]) or len(sm) == 0 else float((1 + (sm >= obs[nm]).sum()) / (1 + len(sm)))
        return res
    return run
