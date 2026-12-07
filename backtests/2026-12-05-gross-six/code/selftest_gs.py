#!/usr/bin/env python3
"""GROSS-SIX synthetic self-test (PREREG section 11). SYNTHETIC PRICES ONLY: every price series below is generated here (wc_synthetic.make_coin,
fm_synthetic.gen_coin, hand-made frames) into a temporary folder. pandas.read_parquet is wrapped for the whole run and the test FAILS if any file
under the real snapshots or the lookback data folder is read. Non-price inputs that ARE read for real: the Binance.US fee file and the Kraken
spread CSV (cost rows), PREREG.md / PREREG-LOG.md text (sha / guard checks only; the log is never written).
  nice -n 19 python3 code/selftest_gs.py      -> selftest/selftest-results.json"""
import sys, os, json, time, tempfile, shutil, math, re, stat, io, contextlib
sys.dont_write_bytecode = True
from pathlib import Path
CODE = Path(__file__).resolve().parent; BASE = CODE.parent
if str(CODE) not in sys.path: sys.path.insert(0, str(CODE))
import numpy as np, pandas as pd
import gs_common as GC
CHECKS = []; T0 = time.time()
def check(name, ok, **info):
    CHECKS.append(dict(name=name, pass_=bool(ok), **info)); print(("PASS " if ok else "FAIL ") + name, ("" if ok else json.dumps(info, default=str)[:600]), flush=True)
def raises(fn, *a, exc=Exception, **k):
    try: fn(*a, **k); return False
    except exc: return True
def sysexit_msg(fn, *a, **k):
    try: fn(*a, **k); return None
    except SystemExit as e: return str(e)

# ---------- read guard: no real price file may be read ----------
READS = []; _orig_rp = pd.read_parquet
def _rp(p, *a, **k): READS.append(str(p)); return _orig_rp(p, *a, **k)
pd.read_parquet = _rp
REAL_DIRS = [str(GC.SNAP), str(GC.FM_SNAP), str(GC.LB_DIR / "data"), str(GC.BRAIN / "raw")]

TMP = Path(tempfile.mkdtemp(prefix="gs-selftest-")); LBD = TMP / "lbdata"
def den(y, m, d):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    return int(datetime(y, m, d, tzinfo=ZoneInfo("America/Denver")).timestamp())
A0, A1, B1 = den(2019, 3, 1), den(2020, 1, 1), den(2020, 6, 30)
SYN_BLOCKS = {"A": (A0, A1), "B": (A1, B1), "full": (A0, B1)}
LB_COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "AVAX", "LINK", "DOT", "LTC", "BCH", "UNI"]
U18, U2007 = 1514764800, 1593561600     # 2018-01-01 / 2020-07-01 00:00 UTC

def write_lb(folder, coins, ts1=U2007, seed=7):
    import wc_synthetic as WS
    for tf in ("1h", "1d"): (folder / tf).mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(coins):
        h1, d1 = WS.make_coin(seed * 100 + i, sig_h=0.006, ts0=U18, ts1=ts1)
        h1["placeholder"] = False; d1["placeholder"] = False
        h1.to_parquet(folder / "1h" / f"{c}.parquet", index=False); d1.to_parquet(folder / "1d" / f"{c}.parquet", index=False)

def cost_ok(d, rtf):
    """cost_usd == rt/2 x (entry notional + exit notional), gross matches side and prices, net = gross - cost"""
    if not len(d): return True, 0.0
    xn = d.notional * d.exit_px / d.entry_px; sgn = np.where(d.side == "long", 1.0, -1.0)
    rts = np.array([rtf(c) for c in d.coin]); ec = np.abs(d.cost_usd - rts / 2 * (d.notional + xn)).max()
    eg = np.abs(d.gross_usd - sgn * (xn - d.notional)).max(); en = np.abs(d.net_usd - (d.gross_usd - d.cost_usd)).max()
    m = float(max(ec, eg, en)); return m < 1e-6 * max(1.0, float(d.notional.abs().max())), m

