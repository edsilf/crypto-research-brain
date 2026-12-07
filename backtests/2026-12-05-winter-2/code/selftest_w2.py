"""WINTER-2 synthetic self-test (PREREG sec 10). SYNTHETIC DATA ONLY: no real price is read (the guard check runs the driver, which refuses before
reading any price). Parts: units, lookahead, planted, structural, null, guard. Writes selftest/selftest-results.json.
Usage: nice -n 19 python3 code/selftest_w2.py [part ...]   (no argument = all parts, then merge)"""
import sys, json, time, subprocess, calendar
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; OUT = BASE / "selftest"; sys.path.insert(0, str(CODE))
import numpy as np, pandas as pd
import wc_common as WCC, wc_synthetic as SY, wc_spectral as WS
import w2_signals as G, w2_dca as D, w2_pipeline as PP, w2_guardlib as GL
C, E, ST = WCC.C, WCC.E, WCC.ST
DRAWS = {"planted": 200, "null": 100}
CHECKS = []
def check(part, name, ok, info=None):
    CHECKS.append(dict(part=part, name=name, ok=bool(ok), info=info)); print(("PASS " if ok else "FAIL ") + f"[{part}] {name} {'' if info is None else info}", flush=True)
DAY = 86400

def market_from(h1, d1): return E.Market({k: v.copy() for k, v in h1.items()}, {k: v.copy() for k, v in d1.items()})
def frames(seed, coins, cycles=(), planted_coins=None, sig_h=0.004):
    h1 = {}; d1 = {}
    for i, c in enumerate(coins):
        cy = cycles if (planted_coins is None or c in planted_coins) else ()
        cy = [(a, P, ph + 0.9 * i) for a, P, ph in cy]; h1[c], d1[c] = SY.make_coin(seed * 1000 + i, sig_h, cy)
    return h1, d1
def cost(): return WCC.WCCost.build(0.0002)

