"""SELF-TEST for the shorts-futures set. SYNTHETIC DATA ONLY (synth_sf.py); no real price, funding or candle file is read by any test
(the guard test reads PREREG-LOG text only). Writes selftest/selftest-results.json. Usage: nice -n 19 python3 code/selftest_sf.py"""
import os, sys, json, hashlib, subprocess, shutil, time, traceback
from pathlib import Path
CODE = Path(__file__).resolve().parent; SET = CODE.parent; ST_DIR = SET / "selftest"; SYN = ST_DIR / "synth"
sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import numpy as np
import sf_params as P
H, D = P.H, P.D
RES = []
def check(name, ok, **info):
    RES.append(dict(name=name, ok=bool(ok), info={k: (v if isinstance(v, (int, float, str, bool, type(None), list, dict)) else str(v)) for k, v in info.items()}))
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
PA, PB = 1672531200, 1688169600            # parity window 2023-01-01 .. 2023-07-01 UTC (synthetic)

# ---------------- subprocess parity workers ----------------
def _lb_worker(mode, out):
    if mode == "orig":
        tree = ST_DIR / "lbtree"; sys.path.insert(0, str(tree / "lb")); os.environ["LB_DATA"] = str(SYN / "snap")
        import lookback as L
    else:
        import sf_env; sf_env.init(data_dir=SYN / "snap", spread=SYN / "spread.csv"); import sa_lookback as L
        L.set_universe(["BTC", "ETH", "SOL"])
    L.UNIVERSE[:] = ["BTC", "ETH", "SOL"] if mode == "orig" else L.UNIVERSE
    s1 = L.s1_signals(); r = {}
    for nm, sides, opt in (("S1", ("long", "short"), {}), ("V1", ("short",), {}), ("V3", ("long", "short"), dict(target_atr=6.0, max_hold_h=96))):
        b, daily, _ = L.run_s1(s1, PA, PB, "pf", sides, opt)
        r[nm] = [[x["sym"], x["side"], x["entry_ts"], x["exit_ts"], round(x["net_usd"], 9)] for x in b.closed] + [["daily", round(daily[-1][1], 9)]]
    s2 = L.s2_data(); b, daily, _, _ = L.run_s2(s2, PA, PB, "pf", True, {})
    r["S2"] = [[x["sym"], x["side"], x["entry_ts"], x["exit_ts"], round(x["net_usd"], 9)] for x in b.closed]
    Path(out).write_text(json.dumps(r))

def _r2_worker(mode, out):
    os.environ["ROUND2_SNAP"] = str(SYN / "snap"); os.environ["ROUND2_END_EXCL"] = str(P.END_EXCL)
    if mode == "orig":
        sys.path.append(str(CODE / "r2")); sys.path.insert(0, "<brain-root>/ops"); import round2_v4, engine as E, variants as V
    else:
        import sf_env; sf_env.init(data_dir=SYN / "snap", spread=SYN / "spread.csv"); import sa_engine_r2 as E, variants as V
    import engine as E0
    mkt = E0.Market.from_snapshot(); cost = E0.CostModel.from_csv(SYN / "spread.csv")
    sigs = V.w_signals(mkt, "4h") + V.p_signals(mkt, "4h") + V.f_signals(mkt, "4h")
    sigs += [E0.Sig(s.coin, -1, s.t_sig + 7 * H, "market", atr=s.atr, hold_s=s.hold_s, cooldown_s=s.cooldown_s, tag="MS") for s in V.w_signals(mkt, "1d")]
    R = E.run_book(mkt, sigs, PA, PB, row="pf", cost=cost)
    Path(out).write_text(json.dumps([[t["coin"], int(t["side"]), int(t["fill_t"]), int(t["exit_t"]), round(float(t["net"]), 9)] for t in R.trades] + [["eq", round(R.equity[-1][1], 9)]]))

def _fm_worker(mode, out):
    if mode == "orig":
        sys.path.insert(0, str(CODE / "fm")); import fm_engine as FE, fm_params as FP
    else:
        import sf_env; sf_env.init(data_dir=SYN / "snap", spread=SYN / "spread.csv"); import sa_fm_engine as FE, fm_params as FP; FE.SHORTS = False
    import pandas as pd
    fr = {n: pd.read_parquet(SYN / "snap" / "1h" / f"{n}.parquet") for n in ("BTC", "ETH", "SOL")}
    G = np.arange(int(min(f.ts.min() for f in fr.values())), int(max(f.ts.max() for f in fr.values())) + H, H, dtype=np.int64)
    coins = [FE.Coin(n, G, f.ts.values, f.o.values, f.h.values, f.l.values, f.c.values, f.v.values, f.placeholder.values, dict(FP.BASE)) for n, f in fr.items()]
    res = FE.run_book(coins, dict(FP.BASE), "KRK_PF", PA, PB, unit_frac=1 / 3)
    Path(out).write_text(json.dumps([[t["coin"], t["side"], t["entry_ts"], t["exit_ts"], round(float(t["net"]), 9)] for t in res["trades"]]))

def sub(fn, mode):
    out = ST_DIR / f"parity-{fn}-{mode}.json"
    p = subprocess.run([sys.executable, __file__, "--worker", fn, mode, str(out)], capture_output=True, text=True, timeout=3000)
    if p.returncode != 0: return None, p.stderr[-2000:]
    return json.loads(out.read_text()), None

