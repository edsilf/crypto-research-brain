#!/usr/bin/env python3
"""CB-5 run driver (PREREG-HX-COMMON sections 5-11 as changed by CONDITIONS-HX-COMMON-2026-12-06-O3.md). BACKTEST ONLY, SCREEN.
Stages: train (Block A) -> holdout (Block B, once) -> report. Real runs refuse to start without: PYTHONDONTWRITEBYTECODE=1, ops/pretrain_clean.py plus the
_harness/__pycache__ cleanup, harness v2 and study file hashes, data hashes, and two distinct post-lock keys in PREREG-LOG.md (Overseer 3 and Lead Brain) that quote
the PREREG-HX-COMMON prefix, the review prefix (16+ hex) and the first 12 hex of the conditions file.
usage (real, only after both keys): PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 cb5_driver.py train|holdout|report --review <16+hex> --dsr-n-log <int>
Nothing in this file runs on import. The pipeline functions take a coin dict, so the synthetic self-test can run the whole chain on made-up data."""
import sys, os, re, json, math, time, shutil, hashlib, subprocess, argparse
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.dirname(HERE); BT = os.path.dirname(STUDY); BR = os.path.dirname(BT)
HARN = os.path.join(BT, "_harness"); LOGF = os.path.join(BT, "PREREG-LOG.md"); JOB = "cb5"
sys.path.insert(0, HARN); sys.path.insert(0, HERE)
import numpy as np
import hx_core as H, hx_gates as G, hx_pool as P, hx_guard as GU
from r2_stats_copy import holm as r2_holm, dsr as r2_dsr
import cb5_holm as HM, cb5_labels as L, cb5_venues as V, cb5_whatif as WI
from multiprocessing import Pool

FAMILIES = ["EMA", "DON", "TSMOM"]; W = G.W_DEFAULT; DAY = 86400
B2_COIN = 2000; B4_COIN = 2000; B_FAMILY = 1000; N_CIRC = 200; N_OWN = 74; N_FLOOR = 371
EXPECTED_ELIGIBLE = ["BCH-2", "BTC", "ETC", "ETH", "LTC"]      # APPENDIX-A-counts.json four_gate_series (counts only)
PINS = {  # full sha256 of the preregistration files (verified at start)
    "prereg/PREREG-HX-COMMON.md": "233eae65f7500400b91995ce10540cc85c4870300b86b3f188529b2a4c756051",
    "prereg/CONDITIONS-HX-COMMON-2026-12-06-O3.md": "383794ef22cef2456394eb0855e7920cca64db53fd8fc1a39497eb418e199430"}
PREREG12 = PINS["prereg/PREREG-HX-COMMON.md"][:12]; COND12 = PINS["prereg/CONDITIONS-HX-COMMON-2026-12-06-O3.md"][:12]

