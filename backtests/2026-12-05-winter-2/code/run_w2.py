"""WINTER-2 REAL-DATA driver. GUARDED (PREREG sec 12). BACKTEST ONLY.
Refuses unless w2_guardlib.two_keys passes on backtests/PREREG-LOG.md (latest 'winter-2 CODE LOCK' row quoting the CODE-HASHES sha; then two DISTINCT
'winter-2 clearance' CLEARED rows after the latest CODE LOCK / winter-2 AMENDMENT row, each quoting the first 12 hex of PREREG.md's sha256 and the
SAME review prefix given by --review: one Overseer 3 only, one Lead Brain only). Before any price is read it re-verifies every file in CODE-HASHES.sha256,
PREREG.md, the 9 locked round-2 modules (via phi_common), every parquet in MANIFEST-10y.tsv and the manifest sha, and the BINANCEUS-FEES rule.
Usage (only after clearance):  nice -n 19 python3 code/run_w2.py train|holdout|final --review <hex8+> [--cum-trials N]   (N raise-only, >= 340)"""
import sys, os, json, hashlib, time
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; LOG = BASE.parent / "PREREG-LOG.md"
sys.path.insert(0, str(CODE))
PREREG_SHA = "c854a44bad08f0111050b6b3269c823d80ab7458d2df3d57ad1335be70384471"
WORKERS = 2
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def bus_check(text):
    import wc_common as W
    f = W.bus_fee_file()
    if f is None: return None, dict(status="not measured: BINANCEUS-FEES.md absent")
    if f == "AMBIGUOUS": sys.exit("REFUSED: BINANCEUS-FEES.md exists in both candidate locations")
    h = W.sha(f)
    if not any("BINANCEUS-FEES" in r and h in r for r in text.splitlines() if r.startswith("|")):
        sys.exit(f"REFUSED: {f} sha {h} is not logged in PREREG-LOG (row containing BINANCEUS-FEES and the full sha)")
    v, line = W.parse_bus_taker(f.read_text())
    return v, dict(status="measured" if v is not None else "not measured: " + line, file=str(f), sha=h, line=line, base_taker=v)

def verify_files():
    ch = BASE / "prereg" / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: prereg/CODE-HASHES.sha256 missing")
    bad = []
    for line in ch.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (BASE / f).exists() or sha(BASE / f) != h: bad.append(f)
    if not (BASE / "PREREG.md").exists() or sha(BASE / "PREREG.md") != PREREG_SHA: bad.append("PREREG.md")
    if (CODE / "__pycache__").exists(): bad.append("code/__pycache__ present")
    if bad: sys.exit(f"REFUSED: hash mismatch {bad}")
    verify_manifest(); return sha(ch)

def verify_manifest():
    import wc_common as W, pandas as pd
    snap = Path(W.SNAP)
    if sha(snap / "MANIFEST-10y.tsv") != W.MANIFEST_SHA: sys.exit("REFUSED: MANIFEST-10y.tsv sha mismatch")
    man = pd.read_csv(snap / "MANIFEST-10y.tsv", sep="\t")
    badd = [r.file for r in man.itertuples() if not (snap / r.file).exists() or sha(snap / r.file) != r.sha256]
    if badd: sys.exit(f"REFUSED: snapshot mismatch {badd[:5]}")
    if not W.SPREAD_CSV.exists(): sys.exit("REFUSED: Kraken spread CSV missing")
    return len(man)

def guard(review):
    import w2_guardlib as GL
    ch = verify_files(); text = LOG.read_text()
    ok, why = GL.two_keys(text, PREREG_SHA, ch, review)
    if not ok: sys.exit(f"REFUSED: {'; '.join(why)}. No real-price outcome run is allowed. No price was read.")
    bus, info = bus_check(text)
    return ch, bus, info

