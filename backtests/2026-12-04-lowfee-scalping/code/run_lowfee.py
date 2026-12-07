#!/usr/bin/env python3
"""Real-data driver. REFUSES to run unless every guard condition holds (PREREG sections 1, 13; AMENDMENT 3).
Usage: nice -n 19 taskset -c 6,7 python3 run_lowfee.py train|holdout --review <sha256-prefix-of-the-clearance-review>
BACKTEST ONLY: reads local parquet files, writes result files. No network, no orders. Train runs ONCE; holdout runs ONCE."""
import os, sys, json, time, hashlib, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guardlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(os.path.dirname(ROOT), "PREREG-LOG.md")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def writable(p): return bool(os.stat(p).st_mode & 0o222)

def collect_reasons(mode, review_prefix):
    why = []
    log = open(LOG).read().splitlines()
    def logged(x): return any(x in l for l in log)
    P = lambda *a: os.path.join(ROOT, *a)
    # PREREG, amendments
    if not logged(sha(P("PREREG.md"))): why.append("PREREG.md sha not in PREREG-LOG.md")
    if writable(P("PREREG.md")): why.append("PREREG.md is writable (must be chmod 444)")
    for f in sorted(os.listdir(ROOT)):
        if f.startswith("AMENDMENT-") and f.endswith(".md"):
            if not logged(sha(P(f))): why.append(f"{f} not logged")
            if writable(P(f)): why.append(f"{f} is writable (must be chmod 444)")
    if not os.path.exists(P("AMENDMENT-3-2026-12-04-O3-CHANGES.md")): why.append("AMENDMENT-3 missing")
    # code lock (latest CODE LOCK row must carry the sha of prereg/CODE-HASHES-v2.sha256)
    ch = P("prereg", "CODE-HASHES-v2.sha256")
    lock_rows = [l for l in log if "LOWFEE-SCALPING CODE LOCK" in (l.split("|")[2].upper() if len(l.split("|")) > 2 else "")]
    if not lock_rows: why.append("no lowfee-scalping CODE LOCK row")
    if not os.path.exists(ch): why.append("prereg/CODE-HASHES-v2.sha256 missing")
    else:
        if lock_rows and sha(ch) not in lock_rows[-1]: why.append("CODE-HASHES-v2.sha256 sha is not in the latest CODE LOCK row")
        if writable(ch): why.append("CODE-HASHES-v2.sha256 is writable")
        for l in open(ch):
            h, p = l.split()
            if sha(P(p)) != h: why.append(f"code hash mismatch {p}")
            if writable(P(p)): why.append(f"code file {p} is writable (must be chmod 444)")
    st = P("selftest-results.json")
    if not os.path.exists(st) or not json.load(open(st)).get("summary", {}).get("all_pass"): why.append("selftest-results.json missing or not all_pass")
    elif lock_rows and sha(st) not in lock_rows[-1]: why.append("selftest-results.json sha is not in the latest CODE LOCK row")
    # data and cost locks, verified at run time
    dc = P("data", "DATA-COMPLETE.json")
    if not os.path.exists(dc) or not json.load(open(dc)).get("complete"): why.append("data not complete (DATA-COMPLETE.json)")
    for f in ("COSTS.json", "DATA-QUALITY.md", "MANIFEST.sha256"):
        if not os.path.exists(P(f)): why.append(f"{f} missing"); continue
        if not logged(sha(P(f))): why.append(f"{f} sha not logged")
        if writable(P(f)): why.append(f"{f} is writable (must be chmod 444)")
    if os.path.exists(P("MANIFEST.sha256")):
        bad = 0; n = 0
        for l in open(P("MANIFEST.sha256")):
            if not l.strip(): continue
            h, p = l.rstrip("\n").split("  ", 1); n += 1
            if not os.path.exists(P(p)) or sha(P(p)) != h: bad += 1
        if bad: why.append(f"MANIFEST.sha256 verification failed: {bad} of {n} files missing or changed")
    # two distinct keys
    ok, kw = guardlib.two_keys(log, review_prefix)
    why += kw
    # once-only
    if mode == "train" and os.path.exists(P("results-train.json")): why.append("results-train.json exists: train runs ONCE (never overwritten)")
    if mode == "holdout":
        if not os.path.exists(P("results-train.json")): why.append("results-train.json missing (train first)")
        if os.path.exists(P("results-holdout.LOCK")): why.append("holdout already run (LOCK exists): holdout runs ONCE")
    return why