def sha(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()

def jdump(o, p):
    def d(x):
        if isinstance(x, np.bool_): return bool(x)
        if isinstance(x, (np.integer,)): return int(x)
        if isinstance(x, (np.floating,)): return float(x)
        if isinstance(x, np.ndarray): return x.tolist()
        if isinstance(x, (set, tuple)): return list(x)
        raise TypeError(type(x))
    with open(p, "w") as fh: json.dump(o, fh, indent=1, default=d)

# ------------------------------------------------------------------ start-up refusals (real runs)
def clean_pycache(roots=None):
    """own fallback (kept even after ops/pretrain_clean.py is extended): remove __pycache__ under _harness and the study's code/, then refuse if any .pyc remains."""
    roots = roots or (HARN, HERE)
    for root in roots:
        for r, ds, fs in os.walk(root):
            if "__pycache__" in ds: shutil.rmtree(os.path.join(r, "__pycache__")); ds.remove("__pycache__")
    left = [os.path.join(r, f) for root in roots for r, ds, fs in os.walk(root) for f in fs if f.endswith(".pyc")]
    if left: sys.exit(f"REFUSED: .pyc files remain: {left}")

def verify_lists():
    """harness v2 list, then the study list CODE-HASHES.sha256 (code, pinned fees, prereg files, v3 controls results). Returns sha256 of the study list."""
    for base, lst in ((HARN, "CODE-HASHES.sha256"), (STUDY, "CODE-HASHES.sha256")):
        for line in open(os.path.join(base, lst)):
            if not line.strip(): continue
            h, f = line.split(None, 1); f = f.strip()
            if sha(os.path.join(base, f)) != h: sys.exit(f"REFUSED: {base}/{f} differs from {lst}")
    for f, h in PINS.items():
        if sha(os.path.join(STUDY, f)) != h: sys.exit(f"REFUSED: {f} sha differs from the pinned value")
    return sha(os.path.join(STUDY, "CODE-HASHES.sha256"))

def keys_ok(text, codehash_sha, review):
    """hx_guard.two_keys on the log, with the extra rule that each key row quotes the conditions-file prefix (12 hex)."""
    rows = GU.table_rows(text); keep = []
    for r in rows:
        if re.search(r"cb5 clearance", GU.cols(r)["desc"], re.I) and COND12 not in r: continue
        keep.append(r)
    return GU.two_keys("\n".join(keep), JOB, PINS["prereg/PREREG-HX-COMMON.md"], codehash_sha, review)

def log_max_n(text):
    """highest N figure on the log (keyword-anchored, 4-5 digit); the operator also passes --dsr-n-log read by eye, and the larger value is used (raise-only)"""
    best = 0
    for m in re.finditer(r"(?:N_log plus own configs|N_log|DSR N(?: floor)?|N floor|cumulative N\*?|N_CUM|n_trials)\D{0,24}?(\d{4,5})", text): best = max(best, int(m.group(1)))
    return best

def startup(stage, review, dsr_n_log):
    if os.environ.get("PYTHONDONTWRITEBYTECODE") != "1": sys.exit("REFUSED: PYTHONDONTWRITEBYTECODE=1 is required")
    if stage in ("train", "holdout"):
        r = subprocess.run([sys.executable, os.path.join(BR, "ops", "pretrain_clean.py"), os.path.basename(STUDY), "--include-harness"], capture_output=True, text=True); print(r.stdout.strip(), r.stderr.strip())
        if r.returncode != 0: sys.exit("REFUSED: ops/pretrain_clean.py failed")
    clean_pycache(); chs = verify_lists()
    text = open(LOGF).read(); ok, why = keys_ok(text, chs, review)
    if not ok: sys.exit("REFUSED (keys): " + "; ".join(why))
    n = max(N_FLOOR, log_max_n(text), int(dsr_n_log or 0)) + N_OWN
    print(f"start-up OK: study CODE-HASHES {chs[:16]}, keys ok, DSR N = {n} (log max {log_max_n(text)}, operator {dsr_n_log})", flush=True); return n, chs

# ------------------------------------------------------------------ trades with detail (per-trade csv, regimes)
def regime_label(c, e):
    if e - 91 < 0: return "Unlabeled"
    r = c[e - 1] / c[e - 91] - 1.0
    return "Rising" if r > 0.15 else ("Falling" if r < -0.15 else "Sideways")

def trades_detail(cfg, coins, which, cost_mult=1.0):
    lo, nd = P._day_index(coins, which); D, cnt = P.pooled_daily([cfg], coins, which, cost_mult); x = np.where(np.isnan(D[0]), 0.0, D[0]); eq = np.cumprod(1.0 + x); rows = []
    for name, v in coins.items():
        a0, a1 = P._span(v, which)
        if a1 <= a0: continue
        hold = G.holds_for(cfg, v["c"]); R = H.bar_returns(v["o"], v["c"]); pp = H.price_points(v["o"], v["c"])
        t1 = H.trades(hold, R, cost_mult * v["cs"], a0, a1); t0 = H.trades(hold, R, 0.0, a0, a1); t2 = H.trades(hold, R, 2 * v["cs"], a0, a1)
        for j in range(len(t1["entry"])):
            if t1["open"][j]: continue
            e = int(t1["entry"][j]); xx = int(t1["exit"][j]); de = int(v["ts"][e]) // DAY - lo; dx = min(int(v["ts"][min(xx, len(v["ts"]) - 1)]) // DAY - lo, nd - 1)
            n_listed = cnt[de] if not np.isnan(cnt[de]) else 1.0
            rows.append(dict(series=name, coin=v["coin"], config=cfg["name"], side="long" if t1["side"][j] > 0 else "short", entry_ts=int(v["ts"][e]),
                             entry_utc=time.strftime("%Y-%m-%d %H:%M", time.gmtime(int(v["ts"][e]))), entry_mst=time.strftime("%Y-%m-%d %H:%M", time.gmtime(int(v["ts"][e]) - 7 * 3600)),
                             exit_ts=int(v["ts"][min(xx, len(v["ts"]) - 1)]), entry_price=float(pp[e]), exit_price=float(pp[xx]), gross=float(t0["net"][j]), net_before_fee=float(t0["net"][j]),
                             net_1x=float(t1["net"][j]), net_2x=float(t2["net"][j]), roe_at_entry=float(t1["net"][j] / n_listed), equity_after_pooled=float(eq[dx]), regime=regime_label(v["c"], e)))
    return rows

def write_csv(rows, path):
    import csv
    cols = list(rows[0]) if rows else ["series"]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); [w.writerow(r) for r in rows]

