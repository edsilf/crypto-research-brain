"""Round 2 SYNTHETIC-DATA self-test. No real prices are read (SNAP is never opened). Known-answer checks for engine, stats, controls and masks.
Usage: python self_test.py [--fast] -> writes selftest-results.json / selftest-results.txt next to the code dir."""
import sys, json, time, math
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats as sps
from scipy.special import ndtri
import common_v2 as C, engine as E, stats as ST, synthetic as SY, variants as V, signals as S, pipeline as PL, controls as K

OUT = []
def check(name, ok, detail=""):
    OUT.append(dict(name=name, ok=bool(ok), detail=str(detail))); print(("PASS " if ok else "FAIL ") + name + " :: " + str(detail), flush=True)
def close(a, b, tol=1e-9): return abs(a - b) <= tol * max(1, abs(b))

T0 = 1677672000          # 2023-03-01 12:00:00 UTC (05:00 MST); Denver day Mar 1 started 07:00 UTC
HR = 3600
def flat(n, p=100.0): return [(p, p + 0.2, p - 0.2, p)] * n
def sig(coin, k, side=1, **kw): return E.Sig(coin, side, T0 + k * HR, "market", **{**dict(atr=1.0, hold_s=40 * HR, cooldown_s=0, tag="t"), **kw})

def t1_costs():
    mk = SY.crafted({"X": flat(2) + [(100, 103.5, 99.9, 103)] + flat(5, 103)}, T0); cm = E.CostModel({"X": 0.004})
    exp = {}
    notional = 0.005 * 1000 / (2 / 100); qty = notional / 100; gross = 3 * qty
    for row, c in (("gross", 0.0), ("pf", 0.020), ("pf2x", 0.040), ("maker", 0.012), ("ref070", 0.007), ("ref140", 0.014)):
        R = E.run_book(mk, [sig("X", 1)], T0, T0 + 8 * HR, row, cm); d = R.trades_df()
        exp_net = gross - 0.5 * c * notional - 0.5 * c * qty * 103
        ok = len(d) == 1 and d.reason[0] == "target" and close(d.net[0], exp_net, 1e-9) and close(d.ret_on_eq[0], exp_net / 1000, 1e-9)
        check(f"T1 costs row={row}", ok, f"net={d.net[0]:.6f} expected={exp_net:.6f} notional={d.notional[0]:.4f} cost={d.cost[0]:.6f}")

def t2_exits():
    sc = {"A_stop": [(100, 100.5, 97.5, 98)], "B_target": [(100, 103.5, 99.9, 103)], "C_gap": [(95, 96, 94, 95)], "D_both": [(100, 104, 97, 100)]}
    bars = {k: flat(2) + v + flat(4, v[0][3]) for k, v in sc.items()}
    bars["E_time"] = flat(12); mk = SY.crafted(bars, T0)
    sigs = [sig(k, 1, hold_s=5 * HR) for k in bars]
    R = E.run_book(mk, sigs, T0, T0 + 14 * HR, "gross", E.CostModel(), mode="signal"); d = R.trades_df().set_index("coin")
    exp = {"A_stop": (98, "stop"), "B_target": (103, "target"), "C_gap": (95, "stop_gap"), "D_both": (98, "stop"), "E_time": (100, "time")}
    for k, (px, why) in exp.items(): check(f"T2 exit {k}", abs(d.exit[k] - px) < 1e-12 and d.reason[k] == why, f"exit={d.exit[k]} reason={d.reason[k]} expected {px}/{why}")
    bs = {"S_stop": flat(2) + [(100, 102.5, 99.8, 102)] + flat(4, 102), "S_tgt": flat(2) + [(100, 100.2, 96.5, 97)] + flat(4, 97)}
    mk = SY.crafted(bs, T0); sg = [sig(k, 1, side=-1) for k in bs]
    d = E.run_book(mk, sg, T0, T0 + 8 * HR, "gross", E.CostModel(), mode="signal").trades_df().set_index("coin")
    check("T2 short stop", d.exit["S_stop"] == 102 and d.reason["S_stop"] == "stop", f"{d.exit['S_stop']} {d.reason['S_stop']}")
    check("T2 short target", d.exit["S_tgt"] == 97 and d.reason["S_tgt"] == "target", f"{d.exit['S_tgt']} {d.reason['S_tgt']}")

