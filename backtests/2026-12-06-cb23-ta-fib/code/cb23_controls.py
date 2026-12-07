"""CB-23 synthetic controls for the event extension (PREREG-CB23-COMMON section 6 / NOTE 3 C-o3). SYNTHETIC DATA ONLY; no real series is read.
 R3-E  : random-entry grid (25 configs) on GARCH(1,1) OHLCV nulls, seeds 1..200;           bar: Holm-adjusted chain pass rate <= 5%
 R3b-E : CH-REG break grid (240 configs) on nulls, seeds 1..200;                           bar: <= 5%
 R4-E  : CH-REG break grid on planted AR(1) drift over GARCH noise, seeds 1..200;          bar: >= 80%  (Wilson 95% lower bound reported)
 Rule cost 0.00828414 per side (1.656828% round trip, BTC); ETH row 0.00812898 per side (1.625796% RT). B2 = B4 = 2,000, Holm m = 14 (padded with p = 1).
 Planted drift strength is calibrated on seeds 100001+ (disjoint from 1..200) with `calibrate` and frozen in tests/CONTROLS-EVENT-FROZEN.json BEFORE `run`.
Usage: cb23_controls.py calibrate | run <R3E|R3bE|R4E> <btc|eth> | summary   (nice -n 19; --workers <= 2)"""
import sys, os, json, math, time, hashlib, argparse
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import hx_event as E, cb23_fast as F, cb23_synth as SY, cb23_holm as HM

N_BARS = 2556; W = 1461; B2 = 2000; B4 = 2000; M_HOLM = 14
CS = {"btc": 0.00828414, "eth": 0.00812898}
FROZEN = os.path.join(STUDY, "tests", "CONTROLS-EVENT-FROZEN.json")
OUT = os.path.join(STUDY, "controls-event")
LADDER = (0.006, 0.008, 0.011, 0.014, 0.018, 0.024); CAL_SEEDS = list(range(100001, 100021)); CAL_BAR = 18   # of 20

def sha(p):
    h = hashlib.sha256(); h.update(open(p, "rb").read()); return h.hexdigest()

def one_trial(args):
    kind, seed, coin, s_mu, b2, b4 = args; cs = CS[coin]; t0 = time.time()
    if kind == "R3E":
        d = SY.null_bars(seed, N_BARS); fn = F.random_net_fn(F.make_random_sigs(N_BARS, seed)); names = F.random_names(); gf = lambda bars, c: fn(bars, c)
    elif kind == "R3bE":
        d = SY.null_bars(seed, N_BARS); names = F.ch_break_names(); gf = lambda bars, c: F.ch_break_net(bars, c)
    else:
        d = SY.planted_bars(seed, N_BARS, s_mu); names = F.ch_break_names(); gf = lambda bars, c: F.ch_break_net(bars, c)
    r = E.four_gates_event(gf, names, d, cs, W=W, B2=b2, B4=b4, seed=seed)
    ev = HM.evaluate_chains({"c": r}, {"c": N_BARS - W}, M_HOLM)["c"]
    return dict(kind=kind, seed=seed, coin=coin, s_mu=s_mu, B2=b2, B4=b4, raw_pass=bool(r.get("passed_all")), adj_pass=bool(ev["passed_all_adjusted"]),
                stopped_at=r.get("stopped_at"), g1=r.get("G1"), p2=r.get("G2", {}).get("p"), p4=r.get("G4", {}).get("p"), p2_adj=ev["p2_adj"], p4_adj=ev["p4_adj"], secs=round(time.time() - t0, 1))

def wilson(k, n, z=1.959964):
    p = k / n; den = 1 + z * z / n; ctr = (p + z * z / (2 * n)) / den; hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return ctr - hw, ctr + hw

def _run(tasks, path, workers):
    done = set()
    if os.path.exists(path):
        for ln in open(path):
            try: done.add(json.loads(ln)["seed"])
            except Exception: pass
    todo = [t for t in tasks if t[1] not in done]
    with Pool(workers) as pool, open(path, "a") as f:
        for r in pool.imap_unordered(one_trial, todo, chunksize=1):
            f.write(json.dumps(r) + "\n"); f.flush()
    return [json.loads(ln) for ln in open(path)]