def _chain(a):
    key, grid, o, c, cs, seed, B2, B4 = a
    return key, G.four_gates(grid, o, c, cs, W=W, B2=B2, B4=B4, seed=seed)

# ------------------------------------------------------------------ train (Block A)
def run_train(coins, out, n_launch, B_fam=B_FAMILY, B2=B2_COIN, B4=B4_COIN, n_circ=N_CIRC, expected_eligible=EXPECTED_ELIGIBLE, workers=2, harness_labels=None):
    os.makedirs(out, exist_ok=True); t0 = time.time(); res = dict(stage="train", n_launch=n_launch, B_family=B_fam, B2_coin=B2, B4_coin=B4, n_circ=n_circ, perm_note=L.PERM_NOTE,
                                                                 labels=L.verdict_labels(block="A"), harness_labels=harness_labels or [], families={})
    elig = sorted(k for k, v in coins.items() if v["a_end"] >= W + 365)
    if expected_eligible is not None and elig != sorted(expected_eligible): sys.exit(f"STOP: eligible four-gate series {elig} differ from the registered {sorted(expected_eligible)}; m stays 15, nothing changed, report")
    if len(elig) * len(FAMILIES) > HM.M_FIXED: sys.exit(f"STOP: {len(elig) * len(FAMILIES)} chains exceed m = {HM.M_FIXED}")
    res["eligible_series"] = elig
    # family level
    p2s = []
    for fi, fam in enumerate(FAMILIES):
        grid = G.make_grid(fam); fb = P.family_block_a(grid, coins, n_launch, B=B_fam, seed=100 + fi); k = fb["pick"]["idx"]
        D, cnt = P.pooled_daily(grid, coins, "A"); m, sh, X = P.config_stats(D); sd_all = X.std(axis=1, ddof=1)
        sr_daily = np.where(sd_all > 0, m / np.where(sd_all > 0, sd_all, 1.0), 0.0); var_sr = float(np.var(sr_daily, ddof=1))
        dsr_alt = {str(n): r2_dsr(X[k], n, var_sr if np.isfinite(var_sr) else 0.0) for n in (N_FLOOR, N_OWN, 1)}
        circ = P.pooled_circ_shift_p(grid[k], coins, "A", n=n_circ, seed=200 + fi)
        detail = trades_detail(grid[k], coins, "A", 1.0)
        if detail: write_csv(detail, os.path.join(out, f"per-trade-train-{fam}.csv"))
        eqd = np.where(np.isnan(D[k]), 0.0, D[k]); jdump(dict(daily_net=eqd, equity=np.cumprod(1.0 + eqd)), os.path.join(out, f"equity-train-{fam}.json"))
        res["families"][fam] = dict(grid=[g["name"] for g in grid], pick=fb["pick"], perm=fb["perm"], dsr=fb["dsr"], dsr_alt=dsr_alt, pbo=fb["pbo"], trades=fb["trades_pf"],
                                    mean_net_2x=fb["mean_net_2x"], grid_sharpes=fb["grid_sharpes"], circ=circ, n_trades_detail=len(detail), var_sr=var_sr)
        p2s.append(fb["perm"]["p"])
    hp = r2_holm(p2s, 3)
    for fam, a in zip(FAMILIES, hp):
        f = res["families"][fam]; f["holm_p_family"] = a
        bl = dict(f["trades"], mean_net_2x=f["mean_net_2x"]); g = P.team_gates(bl, holm_p=a, dsr_v=f["dsr"]["dsr"], pbo_v=f["pbo"].get("pbo"), ctrl_p=f["circ"]["p"])
        if f["dsr"]["dsr"] is None: g["T5_dsr>=0.95"] = False
        if f["pbo"].get("pbo") is None: g["T6_pbo<=0.5"] = False
        g["passed"] = all(v for k, v in g.items() if k != "passed"); f["team_gates"] = g
        if f["trades"]["n"] < 100: f["insufficient"] = L.INSUFFICIENT
    # per-coin four-gate chains (B2 = B4 = 2000, Holm m = 15)
    tasks = []; oos = {}
    for fi, fam in enumerate(FAMILIES):
        grid = G.make_grid(fam)
        for si, name in enumerate(elig):
            v = coins[name]; a = v["a_end"]; key = f"{fam}|{name}"; oos[key] = a - W
            tasks.append((key, grid, v["o"][:a], v["c"][:a], v["cs"], 5000 + 100 * fi + si, B2, B4))
    if workers > 1:
        with Pool(workers) as pool: raw = dict(pool.map(_chain, tasks, chunksize=1))
    else: raw = dict(_chain(t) for t in tasks)
    ev = HM.evaluate_chains(raw, oos)
    res["coin_chains"] = {k: dict(ev[k], gates={g: raw[k].get(g) for g in ("G1", "G2", "G3", "G4")}, perm_note=L.PERM_NOTE, oos_bars=oos[k]) for k in raw}
    for fam in FAMILIES:
        f = res["families"][fam]; f["chain_requirement_met"] = any(v["passed_all_adjusted"] for k, v in ev.items() if k.startswith(fam + "|"))
        f["train_gates_passed"] = bool(f["team_gates"]["passed"] and f["chain_requirement_met"])
        f["status"] = ("CANDIDATE (SCREEN), viewed window, forward confirmation required" if f["train_gates_passed"] else
                       (f["insufficient"] if f.get("insufficient") else "FAIL on train gates (SCREEN)"))
    res["seconds"] = round(time.time() - t0); jdump(res, os.path.join(out, "train.json")); return res

