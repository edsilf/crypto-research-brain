#!/usr/bin/env python3
"""CB-5 self-test v3 (SYNTHETIC DATA ONLY; reads PREREG-LOG.md text only for the v2 guard cases). Re-runs the v2 checks (units, guard cases, e2e) without touching
_harness/tests/selftest-results.json, then the new checks of CONDITIONS sections 2-4 and 7, then the whole pipeline (train, holdout, report) on made-up coins.
usage: PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 cb5_selftest_v3.py"""
import sys, os, json, time, tempfile, shutil, subprocess, inspect
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.dirname(HERE); HARN = os.path.join(os.path.dirname(STUDY), "_harness")
sys.path.insert(0, HARN); sys.path.insert(0, HERE)
import numpy as np
import hx_core as H, hx_gates as G, hx_pool as P, hx_synth as S
import selftest as ST                     # v2 module: imported only; its main (which writes tests/selftest-results.json) is never called
import cb5_holm as HM, cb5_labels as L, cb5_venues as V, cb5_whatif as WI, cb5_driver as D, cb5_report as R, cb5_bh_fix as BH

RES = []
def check(name, cond, detail=""): RES.append(dict(name=name, passed=bool(cond), detail=str(detail)[:400]))

def synth_coins(seed=3):
    rng = np.random.default_rng(seed); coins = {}; t0 = 1483228800; SPLIT = 1704067200
    spec = [("S1", 0, 3600, 0.010), ("S2", 0, 3600, 0.0), ("S3", 0, 3600, 0.0), ("S4", 1700, 1900, 0.0), ("S5", 2660, 940, 0.0)]
    for name, off, n, mu in spec:
        o, c = S.planted_series(n, rng, mu) if mu else S.null_series(n, rng)
        ts = (t0 + (off + np.arange(n)) * 86400).astype(np.int64)
        coins[name] = dict(o=o, c=c, ts=ts, a_end=int((ts < SPLIT).sum()), cs=H.c_side(H.rt_cost(3.0)), coin=name, rt=H.rt_cost(3.0), measured=True)
    return coins

