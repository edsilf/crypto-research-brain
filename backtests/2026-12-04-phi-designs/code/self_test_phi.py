"""PHI-DESIGNS SYNTHETIC self-test (PREREG sec 13). SYNTHETIC DATA ONLY: the snapshot is never opened (Market.from_snapshot and load_raw are disabled).
Parts: unit | plantA | plantB  -> ../selftest/selftest-part-<part>.json ; 'merge' -> ../selftest/selftest-results.json
 unit  : parity with locked round-2 W/F code, pivot alternation, gap segmentation, NO-LOOKAHEAD (truncation + future-perturbation, every variant and
         its placebo generator), NEST timeframe alignment, fill timing, placebo bands, Holm m=7, gates/verdict, two-key guard (pure text).
 plantA/plantB: planted phi effect vs none vs planted NON-phi effect (placebo check) per variant, plus generic-structure plants, through the full
         pipeline (locked engine, controls with 199 draws, block bootstrap, Holm m=7, DSR n_trials 209)."""
import sys, json, time
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import phi_common as P
import numpy as np, pandas as pd
import phi_signals as X, phi_pipeline as PP, synthetic as SY
C, E, ST, S, V, R4 = P.C, P.E, P.ST, P.S, P.V, P.R4
OUTD = Path(__file__).resolve().parent.parent / "selftest"; OUTD.mkdir(exist_ok=True)
OUT = []
def check(name, ok, detail=""):
    OUT.append(dict(name=name, ok=bool(ok), detail=str(detail))); print(("PASS " if ok else "FAIL ") + name + " :: " + str(detail)[:700], flush=True)
def _no_snapshot(*a, **k): raise RuntimeError("self-test must never open the real snapshot")
E.Market.from_snapshot = classmethod(_no_snapshot); C.load_raw = _no_snapshot

def sig_key(sigs, tmax=None):
    return sorted((s.coin, s.t_sig, round(s.atr, 12)) for s in sigs if tmax is None or s.t_sig <= tmax)

# ---------------- unit tests ----------------
def u_parity():
    mk = SY.make_market(7, coins=("BTC", "ETH"), planted=dict(kind="W", a1=0.02, a2=0.015, k1=5, k2=8))
    for tf in ("4h", "1d", "1w"):
        for coin in mk.coins:
            c = mk.native(coin, tf).c.values; r0, u0 = V.phi_features(c, tf); r1, u1, ks, ok = X.spectral(c, tf)
            same = np.array_equal(np.isnan(r0), np.isnan(r1)) and np.allclose(r0[~np.isnan(r0)], r1[~np.isnan(r1)]) and np.array_equal(u0 & ok, u1)
            check(f"P1 spectral ratio/up == locked variants.phi_features ({coin} {tf})", same, f"bars={len(c)} valid={int(ok.sum())}")
    mk = SY.make_market(61, coins=("BTC", "ETH"))
    for tf in ("4h", "1d"):
        for coin in mk.coins:
            df = mk.native(coin, tf); h, l, c = df.h.values, df.l.values, df.c.values; atr = C.atr_wilder(h, l, c, 14)
            a = S.zigzag_up_setups(h, l, atr); piv = X.zigzag_pivots(h, l, atr); b = X.up_setups(piv)
            check(f"P2 up_setups(zigzag_pivots) == locked signals.zigzag_up_setups ({coin} {tf})", a == b, f"legs={len(a)}")
            kinds = [p[0] for p in piv]
            alt = all(kinds[i] != kinds[i + 1] for i in range(len(kinds) - 1)); conf_after = all(p[3] > p[1] for p in piv)
            check(f"P3 pivots alternate L/H and are confirmed after they form ({coin} {tf})", alt and conf_after, f"pivots={len(piv)}")
    mk = SY.make_market(62, coins=("BTC",)); h = mk.h1["BTC"]; g0 = 1577836800; cut = (h.ts >= g0) & (h.ts < g0 + 400 * 86400); d1 = mk.d1["BTC"]
    mk2 = E.Market({"BTC": h[~cut].reset_index(drop=True)}, {"BTC": d1[~((d1.ts >= g0) & (d1.ts < g0 + 400 * 86400))].reset_index(drop=True)})
    for tf in ("4h", "1d"):
        df, elig, atr, segs = X.coin_swings(mk2, "BTC", tf, 40); nanpos = np.flatnonzero(np.isnan(df.c.values))
        span = sum(int(((nanpos >= s0) & (nanpos < s1)).any()) for s0, s1, se, piv in segs)
        check(f"P4 swings run per contiguous segment; no segment contains a gap; >= 2 segments ({tf})", len(segs) >= 2 and span == 0, f"segments={len(segs)}")
        sigs = sum((X.signals_for(mk2, n) for n in X.VARIANTS if X.parse(n)[1] == tf), [])
        check(f"P5 no signal inside a 400-day data gap ({tf})", not any(g0 < s.t_sig <= g0 + 400 * 86400 for s in sigs), f"signals={len(sigs)}")

