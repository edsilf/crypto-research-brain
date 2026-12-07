"""GUARDED DRIVER for the shorts-futures set (SHORT-ALLOWED, FUNDING-CARRY, HEDGE). BACKTEST ONLY; never places an order.
Usage: nice -n 19 python3 code/run_sf.py <SA|FC|HG> <train|holdout> --review <sha prefix>
REFUSES unless: every file in prereg/CODE-HASHES.sha256 matches; the study's PREREG matches its logged sha; data/MANIFEST.sha256 and the
locked round-2 MANIFEST-10y match; BINANCEUS-FEES.md sha is logged; and, after the set's CODE LOCK row, PREREG-LOG has two DISTINCT rows
'<study> clearance ... CLEARED' quoting the PREREG sha (first 8 hex) and the same review sha, one naming Overseer 3 only, one Lead Brain only.
Holdout runs once (results-holdout-<S>.LOCK) and only after the train file exists. Workers: 2 (nice 19)."""
import os, sys, traceback, re, json, hashlib, time
from pathlib import Path
CODE = Path(__file__).resolve().parent; SET = CODE.parent; BT = SET.parent; LOG = BT / "PREREG-LOG.md"
sys.path.insert(0, str(CODE))
import sf_params as P
STUDY = {"SA": ("short-allowed", "PREREG-SHORT-ALLOWED.md"), "FC": ("funding-carry", "PREREG-FUNDING-CARRY.md"), "HG": ("hedge", "PREREG-HEDGE.md")}
WORKERS = 2
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def guard_text(text, study, prereg_sha, codehash_sha, review, amend=None):
    """pure check on PREREG-LOG text -> (ok, reason). amend: {name: full sha} amendment rows that must be logged (FC: FC-1, FC-2); each
    CLEARED row must then also quote every amendment's 8-hex prefix. Keys count only after the CODE LOCK row quoting the current CODE-HASHES sha."""
    ev_name = STUDY[study][0].upper()
    if not re.fullmatch(r"[0-9a-f]{8,64}", review or ""): return False, "--review <sha256 prefix, >= 8 lowercase hex> is required"
    rows = [r for r in text.splitlines() if r.startswith("|")]
    def col(r, k): c = r.split("|"); return c[k].strip().upper() if len(c) > k else ""
    if not any("SHORTS-FUTURES PREREG" in col(r, 2) and ev_name in col(r, 2) and prereg_sha in r for r in rows):
        return False, f"no PREREG row for {ev_name} quoting the full PREREG sha"
    for an, ash in (amend or {}).items():
        if not any(f"SHORTS-FUTURES FC AMENDMENT {an}" in col(r, 2) and ash in r for r in rows):
            return False, f"no 'shorts-futures FC AMENDMENT {an}' row quoting the full amendment sha"
    lock_i = [i for i, r in enumerate(rows) if "SHORTS-FUTURES CODE LOCK" in col(r, 2) and codehash_sha in r]
    if not lock_i: return False, "no shorts-futures CODE LOCK row quoting the full CODE-HASHES sha"
    def cleared(r):
        u = r.upper(); ev = col(r, 2)
        return (ev.startswith(f"{ev_name} CLEARANCE") and "CLEARED" in ev and "NOT CLEARED" not in u and "UNCLEARED" not in u
                and prereg_sha[:8] in r and review in r and all(a[:8] in r for a in (amend or {}).values()))
    after = rows[lock_i[-1] + 1:]
    sar = [i for i, r in enumerate(after) if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    o3 = [i for i, r in enumerate(after) if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    if not sar or not o3 or set(sar) == set(o3):
        return False, f"two distinct CLEARED keys required after the CODE LOCK row: Lead Brain row found={bool(sar)}, Overseer 3 row found={bool(o3)}"
    return True, "both keys present (two distinct rows)"

def verify_files(study):
    ch = SET / "prereg" / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: prereg/CODE-HASHES.sha256 missing")
    bad = []
    for line in ch.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (SET / f).exists() or sha(SET / f) != h: bad.append(f)
    if bad: sys.exit(f"REFUSED: hash mismatch {bad}")
    man = SET / "data" / "MANIFEST.sha256"
    if not man.exists(): sys.exit("REFUSED: data/MANIFEST.sha256 missing")
    badd = []
    for line in man.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (SET / f).exists() or sha(SET / f) != h: badd.append(f)
    if badd: sys.exit(f"REFUSED: data mismatch {badd[:5]}")
    snap = P.R2_SNAP
    if sha(snap / "MANIFEST-10y.tsv") != P.R2_MANIFEST_SHA: sys.exit("REFUSED: round-2 MANIFEST-10y.tsv sha mismatch")
    import pandas as pd
    m = pd.read_csv(snap / "MANIFEST-10y.tsv", sep="\t")
    b2 = [r.file for r in m.itertuples() if not (snap / r.file).exists() or sha(snap / r.file) != r.sha256]
    if b2: sys.exit(f"REFUSED: snapshot mismatch {b2[:5]}")
    if study == "FC":
        mb = SET / "data-binance" / "MANIFEST-binance.sha256"
        if not mb.exists(): sys.exit("REFUSED: data-binance/MANIFEST-binance.sha256 missing")
        bb = []
        for line in mb.read_text().splitlines():
            if not line.strip() or line.startswith("#"): continue
            h, f = line.split(None, 1); f = f.strip().lstrip("*")
            if not (SET / f).exists() or sha(SET / f) != h: bb.append(f)
        if bb: sys.exit(f"REFUSED: data-binance mismatch {bb[:5]}")
    return sha(ch), sha(man), sha(SET / "prereg" / STUDY[study][1])

AMEND_FC = {"FC-1": "AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md", "FC-2": "AMENDMENT-FC-2-2026-12-05-WIDEN.md", "FC-3": "AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md"}
def amend_shas(study):
    if study != "FC": return None
    out = {}
    for k, f in AMEND_FC.items():
        p = SET / "prereg" / f
        if not p.exists(): sys.exit(f"REFUSED: {f} missing")
        out[k] = sha(p)
    return out

def bus_check(text):
    import sf_data as SD
    h = sha(SD.BUS_FILE)
    if not any("BINANCEUS-FEES" in r and h in r for r in text.splitlines() if r.startswith("|")):
        sys.exit(f"REFUSED: BINANCEUS-FEES.md sha {h} is not logged")
    return SD.bus_pct()

def guard(study, review):
    ch, man, ps = verify_files(study); text = LOG.read_text()
    ok, why = guard_text(text, study, ps, ch, review, amend_shas(study))
    if not ok: sys.exit(f"REFUSED: {why}. No real-price outcome run is allowed.")
    return ch, man, ps, bus_check(text)

def blocks(stage): return (P.FW_START, P.SPLIT) if stage == "train" else (P.SPLIT, P.END_EXCL)

# ---------------- per-study work (fork workers inherit loaded data) ----------------
_G = {}
def _sa(v):
    import sa_pipeline as SP, sf_carry as CY
    a, b = _G["ab"]; ctx = _G["ctx"]; cache = _G["cache"]; runs = {}
    for rn in SP.RUNS: runs[rn] = SP.run_variant(v, a, b, rn, ctx, cache)
    sims = _G["sims"]; rt = {c: _G["rt_pf"](c) for c in sims}
    sc = SP.short_ctrl(runs["PRIMARY"]["trades"], sims, a, b, rt, CY.short_ok_from(ctx.fund("okx")), P.B_CTRL, P.SEED0 + SP.FAMILY.index(v) * 101)
    ev = SP.evaluate(v, runs, sc); ev["daily_eq"] = [e for _, e in runs["PRIMARY"]["daily"]]
    ev["trades"] = runs["PRIMARY"]["trades"]; ev["label"] = SP.LABEL[v]; ev["baselines"] = SP.baselines(v, a, b, ctx, cache)
    for k_, rn_ in (("ret_gross", "GROSS"), ("ret_bus_tt", "BUS_TT")):       # per-trade cost views for the descriptive regime split (FC-3): same entry, other cost row
        rr_ = runs.get(rn_); m_ = {(t["coin"], t["entry_ts"], t["side"]): t["ret"] for t in rr_["trades"]} if rr_ else {}
        for t in ev["trades"]: t[k_] = m_.get((t["coin"], t["entry_ts"], t["side"]))
    return v, ev
def _fcw(v):
    import fc_wide as W
    a, b = W.blocks_w(_G["stage"]); pairs, meas, bus, U = _G["fcw"]; fam = _G["fc_family"]
    r = W.run_variant_w(v, pairs, meas, a, b, bus, U)
    ctrl = W.controls_w(v, pairs, meas, a, b, bus, U, r["masks"], P.B_CTRL, P.SEED0 + fam.index(v) * 101)
    ev = W.evaluate_w(v, r, ctrl, pairs, a, b, U); ev["block"] = [a, b]
    ev["daily_eq"] = list(map(float, r["daily"]["PF"])); ev["trades"] = r["trades"]; ev["label"] = "SCREEN"
    ev["baselines"] = W.baselines_w(v, pairs, meas, a, b, bus, U)
    return v, ev
def _fc(v):
    import fc_pipeline as FP_
    if v.endswith("-BN"): return _fcw(v)
    a, b = _G["ab"]; pairs, meas, bus, hl, kr = _G["fc"]
    r = FP_.run_variant(v, pairs, meas, a, b, bus); rh = FP_.run_variant(v, pairs, meas, a, b, bus, funding="hl", hl_pairs=hl)
    ctrl = FP_.controls(v, pairs, meas, a, b, bus, r["masks"], P.B_CTRL, P.SEED0 + _G["fc_family"].index(v) * 101)
    ev = FP_.evaluate(v, r, ctrl); xs = [t["net_PF"] for t in rh["trades"] if t["net_PF"] is not None]
    import fc_wide as W
    ev.update({k: val for k, val in W.neff_from_trades(r["trades"]).items() if k != "n"}); ev["block"] = [a, b]
    ev["flag_neff"] = "N_eff < 100: dependent sample" if ev["neff_cluster"] < 100 else None
    ev["mean_PF_HL"] = float(sum(xs) / len(xs)) if xs else None; ev["n_HL"] = len(xs)
    rk = FP_.run_variant(v, pairs, meas, a, b, bus, funding="hl", hl_pairs=kr); xk = [t["net_PF"] for t in rk["trades"] if t["net_PF"] is not None]
    ev["descriptive_kraken_funding"] = dict(mean_PF=(float(sum(xk) / len(xk)) if xk else None), n=len(xk), note="Kraken Futures funding, 2025-12-03 onward only; descriptive")
    ev["daily_eq"] = list(map(float, r["daily"]["PF"])); ev["trades"] = r["trades"]; ev["label"] = "SCREEN"; ev["baselines"] = FP_.baselines(v, pairs, meas, a, b, bus)
    return v, ev
def _hg(v):
    import hg_pipeline as HP
    a, b = _G["ab"]; hc, meas, bus, hc_hl = _G["hg"]; G = next(iter(hc.values())).G
    r = HP.run_variant(v, hc, meas, a, b, bus); r2 = HP.run_variant(v, hc, meas, a, b, bus, row="PF_2X")
    ctrl = HP.controls(v, hc, meas, a, b, bus, r, P.B_CTRL, P.SEED0 + HP.FAMILY.index(v) * 101)
    ev = HP.evaluate(v, r, r2, ctrl, G)
    for row in ("KRF", "BUS", "GROSS"):
        rr = HP.run_variant(v, hc, meas, a, b, bus, row=row); ev[f"d_mdd_{row}"] = (HP.HG.mdd(HP.daily(rr["eq_hedged"], G, rr["ga"])) - HP.HG.mdd(HP.daily(rr["eq_unhedged"], G, rr["ga"]))) if rr else None
    rn = HP.run_variant(v, hc, meas, a, b, bus, fund_mode="none"); ev["mean_nofunding"] = (sum(s["ret"] for s in rn["segments"]) / len(rn["segments"])) if rn["segments"] else None
    rh = HP.run_variant(v, hc_hl, meas, a, b, bus); ev["mean_HL"] = (sum(s["ret"] for s in rh["segments"]) / len(rh["segments"])) if rh["segments"] else None
    ev["daily_eq"] = list(map(float, HP.daily(r["eq_hedged"], G, r["ga"]))); ev["trades"] = r["segments"]; ev["label"] = "SCREEN"
    return v, ev

def prepare(study, stage, bus):
    import sf_env; sf_env.init()
    _G["ab"] = blocks(stage); _G["stage"] = stage
    if study == "SA":
        import sa_pipeline as SP, sf_carry as CY
        SP.L.BUS_PCT = bus; SP.CostR2.BUS = bus
        _G["ctx"] = SP.Ctx(); _G["cache"] = {}; _G["sims"] = SP.sims_for(P.LB_UNIVERSE, _G["ctx"].fund("okx"))
        _G["rt_pf"] = lambda c: SP.L.rt_frac(c, "pf")
        return SP.FAMILY, _sa
    if study == "FC":
        import fc_pipeline as FP_, sf_carry as CY
        pairs, meas = FP_.load_pairs(); hl = {c: pairs[c].with_funding(*CY.LOADERS["hl"](c)) for c in pairs}
        kr = {c: pairs[c].with_funding(*CY.LOADERS["kraken"](c)) for c in pairs}
        _G["fc"] = (pairs, meas, bus, hl, kr)
        import fc_wide as W
        pw, mw, U = W.load_pairs_w(); _G["fcw"] = (pw, mw, bus, U)
        fam = list(FP_.FAMILY) + list(W.FAMILY_W); assert len(fam) == P.M["FC"] == 21
        _G["fc_family"] = fam; return fam, _fc
    import hg_pipeline as HP
    hc, meas = HP.load(); hc_hl, _ = HP.load(fund="hl"); _G["hg"] = (hc, meas, bus, hc_hl); return HP.FAMILY, _hg

def set_stats(study, res, m):
    import numpy as np, stats as ST, sf_stats as SS
    names = list(res); pv = [res[n]["ctrl_p"].get({"SA": "random", "FC": "random", "HG": "random_mean"}[study], 1.0) if res[n]["n"] else 1.0 for n in names]
    adj = ST.holm(pv, m)
    daily = {n: (np.diff(np.array(res[n]["daily_eq"])) / np.array(res[n]["daily_eq"])[:-1]) for n in names if len(res[n]["daily_eq"]) > 2}
    d, pbo, var_sr = SS.family_dsr_pbo(daily, P.N_TRIALS_CUM); d_set, _, _ = SS.family_dsr_pbo(daily, m)
    pbo_ok = pbo is not None and pbo.get("pbo") is not None and pbo["pbo"] <= 0.5; gates = {}
    for n, a in zip(names, adj):
        r = res[n]; ex = {"G7_pbo<=0.5": pbo_ok}
        if study == "SA": ex.update({"G2s_short_t>3": r.get("t_short") is not None and r["t_short"] > 3, "G3m_margin>0": (r.get("mean_MARGIN") or -1) > 0})
        if study == "HG": ex.update({"G8_dmdd>0": (r.get("d_mdd") or -1) > 0})
        mean2x = r.get("mean_2x") if study != "SA" else r.get("mean_PF_2X")
        gates[n] = SS.gate(r["n"], r["t_cluster"], mean2x, a, r["ctrl_p"], (d.get(n) or {}).get("dsr"), 100, ex)
    return dict(holm_m=m, holm_adj=dict(zip(names, adj)), dsr_cum=P.N_TRIALS_CUM, dsr={n: d[n].get("dsr") for n in d},
                dsr_set={n: d_set[n].get("dsr") for n in d_set}, pbo=pbo, var_sr=var_sr, gates=gates)

def main(study, stage, review):
    os.nice(max(0, 19 - os.nice(0)))
    ch, man, ps, bus = guard(study, review)
    out = SET / "results" / study; out.mkdir(parents=True, exist_ok=True)
    if stage == "holdout":
        lock = out / "results-holdout.LOCK"
        if not (out / "results-train.json").exists(): sys.exit("REFUSED: train results missing")
        if lock.exists(): sys.exit("REFUSED: holdout already run once (LOCK present)")
        lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z") + f" review {review}\n")
    fam, work = prepare(study, stage, bus)
    import multiprocessing as mp
    with mp.get_context("fork").Pool(WORKERS) as pool: res = dict(pool.map(work, fam, chunksize=1))
    import pandas as pd
    frames = {}
    for n, r in res.items():
        tr_ = r.pop("trades"); pd.DataFrame(tr_).to_csv(out / f"trades-{stage}-{n.replace('|', '_')}.csv", index=False)
        try:
            import sf_regime as RG; frames[n] = RG.per_trade(study, n, stage, tr_)
        except Exception:
            (out / f"regime-split-{stage}.ERROR.txt").write_text(traceback.format_exc())
        for k in list(r):
            if k == "daily": r.pop(k)
    ss = set_stats(study, res, P.M[study])
    meta = dict(study=study, stage=stage, block=blocks(stage), amendments=amend_shas(study), code_hashes_sha=ch, data_manifest_sha=man, prereg_sha=ps, review=review,
                bus_pct=bus, n_trials_cum=P.N_TRIALS_CUM, finished=time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    (out / f"results-{stage}.json").write_text(json.dumps(dict(meta=meta, variants=res, set=ss), default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o), indent=1))
    print("done", out / f"results-{stage}.json")
    try:      # AMENDMENT FC-3: descriptive market-conditions split AFTER the results are written; it never touches res, gates or verdicts
        import sf_regime as RG, fc_wide as W
        RG.run_split(study, stage, out, frames, RG.Labeler(P.R2_SNAP, W.BN), P.BT.parent / "findings" / "market-regimes" / "charts" / f"shorts-futures-{study}_regime_split_{stage}.png")
        print("regime split written (descriptive)")
    except Exception:
        (out / f"regime-split-{stage}.ERROR.txt").write_text(traceback.format_exc()); print("regime split FAILED (descriptive only; results unaffected)")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in STUDY or a[1] not in ("train", "holdout"): sys.exit(__doc__)
    rv = a[a.index("--review") + 1] if "--review" in a and a.index("--review") + 1 < len(a) else None
    main(a[0], a[1], rv)
