"""four-mood GUARDED run driver (PREREG section 14). Usage: nice -n 19 taskset -c <2 cores> python3 run_fourmood.py train|holdout --review <sha256 prefix>=8 hex>
Guard (ported from round2-2026-12/drafts/run_round2_v5.py two_keys, plus run-time integrity checks). Refuses unless ALL hold:
 1. PREREG.md sha == the sha in the 'four-mood PREREG' row of PREREG-LOG.md.
 2. prereg/CODE-HASHES.sha256 exists, its sha == the sha in the LAST 'four-mood CODE LOCK' row, and every listed file's current sha matches.
 3. data-snapshot/MANIFEST.tsv sha == MANIFEST_SHA (frozen) and every snapshot parquet's current sha matches its manifest line.
 4. references/SOURCES.md has a four-mood entry and PREREG-LOG has a 'four-mood SOURCES AMENDMENT' row (the Owner’s rule relayed 2026-12-04 21:52 MST).
 5. (Amendment 4 item 10, fm_guardlib) TWO DISTINCT CLEARED rows AFTER the latest of the last CODE LOCK row and the last four-mood AMENDMENT row;
    CLEARED in the description column; NOT CLEARED / UNCLEARED never count; the --review prefix in the description or note column of the same row;
    one row names OVERSEER 3 and not LEAD-BRAIN, another names LEAD-BRAIN and not OVERSEER. A single row naming both keys satisfies neither.
 5b. selftest-results.json sha == the sha named in the last CODE LOCK row, its code_hashes_sha == current CODE-HASHES.sha256, and it is all-pass.
 6. holdout: results-train.json exists and results-holdout.LOCK does not (holdout runs once).
Nothing reads price data before the guard passes."""
import sys, os, re, json, time, hashlib
from pathlib import Path
from datetime import datetime
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(HERE))
import fm_guardlib as GL, fm_report as FR
LOG = Path(os.environ.get("FM_GUARD_LOG_FOR_TEST", "<brain-root>/backtests/PREREG-LOG.md"))
SOURCES = Path(os.environ.get("FM_GUARD_SOURCES_FOR_TEST", "<brain-root>/references/SOURCES.md"))
MANIFEST_SHA = "914c5ad089f5fcd3782a4ca81af41faf59de6aca280d34a060f80527081c25ff"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def guard(mode, review_prefix, log_path=None, sources_path=None):
    """returns list of refusal reasons (empty = open). Pure check: no price data read."""
    why = []; log_path = Path(log_path or LOG); sources_path = Path(sources_path or SOURCES)
    if not re.fullmatch(r"[0-9a-f]{8,64}", review_prefix or ""): return ["--review <sha256 prefix of the clearance review, >= 8 hex> is required"]
    rows = log_path.read_text().splitlines() if log_path.exists() else []
    def col(r, k): c = r.split("|"); return c[k].upper() if len(c) > k else ""
    def col_raw(r, k): c = r.split("|"); return c[k].strip() if len(c) > k else ""
    pre = [r for r in rows if "four-mood PREREG" in col_raw(r, 2) and "AMENDMENT" not in col(r, 2)]
    if not pre: why.append("no 'four-mood PREREG' row in PREREG-LOG")
    elif col_raw(pre[0], 4) != sha(ROOT / "PREREG.md"): why.append("PREREG.md sha does not match its PREREG-LOG row")
    locks = [i for i, r in enumerate(rows) if "four-mood CODE LOCK" in col_raw(r, 2)]
    ch = ROOT / "prereg" / "CODE-HASHES.sha256"
    if not locks: why.append("no 'four-mood CODE LOCK' row"); lo = 10**9
    else:
        lo = max(locks)
        if not ch.exists(): why.append("prereg/CODE-HASHES.sha256 missing")
        elif col_raw(rows[lo], 4) != sha(ch): why.append("CODE-HASHES.sha256 sha does not match the last CODE LOCK row")
        else:
            for line in ch.read_text().splitlines():
                if not line.strip(): continue
                h, f = line.split(None, 1); p = ROOT / f.strip()
                if not p.exists() or sha(p) != h: why.append(f"code hash mismatch: {f.strip()}")
    man = ROOT / "data-snapshot" / "MANIFEST.tsv"
    if not man.exists() or sha(man) != MANIFEST_SHA: why.append("data-snapshot/MANIFEST.tsv missing or sha mismatch")
    else:
        lines = man.read_text().splitlines(); hdr = lines[0].split("\t"); fi, si = hdr.index("file"), hdr.index("sha256")
        for ln in lines[1:]:
            c = ln.split("\t"); p = ROOT / "data-snapshot" / c[fi]
            if not p.exists() or sha(p) != c[si]: why.append(f"data hash mismatch: {c[fi]}")
    if not sources_path.exists() or "four-mood" not in sources_path.read_text().lower(): why.append("references/SOURCES.md has no four-mood entry (the Owner’s SOURCES rule)")
    if not any("four-mood SOURCES AMENDMENT" in col_raw(r, 2) for r in rows): why.append("no 'four-mood SOURCES AMENDMENT' row citing the SOURCES.md entry")
    # Amendment 4 item 10: hardened two-key rule (fm_guardlib) + self-test re-check against the CODE LOCK row
    ok2, why2 = GL.two_keys(rows, review_prefix, "four-mood"); why += why2
    stp = ROOT / "selftest-results.json"
    if locks:
        want = GL.selftest_sha_in_lock_row(rows[lo])
        if not stp.exists(): why.append("selftest-results.json missing")
        elif want is None: why.append("last CODE LOCK row does not name 'selftest-results.json <sha256>'")
        elif sha(stp) != want: why.append("selftest-results.json sha does not match the last CODE LOCK row")
        else:
            try:
                stj = json.loads(stp.read_text())
                if stj.get("code_hashes_sha") != (sha(ch) if ch.exists() else None): why.append("selftest-results.json code_hashes_sha != current CODE-HASHES.sha256")
                if not stj.get("n_checks") or stj.get("n_pass") != stj.get("n_checks"): why.append("selftest-results.json is not all-pass")
            except Exception as e: why.append(f"selftest-results.json unreadable: {e}")
    if mode == "holdout":
        if not (ROOT / "results-train.json").exists(): why.append("results-train.json missing (train first)")
        if (ROOT / "results-holdout.LOCK").exists(): why.append("holdout already run (LOCK exists)")
    return why

