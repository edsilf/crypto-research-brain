"""HX self-test (synthetic data only; reads PREREG-LOG.md text for the guard cases, reads no price data).
usage: python3 selftest.py [--controls]   -> tests/selftest-results.json
units + lookahead + engine arithmetic + guard cases + e2e pooled run always; --controls adds the 200-trial controls:
  R3 random-sign grid (K=25 telegraph processes, EMA-20/50-like turnover) on GARCH null series: full four-gate pass rate must be <= 5% of 200
  R3b EMA grid on GARCH null series (real rule, no edge): pass rate <= 5% of 200 (reported with the same bar)
  R4 planted persistent drift (s_mu frozen in CONTROLS) on EMA grid: full four-gate pass rate must be >= 80% of 200
Gate settings in controls = the registered ones: B2 = 1000, B4 = 200, W = 1461, N = 2556 bars, cost = Kraken-primary rule with the BTC measured 4.248 bps."""
import sys, os, json, math, hashlib, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import hx_core as H, hx_gates as G, hx_pool as P, hx_synth as S, hx_guard as GU
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "..", "PREREG-LOG.md")
N = 2556; CS = H.c_side(H.rt_cost(4.248))
CONTROLS = dict(N=N, B2=1000, B4=200, W=G.W_DEFAULT, trials=200, seeds="1..200", S_MU=None)   # S_MU filled from tests/CONTROLS-FROZEN.json
RES = []; FAILS = []

def check(name, cond, detail=""):
    RES.append(dict(name=name, passed=bool(cond), detail=str(detail)))
    if not cond: FAILS.append(name)

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return [(c - h) / d, (c + h) / d]