def new_checks():
    a = HM.holm_adjust([1 / 2001]); check("N1a Holm: one p = 1/2001 gives 15/2001", abs(a[0] - 15 / 2001) < 1e-12 and a[0] < 0.01, a)
    b = HM.holm_adjust([0.0005, 0.001, None]); check("N1b Holm: ranks, multipliers 15 and 14, None enters as 1", abs(b[0] - 0.0075) < 1e-12 and abs(b[1] - 0.014) < 1e-12 and b[2] == 1.0, b)
    try: HM.holm_adjust([0.5] * 16); ok = False
    except ValueError: ok = True
    check("N1c Holm: more than 15 tests refused (m never changes)", ok)
    c = HM.holm_adjust([0.001, 0.0005]); check("N1d Holm: monotone (adjusted of larger p never below adjusted of smaller p)", c[0] >= c[1], c)
    check("N2a cost per side at the rule cost 0.00828414 = c_side(rt_cost(5.6828))", abs(H.c_side(H.rt_cost(5.6828)) - 0.00828414) < 1e-12, H.c_side(H.rt_cost(5.6828)))
    check("N2b cost per side at the sensitivity cost 0.00838932 = c_side(rt_cost(7.7864))", abs(H.c_side(H.rt_cost(7.7864)) - 0.00838932) < 1e-12)
    check("N3 permutation note attached to every printed p", L.PERM_NOTE in L.p_text(0.01) and L.PERM_NOTE in L.p_text(0.01, 0.15))
    ok1 = dict(G1=dict(passed=True), G2=dict(p=1 / 2001), G3=dict(passed=True), G4=dict(p=1 / 2001), passed_all=True)
    ok2 = dict(G1=dict(passed=True), G2=dict(p=2 / 2001), G3=dict(passed=True), G4=dict(p=1 / 2001), passed_all=True)
    bad = dict(G1=dict(passed=False), stopped_at="G1", passed_all=False)
    ev = HM.evaluate_chains({"a": ok1}, {"a": 1095}); check("N4a one chain at p = 1/2001 on both gates passes the Holm rule (thr 0.01)", ev["a"]["passed_all_adjusted"] and ev["a"]["thr4"] == 0.01, ev["a"])
    ev = HM.evaluate_chains({"a": ok2}, {"a": 1095}); check("N4b one chain at p2 = 2/2001 fails (15 x 2/2001 = 0.015)", not ev["a"]["passed_all_adjusted"], ev["a"])
    ev = HM.evaluate_chains({"a": ok1, "b": bad, "c": None}, {"a": 407, "b": 1095, "c": 511}); check("N4c failed or missing chains enter as p = 1; short OOS uses threshold 0.05", ev["a"]["passed_all_adjusted"] and ev["a"]["thr4"] == 0.05 and not ev["b"]["passed_all_adjusted"] and not ev["c"]["passed_all_adjusted"], ev)
    rng = np.random.default_rng(7); o, cc = S.planted_series(2556, rng, 0.011); r = G.four_gates(G.make_grid("EMA"), o, cc, 0.00828414, W=1461, B2=60, B4=60, seed=7)
    e = HM.evaluate_chains({"x": r}, {"x": 1095})["x"]; check("N4d adjusted p equals min(1, 15 x raw p) for a single chain", abs(e["p2_adj"] - min(1.0, 15 * r["G2"]["p"])) < 1e-12, (e["p2_adj"], r["G2"]["p"]))
    n = 100; flat = dict(o=np.full(n, 100.0), c=np.full(n, 100.0), ts=(1483228800 + np.arange(n) * 86400).astype(np.int64), a_end=n, cs=0.01)
    bx = WI.bh_pooled_block({"F": flat}, "A", 1.0, True); bo = WI.bh_pooled_block({"F": flat}, "A", 1.0, False); bh = P.buy_and_hold_pooled({"F": flat}, "A")
    check("N5 buy-and-hold baseline: with exit = 0.99 x 0.99 - 1, entry only = -1%, equals the harness figure", abs(bx["total_return"] - (0.99 * 0.99 - 1)) < 1e-12 and abs(bo["total_return"] + 0.01) < 1e-12 and abs(bh["total_return"] + 0.01) < 1e-12, (bx, bo, bh))

    # N5b/N5c: corrected buy-and-hold vs a hand-computed value, and vs the exact exit-cost effect (cb5_bh_fix; harness v2 not edited)
    o = np.array([100.0, 102.0, 101.0, 104.0, 108.0]); c = np.array([102.0, 101.0, 104.0, 108.0, 110.0])
    cs = 0.00828414; ts = (1483228800 + np.arange(5) * 86400).astype(np.int64)
    ser = dict(o=o, c=c, ts=ts, a_end=5, cs=cs); Ppts = np.concatenate([o, c[-1:]]); Rhand = Ppts[1:] / Ppts[:-1] - 1.0
    net_both = Rhand.copy(); net_both[0] -= cs; net_both[-1] -= cs
    hand = float(np.prod(1.0 + net_both) - 1.0)
    both = BH.buy_and_hold_both({"H": ser}, "A")
    check("N5b corrected buy-and-hold equals a hand-computed value with entry and exit costs (5-bar synthetic, cs = 0.00828414)", abs(both["corrected"]["total_return"] - hand) < 1e-15, (both["corrected"]["total_return"], hand, Rhand))
    check("N5c corrected minus harness daily series equals the exact exit-cost effect (zeros except -cs on the last bar)", np.allclose(both["exit_effect_daily"], both["last_effect"]) and np.allclose(both["exit_effect_daily"][:-1], 0.0) and abs(both["exit_effect_daily"][-1] + cs) < 1e-15, both["exit_effect_daily"])
    # same identity on a multi-coin synthetic set (staggered last bars allowed)
    sc = synth_coins(9); b2 = BH.buy_and_hold_both(sc, "A")
    check("N5d multi-coin: corrected minus harness equals the equal-sleeve mean of -cs on each sleeve's last bar of the block", np.allclose(b2["exit_effect_daily"], b2["last_effect"]), (float(b2["totals"]["corrected"]), float(b2["totals"]["harness"])))
    check("N5e what-if/report re-export is the same function: WI.bh_pooled_block total_return equals BH.buy_and_hold_pooled_corrected", abs(WI.bh_pooled_block({"H": ser}, "A", 1.0, True)["total_return"] - both["corrected"]["total_return"]) < 1e-15)
    w = WI.whatif_pooled({"F": flat}, None, "10y", "2016-12-06", WI.cs_rule()); w0 = WI.whatif_pooled({"F": flat}, None, "10y", "2016-12-06", WI.cs_zero())
    check("N6a what-if buy-and-hold on a flat series: $980.10 after fees, $1,000.00 before fees; 10-year window starts at 2017-01-01", w["status"] == "ok" and abs(w["value"] - 980.1) < 1e-9 and abs(w0["value"] - 1000.0) < 1e-9 and w["start"] == "2017-01-01", (w, w0))
    check("N6b a window after the series end reads NOT APPLICABLE", WI.whatif_pooled({"F": flat}, None, "1y", "2025-12-06", WI.cs_rule())["status"] == L.NOT_APPLICABLE)
    late = dict(flat, ts=flat["ts"] + 3000 * 86400); wl = WI.whatif_pooled({"F": late}, None, "5y", "2021-12-06", WI.cs_rule(), only=["F"])
    check("N6c single coin first bar after a 5-year start reads NOT APPLICABLE; the 10-year row starts at its first bar", wl["status"] == L.NOT_APPLICABLE and WI.whatif_pooled({"F": late}, None, "10y", "2016-12-06", WI.cs_rule(), only=["F"])["status"] == "ok", wl)
    a, b = V.rank_venues(); names = [v["name"] for v in a]
    check("N7a jurisdiction-usable venues ranked by fee, Binance.US first", names[0].startswith("Binance.US") and names == [v["name"] for v in sorted(a, key=lambda v: v["taker"])] and len(a) == 5 and len(b) == 3, names)
    bu = [v for v in a if v["name"].startswith("Binance.US")][0]; kr = [v for v in a if v["name"].startswith("Kraken")][0]
    check("N7b Binance.US labelled 'status per owner'; Kraken is the pass/fail venue", bu["status"] == "status per owner" and "pass/fail" in kr["status"] and "data-only" not in json.dumps(V.load_venues()))
    coins = synth_coins(); cfg = G.make_grid("EMA")[7]; tr = [V.block_stats(cfg, V.with_cost(coins, f), "A")["total_return"] for f in (0.0, 0.0002, 0.008, 0.012)]
    check("N7c net total return does not rise with the fee; fee 0 equals the before-fee row", all(tr[i] >= tr[i + 1] for i in range(3)) and abs(tr[0] - V.block_stats(cfg, V.with_cost(coins, zero=True), "A")["total_return"]) < 1e-12, tr)
    src = inspect.getsource(D.run_train) + inspect.getsource(HM) + inspect.getsource(D.run_holdout)
    check("N8 no venue or Binance reference in the selection, gate or holdout code", not any(s in src.lower() for s in ("venue", "binance")))
    env = {k: v for k, v in os.environ.items() if k != "PYTHONDONTWRITEBYTECODE"}
    r = subprocess.run([sys.executable, os.path.join(HERE, "cb5_driver.py"), "train", "--review", "x" * 16], capture_output=True, text=True, env=env)
    check("N9a driver refuses without PYTHONDONTWRITEBYTECODE=1", r.returncode != 0 and "PYTHONDONTWRITEBYTECODE" in (r.stdout + r.stderr), (r.stdout + r.stderr)[-200:])
    tmp = tempfile.mkdtemp(); os.makedirs(os.path.join(tmp, "x", "__pycache__")); open(os.path.join(tmp, "x", "__pycache__", "a.pyc"), "w").write("x")
    D.clean_pycache([tmp]); check("N9b own pycache cleanup removes __pycache__ and leaves no .pyc", not os.path.exists(os.path.join(tmp, "x", "__pycache__"))); shutil.rmtree(tmp)
    ps = D.PINS["prereg/PREREG-HX-COMMON.md"]; rv = "79e41e2f1a2cffc1"; ch = "c" * 64; c12 = D.COND12
    row = lambda t, d, note="": f"| 2026-12-06 {t} MST | {d} | x | {'0' * 64} | {note} |"
    lock = row("18:00", "cb5 CODE LOCK (files)", f"CODE-HASHES {ch[:8]}"); o3 = row("18:10", "cb5 clearance: OVERSEER 3 post-lock (status CLEARED)", f"PREREG {ps[:12]} conditions {c12} review {rv}")
    sa = row("18:12", "cb5 clearance: LEAD-BRAIN key CLEARED", f"PREREG {ps[:12]} conditions {c12} review {rv}"); sa_no = row("18:12", "cb5 clearance: LEAD-BRAIN key CLEARED", f"PREREG {ps[:12]} review {rv}")
    check("N10a keys_ok accepts both keys quoting the conditions prefix", D.keys_ok("\n".join([lock, o3, sa]), ch, rv)[0])
    check("N10b keys_ok refuses a key row that does not quote the conditions prefix", not D.keys_ok("\n".join([lock, o3, sa_no]), ch, rv)[0])
    check("N11 log_max_n reads N figures", D.log_max_n("| x | N_log plus own configs 3474 (read) |") == 3474 and D.log_max_n("DSR N floor 6377, 6465 with") == 6377)
    c = np.array([100.0] * 100 + [130.0] * 10); lab = [D.regime_label(c, 100), D.regime_label(c * 0 + 100, 100), D.regime_label(c, 50)]
    check("N12 regime label: Sideways on a flat series, Unlabeled before 91 bars", lab[1] == "Sideways" and lab[2] == "Unlabeled" and lab[0] in ("Rising", "Sideways"), lab)