def truncated(mk, tau):
    h1 = {c: d[d.ts + 3600 <= tau].reset_index(drop=True) for c, d in mk.h1.items()}
    d1 = {c: d[d.ts + 86400 <= tau].reset_index(drop=True) for c, d in mk.d1.items()}
    return E.Market(h1, d1)

def _daily(d):
    day = (d.ts // 86400) * 86400; g = d.groupby(day)
    return pd.DataFrame(dict(ts=g.ts.first().index.values, o=g.o.first().values, h=g.h.max().values, l=g.l.min().values, c=g.c.last().values, v=g.v.sum().values))

def perturbed(mk, tau, seed):
    """1h bars at or after tau replaced by an unrelated random path; daily frames rebuilt from hourly."""
    g = np.random.default_rng(seed); h1 = {}; d1 = {}
    for c, d in mk.h1.items():
        d = d.copy(); m = d.ts.values >= tau
        if m.any():
            i0 = int(np.flatnonzero(m)[0]); n = int(m.sum()); base = d.c.values[i0 - 1] if i0 > 0 else d.o.values[i0]
            cc = base * np.exp(np.cumsum(g.normal(0, 0.006, n))); oo = np.concatenate([[base], cc[:-1]])
            d.loc[m, "o"] = oo; d.loc[m, "c"] = cc; d.loc[m, "h"] = np.maximum(oo, cc) * 1.003; d.loc[m, "l"] = np.minimum(oo, cc) * 0.997; d.loc[m, "v"] = 5000.0
        h1[c] = d; d1[c] = _daily(d)
    return E.Market(h1, d1)

def u_lookahead():
    base = SY.make_market(21, coins=("BTC", "ETH", "SOL"))
    for tau in (1546300800, 1609459200 + 4 * 3600 * 7, 1672531200 + 86400 * 3 + 3600 * 5):
        tr = truncated(base, tau); pt = perturbed(base, tau, 99)
        for n in X.VARIANTS:
            full = sig_key(X.signals_for(base, n), tau); a = sig_key(X.signals_for(tr, n), tau); b = sig_key(X.signals_for(pt, n), tau)
            check(f"L1 no lookahead {n} tau={pd.Timestamp(tau, unit='s', tz='UTC')}: signals due <= tau identical on full / truncated / future-perturbed data",
                  full == a == b, f"full={len(full)} trunc={len(a)} perturbed={len(b)}")
    tau = 1609459200; tr = truncated(base, tau)
    for n in X.VARIANTS:
        a = sig_key(X.signals_for(base, n, q=1.85, r=0.5), tau); b = sig_key(X.signals_for(tr, n, q=1.85, r=0.5), tau)
        check(f"L2 no lookahead, placebo generator q=1.85 (CONF r=0.5) {n}", a == b, f"{len(a)} vs {len(b)}")

def u_nest_align():
    mk = SY.make_market(31, coins=("BTC",)); d4, f = X.nest_features(mk, "BTC"); T4 = d4.index.values + 14400
    g = np.random.default_rng(3); bad = 0; nchk = 0
    for tf in ("1d", "1w"):
        df = mk.native("BTC", tf); close = df.index.values + C.BAR[tf]; _, up, ks, ok = X.spectral(df.c.values, tf)
        for i in g.choice(np.arange(200, len(T4)), 400, replace=False):
            j = np.flatnonzero(close <= T4[i]); nchk += 1
            if not len(j): continue
            j = j[-1]
            if bool(f[tf][0][i]) != bool(up[j] and ok[j]) or bool(f[tf][2][i]) != bool(ok[j]): bad += 1
    check("L3 PHI-NEST uses, at each 4h close, the latest 1d and 1w bars with close <= that time (800 random checks vs slow recompute)", bad == 0, f"checks={nchk} mismatches={bad}")

def u_fills():
    mk = SY.make_market(41, coins=("BTC", "ETH", "SOL")); cost = E.CostModel({c: 0.004 for c in mk.coins}); bad = 0; n = 0
    for name in X.VARIANTS:
        sigs = X.signals_for(mk, name); due = {(s.coin, s.t_sig) for s in sigs}
        d = E.run_book(mk, sigs, *E.block_bounds("train"), "pf", cost).trades_df()
        for r in d.itertuples():
            n += 1; row = mk.row(r.coin, int(r.fill_t))
            if (r.coin, int(r.fill_t)) not in due or row is None or abs(mk.a[r.coin]["o"][row] - r.entry) > 1e-9: bad += 1
    check("L4 every entry fills at the open of the 1h bar starting at the signal-bar close (never inside the signal bar)", bad == 0 and n > 0, f"trades={n} bad={bad}")

def u_bands():
    g = np.random.default_rng(1); q = np.array([P.placebo_q(g) for _ in range(100000)])
    check("B1 placebo q never in [1.52378, 1.71812]; range [1.30, 2.00]", not ((q >= P.BAND[0]) & (q <= P.BAND[1])).any() and q.min() >= 1.3 and q.max() <= 2.0, f"band={P.BAND} min={q.min():.4f} max={q.max():.4f}")
    check("B2 CONF placebo r grid excludes [0.598, 0.638]; 105 values 0.45..0.75", all(not (0.598 <= r <= 0.638) for r in P.FIB_GRID) and len(P.FIB_GRID) == 105, f"n={len(P.FIB_GRID)}")
    x = np.array([P.PHI ** 3 * 1.029, P.PHI ** 3 * 1.031, P.PHI * 0.971, 1.0])
    check("B3 is_qpow: within 3% of q^n, n >= 1 (q^0 = 1 excluded)", list(X.is_qpow(x, P.PHI)) == [True, False, True, False], list(X.is_qpow(x, P.PHI)))
    cm = E.CostModel({"BTC": 0.0012}); ok = all(cm.rt(c, "pf") >= max(0.007, 0.016) for c in ("BTC", "APT")) and cm.rt("BTC", "pf2x") == 2 * cm.rt("BTC", "pf")
    check("B4 pass/fail cost >= team floor max(0.70% RT, 2 x 0.80% Kraken taker) (+ measured spread); 2x row = 2 x pass/fail", ok, f"BTC pf={cm.rt('BTC','pf')} APT pf={cm.rt('APT','pf')} BTC 2x={cm.rt('BTC','pf2x')}")

def u_stats():
    adj = ST.holm([0.001, 0.01, 0.03, 0.5, 1, 1, 1], 7)
    check("H1 Holm m=7 known answer", np.allclose(adj, [0.007, 0.06, 0.15, 1.0, 1.0, 1.0, 1.0]), adj)
    try: ST.holm([0.1] * 8, 7); ok = False
    except ValueError: ok = True
    check("H2 Holm refuses m < number of p-values", ok, "")
    gA = dict(passed=True); gB = dict(passed=True)
    vs = [PP.verdict(gA, gB, n) for n in X.VARIANTS] + [PP.verdict(gA, dict(passed=False), n) for n in X.VARIANTS]
    check("H3 verdict: both blocks pass -> CANDIDATE (SCREEN) or information-only pass; any block fail -> FAIL; 'confirmed' never appears",
          PP.verdict(gA, gB, "PHI-TIME-4h").startswith("CANDIDATE (SCREEN)") and PP.verdict(gA, gB, "PHI-CONF-4h").startswith("information-only pass")
          and PP.verdict(gA, dict(passed=False), "PHI-TIME-4h") == "FAIL" and all("confirmed" not in v.lower() for v in vs), "")
    res = {}
    g = np.random.default_rng(9)
    for n in X.VARIANTS:
        dr = pd.Series(g.normal(0, 0.001, 400), index=range(400))
        res[n] = dict(rows=dict(pf=dict(n=150, mean=0.01, t=3.5, n_clusters=60), pf2x=dict(mean=0.004), maker=dict(mean=0.012)), ctrl_ps=dict(primary_placebo=0.001, random_entry=0.01, shuffle=0.01),
                      daily_returns=dr, BTC_ETH_SOL=dict(n=40, mean=0.01))
    res["PHI-NEST-4h"]["rows"]["pf"]["t"] = 2.99
    ss = PP.set_stats(res)
    g2 = ss["per"]["PHI-NEST-4h"]["gates"]
    check("H4 set_stats: gate names carry m=7 / n_trials 209, G7 PBO present; t = 2.99 fails G2 (bar is t > 3 in every block)",
          "G4_holm7<0.05" in g2 and "G6_dsr209>=0.95" in g2 and "G7_pbo<=0.5(set)" in g2 and g2["G2_t>3"] is False and g2["passed"] is False, json.dumps(g2, default=str))
    res["PHI-TIME-4h"]["rows"]["pf2x"]["mean"] = -0.001; ss = PP.set_stats(res)
    check("H5 positive pass/fail mean with negative 2x mean -> G3 fails and the note reads 'not robust to cost doubling'",
          ss["per"]["PHI-TIME-4h"]["gates"]["G3_net>0_pf_and_2x"] is False and "not robust to cost doubling" in ss["per"]["PHI-TIME-4h"]["notes"], ss["per"]["PHI-TIME-4h"]["notes"])

def u_guard():
    import run_phi as RP
    ps, cs = "a" * 8 + "1" * 56, "b" * 8 + "2" * 56
    lock = f"| 2026-12-04 22:00 MST | phi-designs CODE LOCK | x | {cs} | note |"
    o3 = f"| 2026-12-05 08:00 MST | phi-designs clearance: Overseer 3 (status CLEARED, backtest only) | r | {ps} | covers PREREG {ps[:8]} code {cs[:8]} |"
    sa = f"| 2026-12-05 08:10 MST | phi-designs clearance: Lead Brain (status CLEARED, backtest only) | r | {ps} | covers PREREG {ps[:8]} code {cs[:8]} |"
    both = f"| 2026-12-05 08:20 MST | phi-designs clearance: Overseer 3 and Lead Brain (status CLEARED) | r | {ps} | covers PREREG {ps[:8]} code {cs[:8]} |"
    cases = {"empty log (zero rows)": ("", False), "lock row only (zero clearance rows)": (lock, False), "one key (O3)": (lock + "\n" + o3, False),
             "one key (Lead Brain)": (lock + "\n" + sa, False), "one COMBINED row naming both": (lock + "\n" + both, False),
             "combined row + O3 row": (lock + "\n" + both + "\n" + o3, False), "two distinct keys after lock": (lock + "\n" + o3 + "\n" + sa, True),
             "keys before the lock row": (o3 + "\n" + sa + "\n" + lock, False),
             "NOT CLEARED": (lock + "\n" + o3.replace("status CLEARED", "status NOT CLEARED") + "\n" + sa, False),
             "wrong PREREG sha": (lock + "\n" + o3.replace(ps[:8], "deadbeef") + "\n" + sa.replace(ps[:8], "deadbeef"), False),
             "wrong code sha": (lock + "\n" + o3.replace(cs[:8], "deadbeef") + "\n" + sa.replace(cs[:8], "deadbeef"), False),
             "lock-row wording that mentions Overseer 3 AND Lead Brain": (lock + "\n| t | phi-designs PREREG lock: needs CLEARED rows by Overseer 3 AND Lead Brain | f | " + ps + " " + cs[:8] + " |", False)}
    for k, (txt, exp) in cases.items():
        ok, why = RP.guard_text(txt, ps, cs); check(f"G1 guard_text: {k} -> {'ACCEPT' if exp else 'REFUSE'}", ok == exp, why)
    real = (Path(__file__).resolve().parent.parent.parent / "PREREG-LOG.md").read_text()
    ok, why = RP.guard_text(real, ps, cs); check("G2 guard_text on the real PREREG-LOG.md (no phi-designs clearance rows) -> REFUSE", not ok, why)

def u_bus():
    t1 = "BUS_BASE_TAKER_PER_SIDE_PCT: 0.60\n"; t2 = "| Regular base taker | 0.600% |\n| base maker | 0.400% |"; t3 = "base taker 0.6% ... base taker 0.1%"; t4 = "no fee here"; t5 = "  - 2 × 0.0002 = **0.0004** round-trip fee"; t6 = t5 + "\n  - 2 × 0.0003 = 0.0006 round-trip fee"
    vals = [PP.parse_bus_taker(t) for t in (t1, t2, t3, t4, t5, t6)]
    check("C1 Binance.US base taker parsed from the fee file text only: machine key, table line, ambiguous -> None, absent -> None, fee-leg line, conflicting fee-leg lines -> None", vals == [0.006, 0.006, None, None, 0.0002, None], vals)
    c = PP.CostPhi({"BTC": 0.0012}); c.bus_taker = 0.006
    ok = abs(c.rt("BTC", "bus") - (0.012 + 0.0012)) < 1e-12 and abs(c.rt("BTC", "bus2x") - 2 * (0.012 + 0.0012)) < 1e-12 and c.rt("BTC", "pf") == E.CostModel({"BTC": 0.0012}).rt("BTC", "pf")
    check("C2 bus = 2 x base taker + Kraken spread proxy; bus2x = 2 x bus; pass/fail row unchanged", ok, f"bus={c.rt('BTC','bus')} bus2x={c.rt('BTC','bus2x')} pf={c.rt('BTC','pf')}")
    check("C3 bus rows only when a fee value was read; never a default", PP.rows_for(E.CostModel()) == PP.ROWS and PP.rows_for(c)[-2:] == ("bus", "bus2x") and PP.rows_for(PP.CostPhi()) == PP.ROWS, PP.rows_for(c))
    import run_phi as RP
    real = (Path(__file__).resolve().parent.parent.parent / "PREREG-LOG.md").read_text()
    okr, whyr, f, h = RP.bus_check(real)
    res = [("real log", okr, whyr)]
    if h: o, w, _, _ = RP.bus_check(real.replace(h, "x" * 64)); res.append(("sha removed from log", o, w))
    keep = PP.bus_fee_file
    try:
        PP.bus_fee_file = lambda: None; o, w, _, _ = RP.bus_check(real); res.append(("file absent", o, w))
        PP.bus_fee_file = lambda: "AMBIGUOUS"; o, w, _, _ = RP.bus_check(real); res.append(("copies differ", o, w))
    finally: PP.bus_fee_file = keep
    refusals_ok = len(res) == 4 and not any(o for _, o, _ in res[1:])
    check("C4 guard bus_check refuses when BINANCEUS-FEES.md is absent, copies differ, or its sha is not logged (forced cases); real state reported", refusals_ok,
          "; ".join(f"{k}: {'ok' if o else 'REFUSE'} ({w})" for k, o, w in res))
    ss = PP.set_stats({n: dict(rows=dict(pf=dict(n=150, mean=-0.01, t=-3.5, n_clusters=60), pf2x=dict(mean=-0.02), maker=dict(mean=-0.005), bus=dict(mean=0.01)),
                           ctrl_ps=dict(primary_placebo=0.5, random_entry=0.5, shuffle=0.5), daily_returns=pd.Series(np.random.default_rng(1).normal(0, 0.001, 300)), BTC_ETH_SOL=dict(n=40, mean=0.0)) for n in X.VARIANTS})
    check("C5 a positive Binance.US row never changes a gate (sensitivity only)", all(not v["gates"]["passed"] for v in ss["per"].values()), "")

def unit():
    u_bus(); u_parity(); u_lookahead(); u_nest_align(); u_fills(); u_bands(); u_stats(); u_guard()

# ---------------- planted effect tests ----------------
PLANT_H = {"4h": 24, "1d": 72}; PLANT_D0 = 0.0015      # +0.15% per hour of log drift for 24 h (4h variants) / 72 h (1d) after each planted signal's due time

def plant(mk, sigs, hours, drift):
    by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s.t_sig)
    h1 = {}; d1 = {}
    for c, d in mk.h1.items():
        d = d.copy(); ts = d.ts.values; add = np.zeros(len(d))
        for t in by.get(c, []):
            i0 = int(np.searchsorted(ts, t)); add[i0:i0 + hours] += drift
        if add.any():
            o0, h0, l0, c0 = d.o.values, d.h.values, d.l.values, d.c.values
            gap = np.concatenate([[1.0], o0[1:] / c0[:-1]]); lr = np.log(c0 / o0) + add
            px = np.exp(np.cumsum(np.log(gap) + lr)) * o0[0]                       # new closes
            cc = px; oo = np.concatenate([[o0[0]], cc[:-1]]) * gap
            hi = np.maximum(oo, cc) * (h0 / np.maximum(o0, c0)); lo = np.minimum(oo, cc) * (l0 / np.minimum(o0, c0))
            d = pd.DataFrame(dict(ts=ts, o=oo, h=hi, l=lo, c=cc, v=d.v.values))
        h1[c] = d; d1[c] = _daily(d)
    return E.Market(h1, d1)

