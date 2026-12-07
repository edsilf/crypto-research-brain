"""THROWAWAY FUNDING-CHAIN VETO v2 runner (PREREG.md in the study folder; O3 conditions T1-T9; Lead Brain: VETO+UNKNOWN row, Holm m=3, no net money).
Modes: selftest | counts (label-blind flag counts from the pull; no key, never opens a label file) | run (joins MELT labels, ONE run; train is an alias) -- run/train need the two-key guard AFTER the CODE LOCK row.
Dev identity (T6): dev wallet = the mint&swap trader in MELT, assigned in _shared/melt_parse.py from the FIRST transactions of the token (trader_map of the first or second transaction row), i.e. mint-time data only; the MELT creator field is a constant and is not used.
Flags are evaluated only from signatures/funding with block time <= mint time (F2) or the funding time relative to the mint (F1); nothing after mint time can change a flag (lookahead test in the self-test).
Money: CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED; no net figure, no Kraken/Binance.US row."""
import sys, os, json, csv, ast, hashlib, datetime as dt, re
import numpy as np, pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, CODE); STUDY = os.path.dirname(CODE); BT = os.path.dirname(STUDY)
import guard, stats_plus as sp
from stats_utils import confusion, lift_ci, mantel_haenszel, jclean
DATA = os.path.join(STUDY, "data"); TRACE = os.path.join(DATA, "trace_v2.jsonl"); HEL = os.path.join(DATA, "trace_v2_helius.jsonl"); EXMAN = os.path.join(DATA, "EXTENSION-MANIFEST.json")
LABELS = os.path.join(BT, "2026-12-03-rug-deployer-graveyard", "data", "label.csv"); EXCH = os.path.join(BT, "2026-12-03-launch-bundle-screen", "data", "bundle", "exchange_account.txt")
HEAD = "CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED"; HOLM_M = 3; B = 2000; N_TRIALS = 3; N_LOG_FLOOR = 371

# ---------- flags (F1/F2 copied verbatim from fetch_trace_v2.py; the self-test asserts the source is identical) ----------
def flags(rec, mt):
    h = rec["hops"]; h0 = h[0] if h else {}; ok0 = h0.get("status") == "ok" and h0.get("funding")
    f1 = bool(ok0 and 0 <= mt - h0["funding"]["block_time"] <= 600); f2 = False
    if len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") for x in h[:3]):
        if all(sum(1 for t in x["sig_times"] if t <= mt) <= 15 for x in h[:3]):
            fs = [x["first_seen"] for x in h[:3]]; f2 = bool(max(fs) - min(fs) <= 600)
    return f1, f2
def f2_hind(rec):
    """Dec 3 hindsight F2 (<= 15 signatures in TOTAL as of the pull): DESCRIPTIVE ONLY, labelled F2-HIND."""
    h = rec["hops"]
    if len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") and x.get("sigs_seen", 99) <= 15 for x in h[:3]): fs = [x["first_seen"] for x in h[:3]]; return bool(max(fs) - min(fs) <= 600)
    return False
