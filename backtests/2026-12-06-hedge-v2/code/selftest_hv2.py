"""Synthetic self-test for HEDGE v2 (PREREG-HEDGE-V2-R1.md sec 9, S1-S20). NO real prices or funding is read except the PREREG-LOG text (S11, on a COPY).
Usage: PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 code/selftest_hv2.py [--out DIR]   (writes selftest-output.txt and selftest-result.json into DIR, default results-selftest/ beside the code)
Exit 0 only if every check passes."""
import os, sys, json, time, subprocess, tempfile, shutil
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; HV = HERE.parent
sys.path.insert(0, str(HERE))
import numpy as np
import hv2_engine as HE
RES = []
def check(name, ok, **info):
    RES.append(dict(name=name, ok=bool(ok), info={k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in info.items()})); print(("PASS " if ok else "FAIL ") + name, info if not ok else "")
H = 3600; G0 = 1642377600
def coin(name, n, o=None, h=None, l=None, c=None, atr=2.0, conf=None, T=(), r=(), ok=None, so=None, sc=None):
    p = np.full(n, 100.0)
    o = p.copy() if o is None else np.asarray(o, float); c = o.copy() if c is None else np.asarray(c, float)
    h = np.maximum(o, c) if h is None else np.asarray(h, float); l = np.minimum(o, c) if l is None else np.asarray(l, float)
    G = G0 + np.arange(n, dtype=np.int64) * H
    return HE.HCoin(name, G, o if so is None else so, c if sc is None else sc, o, h, l, c, np.ones(n, bool) if ok is None else ok, np.full(n, atr) if np.isscalar(atr) else atr,
                    np.zeros(n, np.int8) if conf is None else conf, np.array(T, np.int64), np.array(r, float))
def mask_from(c, a=0, b=None):
    return HE.hedge_mask(c, HE.SETS["NF"], a, len(c.G) if b is None else b)
def run(cs, masks, row="GROSS", **kw):
    names = [c.coin for c in cs]
    return HE.run_unit(cs, 0, len(cs[0].G), masks, {n: kw.pop("rs", 0.0) if False else (0.0 if row == "GROSS" else 0.0160) for n in names},
                       {n: (0.0 if row == "GROSS" else 0.0070) for n in names}, row=row, **kw)
def conf_win(n, a, b, v=3):
    x = np.zeros(n, np.int8); x[a:b] = v; return x