def run_case(label, mk, name, draws, expect):
    cost = E.CostModel({c: 0.004 for c in mk.coins}); t = time.time()
    r = PP.run_variant(mk, name, "train", cost, draws=draws)
    pf = r["rows"]["pf"]; h = ST.holm([r["ctrl_ps"]["primary_placebo"]] + [1.0] * 6, 7)[0]
    ds = ST.dsr(r["daily_returns"].values, PP.N_TRIALS_CUM, 1e-4)
    det = (pf["n"] >= 100 and pf["mean"] is not None and pf["mean"] > 0 and pf["t"] is not None and pf["t"] > 3 and all(v <= 0.05 for v in r["ctrl_ps"].values())
           and h < 0.05 and ds["dsr"] is not None and ds["dsr"] >= 0.95)
    info = dict(n=pf["n"], signals=r["n_signals_in_block"], mean_pf=pf["mean"], t=pf["t"], clusters=pf["n_clusters"], ctrl_ps=r["ctrl_ps"], holm7=h, dsr209=ds["dsr"],
                mean_2x=r["rows"]["pf2x"]["mean"], sec=round(time.time() - t, 1))
    if expect == "detect": ok = det
    elif expect == "none": ok = not det
    elif expect == "placebo_q": ok = (not det) and r["ctrl_ps"]["placebo_q_only"] > 0.05      # CONF generic plant (Fib levels, no W condition): the q-only placebo must catch it
    else: ok = (not det) and r["ctrl_ps"]["primary_placebo"] > 0.05
    check(f"E {label} {name}: expected {expect}", ok, json.dumps(info, default=str))