# ------------------------------------------------------------------ units
def units():
    rng = np.random.default_rng(11); o, c = S.null_series(1500, rng)
    # stats copy is the locked round-2 module
    sha = hashlib.sha256(open(os.path.join(HERE, "r2_stats_copy.py"), "rb").read()).hexdigest()
    check("U1 r2_stats_copy is byte-identical to round2 stats.py (sha 8b8c6efe...)", sha.startswith("8b8c6efe1fa9a31b"), sha)
    check("U2 cost rule: fee-only 1.60% RT; with 4.248 bps measured 1.64248% RT", abs(H.rt_cost(None) - 0.016) < 1e-12 and abs(H.rt_cost(4.248) - 0.0164248) < 1e-9, H.rt_cost(4.248))
    check("U3 cost rule floor 0.70% never below", H.rt_cost(-1e6) == 0.007, H.rt_cost(-1e6))
    # engine arithmetic by hand
    hold = np.array([0, 1, 1, 0.0]); R = np.array([0.0, 0.1, 0.2, 0.0]); cs = 0.01
    bn = H.bar_net(hold, R, cs); tr = H.trades(hold, R, cs)
    exact = 0.99 * 1.1 * 1.2 * 0.99 - 1
    check("U4 bar_net per-bar arithmetic", np.allclose(bn, [0, 0.09, 0.2, -0.01]), bn.tolist())
    check("U5 trade net = exact compounding with entry and exit cost", len(tr["net"]) == 1 and abs(tr["net"][0] - exact) < 1e-12, tr["net"].tolist())
    check("U6 trade gross", abs(tr["gross"][0] - (1.1 * 1.2 - 1)) < 1e-12, tr["gross"].tolist())
    hold = np.array([1, -1, -1, 0.0]); R = np.array([0.1, 0.05, -0.1, 0.0]); tr = H.trades(hold, R, 0.01)
    e1 = (1 - 0.01) * 1.1 * (1 - 0.01) - 1; e2 = (1 - 0.01) * (1 - 0.05) * (1 + 0.1) * (1 - 0.01) - 1
    check("U7 flip: exit leg to the old trade, entry leg to the new one", len(tr["net"]) == 2 and abs(tr["net"][0] - e1) < 1e-12 and abs(tr["net"][1] - e2) < 1e-12, tr["net"].tolist())
    check("U8 open trade at block end flagged right-censored", H.trades(np.array([1, 1, 1.0]), np.array([.1, .1, .1]), 0.0)["open"][0] == 1)
    hold = np.array([0, 0.5, 0.5, 0.5, 0.8, 0.0]); R = np.array([0, .1, .1, .1, .1, 0]); tr = H.trades(hold, R, 0.01)
    ex = (1 - 0.005) * 1.05 * 1.05 * 1.05 * (1 - 0.003) * 1.08 * (1 - 0.008) - 1
    check("U9 same-sign resize cost stays in the open trade", len(tr["net"]) == 1 and abs(tr["net"][0] - ex) < 1e-12, (tr["net"].tolist(), ex))
    # bar permutation
    o2, c2 = G.permute_bars(o, c, rng, 0)
    g1 = np.sort(np.log(o[1:] / c[:-1])); g2 = np.sort(np.log(o2[1:] / c2[:-1])); i1 = np.sort(np.log(c[1:] / o[1:])); i2 = np.sort(np.log(c2[1:] / o2[1:]))
    check("U10 permute_bars keeps first bar, final close and the multisets of gaps / intra-bar moves", o2[0] == o[0] and c2[0] == c[0] and abs(math.log(c2[-1] / c[-1])) < 1e-9 and np.allclose(g1, g2) and np.allclose(i1, i2))
    check("U11 permute_bars actually changes the path", np.abs(c2 - c).max() > 1.0)
    o3, c3 = G.permute_bars(o, c, rng, 800)
    check("U12 permute_bars(start=800) leaves bars <= 800 untouched, changes later ones", np.array_equal(o3[:801], o[:801]) and np.array_equal(c3[:801], c[:801]) and np.abs(c3[801:] - c[801:]).max() > 0.5)
    # grids
    check("U13 grid sizes EMA 50, DON 14, TSMOM 10 (74 trials)", [len(G.make_grid(f)) for f in ("EMA", "DON", "TSMOM")] == [50, 14, 10])
    # holm / dsr / pbo smoke on the copied module
    adj = P.holm([0.01, 0.2, 0.04], 3); check("U14 Holm m=3", np.allclose(adj, [0.03, 0.2, 0.08]), adj)
    d1 = P.dsr(np.random.default_rng(1).normal(0.002, 0.02, 1000), 1, 0.0); d2 = P.dsr(np.random.default_rng(1).normal(0.002, 0.02, 1000), 445, 0.001)
    check("U15 DSR falls when n_trials rises", d1["dsr"] > d2["dsr"], (d1["dsr"], d2["dsr"]))
    # v2 regression: a fixed-length RANDSIGN grid must give the same per-bar results on a shorter prefix (Gate 2 evaluates the first W bars only)
    rg = S.randsign_grid(1500, np.random.default_rng(9)); m = 900
    _, _, NKfull = G.grid_net(rg, o[:1500], c[:1500], 0.008); _, _, NKpre = G.grid_net(rg, o[:m], c[:m], 0.008)
    check("U18 RANDSIGN grid on a prefix equals the prefix of the full-length result and is finite", np.isfinite(NKpre).all() and np.allclose(NKpre[:, :m - 1], NKfull[:, :m - 1]), float(np.abs(NKpre).max()))
    # lookahead: truncation + future perturbation, every family and side
    bad = []
    for fam in ("EMA", "DON", "TSMOM"):
        for cfg in G.make_grid(fam)[::3]:
            full = G.holds_for(cfg, c)
            for m in (400, 900, 1300):
                trunc = G.holds_for(cfg, c[:m]); cp = c.copy(); cp[m:] = cp[m:] * np.exp(rng.normal(0, 0.2, len(cp) - m))
                pert = G.holds_for(cfg, cp)
                if not np.array_equal(trunc[:m], full[:m]): bad.append((cfg["name"], m, "truncation"))
                if not np.array_equal(pert[:m + 1], full[:m + 1]): bad.append((cfg["name"], m, "perturbation"))
    check("L1 lookahead: hold[k] unchanged by truncation and by perturbing closes with index >= k (all families, both sides)", not bad, bad[:3])
    # no position before warm-up
    check("L2 flat during warm-up (EMA slow 100, DON 120, TSMOM 365)", H.hold_ema_cross(c, 30, 100, True)[:100].sum() == 0 and H.hold_donchian(c, 120, True)[:121].sum() == 0 and H.hold_tsmom(c, 365, 60, .4, 1., .1, True)[:366].sum() == 0)
    # tsmom size cap and band
    h = H.hold_tsmom(c, 60, 60, 0.40, 1.0, 0.10, False)
    check("U16 TSMOM size within [0,1] long/flat", h.min() >= 0 and h.max() <= 1.0 + 1e-12, (h.min(), h.max()))
    # circular shift control: actual path equal to a shifted copy of itself gives p ~ 1
    hh = G.holds_for(G.make_grid("EMA")[7], c); Rr = H.bar_returns(o, c); p = G.circ_shift_p(hh, Rr, 0.008, 0, 1500, n=100, seed=1)
    check("U17 circ_shift_p returns a valid p", p is not None and 0 < p <= 1.0, p)