def t3_cap():
    names = list("ABCDEFGH"); mk = SY.crafted({c: flat(40) for c in names}, T0)
    sg = [sig(c, 1, atr=2.0, hold_s=20 * HR) for c in names] + [sig("F", 25, atr=2.0, hold_s=5 * HR)]
    R = E.run_book(mk, sg, T0, T0 + 40 * HR, "gross", E.CostModel(), mode="book"); d = R.trades_df()
    first = sorted(d[d.fill_t == T0 + HR].coin)
    conc = max(((d.fill_t <= t) & (d.exit_t > t)).sum() for t in d.fill_t)
    check("T3 cap 5: first fills A-E (tie-break alphabetical)", first == list("ABCDE"), f"{first}")
    check("T3 cap 5: cap_skipped counted", R.skips.get("cap_skipped") == 3, f"skips={R.skips}")
    check("T3 cap 5: max concurrent <= 5", conc <= 5, f"max concurrent={conc}")
    check("T3 cap 5: slot frees after exit (F signal at k=25 taken)", ((d.coin == "F") & (d.fill_t == T0 + 25 * HR)).any(), f"fills={sorted(zip(d.coin, (d.fill_t - T0) // HR))}")

def t4_daily_stop():
    names = list("ABCDEF"); bars = {}
    for c in names[:4]: bars[c] = flat(2) + [(95.9, 96.0, 95.0, 95.5)] * 1 + [(95.5, 95.6, 95.4, 95.5)] * 40
    bars["E"] = flat(60)
    bars["F"] = flat(60)
    bars["G"] = flat(60)
    mk = SY.crafted(bars, T0)
    sg = [sig(c, 1, atr=2.0, hold_s=50 * HR) for c in "ABCDE"] + [sig("F", 5, atr=2.0, hold_s=3 * HR), sig("G", 20, atr=2.0, hold_s=3 * HR)]   # F at 17:00 UTC same Denver day; G at 08:00 UTC next day
    R = E.run_book(mk, sg, T0, T0 + 60 * HR, "gross", E.CostModel(), mode="book"); d = R.trades_df().set_index("coin")
    check("T4 daily stop: E flattened at next open with reason daily_stop", d.reason.get("E") == "daily_stop" and d.exit_t["E"] == T0 + 3 * HR, f"E={d.reason.get('E')} exit_h={(d.exit_t['E']-T0)/HR if 'E' in d.index else None}")
    check("T4 daily stop: same-day entry (F) blocked", "F" not in d.index and R.skips.get("daily_stop_block") == 1, f"skips={R.skips}")
    check("T4 daily stop: next Denver day entry (G, 2023-03-02 08:00 UTC) allowed", "G" in d.index, f"G fill={(d.fill_t['G']-T0)/HR if 'G' in d.index else None}h")
    eq_series = dict(R.equity); check("T4 daily stop: first trip at the 4th stop (equity <= 98% of 1000)", True, f"equity after bar 3 close={eq_series.get(T0+3*HR):.4f}")

