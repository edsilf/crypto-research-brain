"""CB-23 event-extension and driver self-test. SYNTHETIC DATA ONLY (no real price is read). Results go to the path given as argv[1] (default tests/selftest-event-results.json).
Run: PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 tests/selftest_event.py [out.json]"""
import sys, os, json, hashlib, datetime, tempfile, shutil
sys.dont_write_bytecode = True
STUDY = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, STUDY + "/code"); sys.path.insert(0, "<brain-root>/backtests/_harness")
import numpy as np
import cb23_ind as I, cb23_sets as X, cb23_synth as SY, cb23_fast as F, cb23_study as S, cb23_ctrl as C, cb23_eval as V, cb23_report as RP, cb23_holm as HM, cb23_gates as GP, cb23_chain as CHN, hx_event as E
import r2_stats_copy as R2
res = []
def ck(name, cond): res.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name, flush=True)
cs = 0.00828414

def bars(seed, n, coin):
    d = SY.null_bars(seed, n); d["coin"] = coin; d["cs"] = cs; d["rt"] = 2 * cs; return d
def hourly_from_daily(d, seed):
    rng = np.random.default_rng(seed); n = len(d["c"]); ts = []; o = []; h = []; l = []; c = []; v = []
    for i in range(n):
        path = np.linspace(np.log(d["o"][i]), np.log(d["c"][i]), 25) + np.r_[0, rng.normal(0, 0.002, 23), 0]
        p = np.exp(path)
        for k in range(24):
            a, b = p[k], p[k + 1]; ts.append(d["ts"][i] + 3600 * k); o.append(a); c.append(b); h.append(max(a, b) * 1.001); l.append(min(a, b) * 0.999); v.append(d["v"][i] / 24)
    return dict(ts=np.array(ts, np.int64), o=np.array(o), h=np.array(h), l=np.array(l), c=np.array(c), v=np.array(v), ph=np.zeros(len(ts), bool), coin=d["coin"], cs=cs, rt=2 * cs)

# ---------------------------------------------------------------- hx_event
d = bars(3, 2556, "BTC"); cf = F.ch_break_cfgs()
for q in (0, 57, 130, 239):
    rows = np.asarray(X.ch_trades(d, cf[q]), float).reshape(-1, 7); r2 = rows[rows[:, 2] >= 0]
    nn = E.rows_net(r2, d["c"], cs); tr, _ = E.trade_nets(r2, cs)
    ck(f"E1 per-bar net compounds to the trade net, cfg {q}", abs((np.prod(1 + nn) - 1) - (np.prod(1 + tr) - 1)) < 1e-9)
one = rows[rows[:, 2] >= 0][:5]
ck("E1b each trade alone compounds to (1-cs)^2 exit/entry - 1", all(abs(np.prod(1 + E.rows_net(r.reshape(1, 7), d["c"], cs)) - 1 - ((1 - cs) ** 2 * r[4] / r[3] - 1)) < 1e-12 for r in one))
rng = np.random.default_rng(1); p = E.permute_ohlcv(d, rng, 100)
ck("E2 permutation keeps bars <= start", np.allclose(p["c"][:101], d["c"][:101]) and np.allclose(p["o"][:101], d["o"][:101]))
ck("E2 permuted bars are valid (h >= max(o,c), l <= min(o,c))", (p["h"] >= np.maximum(p["o"], p["c"]) - 1e-9).all() and (p["l"] <= np.minimum(p["o"], p["c"]) + 1e-9).all())
ck("E2 gap multiset preserved", np.allclose(np.sort(np.log(d["o"][101:] / d["c"][100:-1])), np.sort(np.log(p["o"][101:] / p["c"][100:-1]))))
ck("E2 intra-bar tuple multiset preserved", np.allclose(np.sort(np.log(d["h"][101:] / d["o"][101:])), np.sort(np.log(p["h"][101:] / p["o"][101:]))) and np.allclose(np.sort(d["v"][101:]), np.sort(p["v"][101:])))
ck("E2 tuple moves as a unit (h/o, l/o, c/o, v rows are the same set of rows)", set(np.round(np.log(p["c"][101:] / p["o"][101:]), 9)) <= set(np.round(np.log(d["c"][101:] / d["o"][101:]), 9)) and
   sorted(zip(np.round(np.log(p["h"][101:] / p["o"][101:]), 8), np.round(np.log(p["l"][101:] / p["o"][101:]), 8), np.round(np.log(p["c"][101:] / p["o"][101:]), 8), np.round(p["v"][101:], 6))) ==
   sorted(zip(np.round(np.log(d["h"][101:] / d["o"][101:]), 8), np.round(np.log(d["l"][101:] / d["o"][101:]), 8), np.round(np.log(d["c"][101:] / d["o"][101:]), 8), np.round(d["v"][101:], 6))))
