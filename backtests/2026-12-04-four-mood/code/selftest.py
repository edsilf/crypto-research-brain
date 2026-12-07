"""four-mood synthetic self-test (PREREG section 13). Synthetic data only; never reads data-snapshot prices.
Usage: nice -n 19 taskset -c 6,7 python3 selftest.py [part]   parts: units, lookahead, parity, planted, null, all (default)"""
import sys, os, json, time, math, tempfile
from pathlib import Path
from datetime import datetime, timezone
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import fm_params as PR, fm_regime as RG, fm_engine as EN, fm_stats as ST, fm_pipeline as FP, killswitch as KS, synthetic as SY, fm_report as FR, fm_guardlib as GL
from scipy import stats as sps
CHECKS = []
def check(name, ok, **detail):
    CHECKS.append(dict(name=name, pass_=bool(ok), **{k: (v if not isinstance(v, (np.floating, np.integer)) else v.item()) for k, v in detail.items()}))
    print(("PASS " if ok else "FAIL ") + name, {k: v for k, v in detail.items() if k != "trades"}, flush=True)
def nan_eq(a, b): return bool(np.array_equal(np.isnan(a), np.isnan(b)) and np.allclose(a[~np.isnan(a)], b[~np.isnan(b)], rtol=0, atol=0))

# ---------------- deterministic scenario helpers ----------------
def flat_coin(name="AAA", n=400, start=SY.T0, P=None, path=None):
    i = np.arange(n); c = 100 + 0.05 * np.sin(i / 3) if path is None else path
    o = np.r_[c[0], c[:-1]]; h = np.maximum(o, c) + 0.01; l = np.minimum(o, c) - 0.01
    ts = start + 3600 * i.astype(np.int64)
    return (ts, o, h, l, c, np.ones(n), np.zeros(n, bool))
def coin_obj(native, P, G=None, name="AAA"):
    G = native[0] if G is None else G; return EN.Coin(name, G, *native, P)