def calibrate(workers):
    os.makedirs(os.path.join(STUDY, "tests"), exist_ok=True); os.makedirs(OUT, exist_ok=True)
    if os.path.exists(FROZEN): sys.exit("CONTROLS-EVENT-FROZEN.json already exists: calibration is a one-time step")
    table = {}; chosen = None
    for s in LADDER:
        rs = _run([("R4E", sd, "btc", s, B2, B4) for sd in CAL_SEEDS], os.path.join(OUT, f"calibration_R4E_btc_smu{s}.jsonl"), workers)
        k = sum(r["adj_pass"] for r in rs); table[str(s)] = dict(adj_pass=k, n=len(rs), raw_pass=sum(r["raw_pass"] for r in rs)); print("calib", s, table[str(s)], flush=True)
        if chosen is None and k >= CAL_BAR: chosen = s; break
    code = {f: sha(os.path.join(HERE, f)) for f in ("hx_event.py", "cb23_fast.py", "cb23_synth.py", "cb23_holm.py", "cb23_controls.py")}
    fz = dict(frozen_at=time.strftime("%Y-%m-%d %H:%M %Z"), n_bars=N_BARS, W=W, B2=B2, B4=B4, holm_m=M_HOLM, cs=CS, rt_pct=dict(btc=1.656828, eth=1.625796),
              planted=dict(s_mu=chosen, rho=0.97, sigma0=0.03, generator="hx_synth.planted_series (harness v2) + cb23_synth OHLCV overlay"),
              ladder=list(LADDER), calibration_seeds="100001..100020", calibration_bar=f">= {CAL_BAR} of 20 Holm-adjusted chain passes", calibration_table=table,
              calibration_result=("chosen" if chosen else "NO LADDER STEP REACHED THE CALIBRATION BAR: R4-E planted strength not set; study is NOT VALIDATED"),
              control_seeds="1..200", bars=dict(R3E="<= 5% adjusted", R3bE="<= 5% adjusted", R4E=">= 80% adjusted"), code_sha256=code)
    json.dump(fz, open(FROZEN, "w"), indent=1); os.chmod(FROZEN, 0o444); print("frozen", chosen, flush=True)

def run(kind, coin, workers):
    fz = json.load(open(FROZEN)); s_mu = fz["planted"]["s_mu"]
    if kind == "R4E" and s_mu is None: sys.exit("no frozen planted strength")
    for f, h in fz["code_sha256"].items():
        if f != "cb23_controls.py" and sha(os.path.join(HERE, f)) != h: sys.exit(f"{f} changed after the freeze")
    os.makedirs(OUT, exist_ok=True)
    return _run([(kind, sd, coin, s_mu, B2, B4) for sd in range(1, 201)], os.path.join(OUT, f"trials_{kind}_{coin}.jsonl"), workers)

BARS = {"R3E": ("<=", 0.05), "R3bE": ("<=", 0.05), "R4E": (">=", 0.80)}
def summarize(kind, coin):
    p = os.path.join(OUT, f"trials_{kind}_{coin}.jsonl")
    if not os.path.exists(p): return None
    rs = [json.loads(ln) for ln in open(p)]; n = len(rs); k = sum(r["adj_pass"] for r in rs); kr = sum(r["raw_pass"] for r in rs); lo, hi = wilson(k, n)
    op, thr = BARS[kind]; rate = k / n; met = (rate <= thr) if op == "<=" else (rate >= thr)
    stops = {}
    for r in rs: stops[str(r["stopped_at"])] = stops.get(str(r["stopped_at"]), 0) + 1
    return dict(kind=kind, coin=coin, trials=n, seeds_complete=(sorted(r["seed"] for r in rs) == list(range(1, 201))), adj_pass=k, adj_rate=rate, wilson95=[lo, hi], raw_pass=kr, raw_rate=kr / n,
                bar=f"{op} {thr}", bar_met=bool(met and n == 200), stopped_at=stops, mean_secs=float(np.mean([r["secs"] for r in rs])), s_mu=rs[0]["s_mu"] if kind == "R4E" else None)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("kind", nargs="?"); ap.add_argument("coin", nargs="?"); ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    if a.workers > 2: sys.exit("at most 2 workers")
    if os.environ.get("PYTHONDONTWRITEBYTECODE") != "1": sys.exit("set PYTHONDONTWRITEBYTECODE=1")
    if a.cmd == "calibrate": calibrate(a.workers)
    elif a.cmd == "run": run(a.kind, a.coin, a.workers); print(json.dumps(summarize(a.kind, a.coin), indent=1))
    elif a.cmd == "summary": print(json.dumps({f"{k}_{c}": summarize(k, c) for k in BARS for c in CS}, indent=1))