GENERIC = {"PHI-SWING-4h-S": lambda mk: X.swing_signals(mk, "4h", q=P.PHI, need=()),
           "PHI-CONF-4h": lambda mk: X.conf_signals(mk, "4h", use_phi=False),
           "PHI-NEST-4h": lambda mk: X.nest_signals(mk, require_nest=False)}

NCOINS = {"PHI-TIME-4h": 6, "PHI-TIME-1d": 6, "PHI-SWING-4h-T": 6, "PHI-SWING-4h-S": 30, "PHI-NEST-4h": 80, "PHI-SWING-4h-ST": 80, "PHI-CONF-4h": 80}
DRIFT = {"PHI-CONF-4h": 0.0025}        # known-answer effect size; larger for CONF (touch-bounce entries; 0.0015 gave t = 2.0 on 30 coins in the first self-test run)
def plant_part(names, draws):
    for name in names:
        d, tf, _ = X.parse(name); PLANT_D = DRIFT.get(name, PLANT_D0)
        coins = tuple(f"C{i:02d}" for i in range(NCOINS[name])); base = SY.make_market(500 + X.VARIANTS.index(name), coins=coins)
        hrs = PLANT_H[tf]; phi_s = X.signals_for(base, name); mkP = plant(base, phi_s, hrs, PLANT_D)
        after = X.signals_for(mkP, name); keep = len(set((s.coin, s.t_sig) for s in after) & set((s.coin, s.t_sig) for s in phi_s))
        check(f"E0 plant bookkeeping {name} ({len(coins)} synthetic coins)", len(phi_s) > 0, f"planted {len(phi_s)}; after planting {len(after)} phi signals, {keep} coincide")
        run_case("planted phi effect", mkP, name, draws, "detect")
        run_case("no effect (same base market)", base, name, draws, "none")
        mkN = plant(base, X.signals_for(base, name, q=1.85, r=0.5), hrs, PLANT_D)
        run_case("planted NON-phi effect (q=1.85; CONF r=0.5)", mkN, name, draws, "placebo")
        if name in GENERIC:
            run_case("planted generic structure effect (no phi condition)", plant(base, GENERIC[name](base), hrs, PLANT_D), name, draws, "placebo_q" if name == "PHI-CONF-4h" else "placebo")