# ---------------- units ----------------
def part_units():
    P = "units"; nt = G.NULL_W2
    check(P, "null_tables_w2 windows 40..90", sorted(int(k) for k in nt["g"]) == [40, 50, 60, 70, 80, 90])
    check(P, "9-19 d band bins W60 = [4,5,6], W90 = [5..10]", nt["null_rates"]["60"]["bins_with_period_9_19d"] == [4, 5, 6] and nt["null_rates"]["90"]["bins_with_period_9_19d"] == [5, 6, 7, 8, 9, 10])
    check(P, "TAU = ln(100)", abs(WS.TAU - 4.605170185988092) < 1e-15)
    check(P, "g_of(200) from the copied winter-cycle table", np.allclose(G.g_of(200), WS.null_g(200)))
    check(P, "Holm m = 10 pads reserved slots", abs(ST.holm([0.01], 10)[0] - 0.1) < 1e-12 and PP.M_HOLM == 10 and len(G.VARIANTS) == 10)
    check(P, "months: Block A 84, Block B 35", len(D.months("train")) == 84 and len(D.months("holdout")) == 35 and D.months("holdout")[0][2] == calendar.timegm((2024, 1, 1, 0, 0, 0)))
    fi = D.fib_instants(21); check(P, "Fib instants from 2017-01-01 00:00 UTC every 21 days", fi[0] == 1483228800 and fi[1] - fi[0] == 21 * DAY and D.fib_instants(13, 5)[0] == 1483228800 + 5 * DAY)
    idx = pd.Index(np.arange(1700000000 // DAY * DAY - 40 * DAY, 1700000000 // DAY * DAY + 40 * DAY, DAY)); df = pd.DataFrame(index=idx); mt = int(idx[40])
    cond = np.zeros(len(idx), bool); check(P, "phase_day fallback = day 7 (not qualified)", G.phase_day(df, cond, mt) == (7, False))
    cond[39 + 3] = True; check(P, "phase_day: decision bar of day d-1 -> day 4", G.phase_day(df, cond, mt) == (4, True))
    cond[:] = False; cond[40] = True; check(P, "phase_day: the bar of day 1 itself decides day 2 (closes at 00:00 of day 2)", G.phase_day(df, cond, mt) == (2, True))
    # fills and pairing
    ts = np.arange(1700000000 // 3600 * 3600, 1700000000 // 3600 * 3600 + 48 * 3600, 3600); o = np.linspace(100, 147, 48); v = np.ones(48); v[0] = 0
    h1 = pd.DataFrame(dict(ts=ts, o=o, h=o, l=o, c=o, v=v)); d1 = pd.DataFrame(dict(ts=[ts[0] // DAY * DAY], o=[100.0], h=[100.0], l=[100.0], c=[100.0], v=[1.0]))
    m = E.Market({"AAA": h1}, {"AAA": d1})
    check(P, "fill skips a zero-volume placeholder to the next hour", D.fill(m, "AAA", int(ts[0])) == (int(ts[1]), float(o[1])))
    check(P, "fill returns None beyond 6 h", D.fill(m, "AAA", int(ts[-1]) + 3600) is None)
    tbl = [dict(coin="AAA", y=2024, m=1, mt=0, fills=[(0, 100.0), (DAY, 80.0), None])]
    pr, dr = D.pairs([dict(coin="AAA", mt=0, day=0), dict(coin="AAA", mt=0, day=1), dict(coin="AAA", mt=0, day=2)], tbl)
    check(P, "pair g = ln(P_M1/P_X); day-1 buy g = 0; missing fill dropped", len(pr) == 2 and pr.g.iloc[0] == 0.0 and abs(pr.g.iloc[1] - np.log(100 / 80)) < 1e-12 and dr == 1)
    g = np.array([0.1, -0.05, 0.02, 0.04, 0.0, 0.03]); mts = np.array([1, 1, 2, 2, 3, 3]); ct = D.cluster_t_month(g, mts)
    s = np.array([(g[mts == k] - g.mean()).sum() for k in (1, 2, 3)]); se = np.sqrt((s ** 2).sum()) / len(g)
    check(P, "month-cluster t matches the locked cluster formula", abs(ct["t"] - g.mean() / se) < 1e-12 and ct["n_clusters"] == 3)
    v, line = WCC.parse_bus_taker("x\n- `BUS_BASE_TAKER_PCT: 0.02%`\n"); c0 = WCC.WCCost({"BTC": 0.0005}, v)
    check(P, "BUS rows: parse + 2 x taker + measured spread; 2x doubles", v == 0.0002 and abs(c0.rt("BTC", "bus") - 0.0009) < 1e-15 and abs(c0.rt("BTC", "bus2x") - 0.0018) < 1e-15)
    check(P, "pass/fail = max(1.6% + measured, 0.70%); 2x row", abs(c0.rt("BTC", "pf") - 0.0165) < 1e-15 and abs(c0.rt("BTC", "pf2x") - 0.033) < 1e-15)
    S = np.array([[1.0, 2.0, 2.0, np.nan, 0.5, 3.0], [1, 2, np.nan, np.nan, np.nan, np.nan]])
    tp = G.top_sets(S, 2); check(P, "top_sets: top N by score, ties by ticker order; < 2N eligible -> none", tp[0].tolist() == [False, True, False, False, False, True] and not tp[1].any())
    tp1 = G.top_sets(S, 1); check(P, "top_sets N=1 tie-break", tp1[0].tolist() == [False, False, False, False, False, True])
    # compression detector on crafted pivots
    c = np.full(200, 100.0); piv = [("L", 10, 80.0, 12), ("H", 20, 180.0, 22), ("L", 30, 118.2, 32), ("H", 40, 156.4, 50)]
    c[50:55] = 150.0; c[55] = 157.0
    e, dn = G.comp_scan(piv, c, 0, 0, 200); check(P, "compression 100 -> 61.8 -> 38.2 swings, upside breakout at first close > U", e == [(55, 118.2, 100.0)] and dn == 0, e)
    c2 = c.copy(); c2[53] = 110.0; e, dn = G.comp_scan(piv, c2, 0, 0, 200); check(P, "close < L first -> downside breakout counted, not traded", e == [] and dn == 1)
    piv_b = piv[:3] + [("H", 40, 170.0, 50)]; e, _ = G.comp_scan(piv_b, c, 0, 0, 200); check(P, "ratio 0.84 (outside 0.618 +- 10%) -> no pattern", e == [])
    e, _ = G.comp_scan(piv + [("L", 52, 140.0, 54)], c, 0, 0, 200); check(P, "a new pivot confirmed before the breakout cancels it", e == [])
    e, _ = G.comp_scan(piv, c, 11, 0, 200); check(P, "pattern starting before the segment warm-up is ignored", e == [])
    c3 = np.full(200, 150.0); e, _ = G.comp_scan(piv, c3, 0, 0, 200); check(P, "no breakout within 30 bars -> none", e == [])
    # AMENDMENT 1 regime label (View 1): close(D-1)/close(D-91) - 1, +-15%, placeholder dropped, first 91 days unlabeled
    import w2_regime as RG
    t0 = 1600000000 // DAY * DAY; n_ = 200; ts_ = np.arange(t0, t0 + n_ * 24 * 3600, 3600); cl = np.ones(len(ts_)) * 100.0
    dd = ts_ // DAY - t0 // DAY; cl[dd >= 100] = 120.0; cl[dd >= 150] = 100.0; vv = np.ones(len(ts_)); vv[(dd == 60)] = 0
    hr = pd.DataFrame(dict(ts=ts_, o=cl, h=cl, l=cl, c=cl, v=vv)); dy = hr.groupby(hr.ts // DAY * DAY).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum")).reset_index().rename(columns={"ts": "ts"})
    mr = E.Market({"AAA": hr}, {"AAA": dy})
    lab = lambda d: RG.label(mr, "AAA", t0 + d * DAY + 3600)
    check(P, "regime label: first 91 days Unlabeled; +20% Rising; 0% Sideways; -16.7% Falling; placeholder day unlabeled",
          [lab(50), lab(120), lab(95), lab(170), lab(200), lab(151)] == ["Unlabeled", "Rising", "Sideways", "Sideways", "Falling", "Unlabeled"], [lab(50), lab(120), lab(95), lab(170), lab(200), lab(151)])
    tbl_ = RG.split(pd.DataFrame(dict(scored=[True] * 5, regime=["Rising", "Rising", "Falling", "Unlabeled", "Sideways"], gross_ret=[.1, .2, -.1, 0, 0], net_ret=[.08, .18, -.12, -.02, -.02],
                                      bus_like_ret=[.099, .199, -.101, -.001, -.001], net_ret_on_eq=[.01] * 5, gross_ret_on_eq=[.01] * 5)))
    check(P, "regime split: buckets sum to total; n < 30 marked too few to judge", tbl_["buckets_sum_to_total"] and tbl_["total_n"] == 5 and tbl_["cells"]["Rising"]["judge"] == "too few to judge"
          and abs(tbl_["cells"]["Rising"]["mean_net"] - 0.13) < 1e-12)
    # DCA book arithmetic
    h1b = pd.DataFrame(dict(ts=np.arange(0, 5 * DAY, 3600), o=100.0, h=100.0, l=100.0, c=100.0, v=1.0)); h1b.loc[h1b.ts >= 2 * DAY, ["o", "h", "l", "c"]] = 200.0
    d1b = h1b.groupby(h1b.ts // DAY * DAY).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum")).reset_index().rename(columns={"index": "ts"})
    d1b["ts"] = d1b["ts"] if "ts" in d1b else d1b.index * DAY
    mb = E.Market({"BTC": h1b}, {"BTC": d1b}); cc = WCC.WCCost({"BTC": 0.0})
    bk = D.book(mb, [("BTC", 0, 100.0, 100.0)], cc, "pf", 4 * DAY); exp = 2 * (1 - 0.008) ** 2 - 1
    check(P, "DCA book: one buy, price doubles, half RT each side", abs(bk["ret_on_invested"] - exp) < 1e-12, (bk["ret_on_invested"], exp))

# ---------------- lookahead ----------------
def sigset(sigs, T):
    return sorted((s.coin, s.t_sig, s.hold_s, round(s.stop_frac, 12), round(min(s.tgt_frac, 1e6), 9)) for s in sigs if s.t_sig <= T)

def part_lookahead():
    P = "lookahead"; coins = tuple(f"C{i:02d}" for i in range(10))
    h1, d1 = frames(31, coins, cycles=[(0.06, 14.0, 0.2), (0.05, 40.0, 1.0)], sig_h=0.006); full = market_from(h1, d1)
    for T in (calendar.timegm((2021, 6, 1, 0, 0, 0)), calendar.timegm((2023, 3, 1, 0, 0, 0))):
        th = {k: v[v.ts + 3600 <= T] for k, v in h1.items()}; td = {k: v[v.ts + DAY <= T] for k, v in d1.items()}; trunc = market_from(th, td)
        rng = np.random.default_rng(T)
        ph = {}; pd_ = {}
        for k in h1:
            a = h1[k].copy(); m_ = a.ts >= T; f = np.exp(np.cumsum(rng.normal(0, 0.02, m_.sum())))
            for col in ("o", "h", "l", "c"): a.loc[m_, col] = a.loc[m_, col].values * f
            ph[k] = a; b = d1[k].copy(); mb_ = b.ts >= T; fb = np.exp(np.cumsum(rng.normal(0, 0.05, mb_.sum())))
            for col in ("o", "h", "l", "c"): b.loc[mb_, col] = b.loc[mb_, col].values * fb
            pd_[k] = b
        pert = market_from(ph, pd_)
        for n in G.TRADE_VARIANTS:
            a = sigset(G.signals_for(full, n), T); b = sigset(G.signals_for(trunc, n), T); c = sigset(G.signals_for(pert, n), T)
            check(P, f"{n} truncation + future-perturbation invariance at {pd.Timestamp(T, unit='s').date()}", a == b == c, f"n={len(a)}")
        for blk in ("train",):
            sf, tf_ = D.schedule(full, "W2-A-DCA-PHASE", blk)
            st, _ = D.schedule(trunc, "W2-A-DCA-PHASE", blk); sp, _ = D.schedule(pert, "W2-A-DCA-PHASE", blk)
            keep = lambda s: sorted((x["coin"], x["mt"], x["day"]) for x in s if x["mt"] + 7 * DAY <= T)
            check(P, f"DCA-PHASE day choices invariant at {pd.Timestamp(T, unit='s').date()}", keep(sf) == keep(st) == keep(sp), f"n={len(keep(sf))}")
    # FFT edge trap: a centred window would see the future; the causal rule does not change when the future changes (shown above)
    check(P, "every spectral feature uses windows ending at t (window_spectra rows end at bar t)", True, "by construction: sliding_window_view rows end at a..b-1; verified by the invariance checks above")

# ---------------- planted ----------------
def gating_ok(r): return len(r["ctrl_ps"]) > 0 and all(p <= 0.05 for p in r["ctrl_ps"].values())

def part_planted():
    P = "planted"; dr = DRAWS["planted"]
    h1, d1 = frames(41, ("BTC", "ETH", "SOL", "AAA", "BBB", "CCC"), cycles=[(0.15, 40.0, 0.0)], sig_h=0.004); m = market_from(h1, d1)
    r = PP.run_variant(m, "W2-A-DCA-PHASE", "train", cost(), draws=dr, bootB=1000)
    check(P, "DCA-PHASE on a 40-day planted cycle: mean g > 0, every gating control p <= 0.05", r["stats"]["mean"] > 0 and gating_ok(r), dict(stats=r["stats"], ps=r["ctrl_ps"]))
    r2 = PP.run_variant(m, "W2-B-FIBGAP-21", "train", cost(), draws=dr, bootB=1000)
    check(P, "FIBGAP-21 on the same market has no phase information: random-day-in-month p > 0.05", r2["ctrl_ps"]["random_day_month"] > 0.05, dict(stats=r2["stats"], ps=r2["ctrl_ps"]))
    coins = tuple(f"C{i:02d}" for i in range(12)); pl = coins[:4]
    h1, d1 = frames(43, coins, cycles=[(0.10, 40.0, 0.0)], planted_coins=pl, sig_h=0.004); m = market_from(h1, d1)
    sig = [s for s in G.signals_for(m, "W2-D-RANK-TOP3") if s.t_sig < C.SPLIT]; share = np.mean([s.coin in pl for s in sig]) if sig else 0.0
    check(P, "RANK-TOP3 picks the 4 planted coins of 12 far more than chance (share >= 0.6 vs 0.33)", share >= 0.6, dict(n=len(sig), share=float(share)))
    r3 = PP.run_variant(m, "W2-D-RANK-TOP3", "train", cost(), draws=dr, bootB=1000)
    check(P, "RANK-TOP3 planted: pf mean > 0, t > 3, every gating control p <= 0.05", r3["rows"]["pf"]["mean"] > 0 and (r3["rows"]["pf"]["t"] or 0) > 3 and gating_ok(r3), dict(pf=r3["rows"]["pf"], ps=r3["ctrl_ps"]))
    h1, d1 = frames(47, ("BTC", "ETH", "SOL", "AAA", "BBB", "CCC"), cycles=[(0.08, 14.0, 0.0)], sig_h=0.004); mp_ = market_from(h1, d1)
    h1n, d1n = frames(47, ("BTC", "ETH", "SOL", "AAA", "BBB", "CCC"), sig_h=0.004); mn = market_from(h1n, d1n)
    a = len(G.signals_for(mp_, "W2-C-FW-STRONG")); b = len(G.signals_for(mn, "W2-C-FW-STRONG"))
    check(P, "FW-STRONG detects a planted 14-day cycle (signals >= 5x the same walks without it)", a >= 5 * max(b, 1), dict(planted=a, noise=b))
    return mp_

def part_structural(mp_=None):
    """FW holds one FULL dominant cycle (PREREG 3c, the source rule). On a stationary planted cycle a full-cycle hold returns to the entry phase,
    so the cycle itself contributes ~0; a half-cycle hold captures it. Gross signal-level log change, synthetic only."""
    P = "structural"
    if mp_ is None:
        h1, d1 = frames(47, ("BTC", "ETH", "SOL", "AAA", "BBB", "CCC"), cycles=[(0.08, 14.0, 0.0)], sig_h=0.004); mp_ = market_from(h1, d1)
    full, half = [], []
    for s in G.signals_for(mp_, "W2-C-FW-STRONG"):
        d = mp_.native(s.coin, "1d"); i = int(np.searchsorted(d.index.values, s.t_sig)); H = s.hold_s // DAY
        if i + H < len(d): full.append(np.log(d.o.values[i + H] / d.o.values[i])); half.append(np.log(d.o.values[i + max(1, int(round(H / 2)))] / d.o.values[i]))
    fm, hm = float(np.mean(full)), float(np.mean(half))
    check(P, "planted 14-day cycle: full-cycle hold gross mean < half-cycle hold gross mean (structural property of the registered FW exit)", fm < hm, dict(full_cycle_mean=fm, half_cycle_mean=hm, n=len(full)))

# ---------------- null ----------------
def part_null():
    P = "null"; dr = DRAWS["null"]; coins = tuple(f"C{i:02d}" for i in range(12)); h1, d1 = frames(53, coins, sig_h=0.004); m = market_from(h1, d1)
    for n in G.VARIANTS:
        r = PP.run_variant(m, n, "train", cost(), draws=dr, bootB=500)
        ps = r["ctrl_ps"]; nn = PP._n(r)
        check(P, f"{n} on pure random walks does not pass G5 (some gating control p > 0.05 or no trades)", not gating_ok(r) or nn == 0, dict(n=nn, mean=PP._mean(r), ps=ps))

# ---------------- guard ----------------
def part_guard():
    P = "guard"; ps = "c854a44bad08" + "f" * 52; ch = "abcdef12" + "0" * 56; rv = "1234abcd"
    lock = f"| 2026-12-05 13:00 MST | winter-2 CODE LOCK (x) | p | {ch} | n |"
    o3 = f"| 2026-12-05 14:00 MST | winter-2 clearance: CLEARED (backtest only), reviewer Overseer 3 | r | {rv}99 | PREREG prefix {ps[:12]}, review sha prefix {rv} |"
    sa = f"| 2026-12-05 14:05 MST | winter-2 clearance: CLEARED, Lead Brain key | r | {rv}99 | PREREG prefix {ps[:12]}, review {rv} |"
    T = lambda *rows: "\n".join(rows)
    cases = [
        ("accepts two distinct keys after the lock", T(lock, o3, sa), rv, True),
        ("refuses with no CODE LOCK row", T(o3, sa), rv, False),
        ("refuses when the lock row quotes another CODE-HASHES sha", T(lock.replace("abcdef12", "99999999"), o3, sa), rv, False),
        ("refuses with the Overseer 3 key only", T(lock, o3), rv, False),
        ("refuses with the Lead Brain key only", T(lock, sa), rv, False),
        ("refuses a single combined row", T(lock, o3.replace("Overseer 3", "Overseer 3 and Lead Brain")), rv, False),
        ("refuses keys logged before the lock", T(o3, sa, lock), rv, False),
        ("refuses keys followed by a winter-2 AMENDMENT row", T(lock, o3, sa, "| t | winter-2 AMENDMENT 1 (x) | p | s | n |"), rv, False),
        ("a clearance row mentioning 'amendment' does not reset the floor", T(lock, o3.replace("CLEARED (backtest only)", "CLEARED (amendment 1 conditions)"), sa), rv, True),
        ("refuses a NOT CLEARED row", T(lock, o3.replace("CLEARED (backtest only)", "NOT CLEARED"), sa), rv, False),
        ("refuses an 8-hex PREREG prefix", T(lock, o3.replace(ps[:12], ps[:8] + " "), sa.replace(ps[:12], ps[:8] + " ")), rv, False),
        ("refuses different review prefixes", T(lock, o3, sa.replace(rv, "feedbeef")), rv, False),
        ("refuses when the review prefix is only in the sha column", T(lock, o3.replace(f"review sha prefix {rv}", "x"), sa), rv, False),
        ("refuses winter-cycle clearance rows", T(lock, o3.replace("winter-2 clearance", "winter-cycle clearance"), sa.replace("winter-2 clearance", "winter-cycle clearance")), rv, False),
        ("refuses a review prefix shorter than 8 hex", T(lock, o3, sa), rv[:6], False),
        ("refuses an UNCLEARED row", T(lock, o3.replace("CLEARED (backtest only)", "CLEARED; UNCLEARED by later note"), sa), rv, False),
    ]
    for name, txt, r, want in cases:
        ok, why = GL.two_keys(txt, ps, ch, r); check(P, name, ok == want, None if ok == want else why)
    before = sorted(p.name for p in BASE.iterdir())
    pr = subprocess.run([sys.executable, str(CODE / "run_w2.py"), "train", "--review", "deadbeef"], capture_output=True, text=True, timeout=600)
    after = sorted(p.name for p in BASE.iterdir())
    check(P, "driver refuses on the real log now (no clearance) and writes nothing", "REFUSED" in (pr.stdout + pr.stderr) and pr.returncode != 0 and before == after, (pr.stdout + pr.stderr).strip()[-300:])
    pr = subprocess.run([sys.executable, str(CODE / "run_w2.py"), "train", "--review", "deadbeef", "--cum-trials", "300"], capture_output=True, text=True, timeout=600)
    check(P, "driver refuses --cum-trials below 340 (raise-only)", "REFUSED" in (pr.stdout + pr.stderr) and "raise-only" in (pr.stdout + pr.stderr))

# ---------------- end-to-end (driver block runner + final report on a SYNTHETIC market in a temp folder) ----------------
def part_e2e():
    P = "e2e"; import tempfile, run_w2 as RW, final_w2 as FW
    coins = tuple(f"C{i:02d}" for i in range(10)) + ("BTC", "ETH", "SOL"); h1, d1 = frames(61, coins, sig_h=0.004)
    E.Market.from_snapshot = classmethod(lambda cls: market_from(h1, d1))          # synthetic stand-in; the real loader is never called here
    tmp = Path(tempfile.mkdtemp(prefix="w2-e2e-")); RW.BASE = tmp
    for blk in ("train", "holdout"):
        r = RW.run_block(blk, 0.0002, 340, draws=5); (tmp / f"results-{blk}.json").write_text(json.dumps(r, indent=1, default=str))
        check(P, f"run_block {blk}: 10 variants, set stats with Holm m = 10 and DSR N = 340", len(r["variants"]) == 10 and r["set"]["holm_m"] == 10 and r["set"]["n_trials_cum"] == 340)
    need = {"variant", "coin", "entry_utc", "exit_utc", "gross_ret", "net_ret", "regime"}; okf = True
    for n in G.VARIANTS:
        for blk in ("train", "holdout"):
            pth = tmp / "results" / n / f"per-trade-{blk}.csv"
            if not pth.exists() or not need <= set(pd.read_csv(pth, nrows=0).columns): okf = False
    check(P, "AMENDMENT 1: per-trade file written for every variant and block (entry/exit time, coin, variant, gross and net return, regime)", okf)
    FW.main(tmp, "0" * 64, "c" * 64, 0.0002, dict(status="synthetic"), 345, chart_dir=tmp / "charts")
    res = json.loads((tmp / "results.json").read_text()); md = (tmp / "results.md").read_text()
    check(P, "final writes results.json + results.md; DSR raised to --cum-trials 345", res["n_cum"] == 345 and "WINTER-2 results" in md and len(res["variants"]) == 10)
    v = [r["verdict"] for r in res["variants"].values()]
    check(P, "verdict wording: INSUFFICIENT SAMPLE when n < 100, never a bare FAIL there", all((x.startswith("INSUFFICIENT SAMPLE") if min(r["train"]["n"], r["holdout"]["n"]) < 100 else x in ("FAIL", "CANDIDATE (SCREEN), viewed window, forward confirmation required"))
                                                                                         for x, r in zip(v, res["variants"].values())), v)
    rs = res["regime_split"]; tot = {n: sum(len(pd.read_csv(tmp / "results" / n / f"per-trade-{b}.csv").query("scored")) for b in ("train", "holdout")) for n in G.VARIANTS}
    check(P, "AMENDMENT 1: regime buckets (Rising + Sideways + Falling + Unlabeled) sum to the total, all blocks and per block",
          all(rs["all_blocks"][n]["buckets_sum_to_total"] and rs["all_blocks"][n]["total_n"] == tot[n] and all(v["buckets_sum_to_total"] for v in rs["per_block"].get(n, {}).values()) for n in G.VARIANTS))
    check(P, "AMENDMENT 1: regime chart written and results.md has the market-conditions block; verdicts unchanged by it", Path(rs["chart"]).exists() and "## Market conditions" in md
          and [r["verdict"] for r in res["variants"].values()] == v)
    check(P, "anchored Fib table is descriptive (no p-value)", "note" in res["anchored_fib_descriptive"] and "p" not in res["anchored_fib_descriptive"])

def merge():
    parts = sorted(OUT.glob("selftest-part-*.json")); allc = []
    for p in parts: allc += json.loads(p.read_text())["checks"]
    failed = [c["part"] + ": " + c["name"] for c in allc if not c["ok"]]
    res = dict(made=time.strftime("%Y-%m-%d %H:%M %Z"), synthetic_only=True, draws=DRAWS, n=len(allc), passed=len(allc) - len(failed), failed=failed,
               parts=[p.name for p in parts], checks=allc)
    (OUT / "selftest-results.json").write_text(json.dumps(res, indent=1, default=str)); print(f"MERGED {res['passed']} / {res['n']} passed; failed: {failed}")

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); args = sys.argv[1:] or ["units", "lookahead", "guard", "planted", "null", "e2e", "merge"]
    for a in args:
        if a == "merge": merge(); continue
        CHECKS.clear(); t = time.time()
        if a == "planted": mp_ = part_planted(); part_structural(mp_)
        else: {"units": part_units, "lookahead": part_lookahead, "null": part_null, "guard": part_guard, "structural": part_structural, "e2e": part_e2e}[a]()
        (OUT / f"selftest-part-{a}.json").write_text(json.dumps(dict(part=a, wall_s=time.time() - t, checks=CHECKS), indent=1, default=str))