def pipeline():
    coins = synth_coins(); tmp = tempfile.mkdtemp(prefix="cb5-synth-"); out = os.path.join(tmp, "results"); t = time.time()
    tr = D.run_train(coins, out, 3548, B_fam=12, B2=30, B4=30, n_circ=20, expected_eligible=None, workers=1, harness_labels=[])
    check("P1 train runs end to end on synthetic coins (3 families, 9 chains with m = 15)", set(tr["families"]) == set(D.FAMILIES) and len(tr["coin_chains"]) == 9 and os.path.exists(os.path.join(out, "train.json")), tr["eligible_series"])
    check("P2 every chain carries the permutation note and Holm-adjusted p", all(L.PERM_NOTE == v["perm_note"] and v["m"] == 15 for v in tr["coin_chains"].values()))
    ho = D.run_holdout(coins, out, harness_labels=[], n_circ=20)
    check("P3 holdout runs once, the marker is written, a second call is refused", os.path.exists(os.path.join(out, "HOLDOUT-STARTED")) and subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {HERE!r}); import cb5_driver as D; D.run_holdout({{}}, {out!r})"], capture_output=True, text=True).returncode != 0)
    ctl = dict(files={}, summary={}, harness_labels=[], validated=True); chart = os.path.join(tmp, "chart.png")
    R.write_report(coins, out, STUDY, "d" * 64, chart_path=chart, ctl=ctl); md = open(os.path.join(out, "results.md")).read()
    check("P4 results.md written with the permutation note, the Binance.US label, the what-if, the venue tables and the buy-and-hold correction note", L.PERM_NOTE in md and "status per owner" in md and "What if I had started" in md and "Binance.US Advanced" in md and "before fees" in md and BH.CORRECTION_NOTE in md, len(md))
    check("P5 results.md never says 'data-only for the team'", "data-only for the team" not in md)
    check("P6 per-trade csv files and the chart exist", os.path.exists(chart) and any(f.startswith("per-trade-train") for f in os.listdir(out)), os.listdir(out))
    shutil.rmtree(tmp); return round(time.time() - t)

if __name__ == "__main__":
    t0 = time.time(); ST.units(); ST.guard_cases(); ST.e2e(); RES.extend(ST.RES); n_v2 = len(ST.RES)
    new_checks(); secs = pipeline()
    fails = [r["name"] for r in RES if not r["passed"]]
    summ = dict(n_checks=len(RES), n_pass=len(RES) - len(fails), failed=fails, v2_checks_rerun=n_v2, pipeline_seconds=secs, seconds=round(time.time() - t0), checks=RES,
                started=time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    dst = os.path.join(STUDY, "controls-v3", f"selftest-v3-{time.strftime('%H%M')}.json")
    with open(dst, "w") as fh: json.dump(summ, fh, indent=1)
    print(f"{summ['n_pass']}/{summ['n_checks']} PASS (v2 checks re-run: {n_v2}); failed: {fails}; -> {dst}"); sys.exit(1 if fails else 0)