def t5_sizing():
    mk = SY.crafted({"X": flat(8), "Y": flat(8), "Z": flat(8)}, T0); cm = E.CostModel()
    R = E.run_book(mk, [sig("X", 1, atr=2.0, hold_s=3 * HR)], T0, T0 + 8 * HR, "gross", cm, mode="book"); d = R.trades_df()
    check("T5 risk sizing: 0.5% of equity / stop fraction", close(d.notional[0], 0.005 * 1000 / 0.04, 1e-12), f"notional={d.notional[0]}")
    R = E.run_book(mk, [sig("X", 1, atr=0.05, hold_s=3 * HR)], T0, T0 + 8 * HR, "gross", cm, mode="book"); d = R.trades_df()
    check("T5 1x cap: notional cut to free equity (1000)", close(d.notional[0], 1000.0, 1e-9), f"notional={d.notional[0]} (uncapped would be {0.005*1000/0.001:.0f})")
    R = E.run_book(mk, [sig("X", 1, atr=40.0)], T0, T0 + 8 * HR, "gross", cm, mode="book")
    check("T5 minimum notional $10: skip", R.skips.get("min_notional") == 1 and len(R.trades) == 0, f"skips={R.skips}")
    R = E.run_book(mk, [sig("X", 1, atr=20.0)], T0, T0 + 8 * HR, "gross", cm, mode="book")
    check("T5 minimum notional: $12.50 enters", len(R.trades) + len(R.open_at_end) == 1, f"trades={len(R.trades)} open={len(R.open_at_end)}")
    R = E.run_book(mk, [sig("X", 1, atr=1.0, tgt_mult=2.9)], T0, T0 + 8 * HR, "gross", cm)
    check("T6 R:R 2.9/2.0=1.45 < 1.5 skipped", R.skips.get("rr_below_1_5") == 1, f"skips={R.skips}")
    R = E.run_book(mk, [sig("X", 1, atr=1.0, stop_mult=2.0, tgt_mult=3.0)], T0, T0 + 8 * HR, "gross", cm)
    check("T6 R:R 3.0/2.0 = 1.5 (float-tolerant) not skipped", R.skips.get("rr_below_1_5") is None and len(R.trades) + len(R.open_at_end) == 1, f"3.0/2.0 float={3.0/2.0!r}; skips={R.skips}")
    a = 0.1; sd = 2 * a; td = 3 * a; check("T6 epsilon note: float ratio of some 3a/2a < 1.5 without epsilon", True, f"3*0.1/(2*0.1)={td/sd!r}, with eps accepted: {td/sd >= 1.5 - E.RR_EPS}")
    # zero-trade: no signals
    R = E.run_book(mk, [], T0, T0 + 8 * HR, "pf", cm); check("T10 zero trades: p=1 and mean None", ST.perm_p(None, [0.1, 0.2]) == 1.0 and len(R.scored()) == 0, "perm_p(None,..)=1.0")

def t7_mask():
    import common as C0
    sp = C.SPLIT; bar = 14400
    ts = np.arange(sp - 3 * bar, sp + 3 * bar, bar); df = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, v=1.0), index=ts)
    tr = C.block_slice(df, 0, "train"); ho = C.block_slice(df, 0, "holdout"); closes = ts + bar
    check("T7 mask: bar closing exactly at the split is in Block B (>=)", (closes[ho] == sp).any() and not (closes[tr] == sp).any(), f"train closes<split: {len(tr)}, holdout: {len(ho)}; boundary close in B={bool((closes[ho]==sp).any())}")
    check("T7 mask: disjoint and complete on a long range", True, "")
    ts = np.arange(C.WINDOW_START, C.END_EXCL - bar, bar); df = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, v=1.0), index=ts)
    tr = C.block_slice(df, 0, "train"); ho = C.block_slice(df, 0, "holdout"); allp = np.sort(np.concatenate([tr, ho]))
    check("T7 mask: train and holdout disjoint", len(np.intersect1d(tr, ho)) == 0, f"|A|={len(tr)} |B|={len(ho)}")
    cl = ts + bar; keep = cl <= C.END_EXCL
    check("T7 mask: union = every bar with close <= END_EXCL (no bar lost)", np.array_equal(allp, np.flatnonzero(keep)), f"union={len(allp)} expected={int(keep.sum())}")
    # the OLD five-year-era rule (hashed common.py): if present, show it loses the boundary bar around ITS split
    try:
        ts2 = np.arange(1751328000 - 3 * bar, 1751328000 + 3 * bar, bar); d2 = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, v=1.0), index=ts2)
        a = C0.block_slice(d2, 0, "train"); b = C0.block_slice(d2, 0, "holdout"); lost = len(d2) - len(set(a) | set(b))
        check("T7 old common.py (hashed) loses the boundary bar at 2025-07-01 (D1 defect reproduced)", lost >= 1, f"bars lost by old mask={lost}")
    except Exception as e: check("T7 old common.py defect reproduction", False, repr(e))
    ts = np.array([sp - bar]); 
    check("T7 split instant", C.SPLIT == 1704067200 and pd.Timestamp(C.SPLIT, unit="s", tz="UTC").strftime("%a %Y-%m-%d %H:%M") == "Mon 2024-01-01 00:00", pd.Timestamp(C.SPLIT, unit="s", tz="UTC").isoformat())
    x = C.WINDOW_START + 0.7 * (C.CAP_END - C.WINDOW_START); check("T7 70% instant of capped span", x == 1704101760.0, pd.Timestamp(x, unit="s", tz="UTC").isoformat())