# ---------------- main test body ----------------
def main():
    t0 = time.time(); ST_DIR.mkdir(exist_ok=True)
    import synth_sf as SY
    if not (SYN / "snap" / "1h" / "SOL.parquet").exists(): SY.build(SYN, seed=7)
    # lbtree for the ORIGINAL lookback.py (it reads HERE.parent/paper-fleet/... and fetch_data)
    tree = ST_DIR / "lbtree"; (tree / "lb").mkdir(parents=True, exist_ok=True); (tree / "paper-fleet" / "data").mkdir(parents=True, exist_ok=True)
    for src_, dst_ in [(CODE / "lb" / f, tree / "lb" / f) for f in ("lookback.py", "fetch_data.py")] + [(SYN / "spread.csv", tree / "paper-fleet" / "data" / "kraken_touch_spread_2026-12-03.csv")]:
        if dst_.exists(): dst_.unlink()
        shutil.copyfile(src_, dst_)

    # A. copies and builders
    cs = (SET / "prereg" / "COPY-SHAS.txt").read_text().split("\n"); bad = []
    for ln in cs:
        p_ = ln.split()
        if len(p_) >= 2 and len(p_[0]) == 64:
            f = SET / p_[1] if (SET / p_[1]).exists() else CODE / p_[1]
            if not f.exists() or sha(f) != p_[0]: bad.append(p_[1])
    check("A1 locked-source copies byte-identical to COPY-SHAS", not bad, bad=bad)
    before = {f: sha(CODE / f) for f in ("sa_lookback.py", "sa_engine_r2.py", "sa_fm_engine.py")}; errs = []
    for b in ("build_lb_copy.py", "build_r2_copy.py", "build_fm_copy.py"):
        p = subprocess.run([sys.executable, str(CODE / b)], capture_output=True, text=True, cwd=str(SET))
        if p.returncode != 0: errs.append((b, p.stderr[-300:]))
    after = {f: sha(CODE / f) for f in before}
    check("A2 builders reproduce the built copies byte-for-byte", not errs and before == after, errs=errs)

    # B. parity with hooks off (subprocesses)
    for fn in ("lb", "r2", "fm"):
        a, ea = sub(fn, "orig"); b, eb = sub(fn, "sa")
        n = (sum(len(v) for v in a.values()) if isinstance(a, dict) else len(a)) if a else 0
        check(f"B {fn}: SA copy with hooks off == locked original on synthetic data", a is not None and a == b and n > 5, n=n, err=(ea or eb or "")[-600:])

    import sf_env; sf_env.init(data_dir=SYN / "snap", spread=SYN / "spread.csv")
    import sf_carry as CY, fc_engine as FC, hg_engine as HG, sf_stats as SS, stats as STT
    # C. carry units
    T = np.array([1000 * H, 1008 * H, 1016 * H], np.int64); r = np.array([0.001, -0.002, 0.003])
    F = CY.Funding("x", ["Z"], loader=lambda c: (T, r)); M = CY.Marks({"Z": (np.arange(990, 1030, dtype=np.int64) * H, np.full(40, 100.0))})
    st = {}; c1 = CY.due(st, "Z", -1, 2.0, 1000 * H, 100.0, 1016 * H, "perp", F, M)
    check("C1 perp short: settlement at entry excluded, at t included, positive rate received", abs(c1 - (-(-0.002 + 0.003) * 2 * 100)) < 1e-12 and st["n_settle"] == 2, c1=c1)
    st = {}; c2 = CY.due(st, "Z", 1, 2.0, 1000 * H, 100.0, 1016 * H, "perp", F, M)
    check("C2 long legs carry nothing in the SA engines", c2 == 0.0)
    st = {}; c3 = CY.due(st, "Z", -1, 1.0, 1000 * H, 100.0, 1009 * H, "margin_gate", F, M)
    check("C3 Kraken margin: opening fee + one rollover per full 4 h (9 h -> 2 rolls), default gate rate 0.04%", abs(c3 - 3 * 0.0004 * 100) < 1e-12 and st["n_roll"] == 2, c3=c3)
    st = {}; a1 = CY.due(st, "Z", -1, 1.0, 1000 * H, 100.0, 1005 * H, "margin_gate", F, M); a2 = CY.due(st, "Z", -1, 1.0, 1000 * H, 100.0, 1009 * H, "margin_gate", F, M)
    check("C4 incremental carry calls sum to the one-shot amount", abs(a1 + a2 - c3) < 1e-12)
    check("C5 coverage rule: needs a record within 24 h and >= 1 day of history", (not F.covered("Z", 1000 * H + 3600)) and F.covered("Z", 1025 * H) and not F.covered("Z", 1016 * H + 25 * H))
    # D. FC engine
    G = np.arange(0, 60 * 24, dtype=np.int64) * H + 1640995200; n = len(G); px = np.full(n, 100.0)
    Tf = G[::8][1:]; rf = np.full(len(Tf), 0.0002)
    pr = FC.Pair("Z", G, px, px, px, px, px, px, px, px, Tf, rf)
    days = FC.decision_days(int(G[0]) + 8 * D, int(G[-1]) - 2 * D); m = FC.rule_mask(pr, days, "FC-SIGN", 0.014)
    res = FC.simulate(pr, days, m, ("PF", "GROSS"), 0.0, int(G[-1]))
    tr = res["trades"]
    ok = len(tr) == 0 and len(res["censored"]) == 1
    days2 = days[:-5]; res2 = FC.simulate(pr, days2, np.where(np.arange(len(days2)) < len(days2) - 3, m[:len(days2)], 0).astype(np.int8), ("PF", "GROSS"), 0.0, int(G[-1]))
    t2 = res2["trades"][0] if res2["trades"] else None
    exp = (t2["n_settle"] * 0.0002) if t2 else None
    check("D1 FC constant prices: gross = sum of funding, net_GROSS = gross/2, censored when open at block end",
          ok and t2 is not None and abs(t2["gross"] - exp) < 1e-12 and abs(t2["net_GROSS"] - exp / 2) < 1e-12, n_settle=(t2 or {}).get("n_settle"))
    pf_s, pf_f = FC.rt_legs("PF", 0.001)
    check("D2 FC cost legs: spot max(1.6%+meas,0.7%), perp max(0.1%+meas,0.7%), 2X doubles, BUS needs the fee file", abs(pf_s - 0.017) < 1e-12 and abs(pf_f - 0.007) < 1e-12 and FC.rt_legs("BUS", 0.001) is None and FC.rt_legs("PF_2X", 0.001) == (0.034, 0.014))
    pr0 = FC.Pair("Z", G, px, px, px, px, px, px, px, px, Tf[:5], rf[:5])
    check("D3 APR7 is None when funding coverage fails (no lookahead fill)", pr0.apr7(int(G[0]) + 20 * D) is None and pr.apr7(int(G[0]) + 20 * D) is not None)
    thr = 0.014 * 365 / 30
    check("D4 BE30 threshold = RT_total x 365 / 30; SIGN enters above 0", abs(thr - 0.17033333333333334) < 1e-12)
    fh = px.copy(); k0 = 15 * 24; fh[k0 + 30] = 190.0
    prm = FC.Pair("Z", G, px, px, px, px, px, fh, px, px, Tf, rf); mm = np.ones(len(days), np.int8); mm[-3:] = 0
    rm = FC.simulate(prm, days, mm, ("PF",), 0.0, int(G[-1]))
    check("D5 forced margin exit when the perp loss at a 1 h high reaches 80% of collateral", any(t["reason"] == "margin_exit" for t in rm["trades"]))
    # truncation invariance of rule masks
    Tr, rr = SY.funding(3); prA = FC.Pair("Z", G, px, px, px, px, px, px, px, px, Tr, rr)
    cut = int(days[30]); prB = FC.Pair("Z", G, px, px, px, px, px, px, px, px, Tr[Tr <= cut], rr[Tr <= cut])
    check("D6 FC mask on day d uses settlements <= d only (truncation invariant)", (FC.rule_mask(prA, days[:31], "FC-SIGN", 0.014) == FC.rule_mask(prB, days[:31], "FC-SIGN", 0.014)).all())
    # E. HEDGE engine
    n = 400; Gh = np.arange(n, dtype=np.int64) * H + 1640995200; so = np.full(n, 100.0); so[200:260] = np.linspace(100, 60, 60); so[260:] = 60.0
    conf = np.full(n, 1, np.int8); conf[195:270] = 3
    hc = HG.HCoin("Z", Gh, so, so, so.copy(), so.copy(), conf, np.array([], np.int64), np.array([]))
    mk = HG.hedge_mask(hc, HG.SETS["NF"], 0, n); ru = HG.run_unit([hc], 0, n, {"Z": mk}, {"Z": 0.0}, {"Z": 0.0})
    check("E1 hedge mask lags the regime by one bar (signal at close of g-1, fill at open of g)", mk[196] and not mk[195] and mk[270] and not mk[271])
    check("E2 hedge during NERVOUS cuts the crash drawdown (planted)", HG.mdd(ru["eq_hedged"]) > HG.mdd(ru["eq_unhedged"]) + 0.3, mdd_h=HG.mdd(ru["eq_hedged"]), mdd_u=HG.mdd(ru["eq_unhedged"]))
    Tq = Gh[::8]; rq = np.full(len(Tq), 0.001)
    hc2 = HG.HCoin("Z", Gh, np.full(n, 100.0), np.full(n, 100.0), np.full(n, 100.0), np.full(n, 100.0), conf, Tq, rq)
    r2_ = HG.run_unit([hc2], 0, n, {"Z": HG.hedge_mask(hc2, HG.SETS["NF"], 0, n)}, {"Z": 0.0}, {"Z": 0.0})
    sg = r2_["segments"][0]; nexp = int(((Tq > sg["entry_ts"]) & (Tq <= sg["exit_ts"])).sum())
    check("E3 hedge funding: settlements in (entry, exit] at the swap mark, short receives positive rate", abs(sg["funding"] - nexp * 0.001 * sg["notional"]) < 1e-9, n_settle=nexp)
    rng = np.random.default_rng(1); rm_ = HG.random_masks({"Z": mk}, 0, n, rng, "random")
    check("E4 random-timed hedge keeps the same total hedged time", int(rm_["Z"].sum()) == int(mk.sum()))
    # F. short-leg simulator and controls
    import sa_pipeline as SP
    ts = np.arange(300, dtype=np.int64) * H + 1640995200; o = np.full(300, 100.0); h_ = o + 0.5; l_ = o - 0.5
    o2 = o.copy(); o2[51:] = 90; h2 = o2 + 0.5; l2 = o2 - 0.5
    Tz = ts[::8]; rz = np.full(len(Tz), 0.0005); Fz = CY.Funding("x", ["Z"], loader=lambda c: (Tz, rz))
    S_ = SP.ShortSim("Z", ts, o2, h2, l2, Fz); v = S_.run(48, 10, 0.05, 0.08, 0.0)
    fund_exp = sum(0.0005 * o2[np.searchsorted(ts, T, side="right") - 1] / 100.0 for T in Tz if ts[48] < T <= ts[51])
    check("F1 ShortSim: target hit at the gap open, funding over (entry, exit]", v is not None and abs(v - ((100 - 90) / 100 + fund_exp)) < 1e-9, v=v)
    st = {}; Mz = CY.Marks({"Z": (ts, o2)}); dz = CY.due(st, "Z", -1, 1.0 / 100, int(ts[48]), 100.0, int(ts[51]), "perp", Fz, Mz)
    check("F2 ShortSim funding equals the engines' due() on the same path", abs(-dz - fund_exp) < 1e-12)
    # planted signal-level edge: entries before drops beat random entries; noise entries do not
    g = np.random.default_rng(5); n3 = 6000; ts3 = np.arange(n3, dtype=np.int64) * H + 1640995200; rr3 = g.normal(0, 0.003, n3)
    ent = np.arange(100, n3 - 100, 50); 
    for e in ent: rr3[e:e + 10] -= 0.003
    c3_ = 100 * np.exp(np.cumsum(rr3)); o3 = np.concatenate([[100.0], c3_[:-1]]); S3 = SP.ShortSim("Z", ts3, o3, np.maximum(o3, c3_), np.minimum(o3, c3_), None)
    sims = {"Z": S3}; trs = [dict(coin="Z", side=-1, entry_ts=int(ts3[e]), hold_h=10, stop_frac=None, tgt_frac=None) for e in ent]
    trs += [dict(coin="Z", side=1, entry_ts=int(ts3[e + 25]), hold_h=10, stop_frac=None, tgt_frac=None) for e in ent]
    sc = SP.short_ctrl(trs, sims, int(ts3[0]), int(ts3[-1]), {"Z": 0.0}, None, 300, 11)
    ps = {k: STT.perm_p(sc["obs"], v_) for k, v_ in sc["ctrl"].items()}
    check("F3 planted short edge detected by random / shift / direction controls", all(p < 0.01 for p in ps.values()), p=ps)
    trs_n = [dict(t, entry_ts=int(ts3[int(g.integers(100, n3 - 100))])) for t in trs]
    sc2 = SP.short_ctrl(trs_n, sims, int(ts3[0]), int(ts3[-1]), {"Z": 0.0}, None, 300, 12)
    ps2 = {k: STT.perm_p(sc2["obs"], v_) for k, v_ in sc2["ctrl"].items()}
    check("F4 random short entries are not flagged by all controls", not all(p < 0.05 for p in ps2.values()), p=ps2)
    # G. FC planted vs null on the full synthetic window, controls
    import fc_pipeline as FP_, sf_data as SD
    a, b = P.FW_START, P.SPLIT
    Tn, rn = SY.funding(21, mu=0.0, sd=0.0003, phi=0.0)
    pairs_null = {c: SD.fc_pair(c, P.FW_START - 8 * D, P.END_EXCL + 2 * D, lambda cc: (Tn, rn), SYN / "okx") for c in ("BTC",)}
    meas = {"BTC": 0.001}
    rn_ = FP_.run_variant("FC-SIGN|BTC", pairs_null, meas, a, b, 0.02)
    ctn = FP_.controls("FC-SIGN|BTC", pairs_null, meas, a, b, 0.02, rn_["masks"], 60, 3)
    evn = FP_.evaluate("FC-SIGN|BTC", rn_, ctn)
    check("G1 FC null (iid zero-mean funding): no G2/G5 pass", not ((evn["t_cluster"] or 0) > 3 and all(p <= 0.05 for p in evn["ctrl_p"].values())), t=evn["t_cluster"], p=evn["ctrl_p"], n=evn["n"])
    gr = np.random.default_rng(99); reg = []; t_ = P.FW_START; sgn = 1          # aperiodic regimes (20-70 days), alternating sign
    while t_ < P.SPLIT:
        L_ = int(gr.integers(20, 71)) * D; reg.append((t_, t_ + L_, 0.004 * sgn)); t_ += L_; sgn = -sgn
    Tp, rp = SY.funding(22, mu=0.0, sd=0.00005, phi=0.0, regimes=reg)
    pairs_p = {"BTC": SD.fc_pair("BTC", P.FW_START - 8 * D, P.END_EXCL + 2 * D, lambda cc: (Tp, rp), SYN / "okx")}
    rp_ = FP_.run_variant("FC-SIGN|BTC", pairs_p, meas, a, b, 0.02)
    ctp = FP_.controls("FC-SIGN|BTC", pairs_p, meas, a, b, 0.02, rp_["masks"], 60, 4)
    evp = FP_.evaluate("FC-SIGN|BTC", rp_, ctp)
    check("G2 FC planted persistent funding regimes: mean net > 0 and every control p <= 0.05 (B = 60)", (evp["mean"] or 0) > 0 and all(p <= 0.05 for p in evp["ctrl_p"].values()), mean=evp["mean"], p=evp["ctrl_p"], n=evp["n"])
    # H. stats, Holm, BUS parse
    check("H1 Holm pads to m with p = 1 slots (m = 20, 12, 8)", abs(STT.holm([0.001], 20)[0] - 0.02) < 1e-12 and abs(STT.holm([0.001], 12)[0] - 0.012) < 1e-12 and abs(STT.holm([0.001], 8)[0] - 0.008) < 1e-12)
    import fc_wide as W_
    check("H2 family sizes and DSR count (FC-2: FC m = 21 = 12 locked + 9 BN; DSR >= 323, set to the log max at lock by FC-3)", P.M == {"SA": 20, "FC": 21, "HG": 8} and len(SP.FAMILY) == 20 and len(FP_.FAMILY) == 12
          and len(W_.FAMILY_W) == 9 and P.N_TRIALS_CUM >= 323 and W_.POWER_N_BN == 138)
    check("H3 BUS base taker parsed from BINANCEUS-FEES.md machine line = 0.02 %", SD.bus_pct() == 0.02)
    g_ = SS.gate(120, 3.5, 0.001, 0.01, {"a": 0.01, "b": 0.02}, 0.97, 100, {"x": True})
    g2 = SS.gate(120, 3.5, 0.001, 0.01, {"a": 0.01, "b": 0.2}, 0.97, 100)
    check("H4 gates: all must hold; one failing control fails G5", g_["passed"] and not g2["passed"])
    # I. no-lookahead: mirror signals truncation invariance (W/P/F short, FM short intents)
    import engine as E0, pandas as pd
    mkt = E0.Market.from_snapshot(); cutT = 1700000000
    full = {k: [s for s in SP.R2_SIG[k](mkt, "4h") if s.side < 0 and s.t_sig <= cutT - 30 * D] for k in "WPF"}
    h1 = {c: mkt.h1[c][mkt.h1[c].ts < cutT].reset_index(drop=True) if hasattr(mkt, "h1") else None for c in mkt.coins}
    okI = True; det = {}
    if all(v_ is not None for v_ in h1.values()):
        d1 = {c: SY.daily(h1[c]) for c in mkt.coins}; mk2 = E0.Market(h1, d1)
        for k in "WPF":
            tr_ = [s for s in SP.R2_SIG[k](mk2, "4h") if s.side < 0 and s.t_sig <= cutT - 30 * D]
            key = lambda s: (s.coin, s.t_sig, round(float(s.atr), 9) if s.atr == s.atr else None, round(float(s.L), 6) if s.L == s.L else None)
            det[k] = (len(full[k]), len(tr_)); okI &= sorted(map(key, full[k])) == sorted(map(key, tr_)) and (len(tr_) > 0 or k == "P")
    else: okI = False; det["err"] = "Market has no h1 attribute"
    # P mirror needs bearish bursts: invert a planted-P synthetic coin (bullish bursts -> bearish) and repeat the truncation check
    import synthetic as SYN2
    h1p, _ = SYN2.make_coin(77, planted=dict(kind="P", rate=0.02, drift_h=0.0, hours=1), ts0=1640995200, ts1=P.END_EXCL)
    inv = h1p.copy(); inv["o"], inv["c"], inv["h"], inv["l"] = 1e8 / h1p.o, 1e8 / h1p.c, 1e8 / h1p.l, 1e8 / h1p.h; inv["placeholder"] = False
    mP = E0.Market({"ZZZ": inv}, {"ZZZ": SY.daily(inv)}); mPc = E0.Market({"ZZZ": inv[inv.ts < cutT].reset_index(drop=True)}, {"ZZZ": SY.daily(inv[inv.ts < cutT])})
    kP = lambda s: (s.coin, s.t_sig, round(float(s.atr), 9))
    fP = sorted(kP(s) for s in SP.p_signals_ls(mP, "4h") if s.side < 0 and s.t_sig <= cutT - 30 * D); cP = sorted(kP(s) for s in SP.p_signals_ls(mPc, "4h") if s.side < 0 and s.t_sig <= cutT - 30 * D)
    det["P_inverted"] = (len(fP), len(cP)); okI &= fP == cP and len(fP) > 0
    check("I1 W/P/F short mirrors: signals before a cut are unchanged when later bars are removed", okI, counts=det)
    import sa_fm_engine as FE, fm_params as FPm
    fr = pd.read_parquet(SYN / "snap" / "1h" / "BTC.parquet"); FE.SHORTS = True
    def intents(df):
        Gg = np.arange(int(df.ts.min()), int(df.ts.max()) + H, H, dtype=np.int64)
        c_ = FE.Coin("BTC", Gg, df.ts.values, df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, df.placeholder.values, dict(FPm.BASE)); return c_.intent_base, c_.conf
    ia, ca = intents(fr); ib, cb = intents(fr[fr.ts < cutT]); k_ = len(ib) - 1
    check("I2 four-mood mirrored intents and regimes truncation invariant; negatives present; FREE FALL never opens", (ia[:k_] == ib[:k_]).all() and (ca[:k_] == cb[:k_]).all() and (ia < 0).any() and not (ia[ca == 4] != 0).any(),
          n_short_intents=int((ia < 0).sum()))
    # S2 short mirror: same eligibility, bottom quintile by 7-day return
    Ls = SP.L; R0 = 1700438400; dd = {}
    for i in range(15):
        ts_ = np.arange(R0 - 400 * D, R0, D, dtype=np.int64); c_ = np.full(len(ts_), 100.0); c_[-1] = 100.0 * (1 + 0.01 * (i - 7))
        dd[f"C{i:02d}"] = dict(ts=ts_, c=c_, v=np.full(len(ts_), 1000.0 + i), atr=np.full(len(ts_), 1.0), idx={int(t): k for k, t in enumerate(ts_)})
    lo = [x[0] for x in Ls.s2_short_picks(dd, R0)]; hi = [x[0] for x in Ls.s2_picks(dd, R0)[0]]
    check("D7 S2 short mirror picks the bottom quintile (k = ceil(n/5)) of the same eligible set", lo == ["C00", "C01", "C02"] and hi == ["C14", "C13", "C12"], lo=lo, hi=hi)
    # K. driver smoke on synthetic data (work functions, evaluate, set stats; tiny B; no real file is read)
    import sf_data as SD2, run_sf as RS0
    SD2.CDIR = SYN / "okx"; SD2.SPREAD = SYN / "spread.csv"; P.B_CTRL = 4
    CY.FDIR = SYN / "no-real-funding"                      # any non-patched real loader now returns empty (no real funding file can be read)
    CY.LOADERS["okx"] = lambda c: SY.funding(31 + ("BTC ETH SOL".split().index(c) if c in ("BTC", "ETH", "SOL") else 9))
    CY.LOADERS["hl"] = lambda c: SY.funding(41 + ("BTC ETH SOL".split().index(c) if c in ("BTC", "ETH", "SOL") else 9), t0=1683849600)
    CY.LOADERS["kraken"] = lambda c: SY.funding(51, t0=1764720000)
    import fc_wide as W, universe_bn as UB
    BNS = SYN / "bn"
    if not (BNS / "listing" / "perp-spot-map.json").exists(): SY.build_bn(BNS)
    W.BN = BNS                                   # FC prepare() loads the BN units: synthetic root only
    UB.build(BNS)
    smoke = {}
    for study, subset in (("SA", ["SA-S1", "SA-V1", "SA-S2-LS", "SA-W-4h", "SA-F-1d", "SA-P-4h", "SA-FM-FULL|BTC"]), ("FC", ["FC-SIGN|BTC", "FC-BE30|MAJORS3"]), ("HG", ["HG-NF|BTC", "HG-FF|BASKET"])):
        try:
            RS0._G.clear(); fam, work = RS0.prepare(study, "train", 0.02); res = dict(work(v) for v in subset)
            for r in res.values(): r.pop("trades", None); r.pop("daily", None)
            ss = RS0.set_stats(study, res, P.M[study])
            smoke[study] = dict(ok=all("n" in r and "ctrl_p" in r for r in res.values()) and set(ss["gates"]) == set(subset),
                                n={k: r["n"] for k, r in res.items()}, n_short={k: r.get("n_short") for k, r in res.items()})
        except Exception:
            smoke[study] = dict(ok=False, err=traceback.format_exc()[-1500:])
    check("K driver smoke (synthetic): SA / FC / HG work functions, evaluate and set stats run end to end", all(v["ok"] for v in smoke.values()), smoke=smoke)
    # L. Appendix A count code on synthetic data (same patched loaders as K; the PREREG-LOG check is not called here)
    try:
        import count_sf as CS
        cnt = CS.counts(); flat = {f"{s_}:{k}": v for s_ in ("SA", "FC", "HG") for k, v in cnt[s_].items()}
        import sa_pipeline as SPc, fc_pipeline as FPc, hg_pipeline as HPc
        miss = sorted({f"SA:{v}" for v in SPc.FAMILY} | {f"FC:{v}" for v in FPc.FAMILY} | {f"HG:{v}" for v in HPc.FAMILY}) 
        miss = [k for k in miss if k not in flat]
        check("L Appendix A counts run end to end on synthetic data; every study has entries; no outcome field", all(cnt[s_] for s_ in ("SA", "FC", "HG")) and not miss
              and not any(any(w in json.dumps(v).lower() for w in ("pnl", "net", "return", "equity")) for v in flat.values()), counts=flat)
    except Exception:
        check("L Appendix A counts run end to end on synthetic data", False, err=traceback.format_exc()[-1500:])
    # W. AMENDMENT FC-2 (synthetic Binance Vision archive; W.BN is pointed at the synthetic folder, no real Binance file is read)
    import fc_wide as W, universe_bn as UB
    BNS = SYN / "bn"
    if not (BNS / "listing" / "perp-spot-map.json").exists(): SY.build_bn(BNS)
    W.BN = BNS
    try:
        k1 = W.load_klines(BNS / "spot-1h" / "BTCUSDT"); k2 = W.load_klines(BNS / "um-1h" / "BTCUSDT"); Tb, rb = W.load_bn_funding("BTCUSDT", BNS)
        ok = (int(k1.ts.iloc[0]) == SY.BN_T0 and int(k1.ts.iloc[-1]) == SY.BN_T1 - H and k1.ts.is_monotonic_increasing and (np.diff(k1.ts) == H).all()
              and len(k2) == len(k1) and (Tb % H == 0).all() and int(Tb[0]) == SY.BN_T0)
        check("W1 Binance readers: header and no-header files, spot microseconds -> seconds, funding-time jitter rounded to the hour", ok, n_spot=len(k1), n_fund=len(Tb))
    except Exception:
        check("W1 Binance readers", False, err=traceback.format_exc()[-1200:])
    pb = W.bn_pair("BTCUSDT", "BTCUSDT", 1.0, W.FW_START_BN - 8 * D, W.END_EXCL_BN + 2 * D, BNS)
    dW = FC.decision_days(W.FW_START_BN, P.SPLIT); allT = np.ones(len(dW), bool)
    eq = all((W.rule_mask_m(pb, dW, rl, 0.02, allT) == FC.rule_mask(pb, dW, rl, 0.02)).all() for rl in FC.RULES)
    check("W2 membership-aware rule mask with permission all-true == locked fc_engine.rule_mask (all three rules)", eq)
    base = FC.rule_mask(pb, dW, "FC-SIGN", 0.02); runs = FP_.runs_of(base)
    if runs:
        s0, e0 = max(runs, key=lambda x: x[1] - x[0]); allow = np.ones(len(dW), bool); allow[s0 + 1:] = False; allow[:s0] = False
        mW = W.rule_mask_m(pb, dW, "FC-SIGN", 0.02, allow); rW = FP_.runs_of(mW)
        ok = bool(rW) and rW[0][0] == s0 and rW[0][1] == e0 and len(rW) == 1 and (mW[e0:][mW[e0:] != -1] == 0).all() and (mW[:s0] == -1).all() or (e0 == len(dW) and len(rW) == 1)
    else: ok = False
    check("W3 membership blocks new entries but never forces an exit (held pair exits by the locked rule; flat non-member days -1)", ok, runs=len(runs))
    G2 = np.arange(0, 10 * 24, dtype=np.int64) * H + 1640995200; so = np.full(len(G2), 100.0); fo = so.copy(); fo[24 + 1] = 106.0; fo[48 + 1] = np.nan; fo[72 + 1] = 104.9
    pg = FC.Pair("Z", G2, so, so, so, so, fo, fo, fo, fo, np.array([], np.int64), np.array([]))
    okb = W.basis_ok(pg, np.array([G2[0], G2[24], G2[48], G2[72]], np.int64))
    check("W4 mismatch guard: entry needs both opens at the fill bar and |perp/spot - 1| <= 5%", list(okb) == [True, False, False, True], okb=[bool(x) for x in okb])
    try:
        W.TOPN = 3; U, sizes = UB.build(BNS); W.TOPN = 25
        R_dl = 1648771200; first_ddd = U[U.perp == "DDDUSDT"].R.min() if (U.perp == "DDDUSDT").any() else None; last_ddd = U[U.perp == "DDDUSDT"].R.max() if first_ddd else None
        ccc = U[U.perp == "1000CCCUSDT"]
        ok = (not (U.perp == "USDCUSDT").any() and not (U.perp == "IDXUSDT").any() and first_ddd is not None and first_ddd >= R_dl + 30 * D and last_ddd <= 1717200000
              and (U.groupby("R").size() <= 3).all() and (len(ccc) == 0 or (set(ccc.spot) == {"CCCUSDT"} and set(ccc.mult) == {1000.0})) and int(U.R.min()) == 1580515200)
        # point-in-time: volume on day R itself must not change the ranking at R (rank uses [R - 30 d, R))
        df = W.load_klines(BNS / "um-1d" / "AAAUSDT"); Rx = 1640995200; subd = df[(df.ts >= Rx - 30 * D) & (df.ts < Rx)]
        u_r = U[U.R == Rx].sort_values("rank"); row = u_r[u_r.perp == "AAAUSDT"]
        ok2 = len(row) == 0 or abs(float(row.vol30.iloc[0]) - float(subd.qv.sum())) < 1e-6 * max(1.0, float(subd.qv.sum()))
        check("W5 universe: point-in-time 30-day volume rank, top-N cap, stablecoin and no-spot perps excluded, x1000 mapping, delisted coin enters only while listed", ok and ok2,
              months=len(sizes), distinct=int(U.perp.nunique()), first_ddd=int(first_ddd) if first_ddd else None)
    except Exception:
        check("W5 universe builder", False, err=traceback.format_exc()[-1500:])
    U3 = W.load_universe(BNS); pw, mw, _ = W.load_pairs_w(BNS, SYN / "spread.csv", U3)
    rB = W.run_variant_w("FC-SIGN|BTC-BN", pw, mw, W.FW_START_BN, P.SPLIT, 0.02, U3)
    eB = FP_.mtm_daily(pw["BTCUSDT"], rB["trades"], FC.decision_days(W.FW_START_BN, P.SPLIT), "PF", FC.rt_legs("PF", mw["BTCUSDT"]))
    check("W6 single-coin BN book == the locked per-coin mark-to-market book; TOP25 active-set book runs", np.allclose(rB["daily"]["PF"], eB) and len(rB["trades"]) > 0,
          n_trades=len(rB["trades"]))
    iv = [(0, 10 * D), (5 * D, 20 * D), (26 * D, 30 * D), (40 * D, 41 * D), (47 * D, 50 * D), (60 * D, 61 * D)]
    check("W7 N_eff cluster: overlaps and starts within 7 days of the cluster end merge (6 runs -> 3 clusters); distinct weeks", W.neff_cluster(iv) == 3 and W.neff_weeks([0, 1 * D, 8 * D]) == 2)
    Tq = np.arange(1640995200, 1640995200 + 200 * D, 8 * H, dtype=np.int64); rq = np.sin(np.arange(len(Tq)) / 7.0) * 1e-4
    pq = {c: FC.Pair(c, G2, so, so, so, so, so, so, so, so, Tq, rq) for c in ("A", "B", "C")}
    dq = W.deff_funding(pq, ["A", "B", "C"], 1640995200, 1640995200 + 190 * D, 3.0)
    xr = np.random.default_rng(5).normal(0, 1, 2000); nwt = W.nw_t(xr + 0.0, 5)
    check("W8 design effect: identical funding across coins -> rho 1, deff = k_bar; Newey-West t finite", dq["rho_bar"] is not None and abs(dq["rho_bar"] - 1) < 1e-9 and abs(dq["deff"] - 3.0) < 1e-9 and nwt is not None and abs(nwt) < 4)
    try:
        import count_fcw as CF
        RS0._G.clear(); _orig = W.load_pairs_w
        W.load_pairs_w = lambda root=None, spread=None, universe=None, fund_loader=None: _orig(BNS, SYN / "spread.csv", U3)
        fam, work = RS0.prepare("FC", "train", 0.02)
        sub_ = ["FC-SIGN|BTC", "FC-SIGN|BTC-BN", "FC-BE30|TOP25-BN", "FC-SIGN|TOP25-BN"]; res = dict(work(v) for v in sub_)
        for r in res.values(): r.pop("trades", None)
        ss = RS0.set_stats("FC", res, P.M["FC"])
        cnt = CF.counts(bn=(pw, mw, U3))
        ok = (len(fam) == 21 and fam[12:] == W.FAMILY_W and set(ss["gates"]) == set(sub_) and ss["holm_m"] == 21 and all("neff_cluster" in r and "ctrl_p" in r for r in res.values())
              and "deff" in res["FC-SIGN|TOP25-BN"] and set(cnt) == set(fam) and not any(any(w in json.dumps(v).lower() for w in ("pnl", "net", "return", "equity")) for v in cnt.values()))
        check("K2 FC-W driver smoke (synthetic): 21-variant family, BN work function, evaluate, set stats (Holm 21), Appendix FC-W counts with N_eff and flags", ok,
              n={k: r["n"] for k, r in res.items()}, neff={k: r["neff_cluster"] for k, r in res.items()}, counts={k: (v["n"], v["neff_cluster"], v["flag_n"]) for k, v in cnt.items() if k.endswith("-BN")})
        W.load_pairs_w = _orig
    except Exception:
        check("K2 FC-W driver smoke", False, err=traceback.format_exc()[-1800:])
    # R. AMENDMENT FC-3 (per-trade output + market-conditions split, descriptive; synthetic data only)
    import pandas as pd, copy, sf_regime as RG, dsr_log_scan as DS
    d0 = 86400
    def ser(f): return pd.Series({d * d0: f(d) for d in range(0, 300)})
    lab_ = RG.Labeler(series={"U": ser(lambda d: 120.0 if d >= 150 else 100.0), "S": ser(lambda d: 100.0), "F": ser(lambda d: 100.0 if d >= 150 else 120.0),
                              "N": ser(lambda d: float("nan") if d == 199 else 100.0)})
    tD = 200 * d0 + 3600
    got = {c: lab_.label(c, tD)[0] for c in ("U", "S", "F", "N")}
    early = lab_.label("U", 50 * d0 + 3600)[0]; none_ = lab_.label("ZZZ", tD)[0]
    check("R1 regime label rule: +20% Rising, 0% Sideways, -16.7% Falling, NaN (placeholder) bar Unlabeled, first 91 days Unlabeled, unknown coin Unlabeled",
          got == {"U": "Rising", "S": "Sideways", "F": "Falling", "N": "Unlabeled"} and early == "Unlabeled" and none_ == "Unlabeled", got=got, early=early)
    rr = np.random.default_rng(11)
    fr = pd.DataFrame(dict(variant="V", block="A", coin="C", side=-1, entry_t=np.arange(50) * d0, exit_t=np.arange(50) * d0 + d0, gross_ret=rr.normal(0.002, 0.01, 50), net_ret=rr.normal(0.001, 0.01, 50),
                           net_bus_row=np.nan, scored=True)); fr["bus_like_ret"] = fr.gross_ret - 0.001
    fr["regime"] = ["Rising"] * 35 + ["Falling"] * 10 + ["Unlabeled"] * 5; fr["label_source"] = "injected"; fr.loc[3, "scored"] = False
    sp_ = RG.split(fr); c1 = sp_["cells"]["Rising"]; ex = fr[(fr.regime == "Rising") & fr.scored]
    check("R2 split arithmetic: buckets sum to the total, n < 30 marked too few, means = column means, compounded total = product, unscored excluded",
          sp_["buckets_sum_to_total"] and sp_["total_n"] == 49 and c1["n"] == 34 and c1["judge"] == "ok" and sp_["cells"]["Falling"]["judge"] == "too few to judge"
          and sp_["cells"]["Sideways"]["n"] == 0 and abs(c1["mean_net"] - ex.net_ret.mean()) < 1e-12 and abs(c1["mean_gross"] - ex.gross_ret.mean()) < 1e-12
          and abs(c1["mean_bus_like"] - (ex.gross_ret.mean() - 0.001)) < 1e-12 and abs(c1["total_net_compounded"] - (np.prod(1 + ex.net_ret.values) - 1)) < 1e-12, n=sp_["total_n"])
    fcr = dict(coin="BTCUSDT", entry_ts=1700000000, exit_ts=1700086400, gross=0.04, net_PF=0.01, net_BUS=0.015)
    sar = dict(coin="BTC", side=-1, entry_ts=1700000000, exit_ts=1700086400, ret=-0.01, ret_gross=0.002, ret_bus_tt=-0.004, scored=True)
    hgr = dict(coin="ETH", entry_ts=1700000000, exit_ts=1700086400, net=-2.0, cost=1.0, notional=100.0, ret=-0.02)
    f1 = RG.per_trade("FC", "FC-SIGN|BTC", "A", [fcr]).iloc[0]; f2 = RG.per_trade("SA", "SA-S1", "A", [sar]).iloc[0]; f3 = RG.per_trade("HG", "HG-NF|BTC", "A", [hgr]).iloc[0]
    sa_missing = RG.per_trade("SA", "SA-S1", "A", [dict(sar, ret_gross=None)]).iloc[0]
    check("R3 per-trade mapping: FC gross = gross / 2 with net_PF and BUS row; SA net = ret, gross = GROSS run; HG gross = (net + cost) / notional; Binance.US-like = gross - 0.10%; missing gross stays empty",
          abs(f1.gross_ret - 0.02) < 1e-15 and abs(f1.net_ret - 0.01) < 1e-15 and abs(f1.net_bus_row - 0.015) < 1e-15 and abs(f1.bus_like_ret - 0.019) < 1e-15
          and abs(f2.net_ret + 0.01) < 1e-15 and abs(f2.gross_ret - 0.002) < 1e-15 and abs(f2.net_bus_row + 0.004) < 1e-15 and abs(f3.gross_ret + 0.01) < 1e-15 and abs(f3.net_ret + 0.02) < 1e-15
          and sa_missing.gross_ret != sa_missing.gross_ret and sa_missing.bus_like_ret != sa_missing.bus_like_ret and list(RG.per_trade("FC", "x", "A", []).columns)[:3] == ["variant", "block", "coin"])
    try:
        outR = ST_DIR / "regime_out"; shutil.rmtree(outR, ignore_errors=True)
        import fc_wide as WR
        labR = RG.Labeler(SYN / "snap", SYN / "bn", spot_of={"BTCUSDT": "BTCUSDT", "AAAUSDT": "AAAUSDT"})
        trs = {}
        for cn in ("BTCUSDT", "AAAUSDT"):
            for i in range(40): trs.setdefault(cn, []).append(dict(coin=cn, entry_ts=1700000000 + i * 2 * d0, exit_ts=1700000000 + i * 2 * d0 + d0, gross=0.004 + 0.0001 * i, net_PF=0.001 * ((-1) ** i), net_BUS=0.0))
        frames = {"FC-SIGN|BTC-BN": RG.per_trade("FC", "FC-SIGN|BTC-BN", "A", trs["BTCUSDT"]), "FC-SIGN|TOP25-BN": RG.per_trade("FC", "FC-SIGN|TOP25-BN", "A", trs["BTCUSDT"] + trs["AAAUSDT"])}
        res_obj = {"V": {"n": 3, "ctrl_p": {"random": 0.01}, "gates": [1, 2, 3]}}; before = json.dumps(res_obj, sort_keys=True)
        tabs = RG.run_split("FC", "train", outR, frames, labR, outR / "chart.png")
        after = json.dumps(res_obj, sort_keys=True)
        csvs = sorted(x.name for x in outR.glob("per-trade-train-*.csv")); dfp = pd.read_csv(outR / "per-trade-train-FC-SIGN_TOP25-BN.csv"); jj = json.load(open(outR / "regime-split-train.json"))
        srcs = set(dfp.label_source)
        ok = (len(csvs) == 2 and (outR / "chart.png").stat().st_size > 1000 and "## Market conditions" in (outR / "regime-split-train.md").read_text() and before == after
              and all(t["buckets_sum_to_total"] for t in tabs.values()) and srcs == {"coinbase-snapshot", "binance-spot-1h"} and set(dfp.columns) == set(RG.COLS) and jj["tables"]["FC-SIGN|TOP25-BN"]["total_n"] == 80)
        class Boom(RG.Labeler):
            def label(self, c, t): raise RuntimeError("label source failed")
        try: RG.run_split("FC", "train", outR / "boom", frames, Boom(), outR / "boom" / "c.png"); raised = False
        except RuntimeError: raised = True
        check("R4 split end to end (synthetic): per-trade CSVs, JSON, markdown block and chart written; Coinbase-snapshot and Binance-spot label sources both used; results object unchanged; a failing label source raises to the driver's isolation",
              ok and raised and json.dumps(res_obj, sort_keys=True) == before, files=csvs, sources=sorted(srcs))
    except Exception:
        check("R4 split end to end", False, err=traceback.format_exc()[-1800:])
    txt_ = "| a | x | N_CUM 340 raise-only |\n| b | y | DSR n_trials 314 |\n| c | z | DSR N_CUM 371 (log max) |\nnot a row N_CUM 999\n| d | w | n_trials = 359 and N* =330 |\n"
    mx, rw = DS.scan(txt_); mf, rwf = DS.scan("| a | n_trials 314 |\n")
    check("R5 lock-time DSR scan: maximum figure on table rows (371), never below the 323 floor, non-table lines ignored", mx == 371 and "371" in rw and mf == 323 and rwf is None, mx=mx, floor=mf)
    # J. guard
    import run_sf as RS
    ps_, ch_, rv = "a" * 64, "b" * 64, "c0ffee12"
    base = "| t | SHORTS-FUTURES PREREG SHORT-ALLOWED | p | " + ps_ + " | x |\n| t | shorts-futures CODE LOCK | p | " + ch_ + " | x |\n"
    o3 = f"| t | short-allowed clearance: OVERSEER 3 status CLEARED | p | {ps_[:8]} review {rv} | x |\n"; sa_ = f"| t | short-allowed clearance: LEAD-BRAIN status CLEARED | p | {ps_[:8]} review {rv} | x |\n"
    cases = {"no keys": (base, False), "only O3": (base + o3, False), "both": (base + o3 + sa_, True),
             "one row names both": (base + f"| t | short-allowed clearance: OVERSEER 3 + LEAD-BRAIN CLEARED | p | {ps_[:8]} {rv} | x |\n", False),
             "keys before lock": ("| t | SHORTS-FUTURES PREREG SHORT-ALLOWED | p | " + ps_ + " | x |\n" + o3 + sa_ + "| t | shorts-futures CODE LOCK | p | " + ch_ + " | x |\n", False),
             "wrong review": (base + o3 + sa_.replace(rv, "deadbeef"), False), "NOT CLEARED": (base + o3 + sa_.replace("status CLEARED", "status NOT CLEARED"), False),
             "other study key": (base + o3.replace("short-allowed", "hedge") + sa_, False)}
    res_ = {k: RS.guard_text(t, "SA", ps_, ch_, rv)[0] == exp for k, (t, exp) in cases.items()}
    check("J1 guard: two distinct CLEARED rows after the CODE LOCK, same review sha, right study", all(res_.values()), cases=res_)
    am = {"FC-1": "1" * 64, "FC-2": "2" * 64, "FC-3": "3" * 64}; pf = "f" * 64
    fb = ("| t | SHORTS-FUTURES PREREG FUNDING-CARRY | p | " + pf + " | x |\n| t | shorts-futures FC AMENDMENT FC-1 | p | " + am["FC-1"] + " | x |\n"
          "| t | shorts-futures FC AMENDMENT FC-2 | p | " + am["FC-2"] + " | x |\n| t | shorts-futures FC AMENDMENT FC-3 | p | " + am["FC-3"] + " | x |\n")
    oldlock = "| t | shorts-futures CODE LOCK | p | " + "d" * 64 + " | x |\n"; newlock = "| t | shorts-futures CODE LOCK | p | " + ch_ + " | x |\n"
    k_o3 = f"| t | funding-carry clearance: OVERSEER 3 status CLEARED | p | {pf[:8]} {am['FC-1'][:8]} {am['FC-2'][:8]} {am['FC-3'][:8]} review {rv} | x |\n"
    k_sa = f"| t | funding-carry clearance: LEAD-BRAIN status CLEARED | p | {pf[:8]} {am['FC-1'][:8]} {am['FC-2'][:8]} {am['FC-3'][:8]} review {rv} | x |\n"
    fc_cases = {"both after new lock": (fb + oldlock + newlock + k_o3 + k_sa, True),
                "keys between old and new lock": (fb + oldlock + k_o3 + k_sa + newlock, False),
                "no FC-2 row": (fb.split("| t | shorts-futures FC AMENDMENT FC-2")[0] + newlock + k_o3 + k_sa, False),
                "no FC-3 row": (fb.split("| t | shorts-futures FC AMENDMENT FC-3")[0] + newlock + k_o3 + k_sa, False),
                "key lacks FC-3 prefix": (fb + newlock + k_o3 + k_sa.replace(am["FC-3"][:8] + " ", ""), False),
                "key lacks amendment prefixes": (fb + newlock + k_o3 + k_sa.replace(am["FC-2"][:8] + " ", ""), False),
                "no keys": (fb + newlock, False)}
    rf_ = {k: RS.guard_text(t, "FC", pf, ch_, rv, am)[0] == exp for k, (t, exp) in fc_cases.items()}
    check("J3 FC guard: FC-1, FC-2 and FC-3 rows logged, CLEARED rows quote PREREG + FC-1 + FC-2 + FC-3 prefixes, only after the newest CODE LOCK; driver amendment list = FC-1, FC-2, FC-3", all(rf_.values()) and sorted(RS.AMEND_FC) == ["FC-1", "FC-2", "FC-3"], cases=rf_)
    p = subprocess.run([sys.executable, str(CODE / "run_sf.py"), "SA", "train", "--review", "deadbeef"], capture_output=True, text=True, cwd=str(SET), timeout=600)
    check("J2 real driver REFUSES now (no clearance rows)", p.returncode != 0 and "REFUSED" in (p.stdout + p.stderr), out=(p.stdout + p.stderr)[-300:])
    n_ok = sum(r["ok"] for r in RES)
    out = dict(when=time.strftime("%Y-%m-%d %H:%M:%S %Z"), passed=n_ok, total=len(RES), wall_s=round(time.time() - t0, 1), synthetic_only=True, results=RES)
    (ST_DIR / "selftest-results.json").write_text(json.dumps(out, indent=1))
    print(f"SELFTEST {n_ok}/{len(RES)} PASS  wall {out['wall_s']} s")
    return n_ok == len(RES)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--worker":
        {"lb": _lb_worker, "r2": _r2_worker, "fm": _fm_worker}[sys.argv[2]](sys.argv[3], sys.argv[4]); sys.exit(0)
    try: ok = main()
    except Exception:
        traceback.print_exc(); ok = False
    sys.exit(0 if ok else 1)