def guard_cases():
    job = "cb5"; ps = "a" * 64; ch = "b" * 64; rv = "c" * 16
    def row(t, d, note=""): return f"| 2026-12-06 {t} MST | {d} | x | {'0'*64} | {note} |"
    lock = row("16:00", f"{job} CODE LOCK (files)", f"CODE-HASHES {ch[:8]}")
    o3 = row("16:10", f"{job} clearance: OVERSEER 3 REVIEW (status CLEARED)", f"PREREG {ps[:12]} review {rv}")
    sa = row("16:12", f"{job} clearance: LEAD-BRAIN (CFO) key CLEARED", f"PREREG {ps[:12]} review {rv}")
    T = lambda *rows: "\n".join(rows)
    def ok(*rows, review=rv, p=ps, c=ch): return GU.two_keys(T(*rows), job, p, c, review)[0]
    check("G1 both keys after lock pass", ok(lock, o3, sa))
    check("G2 missing Lead Brain key refused", not ok(lock, o3))
    check("G3 missing Overseer 3 key refused", not ok(lock, sa))
    check("G4 keys before the lock refused", not ok(o3, sa, lock))
    check("G5 one row naming both refused", not ok(lock, row("16:10", f"{job} clearance: OVERSEER 3 and LEAD-BRAIN CLEARED", f"PREREG {ps[:12]} review {rv}")))
    check("G6 8-hex review prefix refused", not ok(lock, o3, sa, review="c" * 8))
    check("G7 wrong PREREG prefix refused", not ok(lock, o3, sa, p="d" * 64))
    check("G8 NOT CLEARED refused", not ok(lock, row("16:10", f"{job} clearance: OVERSEER 3 NOT CLEARED", f"PREREG {ps[:12]} review {rv}"), sa))
    check("G9 lock row must quote current CODE-HASHES", not ok(lock, o3, sa, c="e" * 64))
    check("G10 another job's keys refused", not GU.two_keys(T(lock, o3.replace(job, "other"), sa.replace(job, "other")), job, ps, ch, rv)[0])
    amend = row("16:11", f"{job} AMENDMENT 1 (x)")
    check("G11 key rows before a later amendment row refused", not ok(lock, o3, sa, amend))
    check("G12 a key row that says 'amendment' is not treated as an amendment", ok(lock, row("16:10", f"{job} clearance: OVERSEER 3 REVIEW CLEARED (not an amendment)", f"PREREG {ps[:12]} review {rv}"), sa))
    check("G13 no review prefix refused", not ok(lock, o3, sa, review=""))
    # real log: nothing for this job -> refuse
    txt = ""
    if os.path.exists(LOG):
        with open(LOG) as fh: txt = fh.read()
    okr, why = GU.two_keys(txt, "cb5", ps, ch, rv)
    check("G14 real PREREG-LOG.md: no cb5 keys -> refused", okr is False, why[:1])

