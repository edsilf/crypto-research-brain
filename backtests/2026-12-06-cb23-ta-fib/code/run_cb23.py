"""CB-23 run driver (PREREG-CB23-COMMON sections 7-11, NOTE 3 C-o1..C-o5). Subcommands: train | holdout.
Refuses to start unless ALL of: PYTHONDONTWRITEBYTECODE=1; no .pyc / __pycache__ under this study's code/ or backtests/_harness; every file in this study's CODE-HASHES.sha256
matches; backtests/_harness/CODE-HASHES.sha256 sha256 is the v2 value and its files match; PREREG-CB23-COMMON sha matches; data shas verify (cb23_data.load); two keys per hx_guard.two_keys
after the latest 'cb23 CODE LOCK' row. The wrapper run_cb23.sh calls ops/pretrain_clean.py <study> --include-harness first, removes backtests/_harness/__pycache__, then this driver.
Run with: nice -n 19, at most 2 workers. Block B is touched once (holdout subcommand; refuses if results-holdout.json exists or the train outputs are not filed).
Nothing here places a trade, moves funds, posts or sends a message. The only network use is the free fee-page re-read in the venue table (labelled when it fails)."""
import sys, os, json, hashlib, subprocess, argparse, time, glob, csv
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); STUDY = os.path.dirname(HERE); BT = os.path.dirname(STUDY); HARN = BT + "/_harness"
sys.path.insert(0, HERE); sys.path.insert(0, HARN)
PREREG_COMMON_SHA = "d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6"
HARNESS_CODEHASH_SHA = "d981747bfed07c23a51bd5c1f03844bf5a6a01ce0592bb67b6b5aa398d0b90d5"
LOG = BT + "/PREREG-LOG.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f: h.update(f.read())
    return h.hexdigest()

def check_hashfile(path, base):
    bad = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith("#"): continue
        h, rel = ln.split(None, 1); rel = rel.strip().lstrip("*")
        p = os.path.join(base, rel)
        if not os.path.exists(p) or sha(p) != h: bad.append(rel)
    return bad

def refuse(msg): sys.exit("REFUSED: " + msg)

def pyc_present():
    out = []
    for root in (HERE, HARN):
        for dp, dn, fn in os.walk(root):
            if "__pycache__" in dn: out.append(os.path.join(dp, "__pycache__"))
            out += [os.path.join(dp, f) for f in fn if f.endswith(".pyc")]
    return out

def preflight(review, need_keys=True):
    if os.environ.get("PYTHONDONTWRITEBYTECODE") != "1": refuse("PYTHONDONTWRITEBYTECODE=1 is required")
    pyc = pyc_present()
    if pyc: refuse(f"{len(pyc)} .pyc / __pycache__ path(s) present, e.g. {pyc[0]}; run run_cb23.sh (pretrain_clean --include-harness) first")
    hh = HARN + "/CODE-HASHES.sha256"
    if sha(hh) != HARNESS_CODEHASH_SHA: refuse("harness v2 CODE-HASHES.sha256 changed")
    bad = check_hashfile(hh, HARN)
    if bad: refuse(f"harness files changed: {bad}")
    ch = STUDY + "/CODE-HASHES.sha256"
    if not os.path.exists(ch): refuse("no study CODE-HASHES.sha256 (no CODE LOCK)")
    bad = check_hashfile(ch, STUDY)
    if bad: refuse(f"study files changed since the lock: {bad}")
    if sha(STUDY + "/prereg/PREREG-CB23-COMMON.md") != PREREG_COMMON_SHA: refuse("PREREG-CB23-COMMON sha mismatch")
    if need_keys:
        import hx_guard as G
        ok, why = G.two_keys(open(LOG).read(), "cb23", PREREG_COMMON_SHA, sha(ch), review or "")
        if not ok: refuse("two-key guard: " + " | ".join(why))
    return sha(ch)

