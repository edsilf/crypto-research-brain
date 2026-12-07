#!/usr/bin/env python3
"""B07 item 10: ETH/BTC (and SOL/BTC) relative-strength rotation, weekly. Plan: test_plan.md. Data: Coinbase daily."""
import sys, os, json, math, datetime as dt, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07port as BP
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE, "exports"), exist_ok=True)
FIT_ONLY = bool(os.environ.get("FIT_ONLY")); rng = np.random.default_rng(L.SEED)
px = {a: L.load_cb(f"{a}-USD") for a in ("BTC", "ETH", "SOL")}
PF = {a: L.cost_rows(a)["PF"] for a in px}
def build(X, a_, b_):
    df = pd.DataFrame({"bo": px["BTC"].open, "bc": px["BTC"].close, "xo": px[X].open, "xc": px[X].close}).dropna()
    R = df.xc / df.bc; sa = R.rolling(a_, min_periods=a_).mean(); sb = R.rolling(b_, min_periods=b_).mean()
    sig_day = ((R > sa) & (sa > sb)); okd = sb.notna()
    suns = [d for d in df.index if d.weekday() == 6 and (d - pd.Timedelta(days=1)) in df.index and (d + pd.Timedelta(days=7)) in df.index]
    W = []
    for s in suns:
        sat = s - pd.Timedelta(days=1)
        if not okd[sat]: continue
        e = s + pd.Timedelta(days=7)
        W.append(dict(sun=s, sig=bool(sig_day[sat]), rx=df.xo[e] / df.xo[s] - 1, rb=df.bo[e] / df.bo[s] - 1))
    return pd.DataFrame(W).set_index("sun")
def run_weeks(W, sig, X):
    """strategy net, benchmark net, gross excess; switch cost = (PF_X + PF_BTC)/2 per switch on full notional; benchmark turnover x PF/2."""
    c_sw = (PF[X] + PF["BTC"]) / 2 / 1e4; strat_g = np.where(sig, W.rx, W.rb); sw = np.r_[0, (np.diff(sig.astype(int)) != 0).astype(int)]
    strat_n = strat_g - sw * c_sw
    bench_g = 0.5 * W.rx.values + 0.5 * W.rb.values
    wx = 0.5 * (1 + W.rx.values) / (1 + bench_g); turn = np.r_[0, 2 * np.abs(wx[:-1] - 0.5)]
    bench_n = bench_g - turn * (PF[X] + PF["BTC"]) / 4 / 1e4
    return strat_g, strat_n, bench_g, bench_n, sw
fam = {}
for X in ("ETH", "SOL"):
    for a_, b_ in ((50, 200), (20, 100)):
        W = build(X, a_, b_); s = L.split_time(W.index[0], W.index[-1]); fam[f"{X}_{a_}_{b_}"] = dict(X=X, W=W, split=s)
def seg(k, lo, hi, sig=None):
    f = fam[k]; W = f["W"]; m = (W.index >= lo) & (W.index < hi); Ws = W[m]; sg = Ws.sig.values if sig is None else sig
    sg_, sn, bg, bn, sw = run_weeks(Ws, sg, f["X"]); return dict(ex_g=sg_ - bg, ex_n=sn - bn, sn=sn, bn=bn, sw=int(sw.sum()), weeks=int(m.sum()), Ws=Ws)
gt = {}
for k, f in fam.items():
    r = seg(k, f["W"].index[0], f["split"]); gt[k] = L.tstat(r["ex_g"]); f["fit"] = r
primary = max(gt, key=lambda k: -1e9 if gt[k] is None else gt[k])
json.dump(dict(selected_at=dt.datetime.now().astimezone().isoformat(), rule="highest fit GROSS t of weekly excess", fit_gross_t=gt, primary=primary), open(os.path.join(HERE, "fit_selection.json"), "w"), indent=1)
if FIT_ONLY: print(gt, primary); sys.exit()
for k, f in fam.items(): f["hold"] = seg(k, f["split"], f["W"].index[-1] + pd.Timedelta(days=1))
f = fam[primary]
def placebo(k, part, nshift=1000):
    ff = fam[k]; W = ff["W"]; lo, hi = (W.index[0], ff["split"]) if part == "fit" else (ff["split"], W.index[-1] + pd.Timedelta(days=1))
    full = W.sig.values; m = (W.index >= lo) & (W.index < hi); obs = np.mean(seg(k, lo, hi)["ex_g"]); sims = []; sh = []
    for _ in range(nshift):
        kk = int(rng.integers(5, len(full) - 5)); sg = np.roll(full, kk)[m]; sims.append(np.mean(seg(k, lo, hi, sg)["ex_g"]))
        sh.append(np.mean(seg(k, lo, hi, rng.permutation(full[m]))["ex_g"]))
    return float((1 + (np.array(sims) >= obs).sum()) / (1 + nshift)), float((1 + (np.array(sh) >= obs).sum()) / (1 + nshift))