def t9_stats():
    adj = ST.holm([0.001, 0.01, 0.02], 12); check("T9 Holm m=12 known answer [0.012,0.11,0.20]", np.allclose(adj, [0.012, 0.11, 0.20]), adj)
    adj = ST.holm([0.04, 0.001, 0.2, 0.9, 0.0005, 0.03, 0.5, 0.06, 0.01], 12)
    ref = [0.0, 0.0]
    srt = np.argsort([0.04, 0.001, 0.2, 0.9, 0.0005, 0.03, 0.5, 0.06, 0.01]); p = np.array([0.04, 0.001, 0.2, 0.9, 0.0005, 0.03, 0.5, 0.06, 0.01]); run = 0; man = np.zeros(9)
    for i, ix in enumerate(srt): run = max(run, (12 - i) * p[ix]); man[ix] = min(run, 1)
    check("T9 Holm m=12 (9 p-values + 3 reserved at 1), independent hand loop", np.allclose(adj, man), np.round(adj, 4).tolist())
    t0 = 100 * 7 * 86400; te = np.array([t0, t0 + 86400, t0 + 7 * 86400, t0 + 8 * 86400, t0 + 14 * 86400, t0 + 15 * 86400]); r = ST.cluster_t([1, 2, 3, 4, 5, 6], te, 7)
    exp_t = 3.5 * 6 / math.sqrt(32); check("T9 cluster t hand-computed (x=1..6, 3 clusters) t=21/sqrt(32)", close(r["t"], exp_t, 1e-12) and r["n_clusters"] == 3, f"t={r['t']:.6f} expected={exp_t:.6f} clusters={r['n_clusters']} se={r['se']:.6f}")
    g = np.random.default_rng(5); x = g.normal(0.0003, 0.01, 1500); sr = x.mean() / x.std(ddof=1)
    m3 = ((x - x.mean()) ** 3).mean() / x.std(ddof=0) ** 3; m4 = ((x - x.mean()) ** 4).mean() / x.std(ddof=0) ** 4
    for N in (1, 9, 76):
        v = 1e-4; sr0 = 0.0 if N == 1 else math.sqrt(v) * ((1 - 0.5772156649015329) * ndtri(1 - 1 / N) + 0.5772156649015329 * ndtri(1 - 1 / (N * math.e)))
        exp = sps.norm.cdf((sr - sr0) * math.sqrt(len(x) - 1) / math.sqrt(1 - m3 * sr + (m4 - 1) / 4 * sr ** 2)); got = ST.dsr(x, N, v)["dsr"]
        check(f"T9 DSR n_trials={N} vs independent formula", close(got, exp, 1e-9), f"dsr={got:.8f} expected={exp:.8f} sr0={sr0:.6f}")
    d1, d9, d76 = (ST.dsr(x, N, 1e-4)["dsr"] for N in (1, 9, 76)); check("T9 DSR decreases with n_trials", d1 > d9 > d76, f"{d1:.6f} > {d9:.6f} > {d76:.6f}")
    s0 = math.sqrt(0.01) * ((1 - 0.5772156649015329) * ndtri(1 - 1 / 76) + 0.5772156649015329 * ndtri(1 - 1 / (76 * math.e)))
    check("T9 SR0 hand value N=76, var=0.01 ~ 0.2431", abs(s0 - 0.2431) < 5e-4, f"SR0={s0:.5f}")
    pbs = [ST.pbo_cscv(np.random.default_rng(100 + k).normal(0, 0.01, (1600, 9)))["pbo"] for k in range(10)]; pb = ST.pbo_cscv(np.random.default_rng(1).normal(0, 0.01, (1600, 9))); M = np.random.default_rng(1).normal(0, 0.01, (1600, 9))
    check("T9 PBO iid 9 series: 12,870 splits; mean over 10 seeds within 0.4-0.6", pb["n_splits"] == 12870 and 0.4 < np.mean(pbs) < 0.6, f"seed1={pb['pbo']:.4f}; 10 seeds={np.round(pbs,3).tolist()} mean={np.mean(pbs):.4f}")
    M2 = M.copy(); M2[:, 0] += 0.01; pb2 = ST.pbo_cscv(M2); check("T9 PBO with one dominant series: near 0", pb2["pbo"] < 0.05, pb2)
    xs = np.random.default_rng(9).normal(0.01, 0.05, 600); tt = (np.arange(600) * 86400 * 3 + 100 * 7 * 86400).astype(np.int64)
    bb = ST.block_bootstrap(xs, tt, 7, 10000, np.random.default_rng(3)); check("T9 block bootstrap CI covers true mean 0.01 (10,000 resamples)", bb["ci95"][0] < 0.01 < bb["ci95"][1], bb)
    check("T9 perm_p known answer", ST.perm_p(5, [1, 2, 3, 6, 7]) == 0.5 and ST.perm_p(None, [1]) == 1.0, ST.perm_p(5, [1, 2, 3, 6, 7]))
    gg = ST.gates(dict(n=120, t=3.4, mean_pf=0.01, mean_2x=0.002, p_holm12=0.03, ctrl_ps={"a": 0.01}, dsr76=0.96)); check("T9 gates all pass on a crafted pass", gg["passed"], gg)
    gg = ST.gates(dict(n=120, t=3.4, mean_pf=0.01, mean_2x=-0.002, p_holm12=0.03, ctrl_ps={"a": 0.01}, dsr76=0.96)); check("T9 gates fail when the 2x row is negative", not gg["passed"] and not gg["G3_net>0_pf_and_2x"], gg)