# ---------------- run logic (only reached after the guard) ----------------
def load_ctx():
    import numpy as np, pandas as pd
    import fm_params as PR, fm_pipeline as FP
    import fm_s1s2 as S
    snap = ROOT / "data-snapshot"; native = {}
    s2_names = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE","NEAR",
                "FIL","ETC","APT","HBAR","SHIB","SUI","BONK","WIF","TRUMP","PEPE"]
    for nm in s2_names:
        d = pd.read_parquet(snap / "1h" / f"{nm}.parquet").sort_values("ts")
        native[nm] = (d.ts.values.astype(np.int64), d.o.values, d.h.values, d.l.values, d.c.values, d.v.values, d.placeholder.values.astype(bool))
    g0 = min(v[0][0] for v in native.values()); G = np.arange(g0, PR.END_EXCL, PR.H, dtype=np.int64)
    S.set_universe(s2_names); s2data = S.s2_data()
    S.set_universe(["BTC", "ETH", "SOL"]); s1data = S.s1_signals()
    return FP.Ctx(native, G, S, s1data, s2data, s2_names)

def evaluate_block(ctx, mode, a, b, out_dir, survivors=None, B1=None, B2=None, log=print):
    """scores every family member on [a, b). Train: heavy checks for screen passers. Holdout: controls for train survivors only."""
    import numpy as np
    import fm_params as PR, fm_pipeline as FP, fm_stats as ST
    B1 = B1 or PR.B_RAND; B2 = B2 or PR.B_SHUF; res = {}; out_dir.mkdir(exist_ok=True)
    for idx, m in enumerate(PR.family()):
        t0 = time.time(); v, u = m.split("|"); rec = dict(member=m, rows={}, block=[a, b])
        names = ctx.s2_names if v == "S2+RF" else PR.UNITS[u]; coins = ctx.coins(names, PR.BASE)
        base = None
        for row in PR.ROWS:
            run = FP.run_member(ctx, m, PR.BASE, row, a, b); bh = FP.run_bh(coins, row if row != "GROSS" else "GROSS", a, b)
            st = FP.summarize(m, run, bh["daily"]); dr = st.pop("daily_rets")
            st["skips"] = run.get("skips"); st["kill_events"] = len(run.get("events", [])); st["censored"] = run.get("censored") if isinstance(run.get("censored"), int) else len(run.get("censored") or [])
            if row == "KRK_PF":
                base = (run, st, bh); rec["daily_rets_KRK_PF"] = dr.tolist(); rec["trades_KRK_PF"] = [{k: t.get(k) for k in ("coin", "side", "sub", "entry_ts", "exit_ts", "E", "X", "notional", "net", "ret", "reason", "equity_after", "hold_bars")} for t in run["trades"]]
                if v != "RF-HOLD" and run["trades"]:
                    pc = {}
                    for t in run["trades"]:
                        x = pc.setdefault(t.get("coin", "?"), dict(trades=0, net_usd=0.0)); x["trades"] += 1; x["net_usd"] += t["net"]
                    st["per_coin"] = pc
            rec["rows"][row] = st
        run, st, bh = base; scr = FP.screen(st) and v not in PR.NON_COMPLIANT; rec["screen_pass"] = scr
        # Amendment 4 reports (items 2, 4, 5, 6, 9) on the primary row
        rep = dict(loss_days_2pct=FR.loss_days(run["daily"], 0.02), labels=FR.member_labels(m))
        if v in PR.FM_VARIANTS: rep["entry_risk"] = FR.risk_report(run["trades"])
        if v != "RF-HOLD": rep["r_multiples"] = FR.r_report(run["trades"], "KRK_PF")
        if v == "S1+RF": rep["side_split"] = FR.side_split(run["trades"]); rep["s1_label"] = FR.s1_label(rep["side_split"])
        if v == "RF-HOLD": rep["rf_extremes"] = FR.rf_extremes(run.get("segments", []), run["daily"])
        if v in PR.FM_VARIANTS:       # Amendment 4 (Lead Brain correction): source-as-written descriptive book; no gate, no Holm slot, not in m
            saw = {}
            for srow in ("KRK_PF", "KRK_PF_2X_D1", "GROSS"):
                rs = FP.run_member(ctx, m, dict(PR.BASE, **PR.SOURCE_AS_WRITTEN), srow, a, b); bs = FP.run_bh(coins, srow, a, b)
                ss = FP.summarize(m, rs, bs["daily"]); ss.pop("daily_rets", None)
                saw[srow] = dict(trades=ss["trades"], win_rate=ss.get("win_rate"), mean_net_ret=ss.get("primary_mean"), total_net_usd=ss.get("total_net_usd"),
                                 total_return_pct=ss.get("total_return_pct"), max_dd_pct=ss.get("max_dd_pct"), sharpe=ss.get("sharpe"), t_trade=ss.get("t_trade"),
                                 t_gate=ss.get("primary_t"), loss_days_2pct=FR.loss_days(rs["daily"], 0.02), skips=rs.get("skips"), kill_events=len(rs.get("events", [])))
                if srow == "KRK_PF": saw[srow]["entry_risk"] = FR.risk_report(rs["trades"])
            rep["source_as_written"] = dict(label=PR.SAW_LABEL, params=PR.SOURCE_AS_WRITTEN, rows=saw, gate=None, holm=None)
        rec["report"] = rep
        ref = FP.reference(ctx, m, "KRK_PF", a, b)
        if ref:
            rs, _ = ST.trade_stats(ref["unfiltered"]["trades"], ref["unfiltered"]["daily"])
            rec["reference_unfiltered_KRK_PF"] = rs
            rec["filter_improvement_KRK_PF"] = dict(d_mean_net_ret=(None if st["mean_net_ret"] is None or rs["mean_net_ret"] is None else st["mean_net_ret"] - rs["mean_net_ret"]),
                                                     d_total_net_usd=st["total_net_usd"] - rs["total_net_usd"])
        do_ctrl = scr if mode == "train" else bool(survivors and m in survivors)
        if v in PR.NON_COMPLIANT:
            rec["controls"] = dict(p=1.0, note="not computed: " + PR.NON_COMPLIANT_LABEL + " (info-only; Holm p = 1 forced)")
        elif do_ctrl:
            rec["controls"] = FP.controls(ctx, m, PR.BASE, a, b, run, st, bh["daily"], idx, B1=B1, B2=B2)
            if mode == "train": rec.update(FP.plateau_wf_pbo(ctx, m, a, b, st, bh["daily"]))
        else: rec["controls"] = dict(p=1.0, note="not computed (screen failed)" if mode == "train" else "not computed (not a train survivor)")
        rec["elapsed_s"] = round(time.time() - t0, 1)
        (out_dir / f"{m.replace('|', '__').replace('+', 'p')}.json").write_text(json.dumps(rec, default=float, indent=1))
        log(f"{datetime.now():%H:%M} {mode} {m}: n={st['trades']} mean={st['primary_mean']} t={st['primary_t']} net_usd={st['total_net_usd']} screen={scr} ({rec['elapsed_s']} s)")
        res[m] = rec
    return res