pf_fit, rnd_fit = placebo(primary, "fit"); pf_h, rnd_h = placebo(primary, "hold")
# walk-forward yearly inside fit
wf = []; W0 = f["W"]
for y in range(W0.index[0].year + 1, f["split"].year + 1):
    c0 = pd.Timestamp(f"{y}-01-01", tz="UTC"); c1 = min(pd.Timestamp(f"{y+1}-01-01", tz="UTC"), f["split"])
    cand = {k: L.tstat(seg(k, fam[k]["W"].index[0], c0)["ex_g"]) for k in fam if fam[k]["W"].index[0] < c0 - pd.Timedelta(days=60)}
    cand = {k: v for k, v in cand.items() if v is not None}
    if not cand or c0 >= c1: continue
    b = max(cand, key=cand.get); x = seg(b, c0, c1)["ex_n"]; wf.append(dict(year=y, chosen=b, weeks=len(x), mean_excess_net_bps=float(np.mean(x) * 1e4)))
wf_vals = [w["mean_excess_net_bps"] for w in wf]; wf_mean = float(np.mean(wf_vals)) if wf_vals else None
H = f["hold"]; F = f["fit"]
dsr_v, dsr_r = L.dsr(H["sn"] - H["bn"], [np.mean(fam[k]["fit"]["ex_n"]) / np.std(fam[k]["fit"]["ex_n"], ddof=1) for k in fam], len(fam))
idx = sorted(set().union(*[set(fam[k]["fit"]["Ws"].index) for k in fam]))
M = np.column_stack([pd.Series(fam[k]["fit"]["ex_n"], index=fam[k]["fit"]["Ws"].index).reindex(idx, fill_value=0).values for k in fam]); pbo_v, pbo_r = L.pbo_cscv(M, S=8)
plc_h = max(pf_h, rnd_h)
def barc(mult):
    ex = H["ex_g"] - (H["ex_g"] - H["ex_n"]) * mult; return BP.gate_bar(H["sw"], ex, plc_h)
gates = dict(G1_fit_permutation=bool(min(pf_fit, rnd_fit) < 0.05), G2_walk_forward_net_mean_gt0=None if wf_mean is None else bool(wf_mean > 0), G3_holdout_bar_PF=barc(1), G4_holdout_bar_PF2x=barc(2), G5_batch_holm=None)
prov = "FAIL" if any(v is False for v in gates.values()) else "BLOCKED"
sens = {}
for nm, c in dict(L.cost_rows("BTC")["sens"]).items():
    if c is None: sens[nm] = dict(rt_bps=None, net_excess_bps=None, t=None); continue
    ex = H["ex_g"] - (H["ex_g"] - H["ex_n"]) * (c / ((PF[fam[primary]["X"]] + PF["BTC"]) / 2)); sens[nm] = dict(rt_bps=c, net_excess_bps=float(np.mean(ex) * 1e4), t=L.tstat(ex))
ex2 = H["ex_g"] - (H["ex_g"] - H["ex_n"]) * 2; sens["PF2x"] = dict(rt_bps=PF[fam[primary]["X"]] + PF["BTC"], net_excess_bps=float(np.mean(ex2) * 1e4), t=L.tstat(ex2))
hs = BP.wstats(H["sn"]); fs = BP.wstats(F["sn"]); hx = BP.wstats(H["ex_n"]); fx = BP.wstats(F["ex_n"])
bh = float((np.prod(1 + H["Ws"].rb.values) - 1) * 100)
pd.concat([pd.DataFrame(dict(variant=k, segment=sgn, week_start=fam[k][sg]["Ws"].index.astype(str), hold=np.where(fam[k][sg]["Ws"].sig, fam[k]["X"], "BTC"),
          strat_net=fam[k][sg]["sn"], bench_net=fam[k][sg]["bn"], excess_gross=fam[k][sg]["ex_g"], excess_net_PF=fam[k][sg]["ex_n"])) for k in fam for sg, sgn in (("fit", "fit"), ("hold", "holdout"))]).to_csv(os.path.join(HERE, "exports", "weeks_all_variants.csv"), index=False)
