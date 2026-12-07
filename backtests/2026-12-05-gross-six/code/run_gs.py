#!/usr/bin/env python3
"""GROSS-SIX driver (PREREG.md). BACKTEST ONLY, DESCRIPTIVE. Guarded: refuses every real-price run until two 'gross-six clearance' CLEARED rows
(Overseer 3 only, Lead Brain only) quoting the PREREG prefix and the same review prefix sit on PREREG-LOG.md after the last gross-six CODE LOCK row.
  nice -n 19 python3 code/run_gs.py train   --review <hex8+> [--cum-trials N]       # Block A, single run
  nice -n 19 python3 code/run_gs.py holdout --review <hex8+> [--cum-trials N]       # Block B + full window, ONCE (results-holdout.LOCK)
  nice -n 19 python3 code/run_gs.py final   --review <hex8+> [--cum-trials N] [--weekly-dow-best PATH]   # controls, comparisons, regimes, report"""
import sys, os
sys.dont_write_bytecode = True
from pathlib import Path
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; LOG = BASE.parent / "PREREG-LOG.md"
if str(CODE) not in sys.path: sys.path.insert(0, str(CODE))
import json, time, argparse
PREREG_SHA = "08e2ba0e8d8004de454446cf99c7649bdb5e09b52c434411a83fa905881003a8"
N_CUM_FLOOR = 352; WORKERS = 2; B_PERM = 10000
CTX = None

def verify_code(base=BASE):
    import gs_common as GC
    ch = base / "prereg" / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: prereg/CODE-HASHES.sha256 missing (no CODE LOCK)")
    for ln in ch.read_text().splitlines():
        h, f = ln.split(None, 1)
        if GC.sha(base / f.strip()) != h: sys.exit(f"REFUSED: locked file changed: {f}")
    if GC.sha(base / "PREREG.md") != PREREG_SHA: sys.exit("REFUSED: PREREG.md sha mismatch")
    if (CODE / "__pycache__").exists(): sys.exit("REFUSED: code/__pycache__ exists")
    return GC.sha(ch)

def guard(review, log_path=LOG):
    import gs_common as GC, gs_guardlib as GL
    ch = verify_code(); text = Path(log_path).read_text()
    ok, why = GL.two_keys(text, PREREG_SHA, ch, review)
    if not ok: sys.exit(f"REFUSED: {why}. No real-price outcome run is allowed. No price was read.")
    GC.verify_inplace(); GC.verify_manifest(GC.SNAP, GC.SNAP_MANIFEST, GC.SNAP_MANIFEST_SHA); GC.verify_manifest(GC.FM_SNAP, GC.FM_SNAP_MANIFEST, GC.FM_SNAP_MANIFEST_SHA)
    return ch, text

class Context:
    """everything a book run needs. real_context() builds it from the locked snapshots; the self-test builds synthetic ones."""
    def __init__(s, bus_taker, bus_info, meas, lbdata=None, mkt=None, r2cost=None, fm_coins=None, ctl=None):
        s.bus_taker = bus_taker; s.bus_info = bus_info; s.meas = meas; s.lbdata = lbdata; s.mkt = mkt; s.r2cost = r2cost; s.fm_coins = fm_coins; s.ctl = ctl
        s.sig_cache = {}; s.sp_cache = {}

def real_context(need_ctl=False):
    import gs_common as GC, gs_lb as LB
    taker, info = GC.bus_taker()
    LB.setup(GC.SNAP, check=True, bus_taker=taker)
    import gs_r2 as R2, gs_fm as FM
    FM.set_bus(taker)
    mkt = R2.E.Market.from_snapshot(); cost = R2.GSCost.build(taker)
    native, G = FM.load_native(); cs = FM.coins(native, G)
    ctl = None
    if need_ctl:
        import gs_controls as CT; ctl = CT.Ctl()
    return Context(taker, info, GC.meas_rt_from_csv(), LB.LBData(), mkt, cost, cs, ctl)

def engine_of(book):
    s = book[:-3] if book.endswith("-SP") else book
    return "lb" if s in ("S1", "S2", "V3") else ("r2" if s in ("WC-PHI-FULL", "PHI-NEST") else "fm")

def run_one(task):
    """one book x row x window -> files + stats. Uses the global CTX (fork)."""
    import gs_common as GC, gs_stats as ST
    book, row, blk, out_dir = task; a, b = BLOCKS_OVERRIDE.get(blk, GC.BLOCKS[blk]); ctx = CTX; t0 = time.time()
    try:
        if row == "BUS_TT" and ctx.bus_taker is None: raise ValueError("BUS_TT not measured")
        e = engine_of(book)
        if e == "lb":
            import gs_lb as LB; r = LB.run(book, row, blk, a, b, ctx.lbdata)
        elif e == "r2":
            import gs_r2 as R2; r = R2.run(book, row, blk, a, b, ctx.mkt, ctx.r2cost, ctx.sig_cache)
        else:
            import gs_fm as FM; r = FM.run(book, row, blk, a, b, ctx.fm_coins, ctx.sp_cache)
    except ValueError as ex:
        if "not measured" in str(ex): return dict(book=book, row=row, block=blk, status="not measured", why=str(ex))
        raise
    td = ST.trades_df(r["trades"]); daily = GC.to_daily(r["points"], a, b)
    od = Path(out_dir) / book; od.mkdir(parents=True, exist_ok=True)
    td.to_csv(od / f"trades-{row}-{blk}.csv", index=False)
    import pandas as pd
    pd.DataFrame(daily, columns=["t", "equity"]).to_csv(od / f"equity-{row}-{blk}.csv", index=False)
    st, dr = ST.book_stats(td, daily, book, row, blk, B=B_PERM)
    st.update(status="measured", open_at_end=r["open_at_end"], skips=r["skips"], extra=r["extra"], label=GC.label(book), wall_s=round(time.time() - t0, 1),
              window=[a, b])
    return st