if __name__ == "__main__":
    part = sys.argv[1]; draws = int(sys.argv[2]) if len(sys.argv) > 2 else 199; t = time.time()
    if part == "unit": unit()
    elif part == "plantA": plant_part(["PHI-TIME-4h", "PHI-SWING-4h-ST", "PHI-SWING-4h-S", "PHI-NEST-4h"], draws)
    elif part == "plantB": plant_part(["PHI-TIME-1d", "PHI-SWING-4h-T", "PHI-CONF-4h"], draws)
    elif part == "merge":
        allr = []
        for p in ("unit", "plantA", "plantB"): allr += json.load(open(OUTD / f"selftest-part-{p}.json"))["checks"]
        res = dict(n=len(allr), passed=sum(c["ok"] for c in allr), checks=allr, banner="SYNTHETIC DATA ONLY - no real price was read")
        json.dump(res, open(OUTD / "selftest-results.json", "w"), indent=1); print(f"{res['passed']}/{res['n']} PASS"); sys.exit(0)
    json.dump(dict(part=part, draws=draws, wall_s=time.time() - t, checks=OUT, banner="SYNTHETIC DATA ONLY - no real price was read"), open(OUTD / f"selftest-part-{part}.json", "w"), indent=1, default=str)
    print(f"part {part} done in {time.time() - t:.0f}s: {sum(o['ok'] for o in OUT)}/{len(OUT)} PASS", flush=True)