def cum_trials(res, cli_cum=None):
    """Amendment 4 item 8: cumulative DSR count = max(floor 314, 227, --cum-trials (raise-only), 314 - m + effective configs evaluated incl. plateau and source-as-written books)"""
    import fm_params as PR
    eff = sum(1 + len(r.get("plateau_configs", [])) + (1 if r.get("report", {}).get("source_as_written") else 0) for r in res.values())
    return max(PR.N_TRIALS_CUM, PR.N_TRIALS_CUM_FLOOR_O3, int(cli_cum or 0), PR.N_TRIALS_CUM - PR.M_HOLM + eff), eff

def aggregate(res, mode, cli_cum=None, train_agg=None):
    import numpy as np
    import fm_params as PR, fm_stats as ST
    fam = PR.family(); p = [1.0 if m.split("|")[0] in PR.NON_COMPLIANT else res[m]["controls"].get("p", 1.0) for m in fam]; adj = ST.holm(p, PR.M_HOLM)
    n_cum, eff = cum_trials(res, cli_cum)
    srs = [np.mean(res[m]["daily_rets_KRK_PF"]) / np.std(res[m]["daily_rets_KRK_PF"], ddof=1) if len(res[m]["daily_rets_KRK_PF"]) > 2 and np.std(res[m]["daily_rets_KRK_PF"], ddof=1) > 0 else 0.0 for m in fam]
    var_sr = float(np.var(srs, ddof=1)); out = {}
    for m, pa in zip(fam, adj):
        r = res[m]; st = r["rows"]["KRK_PF"]; d1 = r["rows"]["KRK_PF_2X_D1"]
        dsr = ST.dsr(r["daily_rets_KRK_PF"], PR.N_TRIALS, var_sr); dsrc = ST.dsr(r["daily_rets_KRK_PF"], n_cum, var_sr)
        g = dict(G1=st["trades"] >= 100, G2=bool(st["primary_mean"] is not None and st["primary_mean"] > 0 and (st["total_net_usd"] or 0) > 0),
                 G3=bool(st["primary_t"] is not None and st["primary_t"] > 3), G4=pa < 0.05,          # Amendment 4 item 7: t > 3 in train AND holdout (H3)
                 G5=bool(st.get("sharpe") is not None and st["bh"].get("sharpe") is not None and st["sharpe"] > st["bh"]["sharpe"]),
                 G6=bool((d1["total_net_usd"] or 0) > 0 and (d1["primary_mean"] or 0) > 0))
        if mode == "train":
            g.update(G7=bool(r.get("plateau", {}).get("pass_")), G8=bool(r.get("walk_forward", {}).get("pass_")),
                     G9=bool(dsr.get("dsr") is not None and dsr["dsr"] >= 0.95 and dsrc.get("dsr") is not None and dsrc["dsr"] >= 0.95),   # item 8: both counts
                     G10=bool(r.get("pbo", {}).get("pbo") is not None and r["pbo"]["pbo"] < 0.5))
        v = m.split("|")[0]; ok = all(g.values())
        if mode == "holdout": ok = ok and bool(train_agg and train_agg["members"].get(m, {}).get("verdict") == FR.SCREEN_PASS)   # SCREEN PASS needs train G1-G10 too
        verdict = ("INSUFFICIENT SAMPLE" if not g["G1"] else (FR.SCREEN_PASS if ok else "FAIL (" + (",".join(k for k, x in g.items() if not x) or "train gates") + ")"))
        if v in PR.NON_COMPLIANT: verdict = PR.NON_COMPLIANT_LABEL + " / info-only: " + verdict.replace(FR.SCREEN_PASS, "screen gates met (not a pass)")
        s1l = r.get("report", {}).get("s1_label")
        if s1l and verdict == FR.SCREEN_PASS: verdict = s1l + " (gates met; long side alone not net-positive on KRK_PF)"
        out[m] = dict(holm_p=pa, p=(1.0 if v in PR.NON_COMPLIANT else r["controls"].get("p")), gates=g, verdict=verdict, dsr=dsr.get("dsr"), dsr_cum=dsrc.get("dsr"),
                      s1_label=s1l, labels=FR.member_labels(m))
    return dict(m=PR.M_HOLM, n_trials=PR.N_TRIALS, n_trials_cum_gate=n_cum, effective_trials=eff, var_sr=var_sr, members=out)

