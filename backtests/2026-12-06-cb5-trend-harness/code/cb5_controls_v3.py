#!/usr/bin/env python3
"""CB-5 synthetic controls v3 (CONDITIONS-HX-COMMON-2026-12-06-O3.md section 2). SYNTHETIC DATA ONLY: no price file is read.
R3 / R3b / R4 exactly as tests/CONTROLS-FROZEN.json (seeds 1..200, planted strength frozen), at the rule cost (BTC 1.656828% round trip, 0.00828414 per side)
or the sensitivity cost (1.677864%, BCH-2), with B2 = B4 = 2000 and the Holm rule (m = 15) as pass condition. The raw-threshold rate is printed beside it.
usage: PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 cb5_controls_v3.py --cost rule|sens [--trials 200] [--workers 2] [--B 2000]
Harness v2 files are verified against CODE-HASHES.sha256 first and never edited."""
import sys, os, json, math, time, hashlib, argparse
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.dirname(HERE); HARN = os.path.join(os.path.dirname(STUDY), "_harness")
sys.path.insert(0, HARN); sys.path.insert(0, HERE)
import numpy as np
import hx_core as H, hx_gates as G, hx_synth as S
import cb5_holm as HM, cb5_labels as L
from multiprocessing import Pool

N = 2556; W = G.W_DEFAULT
COSTS = {"rule": dict(label="rule cost: BTC max snapshot 5.6828 bps", meas_bps=5.6828, rt=0.01656828, cs=0.00828414),
         "sens": dict(label="sensitivity: BCH-2 max snapshot 7.7864 bps", meas_bps=7.7864, rt=0.01677864, cs=0.00838932)}

def verify_harness():
    bad = []
    for line in open(os.path.join(HARN, "CODE-HASHES.sha256")):
        if not line.strip(): continue
        h, f = line.split(None, 1); f = f.strip()
        if hashlib.sha256(open(os.path.join(HARN, f), "rb").read()).hexdigest() != h: bad.append(f)
    if bad: sys.exit(f"REFUSED: harness v2 file(s) differ from CODE-HASHES.sha256: {bad}")
    return hashlib.sha256(open(os.path.join(HARN, "CODE-HASHES.sha256"), "rb").read()).hexdigest()

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return [(c - h) / d, (c + h) / d]

def trial(a):
    kind, seed, s_mu, B2, B4, cs = a
    rng = np.random.default_rng(seed)           # same draw order as the v2 controls: series first, then the grid
    if kind == "R3": o, c = S.null_series(N, rng); grid = S.randsign_grid(N, rng)
    elif kind == "R3b": o, c = S.null_series(N, rng); grid = G.make_grid("EMA")
    else: o, c = S.planted_series(N, rng, s_mu); grid = G.make_grid("EMA")
    r = G.four_gates(grid, o, c, cs, W=W, B2=B2, B4=B4, seed=seed)
    ev = HM.evaluate_chains({"c": r}, {"c": N - W})["c"]
    return dict(seed=seed, raw_pass=bool(r.get("passed_all") is True), adj_pass=bool(ev["passed_all_adjusted"]), stopped=r.get("stopped_at"),
                p2=ev["p2_raw"], p4=ev["p4_raw"], p2_adj=ev["p2_adj"], p4_adj=ev["p4_adj"])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cost", required=True, choices=list(COSTS)); ap.add_argument("--trials", type=int, default=200)
    ap.add_argument("--workers", type=int, default=2); ap.add_argument("--B", type=int, default=2000); ap.add_argument("--tag", default=None)
    a = ap.parse_args(); cfg = COSTS[a.cost]
    if os.environ.get("PYTHONDONTWRITEBYTECODE") != "1": sys.exit("REFUSED: PYTHONDONTWRITEBYTECODE=1 is required")
    assert abs(H.c_side(H.rt_cost(cfg["meas_bps"])) - cfg["cs"]) < 1e-12, "cost constant disagrees with hx_core.rt_cost"
    ch = verify_harness(); fz = json.load(open(os.path.join(HARN, "tests", "CONTROLS-FROZEN.json"))); s_mu = fz["S_MU"]
    tag = a.tag or f"{a.cost}-B{a.B}-n{a.trials}"; out = dict(tag=tag, cost=cfg, B2=a.B, B4=a.B, trials=a.trials, seeds=f"1..{a.trials}", s_mu=s_mu, harness_codehashes_sha=ch,
                                                           m=HM.M_FIXED, started=time.strftime("%Y-%m-%d %H:%M:%S %Z"), controls={}, perm_note=L.PERM_NOTE)
    print("harness v2 verified", ch[:16], "cost", cfg, flush=True)
    with Pool(a.workers) as pool:
        for kind in ("R3", "R3b", "R4"):
            t = time.time(); res = pool.map(trial, [(kind, 1 + i, s_mu, a.B, a.B, cfg["cs"]) for i in range(a.trials)], chunksize=1)
            ka = sum(r["adj_pass"] for r in res); kr = sum(r["raw_pass"] for r in res); stops = {}
            for r in res: stops[str(r["stopped"])] = stops.get(str(r["stopped"]), 0) + 1
            out["controls"][kind] = dict(adjusted_passes=ka, raw_passes=kr, trials=len(res), adjusted_rate=ka / len(res), raw_rate=kr / len(res),
                                         wilson95_adjusted=wilson(ka, len(res)), wilson95_raw=wilson(kr, len(res)), stopped_at=stops, seconds=round(time.time() - t),
                                         per_trial=res)
            print(kind, {k: v for k, v in out["controls"][kind].items() if k != "per_trial"}, flush=True)
    c = out["controls"]; r3, r3b, r4 = c["R3"]["adjusted_rate"], c["R3b"]["adjusted_rate"], c["R4"]["adjusted_rate"]
    out["bars"] = dict(R3_le_5pct=r3 <= 0.05, R3b_le_5pct=r3b <= 0.05, R4_ge_80pct=r4 >= 0.80)
    out["harness_validated"] = all(out["bars"].values())
    labels = [] if out["harness_validated"] else ["harness " + L.NOT_VALIDATED]
    if c["R4"]["wilson95_adjusted"][0] < 0.80: labels.append(L.POWER_MARGINAL)
    out["harness_labels"] = labels; out["finished"] = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    dst = os.path.join(STUDY, "controls-v3", f"controls-v3-{tag}.json")
    if os.path.exists(dst): sys.exit(f"REFUSED: {dst} exists (never overwrite)")
    with open(dst, "w") as fh: json.dump(out, fh, indent=1)
    print("bars", out["bars"], "validated", out["harness_validated"], "labels", labels, "->", dst, flush=True)
    sys.exit(0 if out["harness_validated"] else 3)

if __name__ == "__main__": main()