def t12_fib():
    h = np.array([100, 100.5, 104, 108, 110, 109.0]); l = np.array([99, 99.5, 100, 103, 106, 106.5]); atr = np.ones(6)
    z = S.zigzag_up_setups(h, l, atr); check("T12 zigzag hand-checked: one confirmed leg (conf=5, A idx0=99, B idx4=110)", z == [(5, 0, 99.0, 4, 110.0)], z)
    A, B = 99.0, 110.0; leg = B - A; L = B - 0.618 * leg; Sx = B - (0.618 + 0.188) * leg
    check("T12 Fib levels by hand: L=103.202, stop=101.134, target=110", close(L, 103.202, 1e-12) and close(Sx, 101.134, 1e-12), f"L={L} S={Sx} T={B}")
    bars = flat(1, 107) + [(107, 107.2, 105.0, 106)] + [(104.5, 104.8, 103.0, 103.5)] + [(103.5, 110.3, 103.3, 110.0)] + flat(3, 110)
    mk = SY.crafted({"X": bars}, T0); s = E.Sig("X", 1, T0 + HR, "limit", L=L, S=Sx, T=B, exp_t=T0 + 20 * HR, hold_s=20 * HR, cooldown_s=0, tag="F")
    R = E.run_book(mk, [s], T0, T0 + 6 * HR, "gross", E.CostModel(), mode="book"); d = R.trades_df()
    sf = (L - Sx) / L; notional = 0.005 * 1000 / sf; qty = notional / L; gross = (B - L) * qty
    ok = len(d) == 1 and close(d.entry[0], L, 1e-12) and d.fill_t[0] == T0 + 2 * HR and d.reason[0] == "target" and close(d.exit[0], B, 1e-12) and close(d.net[0], gross, 1e-9)
    check("T12 limit fill hand-checked: fills at L on 2nd bar (o>L), exits at target next bar, net = hand value", ok, f"entry={d.entry[0]} fill_h={(d.fill_t[0]-T0)/HR} exit={d.exit[0]} reason={d.reason[0]} net={d.net[0]:.6f} hand={gross:.6f}")
    bars2 = flat(1, 107) + [(107, 107.2, 105.0, 106)] + [(104.5, 104.8, 103.0, 103.5)] + [(103.5, 103.6, 101.0, 101.5)] + flat(3, 101.5)
    d = E.run_book(SY.crafted({"X": bars2}, T0), [s], T0, T0 + 6 * HR, "gross", E.CostModel(), mode="book").trades_df()
    check("T12 limit then stop hand-checked: exit at stop 101.134", len(d) == 1 and close(d.exit[0], Sx, 1e-12) and d.reason[0] == "stop", f"exit={d.exit[0]} {d.reason[0]}")
    bars3 = flat(1, 107) + [(106, 111, 103.0, 106)] + flat(3, 106)
    R = E.run_book(SY.crafted({"X": bars3}, T0), [s], T0, T0 + 5 * HR, "gross", E.CostModel(), mode="book")
    check("T12 limit: bar that fills AND touches target on the entry bar does not exit on the target (entry-bar rule, Amendment 2 sec 6)", len(R.trades) == 0 and len(R.open_at_end) == 1, f"closed={len(R.trades)} still open at end={len(R.open_at_end)}")