def guard(mode, review_prefix):
    why = collect_reasons(mode, review_prefix)
    if why:
        print("REFUSED:", *why, sep="\n  - "); sys.exit(3)

def fmt(x, nd=4):
    return "n/a" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))

def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout") or "--review" not in a or a.index("--review") + 1 >= len(a):
        print("usage: run_lowfee.py train|holdout --review <sha256 prefix of the clearance review>"); sys.exit(2)
    mode = a[0]; review = a[a.index("--review") + 1]
    guard(mode, review)
    if mode == "holdout": open(os.path.join(ROOT, "results-holdout.LOCK"), "w").write(dt.datetime.now().isoformat())
    import numpy as np, engine as E, dataio as D   # imported only after the guard
    costs_j = json.load(open(os.path.join(ROOT, "COSTS.json")))["coins"]
    t_start = time.time(); allrecs = []; meta = {}
    for coin in ("BTC-USD", "ETH-USD", "SOL-USD"):
        g, sp, n, start, t_split = D.load_grid(coin)
        cj = costs_j[coin]; assert cj["split_index"] == sp and cj["start_ts"] == start, "COSTS.json does not match data"
        costs = E.cost_rows(cj["s_cs"], cj["s_rng"]); fund = D.load_funding(coin)
        a_, b_ = (0, sp) if mode == "train" else (sp, n)
        sl = [("from2022", (D.epoch("2022-01-01T00:00:00Z") - start) // 60, n), ("y2026", (D.epoch("2026-01-01T00:00:00Z") - start) // 60, n)]
        t = time.time()
        recs = E.run_slice(g, a_, b_, costs, fund=fund, controls=(mode == "train"), B_rand=4999, B_shuf=4999, seed=20261204, slices=sl)
        bh = E.buy_hold(g, a_, b_)
        meta[coin] = {"start_utc": cj["start_utc"], "t_split_utc": cj["t_split_utc"], "slice_bars": [a_, b_], "costs_per_side": costs, "buy_hold": bh, "seconds": time.time() - t}
        for r in recs: r["coin"] = coin; allrecs.append((coin, r))
        print(coin, mode, "done", round(time.time() - t, 1), "s", flush=True)
        del g
    M = 126
    if mode == "train":
        E.finalize_holm(allrecs, M)
        for coin in ("BTC-USD", "ETH-USD", "SOL-USD"):
            sub = [(c, r) for c, r in allrecs if c == coin]
            ps = [(r["rows"].get(E.PRIMARY_ROW, {}).get("controls") or {}).get("p_combined", 1.0) for _, r in sub]
            for (c, r), ah in zip(sub, E.holm(ps)): r["holm_p_coin_m42"] = float(ah)
        verdicts = {f"{c}:{r['variant']}": E.edge_verdict(r, None, c) for c, r in allrecs}
    else:
        tr = json.load(open(os.path.join(ROOT, "results-train.json")))
        trmap = {f"{r['coin']}:{r['variant']}": r for r in tr["records"]}
        verdicts = {}
        for c, r in allrecs: verdicts[f"{c}:{r['variant']}"] = E.edge_verdict(trmap[f"{c}:{r['variant']}"], r, c)
        for c, r in allrecs:      # SOL-only pass = information-only
            v = verdicts[f"{c}:{r['variant']}"]
            if c == "SOL-USD" and v.get("edge_pass"):
                others = [verdicts.get(f"{o}:{r['variant']}", {}).get("edge_pass") for o in ("BTC-USD", "ETH-USD")]
                v["sol_only_information_only"] = not any(others)
                if v["sol_only_information_only"]: v["tier"] += "; SOL-ONLY pass = information-only"
    out = {"mode": mode, "m": M, "per_coin_m": 42, "review_prefix": review, "finished": dt.datetime.now().isoformat(), "total_seconds": time.time() - t_start, "meta": meta,
           "records": [r for _, r in allrecs], "verdicts": verdicts, "label": E.LABEL, "notes": E.NOTES}
    json.dump(out, open(os.path.join(ROOT, f"results-{mode}.json"), "w"), indent=1, default=str)
    L = [f"# results-{mode}", "", f"**{E.LABEL}**", "", "Disclosures (hard-coded):", *[f"- {x}" for x in E.NOTES], "",
         f"m={M}; per-coin Holm m=42 shown as sensitivity. Primary row HL_TT_SLIP (taker 0.045% + Corwin-Schultz half-spread per side). t_gate = min(t_trade, t_day). "
         "Holdout bar t_gate > 3 (viewed window). Research gates: HL_TT_SLIP, HL_TT_SLIP_2X (robustness), HL_TT_RANGE (second gate, 'cost-fragile'), HL_TT_SLIP_WINS (+/-5% winsorised). "
         "Tradable tier needs TEAM_FLOOR 0.70% RT and TEAM_FLOOR_2X 1.40% RT (Kraken label: KRK_TT and 2x), bracket exit, long side. Fixed-time exits are 'NON-COMPLIANT SCREEN (no stop)'.", ""]
    for coin in ("BTC-USD", "ETH-USD", "SOL-USD"):
        bh = meta[coin]["buy_hold"]
        L += [f"## {coin} ({mode}) buy-and-hold: return {fmt(bh.get('ret'))}, max DD {fmt(bh.get('max_dd_frac'))}, Sharpe {fmt(bh.get('sharpe'),2)}", "",
              "| variant | compliance | trades | win | mean net | total ret | maxDD | Sharpe | t_gate | p_rand | p_shuf | Holm p | 2X mean | RANGE mean | WINS mean | FLOOR mean | worst | p1 | loss days>=2% | long mean | short mean | zero-vol share | tier |", "|" + "---|" * 23]
        for c, r in allrecs:
            if c != coin: continue
            R_ = r["rows"]; p = R_.get(E.PRIMARY_ROW, {}); ct = p.get("controls") or {}
            m = lambda k: (R_.get(k) or {}).get("mean_net")
            bs = p.get("by_side") or {}
            v = verdicts[f"{c}:{r['variant']}"]
            L.append(f"| {r['variant']} | {v.get('compliance','')} | {p.get('n')} | {fmt(p.get('win_rate'))} | {fmt(p.get('mean_net'),6)} | {fmt(p.get('total_return'),3)} | {fmt(p.get('max_dd'),3)} | {fmt(p.get('sharpe'),2)} | {fmt(p.get('t_gate'),2)} | {fmt(ct.get('p_random'),4)} | {fmt(ct.get('p_shuffle'),4)} | {fmt(r.get('holm_p'),4)} | {fmt(m('HL_TT_SLIP_2X'),6)} | {fmt(m('HL_TT_RANGE'),6)} | {fmt(m('HL_TT_SLIP_WINS'),6)} | {fmt(m('TEAM_FLOOR'),6)} | {fmt(p.get('worst_trade'),4)} | {fmt(p.get('p1_trade'),4)} | {p.get('loss_days_ge_2pct')} | {fmt((bs.get('long') or {}).get('mean_net'),6)} | {fmt((bs.get('short') or {}).get('mean_net'),6)} | {fmt(r.get('zero_volume_fill_or_exit_share'))} | {v['tier']} |")
        L.append("")
    open(os.path.join(ROOT, f"results-{mode}.md"), "w").write("\n".join(L) + "\n")
    print("DONE", mode, "edge_pass (research-only) count:", sum(1 for v in verdicts.values() if v.get("edge_pass")), "train_pass:", sum(1 for v in verdicts.values() if v["train_pass"]))

if __name__ == "__main__": main()
