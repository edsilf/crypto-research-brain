#!/usr/bin/env python3
"""Synthetic-only self-test of engine.py (PREREG section 12). Touches NO real data. Writes selftest-results.json.
Run: nice -n 19 taskset -c 6,7 python3 code/selftest.py"""
import os, sys, json, time, math, numpy as np, numba as nb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
import guardlib, run_lowfee

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S_CS, S_RNG = 0.0001, 0.0002
COSTS = E.cost_rows(S_CS, S_RNG)
M_TOTAL = 126
results = {"checks": [], "timing": {}, "engine_version": "v2 (AMENDMENT 3)"}

def check(name, cond, detail=""):
    results["checks"].append({"name": name, "pass": bool(cond), "detail": str(detail)})
    print(("PASS " if cond else "FAIL ") + name, detail, flush=True)

# ------------------------------------------------------------ synthetic generator (numba)
@nb.njit(cache=True)
def _gen(n, seed, edge, bps, burst_p, sub):
    np.random.seed(seed)
    O = np.empty(n); H = np.empty(n); L = np.empty(n); C = np.empty(n); V = np.empty(n)
    base = 0.0006; ls = math.log(base); price = 30000.0
    pend = 0; pdir = 0.0
    kest = 0.0; Ek = np.full(n, np.nan); zprev = np.nan
    for i in range(n):
        ls = 0.97 * ls + 0.03 * math.log(base) + 0.12 * np.random.randn()
        sig = math.exp(ls)
        burst = np.random.random() < burst_p
        bs = 1.0
        if burst:
            bs = 6.0
        drift = 0.0
        if pend > 0:
            drift = pdir * bps * 1e-4; pend -= 1
        o = price; p = o; hi = o; lo = o
        sign_b = 1.0 if np.random.random() < 0.5 else -1.0
        for k in range(sub):
            r = sig * bs * np.random.randn() / math.sqrt(sub) + drift / sub
            if burst: r += sign_b * sig * 1.0 / sub
            p = p * math.exp(r)
            if p > hi: hi = p
            if p < lo: lo = p
        O[i] = o; H[i] = hi; L[i] = lo; C[i] = p; price = p
        vol = 50.0 * (sig / base) * math.exp(0.3 * np.random.randn()) * (8.0 if burst else 1.0)
        V[i] = vol
        kest = p if i == 0 else kest + 0.10 * (p - kest)
        Ek[i] = p - kest
        # plant: decide AFTER bar i closes, drift applies to bars i+1..i+5
        if pend == 0 and edge > 0 and i > 70:
            if edge == 1:  # momentum breakout N=10 (follow)
                mx = -1e300; mn = 1e300
                for j in range(i - 10, i):
                    if C[j] > mx: mx = C[j]
                    if C[j] < mn: mn = C[j]
                if C[i] > mx: pend = 5; pdir = 1.0
                elif C[i] < mn: pend = 5; pdir = -1.0
            elif edge == 2:  # mean reversion W=20 z>2 (fade)
                s = 0.0
                for j in range(i - 19, i + 1): s += C[j]
                mu = s / 20.0; ss = 0.0
                for j in range(i - 19, i + 1): ss += (C[j] - mu) ** 2
                sd = math.sqrt(ss / 20.0)
                if sd > 0:
                    z = (C[i] - mu) / sd
                    if z < -2.0: pend = 5; pdir = 1.0
                    elif z > 2.0: pend = 5; pdir = -1.0
            elif edge == 4:  # Kalman z reversal (R1)
                if i >= 60:
                    mu = 0.0
                    for j in range(i - 59, i + 1): mu += Ek[j]
                    mu /= 60.0; ss = 0.0
                    for j in range(i - 59, i + 1): ss += (Ek[j] - mu) ** 2
                    sd = math.sqrt(ss / 60.0)
                    if sd > 0:
                        zc = Ek[i] / sd
                        if zc > 2.0 and zc < zprev: pend = 5; pdir = -1.0
                        elif zc < -2.0 and zc > zprev: pend = 5; pdir = 1.0
                        zprev = zc
            elif edge == 3:  # pulse follow
                rr = 0.0; vv = 0.0
                for j in range(i - 60, i):
                    rr += H[j] - L[j]; vv += V[j]
                rr /= 60.0; vv /= 60.0
                if rr > 0 and vv > 0 and (H[i] - L[i]) >= 3.0 * rr and V[i] >= 3.0 * vv:
                    d = C[i] - O[i]
                    if d > 0: pend = 5; pdir = 1.0
                    elif d < 0: pend = 5; pdir = -1.0
    return O, H, L, C, V