def write_ro(path, text):
    with open(path, "w") as f: f.write(text)
    os.chmod(path, 0o444)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "holdout"]); ap.add_argument("--review", default=""); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--train-sha", default=""); a = ap.parse_args()
    if a.workers > 2: refuse("at most 2 workers")
    codehash = preflight(a.review)
    import numpy as np, cb23_data as D, cb23_study as S, cb23_eval as V, cb23_report as RP
    say = lambda s: print(time.strftime("%H:%M:%S"), s, flush=True)
    meta_rt = None
    if a.cmd == "train":
        if os.path.exists(STUDY + "/results-train.json"): refuse("results-train.json exists: train runs once")
        dd = D.load("1d", truncate_a=True); d1h = D.load("1h", truncate_a=True)
        cs = {c: dd[c]["cs"] for c in dd}; log_text = open(LOG).read(); n_trials, cum = V.n_trials_for_run(log_text)
        say(f"DSR n_trials = {n_trials} (floor {S.N_FLOOR}; highest cumulative N parsed from the log {cum}, heuristic)")
        res = V.run_train(dd, d1h, cs, n_trials, workers=a.workers, progress=say)
        res["meta"] = dict(n_trials=n_trials, parsed_cum_n=cum, codehash_sha=codehash, rt_pct=dict(BTC=200 * cs["BTC"], ETH=200 * cs["ETH"]), bars=dict((c, len(dd[c]["c"])) for c in dd))
        controls_status = json.load(open(STUDY + "/tests/EVENT-CONTROLS-SUMMARY.json"))["label"]
        meta = dict(date=time.strftime("%Y-%m-%d"), controls_status=controls_status, rt_btc=f"{200 * cs['BTC']:.6f}%", rt_eth=f"{200 * cs['ETH']:.6f}%", run_line=f"train, CODE-HASHES {codehash[:12]}, N trials {n_trials}")
        jpath = STUDY + "/results-train.json"; write_ro(jpath, json.dumps(V.clean(res), indent=1))
        write_ro(STUDY + "/results-train.md", RP.render_train(res, meta))
        with open(STUDY + "/trades-train.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["primary", "coin", "fill_ts_utc", "fill_mst", "exit_ts_utc", "exit_mst", "entry_px", "exit_px", "reason", "gross", "net_1x", "net_2x"])
            for k, p in res["primaries"].items():
                for t in p["trade_log"]: w.writerow([k, t["coin"], t["fill_ts"], RP.mst(t["fill_ts"]), t["exit_ts"], RP.mst(t["exit_ts"]), t["entry_px"], t["exit_px"], t["reason"], t["gross"], t["net_1x"], t["net_2x"]])
        os.chmod(STUDY + "/trades-train.csv", 0o444)
        say(f"train done; results-train.json sha256 {sha(jpath)}; file and hash it on PREREG-LOG BEFORE the holdout")
        return
    # holdout
    if os.path.exists(STUDY + "/results-holdout.json"): refuse("results-holdout.json exists: Block B is touched once")
    jt = STUDY + "/results-train.json"
    if not os.path.exists(jt) or sha(jt) != a.train_sha: refuse("--train-sha must equal the sha256 of results-train.json")
    if a.train_sha not in open(LOG).read(): refuse("the train outputs are not filed on PREREG-LOG (sha not found)")
    dd = D.load("1d", truncate_a=False); d1h = D.load("1h", truncate_a=False); cs = {c: dd[c]["cs"] for c in dd}
    ho = V.run_holdout(dd, d1h, cs, progress=say); wi = V.run_whatif(dd, d1h, cs)
    touch = {c: D.meas_rt_bps()[c + "-USD"] / 2e4 if (c + "-USD") in D.meas_rt_bps() else 0.0 for c in dd}
    fee_status = V.reread_fees(); vts = [V.venue_table(set_, cfg, dd, d1h, cs, touch, fee_status, pname) for pname, set_, cfg in S.PRIMARIES]
    write_ro(STUDY + "/results-holdout.json", json.dumps(V.clean(dict(holdout=ho, whatif=wi, venues=vts, fee_status=fee_status)), indent=1))
    train_md = open(STUDY + "/results-train.md").read()
    write_ro(STUDY + "/results.md", train_md + "\n\n" + RP.render_holdout(ho) + "\n\n" + RP.render_whatif(wi) + "\n\n" + RP.render_venues(vts) + "\n")
    say("holdout, what-if and venue tables done; results.md written")

if __name__ == "__main__": main()