def main(mode, review, cli_cum=None):
    why = guard(mode, review)
    if why: print("REFUSED:", *why, sep="\n  - "); sys.exit(3)
    if mode == "holdout": (ROOT / "results-holdout.LOCK").write_text(datetime.now().isoformat())
    import fm_params as PR
    ctx = load_ctx(); logf = open(ROOT / "logs" / f"run-{mode}.log", "a")
    def log(s): print(s, flush=True); logf.write(s + "\n"); logf.flush()
    if mode == "train":
        res = evaluate_block(ctx, "train", PR.WINDOW_START, PR.SPLIT, ROOT / "results-train", log=log)
        agg = aggregate(res, "train", cli_cum); survivors = [m for m, x in agg["members"].items() if all(x["gates"].values()) and m.split("|")[0] not in PR.NON_COMPLIANT]
        (ROOT / "results-train.json").write_text(json.dumps(dict(aggregate=agg, survivors=survivors, labels=LABELS), default=float, indent=1))
        FR.write_md(ROOT / "results-train.md", "train (Block A)", agg, res, LABELS)
    else:
        tr = json.loads((ROOT / "results-train.json").read_text()); survivors = tr["survivors"]
        res = evaluate_block(ctx, "holdout", PR.SPLIT, PR.END_EXCL, ROOT / "results-holdout", survivors=survivors, log=log)
        agg = aggregate(res, "holdout", cli_cum, train_agg=tr["aggregate"])
        slices = full_window_slices(ctx, log)
        (ROOT / "results-holdout.json").write_text(json.dumps(dict(aggregate=agg, train_survivors=survivors, slices=slices, labels=LABELS), default=float, indent=1))
        FR.write_md(ROOT / "results-holdout.md", "holdout (Block B, INFORMATION-ONLY)", agg, res, LABELS)
    log(f"{datetime.now():%H:%M} {mode} done")