def f1_known(rec): h = rec["hops"]; h0 = h[0] if h else {}; return bool(h0.get("status") == "ok" and h0.get("funding"))
def f2_known(rec): h = rec["hops"]; return bool(len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") for x in h[:3]))

# ---------- data ----------
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def check_extension_manifest(man_path=None, trace=None, hel=None):
    man_path = man_path or EXMAN; trace = trace or TRACE; hel = hel or HEL
    if not os.path.exists(man_path): sys.exit("REFUSED (manifest): EXTENSION-MANIFEST.json missing")
    m = json.load(open(man_path))
    if m.get("trace_sha256") != sha(trace): sys.exit("REFUSED (manifest): trace_v2.jsonl does not match EXTENSION-MANIFEST.json")
    if os.path.exists(hel) and m.get("helius_trace_sha256") != sha(hel): sys.exit("REFUSED (manifest): trace_v2_helius.jsonl does not match the manifest")
    if m.get("labels_read") is not False: sys.exit("REFUSED (manifest): manifest does not state labels_read = False")
    return m
def load_records(trace=None, hel=None):
    trace = trace or TRACE; hel = hel or HEL
    recs = {}; src = {}
    for l in open(trace):
        try: r = json.loads(l); recs[r["dev"]] = r; src[r["dev"]] = "public_rpc"
        except Exception: pass
    if os.path.exists(hel):
        for l in open(hel):
            try: r = json.loads(l)
            except Exception: continue
            d = r["dev"]
            if d in recs and recs[d]["hops"] and recs[d]["hops"][0].get("status") == "high_activity_not_traced": recs[d] = r; src[d] = "helius"
    return recs, src
def load_tokens():
    tok = pd.read_parquet(os.path.join(BT, "_shared", "token_table.parquet"), columns=["mint", "dev", "mint_ts", "top10_raw_pct"])   # no label column exists here
    d0 = tok[tok.dev.notna()].sample(frac=1, random_state=20261203); seen = set(); rows = []
    for mint, dev, mt, t10 in zip(d0.mint, d0.dev, d0.mint_ts, d0.top10_raw_pct):
        if dev not in seen: seen.add(dev); rows.append((dev, mint, float(mt), float(t10)))
    return pd.DataFrame(rows, columns=["dev", "mint", "mint_ts", "top10"])
def build_frame(recs, src, toks, cex=frozenset()):
    """LABEL-FREE per-dev feature frame."""
    out = []
    for dev, mint, mt, t10 in toks.itertuples(index=False):
        if dev not in recs: continue
        r = recs[dev]; f1, f2 = flags(r, mt); h = r["hops"]; hop1 = h[1]["address"] if len(h) > 1 else None
        senders = [x.get("funding", {}).get("sender_guess") for x in h if x.get("funding")]
        out.append(dict(dev=dev, mint=mint, mint_ts=mt, top10=t10, f1=f1, f2=f2, f2h=f2_hind(r), k1=f1_known(r), k2=f2_known(r), hop1=hop1, src=src.get(dev, "public_rpc"), status0=(h[0].get("status") if h else "none"),
                        cex_end=any(s in cex for s in senders if s)))
    df = pd.DataFrame(out)
    if len(df): df["veto"] = df.f1 | df.f2; df["k_f1"] = df.k1; df["k_f2"] = df.k1 & df.k2; df["k_veto"] = df.veto | (df.k1 & df.k2)   # T3: VETO clean only if F1 known-clean AND F2 evaluable-clean
    return df
def counts(df):
    return dict(devs_traced=int(len(df)), F1_known=int(df.k1.sum()), F2_chain_evaluable=int((df.k1 & df.k2).sum()), unknown_for_F1=int((~df.k1).sum()), F1_flagged=int(df.f1.sum()), F2_at_launch_flagged=int(df.f2.sum()), VETO_flagged=int(df.veto.sum()), F2_HIND_descriptive=int(df.f2h.sum()), helius_traced_devs=int((df.src == "helius").sum()))

# ---------- analysis ----------
def placebo_p(flag, pos, week, Bn=B, seed=20261206):
    rng = np.random.default_rng(seed); flag = np.asarray(flag, bool); pos = np.asarray(pos, bool); obs = (flag & pos).sum(); res = np.zeros(Bn, int)
    for w in np.unique(week):
        k = np.where(week == w)[0]; pk = pos[k]; fk = flag[k]
        for b in range(Bn): res[b] += (fk & rng.permutation(pk)).sum()
    return float((1 + (res >= obs).sum()) / (Bn + 1))
def stats_for(d, flagcol, view="high_vs_rest", with_placebo=True):
    d = d[d.label.notna()]
    if view == "strict": d = d[d.label.isin(["high", "low"])]
    flag = d[flagcol].values.astype(bool); pos = (d.label == "high").values; c = confusion(flag, pos); rr, lo, hi = lift_ci(flag, pos)
    st = pd.qcut(d.top10.rank(method="first"), 3, labels=False).values if len(d) >= 30 else np.zeros(len(d), int); orr, olo, ohi = mantel_haenszel(flag, pos, st)
    r = dict(n=int(len(d)), flagged=int(flag.sum()), unflagged=int((~flag).sum()), base_rate=float(pos.mean()) if len(d) else None, flag_share=float(flag.mean()) if len(d) else None, confusion=c, risk_ratio=rr, rr_ci=[lo, hi], mh_or=orr, mh_ci=[olo, ohi])
    if with_placebo and len(d): r["placebo_p"] = placebo_p(flag, pos, (d.mint_ts.values // (7 * 86400)).astype(int))
    return r
def analyse(df):
    """df has labels. Known populations per hypothesis (T3); 70/30 split by mint time within each population."""
    out = {"hyp": {}, "descriptive": {}}; ps = {}; hyps = (("F1", "f1", "k_f1"), ("F2", "f2", "k_f2"), ("VETO", "veto", "k_veto"))
    for nm, fc, kc in hyps:
        d = df[df[kc]].sort_values("mint_ts").reset_index(drop=True); cut = int(0.7 * len(d)); first, last = d.iloc[:cut], d.iloc[cut:]
        full = stats_for(d, fc); ho = stats_for(last, fc); fi = stats_for(first, fc, with_placebo=False)
        unk = df[~df[kc]]; ps[nm] = full.get("placebo_p", 1.0)
        out["hyp"][nm] = dict(full=full, holdout=ho, first70=fi, unknown_row=dict(count=int(len(unk)), share=float(len(unk) / max(1, len(df))), high_rate_after_join=float((unk.label == "high").mean()) if len(unk) and unk.label.notna().any() else None),
                              insufficient=bool(full["flagged"] < 100 or full["unflagged"] < 100 or ho["flagged"] < 100 or ho["unflagged"] < 100))
    hp = sp.holm([ps["F1"], ps["F2"], ps["VETO"]], HOLM_M)
    for (nm, fc, kc), a in zip(hyps, hp):
        h = out["hyp"][nm]; h["holm_adj_p"] = a; ok = {}
        for seg in ("full", "holdout"):
            s = h[seg]; ok[seg] = dict(G1=bool(s["flagged"] >= 100 and s["unflagged"] >= 100), G2=bool(s["rr_ci"][0] == s["rr_ci"][0] and s["rr_ci"][0] > 1), G3=bool(s.get("placebo_p", 1) < 0.01 and a < 0.05) if seg == "full" else None, G4=bool(s["mh_ci"][0] == s["mh_ci"][0] and s["mh_ci"][0] > 1))
        G5 = bool((h["first70"]["risk_ratio"] or 0) > 1 and (h["holdout"]["risk_ratio"] or 0) > 1); h["gates"] = dict(by_segment=ok, G5_same_direction=G5)
        h["gates_all_met"] = None if h["insufficient"] else bool(all(ok["full"][g] for g in ("G1", "G2", "G3", "G4")) and all(ok["holdout"][g] for g in ("G1", "G2", "G4")) and G5)
    # descriptive (T3/T7): VETO+UNKNOWN, F2-HIND, strict view, MH, leave-one-out, funder-cluster removal, CEX dead-end, invisibility
    dd = df.copy(); dd["veto_or_unknown"] = dd.veto | ~dd.k_veto
    out["descriptive"]["VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)"] = stats_for(dd, "veto_or_unknown", with_placebo=False)
    out["descriptive"]["F2_HIND (Dec 3 hindsight; descriptive only)"] = stats_for(df[df.k1], "f2h", with_placebo=False)
    out["descriptive"]["VETO strict high-vs-low"] = stats_for(df[df.k_veto], "veto", "strict", with_placebo=False)
    top5 = df[df.veto & df.hop1.notna()].hop1.value_counts().head(5).index.tolist(); dv = df[df.k_veto].copy()
    out["descriptive"]["VETO funder-cluster removal (5 most frequent hop-1 funders removed)"] = stats_for(dv[~dv.hop1.isin(top5)], "veto", with_placebo=False)
    out["descriptive"]["VETO leave-one-funder-out"] = {f: stats_for(dv[dv.hop1 != f], "veto", with_placebo=False)["risk_ratio"] for f in top5}
    out["descriptive"]["cex_dead_end_share"] = float(df.cex_end.mean()) if len(df) else None; out["descriptive"]["invisibility_share (unknown for F1)"] = float((~df.k1).mean()) if len(df) else None
    return out
def verdict_of(res):
    h = res["hyp"]
    if any(v["insufficient"] for v in h.values()): return "INSUFFICIENT SAMPLE (flagged < 100 or unflagged < 100 in the measured sample or the holdout for at least one hypothesis); no verdict, no risk ratio as a claim"
    return "CLASSIFICATION GATES MET (information only)" if any(v["gates_all_met"] for v in h.values()) else "CLASSIFICATION GATES NOT MET (information only)"
def write_md(path, res, cnt, man, verdict, nlog, dfl):
    L = [f"# {HEAD}", "", "Throwaway funding-chain veto v2 (F1 funded just before launch, F2 throwaway chain at launch, VETO = F1 or F2). Negative filter only; nothing here trades. Pending Overseer review; never self-approved. GROSS and net: net is not measured; no Kraken or Binance.US cost row applies.", "", f"Verdict: {verdict}", "",
         f"Dev identity: the dev wallet is the MELT mint&swap trader taken from the token's first transactions (mint-time data); the MELT creator field is a constant and unused. Source of traces: Solana public RPC (and Helius free plan for the too-active wallets: {cnt['helius_traced_devs']} devs). Extension manifest: stop reason {man.get('stop_reason')}; trace sha256 {man.get('trace_sha256')}.",
         f"Counts (registered v2 definitions; the earlier 95 was the Dec 3 F2-hindsight union): {json.dumps(cnt)}. Cumulative N on the log at launch >= {nlog}; n_trials {N_TRIALS}.", "",
         "Unknown wallets (T3) are their own row, never counted clean; the exclusion of very active wallets (public RPC: more than 3,000 signatures; Helius pass: more than 60,000 signatures) rests on activity as of the pull date (after launch), a hindsight selection. 85 too-active devs were re-traced with Helius free tier, label-blind.", "", "| hypothesis | measured n | flagged | unflagged | base rate | flag share | risk ratio (95% CI) | MH OR (95% CI) | placebo p | Holm p | holdout flagged / unflagged | unknown row (count, share, high rate after join) | gates |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x, n=3: "not measured" if x is None or x != x else f"{x:.{n}f}"
    for nm, v in res["hyp"].items():
        s = v["full"]; u = v["unknown_row"]; ho = v["holdout"]
        if v["insufficient"]: L.append(f"| {nm} | {s['n']} | {s['flagged']} | {s['unflagged']} | {f(s['base_rate'])} | {f(s['flag_share'])} | INSUFFICIENT SAMPLE | | | | {ho['flagged']} / {ho['unflagged']} | {u['count']}, {f(u['share'])}, {f(u['high_rate_after_join'])} | INSUFFICIENT SAMPLE |"); continue
        L.append(f"| {nm} | {s['n']} | {s['flagged']} | {s['unflagged']} | {f(s['base_rate'])} | {f(s['flag_share'])} | {f(s['risk_ratio'])} ({f(s['rr_ci'][0])}-{f(s['rr_ci'][1])}) | {f(s['mh_or'])} ({f(s['mh_ci'][0])}-{f(s['mh_ci'][1])}) | {f(s.get('placebo_p'), 4)} | {f(v['holm_adj_p'], 4)} | {ho['flagged']} / {ho['unflagged']} | {u['count']}, {f(u['share'])}, {f(u['high_rate_after_join'])} | {'CLASSIFICATION GATES MET' if v['gates_all_met'] else 'CLASSIFICATION GATES NOT MET'} (information only) |")
    L += ["", "## What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016, latest close, after fees, beside buy-and-hold)", "", "NOT APPLICABLE. This is a classification study of a negative filter on pump.fun tokens (MELT window 2024-12-09 to 2025-02-28): it holds no position and has no equity curve, and the data do not reach Dec 2025, Dec 2021 or Dec 2016. No money figure is produced (money verdict BLOCKED)."]
    L += ["", "## Descriptive rows (not gates)", "```", json.dumps(jclean(res["descriptive"]), indent=1), "```", "", "Rerun: `bash run.sh run` (refused without both keys after the CODE LOCK row; a second run is refused by results/RUN.LOCK)."]
    open(path, "w").write("\n".join(L) + "\n")
def n_log():
    sys.path.insert(0, os.path.join(BT, "2026-12-05-shorts-futures-set", "code")); import dsr_log_scan as d
    return max(N_LOG_FLOOR, d.scan(open(os.path.join(BT, "PREREG-LOG.md")).read())[0])
def load_cex(): return frozenset(l.strip() for l in open(EXCH) if l.strip()) if os.path.exists(EXCH) else frozenset()
def do_counts():
    man = check_extension_manifest(); recs, src = load_records(); df = build_frame(recs, src, load_tokens(), load_cex()); c = counts(df); print(json.dumps(c, indent=1))
    json.dump(dict(counts=c, labels_read=False, trace_sha256=sha(TRACE), note="label-blind; produced by run_throwaway_v2.py counts"), open(os.path.join(STUDY, "COUNTS-v2.json"), "w"), indent=1)
def do_run():
    guard.require(STUDY); man = check_extension_manifest(); R = os.path.join(STUDY, "results"); os.makedirs(R, exist_ok=True)
    if os.path.exists(os.path.join(R, "RUN.LOCK")): sys.exit("REFUSED: the ONE run was already made (results/RUN.LOCK)")
    open(os.path.join(R, "RUN.LOCK"), "w").write(dt.datetime.now().astimezone().isoformat() + "\n")
    recs, src = load_records(); df = build_frame(recs, src, load_tokens(), load_cex()); lab = pd.read_csv(LABELS); df = df.merge(lab[["mint_address", "label"]], left_on="mint", right_on="mint_address", how="left")
    res = analyse(df); verdict = verdict_of(res); cnt = counts(df); nlog = n_log(); h = res["hyp"]["VETO"]["full"]
    base = dict(method="Throwaway funding-chain veto v2 (F1, F2 at launch, VETO)", category="experimental", status="backtested", test_window=dict(start="2024-12-09", end="2025-02-28"), trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None, t_stat=None, baseline_return_pct=None,
                holdout_pass=None, equity_curve=dict(strategy=[], baseline=[]), venue="DEX (Solana pump.fun, MELT migrated tokens)", cost_model="not measured", dsr=None, pbo=None, dsr_pbo_null_reason="classification study: no strategy return series", n_trials=N_TRIALS, n_cum_at_launch=nlog, holm_m=HOLM_M,
                controls="placebo (label permutation within mint-week, 2,000), MH OR by top10 terciles, funder-cluster removal, leave-one-funder-out, CEX dead-end and invisibility shares", verdict=verdict, classification_verdict=verdict, label=HEAD, blocked_reasons=["money verdict BLOCKED: DEX cost components not measured; no net figure"],
                rugs_caught=h["confusion"]["tp"], good_tokens_wrongly_flagged=h["confusion"]["fp"], totals=cnt, results=res, extension_manifest=man, not_applicable_trade_metrics="null = not applicable to a classification study (no strategy trades)")
    base["runs"] = [dict(date=dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), ledger=[dict(date=dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), test="Throwaway funding-chain veto v2 (CLASSIFICATION SCREEN)", folder=os.path.basename(STUDY), data_range="MELT 2024-12-09 to 2025-02-28", n=f"{len(df)} devs traced; VETO flagged {cnt['VETO_flagged']}", metrics="see results.md", t_stat="n/a", verdict=verdict)])]
    json.dump(jclean(base), open(os.path.join(STUDY, "results.json"), "w"), indent=1, default=str); write_md(os.path.join(STUDY, "results.md"), res, cnt, man, verdict, nlog, df)
    df[["dev", "mint", "mint_ts", "f1", "f2", "f2h", "veto", "k_f1", "k_f2", "k_veto", "src", "label"]].to_csv(os.path.join(R, "per-trade-flags.csv"), index=False); print(verdict)

# ---------- self-test ----------
def mkrec(mt, fund_dt=300, nsig=5, spread=100, chain=3, comp=True):
    """synthetic trace: dev funded `fund_dt` s before mint; each wallet has nsig signatures before mint; first-seen of the three wallets spread over `spread` s"""
    hops = []
    for i in range(chain):
        fs = mt - 5000 + i * spread; times = sorted([fs + 60 * k for k in range(nsig)], reverse=True)
        hops.append(dict(address=f"W{i}", sigs_seen=nsig, complete=comp, first_seen=fs, sig_times=times, funding=dict(sig="s", block_time=(mt - fund_dt if i == 0 else fs), lamports=10 ** 9, sender_guess=f"W{i + 1}"), status="ok"))
    return dict(dev="D", hops=hops)
def selftest():
    import tempfile, shutil, copy; res = {}; ok = True
    def chk(name, cond):
        nonlocal ok; res[name] = bool(cond); ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name, flush=True)
    # source identity: flags() here == flags() in fetch_trace_v2.py
    def fsrc(path, nm): t = ast.parse(open(path).read()); return ast.dump([n for n in t.body if isinstance(n, ast.FunctionDef) and n.name == nm][0])
    chk("flags(): ast identical to the function in code/fetch_trace_v2.py", fsrc(os.path.join(CODE, "fetch_trace_v2.py"), "flags") == fsrc(os.path.abspath(__file__), "flags"))
    # stop rule / pull cannot read labels
    t = ast.parse(open(os.path.join(CODE, "fetch_trace_v2.py")).read()); bad = []; cols = None
    for n in ast.walk(t):
        if isinstance(n, ast.Call):
            fn = getattr(n.func, "attr", getattr(n.func, "id", "")); 
            if fn in ("open", "read_csv", "read_parquet", "read_json", "load"):
                strs = [c.value for c in ast.walk(n) if isinstance(c, ast.Constant) and isinstance(c.value, str)]
                if any("label" in s.lower() for s in strs): bad.append(fn)
                if fn == "read_parquet": cols = [kw.value for kw in n.keywords if kw.arg == "columns"]; cols = [c.value for c in cols[0].elts] if cols else None
    chk("fetch_trace_v2.py: no open/read call names a label file; token table read limited to mint, dev, mint_ts", not bad and cols == ["mint", "dev", "mint_ts"])
    chk("fetch_trace_v2.py: stop-rule counts come from flags() on trace records only", "def counts" in open(os.path.join(CODE, "fetch_trace_v2.py")).read() and "flags(r, mtof[dv])" in open(os.path.join(CODE, "fetch_trace_v2.py")).read())
    # lookahead tests
    mt = 1.74e9; base = mkrec(mt); f0 = flags(base, mt); chk("synthetic throwaway chain: F1 and F2 both fire", f0 == (True, True))
    r = copy.deepcopy(base)
    for x in r["hops"]: x["sig_times"] = x["sig_times"] + [mt + 100 + 17 * k for k in range(40)]; x["sigs_seen"] += 40
    chk("lookahead: 40 added post-mint signatures per wallet do not change F1 or F2", flags(r, mt) == f0)
    r = copy.deepcopy(base)
    for x in r["hops"]: x["sig_times"][0] = mt + 99999
    chk("lookahead: moving a signature to after mint changes neither flag", flags(r, mt) == f0)
    r1 = mkrec(mt, fund_dt=-100); r2 = mkrec(mt, fund_dt=-100000); chk("lookahead: funding after mint is F1 = False whether 100 s or 100,000 s late (no post-mint information used)", flags(r1, mt)[0] is False and flags(r2, mt)[0] is False)
    r = mkrec(mt, nsig=16); chk("F2 needs <= 15 signatures at mint (16 -> not flagged); >15 only after mint is fine", flags(r, mt)[1] is False and flags(mkrec(mt, nsig=15), mt)[1] is True)
    r = mkrec(mt, comp=False); chk("incomplete (high-activity) wallets are never flagged F2 and are unknown, not clean", flags(r, mt)[1] is False and f2_known(r) is False)
    # synthetic frames: planted vs random
    rng = np.random.default_rng(7)
    def synth_frame(planted, n=3000):
        rows = []
        for i in range(n):
            jurisdiction_ = 1.734e9 + i * 3000; fl = rng.random() < 0.25; kn = rng.random() < 0.75; k2 = kn and rng.random() < 0.8
            rows.append(dict(dev=f"d{i}", mint=f"m{i}", mint_ts=jurisdiction_, top10=rng.random(), f1=bool(fl and kn), f2=False, f2h=False, k1=bool(kn), k2=bool(k2), hop1=f"f{rng.integers(0, 40)}", src="public_rpc", status0="ok" if kn else "high_activity_not_traced", cex_end=False))
        df = pd.DataFrame(rows); df["veto"] = df.f1 | df.f2; df["k_f1"] = df.k1; df["k_f2"] = df.k1 & df.k2; df["k_veto"] = df.veto | (df.k1 & df.k2)
        p = np.where(df.veto, 0.97 if planted else 0.84, 0.70 if planted else 0.84); df["label"] = np.where(rng.random(n) < p, "high", np.where(rng.random(n) < 0.5, "medium", "low")); return df
    dfp = synth_frame(True); rp = analyse(dfp); dfr = synth_frame(False); rr_ = analyse(dfr)
    v = rp["hyp"]["VETO"]; print("planted VETO:", {k: v["full"][k] for k in ("n", "flagged", "unflagged", "risk_ratio", "rr_ci", "placebo_p")}, "holm", v["holm_adj_p"], "holdout", v["holdout"]["flagged"], v["holdout"]["unflagged"], flush=True)
    chk("planted edge: VETO classification gates met on synthetic frame", v["gates_all_met"] is True)
    v = rr_["hyp"]["VETO"]; print("random VETO:", {k: v["full"][k] for k in ("n", "flagged", "risk_ratio", "rr_ci", "placebo_p")}, flush=True); chk("random control: VETO gates not met", v["gates_all_met"] is not True)
    kn_unflagged = int(((~dfp.veto) & dfp.k_veto).sum()); chk("unknown never counted clean: VETO unflagged count excludes unknown devs", rp["hyp"]["VETO"]["full"]["unflagged"] == kn_unflagged and rp["hyp"]["VETO"]["unknown_row"]["count"] == int((~dfp.k_veto).sum()))
    vu = rp["descriptive"]["VETO_plus_UNKNOWN (every unknown treated as vetoed; sensitivity only)"]; chk("VETO+UNKNOWN row counts every unknown as flagged", vu["flagged"] == int((dfp.veto | ~dfp.k_veto).sum()))
    small = analyse(dfp.iloc[:300].copy()); chk("small sample prints INSUFFICIENT SAMPLE", "INSUFFICIENT" in verdict_of(small))
    tmp = tempfile.mkdtemp(); write_md(os.path.join(tmp, "r.md"), rp, counts(dfp.assign(src="public_rpc")), dict(stop_reason="x", trace_sha256="y"), verdict_of(rp), 371, dfp); txt = open(os.path.join(tmp, "r.md")).read(); shutil.rmtree(tmp)
    chk("results.md: T1 label header, no banned words, no net figure", txt.startswith("# CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED") and not re.search(r"\bPASS\b|\bCANDIDATE\b|\bconfirmed\b|\bworks\b|\bpaper\b", txt) and "What if I had started" in txt and "NOT APPLICABLE" in txt)
    # manifest tamper
    td = tempfile.mkdtemp(); tp = os.path.join(td, "t.jsonl"); open(tp, "w").write("{}\n"); mp = os.path.join(td, "m.json"); json.dump(dict(trace_sha256=sha(tp), labels_read=False), open(mp, "w"))
    try: check_extension_manifest(mp, tp, os.path.join(td, "none")); a = True
    except SystemExit: a = False
    open(tp, "a").write("x\n")
    try: check_extension_manifest(mp, tp, os.path.join(td, "none")); b = True
    except SystemExit: b = False
    shutil.rmtree(td); chk("manifest: intact accepted, tampered trace refused", a and not b)
    # guard
    pre = "a" * 64; rev = "deadbeef12345678"; lk = "c" * 64; lock = f"| d | throwaway CODE LOCK {pre[:12]} codehashes {lk} | f | h | n |\n"; O3r = f"| d | OVERSEER 3 CLEARED {pre[:12]} review {rev} | f | h | n |\n"; SAr = f"| d | LEAD-BRAIN CLEARED {pre[:12]} review {rev} | f | h | n |\n"
    chk("guard: lock then both keys -> allowed", guard.check_keys(lock + O3r + SAr, pre, lk)[0]); chk("guard: no lock row -> refused", not guard.check_keys(O3r + SAr, pre, lk)[0])
    chk("guard: keys before the lock do not count", not guard.check_keys(O3r + SAr + lock, pre, lk)[0]); chk("guard: only one key -> refused", not guard.check_keys(lock + O3r, pre, lk)[0] and not guard.check_keys(lock + SAr, pre, lk)[0])
    try: guard.require(STUDY, need_code=False); chk("guard: live log refuses run today", False)
    except SystemExit as e: chk("guard: live log refuses run today", "REFUSED" in str(e))
    # end-to-end do_run on the live trace COPY with SYNTHETIC random labels (the real label file is never opened by the self-test; guard bypassed only here)
    me = sys.modules[__name__]; real = (me.STUDY, me.DATA, me.TRACE, me.HEL, me.EXMAN, me.LABELS, guard.require); tmp = tempfile.mkdtemp(); os.makedirs(os.path.join(tmp, "data"))
    try:
        shutil.copy(real[2], os.path.join(tmp, "data", "trace_v2.jsonl")); recs, src = load_records(os.path.join(tmp, "data", "trace_v2.jsonl"), os.path.join(tmp, "none")); tk = load_tokens(); tk = tk[tk.dev.isin(recs)]
        lab = pd.DataFrame(dict(mint_address=tk.mint.values, label=np.random.default_rng(5).choice(["high", "medium", "low"], len(tk), p=[0.84, 0.1, 0.06]))); lab.to_csv(os.path.join(tmp, "synthetic_labels.csv"), index=False)
        json.dump(dict(trace_sha256=sha(os.path.join(tmp, "data", "trace_v2.jsonl")), labels_read=False, stop_reason="selftest copy"), open(os.path.join(tmp, "data", "EXTENSION-MANIFEST.json"), "w"))
        me.STUDY = tmp; me.DATA = os.path.join(tmp, "data"); me.TRACE = os.path.join(tmp, "data", "trace_v2.jsonl"); me.HEL = os.path.join(tmp, "data", "none.jsonl"); me.EXMAN = os.path.join(tmp, "data", "EXTENSION-MANIFEST.json"); me.LABELS = os.path.join(tmp, "synthetic_labels.csv"); guard.require = lambda *a, **k: None
        shutil.copy(os.path.join(real[0], "PREREG.md"), tmp); do_run(); J = json.load(open(os.path.join(tmp, "results.json"))); md = open(os.path.join(tmp, "results.md")).read()
        chk("e2e do_run on live trace copy + synthetic labels: results.json keys, results.md header, per-trade file, small sample prints INSUFFICIENT SAMPLE", all(k in J for k in ("method", "venue", "cost_model", "n_trials", "holm_m", "controls", "verdict", "rugs_caught", "good_tokens_wrongly_flagged", "blocked_reasons")) and md.startswith("# CLASSIFICATION SCREEN") and os.path.exists(os.path.join(tmp, "results", "per-trade-flags.csv")) and "INSUFFICIENT" in J["verdict"])
        try: do_run(); chk("e2e: second run refused", False)
        except SystemExit as e: chk("e2e: second run refused", "REFUSED" in str(e))
    finally: me.STUDY, me.DATA, me.TRACE, me.HEL, me.EXMAN, me.LABELS, guard.require = real; shutil.rmtree(tmp, ignore_errors=True)
    json.dump(res, open(os.path.join(STUDY, "selftest-result.json"), "w"), indent=1); print("SELFTEST", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else ""
    if m == "selftest": selftest()
    elif m == "counts": do_counts()
    elif m in ("run", "train"): do_run()
    elif m == "holdout": sys.exit("REFUSED: this study has ONE run (PREREG section 4); there is no separate holdout mode")
    else: sys.exit(__doc__)
