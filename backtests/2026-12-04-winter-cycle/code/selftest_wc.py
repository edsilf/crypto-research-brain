"""WINTER-CYCLE synthetic self-test (PREREG sec 10). SYNTHETIC DATA ONLY: no real price is read (the guard tests use temporary fake logs).
Usage: nice -n 19 python selftest_wc.py <part>   parts: units lookahead cheat planted null nonphi surrogate fpr cx guard   ->  ../selftest/selftest-part-<part>.json
       python selftest_wc.py merge  ->  ../selftest/selftest-results.json"""
import sys, json, time, math, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; OUT = CODE.parent / "selftest"; sys.path.insert(0, str(CODE))
import wc_common as W
import numpy as np, pandas as pd
import wc_spectral as WS, wc_signals as G, wc_pipeline as PP, wc_synthetic as SY, phi_signals as X
C, E, ST = W.C, W.E, W.ST
CHK = []
def check(name, ok, **info):
    CHK.append(dict(check=name, passed=bool(ok), **{k: (v if isinstance(v, (int, float, str, bool, type(None), list, dict)) else str(v)) for k, v in info.items()}))
    print(("PASS " if ok else "FAIL ") + name, info if info else "", flush=True)
COST = W.WCCost.build(0.006)        # a SYNTHETIC test value for the BUS rows (not a fee claim)
PLANT_PHI = [(0.10, 40.0, 0.3), (0.07, 25.0, 1.1)]     # W = 200: bins k = 5 and 8, ratio 1.6 (phi within 3%)
PLANT_NON = [(0.10, 40.0, 0.3), (0.07, 200.0 / 7, 1.1)]  # bins 5 and 7, ratio 1.4 (not phi)

def sigkey(sigs, tmax=None): return sorted((s.coin, s.t_sig, s.hold_s) for s in sigs if tmax is None or s.t_sig <= tmax)