def full_window_slices(ctx, log=print):
    """descriptive, holdout mode only: one full-window book per member (KRK_PF, KRK_PF_2X_D1, GROSS), sliced 10y / 2022-2027 / 2026"""
    import fm_params as PR, fm_pipeline as FP, fm_stats as ST
    out = {}
    for m in PR.family():
        v, u = m.split("|"); names = ctx.s2_names if v == "S2+RF" else PR.UNITS[u]; coins = ctx.coins(names, PR.BASE); out[m] = {}
        for row in ("KRK_PF", "KRK_PF_2X_D1", "GROSS"):
            run = FP.run_member(ctx, m, PR.BASE, row, PR.WINDOW_START, PR.END_EXCL); bh = FP.run_bh(coins, row, PR.WINDOW_START, PR.END_EXCL); out[m][row] = {}
            for sl, a in (("10y", PR.WINDOW_START), ("2022_2027", PR.S2022), ("2026", PR.S2026)):
                tr = [t for t in run["trades"] if t["entry_ts"] >= a]; dl = [x for x in run["daily"] if x[0] >= a]; bd = [x for x in bh["daily"] if x[0] >= a]
                st, _ = ST.trade_stats(tr, dl); st["bh"] = {k: w for k, w in ST.equity_stats(bd).items() if k != "daily_rets"}; out[m][row][sl] = st
        log(f"{datetime.now():%H:%M} slices {m} done")
    return out

LABELS = dict(survivorship="universe = 2026 survivors; dead/delisted coins absent; long-only results biased upward",
              block_A="mixed: 2022-01-01..SPLIT seen by five-year work; before 2022 not known to be seen, not verified",
              block_B="INFORMATION-ONLY / SCREEN: seen by earlier work; nothing is called confirmed",
              split="SPLIT 2024-01-01 17:00 UTC was moved at 14:16 MST 2026-12-04, after the ten-year lookback outcomes existed",
              sol="SOL before 2021-06-17 not measured", interim="interim until 2027-01-01", costs="Coinbase prices, Kraken-cost proxy (one 2026-12-03 depth snapshot)",
              risk="team limits (Amendment 4): 2% daily stop, 0.5% risk sizing, RANGING R:R >= 1.5 at the fill; source-as-written book (3% kill, full equity) is descriptive only")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout") or "--review" not in a or a.index("--review") + 1 >= len(a):
        sys.exit("usage: run_fourmood.py train|holdout --review <sha256 prefix of the clearance review, >= 8 hex> [--cum-trials N (raise-only, floor 314)]")
    cc = int(a[a.index("--cum-trials") + 1]) if "--cum-trials" in a else None     # raise-only (floor 314)
    main(a[0], a[a.index("--review") + 1], cc)