def tests():
    n = 200
    # S2 stop fill at the stop price (no gap) and at the open (gap); GROSS row, no costs. atr 1 -> s = 0.02, stop = 102
    o = np.full(n, 100.0); h = o.copy(); h[40] = 103.0                      # bar 40 trades through 102 with open 100
    cf = conf_win(n, 29, 100); c1 = coin("BTC", n, o=o, h=h, conf=cf, atr=1.0)
    r = run([c1], {"BTC": mask_from(c1)}); sgm = r["segments"][0]
    check("S2a stop fills at F0 x (1 + s) when the bar trades through it", sgm["reason"] == "stop" and abs(sgm["Fx"] - 102.0) < 1e-9 and sgm["exit_h"] == 40, Fx=sgm["Fx"], exit_h=sgm["exit_h"])
    o2 = o.copy(); o2[40:] = 104.0; h2 = np.maximum(o2, o2); c2 = coin("BTC", n, o=o2, h=h2, conf=cf, atr=1.0)
    r = run([c2], {"BTC": mask_from(c2)}); sgm = r["segments"][0]
    check("S2b stop gap fills at the open", sgm["reason"] == "stop" and abs(sgm["Fx"] - 104.0) < 1e-9, Fx=sgm["Fx"])
    # S3 no-gap case under the PF row: trading-cost loss <= 0.5% of equity; margin opening fee reported separately; gap cases reported
    r = run([c1], {"BTC": mask_from(c1)}, row="PF"); sgm = r["segments"][0]
    trade_loss = (sgm["price_pnl"] * -1 + sgm["trade_cost"]) / sgm["equity_open"]; tot = -sgm["net"] / sgm["equity_open"]
    sfrac = 0.02; rtp = 0.0070; analytic = 0.005 * (1 + rtp * sfrac / 2 / (sfrac + rtp))       # sizing N = 0.5% E / (s + RT) ignores the close notional growing by (1 + s)
    check("S3 no-gap stop: price move + trading costs = 0.5% of equity x (1 + RT s / (2 (s + RT))) = 0.5013%; margin fees reported separately (REPORTED, not hidden)",
          abs(trade_loss - analytic) < 1e-12 and trade_loss <= 0.005 * 1.003 and sgm["reason"] == "stop", trade_loss=trade_loss, analytic=analytic, total_loss_incl_margin_fee=tot, margin_fees=sgm["margin_fees"])
    gap = run([c2], {"BTC": mask_from(c2)}, row="PF")["segments"][0]; print("  S3 gap case REPORTED (not asserted): loss/equity", gap["loss_frac_equity"], "reason", gap["reason"])
    # S4 target at 1.5 s
    o = np.full(n, 100.0); l = o.copy(); l[40] = 96.0; c3 = coin("BTC", n, o=o, l=l, conf=cf, atr=1.0)
    sgm = run([c3], {"BTC": mask_from(c3)})["segments"][0]
    check("S4 target fills at F0 x (1 - 1.5 s) = 97", sgm["reason"] == "target" and abs(sgm["Fx"] - 97.0) < 1e-9, Fx=sgm["Fx"])
    # S5 liquidation: s = 0.45 > 0.4286 so the 40% level is reached before the stop; 2% fee on notional, no taker fee
    o = np.full(n, 100.0); h = o.copy(); h[40] = 160.0; c5 = coin("BTC", n, o=o, h=h, conf=cf, atr=22.5)
    sgm = run([c5], {"BTC": mask_from(c5)}, row="PF")["segments"][0]
    check("S5 liquidation fires at the bar high, charges 2% of notional and no taker fee", sgm["reason"] == "liquidation" and abs(sgm["Fx"] - 160.0) < 1e-9 and abs(sgm["liq_fee"] - 0.02 * sgm["q"] * 160.0) < 1e-9
          and abs(sgm["trade_cost"] - 0.0070 / 2 * sgm["notional"]) < 1e-9, liq_fee=sgm["liq_fee"], trade_cost=sgm["trade_cost"])
    # exact trigger: margin equity / (q x F_high) crosses 0.40 at the computed price (zero-fee row): F = 2 F0 / 1.4 = 142.857
    h = o.copy(); h[40] = 142.0; c5b = coin("BTC", n, o=o, h=h, conf=cf, atr=22.5); a = run([c5b], {"BTC": mask_from(c5b)})["segments"][0]["reason"]
    h = o.copy(); h[40] = 143.0; c5c = coin("BTC", n, o=o, h=h, conf=cf, atr=22.5); b_ = run([c5c], {"BTC": mask_from(c5c)})["segments"][0]["reason"]
    check("S5b liquidation threshold: not at 142.0, yes at 143.0 (zero-fee 1x: F0 x 2 / 1.4 = 142.857)", a != "liquidation" and b_ == "liquidation", at142=a, at143=b_)
    # conversion after a deficiency (planted): cash 10, hedge notional 10, spike to 250 -> negative margin equity -> sell spot
    nn = 120; o = np.full(nn, 100.0); h = o.copy(); h[40] = 250.0; cfb = conf_win(nn, 29, 100)
    def basket(): return [coin("BTC", nn, o=o, h=h, conf=cfb, atr=22.5), coin("ETH", nn, atr=22.5), coin("SOL", nn, atr=22.5)]
    cs = basket(); mk = {"BTC": mask_from(cs[0]), "ETH": np.zeros(nn, bool), "SOL": np.zeros(nn, bool)}
    rA = HE.run_unit(cs, 0, nn, mk, {k: 0.0 for k in ("BTC", "ETH", "SOL")}, {k: 0.0 for k in ("BTC", "ETH", "SOL")}, row="PF", cash_frac=0.01, order="A")
    rB = HE.run_unit(cs, 0, nn, mk, {k: 0.0 for k in ("BTC", "ETH", "SOL")}, {k: 0.0 for k in ("BTC", "ETH", "SOL")}, row="PF", cash_frac=0.01, order="B")
    sA = rA["segments"][0]
    cA, cB = rA["ctr"], rB["ctr"]
    fe_A, fe_B = cA["conv_fee_total"], cB["conv_fee_total"]
    check("S5c conversion fees apply when a deficiency remains", cA["conv_events"] >= 1 and fe_A > 0, events=cA["conv_events"], fee=fe_A)
    check("S14a HV4: highest-fee-first (SOL 5%) and lowest-fee-first (BTC 2.5%) give different conversion fees and the stated fee ratio", fe_A > fe_B > 0,
          fee_A=fe_A, fee_B=fe_B)
    # check fee ratio: fee = V f with V = D/(1-f): A: D*0.05/0.95, B: D*0.025/0.975
    ratio = (fe_A / fe_B); exp = (0.05 / 0.95) / (0.025 / 0.975)
    check("S14b conversion fee ratio equals (0.05/0.95)/(0.025/0.975)", abs(ratio - exp) < 1e-9, ratio=ratio, expected=exp)
    check("S14c the two orders leave different final books (units differ)", abs(rA["eq_hedged"][-1] - rB["eq_hedged"][-1]) > 1e-9, A=rA["eq_hedged"][-1], B=rB["eq_hedged"][-1])
    # S14d G8 uses the worse order
    import hv2_pipeline as HP
    mk_res = lambda dA, dB: {f"HV2-NF|{u}": dict(n=150, t_cluster=4.0, mean_2x=0.01, ctrl_p={"random_mean": 0.001, "shift_mean": 0.001, "random_dmdd": 0.001, "shift_dmdd": 0.001}, d_mdd_worse=min(dA, dB),
                                              daily_eq=list(1000 + np.cumsum(np.random.default_rng(i).normal(2, 5, 300)))) for i, u in enumerate(("BTC", "ETH", "SOL", "BASKET"))}
    ss = HP.set_stats(mk_res(0.05, -0.01), 3474); ss2 = HP.set_stats(mk_res(0.05, 0.02), 3474)
    check("S14d G8 is judged on the worse of the two orders (worse < 0 fails, both > 0 meets)", (not ss["gates"]["HV2-NF|BTC"]["G8_dmdd_worse_order>0"]) and ss2["gates"]["HV2-NF|BTC"]["G8_dmdd_worse_order>0"])
    # S1 gross exposure at every hedge open on random paths
    rng = np.random.default_rng(5); worst = 0.0; ok_all = True
    for t in range(25):
        nn = 600; ret = rng.normal(0, 0.006, (3, nn)); px = 100 * np.exp(np.cumsum(ret, axis=1)); cfx = np.zeros((3, nn), np.int8)
        for j in range(3):
            for _ in range(4): a = int(rng.integers(30, nn - 80)); cfx[j, a:a + int(rng.integers(5, 70))] = 3
        cs = []
        for j, nm in enumerate(("BTC", "ETH", "SOL")):
            o = px[j]; c = np.concatenate([o[1:], [o[-1]]]); cs.append(coin(nm, nn, o=o, c=c, h=np.maximum(o, c) * 1.002, l=np.minimum(o, c) * 0.998, conf=cfx[j], atr=o * 0.03))
        mk = {c.coin: mask_from(c) for c in cs}; rr = HE.run_unit(cs, 0, nn, mk, {c.coin: 0.016 for c in cs}, {c.coin: 0.007 for c in cs}, row="PF")
        for s_ in rr["segments"]:
            e = int(s_["entry_h"]); spot = sum(rr["units"][i] * cs[i].so[e] for i in range(3)) if True else 0
            others = sum(q["q"] * cs[[c.coin for c in cs].index(q["coin"])].fo[e] for q in rr["segments"] if q["entry_h"] <= e < q["exit_h"] or (q["entry_h"] == e))
            ratio = (spot + others) / s_["equity_open"]; worst = max(worst, ratio)
            if ratio > 1.0 + 1e-9: ok_all = False
    check("S1 spot + all open hedge notionals <= 1.0 x equity at every hedge open (25 random 3-coin paths)", ok_all, max_ratio=worst)
    # S6 re-entry wait
    nn = 400; o = np.full(nn, 100.0); h = o.copy(); h[40] = 103.0; h[60] = 103.0; h[250] = 103.0
    cfx = np.zeros(nn, np.int8); cfx[29:120] = 3; cfx[121:122] = 0; cfx[122:300] = 3           # window 1 long, left only at 121, back at 123
    c6 = coin("BTC", nn, o=o, h=h, conf=cfx, atr=1.0); sg = run([c6], {"BTC": mask_from(c6)})["segments"]
    es = [s_["entry_h"] for s_ in sg]
    check("S6 re-entry only after the regime left the set AND >= 24 h passed (stop at h40, regime gap 121-122, re-entry not before h123 and not inside window 1)", es[0] == 30 and all(e >= 123 for e in es[1:]) and 41 not in es and len(es) >= 2, entries=es)
    # S7 daily book stop: crash 100 -> 90 at hour 30 (UTC day 1); BTC hedge open from hour 27 with a far target (atr 10); ETH signals later the same day
    nn = 120; o = np.full(nn, 100.0); o[30:] = 90.0; cb = np.zeros(nn, np.int8); cb[26:34] = 3; ce = np.zeros(nn, np.int8); ce[37:46] = 3
    ce2 = np.zeros(nn, np.int8); ce2[80:90] = 3
    def mkc(nm, cfx): c_ = coin(nm, nn, o=o, conf=cfx, atr=10.0); c_.fh[:] = np.maximum(c_.fo, np.roll(c_.fo, 1)); c_.fh[0] = 100.0; c_.fl[:] = np.minimum(c_.fl, np.roll(c_.fo, 1)); return c_
    cs7 = [mkc("BTC", cb), mkc("ETH", ce + ce2)]
    r7 = HE.run_unit(cs7, 0, nn, {c.coin: mask_from(c) for c in cs7}, {c.coin: 0.0 for c in cs7}, {c.coin: 0.0 for c in cs7}, row="GROSS"); sg = r7["segments"]
    eth_day1 = [s_ for s_ in sg if s_["coin"] == "ETH" and s_["entry_h"] < 48]
    check("S7 2% daily book stop: BTC hedge closes with reason daily_stop; ETH entry later the same UTC day is blocked; next day entries are allowed",
          any(s_["coin"] == "BTC" and s_["reason"] == "daily_stop" for s_ in sg) and not eth_day1 and r7["ctr"]["skip_day_block"] > 0 and any(s_["coin"] == "ETH" and s_["entry_h"] >= 48 for s_ in sg),
          segs=[(s_["coin"], s_["entry_h"], s_["reason"]) for s_ in sg], skip_day_block=r7["ctr"]["skip_day_block"])
    # S9 funding boundary and sign (PAID_ONLY, TWO_WAY, NONE)
    nn = 200; cfx = conf_win(nn, 29, 100)
    T = [G0 + 30 * H, G0 + 31 * H, G0 + 60 * H, G0 + 100 * H]            # entry hour is 30 -> T at hour 30 (== entry) excluded; hour 31, 60 included; hour 100 = exit open included
    def fr(rate):
        c = coin("BTC", nn, conf=cfx, atr=1.0, T=T, r=[rate] * 4); return c
    out = {}
    for lab, mode in (("paid", HE.FUND_PAID_ONLY), ("two", HE.FUND_TWO_WAY), ("none", HE.FUND_NONE)):
        for rate in (0.001, -0.001):
            c = fr(rate); s_ = run([c], {"BTC": mask_from(c)}, fund_mode=mode)["segments"][0]; out[(lab, rate)] = s_["funding"] / s_["q"] / 100.0
    check("S9 funding slots: entry-hour slot excluded, 3 later slots counted (exit open included)", abs(out[("two", 0.001)] - 3 * 0.001) < 1e-12 and abs(out[("two", -0.001)] + 3 * 0.001) < 1e-12, got=out[("two", 0.001)])
    check("S13a HV1 PAID_ONLY: positive funding credits nothing, negative funding is charged", out[("paid", 0.001)] == 0.0 and abs(out[("paid", -0.001)] + 3 * 0.001) < 1e-12, pos=out[("paid", 0.001)], neg=out[("paid", -0.001)])
    check("S13b funding NONE is zero both ways, TWO_WAY credits", out[("none", 0.001)] == 0 and out[("none", -0.001)] == 0 and out[("two", 0.001)] > 0)
    c = fr(-0.001)
    s_pf = run([c], {"BTC": mask_from(c)}, row="PF")["segments"][0]; s_2x = HE.run_unit([c], 0, nn, {"BTC": mask_from(c)}, {"BTC": 0.032}, {"BTC": 0.014}, row="PF")["segments"][0]
    s_gr = run([c], {"BTC": mask_from(c)}, row="GROSS")["segments"][0]
    check("S13c the paid-only charge is identical in PF, 2x and GROSS rows (funding is not a fee)", abs(s_pf["funding"] / s_pf["q"] - s_2x["funding"] / s_2x["q"]) < 1e-12 and abs(s_pf["funding"] / s_pf["q"] - s_gr["funding"] / s_gr["q"]) < 1e-12, pf=s_pf["funding"])
    check("S15 GROSS row: zero trading, margin, liquidation and conversion fees; funding paid kept", s_gr["trade_cost"] == 0 and s_gr["margin_fees"] == 0 and s_gr["liq_fee"] == 0 and s_gr["funding"] < 0 and s_pf["margin_fees"] > 0 and s_pf["trade_cost"] > 0)
    # rollover: every 4 h after the open (hold 70 h -> 17 rollovers)
    c = coin("BTC", nn, conf=cfx, atr=1.0); s_ = run([c], {"BTC": mask_from(c)}, row="PF")["segments"][0]
    exp = 0.0002 * s_["notional"] + 0.0002 * s_["q"] * 100.0 * (s_["hours"] // 4)
    check("S5d margin opening once and rollover every 4 h (BTC 0.02% / 0.02%)", abs(s_["margin_fees"] - exp) < 1e-9, got=s_["margin_fees"], exp=exp)
    # S8 signal lag and closed-bar ATR
    cf8 = np.zeros(nn, np.int8); cf8[50] = 3
    c8 = coin("BTC", nn, conf=cf8); m8 = HE.hedge_mask(c8, HE.SETS["NF"], 0, nn)
    check("S8a signal at the close of hour g-1 acts at hour g (mask true only at 51)", list(np.flatnonzero(m8)) == [51])
    import pandas as pd, hv2_pipeline as HP
    tmp = Path(tempfile.mkdtemp(prefix="hv2st_")); (tmp / "1d").mkdir(); days = np.arange(60) * 86400 + (G0 // 86400 - 30) * 86400
    hh = np.full(60, 101.0); ll = np.full(60, 99.0); hh[40] = 150.0; ll[40] = 50.0                     # day 40 has a huge range
    pd.DataFrame(dict(ts=days, o=100.0, h=hh, l=ll, c=100.0, v=1.0, placeholder=False)).to_parquet(tmp / "1d" / "BTC.parquet")
    Gt = np.array([days[40] + 3 * H, days[41] + 0 * H, days[41] + 5 * H], np.int64); a_, _ = HP.atr_hourly("BTC", Gt, snap=tmp)
    check("S8b ATR at hours of day D uses closed days only: the day-40 spike is invisible during day 40 and visible from day 41 00:00", a_[0] < 3.0 and a_[1] > 5.0 and a_[2] > 5.0, atr=list(a_))
    shutil.rmtree(tmp)
    # S10 random control keeps count and durations
    rng = np.random.default_rng(1); m0 = np.zeros(2000, bool); m0[100:130] = True; m0[500:560] = True; m0[900:905] = True
    ok = True
    for kind in ("random",):
        for _ in range(50):
            mm = HE.random_masks({"Z": m0}, 0, 2000, rng, kind)["Z"]; sg = HE.segments(mm)
            if sorted(e - s for s, e in sg) != sorted(e - s for s, e in HE.segments(m0)): ok = False
    mm = HE.random_masks({"Z": m0}, 0, 2000, rng, "shift")["Z"]
    check("S10 random control keeps window count and durations; shift keeps the mask content", ok and mm.sum() == m0.sum())
    # S12 per-trade fields
    keys = {"coin", "entry_ts", "exit_ts", "notional", "net", "ret", "reason", "hours", "loss_frac_equity", "equity_open", "funding", "margin_fees", "trade_cost", "liq_fee"}
    c = coin("BTC", nn, conf=cfx, atr=1.0); s_ = run([c], {"BTC": mask_from(c)}, row="PF")["segments"][0]
    check("S12 per-trade record carries every field the report needs", keys <= set(s_), missing=sorted(keys - set(s_)))
    # S19 DSR N scanner
    txt = "| a | DSR N_log 3348, N_log plus own configs 3474 |\n| 2026 | x | DSR >= 9999 requirement; DSR N = max(371, log max) + 74 |\n| b | n_trials 3500 |"
    n1, _ = HP.dsr_n(txt); n2, _ = HP.dsr_n("| nothing |"); n3, _ = HP.dsr_n("| x | own configs 5000 |")
    check("S19 DSR N: floor 3474, raise-only, '>= n' requirements and 'DSR N = max' ignored", n1 == 3500 and n2 == 3474 and n3 == 5000, n1=n1, n2=n2, n3=n3)
    # S11 guard
    import hv2_guard as GD
    r1, r2, ch, rv = "a" * 64, "b" * 64, "c" * 64, "79e41e2f1a2cffc1"
    rows = [f"| t | hedge-v2 PREREG R1 filed | p | {r1} | x |", f"| t | hedge-v2 PREREG R2 filed | p | {r2} | x |"]
    lock = f"| t | hedge-v2 CODE LOCK | p | {ch} | x |"
    def key(who, extra=""): return f"| t | hedge-v2 CLEARANCE {who} CLEARED | p | s | {r1[:8]} {r2[:8]} 95379f7b {rv} {extra} |"
    g = lambda lines: GD.guard_text("\n".join(lines), r1, r2, ch, rv)[0]
    check("S11a guard refuses with no CODE LOCK row", not g(rows))
    check("S11b guard refuses when keys exist but come BEFORE the CODE LOCK row", not g(rows + [key("Overseer 3"), key("Lead Brain"), lock]))
    check("S11c guard refuses with one key only", not g(rows + [lock, key("Overseer 3")]))
    check("S11d guard refuses when both keys are the same row", not g(rows + [lock, f"| t | hedge-v2 CLEARANCE Overseer 3 Lead Brain CLEARED | p | s | {r1[:8]} {r2[:8]} 95379f7b {rv} |"]))
    check("S11e guard refuses a NOT CLEARED row", not g(rows + [lock, key("Overseer 3"), key("Lead Brain").replace("CLEARED", "NOT CLEARED")]))
    check("S11f guard accepts two distinct keys after the CODE LOCK row", g(rows + [lock, key("Overseer 3"), key("Lead Brain")]))
    check("S11g guard refuses a key missing the R2 prefix", not g(rows + [lock, key("Overseer 3"), key("Lead Brain").replace(r2[:8], "zzzzzzzz")]))
    real = Path(HV.parent / "PREREG-LOG.md"); cp = Path(tempfile.mkdtemp(prefix="hv2log_")) / "log.md"; shutil.copy(real, cp)       # run on a COPY; the real log is only read
    ok_, why = GD.guard_text(cp.read_text(), r1, r2, ch, rv)
    check("S11h guard on a copy of the real log refuses (no matching CODE LOCK row exists)", not ok_, why=why)

def pipeline_tests(root):
    """S16 venue repricing, S17 what-if windows, S20 report, S12 end-to-end on a synthetic walk."""
    import synth_sf as SY, sf_params as P, hv2_pipeline as HP
    n = 24 * 400; G = G0 + np.arange(n, dtype=np.int64) * H
    # S16: venue repricing equals a full re-run of the spot sleeve at that fee when the hedge size does not depend on equity (cash-bound size)
    nn = 300; cfx = conf_win(nn, 29, 100); c = coin("BTC", nn, conf=cfx, atr=0.05)
    mk = {"BTC": mask_from(c)}; base = HE.run_unit([c], 0, nn, mk, {"BTC": 0.016}, {"BTC": 0.007}, row="PF", cash_frac=0.02)
    fee = 0.002; rsv = {"BTC": 2 * fee + 0.0005}
    full = HE.run_unit([c], 0, nn, mk, rsv, {"BTC": 0.007}, row="PF", cash_frac=0.02)
    eu = HE.unhedged([c], 0, nn, rsv, 0.02)[-1]; netsum = sum(s_["net"] for s_ in base["segments"])
    check("S16 venue repricing: unhedged_v + sum(segment net of the same log) equals a full re-run at that spot fee", abs((eu + netsum) - full["eq_hedged"][-1]) < 1e-9, repriced=eu + netsum, rerun=full["eq_hedged"][-1])
    # S17 what-if on a synthetic grid (covers 2021-06 .. END_EXCL)
    tmp = Path(tempfile.mkdtemp(prefix="hv2rep_"))
    Tf, rf = SY.funding(2); ov = {k: (Tf, rf) for k in P.MAJORS}
    hc, trend, meas = HP.load(cdir=root / "okx", spread=root / "spread.csv", funding_override=ov, snap=root / "snap")
    v = "HV2-NF|BASKET"; w = HP.whatif(v, hc, meas, 0.0002 * 100, P.END_EXCL)
    check("S17 what-if: 5y and 10y NOT APPLICABLE; 1y and 2.5y run from the stated dates", w["5y"]["status"].startswith("NOT APPLICABLE") and w["10y"]["status"].startswith("NOT APPLICABLE")
          and w["1y"]["status"] == "ok" and w["2.5y"]["status"] == "ok" and w["1y"]["start"] == "2025-12-06" and w["2.5y"]["start"] == "2024-06-06" and w["2.5y"]["start_ts"] == 1717653600 and w["1y"]["start_ts"] == 1765004400,
          s1=w["1y"]["status"], s5=w["5y"]["status"])
    # end-to-end small run (B = 15) on both blocks of the synthetic data, then the report (S20) and the S12 csv path
    res = {}; a, b = P.FW_START, P.SPLIT
    for stage, (a, b) in (("train", (P.FW_START, P.SPLIT)), ("holdout", (P.SPLIT, P.END_EXCL))):
        res = {}
        for i, vv in enumerate(HP.FAMILY):
            ev = HP.evaluate_variant(vv, hc, hc, meas, a, b, 0.02, 15, 7 + i, trend)
            if stage == "holdout": ev["whatif"] = HP.whatif(vv, hc, meas, 0.02, P.END_EXCL)
            res[vv] = ev
        ss = HP.set_stats(res, 3474); meta = dict(study="hedge-v2", stage=stage, block=(a, b), prereg_r1_sha="r1", prereg_r2_sha="r2", base_prefix="95379f7b", review="79e41e2f1a2cffc1", code_hashes_sha="x", dsr_n_trials=3474)
        out = Path(tmp) / "res"; HP.write_results(out, stage, res, ss, meta)
    rep = Path(tmp) / "res"; (Path(tmp) / "results").mkdir(); 
    for f in rep.iterdir(): shutil.copy(f, Path(tmp) / "results" / f.name)
    env = dict(os.environ, HV2_ROOT=str(tmp), PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, str(HERE / "hv2_report.py")], env=env, capture_output=True, text=True)
    md = (Path(tmp) / "results.md").read_text() if (Path(tmp) / "results.md").exists() else ""
    need = ["NOT EXECUTABLE BY the Owner", "paid-only", "assumption", "Binance.US", "status per owner", "Kraken stays the pass/fail venue", "NOT APPLICABLE", "before-fee return", "after-fee return",
            "INSUFFICIENT SAMPLE", "volatility clustering", "CANDIDATE (SCREEN)", "What if I had started", "by calendar year of entry", "trend state at entry", "orders identical", "the Owner’s jurisdiction not confirmed", "d_MDD (A / B / worse)"]
    miss = [x for x in need if x.lower() not in md.lower()]
    check("S20 report writer runs on the synthetic results and prints every required label", p.returncode == 0 and not miss, rc=p.returncode, missing=miss, err=p.stderr[-300:])
    ranks = [l for l in md.splitlines() if l.startswith("| variant | book")]
    check("S20b the venue table puts Binance.US in the ranked jurisdiction-usable columns with its label, ahead of the unconfirmed venues", ranks and "#1 Binance.US" in ranks[0] and ranks[0].index("#5") < ranks[0].index("OKX US"), head=(ranks[0][:300] if ranks else None))
    gates = json.loads((rep / "results-train.json").read_text())["set"]["gates"]
    check("S20c no gate, Holm, DSR, PBO or selection input references Binance.US (gates keyed on the Kraken PF row only)", all("BUS" not in json.dumps(g) for g in gates.values()))
    g2 = {k: v for k, v in json.loads((rep / "results-holdout.json").read_text())["variants"].items()}
    check("S12b results JSON has before-fee and after-fee rows, venue rows and what-if for every variant", all("GROSS_before_fee" in v["rows"] and v["venues"] and "whatif" in v for v in g2.values()))
    shutil.rmtree(tmp)

def equiv_worker(out):
    """runs in a subprocess; with NUMBA_DISABLE_JIT=1 this is the pure-python kernel"""
    rng = np.random.default_rng(99); res = []
    for t in range(40):
        nn = 260; ret = rng.normal(0, 0.012, (3, nn)); px = 100 * np.exp(np.cumsum(ret, axis=1)); cs = []
        for j, nm in enumerate(("BTC", "ETH", "SOL")):
            o = px[j]; c = np.concatenate([o[1:], [o[-1]]]); cf = np.zeros(nn, np.int8)
            for _ in range(3): a = int(rng.integers(20, nn - 60)); cf[a:a + int(rng.integers(5, 50))] = 3
            T = G0 + np.arange(0, nn, 8) * H; r = rng.normal(0, 0.001, len(T))
            cs.append(coin(nm, nn, o=o, c=c, h=np.maximum(o, c) * 1.01, l=np.minimum(o, c) * 0.99, conf=cf, atr=o * 0.04, T=T, r=r))
        mk = {c.coin: mask_from(c) for c in cs}; row = ("PF", "GROSS", "PF_2X")[t % 3] if False else ("PF" if t % 2 else "GROSS")
        rr = HE.run_unit(cs, 0, nn, mk, {c.coin: 0.016 for c in cs}, {c.coin: 0.007 for c in cs}, row=row, fund_mode=t % 3, order="AB"[t % 2], cash_frac=[0.5, 0.02, 0.01][t % 3])
        res.append(dict(eq=rr["eq_hedged"].tolist(), seg=[[s_["entry_h"], s_["exit_h"], s_["net"], s_["reason"]] for s_ in rr["segments"]], ctr=rr["ctr"]))
    Path(out).write_text(json.dumps(res))

def equiv_test():
    d = Path(tempfile.mkdtemp(prefix="hv2eq_")); outs = {}
    for lab, env in (("jit", {}), ("py", {"NUMBA_DISABLE_JIT": "1"})):
        o = d / f"{lab}.json"; p = subprocess.run([sys.executable, __file__, "--equiv-worker", str(o)], env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **env), capture_output=True, text=True, timeout=3000)
        if p.returncode != 0: check("S18 compiled kernel equals the pure-python kernel", False, err=p.stderr[-400:]); return
        outs[lab] = json.loads(o.read_text())
    mx = 0.0; same = True; nseg = 0
    for a, b in zip(outs["jit"], outs["py"]):
        mx = max(mx, float(np.max(np.abs(np.array(a["eq"]) - np.array(b["eq"]))))); same &= (a["seg"] == b["seg"] or all(x[:2] == y[:2] and x[3] == y[3] and abs(x[2] - y[2]) < 1e-9 for x, y in zip(a["seg"], b["seg"]))) and len(a["seg"]) == len(b["seg"])
        nseg += len(a["seg"])
    check("S18 compiled kernel equals the pure-python kernel on 40 random 3-coin cases (equity max abs diff, identical segments)", mx < 1e-8 and same and nseg > 20, max_abs_diff=mx, segments=nseg)
    shutil.rmtree(d)

if __name__ == "__main__":
    if "--equiv-worker" in sys.argv: equiv_worker(sys.argv[sys.argv.index("--equiv-worker") + 1]); sys.exit(0)
    t0 = time.time(); out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE.parent / "results-selftest"
    out.mkdir(exist_ok=True)
    import synth_sf as SY, sf_env, sf_params as P0
    SYNROOT = Path(tempfile.mkdtemp(prefix="hv2syn_")); SY.build(SYNROOT, seed=3); sf_env.init(data_dir=SYNROOT / "snap", spread=SYNROOT / "spread.csv")
    tests(); equiv_test(); pipeline_tests(SYNROOT); shutil.rmtree(SYNROOT, ignore_errors=True)
    nf = [r for r in RES if not r["ok"]]
    (out / "selftest-result.json").write_text(json.dumps(dict(passed=len(RES) - len(nf), failed=len(nf), checks=RES, seconds=round(time.time() - t0, 1)), indent=1))
    print(f"\n{len(RES) - len(nf)}/{len(RES)} checks passed in {time.time() - t0:.0f} s")
    sys.exit(1 if nf else 0)