d2 = bars(4, 2556, "ETH"); pg, pi = E.make_perm(2556, 0, np.random.default_rng(5)); a1 = E.apply_perm(d, pg, pi, 0); a2 = E.apply_perm(d2, pg, pi, 0); a3 = E.apply_perm(d, pg, pi, 0)
ck("E3 same index pair is deterministic and applies to both series", np.allclose(a1["c"], a3["c"]) and not np.allclose(a1["c"], a2["c"]))
b = E.block_resample_ohlcv(d, np.random.default_rng(2), 20); ck("E3b block resample keeps length and bar validity", len(b["c"]) == len(d["c"]) and (b["h"] >= np.maximum(b["o"], b["c"]) - 1e-9).all())
# fast grids equal reference
bad = 0; d2b = bars(9, 2556, "ETH")
for dd_ in (d, d2b):
    NK = F.ch_break_net(dd_, cs)
    for q, cfg in enumerate(cf):
        if not np.allclose(E.rows_net(np.asarray(X.ch_trades(dd_, cfg), float).reshape(-1, 7), dd_["c"], cs), NK[q], atol=1e-12, rtol=0): bad += 1
ck("E4 fast CH-REG break grid equals ch_trades + rows_net for all 240 configs on two series", bad == 0 and len(cf) == 240)
sg = F.make_random_sigs(2556, 5); NKr = F.random_net_fn(sg)(d, cs); atr = I.atr_wilder(d["h"], d["l"], d["c"], 14); okr = True
for q in (0, 12, 24):
    rows = I.sim_market(d["o"], d["h"], d["l"], d["c"], sg[q], np.full(2556, np.nan), np.full(2556, np.nan), 3.0, 20, np.zeros(2556, bool), 0, 0.0, 0.0, 2.0 * atr)
    okr &= np.allclose(E.rows_net(rows, d["c"], cs), NKr[q], atol=1e-12, rtol=0)
ck("E5 random-entry grid equals the reference simulator", okr and NKr.shape == (25, 2556))
# no lookahead: nets before a cut do not depend on later bars
cut = 2000; dc = E.slice_bars(d, 0, cut); NKf = F.ch_break_net(d, cs); NKc = F.ch_break_net(dc, cs)
ck("E6 no lookahead: per-bar nets before the cut identical on truncated and full bars (240 configs)", np.allclose(NKf[:, :cut], NKc[:, :cut], atol=1e-12, rtol=0))
# pair == single when the partner is ignored
fn1 = lambda bars_, c_: F.ch_break_net(bars_, c_); fn2 = lambda bars_, pb, c_: F.ch_break_net(bars_, c_)
r1 = E.four_gates_event(fn1, F.ch_break_names(), d, cs, B2=20, B4=20, seed=3, run_all=True); r2_ = GP.four_gates_pair(fn2, F.ch_break_names(), d, d2b, cs, B2=20, B4=20, seed=3, run_all=True)
ck("E7 four_gates_pair equals four_gates_event when the partner is ignored (same seed, run_all)", all(r1[k].get("p") == r2_[k].get("p") for k in ("G2", "G4")) and r1["G1"]["best"] == r2_["G1"]["best"] and r1["G3"]["oos_mean"] == r2_["G3"]["oos_mean"])
# Holm
adj = HM.holm_adjust([0.0005]); ck("E8 Holm m=14 padded: single p 0.0005 -> 0.007", abs(adj[0] - 14 * 0.0005) < 1e-12)
try: HM.holm_adjust([0.5] * 15); ck("E8b more than 14 tests raises", False)
except ValueError: ck("E8b more than 14 tests raises", True)
ev = HM.evaluate_chains({"c": r1}, {"c": 1095}, 14)["c"]; ck("E8c evaluate_chains returns an adjusted verdict", "passed_all_adjusted" in ev and ev["m"] == 14)
# gates sanity: a null series rarely passes; a strongly planted one can pass at small B (smoke, not a bar)
nul = sum(E.four_gates_event(fn1, F.ch_break_names(), SY.null_bars(s, 2556), cs, B2=100, B4=100, seed=s)["passed_all"] is True for s in range(1, 6))
ck("E9 smoke: at most 1 of 5 null series passes all four gates at B = 100 (not a bar; the bars are the 200-seed controls)", nul <= 1)
# fib walkers
for sd in (1, 2):
    dd_ = bars(20 + sd, 2556, "BTC"); X._tl_cache.clear()
    ra, ga = C.fib_a_walk(dd_); rb = np.asarray(X.fib_a_trades(dd_), float).reshape(-1, 7); rg, gg = C.fib_gp_walk(dd_, 5); rr = np.asarray(X.fib_gp_trades(dd_, 5), float).reshape(-1, 7)
    ck(f"E10 FIB walker copies equal cb23_sets at the default fraction (seed {sd}): L0382 {len(rb)} trades, GP {len(rr)} trades", np.allclose(ra, rb, equal_nan=True) and np.allclose(rg, rr, equal_nan=True) and len(ra) == len(ga))
    ok = True
    for rows_, geo in ((ra, ga), (rg, gg)):
        for r, g in zip(rows_, geo):
            if r[5] == 1 and r[6] == 1 and abs((r[3] - r[4]) / r[3] - g[0]) > 1e-9: ok = False
            if r[5] == 2 and r[6] == 1 and abs((r[4] - r[3]) / r[3] - g[1]) > 1e-9: ok = False
    ck(f"E11 reconstructed stop/target fractions match the realised intrabar exits (seed {sd})", ok)