def part_units():
    # threshold and null tables
    nt = json.loads(WS.NULL_PATH.read_text())
    for Wn, r in nt["null_rates"].items(): check(f"null per-bin exceedance of TAU near 1% (W={Wn})", 0.005 <= r["bin_exceed_k_ge_2"] <= 0.015, rate=r["bin_exceed_k_ge_2"])
    check("TAU frozen = ln(100)", abs(WS.TAU - 4.605170185988092) < 1e-12, tau=WS.TAU)
    # pure sinusoid recovery
    Wn = 200; n = np.arange(3000); rng = np.random.default_rng(1)
    y = np.cumsum(rng.normal(0, 0.002, len(n))) + 0.10 * np.cos(2 * np.pi * n / 40.0 + 0.3)
    sp = WS.window_spectra(y, Wn); ks = WS.peaks(sp, True)
    check("planted 40-bar cycle is the dominant strong bin (k=5) on W=200", (ks[Wn:, 0] == 5).mean() > 0.95, share=float((ks[Wn:, 0] == 5).mean()))
    A, th = WS.amp_phase(sp, ks); sl = WS.edge_slope(A, th, ks, Wn); true = np.sign(np.cos(2 * np.pi * (n + 1) / 40 + 0.3) - np.cos(2 * np.pi * n / 40 + 0.3))
    v = sp["valid"] & (ks[:, 0] == 5)
    check("rebuilt-wave edge slope sign = true cycle slope sign (>90%)", (np.sign(sl[v]) == true[v]).mean() > 0.9, agree=float((np.sign(sl[v]) == true[v]).mean()))
    check("hold_bars half of P=40 -> 20, full -> 40", list(WS.hold_bars(np.array([5, 0]), 200, 0.5)) == [20, 0] and list(WS.hold_bars(np.array([5]), 200, 1.0)) == [40])
    kk = np.array([[8, 5, 0], [4, 2, 0], [13, 8, 0], [3, 5, 0]])
    check("phi_pair: (8,5) yes, (4,2) doubling no, (13,8) yes, (3,5)=1.667 no (3.0% out)", list(WS.phi_pair(kk, W.PHI)) == [True, False, True, False])
    check("doublings never match even for a placebo q near 2", not WS.phi_pair(np.array([[4, 2, 0]]), 1.99)[0])
    # costs
    m = COST.meas; c0 = sorted(m)[0]
    check("pf row unchanged vs locked engine CostModel", all(COST.rt(c, "pf") == E.CostModel(m).rt(c, "pf") for c in list(m) + ["APT"]))
    check("bus = 2 x taker + measured Kraken spread RT; bus2x = 2 x bus", abs(COST.rt(c0, "bus") - (0.012 + m[c0])) < 1e-15 and abs(COST.rt(c0, "bus2x") - 2 * (0.012 + m[c0])) < 1e-15)
    nob = W.WCCost.build(None)
    try: nob.rt(c0, "bus"); okb = False
    except ValueError: okb = True
    check("bus row raises (not measured) when no fee file", okb and PP.rows_for(nob) == PP.BASE_ROWS)
    check("parse: explicit BUS_BASE_TAKER_PCT line", W.parse_bus_taker("x\nBUS_BASE_TAKER_PCT: 0.600%\n")[0] == 0.006)
    check("parse: fallback base taker line", W.parse_bus_taker("| Base tier taker fee | 0.6 % |")[0] == 0.006)
    check("parse: ambiguous line -> None", W.parse_bus_taker("Base maker 0.4% / taker 0.6%")[0] is None)
    check("parse: nothing -> None", W.parse_bus_taker("no fees here")[0] is None)
    # Holm
    check("Holm pads to m=13 with p=1 slots", abs(ST.holm([0.001], 13)[0] - 0.013) < 1e-12 and PP.M_HOLM == 13)
    check("zero-trade observed mean -> perm p = 1", ST.perm_p(None, [0.1, 0.2]) == 1.0)
    # engine honours the 5% stop and the time exit
    ts0 = 1500000000 // 3600 * 3600
    bars = {"BTC": [(100, 100.5, 99.5, 100)] * 30 + [(100, 100, 94, 95)] + [(95, 96, 94, 95)] * 30, "ETH": [(100, 100.5, 99.5, 100)] * 80}
    mk = __import__("synthetic").crafted(bars, ts0)
    s1 = E.Sig("BTC", 1, ts0 + 10 * 3600, stop_frac=0.05, tgt_frac=1e6, hold_s=40 * 3600, cooldown_s=3600)
    s2 = E.Sig("ETH", 1, ts0 + 10 * 3600, stop_frac=0.05, tgt_frac=1e6, hold_s=20 * 3600, cooldown_s=3600)
    R = E.run_book(mk, [s1, s2], ts0, ts0 + 80 * 3600, "gross", COST); d = R.trades_df().set_index("coin")
    check("engine: 5% stop exits at 95.0", d.loc["BTC", "reason"] == "stop" and abs(d.loc["BTC", "exit"] - 95.0) < 1e-9, reason=d.loc["BTC", "reason"])
    check("engine: time exit at fill + hold", d.loc["ETH", "reason"] == "time" and d.loc["ETH", "exit_t"] == ts0 + 30 * 3600)