cpf, cse = L.cost_json(["BTC", "ETH", "SOL"])
res = dict(method=f"B07 item 10: ETH/BTC-style rotation, weekly (primary {primary})", category="experimental", status="rejected-for-money" if prov == "FAIL" else "blocked",
           venue="Coinbase daily opens; switch cost = (PF_X + PF_BTC)/2 on full notional (one sell + one buy); PF per batch Amendment 1 (Kraken)", cost_model=dict(source="_shared/cost_model.json", measured_at=L.COST_MODEL["measured_at"], floor_rt_bps=70.0, fee_verification=L.COST_MODEL.get("fee_verification")),
           cost_rt_bps_used={a: dict(PF=PF[a], PF2x=2 * PF[a]) for a in PF}, cost_passfail=cpf, cost_sensitivity=cse, sensitivity_results=dict(holdout_weekly_excess=sens),
           test_window=dict(start=str(f["split"].date()), end=str(W0.index[-1].date())), fit_window=dict(start=str(W0.index[0].date()), end=str(f["split"].date())),
           metrics_basis="HOLDOUT of the primary; trade_count = switches; t_stat = weekly net excess vs 50/50 benchmark; Sharpe weekly x sqrt(52)",
           trade_count=H["sw"], weeks=H["weeks"], win_rate=hs["win"], total_return_pct=hs["total_pct"], max_drawdown_pct=hs["dd"], sharpe=hs["sharpe"], t_stat=hx["t"], mean_net_bps=hx["mean_bps"],
           mean_gross_bps=float(np.mean(H["ex_g"]) * 1e4), p_one_sided=hx["p_one"], baseline_return_pct=bh, baseline_definition="buy-and-hold BTC over holdout; 50/50 benchmark in rows",
           benchmark_5050=BP.wstats(H["bn"]), random_entry=dict(kind="shuffled weekly signal (same X-week count)", fit_p=rnd_fit, holdout_p=rnd_h), placebo=dict(kind="circular shift of weekly signal", fit_p=pf_fit, holdout_p=pf_h, shifts=1000),
           holdout_pass=False, equity_curve=dict(strategy=[[str(d.date()), float(v)] for d, v in zip(H["Ws"].index, np.cumprod(1 + H["sn"]))], baseline=[[str(d.date()), float(v)] for d, v in zip(H["Ws"].index, np.cumprod(1 + H["Ws"].rb.values))]),
           dsr=dsr_v, dsr_reason=dsr_r, pbo=pbo_v, pbo_reason=pbo_r, n_trials=len(fam), walk_forward=dict(unit="year", mean_net_bps=wf_mean, periods=wf), gates=gates, verdict=prov, blocked_reasons=[],
           verdict_note="provisional until batch Holm (G5)", primary=primary,
           rows={k: dict(fit=dict(strategy=BP.wstats(fam[k]["fit"]["sn"]), excess=BP.wstats(fam[k]["fit"]["ex_n"]), excess_gross_t=gt[k], switches=fam[k]["fit"]["sw"]),
                         holdout=dict(strategy=BP.wstats(fam[k]["hold"]["sn"]), excess=BP.wstats(fam[k]["hold"]["ex_n"]), switches=fam[k]["hold"]["sw"])) for k in fam},
           within_item_holm_holdout=dict(zip(fam, L.holm([BP.wstats(fam[k]["hold"]["ex_n"])["p_one"] for k in fam]))), assets=["BTC", "ETH", "SOL"], folder=os.path.basename(HERE),
           runs=[dict(run_at=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), kind="backtest_b07", data_end="2026-12-03", trade_count=H["sw"], total_return_pct=hs["total_pct"], t_stat=hx["t"], verdict=prov)],
           paper_promotion="none")
L.write_json(HERE, res)
md = [f"# {res['method']}", "", f"**Verdict: {prov}** (provisional until batch Holm). Primary `{primary}` = highest fit gross t of weekly excess.", "",
      "| segment | weeks | switches | strat net bps/wk | excess net bps/wk | excess t | total % | max DD % | Sharpe | BTC buy-hold % |", "|---|---|---|---|---|---|---|---|---|---|",
      f"| fit | {F['weeks']} | {F['sw']} | {fs['mean_bps']:.2f} | {fx['mean_bps']:.2f} | {fx['t']:.2f} | {fs['total_pct']:.2f} | {fs['dd']:.2f} | {fs['sharpe']:.2f} | {(np.prod(1+F['Ws'].rb.values)-1)*100:.2f} |",
      f"| holdout | {H['weeks']} | {H['sw']} | {hs['mean_bps']:.2f} | {hx['mean_bps']:.2f} | {hx['t']:.2f} | {hs['total_pct']:.2f} | {hs['dd']:.2f} | {hs['sharpe']:.2f} | {bh:.2f} |", "",
      f"Placebo (circular shift) p fit {pf_fit:.4f}, holdout {pf_h:.4f}; shuffled-signal p fit {rnd_fit:.4f}, holdout {rnd_h:.4f}. Walk-forward mean excess {wf_mean} bps/wk ({len(wf)} years). DSR {dsr_v} ({dsr_r or 'ok'}), PBO {pbo_v} ({pbo_r or 'ok'}; CSCV S=8 on 4 variants).",
      f"Holdout cost rows (weekly excess): {json.dumps(sens)}", f"Gates: {json.dumps(gates)}", "", "All variants: see results.json rows. Trade-level weekly series: exports/weeks_all_variants.csv. n (switches) cannot reach 100: fails G3 on sample size."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md) + "\n")
print(primary, H["sw"], hx, prov)