def _work(args):
    name, block, draws, bus = args
    import wc_common as W, w2_pipeline as PP, pandas as pd
    mkt = W.E.Market.from_snapshot(); cost = W.WCCost.build(bus)
    t = time.time(); r = PP.run_variant(mkt, name, block, cost, draws=draws)
    out = BASE / "results" / name; out.mkdir(parents=True, exist_ok=True)
    import w2_regime as RG, w2_dca as DD
    if "pairs" in r:
        pr = r.pop("pairs"); pr.to_csv(out / f"pairs-{block}.csv", index=False)
        RG.per_trade_dca(mkt, name, block, pr, cost, DD.block_end(block)).to_csv(out / f"per-trade-{block}.csv", index=False)   # AMENDMENT 1
        r["monthly_mean_g"].to_csv(out / f"monthly_mean_g-{block}.csv"); r["monthly_mean_g"] = {str(k): float(v) for k, v in r["monthly_mean_g"].items()}
    else:
        tr = r.pop("trades"); tr.to_csv(out / f"trades-{block}.csv", index=False)
        RG.per_trade_trading(mkt, name, block, tr).to_csv(out / f"per-trade-{block}.csv", index=False)                       # AMENDMENT 1; r.pop("fills").to_csv(out / f"fills-{block}.csv", index=False)
        r["daily_returns"].to_csv(out / f"equity_daily_returns-{block}.csv"); r["daily_returns"] = {str(k): float(v) for k, v in r["daily_returns"].items()}
        r["per_coin"] = PP.per_coin(tr) if len(tr) else {}; r["folds"] = PP.folds(tr, block) if len(tr) else {}
    r["wall_s"] = time.time() - t; print(f"{name} {block} done {r['wall_s']:.0f}s", flush=True)
    return name, r

def run_block(block, bus, n_cum, draws=1000):
    import multiprocessing as mp, pandas as pd
    import wc_common as W, w2_pipeline as PP, w2_signals as G
    with mp.get_context("fork").Pool(WORKERS) as pool:
        res = dict(pool.map(_work, [(n, block, draws, bus) for n in G.VARIANTS], chunksize=1))
    for n in res:
        if "monthly_mean_g" in res[n]: res[n]["monthly_mean_g"] = pd.Series({int(k): v for k, v in res[n]["monthly_mean_g"].items()})
        else: res[n]["daily_returns"] = pd.Series({int(k): v for k, v in res[n]["daily_returns"].items()})
    ss = PP.set_stats(res, n_cum)
    for n in res:
        for k in ("monthly_mean_g", "daily_returns"):
            if k in res[n]: res[n][k] = None
    return dict(block=block, SPLIT=W.C.SPLIT, END_EXCL=W.C.END_EXCL, WINDOW_START=W.C.WINDOW_START, variants=res, set=ss)

def main(block, review, n_cum):
    os.nice(max(0, 19 - os.nice(0)))
    import w2_pipeline as PPm
    if n_cum < PPm.N_CUM_MIN: sys.exit(f"REFUSED: --cum-trials {n_cum} is below the registered {PPm.N_CUM_MIN} (raise-only)")
    ch, bus, info = guard(review)
    out = BASE / f"results-{block}.json"; lock = BASE / "results-holdout.LOCK"
    if block in ("train", "holdout") and out.exists(): sys.exit(f"REFUSED: {out.name} exists (single run).")
    if block == "holdout":
        if lock.exists(): sys.exit("REFUSED: the holdout is single-run and has already been started.")
        if not (BASE / "results-train.json").exists(): sys.exit("REFUSED: run train first.")
        lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    if block in ("train", "holdout"):
        r = run_block(block, bus, n_cum); r.update(code_hashes_sha=ch, prereg_sha=PREREG_SHA, review=review, binance_us=info, n_cum=n_cum)
        json.dump(r, open(out, "w"), indent=1, default=str); print("wrote", out); return
    if block == "final":
        import final_w2; final_w2.main(BASE, ch, PREREG_SHA, bus, info, n_cum, chart_dir=BASE.parent.parent / "findings" / "market-regimes" / "charts")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout", "final") or "--review" not in a: sys.exit("usage: run_w2.py train|holdout|final --review <hex8+> [--cum-trials N]")
    i = a.index("--review"); rv = a[i + 1] if i + 1 < len(a) else ""
    nc = int(a[a.index("--cum-trials") + 1]) if "--cum-trials" in a else 340
    main(a[0], rv, nc)