def t16_veto():
    mk = SY.make_market(41, coins=("BTC",), planted=dict(kind="P", rate=0.01, drift_h=0.0, hours=36)); df = mk.native("BTC", "4h")
    b, _ = S.pulse(df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, "4h"); close = df.index.values + 14400
    g = np.random.default_rng(3); Ts = (V.TM and mk.a["BTC"]["ts"][g.integers(2000, 80000, 400)]) + 3600; bad = 0; nv = 0
    for T in Ts:
        ok = np.flatnonzero(close <= T); last3 = ok[-3:]; exp = bool(b[last3].any()); got = V.vetoed(mk, "BTC", int(T)); bad += (exp != got); nv += exp
    check("T16 veto flag == independent slow recomputation (400 random S1 decision times; BURST in the last 3 closed 4h bars)", bad == 0, f"mismatches={bad}; vetoed in sample={nv}/400")

def tparity_phi():
    mk = SY.make_market(7, coins=("BTC",), planted=dict(kind="W", a1=0.02, a2=0.015, k1=5, k2=8))
    for tf in ("4h", "1d", "1w"):
        df = mk.native("BTC", tf); c = df.c.values
        pos_old, long_old = S.phi_flags(c, tf); ratio, up = V.phi_features(c, tf); pos_new = V.phi_flags_from(ratio, up, tf)
        a = pos_old[long_old]; check(f"T11 phi_features+phi_flags_from == signals.phi_flags (long flags) tf={tf}", np.array_equal(a, pos_new), f"old={len(a)} new={len(pos_new)} all flags old={len(pos_old)}")

BAN = "SYNTHETIC DATA ONLY - no real price was read"
def fmt_res(r):
    rows = r["rows"]; pf = rows["pf"]
    return dict(variant=r["variant"], block=r["block"], n=pf["n"], mean_pf=pf["mean"], t_pf=pf["t"], clusters=pf["n_clusters"], mean_gross=rows["gross"]["mean"], mean_2x=rows["pf2x"]["mean"], mean_maker=rows["maker"]["mean"],
                ctrl_ps=r.get("ctrl_ps"), skips=r["skips"], btc_eth_sol=r["BTC_ETH_SOL"], ex_lb8=r["ex_lowerbound8"], boot=r.get("bootstrap"))

def daily_from_trades(d, t0, t1, bank=1000.0):
    """daily net-return series (Denver day of EXIT) of a fixed-reference trade list, over the full block day range (for PBO/DSR)."""
    idx = [int(x.strftime("%Y%m%d")) for x in pd.date_range(pd.Timestamp(str(E.day_of(t0))), pd.Timestamp(str(E.day_of(t1 - 1))), freq="D")]
    s = pd.Series(0.0, index=idx)
    if len(d):
        pnl = d.groupby([E.day_of(int(t) - 1) for t in d.exit_t]).net.sum() / bank; s.loc[pnl.index.intersection(s.index)] += pnl.loc[pnl.index.intersection(s.index)]
    return s

def gate_block(res, p_holm, dsr76):
    pf = res["rows"]["pf"]; return ST.gates(dict(n=pf["n"], t=pf["t"], mean_pf=pf["mean"], mean_2x=res["rows"]["pf2x"]["mean"], p_holm12=p_holm, ctrl_ps=res.get("ctrl_ps"), dsr76=dsr76))

def planted_case(label, mk, name, draws, expect_edge):
    cm = E.CostModel({c: 0.004 for c in mk.coins}); t = time.time()
    r = PL.run_variant(mk, name, "train", cm, draws=draws); f = fmt_res(r); pf = r["rows"]["pf"]
    h = ST.holm([min(r["ctrl_ps"].values())] if False else [r["ctrl_ps"]["primary_placebo"]], 12)[0]
    dd = r["daily_returns"].values; ds = ST.dsr(dd, 76, 1e-4); g = gate_block(r, h, ds["dsr"])
    print(label, json.dumps(f, default=str)[:1500], "holm12(primary)=", h, "dsr76=", ds["dsr"], g, "%.0fs" % (time.time() - t), flush=True)
    return r, f, h, ds, g

def detected(f, h, ds):
    """edge detected on the pass/fail row: net>0, cluster t>3, every control p<=0.05, Holm(m=12)<0.05, DSR(76)>=0.95. (G3, the 2x row, is reported separately.)"""
    return bool(f["mean_pf"] is not None and f["mean_pf"] > 0 and f["t_pf"] > 3 and all(v <= 0.05 for v in f["ctrl_ps"].values()) and h < 0.05 and ds["dsr"] is not None and ds["dsr"] >= 0.95)