def main():
    import gs_stats as ST, gs_regime as RG, gs_guardlib as GL, gs_controls as CT, run_gs as RGS
    # ================= A. integrity =================
    bad = []
    for ln in (BASE / "prereg" / "COPIED-FILE-SHAS.txt").read_text().splitlines():
        if not ln.strip(): continue
        h, f, rest = ln.split(None, 2); src = GC.BRAIN / rest.split("<-")[1].strip().split()[0]
        if GC.sha(CODE / f) != h or GC.sha(src) != h: bad.append(f)
    check("A1_copied_files_byte_identical_to_locked_sources", not bad, bad=bad)
    check("A2_inplace_reused_files_sha_ok", GC.verify_inplace() == len(GC.INPLACE), n=len(GC.INPLACE))
    pr = BASE / "PREREG.md"
    check("A3_prereg_sha_matches_driver_and_is_read_only", GC.sha(pr) == RGS.PREREG_SHA and not (pr.stat().st_mode & 0o222), sha=GC.sha(pr))
    check("A4_prereg_logged_on_PREREG_LOG", RGS.PREREG_SHA in RGS.LOG.read_text())
    check("A5_constants", GC.BLOCKS["A"] == (1483254000, 1704128400) and GC.BLOCKS["B"] == (1704128400, 1796367600) and len(GC.BOOKS) == 12
          and RGS.N_CUM_FLOOR == 352 and GC.SP_SPACING_H == {"S1": 96, "V3": 192, "PHI-NEST": 240, "FM-CALM": 336})
    # ================= B. cost rows =================
    taker, info = GC.bus_taker(); meas = GC.meas_rt_from_csv()
    check("B1_binanceus_base_taker_parsed_0p02pct", taker is not None and abs(taker - 0.0002) < 1e-15 and info["status"] == "measured", info=info)
    exp = {"BTC": 0.00096828, "ETH": 0.00065796, "SOL": 0.0006984, "APT": 0.0004}
    got = {c: GC.bus_rt(c, taker, meas) for c in exp}
    check("B2_BUS_TT_round_trips_exact", all(abs(got[c] - exp[c]) < 1e-12 for c in exp), got=got)
    (TMP / "bad-fees.md").write_text("no fee table here\n")
    m1 = GC.bus_taker(TMP / "absent.md"); m2 = GC.bus_taker(TMP / "bad-fees.md")
    check("B3_fee_file_absent_or_unparsable_is_not_measured", m1[0] is None and m1[1]["status"] == "not measured" and m2[0] is None and m2[1]["status"] == "not measured")
    write_lb(LBD, LB_COINS)
    import gs_lb as LB
    L = LB.setup(LBD, check=True, bus_taker=taker); L.UNIVERSE = list(LB_COINS)
    check("B4_lookback_points_at_synthetic_folder", str(L.DATA) == str(LBD), data=str(L.DATA))
    okr = all(L.rt_frac(c, r) == LB._ORIG_RT(c, r) for c in ("BTC", "ETH", "SOL", "XRP", "APT", "ZZZ") for r in ("pf", "maker", "gross", "pf2x"))
    okb = all(abs(L.rt_frac(c, "bus_tt") - GC.bus_rt(c, taker, meas)) < 1e-15 for c in ("BTC", "ETH", "SOL", "XRP", "APT", "ZZZ"))
    LB.set_bus(None); nb = raises(L.rt_frac, "BTC", "bus_tt", exc=ValueError); LB.set_bus(taker)
    check("B5_lookback_rt_wrapper_delegates_unchanged_and_adds_bus_tt", okr and okb and nb)
    import gs_r2 as R2
    cost = R2.GSCost.build(taker); ref = R2.E.CostModel.from_csv(R2.W.SPREAD_CSV)
    ok2 = all(cost.rt(c, r) == ref.rt(c, r) for c in ("BTC", "ETH", "SOL", "APT") for r in ("pf", "maker", "gross", "pf2x"))
    ok2b = all(abs(cost.rt(c, "bus") - GC.bus_rt(c, taker, meas)) < 1e-15 for c in ("BTC", "ETH", "SOL", "APT"))
    check("B6_round2_cost_model_rows_unchanged_plus_bus", ok2 and ok2b and raises(R2.GSCost(ref.meas, None).rt, "BTC", "bus", exc=ValueError))
    import gs_fm as FM, fm_params as PR
    okf = all(abs(PR.rt(c, "BUS_TT") - GC.bus_rt(c, taker, meas)) < 1e-12 and abs(PR.rt(c, "KRK_PF") - L.rt_frac(c, "pf")) < 1e-12
              and abs(PR.rt(c, "KRK_MAKER") - L.rt_frac(c, "maker")) < 1e-12 for c in ("BTC", "ETH", "SOL"))
    FM.set_bus(0.0003); f1 = FM.row_bus_ok(); FM.set_bus(None); f2 = FM.row_bus_ok(); FM.set_bus(taker); f3 = FM.row_bus_ok()
    check("B7_fourmood_rows_equal_formula_and_bus_only_if_fee_0p02", okf and not f1 and not f2 and f3)
    allsame = all(abs(L.rt_frac(c, "pf") - max(0.016 + meas.get(c, 0), 0.007)) < 1e-15 and abs(L.rt_frac(c, "maker") - (0.008 + meas.get(c, 0))) < 1e-15 for c in list(meas) + ["APT"])
    check("B8_kraken_taker_and_maker_formulas", allsame)
    # ================= C. SP2 thinning =================
    it = [("X", 0), ("X", 10), ("X", 20), ("X", 50), ("X", 60), ("X", 130), ("Y", 5), ("Y", 40)]
    k = GC.thin_sp2(it, lambda z: z[0], lambda z: z[1], lambda z: 25)
    check("C1_sp2_hand_example", k == [("X", 0), ("X", 50), ("X", 130), ("Y", 5)], kept=k)
    check("C2_sp2_spacing_zero_is_identity", GC.thin_sp2(it, lambda z: z[0], lambda z: z[1], lambda z: 0) == it)
    rng = np.random.default_rng(3); its = [(str(rng.integers(3)), int(t), int(rng.integers(1, 40))) for t in np.sort(rng.integers(0, 5000, 400))]
    full = GC.thin_sp2(its, lambda z: z[0], lambda z: z[1], lambda z: z[2]); pre_ok = True
    for cut in range(0, 5001, 97):
        p = GC.thin_sp2([z for z in its if z[1] < cut], lambda z: z[0], lambda z: z[1], lambda z: z[2])
        if p != [z for z in full if z[1] < cut]: pre_ok = False
    gaps_ok = all(b[1] >= a[1] + 2 * a[2] for c in "012" for a, b in zip([z for z in full if z[0] == c], [z for z in full if z[0] == c][1:]))
    check("C3_sp2_prefix_invariant_no_lookahead_and_variable_hold_spacing", pre_ok and gaps_ok, kept=len(full), of=len(its))
    # ================= D. adapters on synthetic data =================
    D = LB.LBData(); d1 = D.s1(); nsig = sum(len(x["sig"]) for x in d1.values())
    th = LB.thin_s1(d1, 96); tg = all(b - a >= 96 * 3600 for x in th.values() for a, b in zip(sorted(x["sig"]), sorted(x["sig"])[1:]))
    sub = all(set(th[s]["sig"]) <= set(d1[s]["sig"]) and all(th[s]["sig"][t] == d1[s]["sig"][t] for t in th[s]["sig"]) for s in d1)
    check("D1_S1_signals_on_synthetic_and_SP_thinning_96h", nsig > 100 and tg and sub and sum(len(x["sig"]) for x in th.values()) < nsig, n_sig=nsig, n_thin=sum(len(x["sig"]) for x in th.values()))
    # no-lookahead: S1 signals from data truncated at a cut equal the full-data signals before the cut
    cut = den(2019, 9, 1); LBT = TMP / "lbtrunc"
    for tf in ("1h", "1d"):
        (LBT / tf).mkdir(parents=True, exist_ok=True)
        for cn in LB_COINS[:3]:
            x = pd.read_parquet(LBD / tf / f"{cn}.parquet"); x[x.ts < cut - 86400].to_parquet(LBT / tf / f"{cn}.parquet", index=False)
    L.DATA = LBT; L.UNIVERSE = LB_COINS[:3]; dt = L.s1_signals(); L.DATA = LBD; L.UNIVERSE = list(LB_COINS)
    la = all({t: v for t, v in d1[s]["sig"].items() if t < cut - 86400} == {t: v for t, v in dt[s]["sig"].items() if t < cut - 86400} for s in LB_COINS[:3])
    npre = sum(1 for s in LB_COINS[:3] for t in d1[s]["sig"] if t < cut - 86400)
    check("D2_S1_signals_prefix_invariant_no_lookahead", la and npre > 50, signals_before_cut=npre)
    res_lb = {}
    for bk in ("S1", "S1-SP", "V3", "V3-SP", "S2", "S2-SP"):
        for row in GC.ROWS:
            res_lb[(bk, row)] = LB.run(bk, row, "A", A0, A1, D)
    okd = True; info = {}
    for (bk, row), r in res_lb.items():
        td = ST.trades_df(r["trades"]); rtf = (lambda c, rr=GC.ROW_LB[row]: L.rt_frac(c, rr)); ok, m = cost_ok(td, rtf)
        inwin = (not len(td)) or (td.entry_t.min() >= A0 and td.entry_t.max() < A1)
        gz = row != "GROSS" or (not len(td)) or float(td.cost_usd.abs().max()) == 0.0
        info[f"{bk}|{row}"] = len(td)
        if not (ok and inwin and gz and list(td.columns[:len(ST.COLS)]) == ST.COLS): okd = False; info[f"{bk}|{row}|bad"] = (ok, m, inwin, gz)
    check("D3_lookback_books_schema_costs_window_gross_zero", okd and info["S1|KRK_TAKER"] > 20 and info["S2|KRK_TAKER"] > 20 and info["V3|KRK_TAKER"] > 10, trades=info)
    w1 = res_lb[("S2", "KRK_TAKER")]["extra"]["rank_dates"]; w2 = res_lb[("S2-SP", "KRK_TAKER")]["extra"]["rank_dates"]
    check("D4_S2_SP_ranks_every_2nd_sunday", w2 in (w1 // 2, w1 // 2 + 1) and w1 > 30, weekly=w1, biweekly=w2)
    check("D5_SP_twins_have_fewer_signals", res_lb[("S1-SP", "GROSS")]["extra"]["n_signals"] < res_lb[("S1", "GROSS")]["extra"]["n_signals"]
          and res_lb[("V3-SP", "GROSS")]["extra"]["n_signals"] < res_lb[("V3", "GROSS")]["extra"]["n_signals"])
    # round-2 engine (WC-PHI-FULL, PHI-NEST) on a synthetic market with planted phi-ratio cycles
    import wc_synthetic as WS
    h1 = {}; dd = {}
    for i, c in enumerate(("BTC", "ETH", "SOL")):
        h1[c], dd[c] = WS.make_coin(900 + i, 0.004, ((0.10, 40.0, 0.3 + 0.9 * i), (0.07, 25.0, 1.1 + 0.9 * i)), ts0=1472688000, ts1=U2007)   # winter-cycle PLANT_PHI
    mkt = R2.E.Market(h1, dd); sc = {}
    sg = {bk: R2.signals(mkt, bk) for bk in ("WC-PHI-FULL", "WC-PHI-FULL-SP", "PHI-NEST", "PHI-NEST-SP")}
    sp_ok = all(b.t_sig >= a.t_sig + 2 * a.hold_s for bk in ("WC-PHI-FULL-SP", "PHI-NEST-SP") for c in ("BTC", "ETH", "SOL")
                for a, b in zip([z for z in sg[bk] if z.coin == c], [z for z in sg[bk] if z.coin == c][1:]))
    nest_h = sorted({int(z.hold_s) for z in sg["PHI-NEST"]})
    check("D6_round2_signals_and_SP2_spacing", len(sg["WC-PHI-FULL"]) > 3 and len(sg["PHI-NEST"]) > 3 and sp_ok
          and len(sg["PHI-NEST-SP"]) <= len(sg["PHI-NEST"]) and len(sg["WC-PHI-FULL-SP"]) <= len(sg["WC-PHI-FULL"]),
          n={k: len(v) for k, v in sg.items()}, nest_holds_h=[h / 3600 for h in nest_h])
    check("D6b_PHI_NEST_hold_is_120h_so_SP_spacing_is_240h", nest_h == [120 * 3600] if nest_h else False, holds=nest_h)
    okr2 = True; info2 = {}
    for bk in ("WC-PHI-FULL", "WC-PHI-FULL-SP", "PHI-NEST", "PHI-NEST-SP"):
        for row in GC.ROWS:
            r = R2.run(bk, row, "full", A0 - 400 * 86400, B1, mkt, cost, sc); td = ST.trades_df(r["trades"])
            ok, m = cost_ok(td, lambda c, rr=GC.ROW_R2[row]: cost.rt(c, rr)); info2[f"{bk}|{row}"] = len(td)
            gz = row != "GROSS" or (not len(td)) or float(td.cost_usd.abs().max()) == 0.0
            if not (ok and gz and ((not len(td)) or td.entry_t.min() >= A0 - 400 * 86400)): okr2 = False; info2[f"{bk}|{row}|bad"] = (ok, m, gz)
    check("D7_round2_books_schema_costs_gross_zero", okr2 and info2["WC-PHI-FULL|KRK_TAKER"] > 0 and info2["PHI-NEST|KRK_TAKER"] > 0, trades=info2)
    # four-mood FM-CALM on synthetic BASKET coins
    import fm_synthetic as FS
    start = 1527811200; n = (U2007 - start) // 3600
    native = {nm: FS.gen_coin(600 + k, n, True, start=start) for k, nm in enumerate(("BTC", "ETH", "SOL"))}
    G = native["BTC"][0]; cs = FM.coins(native, G)
    ov = FM.thin_intents(cs, 336)
    okt = all(((np.diff(np.flatnonzero(ov[c.name])) >= 336).all() and set(np.flatnonzero(ov[c.name])) <= set(np.flatnonzero(c.intent_base == 1))) for c in cs)
    nI = sum(int((c.intent_base == 1).sum()) for c in cs); nO = sum(int(ov[c.name].sum()) for c in cs)
    check("D8_FM_CALM_SP_intent_thinning_336h", okt and 0 < nO < nI, calm_bars=nI, kept=nO)
    # FM no-lookahead: intents from truncated data equal the full-data intents before the cut
    kc = 9000; nat_t = {nm: tuple(x[:kc] for x in v) for nm, v in native.items()}; cs_t = FM.coins(nat_t, G[:kc])
    check("D9_FM_intents_prefix_invariant_no_lookahead", all((a.intent_base[:kc - 1] == b.intent_base[:kc - 1]).all() for a, b in zip(cs, cs_t)))
    okfm = True; info3 = {}; spc = {}
    for bk in ("FM-CALM", "FM-CALM-SP"):
        for row in GC.ROWS:
            r = FM.run(bk, row, "A", A0, B1, cs, spc); td = ST.trades_df(r["trades"])
            ok, m = cost_ok(td, lambda c, rr=GC.ROW_FM[row]: PR.rt(c, rr)); info3[f"{bk}|{row}"] = len(td)
            gz = row != "GROSS" or (not len(td)) or float(td.cost_usd.abs().max()) == 0.0
            if not (ok and gz and ((not len(td)) or (td.entry_t.min() >= A0 and td.entry_t.max() < B1))): okfm = False; info3[f"{bk}|{row}|bad"] = (ok, m, gz)
    check("D10_FM_books_schema_costs_window_gross_zero", okfm and info3["FM-CALM|KRK_TAKER"] > 5, trades=info3)
    # ================= E. statistics =================
    es = ST.equity_stats([(0, 1000.0), (1, 1100.0), (2, 990.0), (3, 1200.0)])
    r = np.array([0.1, -0.1, 1200 / 990 - 1]); sh = r.mean() / r.std(ddof=1) * math.sqrt(365)
    check("E1_equity_stats", abs(es["total_return"] - 0.2) < 1e-12 and abs(es["max_dd"] + 0.1) < 1e-12 and abs(es["sharpe"] - sh) < 1e-9, es={k: v for k, v in es.items() if k != "daily_rets"})
    check("E2_tstat_known_value", abs(ST.tstat([1, 2, 3, 4, 5]) - 3 / (math.sqrt(2.5) / math.sqrt(5))) < 1e-12 and ST.tstat([1, 2]) is None and ST.tstat([1, 1, 1]) is None)
    p1 = ST.signflip_p(np.ones(10), 5000, 1); p2 = ST.signflip_p(np.random.default_rng(5).normal(0, 1, 400), 5000, 2)
    check("E3_signflip_p_bounds", 0 < p1 < 0.01 and 0.01 < p2 <= 1 and ST.signflip_p([1, 2], 100, 1) is None, p_allpos=p1, p_noise=p2)
    pv = ST.paired_vs([(den(2019, 1, 1) + i * 86400 * 10, 1000.0 + i) for i in range(40)], [(den(2019, 1, 1) + i * 86400 * 10, 1000.0 + i) for i in range(40)], "t", 500)
    check("E4_paired_vs_identical_series_is_zero", pv["status"] == "measured" and pv["delta_end_equity_usd"] == 0 and pv["sum_monthly_diff_usd"] == 0 and pv["boot_ci95_sum_usd"] == [0.0, 0.0], pv=pv)
    dl = GC.to_daily([(A0 + 5000, 1010.0), (A0 + 90000, 1020.0)], A0, A0 + 5 * 86400); mp = ST.month_pnl(dl)
    check("E5_to_daily_marks_and_month_pnl_sum", dl[0] == (A0, 1000.0) and dl[1] == (A0 + 86400, 1010.0) and dl[-1][0] == A0 + 5 * 86400 and abs(sum(mp.values()) - 20.0) < 1e-9, dl=dl)
    rr = np.random.default_rng(9).normal(0.001, 0.02, 500)
    dA = ST.dsr_block({"a": rr, "b": rr * 0.5 + 0.0005, "c": -rr}, 10); dB = ST.dsr_block({"a": rr, "b": rr * 0.5 + 0.0005, "c": -rr}, 352)
    check("E6_dsr_lower_at_larger_N", dB["per"]["a"]["dsr"] <= dA["per"]["a"]["dsr"], dsr10=dA["per"]["a"], dsr352=dB["per"]["a"])
    check("E7_n_cum_raise_only", RGS.n_cum(None, "| x | N_CUM 340 |")["n_cum"] == 352 and RGS.n_cum(None, "N_CUM 360 and N_CUM = 355")["n_cum"] == 360
          and RGS.n_cum(400, "N_CUM 360")["n_cum"] == 400 and RGS.n_cum(100, "")["n_cum"] == 352)
    eb = ST.edge_bar(dict(trades=150, t=3.5), dict(trades=40, t=3.2)); eb2 = ST.edge_bar(dict(trades=99, t=5), dict(trades=40, t=4))
    check("E8_edge_bar_information_only", eb["met"] is True and eb2["met"] is False and ST.edge_bar(None, None)["met"] is None)
    bsx, _ = ST.book_stats(ST.trades_df([dict(book="S1", row="KRK_TAKER", block="A", coin="BTC", side="long", entry_t=A0, exit_t=A0 + 3600, entry_px=1.0,
                           exit_px=1.1, notional=100.0, eq_entry=1000.0, gross_usd=10.0, cost_usd=1.0, net_usd=9.0, reason="t", scored=True)] * 5), dl, "S1", "KRK_TAKER", "A", B=100)
    check("E9_book_stats_insufficient_sample_flag", bsx["insufficient_sample"] and bsx["trades"] == 5 and bsx["win_rate"] == 1.0)
    # ================= F. controls =================
    ctl = CT.Ctl(); okc = True; infc = {}
    for nm, fn in (("M1", LB.DE.buys_M1), ("M2", LB.DE.buys_M2)):
        for asset in ("BTC", "basket"):
            for row in ("KRK_TAKER", "BUS_TT", "GROSS"):
                r = ctl.dca(nm, fn, asset, A0, A1, row, "A"); td = pd.DataFrame(r["trades"])
                ok = abs(td.net_usd.sum() - r["net_usd"]) < 1e-6 and abs(td.cost_usd.sum() - r["cost_usd"]) < 1e-6
                infc[f"{nm}|{asset}|{row}"] = (r["n_filled"], round(float(r["net_usd"]), 6), round(float(td.net_usd.sum()), 6))
                if not ok: okc = False
    nM1 = infc["M1|BTC|KRK_TAKER"][0]; nM2 = infc["M2|BTC|KRK_TAKER"][0]
    check("F1_DCA_per_buy_rows_sum_to_engine_totals", okc and nM1 == 10 and 19 <= nM2 <= 22, info=infc)
    okc3 = True; i3 = {}
    for asset in ("BTC", "basket", "basket_btceth"):
        for row in ("KRK_TAKER", "BUS_TT", "GROSS"):
            r = ctl.c3(asset, A0, A1, row, "A"); td = pd.DataFrame(r["trades"])
            ok = abs(td.net_usd.sum() - r["net_usd"]) < 1e-6 and len(td) == len(CT.syms(asset)) and (td.entry_t >= A0).all()
            i3[f"{asset}|{row}"] = (round(float(r["net_usd"]), 6), round(float(td.net_usd.sum()), 6))
            if not ok: okc3 = False
    check("F2_C3_legs_sum_to_bh10_totals", okc3, info=i3)
    from zoneinfo import ZoneInfo
    from datetime import datetime
    DENZ = ZoneInfo("America/Denver"); fw = CT.schedule_fn(dict(weekday="Tue", hour=1, tz="America/Denver", period_days=7))(A0, A1)
    okw = len(fw) > 30 and all(datetime.fromtimestamp(t, DENZ).weekday() == 1 and datetime.fromtimestamp(t, DENZ).hour == 1 for t in fw) and fw[0] >= A0 and fw[-1] < A1
    anc = int(datetime(2019, 3, 10, 9, tzinfo=ZoneInfo("UTC")).timestamp())     # a Sunday 09:00 UTC
    fb = CT.schedule_fn(dict(weekday="Sun", hour=9, tz="UTC", period_days=14, anchor=anc + 7 * 86400))(A0, A1)
    okb2 = len(fb) > 10 and all(((t - (anc + 7 * 86400)) // 86400) % 14 == 0 and datetime.fromtimestamp(t, ZoneInfo("UTC")).weekday() == 6 for t in fb)
    check("F3_weekly_and_anchored_biweekly_schedules", okw and okb2, n_weekly=len(fw), n_biweekly=len(fb))
    src = TMP / "wd-results.json"; src.write_text('{"x": 1}')
    good = dict(best_weekly=dict(weekday="Tue", hour=1, tz="America/Denver", period_days=7, selected_on="block_A"),
                best_biweekly=dict(weekday="Sun", hour=9, tz="UTC", period_days=14, anchor=anc, selected_on="full"), source_results=str(src), source_results_sha256=GC.sha(src))
    def hand(d, name):
        p = TMP / name; p.write_text(json.dumps(d)); return CT.read_handoff(p)
    g1 = hand(good, "h-good.json"); g2 = hand(dict(good, source_results_sha256="0" * 64), "h-badsha.json")
    g3 = hand(dict(good, best_weekly=dict(good["best_weekly"], weekday="Tuesday")), "h-badday.json")
    g4 = hand(dict(good, best_biweekly=dict(good["best_biweekly"], anchor=anc + 3600)), "h-badanchor.json")
    g5 = CT.read_handoff(TMP / "nope.json"); g6 = CT.read_handoff(None)
    g7 = hand(dict(good, best_weekly=dict(good["best_weekly"], period_days=14)), "h-badper.json")
    check("F4_weekly_dow_handoff_validation_never_guesses", g1[1]["status"] == "measured" and set(g1[0]) == {"BEST-WEEKLY", "BEST-BIWEEKLY"}
          and all(x[1]["status"] == "not measured" and x[0] == {} for x in (g2, g3, g4, g5, g6, g7)), why=[x[1].get("why") for x in (g2, g3, g4, g5, g6, g7)])
    # ================= G. regime labels =================
    RD = TMP / "regdata"; (RD / "1d").mkdir(parents=True)
    days = np.arange(200); ts = U18 + days * 86400; c = np.where(days < 120, 100.0, np.where(days < 160, 120.0, 80.0))
    ph = np.zeros(200, bool); ph[130] = True; c2 = c.copy(); c2[130] = 1.0
    pd.DataFrame(dict(ts=ts, o=c2, h=c2, l=c2, c=c2, v=1.0, placeholder=ph)).to_parquet(RD / "1d" / "ZZZ.parquet", index=False)
    RG.SNAP = RD; lab = lambda d: RG.label("ZZZ", int(ts[d]) + 3600)
    exp = {50: "Unlabeled", 91: "Sideways", 100: "Sideways", 121: "Rising", 131: "Rising", 161: "Falling", 170: "Falling"}
    gotl = {d: lab(d) for d in exp}
    check("G1_regime_labels_R_shift1_over_shift91_pm15pct_placeholder_dropped", gotl == exp and RG.label("NOPE", ts[100]) == "Unlabeled", got=gotl)
    u = lambda s: int(pd.Timestamp(s, tz="UTC").timestamp())
    ee = {"2017-06-01": "2017 bull", "2017-12-17": "2017 bull", "2017-12-18": "2018 bear", "2018-12-16": "2019-20 chop", "2020-10-01": "2020-21 bull",
          "2021-11-11": "2022 bear", "2022-11-22": "2023-24 recovery", "2025-01-01": "2025-26", "2016-12-31": "pre-2017"}
    check("G2_calendar_eras", all(RG.era(u(k)) == v for k, v in ee.items()), got={k: RG.era(u(k)) for k in ee})
    dfr = pd.DataFrame(dict(coin="ZZZ", entry_t=[int(ts[d]) for d in (50, 100, 121, 161)] * 10, gross_ret=0.01, net_ret=0.005, net_usd=1.0, scored=True,
                            eq_entry=1000.0, net_ret_on_eq=0.0005, gross_ret_on_eq=0.001))
    sp = RG.split(RG.annotate(dfr, taker, meas))
    check("G3_split_buckets_sum_and_too_few_flag", sp["buckets_sum_to_total"] and sp["total_n"] == 40 and all(sp["cells"][k]["judge"] == "too few to judge" for k in RG.REGIMES)
          and abs(sp["cells"]["Rising"]["mean_bus_like"] - 0.009) < 1e-12)
    # ================= H. guard =================
    pr12 = RGS.PREREG_SHA[:12]; chs = "ab" * 32; rev = "deadbeef01"
    lock = f"| 2026-12-05 14:00 MST | gross-six CODE LOCK (CODE-HASHES {chs[:12]}) | p | {chs} | NOT CLEARED |"
    o3 = f"| 2026-12-05 15:00 MST | gross-six clearance CLEARED by Overseer 3 (PREREG {pr12}, review {rev}) | | | |"
    sa = f"| 2026-12-05 15:10 MST | gross-six clearance CLEARED by Lead Brain (PREREG {pr12}, review {rev}) | | | |"
    both = f"| 2026-12-05 15:20 MST | gross-six clearance CLEARED by Overseer 3 and Lead Brain (PREREG {pr12}, review {rev}) | | | |"
    tk = lambda rows, rv=rev, cs=chs: GL.two_keys("\n".join(rows), RGS.PREREG_SHA, cs, rv)[0]
    cases = dict(ok=tk([lock, o3, sa]), only_o3=tk([lock, o3]), only_lead_brain=tk([lock, sa]), single_row_both=tk([lock, both]), before_lock=tk([o3, sa, lock]),
                 not_cleared=tk([lock, o3.replace("CLEARED by", "NOT CLEARED by"), sa]), wrong_prereg=tk([lock, o3.replace(pr12, "0" * 12), sa]),
                 short_review=tk([lock, o3, sa], rv="deadbee"), other_review=tk([lock, o3, sa], rv="cafebabe"), stale_codehash=tk([lock, o3, sa], cs="cd" * 32),
                 amendment_after=tk([lock, o3, sa, "| t | gross-six AMENDMENT 1 | | | |"]), other_job=tk([lock, o3.replace("gross-six", "winter-2"), sa]))
    check("H1_two_key_guard_accepts_only_the_valid_pattern", cases["ok"] and not any(v for k, v in cases.items() if k != "ok"), cases=cases)
    msg = sysexit_msg(RGS.main, ["train", "--review", "deadbeef"])
    check("H2_driver_refuses_without_lock_and_keys_before_any_price_read", msg is not None and msg.startswith("REFUSED"), msg=msg)
    # ================= I. holdout single-run gate =================
    hb = TMP / "hb"; hb.mkdir()
    m1 = sysexit_msg(RGS.holdout_gate, hb, "deadbeef"); (hb / "results-train.json").write_text("{}")
    m2 = sysexit_msg(RGS.holdout_gate, hb, "deadbeef"); m3 = sysexit_msg(RGS.holdout_gate, hb, "deadbeef")
    check("I1_holdout_single_run_lock", m1 and "train first" in m1 and m2 is None and (hb / "results-holdout.LOCK").exists() and m3 and "single-run" in m3, m=[m1, m2, m3])
    # ================= J. end-to-end mini run (synthetic Context, temp folder) =================
    eb_ = TMP / "e2e"; (eb_ / "results").mkdir(parents=True); RGS.BLOCKS_OVERRIDE.clear(); RGS.BLOCKS_OVERRIDE.update(SYN_BLOCKS); RGS.B_PERM = 300
    mkt2 = R2.E.Market({k: v.copy() for k, v in h1.items()}, {k: v.copy() for k, v in dd.items()})
    ctx = RGS.Context(taker, info, meas, LB.LBData(), mkt2, cost, cs, ctl)
    log = io.StringIO()
    resA = RGS.run_step(ctx, ["A"], eb_ / "results", workers=2, log=lambda s: log.write(s + "\n"))
    resB = RGS.run_step(ctx, ["B", "full"], eb_ / "results", workers=2, log=lambda s: log.write(s + "\n"))
    nc = RGS.n_cum(None, "")
    (eb_ / "results-train.json").write_text(json.dumps(dict(books=resA, dsr=RGS.add_dsr(resA, eb_ / "results", ["A"], 352)), default=str))
    (eb_ / "results-holdout.json").write_text(json.dumps(dict(books=resB), default=str))
    allm = all(s["status"] == "measured" for s in resA + resB) and len(resA) == 48 and len(resB) == 96
    files_ok = all((eb_ / "results" / bk / f"trades-{rw}-{bl}.csv").exists() and (eb_ / "results" / bk / f"equity-{rw}-{bl}.csv").exists()
                   for bk in GC.BOOKS for rw in GC.ROWS for bl in ("A", "B", "full"))
    check("J1_e2e_all_12_books_x_4_rows_x_3_blocks_measured_with_files", allm and files_ok, n=(len(resA), len(resB)),
          not_measured=[(s["book"], s["row"], s["block"], s.get("why")) for s in resA + resB if s["status"] != "measured"][:10])
    hp = TMP / "h-good.json"
    import final_gs as FG
    R = FG.main(eb_, ctx, str(hp), nc, "c0ffee" * 10 + "abcd", "deadbeef", B=200, regime_chart=eb_ / "reg.png", era_chart=eb_ / "era.png")
    md = (eb_ / "results.md").read_text()
    need = ["## Cost rows", "## Block A", "## Block B", "## Block full", "## Controls", "## Strategy minus control", "## Edge bar", "## DSR", "## Market conditions", "## Labels", "CONTAMINATED"]
    ctl_ok = all(R["controls"].get(f"{nm}|BTC|KRK_TAKER|A", {}).get("status") == "measured" for nm in ("C3", "M1", "M2", "BEST-WEEKLY", "BEST-BIWEEKLY"))
    reg_ok = all(t["buckets_sum_to_total"] for t in R["regimes"]["view1_pooled"].values())
    ch_ok = all(Path(f).exists() for f in R["charts"] + [R["regimes"]["chart"], R["regimes"]["era_chart"]])
    lab_ok = (eb_ / "results" / "per-trade-KRK_TAKER-labeled.csv").exists()
    cmp_ok = any(v.get("status") == "measured" for v in R["comparisons"].values()) and R["weekly_dow"]["status"] == "measured"
    insl = "control selected in-sample" in json.dumps(R["comparisons"])
    check("J2_e2e_final_report_controls_regimes_charts", all(s in md for s in need) and ctl_ok and reg_ok and ch_ok and lab_ok and cmp_ok and insl,
          missing=[s for s in need if s not in md], ctl_ok=ctl_ok, reg_ok=reg_ok, ch_ok=ch_ok, lab_ok=lab_ok, cmp_ok=cmp_ok, insample_label=insl)
    R2_ = FG.main(eb_, ctx, None, nc, "c0ffee" * 10 + "abcd", "deadbeef", B=200, regime_chart=eb_ / "reg2.png", era_chart=eb_ / "era2.png")
    check("J3_e2e_without_weekly_dow_handoff_best_days_not_measured", R2_["weekly_dow"]["status"] == "not measured"
          and all(v["status"] == "not measured" for k, v in R2_["comparisons"].items() if "|BEST-" in k) and "BEST-WEEKLY|BTC|KRK_TAKER|A" not in R2_["controls"])
    # ================= Z. read guard and bytecode =================
    real = [p for p in READS if any(p.startswith(d) for d in REAL_DIRS)]
    check("Z1_no_real_price_file_read", not real and len(READS) > 0, real=real[:5], n_reads=len(READS))
    check("Z2_no_pycache_in_code", not (CODE / "__pycache__").exists())

if __name__ == "__main__":
    try: main()
    except Exception as e:
        import traceback; traceback.print_exc(); check("ZZ_selftest_crashed", False, error=repr(e))
    finally:
        out = dict(synthetic_only=True, n=len(CHECKS), passed=sum(c["pass_"] for c in CHECKS), failed=[c["name"] for c in CHECKS if not c["pass_"]],
                   wall_s=round(time.time() - T0, 1), prereg_sha=GC.sha(BASE / "PREREG.md"), checks=CHECKS, when=time.strftime("%Y-%m-%d %H:%M %Z"))
        (BASE / "selftest").mkdir(exist_ok=True); (BASE / "selftest" / "selftest-results.json").write_text(json.dumps(out, indent=1, default=str))
        shutil.rmtree(TMP, ignore_errors=True)
        print(f"SELFTEST {out['passed']}/{out['n']} passed; failed={out['failed']}; {out['wall_s']} s")