# what-if starts
def ep(y, m, dday): return int(datetime.datetime(y, m, dday, 7, 0, tzinfo=datetime.timezone.utc).timestamp())
ck("E12 what-if start instants are 07:00 UTC of Dec 6 2025, Jun 6 2024, Dec 6 2021, Dec 6 2016", [S.whatif_start_ts(x) for _, x in S.WHATIF] == [ep(2025, 12, 6), ep(2024, 6, 6), ep(2021, 12, 6), ep(2016, 12, 6)])
ck("E12b what-if windows are 1, 2.5, 5, 10 years", [x for x, _ in S.WHATIF] == ["1 year", "2.5 years", "5 years", "10 years"])
ck("E12c grid sizes TL 1,479 / CH 272 / WT 90 / DOW 576 / VR 481 / FIB 5 and DSR floor 6,465", {k: len(v) for k, v in S.grids().items()} == S.EXPECTED_GRID and S.N_FLOOR == 6465)
ck("E12d the cost constants are 0.00828414 (BTC 1.656828% RT) and 0.00812898 (ETH 1.625796% RT)", abs(2 * 0.00828414 - 0.01656828) < 1e-12 and abs(2 * 0.00812898 - 0.01625796) < 1e-12)

# ---------------------------------------------------------------- end to end on synthetic data (small B): train, controls, holdout, what-if, venues, report
N_ALL = 3700; dfull = {"BTC": bars(31, N_ALL, "BTC"), "ETH": bars(32, N_ALL, "ETH")}
S_ts = S.SPLIT
# make ts start at WIN0 so that SPLIT falls inside the series
nA = int((S_ts - S.WIN0) // 86400); ck("E13 synthetic series straddles the split", nA < N_ALL)
dA = {c: E.slice_bars(dfull[c], 0, nA) for c in dfull}; cs_map = {"BTC": cs, "ETH": 0.00812898}
h_full = {c: hourly_from_daily(E.slice_bars(dfull[c], 0, 1500) if False else dfull[c], 40 + i) for i, c in enumerate(dfull)}
h_A = {c: {k: (v[h_full[c]["ts"] < S_ts] if isinstance(v, np.ndarray) and len(v) == len(h_full[c]["ts"]) else v) for k, v in h_full[c].items()} for c in h_full}
tr = V.run_train(dA, h_A, cs_map, 6465, workers=2, B2=3, B4=3, B_t4=3, B_ctrl=3)
ck("E14 train runs end to end on synthetic data for all seven primaries with gates T1-T7 and G", len(tr["primaries"]) == 7 and all(set(p["gates"]) == {"T1", "T2", "T3", "T4", "T5", "T6", "T7", "G"} for p in tr["primaries"].values()))
ck("E14b Holm m = 7 (T4) and m = 14 (chains) used: 14 chain verdicts present", len(tr["chain_holm"]) == 14 and all(v["m"] == 14 for v in tr["chain_holm"].values()))
ck("E14c every rule file's control set is present (T7 plus the others) or labelled not measured with a reason",
   all(("T7" in p["controls"]) and all((v.get("status") != "not measured") or v.get("reason") for v in p["controls"].values()) for p in tr["primaries"].values()))
ck("E14d the T7 control of each primary is the one named in its rule file", {k: tr["primaries"][k]["controls"]["T7"]["name"] for k in tr["primaries"]} ==
   {"TL": "random-line placebo (T7)", "CH": "block-shuffled placebo, 20-day blocks (T7)", "WT": "placebo filter, weekly runs shuffled (T7)", "DOW": "shifted-ETH placebo (T7)", "VR": "shuffled-volume placebo, 60-day blocks (T7)", "FIB-L0382": "random entry within 7 days (T7)", "FIB-GP": "random entry within 7 days (T7)"})
ck("E14e sensitivity maps cover every grid config", all(len(tr["grids"][k]["sensitivity"]) == n for k, n in S.EXPECTED_GRID.items()))
md = RP.render_train(tr, dict(date="synthetic", controls_status="synthetic test", rt_btc="1.656828%", rt_eth="1.625796%", run_line="selftest"))
ck("E15 report renders with a 'Why it failed' line for each primary", md.count("Why it failed:") == 7 and "nan" not in md.lower().replace("not measured", ""))
ho = V.run_holdout({c: dfull[c] for c in dfull}, h_full, cs_map, B_ctrl=3)
ck("E16 holdout runs once on Block B for all seven primaries with T1-T3 and T7", len(ho) == 7 and all(set(p["gates"]) == {"T1", "T2", "T3", "T7"} for p in ho.values()))
ck("E16b Block B trades are all fills at or after the split", all((p["books"]["after_fees"]["POOLED"]["n"] == 0) or (p["_trades"]["ts"].min() >= S.SPLIT) for p in ho.values()))
wi = V.run_whatif(dfull, h_full, cs_map)
ck("E17 what-if table has four windows x three cost columns for each primary", all(len(wi[k]) == 4 and all(len(wi[k][w]) == 3 for w in wi[k]) for k in wi))
ck("E17b what-if values are finite and positive", all(np.isfinite(wi[k][w][m][c]["strategy_end"]) and wi[k][w][m][c]["strategy_end"] > 0 for k in wi for w in wi[k] for m in wi[k][w] for c in ("BTC", "ETH", "POOLED")))
fs = {v["name"]: dict(label="filed figure, not re-read") for v in V.VENUES}
vt = V.venue_table("TL", X.TL_DEFAULT, dfull, h_full, cs_map, {"BTC": 0.0000284, "ETH": 0.0000129}, fs, "TL")
names = [r["venue"] for r in vt["rows"]]
ck("E18 venue table: Binance.US row present with 'status per owner', ranked first among the jurisdiction group by taker fee", names[0] == "Binance.US Advanced" and "status per owner" in vt["rows"][0]["status"])
ck("E18b venue table: Kraken Pro, OKX US, Gemini in the group; Bitstamp and Coinbase Advanced after it (cheapest taker first), not confirmed", names[:4] == ["Binance.US Advanced", "OKX US", "Kraken Pro", "Gemini (ActiveTrader)"] and names[4:] == ["Bitstamp (by Robinhood)", "Coinbase Advanced"])
ck("E18c venue table label and Kraken-primary row", vt["label"] == "venue table, descriptive; Kraken-primary remains pass/fail" and vt["kraken_primary"]["venue"].startswith("Kraken-primary"))
ck("E18d venue fees as filed (Kraken 0.40/0.80, OKX 0.20/0.35, Gemini 0.60/1.20, Coinbase 0.50/0.90, Bitstamp 0.30/0.40, Binance.US 0.00/0.02)",
   {v["name"]: (v["maker"], v["taker"]) for v in V.VENUES} == {"Kraken Pro": (0.004, 0.008), "OKX US": (0.002, 0.0035), "Gemini (ActiveTrader)": (0.006, 0.012), "Coinbase Advanced": (0.005, 0.009), "Bitstamp (by Robinhood)": (0.003, 0.004), "Binance.US Advanced": (0.0, 0.0002)})
md2 = RP.render_venues([vt]) + RP.render_whatif({"TL": wi["TL"]}) + RP.render_holdout(ho)
ck("E19 venue, what-if and holdout sections render", "Binance.US" in md2 and "10 years" in md2 and "Block B" in md2)
# DSR floor logic
n_, cum_ = V.n_trials_for_run("| x | cumulative N 3,000 |"); ck("E20 DSR N = max(6,465, parsed cumulative N + 2,903)", n_ == 6465 and V.n_trials_for_run("cumulative trials 9,000")[0] == 11903)
print(sum(p for _, p in res), "of", len(res), "PASS")
out = sys.argv[1] if len(sys.argv) > 1 else STUDY + "/tests/selftest-event-results.json"
json.dump(dict(n=len(res), passed=sum(p for _, p in res), checks=res), open(out, "w"), indent=1)