def make_synth(n=350_000, seed=1, edge=0, bps=4.0, burst_p=0.004):
    O, H, L, C, V = _gen(n, seed, edge, bps, burst_p, 6)
    rng = np.random.default_rng(seed + 999)
    t0 = 1_600_000_020 - (1_600_000_020 % 60)
    keep = np.ones(n, bool)
    keep[rng.random(n) < 0.003] = False                      # random missing minutes
    for s in rng.integers(100, n - 400, 6): keep[s:s + int(rng.integers(30, 180))] = False  # gap blocks
    flat = rng.random(n) < 0.002                              # flat bars
    O = O.copy(); H = H.copy(); L = L.copy(); C = C.copy()
    O[flat] = C[flat]; H[flat] = C[flat]; L[flat] = C[flat]
    times = t0 + 60 * np.arange(n)
    g = E.make_grid(times[keep], O[keep], H[keep], L[keep], C[keep], V[keep], t0, t0 + 60 * n)
    return g

def split(g):
    n = g["n"]; a = 0; sp = int(0.7 * n); return a, sp, n

# ------------------------------------------------------------ unit checks
def unit_checks():
    # hand grid: 40 bars, price 100 flat except designed bars
    n = 60; t0 = 1_700_000_040 - (1_700_000_040 % 3600)  # on an hour boundary
    O = np.full(n, 100.0); H = np.full(n, 100.5); L = np.full(n, 99.5); C = np.full(n, 100.0); V = np.full(n, 10.0)
    O[8] = 101.0; H[8] = 101.5; L[8] = 100.5; C[8] = 101.0   # exit bar for h=3 when entry fill bar 5: fill O[5]=100, exit O[8]=101
    g = E.make_grid(t0 + 60 * np.arange(n), O, H, L, C, V, t0, t0 + 60 * n)
    nxt = E.next_open(g["O"], E.MAX_LATE)
    R = np.full(n, 0.01)
    exf, ext, rat = E.exit_table(g["O"], g["H"], g["L"], nxt, 1, False, 3, R, 1.0, 1.5)
    check("time exit h=3 long: fill O[i+1], exit O[i+4]; ratio", abs(rat[4] - 1.01) < 1e-12 and ext[4] == 8 and exf[4] == 8, rat[4])
    # cost arithmetic via run_slice with a handmade signal
    side = np.zeros(n, np.int8); side[4] = 1
    z = np.zeros(n, np.int8)
    sigp = ({"a1": side, "a2": z, "b1": z, "b2": z, "c1": z, "c2": z, "r1": z}, np.full(n, np.nan), np.zeros(n, bool), np.ones(n, bool))
    recs = E.run_slice(g, 0, n, COSTS, controls=False, sig_pack=sigp)
    r = [x for x in recs if x["variant"] == "a1-x3"][0]
    allok = True; det = []
    for row, c in COSTS.items():
        want = 0.01 - c - c * 1.01
        got = r["rows"][row]["mean_net"]; allok &= abs(got - want) < 1e-12; det.append((row, round(got, 9)))
    check("cost arithmetic long (all 7 rows) equals hand calc 0.01-c-c*1.01", allok and r["n_trades"] == 1, det)
    side2 = np.zeros(n, np.int8); side2[4] = -1
    sigp2 = ({"a1": side2, "a2": z, "b1": z, "b2": z, "c1": z, "c2": z, "r1": z}, np.full(n, np.nan), np.zeros(n, bool), np.ones(n, bool))
    r2 = [x for x in E.run_slice(g, 0, n, COSTS, controls=False, sig_pack=sigp2) if x["variant"] == "a1-x3"][0]
    want = -(1.01 - 1) - 0.00045 - 0.00045 * 1.01
    check("short cost arithmetic: -(X/E-1)-c-c*X/E", abs(r2["rows"]["HL_TT"]["mean_net"] - want) < 1e-12, r2["rows"]["HL_TT"]["mean_net"])
    # bracket cases (long, R=1%, E=100 -> stop 99, target 101.5)
    def br(side_, Ob, Hb, Lb, Rv=0.01):
        n_ = 30; O_ = np.full(n_, 100.0); H_ = np.full(n_, 100.2); L_ = np.full(n_, 99.8)
        for j, (o, h, l) in Ob.items(): O_[j] = o; H_[j] = h; L_[j] = l
        nx = E.next_open(O_, E.MAX_LATE)
        return E.exit_table(O_, H_, L_, nx, side_, True, 15, np.full(n_, Rv), 1.0, 1.5)
    f, t, r_ = br(1, {7: (100.0, 101.6, 99.9)}, 0, 0)
    check("bracket long: target hit exact price 101.5", abs(r_[5] - 1.015) < 1e-12 and t[5] == 7 and f[5] == 8, r_[5])
    f, t, r_ = br(1, {7: (100.0, 100.2, 98.9)}, 0, 0)
    check("bracket long: stop hit exact price 99", abs(r_[5] - 0.99) < 1e-12 and t[5] == 7, r_[5])
    f, t, r_ = br(1, {7: (100.0, 102.0, 98.0)}, 0, 0)
    check("bracket long: both hit same bar -> stop first", abs(r_[5] - 0.99) < 1e-12, r_[5])
    f, t, r_ = br(1, {7: (98.0, 98.5, 97.0)}, 0, 0)
    check("bracket long: open gaps through stop -> fill at open 98", abs(r_[5] - 0.98) < 1e-12, r_[5])
    f, t, r_ = br(-1, {7: (100.0, 100.5, 98.0)}, 0, 0)
    check("bracket short: target at E(1-1.5R)=98.5", abs(r_[5] - 0.985) < 1e-12, r_[5])
    f, t, r_ = br(-1, {7: (102.0, 102.5, 101.0)}, 0, 0)
    check("bracket short: open gaps through stop -> fill at open 102", abs(r_[5] - 1.02) < 1e-12, r_[5])
    f, t, r_ = br(1, {}, 0, 0)
    check("bracket no hit -> time exit at open of bar i+16 (ratio 1)", abs(r_[5] - 1.0) < 1e-12 and t[5] == 21 and f[5] == 21, (r_[5], t[5]))
    # R2-X shape: fixed stop 0.40% / target 0.75% (R=0.004, mults 1.0 / 1.875)
    def brx(side_, Ob):
        n_ = 30; O_ = np.full(n_, 100.0); H_ = np.full(n_, 100.2); L_ = np.full(n_, 99.8)
        for j, (o, h, l) in Ob.items(): O_[j] = o; H_[j] = h; L_[j] = l
        nx = E.next_open(O_, E.MAX_LATE)
        return E.exit_table(O_, H_, L_, nx, side_, True, 15, np.full(n_, E.XR_R), *E.BRACKET["xR"])
    f, t, r_ = brx(1, {7: (100.0, 100.8, 99.9)}); check("xR long: target +0.75% -> ratio 1.0075", abs(r_[5] - 1.0075) < 1e-12, r_[5])
    f, t, r_ = brx(1, {7: (100.0, 100.2, 99.5)}); check("xR long: stop -0.40% -> ratio 0.996", abs(r_[5] - 0.996) < 1e-12, r_[5])
    f, t, r_ = brx(-1, {7: (100.0, 100.5, 99.9)}); check("xR short: stop +0.40% -> ratio 1.004", abs(r_[5] - 1.004) < 1e-12, r_[5])
    # R1 Kalman against a pure-python reference (with gaps)
    gk = make_synth(6000, seed=31)
    Ck = gk["C"]; zr = np.full(len(Ck), np.nan); est = None; ee = [None] * len(Ck)
    for i, c in enumerate(Ck):
        if not np.isfinite(c): est = None; continue
        est = c if est is None else est + E.KALMAN_K * (c - est); ee[i] = c - est
    for i in range(E.KALMAN_W - 1, len(Ck)):
        w = ee[i - E.KALMAN_W + 1:i + 1]
        if any(x is None for x in w): continue
        sd = float(np.std(w))
        if sd > 0: zr[i] = ee[i] / sd
    zn = E.kalman_z(Ck, E.KALMAN_K, E.KALMAN_W)
    check("R1 Kalman z kernel equals pure-python reference on gapped series", np.allclose(np.nan_to_num(zr, nan=9e9), np.nan_to_num(zn, nan=9e9), rtol=1e-9, atol=1e-9), f"{int(np.isfinite(zn).sum())} finite z values")
    # late exit and gaps
    n_ = 40; O_ = np.full(n_, 100.0); O_[9:12] = np.nan; O_[12] = 102.0
    nx = E.next_open(O_, E.MAX_LATE); H_ = np.full(n_, 102.0); L_ = np.full(n_, 99.0)
    f, t, r_ = E.exit_table(O_, H_, L_, nx, 1, False, 3, np.full(n_, np.nan), 1.0, 1.5)
    check("late exit: target bar 9 missing -> next existing open (bar 12), ratio 1.02", t[5] == 12 and abs(r_[5] - 1.02) < 1e-12, (t[5], r_[5]))
    n_ = 120; O_ = np.full(n_, 100.0); O_[9:100] = np.nan
    nx = E.next_open(O_, E.MAX_LATE); f, t, r_ = E.exit_table(O_, np.full(n_, 101.0), np.full(n_, 99.0), nx, 1, False, 3, np.full(n_, np.nan), 1.0, 1.5)
    check("no exit bar within 60 minutes -> trade invalid (dropped)", t[5] == -1 and np.isnan(r_[5]), t[5])
    f, t, r_ = E.exit_table(np.r_[100.0, np.nan, 100.0, 100.0, 100.0, 100.0], np.full(6, 101.0), np.full(6, 99.0), E.next_open(np.r_[100.0, np.nan, 100.0, 100.0, 100.0, 100.0], 60), 1, False, 1, np.full(6, np.nan), 1.0, 1.5)
    check("missing fill bar (i+1) -> no trade", t[0] == -1, t[0])
    # window missing bar -> NaN feature -> no signal
    g2 = make_synth(5000, seed=3)
    s_full, _, _, _ = E.build_signals(g2)
    g3 = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in g2.items()}
    j = 3000; g3["C"][j] = np.nan; g3["O"][j] = np.nan; g3["H"][j] = np.nan; g3["L"][j] = np.nan; g3["V"][j] = np.nan
    s3, _, _, _ = E.build_signals(g3)
    check("a missing bar inside a lookback window removes signals (a1: bars j..j+10; b2: j..j+59)", (s3["a1"][j:j + 11] == 0).all() and (s3["b2"][j:j + 60] == 0).all() and (s3["c1"][j:j + 61] == 0).all())
    # funding accounting
    hours = np.arange(t0 // 3600 - 2, t0 // 3600 + 10); rates = np.full(len(hours), 0.0001)
    adj, cov = E.funding_adjust(np.array([50]), np.array([62]), np.array([1.0]), t0, hours, rates)  # entry 50 min, exit 62 min -> crosses hour+1
    adj2, _ = E.funding_adjust(np.array([50]), np.array([62]), np.array([-1.0]), t0, hours, rates)
    adj3, _ = E.funding_adjust(np.array([10]), np.array([20]), np.array([1.0]), t0, hours, rates)
    adj4, cov4 = E.funding_adjust(np.array([10]), np.array([20]), np.array([1.0]), t0, np.array([t0 // 3600 + 100]), np.array([0.0001]))
    check("funding: long pays +rate when crossing an hour mark; short receives; no cross -> 0; before first record -> uncovered",
          abs(adj[0] - 0.0001) < 1e-15 and abs(adj2[0] + 0.0001) < 1e-15 and adj3[0] == 0.0 and not cov4[0], (adj, adj2, adj3, cov4))
    # Holm
    h = E.holm([0.001, 0.01, 0.04, 0.5]); check("Holm: [0.001,0.01,0.04,0.5] -> [0.004,0.03,0.08,0.5]", np.allclose(h, [0.004, 0.03, 0.08, 0.5]), h)
    # trade_stats
    st = E.trade_stats(np.array([1, 3, 5]), np.array([2, 4, 6]), np.array([0.01, -0.02, 0.03]), t0, 0, 1440)
    eq = [1.01, 0.99, 1.02]
    check("trade_stats: n, win rate, total, max dd (peak 1.01 -> 0.99 = 0.02)", st["n"] == 3 and abs(st["win_rate"] - 2 / 3) < 1e-12 and abs(st["total_return"] - 0.02) < 1e-12 and abs(st["max_dd"] - 0.02) < 1e-12, st)


def amendment3_checks():
    # ---- guard: pure two-key logic
    def row(ts, desc, sha_="ab12cd34ef56" + "0" * 52, note=""):
        return f"| {ts} | {desc} | path | {sha_} | {note} |"
    LOCK = row("22:30", "lowfee-scalping CODE LOCK (v2)"); AM = row("22:20", "lowfee-scalping AMENDMENT 3")
    REV = "ab12cd34"
    O3 = row("22:40", "lowfee-scalping clearance: OVERSEER 3 REVIEW (status CLEARED, backtest only)")
    SAR = row("22:41", "lowfee-scalping clearance: LEAD-BRAIN SECOND KEY (status CLEARED, backtest only)")
    BOTH = row("22:42", "lowfee-scalping clearance: OVERSEER 3 and LEAD-BRAIN (status CLEARED)")
    rows0 = ["| old | other test |", AM, LOCK]
    ok, why = guardlib.two_keys(rows0, REV); check("guard REFUSES with zero clearance rows", (not ok) and len(why) == 1, why)
    ok, why = guardlib.two_keys(rows0 + [BOTH], REV); check("guard REFUSES one combined row naming both keys", not ok and "single row naming both" in why[0], why)
    ok, why = guardlib.two_keys(rows0 + [O3], REV); check("guard REFUSES with Overseer 3 key only", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [SAR], REV); check("guard REFUSES with Lead Brain key only", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [O3, SAR], REV); check("guard ACCEPTS two distinct rows after the lock and amendment", ok, why)
    ok, why = guardlib.two_keys([O3, SAR] + rows0, REV); check("guard REFUSES clearance rows that come BEFORE the code lock", not ok, why)
    ok, why = guardlib.two_keys([LOCK, O3, SAR, AM], REV); check("guard REFUSES clearance rows that come BEFORE the last amendment", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [O3, SAR], "deadbeef"); check("guard REFUSES rows that do not carry the review sha prefix", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [O3, SAR], "ab12"); check("guard REFUSES a review prefix shorter than 8 hex", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [O3.replace("CLEARED", "UNCLEARED"), SAR], REV); check("guard REFUSES 'UNCLEARED' (not a CLEARED match)", not ok, why)
    ok, why = guardlib.two_keys(rows0 + [O3.replace("status CLEARED", "status NOT CLEARED"), SAR], REV); check("guard REFUSES 'NOT CLEARED'", not ok, why)
    # ---- guard: the real run_lowfee.collect_reasons against temp copies of the REAL log (LOG path patched in-process only)
    import tempfile, shutil
    real_log = run_lowfee.LOG; txt = open(real_log).read(); tmp = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False)
    try:
        def reasons_for(extra):
            tmp.seek(0); tmp.truncate(); tmp.write(txt + ("" if txt.endswith("\n") else "\n") + "\n".join(extra) + ("\n" if extra else "")); tmp.flush()
            run_lowfee.LOG = tmp.name
            return run_lowfee.collect_reasons("train", REV)
        r0 = reasons_for([LOCK])
        check("run_lowfee.collect_reasons REFUSES with zero clearance rows (key reason present)", any("two distinct keys" in w for w in r0), [w[:90] for w in r0])
        r1 = reasons_for([LOCK, BOTH])
        check("run_lowfee.collect_reasons REFUSES with one combined row (Lead Brain found=False, Overseer 3 found=False)", any("Lead Brain CLEARED row found=False, Overseer 3 CLEARED row found=False" in w for w in r1), [w[:90] for w in r1])
        r2 = reasons_for([LOCK, O3, SAR])
        check("run_lowfee.collect_reasons: two distinct rows satisfy the key check (no key reason)", not any("two distinct keys" in w for w in r2), [w[:90] for w in r2])
    finally:
        run_lowfee.LOG = real_log; os.unlink(tmp.name)
    # ---- Amendment 3 engine behaviours
    n = 60; t0 = 1_700_000_040 - (1_700_000_040 % 3600)
    O = np.full(n, 100.0); H = np.full(n, 100.2); L = np.full(n, 99.8); C = np.full(n, 100.0); V = np.full(n, 10.0)
    O[8] = 200.0; H[8] = 200.2; L[8] = 199.8; C[8] = 200.0
    g = E.make_grid(t0 + 60 * np.arange(n), O, H, L, C, V, t0, t0 + 60 * n)
    z = np.zeros(n, np.int8); side = z.copy(); side[4] = 1
    sigp = ({"a1": side, "a2": z, "b1": z, "b2": z, "c1": z, "c2": z, "r1": z}, np.full(n, 0.01), np.ones(n, bool), np.ones(n, bool))
    r = [x for x in E.run_slice(g, 0, n, COSTS, controls=False, sig_pack=sigp) if x["variant"] == "a1-x3"][0]
    check("winsorised row clips a +100% bad-print trade to +5% (mean_net 0.05)", abs(r["rows"]["HL_TT_SLIP_WINS"]["mean_net"] - 0.05) < 1e-12 and r["rows"]["HL_TT_SLIP_WINS"]["clipped_trades"] == 1, r["rows"]["HL_TT_SLIP_WINS"]["mean_net"])
    check("unwinsorised primary row keeps the full trade (net >> 5%)", r["rows"]["HL_TT_SLIP"]["mean_net"] > 0.9, r["rows"]["HL_TT_SLIP"]["mean_net"])
    V2 = V.copy(); V2[5] = 0.0
    g2 = E.make_grid(t0 + 60 * np.arange(n), O, H, L, C, V2, t0, t0 + 60 * n)
    r = [x for x in E.run_slice(g2, 0, n, COSTS, controls=False, sig_pack=sigp) if x["variant"] == "a1-x3"][0]
    check("zero-volume FILL bar: share = 1.0 and the ex-zero-volume row has 0 trades", r["zero_volume_fill_or_exit_share"] == 1.0 and r["rows"]["HL_TT_SLIP_EXZV"]["n"] == 0, r["zero_volume_fill_or_exit_share"])
    r = [x for x in E.run_slice(g, 0, n, COSTS, controls=False, sig_pack=sigp) if x["variant"] == "a1-x3"][0]
    check("no zero-volume bars: share 0 and ex-zero-volume row equals primary", r["zero_volume_fill_or_exit_share"] == 0.0 and abs(r["rows"]["HL_TT_SLIP_EXZV"]["mean_net"] - r["rows"]["HL_TT_SLIP"]["mean_net"]) < 1e-15)
    st = r["rows"]["HL_TT_SLIP"]
    check("by-side stats present (long n=1, short n=0), worst trade and p1 reported", st["by_side"]["long"]["n"] == 1 and st["by_side"]["short"]["n"] == 0 and st["worst_trade"] == st["p1_trade"], st["by_side"])
    nets = np.array([-0.03, 0.01, -0.025, 0.02])
    ts = E.trade_stats(np.array([1, 2000, 3000, 4000]), np.array([2, 2001, 3001, 4001]), nets, t0, 0, 5000, sides=np.array([1, -1, 1, -1]))
    check("loss days >= 2% counted by UTC day (day totals -0.03, +0.01, -0.005 -> 1 day); worst trade -0.03; long/short means",
          ts["loss_days_ge_2pct"] == 1 and abs(ts["worst_trade"] + 0.03) < 1e-12 and abs(ts["by_side"]["long"]["mean_net"] + 0.0275) < 1e-12 and abs(ts["by_side"]["short"]["mean_net"] - 0.015) < 1e-12, ts)
    # bracket exit shares
    O_ = np.full(n, 100.0); H_ = np.full(n, 100.2); L_ = np.full(n, 99.8); C_ = O_.copy(); V_ = np.full(n, 10.0); H_[6] = 101.6
    g3 = E.make_grid(t0 + 60 * np.arange(n), O_, H_, L_, C_, V_, t0, t0 + 60 * n)
    rr = [x for x in E.run_slice(g3, 0, n, COSTS, controls=False, sig_pack=sigp) if x["variant"] == "a1-xB"][0]
    check("bracket exit-reason shares: target hit -> target 1.0, stop 0.0, time 0.0", rr["exit_reason_share"] == {"stop": 0.0, "target": 1.0, "time": 0.0}, rr["exit_reason_share"])
    # ---- verdict logic
    def mk(mean, t, n_=500, holm=None, extra=None, exit_="xB", rows_extra=None):
        d = {"variant": f"a1-{exit_}", "exit": exit_, "rows": {E.PRIMARY_ROW: {"n": n_, "mean_net": mean, "total_return": mean * n_, "t_gate": t}, "HL_TT_SLIP_2X": {"n": n_, "mean_net": mean / 2},
             "HL_TT_RANGE": {"n": n_, "mean_net": mean / 2}, "HL_TT_SLIP_WINS": {"n": n_, "mean_net": mean, "total_return": mean * n_, "t_gate": t}}}
        if rows_extra: d["rows"].update(rows_extra)
        if holm is not None: d["holm_p"] = holm
        return d
    tr = mk(1e-4, 5.0, holm=0.01); ho = mk(1e-4, 3.5, n_=300)
    v = E.edge_verdict(tr, ho, "BTC-USD")
    check("verdict: research pass at HL cost but NOT tradable when the team floor rows are absent/failing", v["edge_pass"] and not v["tradable_candidate"] and v["tier"].startswith("RESEARCH-ONLY pass"), v["tier"])
    ho2 = mk(1e-4, 2.5, n_=300); v = E.edge_verdict(tr, ho2, "BTC-USD")
    check("holdout bar is t_gate > 3: holdout t_gate 2.5 fails confirmation", (not v["holdout_confirm"]) and (not v["edge_pass"]), v["tier"])
    ho3 = mk(1e-4, 3.5, n_=300); ho3["rows"]["HL_TT_RANGE"]["mean_net"] = -1e-5; v = E.edge_verdict(tr, ho3, "BTC-USD")
    check("harsh half-range row failing -> 'cost-fragile' label and no research pass", v["cost_fragile"] and (not v["edge_pass"]) and v["tier"].startswith("cost-fragile"), v["tier"])
    ho4 = mk(1e-4, 3.5, n_=300); ho4["rows"]["HL_TT_SLIP_WINS"]["mean_net"] = -1e-5; v = E.edge_verdict(tr, ho4, "BTC-USD")
    check("winsorised row failing -> 'bad-print sensitive' and no research pass", v["bad_print_sensitive"] and not v["edge_pass"], v["tier"])
    fl = {r: {"n": 500, "mean_net": 5e-4, "total_return": 0.25, "t_gate": 4.0, "by_side": {"long": {"mean_net": 5e-4}, "short": {"mean_net": 5e-4}}} for r in ("TEAM_FLOOR", "TEAM_FLOOR_2X")}
    trf = mk(1e-4, 5.0, holm=0.01, rows_extra=fl); hof = mk(1e-4, 3.5, n_=300, rows_extra=fl)
    v = E.edge_verdict(trf, hof, "BTC-USD")
    check("verdict: TRADABLE-CANDIDATE only when team floor AND 2x pass on train and holdout (bracket exit, long side positive)", v["tradable_candidate"] and "TRADABLE-CANDIDATE" in v["tier"], v["tier"])
    trx = mk(1e-4, 5.0, holm=0.01, exit_="x5", rows_extra=fl); hox = mk(1e-4, 3.5, n_=300, exit_="x5", rows_extra=fl)
    v = E.edge_verdict(trx, hox, "BTC-USD")
    check("fixed-time exit (x5) is labelled NON-COMPLIANT SCREEN (no stop) and can never be a tradable candidate", v.get("compliance") == E.NONCOMPLIANT_LABEL and not v["tradable_candidate"], v.get("compliance"))
    v = E.edge_verdict(trf, hof, "SOL-USD")
    check("SOL pass is never a tradable candidate and carries the venue-noise caution", (not v["tradable_candidate"]) and "SOL venue-noise caution" in v["tier"], v["tier"])
    allv = [E.edge_verdict(tr, None), E.edge_verdict(tr, ho, "ETH-USD"), E.edge_verdict(trx, hox, "BTC-USD")]
    check("every verdict carries the hard-coded research-only label and the disclosure notes",
          all(("research-only, no path to paper or live without a new prereg on an approved venue" in x["label"]) and x["notes"] == E.NOTES for x in allv), E.LABEL)
    check("cost rows: TEAM_FLOOR 0.35%/side (0.70% RT), TEAM_FLOOR_2X 0.70%/side (1.40% RT), KRK_TT 0.80%/side, KRK_TT_2X 1.60%/side",
          abs(COSTS["TEAM_FLOOR"] - 0.0035) < 1e-15 and abs(COSTS["TEAM_FLOOR_2X"] - 0.0070) < 1e-15 and COSTS["KRK_TT"] == 0.0080 and COSTS["KRK_TT_2X"] == 0.0160, "")

def lookahead_check():
    g = make_synth(40_000, seed=11)
    k = 25_000
    sig, R, Rv, ok = E.build_signals(g)
    g2 = {kk: (v.copy() if isinstance(v, np.ndarray) else v) for kk, v in g.items()}
    rng = np.random.default_rng(5)
    for kk in ("O", "H", "L", "C", "V"):
        g2[kk][k + 1:] = g2[kk][k + 1:] * (1 + 0.02 * rng.standard_normal(g["n"] - k - 1))
    sig2, R2, Rv2, ok2 = E.build_signals(g2)
    same_sig = all((sig[s][:k + 1] == sig2[s][:k + 1]).all() for s in E.SIGNALS) and np.array_equal(np.nan_to_num(R[:k + 1]), np.nan_to_num(R2[:k + 1]))
    check("no-lookahead: signals and R through bar k identical when all bars after k are altered", same_sig)
    recA = E.run_slice(g, 0, k, COSTS, controls=False); recB = E.run_slice(g2, 0, k, COSTS, controls=False)
    same_tr = all(a["rows"]["HL_TT_SLIP"]["total_return"] == b["rows"]["HL_TT_SLIP"]["total_return"] and a["n_trades"] == b["n_trades"] for a, b in zip(recA, recB))
    # trades must have exit before b=k so only bars <= k matter
    check("no-lookahead: all 42 variants' trades inside [0,k) identical when future bars altered", same_tr, f"{sum(r['n_trades'] for r in recA)} trades")

def run_arm(name, g, B_rand=4999, B_shuf=4999, seed=1):
    a, sp, n = split(g)
    t = time.time()
    tr = E.run_slice(g, a, sp, COSTS, controls=True, B_rand=B_rand, B_shuf=B_shuf, seed=seed)
    dt = time.time() - t
    allr = [("SYN", r) for r in tr]; E.finalize_holm(allr, M_TOTAL)
    t = time.time(); ho = E.run_slice(g, sp, n, COSTS, controls=False, seed=seed); dth = time.time() - t
    ver = {r["variant"]: E.edge_verdict(r, h) for r, h in zip(tr, ho)}
    return tr, ho, ver, dt, dth

def main():
    t_all = time.time()
    unit_checks(); amendment3_checks(); lookahead_check()
    # determinism
    gd = make_synth(60_000, seed=21)
    r1 = E.run_slice(gd, 0, 42_000, COSTS, controls=True, B_rand=499, B_shuf=99, seed=7); r2 = E.run_slice(gd, 0, 42_000, COSTS, controls=True, B_rand=499, B_shuf=99, seed=7)
    check("determinism: same seed -> identical results", json.dumps(r1, sort_keys=True, default=str) == json.dumps(r2, sort_keys=True, default=str))
    # null arms
    null_pass = 0; tg_gt3 = 0; cells = 0; pr = []; ps = []; null_info = []
    for sd in (101, 102, 103, 104):
        g = make_synth(seed=sd, edge=0)
        tr, ho, ver, dt, dth = run_arm("null", g, B_rand=999, B_shuf=299, seed=sd)
        null_pass += sum(1 for v in ver.values() if v["train_pass"])
        for r in tr:
            st = r["rows"]["HL_TT_SLIP"]; cells += 1
            if st["t_gate"] is not None and st["t_gate"] > 3: tg_gt3 += 1
        # zero-cost diagnostic row for p-value uniformity (controls forced)
        zr = E.run_slice(g, 0, int(0.7 * g["n"]), {"ZERO": 0.0, "HL_TT_SLIP": COSTS["HL_TT_SLIP"]}, controls=True, B_rand=299, B_shuf=99, seed=sd, force_controls_row="ZERO")
        for r in zr:
            c = r["rows"]["ZERO"].get("controls")
            if c and "p_random" in c: pr.append(c["p_random"]); ps.append(c["p_shuffle"])
        null_info.append({"seed": sd, "trades_total": sum(r["n_trades"] for r in tr), "best_t_gate_primary": max([r["rows"]["HL_TT_SLIP"]["t_gate"] for r in tr if r["rows"]["HL_TT_SLIP"]["t_gate"] is not None] or [None]),
                          "best_mean_net": max([r["rows"]["HL_TT_SLIP"]["mean_net"] for r in tr if r["rows"]["HL_TT_SLIP"]["mean_net"] is not None])})
    check("zero-edge arm: no variant passes the edge bar (4 series x 42 variants, m=126)", null_pass == 0, f"{null_pass} passes; cells t_gate>3 on primary row: {tg_gt3}/{cells}; {null_info}")
    pr = np.array(pr); ps = np.array(ps)
    check("null control p-values roughly uniform on zero-cost diagnostic row (random-entry): mean in [0.35,0.65], share p<0.05 <= 0.20",
          0.35 <= pr.mean() <= 0.65 and (pr < 0.05).mean() <= 0.20, f"n={len(pr)} mean={pr.mean():.3f} share<0.05={(pr<0.05).mean():.3f}")
    check("null control p-values roughly uniform (shuffled-timing): mean in [0.35,0.65], share p<0.05 <= 0.20",
          0.35 <= ps.mean() <= 0.65 and (ps < 0.05).mean() <= 0.20, f"n={len(ps)} mean={ps.mean():.3f} share<0.05={(ps<0.05).mean():.3f}")
    # planted arms
    plan = {1: ("momentum", ["a1-x3", "a1-x5", "a1-x15"], ["b1-x5", "c2-x5"]), 2: ("mean-reversion", ["b1-x3", "b1-x5"], ["a1-x5", "c1-x5"]), 3: ("pulse-follow", ["c1-x3", "c1-x5"], ["b1-x5", "a2-x5"]), 4: ("kalman-reversion (R1)", ["r1-x3", "r1-x5"], ["a1-x5", "c1-x5"])}
    timing = {}
    for edge, (nm, must, mustnot) in plan.items():
        g = make_synth(seed=200 + edge, edge=edge, bps=4.0)
        tr, ho, ver, dt, dth = run_arm(nm, g, seed=200 + edge)
        timing[nm] = {"train_s": dt, "holdout_s": dth, "bars": g["n"]}
        got = {v: ver[v] for v in must}
        passed = [v for v in must if ver[v]["edge_pass"]]
        check(f"planted {nm} edge detected: at least one of {must} passes train gates + Holm(m=126) + holdout", len(passed) >= 1,
              {v: {"t_gate": round(next(r for r in tr if r["variant"] == v)["rows"]["HL_TT_SLIP"]["t_gate"] or -99, 2), "holm": next(r for r in tr if r["variant"] == v).get("holm_p"), "train_pass": ver[v]["train_pass"], "edge_pass": ver[v]["edge_pass"]} for v in must})
        falsepos = [v for v in mustnot if ver[v]["edge_pass"]]
        check(f"planted {nm} edge: unrelated rules {mustnot} do not pass", len(falsepos) == 0, falsepos)
    results["timing"] = timing
    results["timing"]["total_s"] = time.time() - t_all
    npass = sum(c["pass"] for c in results["checks"]); results["summary"] = {"checks": len(results["checks"]), "passed": int(npass), "all_pass": npass == len(results["checks"])}
    json.dump(results, open(os.path.join(ROOT, "selftest-results.json"), "w"), indent=1, default=str)
    print("SELFTEST", results["summary"], "total_s", round(results["timing"]["total_s"], 1), flush=True)

if __name__ == "__main__": main()