BLOCKS_OVERRIDE = {}

def warm(ctx, books):
    """compute signals once in the parent so forked workers share them (no outcome is computed here)."""
    eng = {engine_of(b) for b in books}
    if "lb" in eng and ctx.lbdata is not None:
        if any(b.split("-")[0] in ("S1", "V3") for b in books): ctx.lbdata.s1()
        if any(b.startswith("S2") for b in books): ctx.lbdata.s2()
    if "r2" in eng and ctx.mkt is not None:
        import gs_r2 as R2
        for b in books:
            if engine_of(b) == "r2" and b not in ctx.sig_cache: ctx.sig_cache[b] = R2.signals(ctx.mkt, b)
    if "fm" in eng and ctx.fm_coins is not None and any(b == "FM-CALM-SP" for b in books) and "ov" not in ctx.sp_cache:
        import gs_fm as FM, gs_common as GC
        ctx.sp_cache["ov"] = FM.thin_intents(ctx.fm_coins, GC.SP_SPACING_H["FM-CALM"])

def run_step(ctx, blocks, out_dir, books=None, rows=None, workers=WORKERS, log=print):
    import gs_common as GC
    global CTX; CTX = ctx
    books = books or GC.BOOKS; rows = rows or GC.ROWS
    tasks = [(bk, rw, bl, str(out_dir)) for bl in blocks for bk in books for rw in rows]
    tasks.sort(key=lambda t: 0 if engine_of(t[0]) == "lb" and not t[0].startswith("S2") else 1)     # heavy hourly S1/V3 books first
    warm(ctx, books)
    res = []
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            for st in pool.imap_unordered(run_one, tasks, chunksize=1):
                res.append(st); log(f"{st['book']} {st['row']} {st['block']} {st['status']} {st.get('wall_s', '')}")
    else:
        for t in tasks:
            st = run_one(t); res.append(st); log(f"{st['book']} {st['row']} {st['block']} {st['status']} {st.get('wall_s', '')}")
    return res

def add_dsr(res, out_dir, blocks, n_cum):
    import gs_common as GC, gs_stats as ST, pandas as pd, numpy as np
    out = {}
    for bl in blocks:
        ser = {}
        for st in res:
            if st["block"] == bl and st["row"] == "KRK_TAKER" and st["status"] == "measured":
                e = pd.read_csv(Path(out_dir) / st["book"] / f"equity-KRK_TAKER-{bl}.csv").equity.values; ser[st["book"]] = e[1:] / e[:-1] - 1
        out[bl] = ST.dsr_block(ser, n_cum) if ser else dict(status="not measured")
    return out

def n_cum(cli, text):
    import gs_stats as ST
    v, found = ST.n_cum_from_log(text, N_CUM_FLOOR)
    v = max(v, cli or 0)
    return dict(n_cum=v, floor=N_CUM_FLOOR, cli=cli, max_on_log=found)

def holdout_gate(base, review):
    """single-run holdout (PREREG sec 10): refuse if the lock or results exist or train is missing; else write the lock BEFORE any Block B run."""
    lock = base / "results-holdout.LOCK"
    if lock.exists() or (base / "results-holdout.json").exists(): sys.exit("REFUSED: the holdout is single-run and has already been started")
    if not (base / "results-train.json").exists(): sys.exit("REFUSED: run train first")
    lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z") + f" review {review}\n")

def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("step", choices=("train", "holdout", "final")); ap.add_argument("--review", required=True)
    ap.add_argument("--cum-trials", type=int, default=None); ap.add_argument("--weekly-dow-best", default=None); a = ap.parse_args(argv)
    os.nice(max(0, 19 - os.nice(0)))
    ch, text = guard(a.review); nc = n_cum(a.cum_trials, text); out = BASE / "results"
    if a.step == "train":
        if (BASE / "results-train.json").exists(): sys.exit("REFUSED: results-train.json exists (single run)")
        ctx = real_context(); res = run_step(ctx, ["A"], out)
        R = dict(step="train", code_hashes=ch, prereg=PREREG_SHA, review=a.review, n_cum=nc, bus=ctx.bus_info, books=res, dsr=add_dsr(res, out, ["A"], nc["n_cum"]))
        (BASE / "results-train.json").write_text(json.dumps(R, indent=1, default=str))
    elif a.step == "holdout":
        holdout_gate(BASE, a.review)
        ctx = real_context(); res = run_step(ctx, ["B", "full"], out)
        R = dict(step="holdout", code_hashes=ch, prereg=PREREG_SHA, review=a.review, n_cum=nc, bus=ctx.bus_info, books=res, dsr=add_dsr(res, out, ["B", "full"], nc["n_cum"]))
        (BASE / "results-holdout.json").write_text(json.dumps(R, indent=1, default=str))
    else:
        for f in ("results-train.json", "results-holdout.json"):
            if not (BASE / f).exists(): sys.exit(f"REFUSED: {f} missing")
        import final_gs; final_gs.main(BASE, real_context(need_ctl=True), a.weekly_dow_best, nc, ch, a.review)

if __name__ == "__main__":
    main()