def _trunc_market(m, cut, alt_seed=None):
    h1 = {}; d1 = {}
    for c in m.coins:
        h = m.h1[c]; d = m.d1[c]
        if alt_seed is None:
            h1[c] = h[h.ts < cut].copy(); d1[c] = d[d.ts + 86400 <= cut].copy()
        else:                                        # same past, a DIFFERENT future
            g = np.random.default_rng(alt_seed); hh = h.copy(); fut = hh.ts >= cut
            k = np.exp(np.cumsum(g.normal(0, 0.01, fut.sum())))
            for col in ("o", "h", "l", "c"): hh.loc[fut, col] = hh.loc[fut, col].values * k
            h1[c] = hh; day = (hh.ts // 86400) * 86400; gg = hh.groupby(day)
            d1[c] = pd.DataFrame(dict(ts=gg.ts.first().index.values, o=gg.o.first().values, h=gg.h.max().values, l=gg.l.min().values, c=gg.c.last().values, v=gg.v.sum().values))
    return E.Market(h1, d1)

def part_lookahead():
    m = SY.make_market(11, cycles=PLANT_PHI)
    for cut in (1546300800 + 7 * 3600, 1640995200 + 3 * 86400 + 7 * 3600):       # 2019-01-01 07:00 UTC, 2022-01-04 07:00 UTC (daily-bar aligned)
        mt = _trunc_market(m, cut); mp = _trunc_market(m, cut, alt_seed=5)
        for n in G.VARIANTS:
            full = sigkey(G.signals_for(m, n), cut); tr = sigkey(G.signals_for(mt, n), cut); pe = sigkey(G.signals_for(mp, n), cut)
            check(f"no-lookahead truncation {n} cut {cut}", full == tr, n_full=len(full), n_trunc=len(tr))
            check(f"no-lookahead future-perturbation {n} cut {cut}", full == pe, n_full=len(full), n_pert=len(pe))
    # FFT-edge: features at bar t are identical whether computed in a long series or in a series that ENDS at t
    y = np.log(m.native("BTC", "1d").c.values); sp = WS.window_spectra(y, 200); bad = 0
    for t in (250, 900, 1700, len(y) - 1):
        s2 = WS.window_spectra(y[:t + 1], 200)
        bad += int(not (np.allclose(sp["Pt"][t], s2["Pt"][t]) and np.allclose(sp["X"][t], s2["X"][t])))
    check("FFT-edge: window at t uses only bars <= t (series ending at t gives identical spectrum)", bad == 0, mismatches=bad)

def part_cheat():
    """the FFT-edge trap is real: reading the rebuilt wave INSIDE a window that extends past t (centre of a 200-bar window = 100 future bars)
    'predicts' the next 10 days on pure noise; the causal rule (window ENDS at t) does not. Signal-level gross 10-day forward log return, every
    10th bar (non-overlapping), top-3 peaks without threshold, 'turning up' = rule 9; statistic = t of (signal mean - all-bar mean)."""
    Wn, H, half = 200, 10, 100; res = {}
    for seed in (21, 22, 23):
        m = SY.make_market(seed); fc, fa, allr = [], [], []
        for c in m.coins:
            y = np.log(m.native(c, "1d").c.values); sp = WS.window_spectra(y, Wn); ka = WS.peaks(sp, False); A, th = WS.amp_phase(sp, ka)
            T = len(y); fwd = np.full(T, np.nan); fwd[:-H] = y[H:] - y[:-H]
            r_c = WS.rebuilt(A, th, ka, Wn, np.array([Wn - 1 - half, Wn - half]))       # value/slope at the window centre
            r_e = WS.rebuilt(A, th, ka, Wn, np.array([Wn - 1, Wn]))
            for t in range(Wn + half, T - max(H, half), H):
                if np.isnan(fwd[t]): continue
                allr.append(fwd[t]); te = t + half                                        # centred window ends 100 bars AFTER t
                if sp["valid"][te] and ka[te, 0] > 0 and r_c[te, 1] > r_c[te, 0] and r_c[te, 0] < 0: fc.append(fwd[t])
                if sp["valid"][t] and ka[t, 0] > 0 and r_e[t, 1] > r_e[t, 0] and r_e[t, 0] < 0: fa.append(fwd[t])
        mu = np.mean(allr); tt = lambda x: float((np.mean(x) - mu) / (np.std(x, ddof=1) / np.sqrt(len(x))))
        res[seed] = dict(n_cheat=len(fc), t_cheat=tt(fc), n_causal=len(fa), t_causal=tt(fa))
    check("trap demo: centred (non-causal) FFT window gives a fake edge on pure noise (t > 4 on every seed)", min(v["t_cheat"] for v in res.values()) > 4, res=res)
    check("causal window on pure noise: |t| < 3 on every seed (no fake edge)", max(abs(v["t_causal"]) for v in res.values()) < 3, res=res)

def _ctrl_run(m, name, draws, surrB=0, block="train"):
    t = time.time(); r = PP.run_variant(m, name, block, COST, draws=draws, bootB=2000, surrB=surrB, extras=False)
    return dict(n=r["rows"]["pf"]["n"], mean=r["rows"]["pf"]["mean"], t=r["rows"]["pf"]["t"], ps=r.get("ctrl_ps"), gross=r["rows"]["gross"]["mean"],
                dsurr=r.get("data_surrogate_diagnostic"), wall=time.time() - t)

def part_planted():
    m = SY.make_market(31, cycles=PLANT_PHI)
    for n in ("WC-1d-200-PHI-HALF", "WC-1d-200-STRONG-HALF"):
        r = _ctrl_run(m, n, 200)
        check(f"planted phi cycle: {n} mean net > 0 and every gating control p <= 0.05", r["mean"] is not None and r["mean"] > 0 and all(v <= 0.05 for v in r["ps"].values()), **r)

def part_null():
    m = SY.make_market(41)
    for n in ("WC-1d-200-PHI-HALF", "WC-1d-200-STRONG-HALF", "WC-1d-MULTI-HALF"):
        r = _ctrl_run(m, n, 200)
        g5 = r["ps"] is not None and len(r["ps"]) > 0 and all(v <= 0.05 for v in r["ps"].values())
        check(f"pure noise: {n} does NOT pass the control gate G5", not g5, **r)

def part_nonphi():
    """placebo check: a strong NON-phi cycle pair (ratio 1.4) must not let a phi variant pass its placebo; STRONG (no phi) still detects it."""
    m = SY.make_market(51, cycles=PLANT_NON)
    r = _ctrl_run(m, "WC-1d-200-PHI-HALF", 200)
    check("non-phi planted cycles: PHI-HALF primary placebo p > 0.05 (phi not credited for any tidy cycle)", r["ps"]["primary_placebo"] > 0.05, **r)
    r2 = _ctrl_run(m, "WC-1d-200-STRONG-HALF", 200)
    check("non-phi planted cycles: STRONG-HALF detects the cycle (phase surrogate p <= 0.05, mean > 0)", r2["mean"] is not None and r2["mean"] > 0 and r2["ps"]["phase_surrogate"] <= 0.05, **r2)

def part_surrogate():
    import wc_surrogate as SU
    m = SY.make_market(61, cycles=PLANT_PHI); r = SU.run(m, "WC-1d-200-STRONG-HALF", "train", COST, B=100, seed=1)
    # v1 of this check expected p <= 0.05 and FAILED (p 0.96): a planted LINEAR cycle is a spectral line, which phase randomisation keeps, so the
    # surrogates trade it as well as the real series. The diagnostic therefore measures structure BEYOND a linear-Gaussian process with the same
    # spectrum (nonlinear / phase structure), not cycle predictability; it stays a reported diagnostic. Correct known answer: p > 0.05 here.
    check("data-level surrogate keeps a linear planted cycle tradeable (surrogate mean > 0, p > 0.05): it is a nonlinearity diagnostic, not a cycle test", r["p"] > 0.05 and r["surr_mean"] > 0, **r)
    m0 = SY.make_market(62); r0 = SU.run(m0, "WC-1d-200-STRONG-HALF", "train", COST, B=100, seed=2)
    check("data-level random-phase surrogate: pure noise not significant (p > 0.05)", r0["p"] > 0.05, **r0)
    fr = SU.surrogate_frame(m.native("BTC", "1d"), np.random.default_rng(3)); a = np.diff(np.log(m.native("BTC", "1d").c.values)); b = np.diff(np.log(fr.c.values))
    ok = ~np.isnan(a) & ~np.isnan(b); pa = np.abs(np.fft.rfft(a[ok] - a[ok].mean())); pb = np.abs(np.fft.rfft(b[ok] - b[ok].mean()))
    check("surrogate keeps the return amplitude spectrum and mean", np.allclose(pa[1:], pb[1:], rtol=1e-6) and abs(a[ok].mean() - b[ok].mean()) < 1e-12)

def part_fpr():
    """false-positive rate of the STRONG primary (signal-level phase surrogate) on 10 pure-noise markets, 100 draws each, gross-free pf row."""
    hits = 0; ps = []
    for s in range(10):
        m = SY.make_market(700 + s); sig = [x for x in G.signals_for(m, "WC-1d-200-STRONG-HALF") if x.t_sig < C.SPLIT]
        t0, t1 = E.block_bounds("train"); obs = PP.mean_or0(E.run_book(m, sig, t0, t1, "gross", COST)); rr = W.rng_for(0, 2, 4 + 100 * s)
        v = [PP.mean_or0(E.run_book(m, G.signals_for(m, "WC-1d-200-STRONG-HALF", deltas=G.random_deltas(m, rr, "WC-1d-200-STRONG-HALF")), t0, t1, "gross", COST)) for _ in range(100)]
        p = ST.perm_p(obs, v); ps.append(p); hits += p <= 0.05
    check("phase-surrogate false-positive rate on noise <= 2/10 at p <= 0.05 (gross row)", hits <= 2, hits=hits, ps=ps)

def part_cx():
    m = SY.make_market(71, cycles=[(0.05, 8.0, 0.2)])
    for n, pn in G.CX.items():
        base = X.signals_for(m, pn); cx = G.signals_for(m, n)
        same = sorted((s.coin, s.t_sig) for s in base) == sorted((s.coin, s.t_sig) for s in cx)
        tf = X.parse(pn)[1]; okh = True
        for s in cx[:200]:
            df = m.native(s.coin, tf); p = int(np.searchsorted(df.index.values, s.t_sig - C.BAR[tf])); f = G.feats(m, s.coin, 128, tf)
            exp_h = WS.hold_bars(f["ka"][:, 0], 128, 0.5)[p] if f["sp"]["valid"][p] and f["ka"][p, 0] > 0 else C.MAXHOLD[tf]
            okh &= s.hold_s == int(exp_h) * C.BAR[tf] and s.stop_frac == 0.05
        check(f"CX {n}: entries identical to phi-designs {pn}; hold = half the 128-bar dominant cycle; 5% stop", same and okh, n=len(cx))
    cx = [s for s in G.signals_for(m, "CX-PHI-TIME-4h") if s.t_sig < C.SPLIT]; hp = PP.hold_permutation(cx, np.random.default_rng(1))
    check("hold permutation keeps entries and the multiset of holds", sorted(s.t_sig for s in hp) == sorted(s.t_sig for s in cx) and sorted(s.hold_s for s in hp) == sorted(s.hold_s for s in cx))
    r = _ctrl_run(m, "CX-PHI-TIME-4h", 50)
    check("CX pipeline runs end to end with its 4 gating controls", r["ps"] is not None and set(r["ps"]) == {"primary_placebo", "random_entry", "shuffle", "hold_permutation"}, **r)

def part_guard():
    import run_wc as RW
    P_, H_, R_ = "a" * 64, "b" * 64, "76fc9567"
    lock = f"| 2026-12-05 00:00 MST | winter-cycle CODE LOCK | prereg/CODE-HASHES.sha256 | {H_} | |"
    o3 = f"| 2026-12-05 01:00 MST | winter-cycle clearance CLEARED by Overseer 3 (prereg {P_[:12]}, review {R_}) | x | y | |"
    sa = f"| 2026-12-05 01:05 MST | winter-cycle clearance CLEARED by Lead Brain (prereg {P_[:12]}, review {R_}) | x | y | |"
    both = f"| 2026-12-05 01:06 MST | winter-cycle clearance CLEARED by Overseer 3 and Lead Brain (prereg {P_[:12]}, review {R_}) | x | y | |"
    cases = {
        "zero rows": ("", False), "lock only": (lock, False), "one key (O3)": ("\n".join([lock, o3]), False), "one key (Lead Brain)": ("\n".join([lock, sa]), False),
        "one combined row": ("\n".join([lock, both]), False), "keys BEFORE the lock (wrong order)": ("\n".join([o3, sa, lock]), False),
        "NOT CLEARED": ("\n".join([lock, o3.replace("CLEARED", "NOT CLEARED"), sa]), False),
        "missing prereg sha": ("\n".join([lock, o3.replace(P_[:12], "deadbeef0000"), sa]), False),
        "different review sha": ("\n".join([lock, o3, sa.replace(R_, "11112222")]), False),
        "wrong set name": ("\n".join([lock, o3.replace("winter-cycle", "phi-designs"), sa]), False),
        "lock row without the code sha": ("\n".join([lock.replace(H_, "c" * 64), o3, sa]), False),
        "both distinct keys after lock": ("\n".join([lock, o3, sa]), True),
    }
    for k, (txt, want) in cases.items():
        ok, why = RW.guard_text(txt, P_, H_, R_); check(f"guard: {k} -> {'opens' if want else 'REFUSES'}", ok == want, reason=why)
    ok, why = RW.guard_text("\n".join([lock, o3, sa]), P_, H_, "76fc"); check("guard: short review prefix (<8 hex) REFUSES", not ok, reason=why)
    # Binance.US fee-file rule
    import shutil
    td = Path(tempfile.mkdtemp()); f1 = td / "a" / "BINANCEUS-FEES.md"; f2 = td / "b" / "BINANCEUS-FEES.md"; keep = W.BUS_FILES
    try:
        W.BUS_FILES = (f1, f2)
        v, info = RW.bus_check(""); check("BUS: no fee file -> rows not measured, run not refused", v is None and info["status"].startswith("not measured"), info=info)
        f1.parent.mkdir(); f1.write_text("BUS_BASE_TAKER_PCT: 0.600%\n"); h = W.sha(f1)
        try: RW.bus_check("| x | other row |"); ok = False
        except SystemExit as e: ok = "REFUSED" in str(e)
        check("BUS: fee file present but sha not logged -> REFUSED", ok)
        v, info = RW.bus_check(f"| t | BINANCEUS-FEES logged | f | {h} |"); check("BUS: logged fee file -> taker read from the file (synthetic 0.600%)", v == 0.006, info=info)
        f2.parent.mkdir(); f2.write_text("x")
        try: RW.bus_check(f"| t | BINANCEUS-FEES | f | {h} |"); ok = False
        except SystemExit as e: ok = "REFUSED" in str(e)
        check("BUS: fee file in both locations -> REFUSED", ok)
    finally:
        W.BUS_FILES = keep; shutil.rmtree(td)
    # manifest verification (hashes only)
    n = RW.verify_manifest(); check("manifest: real MANIFEST-10y verifies (hash check only)", n == 54, files=n)
    td = Path(tempfile.mkdtemp()); shutil.copytree(W.SNAP, td / "s"); bad = td / "s" / "1d" / "BTC.parquet"; bad.chmod(0o644); bad.write_bytes(bad.read_bytes() + b"x")
    try: RW.verify_manifest(td / "s"); ok = False
    except SystemExit as e: ok = "REFUSED" in str(e)
    for p_ in (td / "s").rglob("*"): p_.chmod(0o755 if p_.is_dir() else 0o644)
    shutil.rmtree(td); check("manifest: one tampered parquet -> REFUSED", ok)
    # real driver refuses now (no CODE-HASHES / unlocked PREREG): run as a subprocess so a refusal cannot read prices
    import subprocess
    p = subprocess.run([sys.executable, str(CODE / "run_wc.py"), "train", "--review", R_], capture_output=True, text=True, timeout=120)
    check("real driver refuses before lock/clearance (exit != 0, 'REFUSED')", p.returncode != 0 and "REFUSED" in (p.stdout + p.stderr), out=(p.stdout + p.stderr)[-300:])
    p = subprocess.run([sys.executable, str(CODE / "run_wc.py"), "train"], capture_output=True, text=True, timeout=60)
    check("real driver refuses without --review", p.returncode != 0, out=(p.stdout + p.stderr)[-200:])

def part_structural():
    """structural power expectation from SYNTHETIC pure-noise markets only (6 coins listed from 2017, real calendar): Block A counts per count_wc rules.
    Real markets have 27 coins with staggered listings; these numbers are not a forecast of real counts."""
    import count_wc as CW
    allr = {}
    for seed in (81, 82):
        allr[seed] = CW.count(SY.make_market(seed))
    (OUT / "STRUCTURAL-COUNTS.json").write_text(json.dumps(dict(note=part_structural.__doc__, threshold=CW.THR, by_seed=allr), indent=1))
    check("structural counts written (synthetic noise only)", True, by_seed={k: {n: v["upper"] for n, v in r.items()} for k, r in allr.items()})

def merge():
    parts = sorted(OUT.glob("selftest-part-*.json")); allc = []
    for p in parts: allc += json.loads(p.read_text())["checks"]
    res = dict(n=len(allc), passed=sum(c["passed"] for c in allc), failed=[c["check"] for c in allc if not c["passed"]], parts=[p.name for p in parts], checks=allc)
    (OUT / "selftest-results.json").write_text(json.dumps(res, indent=1)); print(res["passed"], "/", res["n"], "failed:", res["failed"])

if __name__ == "__main__":
    part = sys.argv[1]
    if part == "merge": merge(); sys.exit()
    t = time.time(); globals()["part_" + part]()
    OUT.mkdir(exist_ok=True); (OUT / f"selftest-part-{part}.json").write_text(json.dumps(dict(part=part, wall_s=time.time() - t, checks=CHK), indent=1, default=str))
    print(f"part {part}: {sum(c['passed'] for c in CHK)}/{len(CHK)} in {time.time() - t:.0f}s")
