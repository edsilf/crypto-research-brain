"""CROSS-CHECK, NOT OFFICIAL. Descriptive only; no gate verdicts count.
FC TRAIN-BLOCK-ONLY driver for the fast-check copy. The locked code (d0a2d135) is run unchanged except for ONE runtime fix in fc_pipeline.mtm_daily
(running funding sum; same terms, same order). This wrapper imports the copy's run_sf.py unmodified and only
  (1) replaces the PREREG-LOG key check (the two clearance keys belong to the locked folder, not to this copy) -> requires --crosscheck-no-keys,
  (2) REFUSES any stage other than train (running holdout here would show holdout outcomes before the official holdout runs),
  (3) redirects the descriptive regime-split chart into this folder (the official chart path is shared and must not be written),
  (4) logs each finished variant to logs/progress.log, and stamps every output file "CROSS-CHECK, NOT OFFICIAL".
Seeds, B_CTRL=1000, n_trials 371, costs, variants, gates are the locked ones (sf_params.py is byte-identical to the locked copy).
Usage: nice -n 19 python3 -B code/run_fc_crosscheck.py FC train --crosscheck-no-keys --review <sha prefix>"""
import sys, os, json, time
from pathlib import Path
STAMP = "CROSS-CHECK, NOT OFFICIAL"
CODE = Path(__file__).resolve().parent; SET = CODE.parent
sys.path.insert(0, str(CODE))
import run_sf as R, sf_params as P
PL = SET / "logs" / "progress.log"
def say(m):
    with open(PL, "a") as f: f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S %Z')} {m}\n")

_W = {}
def _w(v):      # module-level so Pool.map can pickle it (fork workers inherit _W)
    t = time.time(); r = _W["work"](v)
    say(f"variant done {v} (pid {os.getpid()}, {time.time() - t:.0f} s; {time.time() - t0_() :.0f} s since pool start)"); return r
def t0_(): return _W["t0"]

def guard_nokeys(study, review):
    ch, man, ps = R.verify_files(study)          # real file/data/manifest verification, unchanged (own prereg/CODE-HASHES.sha256 = locked list + fixed fc_pipeline.py)
    bus = R.bus_check(R.LOG.read_text())         # BINANCEUS-FEES sha must still be logged (read-only look at the log)
    return ch, man, ps, bus

def main(a):
    if "--crosscheck-no-keys" not in a: sys.exit("REFUSED: this copy has no clearance keys; pass --crosscheck-no-keys (forces train-only, stamps outputs)")
    pos = [x for x in a if not x.startswith("--") and x != (a[a.index("--review") + 1] if "--review" in a and a.index("--review") + 1 < len(a) else None)]
    if len(pos) != 2 or pos[0] != "FC": sys.exit("REFUSED: only FC is supported in the cross-check")
    if pos[1] != "train": sys.exit("REFUSED: CROSS-CHECK is TRAIN BLOCK ONLY. Running holdout here would view holdout outcomes before the official holdout runs.")
    review = a[a.index("--review") + 1] if "--review" in a else None
    if not review: sys.exit("REFUSED: --review <sha> required (recorded in meta only)")
    R.guard = guard_nokeys
    import sf_regime as RG, functools
    orig_split = RG.run_split
    def split_redirect(study, stage, out_dir, frames, lab, chart_path):
        cp = SET / "results" / "charts" / f"CROSSCHECK-{Path(chart_path).name}"; cp.parent.mkdir(parents=True, exist_ok=True)
        return orig_split(study, stage, out_dir, frames, lab, cp)
    RG.run_split = split_redirect
    orig_prepare = R.prepare
    def prepare(study, stage, bus):
        fam, work = orig_prepare(study, stage, bus); _W["work"] = work; _W["t0"] = time.time()
        return fam, _w
    R.prepare = prepare
    say(f"FC train start ({STAMP}); review {review}; WORKERS={R.WORKERS}; nice 19")
    R.main("FC", "train", review)
    out = SET / "results" / "FC"
    d = json.loads((out / "results-train.json").read_text()); d = {"STAMP": STAMP, **d}
    d["meta"]["crosscheck"] = dict(stamp=STAMP, locked_code_hashes_d0a2d135_differs_only_by="code/fc_pipeline.py mtm_daily running-sum fix",
                                   crosscheck_code_hashes_sha=d["meta"]["code_hashes_sha"], note="meta.code_hashes_sha above is the cross-check copy's own list, not the locked d0a2d135")
    (SET / "results-crosscheck-train.json").write_text(json.dumps(d, indent=1))
    for p in out.glob("*.md"):
        t = p.read_text()
        if not t.startswith(STAMP): p.write_text(f"{STAMP}\n\n" + t)
    for p in out.glob("regime-split-*.json"):
        j = json.loads(p.read_text()); p.write_text(json.dumps({"STAMP": STAMP, **j}, indent=1))
    (out / "CROSSCHECK-NOT-OFFICIAL.txt").write_text(f"{STAMP}. Every file in this folder was produced by the fast-check copy (train block only). Trade/per-trade CSVs are left byte-comparable with the official ones.\n")
    say(f"FC train DONE ({STAMP}); results-crosscheck-train.json written")

if __name__ == "__main__":
    main(sys.argv[1:])