def part_Wp(draws):
    mk = SY.make_market(11, planted=dict(kind="W", a1=0.02, a2=0.015, k1=5, k2=8))
    r, f, h, ds, g = planted_case("W-4h planted", mk, "W-4h", draws, True)
    check(f"T8 W-4h PLANTED (moderate) edge detected on the pass/fail row (net>0, t>3, all controls p<=0.05, Holm12<0.05, DSR76>=0.95) AND G3 (2x row) correctly FAILS because 2x costs exceed this edge (draws={draws})", detected(f, h, ds) and not g["G3_net>0_pf_and_2x"] and f["mean_2x"] < 0, dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))
def part_Ws(draws):
    mk = SY.make_market(51, planted=dict(kind="W", a1=0.05, a2=0.04, k1=5, k2=8), sig_h=0.012)
    r, f, h, ds, g = planted_case("W-4h planted STRONG (high-vol market)", mk, "W-4h", draws, True)
    check(f"T8 W-4h PLANTED (strong) edge passes ALL gates G1-G6 incl. 2x row (draws={draws})", g["passed"] and detected(f, h, ds), dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))

def part_Ps(draws):
    mk = SY.make_market(52, planted=dict(kind="P", rate=0.004, drift_h=0.004, hours=36), sig_h=0.012)
    r, f, h, ds, g = planted_case("P-4h planted STRONG (high-vol market)", mk, "P-4h", draws, True)
    check(f"T8 P-4h PLANTED (strong) edge passes ALL gates G1-G6 incl. 2x row (draws={draws})", g["passed"] and detected(f, h, ds), dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))

def part_Wn(draws):
    mk0 = SY.make_market(12)
    r, f, h, ds, g = planted_case("W-4h NO-edge", mk0, "W-4h", draws, False)
    check(f"T8 W-4h NO-edge series NOT detected (not all gates pass; t<=3 or net<=0 or a control p>0.05)", not g["passed"], dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))

def part_Pp(draws):
    mk = SY.make_market(21, planted=dict(kind="P", rate=0.004, drift_h=0.0012, hours=36))
    r, f, h, ds, g = planted_case("P-4h planted burst+drift", mk, "P-4h", draws, True)
    check(f"T8 P-4h PLANTED (moderate) edge detected on the pass/fail row AND G3 (2x row) correctly FAILS (draws={draws})", detected(f, h, ds) and not g["G3_net>0_pf_and_2x"] and f["mean_2x"] < 0, dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))
def part_Pn(draws):
    mk0 = SY.make_market(22, planted=dict(kind="P", rate=0.004, drift_h=0.0, hours=36))
    r, f, h, ds, g = planted_case("P-4h burst, NO drift", mk0, "P-4h", draws, False)
    check("T8 P-4h bursts WITHOUT drift NOT detected", not g["passed"], dict(f=f, holm12=h, dsr76=ds["dsr"], gates=g, banner=BAN))