def e2e():
    rng = np.random.default_rng(5); coins = {}
    for k, (name, n0) in enumerate([("A", 1500), ("B", 1500), ("C", 1100), ("D", 900)]):
        o, c = S.planted_series(n0, rng, 0.010) if k < 2 else S.null_series(n0, rng)
        ts = (1.5e9 + np.arange(n0) * 86400 + (0 if k < 2 else 400 * 86400)).astype(np.int64)
        coins[name] = dict(o=o, c=c, ts=ts, a_end=int(n0 * 0.7), cs=CS)
    grid = G.make_grid("EMA")
    r = P.family_block_a(grid, coins, 445, B=40, seed=1)
    check("E1 e2e: family_block_a returns pick, permutation p, DSR, PBO, trades", r["pick"]["name"] in [g["name"] for g in grid] and 0 < r["perm"]["p"] <= 1 and r["dsr"]["dsr"] is not None and r["pbo"].get("pbo") is not None and r["trades_pf"]["n"] > 0, (r["pick"]["name"], r["perm"]["p"], r["dsr"].get("dsr"), r["pbo"].get("pbo"), r["trades_pf"]["n"]))
    check("E2 e2e: planted coins give a small pooled permutation p at B=40 (<= 0.1)", r["perm"]["p"] <= 0.1, r["perm"]["p"])
    tg = P.team_gates(dict(r["trades_pf"], mean_net_2x=r["mean_net_2x"]), holm_p=r["perm"]["p"] * 3, dsr_v=r["dsr"]["dsr"], pbo_v=r["pbo"]["pbo"])
    check("E3 e2e: team_gates evaluates (T1..T6 keys present)", all(k in tg for k in ("T1_n>=100", "T2_t>3", "T3_net>0_pf_and_2x", "T4_holm<0.05", "T5_dsr>=0.95", "T6_pbo<=0.5")), list(tg))
    x = P.team_gates(dict(n=99, t_gate=9.0, mean_net=0.1, mean_net_2x=0.1)); y = P.team_gates(dict(n=500, t_gate=2.9, mean_net=0.1, mean_net_2x=0.1))
    check("E4 team bar: n=99 fails T1, t=2.9 fails T2", not x["T1_n>=100"] and not y["T2_t>3"])
    # block B isolation: Block A pooled series never contains Block B bars
    D, cnt = P.pooled_daily(grid, coins, "A"); Db, cb = P.pooled_daily(grid, coins, "B")
    pc = P.pooled_circ_shift_p(G.make_grid("EMA")[7], coins, "A", n=30, seed=2); bh = P.buy_and_hold_pooled(coins, "B")
    check("E6 pooled timing control and buy-and-hold baseline run", 0 < pc["p"] <= 1 and bh["days"] > 0, (pc, bh))
    coins2 = dict(coins); coins2["E"] = dict(o=coins["A"]["o"][:300], c=coins["A"]["c"][:300], ts=coins["A"]["ts"][:300] + 900 * 86400, a_end=0, cs=CS)
    D2, c2 = P.pooled_daily(grid, coins2, "A")
    check("E7 a coin with no Block A bars is skipped in Block A", int(np.nansum(c2)) == int(np.nansum(cnt)))
    check("E5 Block A and Block B pooled days do not overlap in listed-coin bars", int(np.nansum(cnt)) == sum(v["a_end"] for v in coins.values()) and int(np.nansum(cb)) == sum(len(v["ts"]) - v["a_end"] for v in coins.values()))

# ------------------------------------------------------------------ controls
def _trial(a):
    kind, seed, s_mu, B2, B4, W = a
    rng = np.random.default_rng(seed)
    if kind == "R3":
        o, c = S.null_series(N, rng); grid = S.randsign_grid(N, rng)
    elif kind == "R3b":
        o, c = S.null_series(N, rng); grid = G.make_grid("EMA")
    else:
        o, c = S.planted_series(N, rng, s_mu); grid = G.make_grid("EMA")
    r = G.four_gates(grid, o, c, CS, W=W, B2=B2, B4=B4, seed=seed)
    return dict(passed=bool(r.get("passed_all") is True), stopped=r.get("stopped_at"))

def controls():
    fz = json.load(open(os.path.join(HERE, "tests", "CONTROLS-FROZEN.json"))); s_mu = fz["S_MU"]; CONTROLS["S_MU"] = s_mu
    out = {}
    with Pool(3) as pool:
        for kind in ("R3", "R3b", "R4"):
            t = time.time(); res = pool.map(_trial, [(kind, 1 + i, s_mu, CONTROLS["B2"], CONTROLS["B4"], CONTROLS["W"]) for i in range(CONTROLS["trials"])])
            k = sum(r["passed"] for r in res); stops = {}
            for r in res: stops[str(r["stopped"])] = stops.get(str(r["stopped"]), 0) + 1
            out[kind] = dict(passes=k, trials=len(res), rate=k / len(res), wilson95=wilson(k, len(res)), stopped_at=stops, seconds=round(time.time() - t))
            print(kind, out[kind], flush=True)
    check("C1 R3 random-sign grid passes all four gates in <= 5% of 200 trials", out["R3"]["rate"] <= 0.05, out["R3"])
    check("C2 R3b EMA grid on null series passes all four gates in <= 5% of 200 trials", out["R3b"]["rate"] <= 0.05, out["R3b"])
    check("C3 R4 planted drift passes all four gates in >= 80% of 200 trials", out["R4"]["rate"] >= 0.80, out["R4"])
    return out

if __name__ == "__main__":
    t0 = time.time(); units(); guard_cases(); e2e()
    ctl = controls() if "--controls" in sys.argv else None
    summ = dict(n_checks=len(RES), n_pass=sum(r["passed"] for r in RES), failed=FAILS, controls_run=ctl is not None, controls=ctl, controls_cfg=CONTROLS,
                seconds=round(time.time() - t0), checks=RES)
    with open(os.path.join(HERE, "tests", "selftest-results.json"), "w") as fh: json.dump(summ, fh, indent=1)
    print(f"{summ['n_pass']}/{summ['n_checks']} PASS; failed: {FAILS}")
    sys.exit(1 if FAILS else 0)