def units():
    P = dict(PR.BASE, RISK_CAP=None)      # legacy mechanics scenarios (full-unit sizing); Amendment 4 sizing is tested in amend4()
    # (b) classifier priority
    def lab(T, Pc, rho, DD, BW):
        F = {k: np.array([v], float) for k, v in dict(T=T, P=Pc, rho=rho, DD=DD, BW=BW).items()}; return int(RG.raw_label(F, P)[0])
    cases = [((0, .95, 2, -.2, 5), RG.FREEFALL), ((0, .95, 2, -.05, 5), RG.NERVOUS), ((0, .95, 1, -.05, 5), RG.UNKNOWN), ((1.5, .4, 1, -.05, 5), RG.CALM),
             ((-1.2, .4, 1, -.2, 5), RG.CALM), ((.3, .4, 1, 0, 8), RG.RANGING), ((.3, .4, 1, 0, 12), RG.UNKNOWN), ((.7, .4, 1, 0, 8), RG.UNKNOWN),
             ((1.5, .7, 1, 0, 8), RG.UNKNOWN), ((np.nan, .4, 1, 0, 8), RG.UNKNOWN), ((1.0, .5, 1.49, 0, 8), RG.CALM), ((.5, .5, 1, 0, 10), RG.RANGING),
             ((2, .9, 1, -.1, 5), RG.FREEFALL), ((2, .89, 1.5, -.3, 5), RG.NERVOUS)]
    bad = [(c, e, lab(*c)) for c, e in cases if lab(*c) != e]
    check("b_classifier_priority_and_boundaries", not bad, n_cases=len(cases), mismatches=str(bad))
    # (c) hysteresis
    C, R, N, F, U = RG.CALM, RG.RANGING, RG.NERVOUS, RG.FREEFALL, RG.UNKNOWN
    raw = np.array([C, C, C, R, C, C, R, R, C, R, R, R], np.int8); exp = [U, U, C, C, C, C, C, C, C, C, C, R]
    ok1 = list(RG.hysteresis(raw, 3)) == exp
    labs = [U, C, R, N, F]; ok2 = True; tested = 0
    for x in labs:
        for y in labs:
            if x == y: continue
            for k_noise in (1, 2, 3):
                seq = np.array([x] * 5 + [y] * k_noise + [x] * 3, np.int8); h = RG.hysteresis(seq, 3); tested += 1
                flipped = (h == y).any() if y != U or x == U else (h[5:5 + k_noise] == U).any() and k_noise >= 3
                want = k_noise >= 3
                if x == U and y != U: flipped = (h[5:] == y).any()
                if bool(flipped) != want: ok2 = False
    check("c_hysteresis_noisy_bars_never_flip_three_do", ok1 and ok2, sequence_ok=ok1, transitions_tested=tested)
    # features vs manual
    nat = SY.gen_coin(5, 4000, True); ts, o, h, l, c, v, ph = nat; Fz = RG.features(ts, o, h, l, c, P); i = 3500
    lc = np.log(c[i - 167:i + 1]); x = np.arange(168); b = np.polyfit(x, lc, 1)[0]; s = np.std(np.diff(lc), ddof=1)
    A = Fz["A"]; Pm = (A[i - 2159:i] < A[i]).sum() / 2159
    man = dict(T=b * math.sqrt(168) / s, P=Pm, rho=A[i] / A[i - 24], DD=c[i] / h[i - 479:i + 1].max() - 1, BW=(h[i - 71:i + 1].max() - l[i - 71:i + 1].min()) / Fz["atr"][i])
    diffs = {k: abs(Fz[k][i] - man[k]) for k in man}
    check("b_features_equal_manual_formulas", all(d < 1e-9 for d in diffs.values()), max_abs_diff=max(diffs.values()))
    # (d) kill switch unit tests
    P2 = dict(P); ks = KS.KillSwitch(dict(P, K_DAILY=0.99), 1000.0); t0 = int(datetime(2026, 6, 1, 7, tzinfo=timezone.utc).timestamp())
    ks.on_close(0, t0 + 3600, 1000); ks.on_close(1, t0 + 7200, 1100); ks.on_close(2, t0 + 10800, 1100 * 0.85 + 1e-9)
    a1 = not ks.flatten
    ks.on_close(3, t0 + 14400, 935.0); a2 = ks.flatten and ks.k1_until == 3 + 720
    ok_h = ks.can_enter(723, t0 + 723 * 3600, 0, 935.0)[0] is False; ks.flatten = False
    r = ks.can_enter(724, t0 + 724 * 3600, 0, 935.0); ok_r = r[0] and ks.peak == 935.0
    check("d_K1_drawdown_15pct_halt_720_bars_and_peak_reset", a1 and a2 and ok_h and ok_r, no_trigger_above=a1, trigger_at_085=a2, halted_at_720=ok_h, resumed_721_peak_reset=ok_r)
    # K2 across DST (2026-03-08 Denver spring forward; 2026-11-01 fall back)
    m8 = int(datetime(2026, 3, 8, 7, tzinfo=timezone.utc).timestamp()); m9 = int(datetime(2026, 3, 9, 6, tzinfo=timezone.utc).timestamp())
    dd = [str(KS.denver_day(m9)), str(KS.denver_day(m9 + 3600)), str(KS.denver_day(m8)), str(KS.denver_day(m8 + 3600))]
    f1 = int(datetime(2026, 11, 2, 7, tzinfo=timezone.utc).timestamp()); dd2 = [str(KS.denver_day(f1)), str(KS.denver_day(f1 + 3600))]
    okd = dd == ["2026-03-08", "2026-03-09", "2026-03-07", "2026-03-08"] and dd2 == ["2026-11-01", "2026-11-02"]
    ks = KS.KillSwitch(P2, 1000.0); ks.on_close(0, m8, 1000.0); ks.on_close(1, m8 + 3600, 990.0); ks.on_close(2, m8 + 7200, 985.0)
    nt = not ks.flatten; ks.on_close(3, m8 + 10800, 980.0); trig = ks.flatten; ks.flatten = False
    same = ks.can_enter(4, m8 + 4 * 3600, 0, 980.0)[1] == "K2_halt"; nxt = ks.can_enter(30, m9, 0, 980.0)[0]
    # fall-back day (2026-11-01, 25-hour Denver day): same thresholds
    f0 = int(datetime(2026, 11, 1, 6, tzinfo=timezone.utc).timestamp()); ksf = KS.KillSwitch(P2, 1000.0); ksf.on_close(0, f0, 1000.0)
    ksf.on_close(1, f0 + 3600, 985.0); ntf = not ksf.flatten; ksf.on_close(2, f0 + 7200, 980.0); trf = ksf.flatten
    check("d_K2_daily_loss_2pct_until_next_denver_day_DST", P2["K_DAILY"] == 0.02 and okd and nt and trig and same and nxt and ntf and trf, k_daily=P2["K_DAILY"], denver_days=dd + dd2,
          no_trigger_at_0985=nt, trigger_at_098=trig, blocked_same_day=same, open_next_day=nxt, fallback_day_no_trigger_0985=ntf, fallback_day_trigger_098=trf)
    ks = KS.KillSwitch(P2, 1000.0); ks.on_trade_closed(10, -1); ks.on_trade_closed(11, -1); ks.on_trade_closed(12, 5); ks.on_trade_closed(13, -1); ks.on_trade_closed(14, -1)
    nopause = ks.pause_until == -1; ks.on_trade_closed(15, -2); p = ks.pause_until == 39 and ks.streak == 0
    okp = ks.can_enter(39, t0, 0, 1000)[1] == "K3_pause" and ks.can_enter(40, t0, 0, 1000)[0]
    check("d_K3_three_losses_pause_24_bars_streak_reset", nopause and p and okp, win_resets=nopause, pause_set=p, blocked_then_open=okp)
    check("d_K4_cap_three_open", KS.KillSwitch(P2, 1000.0).can_enter(5, t0, 3, 1000)[1] == "K4_cap" and KS.KillSwitch(P2, 1000.0).can_enter(5, t0, 2, 1000)[0])
    # (e)(f)(g) engine scenarios
    nat = flat_coin(); co = coin_obj(nat, P); n = len(nat[0])
    P3 = dict(P, HOLD_C=10, STOP_C=1e6, TRAIL_C=1e6); it = np.zeros(n, np.int8); it[100] = 1; it[112] = 1; it[120] = 1
    res = {}
    for row in PR.ROWS:
        r = EN.run_book([co], P3, row, int(co.G[0]), int(co.G[-1]), intent_override={"AAA": it}); res[row] = r
    tr = res["KRK_PF"]["trades"]; ok_cd = res["KRK_PF"]["skips"].get("cooldown", 0) == 1 and [t["entry_g"] for t in tr] == [101, 121]
    errs = []
    for row in PR.ROWS:
        t = res[row]["trades"][0]; c = PR.rt("AAA", row) / 2 if row not in ("KRK_PF", "KRK_PF_2X", "KRK_PF_2X_D1", "KRK_MAKER") else None
        crt = {"KRK_PF": max(0.016, 0.007), "KRK_PF_2X": 0.032, "KRK_PF_2X_D1": 0.032, "KRK_MAKER": 0.008, "HL_TT": 0.0009, "HL_MM": 0.0003, "BUS_TT": 0.0004, "BUS_TT_2X": 0.0008, "GROSS": 0.0}[row] / 2
        g0 = 101 + PR.delay_of(row); E = nat[1][g0]; X = nat[1][g0 + 10]; N = 1000.0 / (1 + crt); u = N / E
        hand = u * (X - E) - crt * N - crt * u * X
        errs.append((row, t["entry_g"] == g0, t["reason"], abs(t["net"] - hand)))
    okc = all(e[1] and e[2] == "time" and e[3] < 1e-9 for e in errs)
    check("f_cost_arithmetic_every_row_equals_hand_value", okc, detail=str([(e[0], e[2], float(e[3])) for e in errs]), note="AAA has no Kraken measurement -> fee-only RT (PREREG: lower bound)")
    bus_btc = PR.rt("BTC", "BUS_TT"); bus_eth = PR.rt("ETH", "BUS_TT"); bus_sol = PR.rt("SOL", "BUS_TT")
    check("f_BUS_TT_is_4bps_plus_measured_Kraken_RT_and_2X_is_double",
          abs(bus_btc - 0.00096828) < 1e-15 and abs(bus_eth - 0.00065796) < 1e-15 and abs(bus_sol - 0.00069840) < 1e-15
          and abs(PR.rt("BTC", "BUS_TT_2X") - 2 * bus_btc) < 1e-15 and abs(PR.rt("AAA", "BUS_TT") - 0.0004) < 1e-15
          and abs(PR.rt("BTC", "KRK_PF") - (0.016 + 0.00056828)) < 1e-15,
          bus=dict(BTC=bus_btc, ETH=bus_eth, SOL=bus_sol, AAA=PR.rt("AAA", "BUS_TT")))
    check("g_one_bar_delay_shifts_fill_by_one_bar", res["KRK_PF_2X_D1"]["trades"][0]["entry_g"] == res["KRK_PF_2X"]["trades"][0]["entry_g"] + 1)
    check("e_cooldown_6_bars_after_exit", ok_cd, entries=[t["entry_g"] for t in tr])
    sc = [EN.scan(95, None, 94, 96, 93) == (94, "stop_gap"), EN.scan(95, 110, 100, 111, 94) == (95, "stop"), EN.scan(95, 110, 111, 112, 100) == (111, "target_gap"),
          EN.scan(95, 110, 100, 111, 96) == (110, "target"), EN.scan(95, 110, 100, 105, 96) == (None, None)]
    check("e_scan_gap_through_and_stop_before_target", all(sc), cases=sc)
    up = np.r_[np.full(100, 100.0), np.linspace(100, 120, 60), np.linspace(120, 100, 40), np.full(100, 100.0)]
    nat2 = flat_coin(n=len(up), path=up + 0.02 * np.sin(np.arange(len(up)))); co2 = coin_obj(nat2, P); it2 = np.zeros(len(up), np.int8); it2[105] = 1
    r = EN.run_book([co2], P, "GROSS", int(co2.G[0]), int(co2.G[-1]), intent_override={"AAA": it2}); t = r["trades"][0]
    atr = co2.F["atr"][105]; hh = nat2[2][106:t["exit_g"]].max(); exp_stop = hh - 3.0 * atr
    okt = t["reason"] in ("stop", "stop_gap") and t["X"] > t["stop0"] and abs(t["X"] - min(exp_stop, nat2[1][t["exit_g"]])) < 1e-9
    check("e_trailing_stop_ratchets_up_and_fills_at_trail", okt, exit_reason=t["reason"], exit=t["X"], initial_stop=t["stop0"], expected_trail=exp_stop)
    it3 = np.zeros(len(up), np.int8); it3[159] = 2
    r = EN.run_book([co2], P, "GROSS", int(co2.G[0]), int(co2.G[-1]), intent_override={"AAA": it3})
    check("e_range_fill_outside_bracket_skipped", r["skips"].get("fill_outside_bracket", 0) == 1 and not r["trades"], skips=r["skips"])
    nat3 = list(flat_coin()); nat3[6] = nat3[6].copy(); nat3[6][100] = True; co3 = coin_obj(tuple(nat3), P)
    r = EN.run_book([co3], P3, "GROSS", int(co3.G[0]), int(co3.G[-1]), intent_override={"AAA": it})
    nat4 = list(flat_coin()); nat4[6] = nat4[6].copy(); nat4[6][99] = True; co4 = coin_obj(tuple(nat4), P)
    r4 = EN.run_book([co4], P3, "GROSS", int(co4.G[0]), int(co4.G[-1]), intent_override={"AAA": it})
    check("d_K5_stale_placeholder_bar_blocks_entry", r["skips"].get("K5_stale", 0) == 1 and r4["skips"].get("K5_stale", 0) == 1 and r["trades"][0]["entry_g"] != 101,
          skips_signal_bar=r["skips"], skips_prior_bar=r4["skips"])
    # engine-level K1 and K2 and K4
    dn = np.r_[np.full(120, 100.0), np.linspace(100, 78, 60), np.full(1100, 78.0)]
    nat5 = flat_coin(n=len(dn), path=dn + 0.01 * np.sin(np.arange(len(dn)))); co5 = coin_obj(nat5, P)
    it5 = np.zeros(len(dn), np.int8); it5[110] = 1; it5[200:1200:5] = 1
    P5 = dict(P, STOP_C=1e6, TRAIL_C=1e6, HOLD_C=5000, K_DAILY=0.99)
    r = EN.run_book([co5], P5, "GROSS", int(co5.G[0]), int(co5.G[-1]), intent_override={"AAA": it5})
    k1 = [e for e in r["events"] if e[0] == "K1_drawdown"]; t0r = r["trades"][0]
    trig_g = int((k1[0][1] - 3600 - co5.G[0]) // 3600) if k1 else None
    nxt = [t["entry_g"] for t in r["trades"][1:]]
    okk1 = bool(k1) and t0r["reason"] == "kill_flatten" and t0r["exit_g"] == trig_g + 1 and (not nxt or min(nxt) > trig_g + 720)
    check("d_K1_engine_flatten_next_open_no_entry_720_bars", okk1, trigger_bar=trig_g, flatten_bar=t0r["exit_g"], next_entry=(min(nxt) if nxt else None))
    P6 = dict(P, STOP_C=1e6, TRAIL_C=1e6, HOLD_C=5000)
    dn6 = np.r_[np.full(130, 100.0), np.linspace(100, 95, 4), np.full(200, 95.0)]
    nat6 = flat_coin(n=len(dn6), path=dn6 + 0.01 * np.sin(np.arange(len(dn6)))); co6 = coin_obj(nat6, P); it6 = np.zeros(len(dn6), np.int8); it6[125] = 1; it6[140:300:3] = 1
    r = EN.run_book([co6], P6, "GROSS", int(co6.G[0]), int(co6.G[-1]), intent_override={"AAA": it6})
    k2 = [e for e in r["events"] if e[0] == "K2_daily_loss"]
    if k2:
        hday = KS.denver_day(k2[0][1]); later = [t for t in r["trades"][1:]] + r["censored"]
        ok2e = r["trades"][0]["reason"] == "kill_flatten" and all(KS.fill_day(t["entry_ts"]) != hday for t in later) and len(later) > 0
    else: ok2e = False
    check("d_K2_engine_flatten_and_no_entry_same_denver_day", ok2e, events=len(k2))
    G = flat_coin()[0]; cs = [coin_obj(flat_coin(name=nm), P, G, nm) for nm in ("AAA", "BBB", "CCC", "DDD")]
    ov = {c.name: np.where(np.arange(len(G)) == 100, 1, 0).astype(np.int8) for c in cs}
    r = EN.run_book(cs, dict(P, HOLD_C=10, STOP_C=1e6, TRAIL_C=1e6), "GROSS", int(G[0]), int(G[-1]), unit_frac=1 / 3, intent_override=ov)
    check("d_K4_engine_max_three_open_alphabetical", sorted(t["coin"] for t in r["trades"]) == ["AAA", "BBB", "CCC"] and r["skips"].get("K4_cap", 0) == 1, skips=r["skips"])

def lookahead():
    P = dict(PR.BASE); nat = SY.gen_coin(77, 30000, True); ts = nat[0]; bad = []
    for k in (12000, 20000, 27000):
        alt = SY.gen_coin(78, 30000, False); pert = list(nat)
        for j in (1, 2, 3, 4):
            x = nat[j].copy(); x[k + 1:] = alt[j][k + 1:] * (nat[4][k] / alt[4][k]); pert[j] = x
        pert[5] = nat[5].copy(); pert[5][k + 1:] = alt[5][k + 1:]
        A = coin_obj(nat, P); B = coin_obj(tuple(pert), P)
        for key in A.F:
            if not nan_eq(A.F[key][:k + 1], B.F[key][:k + 1]): bad.append((k, "F." + key))
        for key in ("raw", "conf", "intent_base"):
            if not np.array_equal(getattr(A, key)[:k + 1], getattr(B, key)[:k + 1]): bad.append((k, key))
        for v in PR.FM_VARIANTS:
            ra = EN.run_book([A], P, "KRK_PF", int(ts[0]), int(ts[-1]), subs=PR.FM_VARIANTS[v]); rb = EN.run_book([B], P, "KRK_PF", int(ts[0]), int(ts[-1]), subs=PR.FM_VARIANTS[v])
            ta = [(t["entry_g"], t["exit_g"], round(t["net"], 12)) for t in ra["trades"] if t["exit_g"] <= k]
            tb = [(t["entry_g"], t["exit_g"], round(t["net"], 12)) for t in rb["trades"] if t["exit_g"] <= k]
            ha = [e for tc, e in ra["hourly"] if tc <= ts[k]]; hb = [e for tc, e in rb["hourly"] if tc <= ts[k]]
            if ta != tb or ha != hb: bad.append((k, v))
        fa = EN.run_rfhold([A], P, "KRK_PF", int(ts[0]), int(ts[-1])); fb = EN.run_rfhold([B], P, "KRK_PF", int(ts[0]), int(ts[-1]))
        if [e for tc, e in fa["hourly"] if tc <= ts[k]] != [e for tc, e in fb["hourly"] if tc <= ts[k]]: bad.append((k, "RF-HOLD"))
        PS = dict(P, **PR.SOURCE_AS_WRITTEN); sa = EN.run_book([A], PS, "KRK_PF", int(ts[0]), int(ts[-1])); sb = EN.run_book([B], PS, "KRK_PF", int(ts[0]), int(ts[-1]))
        ta = [(t["entry_g"], t["exit_g"], round(t["net"], 12)) for t in sa["trades"] if t["exit_g"] <= k]; tb = [(t["entry_g"], t["exit_g"], round(t["net"], 12)) for t in sb["trades"] if t["exit_g"] <= k]
        if ta != tb or [e for tc, e in sa["hourly"] if tc <= ts[k]] != [e for tc, e in sb["hourly"] if tc <= ts[k]]: bad.append((k, "FM-FULL source-as-written"))
    check("a_no_lookahead_perturb_after_k_leaves_past_unchanged", not bad, ks=[12000, 20000, 27000], arrays_and_variants_checked="features, raw, conf, intents, FM-FULL/CALM/RANGE/NERV trades+hourly equity (0.5% sizing, 2% K2, R:R rule on), RF-HOLD hourly equity, FM-FULL source-as-written book trades+hourly equity", mismatches=str(bad))

def parity():
    import importlib
    tmp = Path(tempfile.mkdtemp(prefix="fm_parity_")); sys.path.insert(0, "<brain-root>/backtests/lookback-2026")
    os.environ["LB_DATA"] = str(tmp); os.environ["LB_RUN_START"] = "2017-01-01"
    import lookback as L0
    assert __import__("hashlib").sha256(open(L0.__file__, "rb").read()).hexdigest() == "355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657"
    import fm_s1s2 as S; S.DATA = tmp; S.set_universe(L0.UNIVERSE)
    names = L0.UNIVERSE[:12]; (tmp / "1h").mkdir(); (tmp / "1d").mkdir(); start = 1514764800
    for k, nm in enumerate(names):
        ts, o, h, l, c, v, ph = SY.gen_coin(500 + k, 30000, True, start=start)
        df = pd.DataFrame(dict(ts=ts, o=o, h=h, l=l, c=c, v=v, placeholder=ph)); df.to_parquet(tmp / "1h" / f"{nm}.parquet", index=False)
        df["day"] = df.ts // 86400 * 86400
        dd = df.groupby("day").agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum"), n=("o", "size")).reset_index()
        dd = dd[dd.n == 24].rename(columns={"day": "ts"}).drop(columns="n"); dd["placeholder"] = False; dd.to_parquet(tmp / "1d" / f"{nm}.parquet", index=False)
    d0 = L0.s1_signals(); d1 = S.s1_signals()
    sig_ok = all(d0[k]["sig"] == d1[k]["sig"] for k in d0) and set(d0) == set(d1)
    a, b = start + 400 * 3600, start + 9000 * 3600
    key = lambda bk: [(t["sym"], t["side"], t["entry_ts"], t["exit_ts"], round(t["entry"], 10), round(t["exit"], 10), round(t["net_usd"], 9)) for t in bk.closed]
    b0, _, _ = L0.run_s1(d0, a, b, "pf"); b1, _, _ = S.run_s1(d1, a, b, "pf")
    S.FILTER = lambda s, t: (True, 1.0); b2, _, _ = S.run_s1(d1, a, b, "pf"); S.FILTER = lambda s, t: (False, 1.0); b3, _, _ = S.run_s1(d1, a, b, "pf"); S.FILTER = None
    s1ok = key(b0) == key(b1) == key(b2) and len(b0.closed) > 0 and len(b3.closed) == 0
    e0 = L0.s2_data(); e1 = S.s2_data(); a2, b2_ = start + 400 * 86400 + 86400 * 3, start + 1240 * 86400
    c0, *_ = L0.run_s2(e0, a2, b2_, "pf", True); c1, *_ = S.run_s2(e1, a2, b2_, "pf", True)
    S.FILTER = lambda s, t: (True, 1.0); c2, *_ = S.run_s2(e1, a2, b2_, "pf", True); S.FILTER = None
    s2ok = key(c0) == key(c1) == key(c2) and len(c0.closed) > 0
    check("i_S1_copy_reproduces_lookback_exactly_filter_off", sig_ok and s1ok, signals_equal=sig_ok, trades=len(b0.closed), filter_all_false_trades=len(b3.closed))
    check("i_S2_copy_reproduces_lookback_exactly_filter_off", s2ok, trades=len(c0.closed))
    # S1 copy no-lookahead on signals: perturb after bar k
    k = 6000; tmp2 = Path(tempfile.mkdtemp(prefix="fm_parity2_")); (tmp2 / "1h").mkdir()
    for nm in names:
        df = pd.read_parquet(tmp / "1h" / f"{nm}.parquet"); df.loc[k + 1:, ["o", "h", "l", "c"]] *= 1.37; df.to_parquet(tmp2 / "1h" / f"{nm}.parquet", index=False)
    S.DATA = tmp2; d2 = S.s1_signals(); S.DATA = tmp; cut = start + (k + 1) * 3600
    la = all({t: x for t, x in d1[nm]["sig"].items() if t <= cut} == {t: x for t, x in d2[nm]["sig"].items() if t <= cut} for nm in names)
    check("a_S1_copy_signals_no_lookahead", la, k=k)

def planted(B=1000):
    out = {}
    for arm, edge, kappa in (("edge", True, 0.04), ("no_edge", False, 0.04), ("edge_mr", True, 0.15)):
        nat = SY.market(11, edge=edge, kappa=kappa); G = nat["AAA"][0]; FP.UNITS.update({"AAA": ["AAA"], "BASKET": ["AAA", "BBB", "CCC"]})
        ctx = FP.Ctx(nat, G); a, b = int(G[0]), int(G[-1])
        members = ["FM-RANGE|AAA"] if arm == "edge_mr" else ["FM-FULL|BASKET", "FM-CALM|AAA", "RF-HOLD|AAA"]
        for m in members:
            for row in ("HL_TT",):
                run = FP.run_member(ctx, m, PR.BASE, row, a, b); bh = FP.run_bh(ctx.coins(FP.UNITS[m.split("|")[1]], PR.BASE), row, a, b)
                st = FP.summarize(m, run, bh["daily"]); scr = FP.screen(st)
                cn = FP.controls(ctx, m, PR.BASE, a, b, run, st, bh["daily"], 0, B1=B, B2=B, row=row) if (scr or arm == "no_edge") else None
                out[f"{arm}|{m}|{row}"] = dict(trades=st["trades"], mean=st["primary_mean"], t_gate=st["primary_t"], screen=scr, controls=cn)
                print(arm, m, row, out[f"{arm}|{m}|{row}"], flush=True)
    e = out["edge|FM-FULL|BASKET|HL_TT"]; n_ = out["no_edge|FM-FULL|BASKET|HL_TT"]
    def passes(x): return x["screen"] and x["controls"] is not None and x["controls"]["p_rand"] <= 0.05 and x["controls"]["p_shuf"] <= 0.05
    check("h_planted_edge_detected_FM_FULL_BASKET", passes(e) and e["t_gate"] > 3, **{k: v for k, v in e.items()})
    ec = out["edge|FM-CALM|AAA|HL_TT"]; check("h_planted_edge_detected_FM_CALM_single_coin", passes(ec), **ec)
    check("h_no_edge_arm_does_not_pass_FM_FULL_BASKET", not passes(n_), **n_)
    check("h_no_edge_arm_does_not_pass_FM_CALM", not passes(out["no_edge|FM-CALM|AAA|HL_TT"]), **out["no_edge|FM-CALM|AAA|HL_TT"])
    check("h_no_edge_arm_does_not_pass_RF_HOLD", not passes(out["no_edge|RF-HOLD|AAA|HL_TT"]), **out["no_edge|RF-HOLD|AAA|HL_TT"])
    mr = out["edge_mr|FM-RANGE|AAA|HL_TT"]
    check("h_planted_mean_reversion_INFO_FM_RANGE", True, info_only=True, detected=passes(mr), **mr)
    return out

def null(seeds=range(21, 31), B=200):
    rows = []; FP.UNITS.update({"AAA": ["AAA"], "BASKET": ["AAA", "BBB", "CCC"]})
    for sd in seeds:
        nat = SY.market(sd, edge=False); G = nat["AAA"][0]; ctx = FP.Ctx(nat, G); a, b = int(G[0]), int(G[-1])
        for m in ["FM-FULL|AAA", "FM-CALM|AAA", "FM-RANGE|AAA", "FM-NERV|AAA", "FM-FULL|BASKET", "RF-HOLD|AAA"]:
            run = FP.run_member(ctx, m, PR.BASE, "HL_TT", a, b); bh = FP.run_bh(ctx.coins(FP.UNITS[m.split("|")[1]], PR.BASE), "HL_TT", a, b)
            st = FP.summarize(m, run, bh["daily"]); scr = FP.screen(st)
            coins = ctx.coins(FP.UNITS[m.split("|")[1]], PR.BASE)
            if m.startswith("FM") and st["trades"] >= 3:
                rand = ST.matched_random(coins, run["trades"], {c.name: PR.rt(c.name, "HL_TT") for c in coins}, a, b, B, sd); p1 = ST.perm_p(st["primary_mean"], rand)
            else: p1 = None
            p = None
            if scr: p = FP.controls(ctx, m, PR.BASE, a, b, run, st, bh["daily"], 0, B1=B, B2=B, row="HL_TT")["p"]
            rows.append(dict(seed=sd, member=m, trades=st["trades"], t_gate=st["primary_t"], screen=scr, p_rand=p1, p_combined=p, full_pass=bool(scr and p is not None and p <= 0.05)))
            print(rows[-1], flush=True)
    ps = np.array([r["p_rand"] for r in rows if r["p_rand"] is not None]); tg = [r["t_gate"] for r in rows if r["t_gate"] is not None]
    fp = sum(r["full_pass"] for r in rows); n3 = sum(1 for t in tg if t > 3)
    ks = sps.kstest(ps, "uniform") if len(ps) > 5 else None
    check("h_null_multi_seed_false_positive_rate", fp == 0, cells=len(rows), full_passes=fp, t_gate_gt3=n3, t_gate_cells=len(tg),
          theory_t_gt3_one_sided=float(sps.norm.sf(3)), p_rand_n=len(ps), p_rand_share_le_005=(float((ps <= 0.05).mean()) if len(ps) else None),
          p_rand_ks_uniform_p=(float(ks.pvalue) if ks else None), note="C1 p on driftless data with a regime-selected entry set; KS reported as information")
    return rows

def driver():
    """smoke test of run_fourmood.evaluate_block + aggregate on SYNTHETIC data named like the real universe (guard not involved)."""
    import run_fourmood as RF, fm_s1s2 as S
    names = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE","NEAR","FIL","ETC","APT","HBAR","SHIB","SUI","BONK","WIF","TRUMP","PEPE"]
    tmp = Path(tempfile.mkdtemp(prefix="fm_driver_")); (tmp / "1h").mkdir(); (tmp / "1d").mkdir(); start = 1514764800; native = {}
    for k, nm in enumerate(names):
        ts, o, h, l, c, v, ph = SY.gen_coin(900 + k, 14000, k % 2 == 0, start=start); native[nm] = (ts, o, h, l, c, v, ph)
        df = pd.DataFrame(dict(ts=ts, o=o, h=h, l=l, c=c, v=v, placeholder=ph)); df.to_parquet(tmp / "1h" / f"{nm}.parquet", index=False)
        df["day"] = df.ts // 86400 * 86400
        dd = df.groupby("day").agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum"), n=("o", "size")).reset_index()
        dd = dd[dd.n == 24].rename(columns={"day": "ts"}).drop(columns="n"); dd["placeholder"] = False; dd.to_parquet(tmp / "1d" / f"{nm}.parquet", index=False)
    S.DATA = tmp; S.set_universe(names); s2d = S.s2_data(); S.set_universe(["BTC", "ETH", "SOL"]); s1d = S.s1_signals()
    G = native["BTC"][0]; ctx = FP.Ctx(native, G, S, s1d, s2d, names)
    a, b = int(G[0]) + 3000 * 3600, int(G[-1])
    res = RF.evaluate_block(ctx, "train", a, b, tmp / "out", B1=20, B2=20, log=lambda s_: None); agg = RF.aggregate(res, "train")
    ok = len(res) == 25 and len(agg["members"]) == 25 and all(set(r["rows"]) == set(PR.ROWS) for r in res.values()) and agg["m"] == 25
    rep_ok = all("report" in r and "loss_days_2pct" in r["report"] for r in res.values())
    fm = [m for m in res if m.split("|")[0] in PR.FM_VARIANTS]
    saw_ok = len(fm) == 16 and all(res[m]["report"]["source_as_written"]["label"] == PR.SAW_LABEL and res[m]["report"]["source_as_written"]["gate"] is None
                                   and res[m]["report"]["source_as_written"]["holm"] is None and set(res[m]["report"]["source_as_written"]["rows"]) == {"KRK_PF", "KRK_PF_2X_D1", "GROSS"} for m in fm)
    saw_ok = saw_ok and not any("source_as_written" in res[m]["report"] for m in res if m not in fm) and len(agg["members"]) == 25
    rep_ok = rep_ok and all("side_split" in res[m]["report"] for m in res if m.startswith("S1+RF")) and all("rf_extremes" in res[m]["report"] for m in res if m.split("|")[0] == "RF-HOLD")
    rep_ok = rep_ok and all("entry_risk" in res[m]["report"] and "r_multiples" in res[m]["report"] for m in fm)
    nc_ok = all(agg["members"][m]["holm_p"] >= 1.0 - 1e-12 and agg["members"][m]["verdict"].startswith(PR.NON_COMPLIANT_LABEL) for m in agg["members"] if m.split("|")[0] == "RF-HOLD")
    FR.write_md(tmp / "results-train.md", "train (synthetic smoke)", agg, res, RF.LABELS); md = (tmp / "results-train.md").read_text()
    vl = [l for l in md.split("## Team-limit book")[0].splitlines() if l.startswith("| ") and not l.startswith("| member") and not l.startswith("|---")]
    sbs = [l for l in md.split("## Team-limit book")[1].splitlines() if l.startswith("| ") and not l.startswith("| member") and not l.startswith("|---")] if "## Team-limit book" in md else []
    md_ok = len(vl) == 25 and all(all(str(v) in l for v in RF.LABELS.values()) for l in vl) and len(sbs) == 16 and "source as written, not team limits" in md
    s2n = res["S2+RF|U27"]["rows"]["KRK_PF"]["trades"]; s1n = res["S1+RF|BTC"]["rows"]["KRK_PF"]["trades"]
    check("j_driver_smoke_synthetic_25_members_9_rows_holm_m25_reports_both_books", ok and rep_ok and saw_ok and nc_ok and md_ok and agg["n_trials_cum_gate"] >= 314, s1rf_btc_trades=s1n, s2rf_trades=s2n,
          reports_present=rep_ok, source_as_written_on_16_FM_members_no_gate_no_holm=saw_ok, rf_hold_p1_and_noncompliant_label=nc_ok, md_verdict_lines_all_labels_and_side_by_side=md_ok,
          n_md_verdict_lines=len(vl), n_side_by_side_lines=len(sbs), n_trials_cum_gate=agg["n_trials_cum_gate"], effective_trials=agg["effective_trials"],
          verdicts={m: x["verdict"] for m, x in list(agg["members"].items())[:6]}, screen_passes=sum(r["screen_pass"] for r in res.values()))

def plateau_part():
    """G7/G8/G10 machinery on the planted-edge and no-edge synthetic markets (FM-CALM|AAA, row HL_TT)."""
    FP.UNITS.update({"AAA": ["AAA"], "BASKET": ["AAA", "BBB", "CCC"]}); out = {}
    for arm, edge in (("edge", True), ("no_edge", False)):
        nat = SY.market(11, edge=edge); G = nat["AAA"][0]; ctx = FP.Ctx(nat, G); a, b = int(G[0]), int(G[-1])
        m = "FM-CALM|AAA"; run = FP.run_member(ctx, m, PR.BASE, "HL_TT", a, b); bh = FP.run_bh(ctx.coins(["AAA"], PR.BASE), "HL_TT", a, b)
        st = FP.summarize(m, run, bh["daily"]); r = FP.plateau_wf_pbo(ctx, m, a, b, st, bh["daily"], row="HL_TT")
        out[arm] = dict(base_t=st["primary_t"], n_configs=r["plateau"].get("n_configs"), plateau_pass=r["plateau"]["pass_"], median_t=r["plateau"].get("median_t"),
                        wf_pass=r["walk_forward"]["pass_"], wf_oos_t=r["walk_forward"]["oos_t"], pbo=r["pbo"].get("pbo"))
        print(arm, out[arm], flush=True)
    ok = out["edge"]["n_configs"] == 30 and out["edge"]["plateau_pass"] and out["edge"]["wf_pass"] and not (out["no_edge"]["plateau_pass"] and out["no_edge"]["wf_pass"])
    check("k_plateau_walkforward_pbo_machinery_edge_vs_no_edge", ok, **{f"{k}_{kk}": vv for k, v in out.items() for kk, vv in v.items()})

def amend4():
    """Amendment 4 checks (items 1, 2, 3, 5, 6, 7, 8, 9). Synthetic data only."""
    P = dict(PR.BASE)
    # item 1
    check("A4_1_K_DAILY_binding_2pct_and_3pct_sensitivity_only", P["K_DAILY"] == 0.02 and PR.K_DAILY_SENS == 0.03 and PR.K3_LABEL == "kill switch 3%: not the team limit",
          k_daily=P["K_DAILY"], sens=PR.K_DAILY_SENS)
    # engine-level K2 at 2%: a 1.9% day-loss does not flatten, a 2.1% day-loss does (risk cap off so equity moves by the full price move)
    def k2_case_p(drop, PB):
        path = np.r_[np.full(130, 100.0), np.full(3, 100.0 * (1 - drop)), np.full(60, 100.0 * (1 - drop))]
        nat = flat_coin(n=len(path), path=path); co = coin_obj(nat, PB); it = np.zeros(len(path), np.int8); it[127] = 1
        r = EN.run_book([co], dict(PB, RISK_CAP=None, STOP_C=1e6, TRAIL_C=1e6, HOLD_C=5000), "GROSS", int(co.G[0]), int(co.G[-1]), intent_override={"AAA": it})
        return r["events"], r
    def k2_case(drop): return [e for e in k2_case_p(drop, P)[0] if e[0] == "K2_daily_loss"]
    e19 = k2_case(0.019); e21 = k2_case(0.021)
    check("A4_1_engine_K2_no_flatten_at_1p9pct_flatten_at_2p1pct", (not e19) and bool(e21), events_1p9=len(e19), events_2p1=len(e21))
    # item 2: 0.5% risk sizing
    n = 400; path = np.full(n, 100.0); nat = flat_coin(n=n, path=path); co = coin_obj(nat, P); atr = co.F["atr"]
    it = np.zeros(n, np.int8); it[200] = 1
    for stopc, label in ((2.0, "cap_not_binding"), (500.0, "cap_binding")):
        PP = dict(P, STOP_C=stopc, TRAIL_C=1e6, HOLD_C=5)
        r = EN.run_book([co], PP, "KRK_PF", int(co.G[0]), int(co.G[-1]), intent_override={"AAA": it}); t = r["trades"][0]
        E = nat[1][201]; sf = PP["STOP_C"] * atr[200] / E; c = PR.rt("AAA", "KRK_PF") / 2
        exp = min(1000.0, 0.005 * 1000.0 / sf, 1000.0 / (1 + c))
        check(f"A4_2_risk_sizing_notional_equals_min_formula_{label}", abs(t["notional"] - exp) < 1e-9 and t["risk_frac"] <= 0.005 + 1e-12,
              notional=t["notional"], expected=exp, stop_fraction=sf, risk_frac=t["risk_frac"], cut=t["risk_cut"], below_unit=t["below_unit"])
    # NERVOUS: half size is a further cap
    itn = np.zeros(n, np.int8); itn[200] = 3; PP = dict(P, STOP_N=0.001, TRAIL_N=1e6, HOLD_N=5)
    t = EN.run_book([co], PP, "KRK_PF", int(co.G[0]), int(co.G[-1]), intent_override={"AAA": itn})["trades"][0]
    check("A4_2_nervous_half_size_still_caps", t["notional"] <= 500.0 + 1e-9 and t["risk_frac"] <= 0.005 + 1e-12, notional=t["notional"], risk_frac=t["risk_frac"])
    # never raises size: with the cap on, every synthetic FM trade notional <= the no-cap notional rule (unit x equity) and risk <= 0.5%
    natm = SY.gen_coin(31, 12000, True); cm = coin_obj(natm, P); rr = EN.run_book([cm], P, "KRK_PF", int(natm[0][0]), int(natm[0][-1]))
    okm = all(t["notional"] <= t["eq_entry"] * (0.5 if t["sub"] == "NERV" else 1.0) + 1e-9 and t["risk_frac"] <= 0.005 + 1e-12 for t in rr["trades"])
    rep = FR.risk_report(rr["trades"])
    check("A4_2_synthetic_book_every_entry_risk_le_0p5pct_and_never_above_unit", okm and len(rr["trades"]) > 10, trades=len(rr["trades"]), **rep)
    # item 3: RANGING R:R at the fill
    co2 = coin_obj(flat_coin(n=n, path=path), P); itr = np.zeros(n, np.int8); itr[200] = 2; res = {}
    for tgt, nm in ((110.0, "rr2p0_enter"), (107.5, "rr1p5_exact_enter"), (107.4999, "rr_just_below_skip"), (106.0, "rr1p2_skip")):
        co2.payload = (lambda sub, i, P_, tg=tgt: (1.0, tg, 95.0))
        r = EN.run_book([co2], dict(P, HOLD_R=5), "GROSS", int(co2.G[0]), int(co2.G[-1]), intent_override={"AAA": itr})
        res[nm] = (len(r["trades"]), r["skips"].get("rr_below_1_5", 0))
    okr = res["rr2p0_enter"] == (1, 0) and res["rr1p5_exact_enter"] == (1, 0) and res["rr_just_below_skip"] == (0, 1) and res["rr1p2_skip"] == (0, 1)
    check("A4_3_ranging_skip_unless_rr_ge_1p5_at_fill", okr, cases=str(res), E=100.0, stop=95.0)
    # source-as-written descriptive book (Lead Brain correction): 3% kill, full equity, no R:R check
    PS = dict(P, **PR.SOURCE_AS_WRITTEN)
    co3 = coin_obj(flat_coin(n=n, path=path), P); co3.payload = (lambda sub, i, P_: (1.0, 106.0, 95.0))
    r_team = EN.run_book([co3], dict(P, HOLD_R=5), "GROSS", int(co3.G[0]), int(co3.G[-1]), intent_override={"AAA": itr})
    r_saw = EN.run_book([co3], dict(PS, HOLD_R=5), "GROSS", int(co3.G[0]), int(co3.G[-1]), intent_override={"AAA": itr})
    PP = dict(PS, STOP_C=500.0, TRAIL_C=1e6, HOLD_C=5); t_saw = EN.run_book([co], PP, "KRK_PF", int(co.G[0]), int(co.G[-1]), intent_override={"AAA": it})["trades"][0]
    full = 1000.0 / (1 + PR.rt("AAA", "KRK_PF") / 2)
    e30 = [e for e in k2_case_p(0.025, PS)[0] if e[0] == "K2_daily_loss"]; e30b = [e for e in k2_case_p(0.031, PS)[0] if e[0] == "K2_daily_loss"]
    ok_saw = (PS["K_DAILY"] == 0.03 and PS["RISK_CAP"] is None and PS["RR_CHECK"] is False and len(r_team["trades"]) == 0 and len(r_saw["trades"]) == 1
              and abs(t_saw["notional"] - full) < 1e-9 and not e30 and bool(e30b) and "source as written, not team limits" in PR.SAW_LABEL)
    check("A4_SAW_source_as_written_book_3pct_full_equity_no_rr_check", ok_saw, rr1p2_team_trades=len(r_team["trades"]), rr1p2_saw_trades=len(r_saw["trades"]),
          saw_notional=t_saw["notional"], full_unit=full, saw_k2_at_2p5pct=len(e30), saw_k2_at_3p1pct=len(e30b))
    # item 5: RF-HOLD keeps O3's label, p = 1 forced, family and m unchanged at 25
    fam = PR.family()
    check("A4_5_family_25_m25_rfhold_noncompliant_label", len(fam) == 25 and PR.M_HOLM == 25 and PR.N_TRIALS == 25 and PR.NON_COMPLIANT == {"RF-HOLD"}
          and PR.NON_COMPLIANT_LABEL == "NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)" and FR.member_labels("RF-HOLD|BTC")[0].startswith(PR.NON_COMPLIANT_LABEL), n=len(fam))
    segs = [dict(ret=x) for x in (0.1, -0.2, 0.05, -0.01)]; ex = FR.rf_extremes(segs, [(0, 1000.0), (1, 1100.0), (2, 880.0), (3, 900.0)])
    check("A4_5_rfhold_worst_p01_segment_and_maxdd", abs(ex["worst_segment_ret"] + 0.2) < 1e-12 and abs(ex["p01_segment_ret"] - float(np.percentile([0.1, -0.2, 0.05, -0.01], 1))) < 1e-12 and abs(ex["max_dd_pct"] + 20.0) < 1e-9, **ex)
    # item 6
    trs = [dict(side="long", ret=0.01, net=1.0), dict(side="long", ret=-0.02, net=-2.0), dict(side="short", ret=0.05, net=5.0)]
    sp = FR.side_split(trs)
    check("A4_6_s1_side_split_and_label_rule", sp["long"]["n"] == 2 and abs(sp["long"]["mean_net_ret"] + 0.005) < 1e-12 and sp["long"]["total_net_usd"] == -1.0 and sp["short"]["n"] == 1
          and FR.s1_label(sp) == "SCREEN (shorts unmeasured)" and FR.s1_label(FR.side_split([dict(side="long", ret=0.01, net=1.0)])) is None, split=str(sp))
    # items 7 + 8: aggregate gates on a fabricated result set (no data)
    import run_fourmood as RF
    rng = np.random.default_rng(5)
    def fake(t, mean=0.01, n=150):
        dr = list(rng.normal(0.002, 0.01, 400))
        row = dict(trades=n, primary_mean=mean, total_net_usd=50.0, primary_t=t, sharpe=2.0, bh=dict(sharpe=0.5))
        return dict(controls=dict(p=0.0001), daily_rets_KRK_PF=dr, rows=dict(KRK_PF=row, KRK_PF_2X_D1=dict(row)), report={})
    res = {m: fake(2.5) for m in fam}; res["FM-FULL|BTC"] = fake(3.5)
    agh = RF.aggregate(res, "holdout", None, train_agg=dict(members={m: dict(verdict=FR.SCREEN_PASS) for m in fam}))
    ok7 = agh["members"]["FM-CALM|BTC"]["gates"]["G3"] is False and agh["members"]["FM-FULL|BTC"]["gates"]["G3"] is True and agh["members"]["RF-HOLD|BTC"]["holm_p"] >= 1 - 1e-12
    check("A4_7_holdout_G3_needs_t_gt_3", ok7, t2p5_G3=agh["members"]["FM-CALM|BTC"]["gates"]["G3"], t3p5_G3=agh["members"]["FM-FULL|BTC"]["gates"]["G3"])
    c1, _ = RF.cum_trials(res, 100); c2, _ = RF.cum_trials(res, 400); c3, e3 = RF.cum_trials({m: dict(r, plateau_configs=[0] * 44) for m, r in res.items()}, None)
    agt = RF.aggregate(res, "train"); x = agt["members"]["FM-FULL|BTC"]
    ok8 = c1 == 314 and c2 == 400 and c3 == 314 - 25 + 25 * 45 and agt["n_trials_cum_gate"] == 314 and "dsr_cum" in x and \
          (x["gates"]["G9"] == bool(x["dsr"] is not None and x["dsr"] >= 0.95 and x["dsr_cum"] is not None and x["dsr_cum"] >= 0.95))
    check("A4_8_DSR_gate_at_m25_and_cumulative_raise_only_floor_314", ok8, cli100=c1, cli400=c2, effective_all45=c3, dsr_m25=x["dsr"], dsr_cum=x["dsr_cum"], G9=x["gates"]["G9"])
    # item 9: loss days and verdict wording
    d = [(0, 1000.0), (1, 980.0), (2, 979.0), (3, 950.0), (4, 960.0)]
    check("A4_9_loss_days_ge_2pct_and_screen_pass_wording", FR.loss_days(d) == 2 and FR.SCREEN_PASS == "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)", loss_days=FR.loss_days(d))
    # item 4: R-multiples on hand cases
    tr4 = [dict(coin="AAA", sub="CALM", E=100.0, X=106.0, stop0=98.0, reason="stop", side="long"), dict(coin="AAA", sub="CALM", E=100.0, X=98.0, stop0=98.0, reason="stop", side="long"),
           dict(coin="AAA", sub="CALM", E=100.0, X=103.0, stop0=98.0, reason="time", side="long")]
    rr4 = FR.r_report(tr4)["CALM"]
    ok4 = abs(rr4["mean_win_R"] - 2.25) < 1e-12 and abs(rr4["mean_loss_R"] + 1.0) < 1e-12 and abs(rr4["payoff_ratio"] - 2.25) < 1e-12 and rr4["exit_share"] == {"stop": 1 / 3, "time": 1 / 3, "trail": 1 / 3} \
          and abs(rr4["median_cost_in_R"] - PR.rt("AAA", "KRK_PF") / 0.02) < 1e-12
    check("A4_4_R_multiples_exit_shares_cost_in_R_hand_values", ok4, **{k: (str(v) if isinstance(v, dict) else v) for k, v in rr4.items()})

def merge():
    """combine selftest-part-*.json into selftest-results.json with the current CODE-HASHES sha"""
    import hashlib
    root = HERE.parent; parts = {}; checks = []
    for nm in ("units", "amend4", "lookahead", "parity", "driver", "plateau", "planted", "null"):
        f = root / f"selftest-part-{nm}.json"; d = json.loads(f.read_text())
        parts[nm] = dict(written=d["written"], elapsed_s=d["elapsed_s"], n=d["n_checks"], n_pass=d["n_pass"]); checks += d["checks"]
    ch = root / "prereg" / "CODE-HASHES.sha256"
    out = dict(code_hashes_sha=hashlib.sha256(ch.read_bytes()).hexdigest(), synthetic_only=True, n_checks=len(checks), n_pass=sum(c["pass_"] for c in checks), parts=parts, checks=checks,
               written=datetime.now().astimezone().isoformat(timespec="seconds"))
    (root / "selftest-results.json").write_text(json.dumps(out, indent=1)); print(f"merged {out['n_pass']}/{out['n_checks']}")

if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"; t0 = time.time(); extra = {}
    if part == "merge": merge(); sys.exit(0)
    if part in ("units", "all"): units()
    if part in ("amend4", "all"): amend4()
    if part in ("lookahead", "all"): lookahead()
    if part in ("parity", "all"): parity()
    if part in ("planted", "all"): extra["planted"] = planted()
    if part in ("null", "all"): extra["null"] = null()
    if part in ("driver", "all"): driver()
    if part in ("plateau", "all"): plateau_part()
    res = dict(part=part, written=datetime.now().astimezone().isoformat(timespec="seconds"), elapsed_s=round(time.time() - t0, 1),
               n_checks=len(CHECKS), n_pass=sum(c["pass_"] for c in CHECKS), checks=CHECKS, extra=extra, synthetic_only=True)
    out = HERE.parent / f"selftest-part-{part}.json"; out.write_text(json.dumps(res, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o)))
    print(f"{res['n_pass']}/{res['n_checks']} checks pass -> {out}")