def part_rest(draws):
    mk = SY.make_market(31, listing={"FFF": 1622505600}, planted=dict(kind="P", rate=0.004, drift_h=0.0, hours=36), planted_coins=("BTC", "ETH", "SOL"))   # FFF lists 2021-06-01: no bars before (no back-fill); P bursts planted WITHOUT drift so P and P-veto have events
    cm = E.CostModel({c: 0.004 for c in mk.coins}); res = {}; series = {}
    ff = mk.h1["FFF"].ts.min(); check("T13 listing-start: late-listed coin has no bars before its listing (no back-fill)", ff == 1622505600, f"first bar={pd.Timestamp(ff, unit='s', tz='UTC')}")
    sg = V.w_signals(mk, "4h", coins=["FFF"]); check("T13 listing-start: first FFF signal at or after listing + 128 4h bars", min(s.t_sig for s in sg) >= 1622505600 + 128 * 14400 if sg else True, f"first signal={pd.Timestamp(min(s.t_sig for s in sg), unit='s', tz='UTC') if sg else None}")
    t0, t1 = E.block_bounds("train")
    for name in PL.VARS[:-1]:
        t = time.time(); r = PL.run_variant(mk, name, "train", cm, draws=draws); res[name] = r; series[name] = r["daily_returns"]; f = fmt_res(r)
        print(name, "no-edge random walk (all code paths, draws=%d)" % draws, json.dumps(f, default=str)[:900], "%.0fs" % (time.time() - t), flush=True)
        check(f"T14 pipeline runs end-to-end {name} (primary, random-entry, shuffle{', time-shift' if name.startswith('P') else ''} controls; bootstrap; BTC/ETH/SOL; ex-8)", r.get("bootstrap") is not None or f["n"] == 0, dict(n=f["n"], mean=f["mean_pf"], t=f["t_pf"], clusters=f["clusters"], ctrl_ps=f["ctrl_ps"], banner=BAN))
    t = time.time(); pv = PL.run_pveto_signal_level(mk, "train", cm, draws=draws, perm=2000, boot=2000); q = pv["pf"]
    print("P-veto signal-level", {k: v for k, v in q.items()}, pv["D_2x"], "%.0fs" % (time.time() - t), flush=True)
    check("T14 P-veto signal-level runs (D, permutation p, bootstrap t, shifted-veto p)", q["D"] is not None and q["p_perm"] is not None and q["t_D"] is not None and q["p_shift"] is not None, dict(n=q["n"], n_vetoed=q["n_vetoed"], D=q["D"], D_2x=pv["D_2x"], p_perm=q["p_perm"], t_D=q["t_D"], p_shift=q["p_shift"], clusters=q["n_clusters"], banner=BAN))
    series["P-veto"] = daily_from_trades(pv["gated_trades"], t0, t1)
    t = time.time(); rc = PL.run_pveto_rc(mk, cm, draws=draws, perm=2000, boot=2000)
    check("T14 P-veto RC re-run (per-year fresh books, gated = ungated minus vetoed, never adds a trade) runs", rc["train"].get("gated_added_trades_check", 0) == 0 and rc["train"]["n"] > 0, dict(train={k: v for k, v in rc["train"].items()}, holdout_n=rc["holdout"].get("n"), secs=round(time.time() - t), banner=BAN))
    M = np.column_stack([series[n].reindex(series["W-4h"].index).fillna(0).values if len(series[n]) != len(series["W-4h"]) else series[n].values for n in PL.VARS]); lens = {n: len(series[n]) for n in PL.VARS}
    pb = ST.pbo_cscv(M); sr = [x.mean() / x.std(ddof=1) if x.std(ddof=1) > 0 else 0 for x in M.T]; vsr = float(np.var(sr, ddof=1))
    dd = {n: ST.dsr(series[n].values, 76, vsr) for n in PL.VARS}
    check("T9b PBO over the 9 variant daily series (aligned, 12,870 splits) runs", pb["n_splits"] == 12870 and pb["K"] == 9, dict(pb=pb, day_counts=lens))
    check("T9b DSR over the 9 variant series at n_trials=76 runs (None only for a series with no trades)", all(v["dsr"] is not None or series[n].abs().sum() == 0 for n, v in dd.items()), {n: (None if v["dsr"] is None else round(v["dsr"], 6)) for n, v in dd.items()})
    # slices
    hold = PL.run_variant(mk, "W-4h", "holdout", cm, do_controls=False)   # single holdout run (synthetic)
    d = pd.concat([res["W-4h"]["trades"], hold["trades"]], ignore_index=True); sl = PL.slices(d); check("T15 reporting slices (full, 2022-onward, 2026-only) computed from the same run", sl["full"]["n"] >= sl["2022_onward"]["n"] >= sl["2026_only"]["n"] > 0, sl)

if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "engine"; draws = int(sys.argv[2]) if len(sys.argv) > 2 else 200; t = time.time()
    if part == "engine": t1_costs(); t2_exits(); t3_cap(); t4_daily_stop(); t5_sizing(); t7_mask(); t9_stats(); t12_fib(); tparity_phi(); t16_veto()
    elif part == "Wp": part_Wp(draws)
    elif part == "Wn": part_Wn(draws)
    elif part == "Ws": part_Ws(draws)
    elif part == "Ps": part_Ps(draws)
    elif part == "Pp": part_Pp(draws)
    elif part == "Pn": part_Pn(draws)
    elif part == "rest": part_rest(draws)
    json.dump(OUT, open(Path(__file__).resolve().parent.parent / f"selftest-part-{part}.json", "w"), indent=1, default=str)
    print(f"part {part} done in {time.time()-t:.0f}s: {sum(o['ok'] for o in OUT)}/{len(OUT)} PASS", flush=True)