# ------------------------------------------------------------------ holdout (Block B, once)
def run_holdout(coins, out, harness_labels=None, n_circ=N_CIRC):
    marker = os.path.join(out, "HOLDOUT-STARTED")
    try: fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError: sys.exit("REFUSED: the holdout marker exists; Block B is read once")
    os.write(fd, time.strftime("started %Y-%m-%d %H:%M:%S %Z\n").encode()); os.close(fd)
    tr = json.load(open(os.path.join(out, "train.json"))); res = dict(stage="holdout", perm_note=L.PERM_NOTE, labels=L.verdict_labels(block="B"), harness_labels=harness_labels or [], families={})
    for fi, fam in enumerate(FAMILIES):
        grid = G.make_grid(fam); k = tr["families"][fam]["pick"]["idx"]; cfg = grid[k]
        t1 = P.pooled_trades(cfg, coins, "B", 1.0); st = P.trade_gate_stats(t1); t2 = P.pooled_trades(cfg, coins, "B", 2.0)
        m2x = float(t2["net"].mean()) if len(t2["net"]) else None
        circ = P.pooled_circ_shift_p(cfg, coins, "B", n=n_circ, seed=300 + fi)
        g = P.team_gates(dict(st, mean_net_2x=m2x), ctrl_p=circ["p"])
        detail = trades_detail(cfg, coins, "B", 1.0)
        if detail: write_csv(detail, os.path.join(out, f"per-trade-holdout-{fam}.csv"))
        D, cnt = P.pooled_daily([cfg], coins, "B"); x = D[0][~np.isnan(D[0])]
        res["families"][fam] = dict(pick=cfg["name"], pick_idx=k, trades=st, mean_net_2x=m2x, circ=circ, team_gates_T1_T3_T7=g, total_return=H.total_return(x), max_dd=H.max_drawdown(x),
                                    sharpe=H.sharpe_ann(x), bh_with_exit=WI.bh_pooled_block(coins, "B", 1.0, True), bh_harness_entry_only=P.buy_and_hold_pooled(coins, "B"),
                                    insufficient=(L.INSUFFICIENT if st["n"] < 100 else None), train_gates_passed=tr["families"][fam]["train_gates_passed"],
                                    status=("INFORMATION-ONLY: " + ("train gates passed" if tr["families"][fam]["train_gates_passed"] else "train gates not passed; holdout for the record")))
    jdump(res, os.path.join(out, "holdout.json")); return res

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("stage", choices=["train", "holdout", "report"]); ap.add_argument("--review", required=True); ap.add_argument("--dsr-n-log", type=int, default=0)
    a = ap.parse_args(); n, chs = startup(a.stage, a.review, a.dsr_n_log)
    import cb5_data as C, cb5_report as R
    out = os.path.join(STUDY, "results"); os.makedirs(out, exist_ok=True)
    ctl = R.controls_summary(); labels = ctl["harness_labels"]
    if a.stage == "train":
        if os.path.exists(os.path.join(out, "train.json")): sys.exit("REFUSED: train.json exists")
        coins = C.load_series(True); run_train(coins, out, n, harness_labels=labels)
    elif a.stage == "holdout":
        if not os.path.exists(os.path.join(out, "train.json")): sys.exit("REFUSED: no train.json")
        coins = C.load_series(True); run_holdout(coins, out, harness_labels=labels)
    else:
        coins = C.load_series(True); R.write_report(coins, out, STUDY, chs)

if __name__ == "__main__": main()
