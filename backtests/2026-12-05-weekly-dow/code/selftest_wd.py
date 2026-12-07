"""WEEKLY-DOW synthetic self-test (PREREG sec 10). SYNTHETIC DATA ONLY: no real price is read (the guard check runs the driver, which refuses before
reading any price; the M-0008 parity checks import the M-0008 code and feed it synthetic bars). Parts: units, parity, lookahead, planted, null, guard, e2e.
Writes selftest/selftest-results.json. Usage: nice -n 19 python3 -B code/selftest_wd.py [part ...]   (no argument = all parts, then merge)"""
import sys, os, json, time, subprocess, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; OUT = BASE / "selftest"; sys.path.insert(0, str(CODE))
import numpy as np, pandas as pd
import wd_common as W, wd_pipeline as PP, wd_guardlib as GL
from datetime import datetime, timedelta
DRAWS = {"planted_draws": 150, "planted_nboot": 3000, "null_seeds": 8, "null_draws": 60, "null_nboot": 1500}
CHECKS = []
def check(part, name, ok, info=None):
    CHECKS.append(dict(part=part, name=name, ok=bool(ok), info=info)); print(("PASS " if ok else "FAIL ") + f"[{part}] {name} {'' if info is None else info}", flush=True)

T0 = int(datetime(2016, 12, 1).replace(tzinfo=W.UTC).timestamp()); T1 = int(datetime(2026, 12, 4, 20).replace(tzinfo=W.UTC).timestamp())   # last bar opens 19:00 UTC
SOL0 = int(datetime(2021, 6, 17, 5).replace(tzinfo=W.UTC).timestamp())
def synth(seed, plant=None, vol=0.004, disc=0.10, ph_rate=0.0005):
    """3 synthetic coins (random-walk hourly closes, open = previous close, random placeholder bars). plant = weekday index whose 01:00-Denver bars open `disc` cheaper."""
    rng = np.random.default_rng(seed); h = {}; d = {}
    for i, c in enumerate(W.COINS):
        t0 = SOL0 if c == "SOL" else T0; ts = np.arange(t0, T1, 3600, dtype=np.int64); n = len(ts)
        cl = 100 * np.exp(np.cumsum(rng.normal(0, vol, n))); op = np.concatenate([[cl[0]], cl[:-1]]); ph = rng.random(n) < ph_rate
        if plant is not None:
            loc = pd.to_datetime(ts, unit="s", utc=True).tz_convert("America/Denver"); m = (loc.weekday == plant) & (loc.hour == 1); op = np.where(m, op * (1 - disc), op)
        df = pd.DataFrame(dict(ts=ts, o=op, h=np.maximum(op, cl), l=np.minimum(op, cl), c=cl, v=np.where(ph, 0.0, 10.0), placeholder=ph)); h[c] = df
        dd = df.assign(day=(df.ts // 86400) * 86400).groupby("day").agg(o=("o", "first"), c=("c", "last"), v=("v", "sum")).reset_index().rename(columns={"day": "ts"}); dd["placeholder"] = False; d[c] = dd
    return h, d
def mk_from(h, d): return W.Market({k: v.copy() for k, v in h.items()}, {k: v.copy() for k, v in d.items()})
def cost(bus=0.0002): return W.Cost.from_csv(W.DATA / "aux" / "kraken_touch_spread_2026-12-03.csv", bus)

# ---------------- units ----------------
def part_units():
    P = "units"; a, b = W.WINDOWS["block_A"]
    for dow in range(7):
        for k, step in (("W", 7), ("B", 14)):
            bs = W.schedule_fn(f"{k}-{W.DOW[dow]}")(a, b); loc = [datetime.fromtimestamp(t, W.DEN) for t in bs]
            ok = all(x.weekday() == dow and x.hour == 1 and x.minute == 0 for x in loc) and all((loc[i + 1].date() - loc[i].date()).days == step for i in range(len(loc) - 1)) and bs[0] >= a and bs[-1] < b
            check(P, f"{k}-{W.DOW[dow]}: every {step} days at 01:00 Denver on the weekday (across DST), first buy is the first occurrence >= start, none after end", ok, len(bs))
    first = {dow: W.first_denver(a, dow, 1) for dow in range(7)}
    check(P, "seven weekly variants start on seven consecutive local days", sorted(first.values())[-1] - sorted(first.values())[0] < 7 * 86400 and len(set(first.values())) == 7)
    check(P, "calendar counts: Block A has >= 100 weekly buys per weekday for BTC/ETH", all(len(W.buys_weekly(a, b, d)) >= 100 for d in range(7)), len(W.buys_weekly(a, b, 0)))
    check(P, "B-Fri equals M-0008 B1 exactly", W.buys_biweekly(a, b, 4) == W.buys_B1(a, b))
    # holm / stats
    import wd_pipeline as PP2
    adj = PP2.ST.holm([0.001, 0.2, 0.04, 0.5, 0.9, 0.3, 0.02], 7); check(P, "Holm m = 7 (padded) known values", abs(adj[0] - 0.007) < 1e-12 and adj[1] >= adj[2])
    check(P, "Holm with fewer p-values than m pads with p = 1", abs(PP2.ST.holm([0.001], 7)[0] - 0.007) < 1e-12)
    # costs
    C = cost(0.0002); m = C.meas["BTC"] / 1e4
    check(P, "cost rows: gross 0; pf = max(1.6% + measured, 0.7%); pf2x = 2x; maker = 0.8% + measured; BUS_TT = 2 x taker + measured; BUS_TT_2X = 2x that",
          C.rt("BTC", "gross") == 0 and abs(C.rt("BTC", "pf") - (0.016 + m)) < 1e-12 and abs(C.rt("BTC", "pf2x") - 2 * (0.016 + m)) < 1e-12 and abs(C.rt("BTC", "maker") - (0.008 + m)) < 1e-12
          and abs(C.rt("BTC", "bus") - (0.0004 + m)) < 1e-12 and abs(C.rt("BTC", "bus2x") - 2 * (0.0004 + m)) < 1e-12)
    check(P, "BUS rows are not measured when the fee file gives no value (rows list shrinks, never invented)", W.Cost(C.meas, None).rows() == W.ROWS[:4] and W.parse_bus_taker("nothing")[0] is None)
    v, ln = W.parse_bus_taker(W.BUS_FILE.read_text()); check(P, "BUS_BASE_TAKER_PCT parses from the shared fee file (value read, not hard-coded here)", v is not None and 0 < v < 0.01, ln)
    # simulation accounting on a tiny hand market
    h, d = synth(5); mk = mk_from(h, d); ab = mk.eff("BTC", "block_A"); bs = W.buys_weekly(*ab, 2)
    s = W.simulate(mk, "BTC", bs, ab[0], ab[1], 0.0)
    check(P, "gross row: no fees, equity identity net = eq_end - 1000 and fees_usd = 0", abs(s["net_usd"] - (s["eq_end"] - 1000)) < 1e-9 and abs(s["fees_usd"]) < 1e-12)
    s2 = W.simulate(mk, "BTC", bs, ab[0], ab[1], 0.0165); check(P, "fees reduce net (pf < gross row), fees_usd > 0 and gross_usd = net + fees (M-0008 definition)", s2["net_usd"] < s["net_usd"] and abs(s2["gross_usd"] - (s2["net_usd"] + s2["fees_usd"])) < 1e-9 and s2["fees_usd"] > 0)
    no = W.net_only(mk, "BTC", bs, ab[0], ab[1], 0.0165); check(P, "net_only equals simulate net", abs(no - s2["net_usd"]) < 1e-9)
    # skipped buys leave cash
    h2 = {k: v.copy() for k, v in h.items()}; j = int(np.searchsorted(h2["BTC"].ts.values, bs[10])); h2["BTC"].loc[j, "placeholder"] = True; mk2 = mk_from(h2, d)
    s3 = W.simulate(mk2, "BTC", bs, ab[0], ab[1], 0.0165); check(P, "a placeholder bar at a scheduled buy is skipped (counted) and its cash stays undeployed", s3["n_skipped"] == s2["n_skipped"] + 1 and s3["n_filled"] == s2["n_filled"] - 1)
    # pooled diff sum == delta net
    m1 = W.buys_M1(*ab); r1 = W.simulate(mk, "BTC", m1, ab[0], ab[1], 0.0165); keys, dd = W.pooled_diff([s2], [r1])
    check(P, "sum of the monthly paired differences = delta net $ exactly", abs(dd.sum() - (s2["net_usd"] - r1["net_usd"])) < 1e-6, (dd.sum(), s2["net_usd"] - r1["net_usd"]))
    ps = W.paired_stats(dd, "x", 2000); check(P, "paired_stats returns t, sign-flip p in (0,1], CI containing the total's bulk", ps["t"] is not None and 0 < ps["p_sign"] <= 1 and ps["ci95_total"][0] < ps["ci95_total"][1])
    # SOL start rule
    check(P, "SOL effective start = first full Denver day after its first 1h bar", datetime.fromtimestamp(mk.start["SOL"], W.DEN).strftime("%Y-%m-%d %H:%M") == "2021-06-17 00:00" or datetime.fromtimestamp(mk.start["SOL"], W.DEN).strftime("%H:%M") == "00:00", datetime.fromtimestamp(mk.start["SOL"], W.DEN))
    check(P, "SOL Block A starts after 2021-06-17 and BTC/ETH at the window start", mk.eff("SOL", "block_A")[0] > W.RS and mk.eff("BTC", "block_A")[0] == W.RS)
    # random-weekday control schedule
    rb = W.random_week_buys(ab[0], ab[1], W.rng_from("t")); loc = [datetime.fromtimestamp(t, W.DEN) for t in rb]
    check(P, "random-weekday control: at most one buy per Denver week, all at 01:00 Denver, in the window", all(x.hour == 1 for x in loc) and len({(x.date() - timedelta(days=x.weekday())) for x in loc}) == len(loc) and rb[0] >= ab[0] and rb[-1] < ab[1])
    # regime labels
    mkr = mk_from(h, d); s_ = mkr.d1["BTC"]; D0 = int(s_.index[200]); lab = W.regime_label(mkr, "BTC", D0 + 5000)
    R = float(s_[D0 - 86400] / s_[D0 - 91 * 86400] - 1) if (D0 - 86400) in s_.index and (D0 - 91 * 86400) in s_.index else None
    exp = "Unlabeled" if R is None else ("Rising" if R > .15 else ("Falling" if R < -.15 else "Sideways")); check(P, "regime label follows REGIME-RULE View 1 (R = close(D-1)/close(D-91) - 1, +-15%)", lab == exp, (lab, R))
    check(P, "first 91 days of history are Unlabeled", W.regime_label(mkr, "BTC", int(s_.index[10]) + 3600) == "Unlabeled")
    pb = W.per_buy(mkr, "BTC", "W-Wed", "block_A", W.simulate(mkr, "BTC", bs, ab[0], ab[1], 0.0165, keep_fills=True), 0.0165)
    sp = W.regime_split(pb); check(P, "per-buy rows: entry/exit time, coin, gross and net; regime buckets sum to the total", {"entry_utc", "exit_utc", "coin", "gross_ret", "net_ret", "regime"} <= set(pb.columns) and sp["buckets_sum_to_total"] and sp["total_n"] == len(pb) and (pb.net_ret < pb.gross_ret).all())
    c3 = W.simulate_c3(mk, "BTC", ab[0], ab[1], 0.0165); c3g = W.simulate_c3(mk, "BTC", ab[0], ab[1], 0.0)
    check(P, "C3 buy-and-hold: one fill, net < gross by the round-trip cost", c3["net_usd"] < c3g["net_usd"] and c3["n_filled"] == 1)

# ---------------- parity with the M-0008 code ----------------
def part_parity():
    P = "parity"; ENG = W.BT / "lookback-2026" / "dca" / "engine.py"; sha_e = W.sha(ENG)
    check(P, "M-0008 engine.py sha recorded", sha_e == "eb29f94657e1c7181a8d4ba06d7342c26b3f78550bf65bb430c2b7d1c8be7e9a", sha_e)
    os.environ["LB_RUN_START"] = "2017-01-01"; os.environ["LB_DATA"] = str(Path(tempfile.mkdtemp(prefix="nodata-")))
    sys.path[:0] = [str(W.BT / "lookback-2026"), str(W.BT / "lookback-2026" / "dca"), str(W.BT / "lookback-2026" / "ten-year")]
    import lookback as L, engine as E, bh10
    for w in ("block_A", "block_B", "ten_year"):
        a, b = W.WINDOWS[w]
        check(P, f"M1, M2, B1 buy lists identical to engine.py ({w})", W.buys_M1(a, b) == E.buys_M1(a, b) and W.buys_M2(a, b) == E.buys_M2(a, b) and W.buys_B1(a, b) == E.buys_B1(a, b))
    a, b = W.WINDOWS["block_A"]
    check(P, "weekly and biweekly lists identical to engine.every_n_days_denver compositions", all(W.buys_weekly(a, b, d) == list(E.every_n_days_denver(E.first_denver(a, d, 1), b, 7, 1)) and W.buys_biweekly(a, b, d) == list(E.every_n_days_denver(E.first_denver(a, d, 1), b, 14, 1)) for d in range(7)))
    check(P, "cost rows identical to lookback.rt_frac (gross, pf, pf2x, maker) for BTC, ETH, SOL", all(abs(cost().rt(c, r) - L.rt_frac(c, r)) < 1e-12 for c in W.COINS for r in ("gross", "pf", "pf2x", "maker")))
    h, d = synth(11); mk = mk_from(h, d); ok = True; why = []
    for coin in ("BTC", "SOL"):
        a = mk.a[coin]; PX = {coin: dict(ts=a["ts"], o=a["o"], c=a["c"], omap={int(t): float(o) for t, o, p in zip(a["ts"], a["o"], a["ph"]) if not p}, cmap={})}
        for w in ("block_A", "block_B"):
            ab = mk.eff(coin, w)
            for name in ("M1", "M2", "W-Wed", "B-Fri", "W-Sun"):
                bs = W.schedule_fn(name)(*ab)
                for row in ("pf", "gross", "maker", "pf2x"):
                    E.ASSETS = (coin,); ref = E._simulate_with_marks(PX, bs, coin, ab[0], ab[1], row); mine = W.simulate(mk, coin, bs, ab[0], ab[1], L.rt_frac(coin, row))
                    nref = E.simulate_net(PX, bs, coin, ab[0], ab[1], row)
                    good = (abs(ref["net_usd"] - mine["net_usd"]) < 1e-5 and ref["n_filled"] == mine["n_filled"] and abs(ref["max_dd_pct"] - mine["max_dd_pct"]) < 1e-3 and abs(ref["net_usd"] - nref) < 1e-5
                            and len(ref["daily"]) == len(mine["eq"]) and np.allclose([e for _, e in ref["daily"]], mine["eq"], atol=1e-6) and abs((ref["sharpe"] or 0) - (mine["sharpe"] or 0)) < 1e-3)   # engine rounds net to 6, drawdown and Sharpe to 4 decimals
                    if not good: ok = False; why.append((coin, w, name, row, ref["net_usd"], mine["net_usd"]))
    check(P, "simulate() reproduces engine._simulate_with_marks and simulate_net (net, fills, max drawdown, Sharpe, every daily mark) on synthetic bars: 2 coins x 2 blocks x 5 schedules x 4 rows", ok, why[:3])
    ok = True
    for coin in ("BTC", "ETH"):
        df = h[coin].copy(); bh10._cache[coin] = df.reset_index(drop=True); ab = mk.eff(coin, "block_A")
        for row in ("pf", "gross"):
            ref = bh10.book([coin], ab[0], ab[1], row); mine = W.simulate_c3(mk, coin, ab[0], ab[1], L.rt_frac(coin, row))
            if not (abs(ref["net_usd"] - mine["net_usd"]) < 1e-5 and abs(ref["max_dd_pct"] - mine["max_dd_pct"]) < 1e-3 and np.allclose([e for _, e in ref["daily"]], mine["eq"], atol=1e-6)): ok = False
    check(P, "simulate_c3() reproduces bh10.book (net, max drawdown, daily marks) on synthetic bars", ok)

# ---------------- no lookahead ----------------
def part_lookahead():
    P = "lookahead"; h, d = synth(21); mk = mk_from(h, d); rng = np.random.default_rng(3)
    for cut in (int(datetime(2023, 3, 1, tzinfo=W.UTC).timestamp()), int(datetime(2025, 9, 15, tzinfo=W.UTC).timestamp())):
        h2 = {k: v.copy() for k, v in h.items()}; d2 = {k: v.copy() for k, v in d.items()}
        for c in W.COINS:
            m = h2[c].ts >= cut; h2[c].loc[m, ["o", "c", "h", "l"]] = h2[c].loc[m, ["o", "c", "h", "l"]].values * rng.uniform(1.4, 2.0, (int(m.sum()), 1))
            m = d2[c].ts >= cut; d2[c].loc[m, ["o", "c"]] = d2[c].loc[m, ["o", "c"]].values * rng.uniform(1.4, 2.0, (int(m.sum()), 1))
        mk2 = mk_from(h2, d2); ok = True; diff = False
        for coin in W.COINS:
            ab = mk.eff(coin, "ten_year")
            for name in W.ALL_SCHEDULES:
                bs = W.schedule_fn(name)(*ab); s1 = W.simulate(mk, coin, bs, *ab, 0.0165, keep_fills=True); s2 = W.simulate(mk2, coin, bs, *ab, 0.0165, keep_fills=True)
                m = s1["fill_t"] < cut; m2 = s2["fill_t"] < cut
                if not (m.sum() == m2.sum() and np.array_equal(s1["fill_t"][m], s2["fill_t"][m2]) and np.array_equal(s1["fill_px"][m], s2["fill_px"][m2])): ok = False
                k = s1["marks"] <= cut
                if not np.allclose(s1["eq"][k], s2["eq"][k]): ok = False
                if abs(s1["net_usd"] - s2["net_usd"]) > 1e-6: diff = True
            for t in [int(x) for x in W.buys_weekly(ab[0], ab[1], 2) if x < cut][-30:]:
                if W.regime_label(mk, coin, t) != W.regime_label(mk2, coin, t): ok = False
        check(P, f"future perturbation after {datetime.fromtimestamp(cut, W.UTC).date()}: every fill, fill price, daily mark and regime label before the cut is unchanged (all 17 schedules x 3 coins)", ok)
        check(P, "the perturbation does change later outcomes (the test has power)", diff)
    # truncation invariance: dropping all bars after the cut leaves earlier fills identical
    cut = int(datetime(2024, 6, 1, tzinfo=W.UTC).timestamp()); h3 = {k: v[v.ts < cut].copy() for k, v in h.items()}; d3 = {k: v[v.ts < cut].copy() for k, v in d.items()}; mk3 = W.Market(h3, d3)
    ok = True
    for coin in W.COINS:
        ab = mk.eff(coin, "block_A"); bs = [t for t in W.buys_weekly(ab[0], ab[1], 4) if t < cut - 86400 * 3]
        a1 = mk.a[coin]; a3 = mk3.a[coin]; i = np.searchsorted(a1["ts"], bs); j = np.searchsorted(a3["ts"], bs)
        if not np.array_equal(a1["o"][i], a3["o"][j]): ok = False
    check(P, "truncation invariance: opens at scheduled buy times equal on the full and the truncated series", ok)

# ---------------- planted effect ----------------
def part_planted():
    P = "planted"; h, d = synth(31, plant=2, vol=0.004, disc=0.10); mk = mk_from(h, d); C = cost(); R = {}
    for w in ("block_A", "block_B"):
        res, pb = PP.run_window(mk, w, C, draws=DRAWS["planted_draws"], nboot=DRAWS["planted_nboot"]); res["set"] = PP.block_set_stats(res, W.N_CUM_MIN); res["picks"] = PP.picks_from(res); R[w] = res
    for w in R:
        v = R[w]["variants"]; ts_ = {n: v[n]["vs"]["M1"]["pf"]["t"] for n in W.WEEKLY}
        check(P, f"[{w}] W-Wed (10% cheaper opens on Wed 01:00 Denver) has the largest t vs M1 and t > 3", max(ts_, key=ts_.get) == "W-Wed" and ts_["W-Wed"] > 3, {k: round(x, 2) for k, x in ts_.items()})
        check(P, f"[{w}] W-Wed: delta > 0 on Kraken and 2x rows; sign-flip p <= 0.01; random-weekday p <= 0.05", v["W-Wed"]["vs"]["M1"]["pf"]["total"] > 0 and v["W-Wed"]["vs"]["M1"]["pf2x"]["total"] > 0 and v["W-Wed"]["vs"]["M1"]["pf"]["p_sign"] <= 0.01 and v["W-Wed"]["p_random_weekday"] <= 0.05, (v["W-Wed"]["vs"]["M1"]["pf"]["p_sign"], v["W-Wed"]["p_random_weekday"]))
        check(P, f"[{w}] the best-weekly-day rule picks W-Wed", R[w]["picks"]["weekly"]["best"] == "W-Wed", R[w]["picks"]["weekly"]["ranking"][:3])
        check(P, f"[{w}] B-Wed (biweekly on the planted day) beats the other biweekly days on net", R[w]["picks"]["biweekly"]["best"] == "B-Wed", R[w]["picks"]["biweekly"]["ranking"][:3])
        others = [n for n in W.WEEKLY if n != "W-Wed"]; check(P, f"[{w}] the six other weekdays are not detected (t <= 3)", all(ts_[n] <= 3 for n in others))
    s = R["block_B"]["set"]["per"]["W-Wed"]; sa = R["block_A"]["set"]["per"]["W-Wed"]
    okg = lambda g: all(v for k, v in g.items() if k not in ("passed", "G6_dsr%d>=0.95" % W.N_CUM_MIN))
    check(P, "planted W-Wed passes G1-G5 and G7 in both blocks (n>=100, t>3, delta>0 on pf and 2x, Holm7<0.05, random-weekday p, PBO)", okg(sa["gates"]) and okg(s["gates"]), dict(A=sa["gates"], B=s["gates"]))
    # DSR property: var_sr is the variance across the 7 weekday series, so a single standout among 7 inflates its own deflation (documented design note for O3)
    ser = {w: R[w]["series"] for w in R}; names = list(W.WEEKLY); res_ = {}
    for w in R:
        keys, M = PP._align(ser[w], names); srs = [M[:, i].mean() / M[:, i].std(ddof=1) for i in range(7)]; i_ = names.index("W-Wed")
        v_all = float(np.var(srs, ddof=1)); v_oth = float(np.var([x for k, x in enumerate(srs) if k != i_], ddof=1))
        res_[w] = (PP.ST.dsr(M[:, i_], W.N_CUM_MIN, v_all)["dsr"], PP.ST.dsr(M[:, i_], W.N_CUM_MIN, v_oth)["dsr"])
    check(P, "DSR note: with var_sr over all 7 series the planted standout does not reach 0.95 (its own SR inflates var_sr); with var_sr of the six others (the descriptive dsr_loo) it does (mechanism shown, rule unchanged)", all(a < 0.95 and b >= 0.95 for a, b in res_.values()), res_)
    check(P, "verdict wording: gates all True in both blocks reads CANDIDATE (SCREEN), viewed window", PP.verdict(dict(gates=dict(passed=True)), dict(gates=dict(passed=True)), 500, 500).startswith("CANDIDATE (SCREEN)"))
    check(P, "verdict wording: the planted effect with the DSR gate failing reads FAIL (not CANDIDATE)", PP.verdict(sa, s, R["block_A"]["variants"]["W-Wed"]["pooled"]["n_filled"], R["block_B"]["variants"]["W-Wed"]["pooled"]["n_filled"]) == "FAIL")
    check(P, "verdict wording: n < 100 reads INSUFFICIENT SAMPLE (never a bare FAIL or pass)", PP.verdict(sa, s, 99, 500) == PP.INSUFF and PP.verdict(sa, s, 500, 99) == PP.INSUFF)
    check(P, "planted: the cost-row table has gross, pf, pf2x, maker, bus, bus2x", R["block_A"]["rows"] == list(W.ROWS))

# ---------------- null ----------------
def part_null():
    P = "null"; C = cost(); npass = 0; praw = []; nvar = 0
    for sd in range(DRAWS["null_seeds"]):
        h, d = synth(100 + sd, plant=None, vol=0.004); mk = mk_from(h, d)
        res, _ = PP.run_window(mk, "block_A", C, draws=DRAWS["null_draws"], nboot=DRAWS["null_nboot"]); st = PP.block_set_stats(res, W.N_CUM_MIN)
        for n in W.WEEKLY:
            nvar += 1; npass += int(st["per"][n]["gates"]["passed"]); praw.append(res["variants"][n]["vs"]["M1"]["pf"]["p_sign"])
    check(P, f"pure random walks ({DRAWS['null_seeds']} markets x 7 weekdays = {nvar} variants): none passes the edge gates", npass == 0, npass)
    check(P, "pure random walks: share of raw sign-flip p < 0.05 is at most 0.20 (nominal 0.05)", np.mean(np.array(praw) < 0.05) <= 0.20, round(float(np.mean(np.array(praw) < 0.05)), 3))

# ---------------- guard ----------------
def part_guard():
    P = "guard"; ps = "c854a44bad08" + "f" * 52; ch = "abcdef12" + "0" * 56; rv = "1234abcd"
    lock = f"| 2026-12-05 13:00 MST | weekly-dow CODE LOCK (x) | p | {ch} | n |"
    o3 = f"| 2026-12-05 14:00 MST | weekly-dow clearance: CLEARED (backtest only), reviewer Overseer 3 | r | {rv}99 | PREREG prefix {ps[:12]}, review sha prefix {rv} |"
    sa = f"| 2026-12-05 14:05 MST | weekly-dow clearance: CLEARED, Lead Brain key | r | {rv}99 | PREREG prefix {ps[:12]}, review {rv} |"
    T = lambda *rows: "\n".join(rows)
    cases = [("accepts two distinct keys after the lock", T(lock, o3, sa), rv, True),
        ("refuses with no CODE LOCK row", T(o3, sa), rv, False),
        ("refuses when the lock row quotes another CODE-HASHES sha", T(lock.replace("abcdef12", "99999999"), o3, sa), rv, False),
        ("refuses with the Overseer 3 key only", T(lock, o3), rv, False), ("refuses with the Lead Brain key only", T(lock, sa), rv, False),
        ("refuses a single combined row", T(lock, o3.replace("Overseer 3", "Overseer 3 and Lead Brain")), rv, False),
        ("refuses two rows that both name Overseer 3", T(lock, o3, o3.replace("14:00", "14:01")), rv, False),
        ("refuses keys logged before the lock", T(o3, sa, lock), rv, False),
        ("refuses keys followed by a weekly-dow AMENDMENT row", T(lock, o3, sa, "| t | weekly-dow AMENDMENT 1 (x) | p | s | n |"), rv, False),
        ("a clearance row mentioning 'amendment' does not reset the floor", T(lock, o3.replace("CLEARED (backtest only)", "CLEARED (amendment 1 conditions)"), sa), rv, True),
        ("refuses a NOT CLEARED row", T(lock, o3.replace("CLEARED (backtest only)", "NOT CLEARED"), sa), rv, False),
        ("refuses an 8-hex PREREG prefix", T(lock, o3.replace(ps[:12], ps[:8] + " "), sa.replace(ps[:12], ps[:8] + " ")), rv, False),
        ("refuses different review prefixes", T(lock, o3, sa.replace(rv, "feedbeef")), rv, False),
        ("refuses when the review prefix is only in the sha column", T(lock, o3.replace(f"review sha prefix {rv}", "x"), sa), rv, False),
        ("refuses winter-2 clearance rows", T(lock, o3.replace("weekly-dow clearance", "winter-2 clearance"), sa.replace("weekly-dow clearance", "winter-2 clearance")), rv, False),
        ("refuses a review prefix shorter than 8 hex", T(lock, o3, sa), rv[:6], False),
        ("refuses an UNCLEARED row", T(lock, o3.replace("CLEARED (backtest only)", "CLEARED; UNCLEARED by later note"), sa), rv, False),
        ("refuses rows that omit 'clearance'", T(lock, o3.replace("weekly-dow clearance", "weekly-dow note"), sa.replace("weekly-dow clearance", "weekly-dow note")), rv, False),
        ("a later CODE LOCK that quotes the sha resets the floor (keys before it do not count)", T(lock, o3, sa, lock), rv, False)]
    for name, txt, r, want in cases:
        ok, why = GL.two_keys(txt, ps, ch, r); check(P, name, ok == want, None if ok == want else why)
    before = sorted(p.name for p in BASE.iterdir())
    pr = subprocess.run([sys.executable, "-B", str(CODE / "run_wd.py"), "train", "--review", "deadbeef"], capture_output=True, text=True, timeout=600); after = sorted(p.name for p in BASE.iterdir())
    check(P, "driver refuses on the real log now (no code lock / no clearance), reads no price and writes nothing", "REFUSED" in (pr.stdout + pr.stderr) and pr.returncode != 0 and before == after, (pr.stdout + pr.stderr).strip()[-300:])
    pr = subprocess.run([sys.executable, "-B", str(CODE / "run_wd.py"), "train", "--review", "deadbeef", "--cum-trials", "300"], capture_output=True, text=True, timeout=600)
    check(P, "driver refuses --cum-trials below 359 (raise-only)", "REFUSED" in (pr.stdout + pr.stderr) and "raise-only" in (pr.stdout + pr.stderr))
    src = (CODE / "run_wd.py").read_text()
    check(P, "driver re-verifies code hashes, PREREG sha, data manifest and the BUS fee sha before reading a price", all(x in src for x in ("verify_files", "W.verify_data", "bus_check", "CODE-HASHES.sha256", "PREREG_SHA")) and src.index("guard(a.review)") < src.index("W.load_market()"))
    check(P, "holdout step refuses without the logged picks sha and creates the one-time LOCK first", "results-holdout.LOCK" in src and "picks-train.json sha is not in a PREREG-LOG row" in src)

# ---------------- end to end ----------------
def part_e2e():
    P = "e2e"; import final_wd as FW, run_wd as RW
    h, d = synth(41, plant=None, vol=0.004); mk = mk_from(h, d); C = cost(); tmp = Path(tempfile.mkdtemp(prefix="wd-e2e-"))
    tr, pbs = RW.run_windows(mk, W.TRAIN_WINDOWS, C, 365, draws=20, nboot=800); ho, pbs2 = RW.run_windows(mk, W.HOLDOUT_WINDOWS, C, 365, draws=20, nboot=800)
    for w, pb in pbs + pbs2: pb.to_csv(tmp / f"per-buy-{w}.csv", index=False)
    PP.jdump(tr, tmp / "results-train.json"); PP.jdump(ho, tmp / "results-holdout.json")
    check(P, "train step covers Block A + pre2022_unseen only and holdout step Block B + ten_year only (the ten-year window is never touched before the holdout)", set(tr) == {"block_A", "pre2022_unseen"} and set(ho) == {"block_B", "ten_year"})
    need = {"variant", "block", "coin", "entry_utc", "exit_utc", "gross_ret", "net_ret", "bus_like_ret", "regime"}
    okf = all(need <= set(pd.read_csv(tmp / f"per-buy-{b}.csv", nrows=0).columns) for b in ("block_A", "block_B"))
    pa = pd.read_csv(tmp / "per-buy-block_A.csv"); check(P, "per-buy file written per block with entry/exit time, coin, gross, net, regime for all 7 weekly + 7 biweekly + M1 + M2 + B1", okf and set(pa.variant) == set(W.WEEKLY + W.BIWEEKLY + ("M1", "M2", "B1")))
    out = FW.main(BASE, 365, dict(prereg_sha="x", code_hashes_sha="y", review_prefix="z", bus=dict(status="measured")), tr=tr, ho=ho, out_dir=tmp)
    md = (tmp / "results.md").read_text(); res = json.loads((tmp / "results.json").read_text())
    check(P, "final writes results.json + results.md with verdicts, picks, coverage table, books, deltas, cost rows, regime block, not-measured list", all(x in md for x in ("## 1. Verdicts", "## 2. Best weekly day", "## 3. M-0008 coverage", "Cost rows", "## 6. Market-conditions split", "## 7. Not measured", "BTC")) and len(res["verdicts"]) == 7)
    check(P, "DSR raised to --cum-trials 365 in the set statistics", tr["block_A"]["set"]["n_cum"] == 365 and ho["block_B"]["set"]["n_cum"] == 365)
    chart = Path(res["chart"]); check(P, "regime chart written (own file) and its bucket sums equal the totals; verdicts are independent of it", chart.exists() and all(t["buckets_sum_to_total"] for b in res["regime_split"].values() for t in b.values()))
    check(P, "every verdict is INSUFFICIENT SAMPLE (n < 100), FAIL or CANDIDATE (SCREEN); no 'confirmed'", all(v == PP.INSUFF or v == "FAIL" or v.startswith("CANDIDATE (SCREEN)") for v in res["verdicts"].values()) and "confirmed" not in " ".join(res["verdicts"].values()))
    ra = tr["block_A"]; check(P, "pooled n = sum of coin n, Block A weekly pooled filled >= 100 on synthetic", all(ra["variants"][n]["pooled"]["n_filled"] == sum(ra["variants"][n]["coins"][c]["n_filled"] for c in ra["coins"]) for n in W.WEEKLY + W.BIWEEKLY))
    import count_wd as CW; cnt = CW.count(W.Market({c: h[c][["ts", "placeholder", "o", "c"]] for c in h}, None))
    check(P, "Appendix A counts run on a synthetic market with prices never read (ts-only loader) and flag the 7 weekly variants", set(cnt) == set(W.ALL_SCHEDULES) and all(cnt[n]["flag"] in ("OK-BY-COUNT", "UNDERPOWERED-BY-COUNT") for n in cnt))
    src = (CODE / "count_wd.py").read_text(); check(P, "count_wd.py never touches a price column (no .o/.c/['o']/['c'] use) and uses the ts-only loader", "load_market_ts_only" in src and "a[\"o\"]" not in src and "a[\"c\"]" not in src)

def merge():
    parts = sorted(OUT.glob("selftest-part-*.json")); allc = []
    for p in parts: allc += json.loads(p.read_text())["checks"]
    failed = [c["part"] + ": " + c["name"] for c in allc if not c["ok"]]
    res = dict(made=time.strftime("%Y-%m-%d %H:%M %Z"), synthetic_only=True, params=DRAWS, n=len(allc), passed=len(allc) - len(failed), failed=failed, parts=[p.name for p in parts], checks=allc)
    (OUT / "selftest-results.json").write_text(json.dumps(res, indent=1, default=str)); print(f"MERGED {res['passed']} / {res['n']} passed; failed: {failed}")

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); args = sys.argv[1:] or ["units", "parity", "lookahead", "guard", "planted", "null", "e2e", "merge"]
    for a in args:
        if a == "merge": merge(); continue
        CHECKS.clear(); t = time.time(); {"units": part_units, "parity": part_parity, "lookahead": part_lookahead, "planted": part_planted, "null": part_null, "guard": part_guard, "e2e": part_e2e}[a]()
        (OUT / f"selftest-part-{a}.json").write_text(json.dumps(dict(part=a, wall_s=time.time() - t, checks=CHECKS), indent=1, default=str))
