"""PULSE TAKER-FLOW SET v2 driver (PREREG.md in the study folder). Studies S1 (veto baseline) and S3 Leg A (lengthening gaps = fading) on Kraken BTC/ETH taker flow.
Definitions (configs, thresholds, declustering, outcomes, selection rule) are the verbatim Dec 3 definitions in veto_defs.py / fading_defs.py / pulse_engine.py; this file adds: Kraken-primary cost with 2x hurdle,
count-/vol-matched + SHUFFLED-TIMING controls, Holm (S1 m=12, S3 m=4), walk-forward gate, veto-value second order gate, DSR (report), the two-key guard and the train / ONE holdout split.
Modes:  python3 code/taker_flow.py selftest | train | holdout        (train and holdout are refused without the O3 + Lead Brain CLEARED rows and an unchanged code lock)
NOT in this driver (unedited Dec 3 runners, not re-locked here): S2 majors clockwork/Hawkes, S3 Leg B and Leg C (MELT). Their Holm slots are reserved as p = 1."""
import sys, os, json, csv, hashlib, glob, datetime as dt
import numpy as np, pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, CODE)
STUDY = os.path.dirname(CODE); BT = os.path.dirname(STUDY)
import guard, stats_plus as sp, taker_cost as tc
import pulse_engine as pe
from stats_utils import *
import veto_defs as vd, fading_defs as fd
from results_base import make_base
DATA = os.path.join(BT, "2026-12-03-pulse-veto-baseline", "data"); START, END = "2026-11-19", "2026-12-02"; PAIRS = ("XBTUSD", "ETHUSD"); ASSET = {"XBTUSD": "BTC", "ETHUSD": "ETH"}
HOLM_M = {"S1": 12, "S3": 4}; N_OWN = {"S1": 96, "S3": 30}; N_LOG_FLOOR = 371; B = 2000
S3_CONDS_ALL = ("FADE_SLOPE", "FADE_EWMA")

# ---------------- helpers ----------------
MANIFEST = os.path.join(STUDY, "MANIFEST.tsv")
def manifest_entries(path=None): return [tuple(l.rstrip("\n").split("\t")) for l in open(path or MANIFEST) if l.strip()]
def check_manifest(path=None, data_dir=None):
    """P8: only the files named in MANIFEST.tsv are read; each sha256 is checked before use; no glob of the data folder anywhere in this runner."""
    bad = []
    for f, size, h in manifest_entries(path):
        p = os.path.join(data_dir or DATA, f)
        if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h: bad.append(f)
    if bad: sys.exit("REFUSED (manifest): data files missing or changed: " + ",".join(bad[:5]))

def n_log():
    sys.path.insert(0, os.path.join(BT, "2026-12-05-shorts-futures-set", "code")); import dsr_log_scan as d
    return max(N_LOG_FLOOR, d.scan(open(os.path.join(BT, "PREREG-LOG.md")).read())[0])
def prep(o):
    fl = pe.Flow(o); ins = fl.seg == 0; hold = fl.seg == 1
    vcuts = np.quantile(fl.trail_range5[ins], np.linspace(0.1, 0.9, 9)); vol_dec = np.digitize(fl.trail_range5, vcuts)
    ccuts = np.quantile(fl.trail_cnt15[ins], np.linspace(0.1, 0.9, 9)); cnt_dec = np.digitize(fl.trail_cnt15, ccuts)
    return fl, ins, hold, vol_dec, cnt_dec
def load_orders_files(files):
    """pulse_engine.load_orders logic verbatim, but on an explicit file list (no glob)."""
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).sort_values(["t", "id"]).reset_index(drop=True)
    raw_n = len(df); zero_gap_raw = float((np.diff(df.t.values) == 0).mean())
    df["s"] = np.where(df.side == "b", 1, -1); df["pv"] = df.price * df.vol
    key = (df.t.round(6).astype(str) + "_" + df.s.astype(str)); new = (key != key.shift()).cumsum(); g = df.groupby(new, sort=False)
    o = pd.DataFrame({"t": g.t.first(), "s": g.s.first(), "vol": g.vol.sum(), "pv": g.pv.sum(), "n": g.size()}); o["price"] = o.pv / o.vol
    meta = dict(raw_trades=raw_n, orders=len(o), zero_gap_share_raw=zero_gap_raw, zero_gap_share_merged=float((np.diff(o.t.values) == 0).mean()), first_t=float(o.t.iloc[0]), last_t=float(o.t.iloc[-1]), days=len(files))
    return o.reset_index(drop=True), meta
def load_real(pair):
    files = sorted(os.path.join(DATA, f) for f, _, _ in manifest_entries() if f.startswith(pair + "_")); assert len(files) == 14, files
    return load_orders_files(files)
def cluster_t(ey, ed, gy, gd):
    """OLS y = a + b*flag with CR1 cluster-robust SE, cluster = UTC day (P3). Returns (t_b, n_clusters)."""
    y = np.r_[ey, gy].astype(float); x = np.r_[np.ones(len(ey)), np.zeros(len(gy))]; c = np.r_[ed, gd]; ok = ~np.isnan(y); y, x, c = y[ok], x[ok], c[ok]; n = len(y); cl = np.unique(c); G = len(cl)
    if G < 3 or x.sum() < 2 or (1 - x).sum() < 2: return float("nan"), int(G)
    X = np.c_[np.ones(n), x]; XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b; meat = np.zeros((2, 2))
    for gg in cl: k = c == gg; sc = X[k].T @ e[k]; meat += np.outer(sc, sc)
    V = G / (G - 1) * (n - 1) / (n - 2) * XtXi @ meat @ XtXi; return float(b[1] / np.sqrt(V[1, 1])), int(G)
def pooled_cluster(cls):
    if not cls: return float("nan"), 0
    return cluster_t(sum((c["ey"] for c in cls), []), sum((c["ed"] for c in cls), []), sum((c["gy"] for c in cls), []), sum((c["gd"] for c in cls), []))
def day_table(cls):
    ed = sum((c["ed"] for c in cls), []); ey = sum((c["ey"] for c in cls), []); gd = sum((c["gd"] for c in cls), []); gy = sum((c["gy"] for c in cls), []); out = []
    for d in sorted(set(ed) | set(gd)):
        e = [v for v, k in zip(ey, ed) if k == d]; g = [v for v, k in zip(gy, gd) if k == d]
        out.append(dict(utc_day=dt.datetime.fromtimestamp(d * 86400, dt.timezone.utc).strftime("%Y-%m-%d"), n_events=len(e), flagged_mean=float(np.nanmean(e)) if e else None, grid_mean=float(np.nanmean(g)) if g else None))
    return out

def seg_days(fl, seg):
    day = (fl.D // 86400).astype(np.int64); out = {}
    for d in np.unique(day[seg]): out[int(d)] = np.where(seg & (day == d))[0]
    return out
def frozen_flag(cfg, thr):
    cond, p, stat, ok, direction = cfg; return ok & ~np.isnan(stat) & ((stat >= thr) if direction == "ge" else (stat <= thr))
def frozen_flag3(cfg, thr):
    cond, p, stat, d = cfg; ok = ~np.isnan(stat); return ok & (stat >= thr) if d == "ge" else ok & (stat <= thr)
def welch(x, y): return welch_t(x, y)

# ---------------- S1 ----------------
def s1_select(fl, ins, vol_dec):
    cfgs = vd.build_configs(fl); best = {}; table = []
    for cfg in cfgs:
        flag, thr = vd.make_flag(cfg, ins); ev = pe.declust(np.where(flag & ins)[0], fl.D, 900)
        if len(ev) < 100: table.append(dict(cond=cfg[0], params=cfg[1], n_events=int(len(ev)), t_mae5=None)); continue
        grid = np.where(ins & ~flag & (np.arange(fl.n) % 90 == 0))[0]; t = welch_t(fl.out[300]["mae"][ev], fl.out[300]["mae"][grid])
        table.append(dict(cond=cfg[0], params=cfg[1], thr=float(thr), n_events=int(len(ev)), t_mae5=float(t)))
        if cfg[0] not in best or t < best[cfg[0]][0]: best[cfg[0]] = (t, cfg, thr)
    return cfgs, best, table
def s1_eval(fl, flag, seg, vol_dec, cnt_dec, pair):
    vd.C = tc.per_side(ASSET[pair]); r, ev, grid = vd.evaluate(fl, flag, seg, vol_dec)
    if len(ev) < 2: return r, ev
    pm = seg & ~flag; mae5 = fl.out[300]["mae"]
    r["p_mae5_count"], r["mae5_count_matched_mean"] = vd.matched_p(fl, ev, pm, fl.hour * 100 + cnt_dec, mae5, "low")
    r["p_mae5_shuffled"], r["mae5_shuffled_mean"], r["shuffle_unplaced_days"] = sp.shuffled_timing_p(ev, seg_days(fl, seg), mae5, 90, B)
    gi = np.where(seg & ~flag & (np.arange(fl.n) % 90 == 0))[0]; r["_cl"] = dict(ey=mae5[ev].tolist(), ed=(fl.D[ev] // 86400).astype(int).tolist(), gy=mae5[gi].tolist(), gd=(fl.D[gi] // 86400).astype(int).tolist())
    return r, ev
def veto_series(fl, flag, pair, step, H, mult=1):
    """reference long entries every `step` decisions; net at Kraken cost*mult; returns (mean_all, mean_kept, daily kept-minus-all)"""
    m = (np.arange(fl.n) % step == 0) & ((fl.seg == 0) | (fl.seg == 1)); rr = np.where(m)[0]; c = tc.per_side(ASSET[pair], mult)
    net = net_multiple(fl.out[H]["ret"][rr], c) - 1; fv = flag[rr]; day = (fl.D[rr] // 86400).astype(int); dd = []
    for d in np.unique(day):
        k = day == d
        if (~fv[k]).sum() and k.sum(): dd.append(float(net[k & ~fv].mean() - net[k].mean()))
    return float(net.mean()), float(net[~fv].mean()) if (~fv).sum() else float("nan"), dd
def gates_s1(r, wf, vet1, vet2, holm_p, dsr_v, cl_t):
    g = {}; n = r.get("n_events", 0); g["G1_n>=100"] = n >= 100
    g["G2_welch_t<-3_and_cluster_t<-3"] = bool(n >= 100 and r.get("t_mae5", 0) < -3 and cl_t < -3)
    g["G3_hour_p<0.01_and_holm<0.05"] = bool(r.get("p_mae5_hour", 1) < 0.01 and holm_p < 0.05)
    g["G4_controls_p<=0.05(vol,shuffled,count)"] = bool(r.get("p_mae5_vol", 1) <= 0.05 and r.get("p_mae5_shuffled", 1) <= 0.05 and r.get("p_mae5_count", 1) <= 0.05)
    g["G5_walkforward_same_sign_t<-2"] = bool(wf.get("t_mae5", 0) < -2)
    g["G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)"] = bool(vet1[1] > vet1[0] and vet2[1] > vet2[0])
    g["G7_DSR>=0.95"] = bool(dsr_v is not None and dsr_v >= 0.95)
    return g

def dsr_block(daily, n_total, n_log_):
    T = len(daily); v = 1.0 / max(T - 1, 1)
    return dict(T_days=T, at_N_log=sp.dsr(daily, n_log_, v), at_N_log_plus_own=sp.dsr(daily, n_total, v), var_sr_assumption="1/(T-1): null large-sample variance of a daily Sharpe estimate (no cross-config SR panel is built for flag statistics)")

# ---------------- S3 Leg A ----------------
def s3_select(fl, ins, cnt_dec):
    cfgs = fd.legA_configs(fl); best = {}; table = []
    for cfg in cfgs:
        flag, thr = fd.mkflag(cfg, ins); ev = pe.declust(np.where(flag & ins)[0], fl.D, 3600)
        if len(ev) < 100: table.append(dict(cond=cfg[0], params=cfg[1], n_events=int(len(ev)), t15=None)); continue
        grid = np.where(ins & ~flag & (np.arange(fl.n) % 360 == 0))[0]; r15 = fl.out[900]["ret"]; t = welch_t(r15[ev], r15[grid])
        table.append(dict(cond=cfg[0], params=cfg[1], thr=float(thr), n_events=int(len(ev)), t15=float(t)))
        if cfg[0] not in best or t < best[cfg[0]][0]: best[cfg[0]] = (t, cfg, thr)
    return cfgs, best, table
def s3_eval(fl, flag, seg, vol_dec, cnt_dec, pair):
    fd.C = tc.per_side(ASSET[pair]); r, ev = fd.ev_stats(fl, flag, seg, cnt_dec)
    if len(ev) < 2: return r, ev
    pm = seg & ~flag; r15 = fl.out[900]["ret"]
    r["p15_vol"], r["matched15_vol"] = fd.matched(ev, pm, fl.hour * 100 + vol_dec, r15)
    r["p15_shuffled"], r["shuffled15_mean"], r["shuffle_unplaced_days"] = sp.shuffled_timing_p(ev, seg_days(fl, seg), r15, 360, B)
    gi = np.where(seg & ~flag & (np.arange(fl.n) % 360 == 0))[0]; r["_cl"] = dict(ey=r15[ev].tolist(), ed=(fl.D[ev] // 86400).astype(int).tolist(), gy=r15[gi].tolist(), gd=(fl.D[gi] // 86400).astype(int).tolist())
    return r, ev
def gates_s3(r, wf, holm_p, dsr_v, cl_t):
    n = r.get("n_events", 0); g = {"G1_n>=100": n >= 100}
    g["G2_welch_t<-3_and_cluster_t<-3"] = bool(n >= 100 and r.get("t15", 0) < -3 and cl_t < -3)
    g["G3_hour_p<0.01_and_holm<0.05"] = bool(r.get("p15_hour", 1) < 0.01 and holm_p < 0.05)
    g["G4_controls_p<=0.05(vol,shuffled,count)"] = bool(r.get("p15_vol", 1) <= 0.05 and r.get("p15_shuffled", 1) <= 0.05 and r.get("p15_count", 1) <= 0.05)
    g["G5_walkforward_same_sign_t<-2"] = bool(wf.get("t15", 0) < -2)
    g["G7_DSR>=0.95"] = bool(dsr_v is not None and dsr_v >= 0.95)
    return g

# ---------------- pipeline ----------------
def run_pair_phase(pair, o, phase, frozen=None):
    """phase 'train': select and freeze on in-sample, screen stats + walk-forward. phase 'holdout': apply frozen thresholds."""
    fl, ins, hold, vol_dec, cnt_dec = prep(o); out = dict(pair=pair, n_dec=int(fl.n), span=[float(fl.D[0]), float(fl.D[-1]), float(fl.cut)], S1={}, S3={}); events = []
    cfgs1, best1, table1 = s1_select(fl, ins, vol_dec); out["S1_table"] = table1
    fit = ins & (fl.D < fl.cut50 - 3700); test = ins & (fl.D >= fl.cut50)
    if phase == "holdout":
        chosen1 = {}
        for cond, fz in frozen[pair]["S1"].items():
            cfg = [c for c in cfgs1 if c[0] == cond and c[1] == fz["params"]][0]; _, thr = vd.make_flag(cfg, ins)
            assert abs(thr - fz["thr"]) < 1e-12 * max(1, abs(thr)), f"frozen threshold mismatch {cond}"; chosen1[cond] = (None, cfg, thr)
    else: chosen1 = best1
    for cond, (t, cfg, thr) in chosen1.items():
        flag = frozen_flag(cfg, thr); seg = ins if phase == "train" else hold
        r, ev = s1_eval(fl, flag, seg, vol_dec, cnt_dec, pair)
        flag_wf, _ = vd.make_flag(cfg, fit); rwf, _ = s1_eval(fl, flag_wf, test, vol_dec, cnt_dec, pair)
        m1, k1, dd1 = veto_series(fl, flag, pair, 90, 900, 1); m2, k2, dd2 = veto_series(fl, flag, pair, 90, 900, 2)
        out["S1"][cond] = dict(params=cfg[1], thr=float(thr), res=r, walk_forward=rwf, veto_pf=dict(mean_all=m1, mean_kept=k1), veto_2x=dict(mean_all=m2, mean_kept=k2), daily_veto_value=dd1,
                               flags_per_day=float(flag[ins | hold].mean() * 8640))
        for i in ev: events.append(dict(study="S1", pair=pair, cond=cond, phase=phase, t_decision=float(fl.D[i]), hour=int(fl.hour[i]), mae5=float(fl.out[300]["mae"][i]), ret15=float(fl.out[900]["ret"][i])))
    cfgs3, best3, table3 = s3_select(fl, ins, cnt_dec); out["S3_table"] = table3
    if phase == "holdout":
        fz = frozen[pair]["S3"]; chosen3 = None
        if fz:
            cfg = [c for c in cfgs3 if c[0] == fz["cond"] and c[1] == fz["params"]][0]; _, thr = fd.mkflag(cfg, ins); assert abs(thr - fz["thr"]) < 1e-12 * max(1, abs(thr)); chosen3 = (None, cfg, thr)
    else:
        chosen3 = min(best3.values(), key=lambda x: x[0]) if best3 else None   # 'chosen config' = lowest in-sample t15 across the 10 configs (>= 100 events)
    if chosen3:
        t, cfg, thr = chosen3; flag = frozen_flag3(cfg, thr); seg = ins if phase == "train" else hold
        r, ev = s3_eval(fl, flag, seg, vol_dec, cnt_dec, pair)
        flag_wf, _ = fd.mkflag(cfg, fit); rwf, _ = s3_eval(fl, flag_wf, test, vol_dec, cnt_dec, pair)
        m1, k1, dd1 = veto_series(fl, flag, pair, 360, 900, 1); m2, k2, dd2 = veto_series(fl, flag, pair, 360, 900, 2)
        out["S3"] = dict(cond=cfg[0], params=cfg[1], thr=float(thr), res=r, walk_forward=rwf, veto_pf=dict(mean_all=m1, mean_kept=k1), veto_2x=dict(mean_all=m2, mean_kept=k2), daily_veto_value=dd1)
        for i in ev: events.append(dict(study="S3A", pair=pair, cond=cfg[0], phase=phase, t_decision=float(fl.D[i]), hour=int(fl.hour[i]), mae5=float(fl.out[300]["mae"][i]), ret15=float(fl.out[900]["ret"][i])))
    return out, events

def write_events(path, events):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["study", "pair", "cond", "phase", "t_decision", "hour", "mae5", "ret15"]); w.writeheader(); [w.writerow(e) for e in events]

def do_train():
    guard.require(STUDY); check_manifest()
    if os.path.exists(os.path.join(STUDY, "results", "TRAIN.LOCK")): sys.exit("REFUSED: train already run (results/TRAIN.LOCK); a rerun needs a new dated file")
    os.makedirs(os.path.join(STUDY, "results"), exist_ok=True); res = {}; ev = []; meta = {}
    for p in PAIRS:
        o, m = load_real(p); meta[p] = m; res[p], e = run_pair_phase(p, o, "train"); ev += e
    frozen = {p: dict(S1={c: dict(params=v["params"], thr=v["thr"]) for c, v in res[p]["S1"].items()}, S3=({k: res[p]["S3"][k] for k in ("cond", "params", "thr")} if res[p]["S3"] else None)) for p in PAIRS}
    json.dump(jclean(dict(frozen=frozen, results=res, meta=meta, costs={ASSET[p]: tc.rows(ASSET[p]) for p in PAIRS}, run=dt.datetime.now().astimezone().isoformat())), open(os.path.join(STUDY, "results", "results-train.json"), "w"), indent=1, default=str)
    write_events(os.path.join(STUDY, "results", "per-trade-train.csv"), ev); open(os.path.join(STUDY, "results", "TRAIN.LOCK"), "w").write(dt.datetime.now().astimezone().isoformat() + "\n")
    print("train done (SCREEN only):", {p: (len(res[p]["S1"]), bool(res[p]["S3"])) for p in PAIRS})

def build_final(res, trainres, meta, nlog):
    pvals1 = []; keys1 = []
    for p in PAIRS:
        for c, v in res[p]["S1"].items(): pvals1.append(v["res"].get("p_mae5_hour", 1.0)); keys1.append((p, c))
    pvals1 = [1.0 if (x is None or x != x) else x for x in pvals1]; adj1 = dict(zip(keys1, sp.holm(pvals1, HOLM_M["S1"]))) if pvals1 else {}
    pvals3 = []; keys3 = []
    for p in PAIRS:
        if res[p]["S3"]: pvals3.append(res[p]["S3"]["res"].get("p15_hour", 1.0)); keys3.append(p)
    pvals3 = [1.0 if (x is None or x != x) else x for x in pvals3]; adj3 = dict(zip(keys3, sp.holm(pvals3, HOLM_M["S3"]))) if pvals3 else {}
    out = dict(S1={}, S3={})
    for (p, c), a in adj1.items():
        v = res[p]["S1"][c]; w = trainres["results"][p]["S1"][c]["walk_forward"]
        cls = [res[q]["S1"][c]["res"]["_cl"] for q in PAIRS if c in res[q]["S1"] and "_cl" in res[q]["S1"][c]["res"]]
        ct_pool, G = pooled_cluster(cls); ct_pair, Gp = cluster_t(**{k: v["res"]["_cl"][k] for k in ("ey", "ed", "gy", "gd")}) if "_cl" in v["res"] else (float("nan"), 0)
        dsr_ = dsr_block(v["daily_veto_value"], nlog + N_OWN["S1"], nlog); dv = (dsr_["at_N_log_plus_own"] or {}).get("dsr")
        g = gates_s1(v["res"], w, (v["veto_pf"]["mean_all"], v["veto_pf"]["mean_kept"]), (v["veto_2x"]["mean_all"], v["veto_2x"]["mean_kept"]), a, dv, ct_pool)
        n = v["res"].get("n_events", 0)
        out["S1"][f"{p}:{c}"] = dict(holm_adj_p=a, dsr=dsr_, gates=g, n_events=n, welch_t=v["res"].get("t_mae5"), cluster_t_pooled_pairs=ct_pool, cluster_count_pooled=G, cluster_t_pair_only=ct_pair, cluster_count_pair=Gp, by_day=day_table([v["res"]["_cl"]]) if "_cl" in v["res"] else [],
                                     gates_all_met=bool(all(g.values())) if n >= 100 else None, insufficient=bool(n < 100))
    cls3 = [res[q]["S3"]["res"]["_cl"] for q in PAIRS if res[q]["S3"] and "_cl" in res[q]["S3"]["res"]]; ct3, G3 = pooled_cluster(cls3)
    for p, a in adj3.items():
        v = res[p]["S3"]; w = trainres["results"][p]["S3"]["walk_forward"]; dsr_ = dsr_block(v["daily_veto_value"], nlog + N_OWN["S3"], nlog); dv = (dsr_["at_N_log_plus_own"] or {}).get("dsr")
        g = gates_s3(v["res"], w, a, dv, ct3); n = v["res"].get("n_events", 0)
        out["S3"][p] = dict(holm_adj_p=a, dsr=dsr_, gates=g, n_events=n, welch_t=v["res"].get("t15"), cluster_t_pooled_pairs=ct3, cluster_count_pooled=G3, by_day=day_table([v["res"]["_cl"]]) if "_cl" in v["res"] else [], gates_all_met=bool(all(g.values())) if n >= 100 else None, insufficient=bool(n < 100))
    return out

LABEL = "14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY. RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing, no R:R)."
def write_results_md(path, fin, res, costs, nlog, verdict, meta):
    sp_ = {p: (res[p]["span"][1] - res[p]["span"][2]) / 86400 for p in PAIRS}
    L = [f"# {LABEL}", "", "Pulse taker-flow set v2: S1 veto baseline and S3 Leg A fading on Kraken BTC/ETH taker flow. Veto/flag study only; nothing here trades, shorts or opens futures. Pending Overseer review; never self-approved.", "", f"Overall: {verdict}", "",
         "## Disclosures", "- D2 5-year rule NOT MET (14 UTC days, 2026-11-19..2026-12-02, one regime); BTC and ETH only; BTC and ETH are NOT independent (highly correlated, same days).",
         "- Retroactive: the Dec 3 plans were registered and the Kraken day files fetched on Dec 3 (RETROACTIVE note kept); the Dec 3 engine crash-tests on a partial ETH cache were run and their outputs were not inspected.",
         "- Data: only the 28 files named in MANIFEST.tsv were read, each sha256-checked before use (no glob of the data folder). All 55 files in that folder carry a box mtime of 2026-12-04 23:14 to 23:16 MST (a copy or restore), so mtime is not provenance and no sha existed at fetch time; the Dec 3 log rows govern.",
         "- Legs NOT run by this runner: S2 majors clockwork/Hawkes, S3 Leg B, S3 Leg C (MELT; 'MELT REUSED, NOT A CLEAN HOLDOUT, migrated tokens only, GROSS, money BLOCKED'; Leg B/C shuffle control NOT MEASURED, BLOCKED until a locked runner implements the dated P5 note). Their Holm slots are reserved at p = 1.",
         f"- DSR N: N_log = {nlog} (max(371, highest N on PREREG-LOG)) and N_log + own configs (S1 {N_OWN['S1']}, S3 {N_OWN['S3']}) = {nlog + N_OWN['S1'] + N_OWN['S3']}; both printed per hypothesis; the summed value gates (a later launch adds any set already run).",
         f"- Holdout span: {sp_['XBTUSD']:.1f} days (BTC), {sp_['ETHUSD']:.1f} days (ETH). Leg A declusters by 60 minutes, so its ceiling is about 94 events per pair in the holdout (3.9 days x 24); S1 declusters by 15 minutes. n < 100 prints INSUFFICIENT SAMPLE.",
         f"- Costs (Kraken-primary, pass/fail and 2x hurdle): {json.dumps(costs)}. Sensitivity rows (never gates): {json.dumps(tc.sensitivity())}.", "- G6 reference long (every 15 minutes, 15-minute hold, no stop, no sizing, no R:R) and every 'net return of a long' figure are a RISK-RULE-NON-COMPLIANT SCREEN.", ""]
    L += ["## What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016, latest close, after fees, beside buy-and-hold)", "",
          "NOT APPLICABLE. This is a veto/flag study: it builds no strategy, holds no position and produces no equity curve, so there is no account value to compare with buy-and-hold. The data are 14 days of Kraken taker flow (2026-11-19 to 2026-12-02), which also cannot reach back to Dec 2025, Dec 2021 or Dec 2016. Nothing here is a statement about what $1,000 would have become.", ""]
    for k in ("S1", "S3"):
        L += [f"## {k} hypotheses", "", "| hypothesis | holdout n | Welch t | cluster t (UTC day, BTC+ETH pooled) | clusters | Holm adj p | gates | DSR at N_log / N_log+own |", "|---|---|---|---|---|---|---|---|"]
        for h, v in fin[k].items():
            if v["insufficient"]: L.append(f"| {h} | {v['n_events']} | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |"); continue
            ds = v["dsr"]; L.append(f"| {h} | {v['n_events']} | {fnum(v['welch_t'], 2)} | {fnum(v['cluster_t_pooled_pairs'], 2)} | {v['cluster_count_pooled']} | {v['holm_adj_p']:.4g} | {'SCREEN GATE MET' if v['gates_all_met'] else 'SCREEN GATE NOT MET'} (information only); not met: {[g for g, x in v['gates'].items() if not x]} | {fnum((ds['at_N_log'] or {}).get('dsr'), 3)} / {fnum((ds['at_N_log_plus_own'] or {}).get('dsr'), 3)} |")
        L.append("")
        for h, v in fin[k].items():
            if v["by_day"]: L += [f"Cluster t by UTC day, {k} {h} (holdout; flagged mean vs grid mean of the primary outcome):", "", "| UTC day | flagged events | flagged mean | grid mean |", "|---|---|---|---|"] + [f"| {d['utc_day']} | {d['n_events']} | {fnum(d['flagged_mean'], 5)} | {fnum(d['grid_mean'], 5)} |" for d in v["by_day"]] + [""]
    L += ["Rerun: `bash run.sh train` then ONE `bash run.sh holdout`; a second holdout is refused (results/HOLDOUT.LOCK)."]
    open(path, "w").write("\n".join(L) + "\n")
def do_holdout():
    guard.require(STUDY); check_manifest(); R = os.path.join(STUDY, "results")
    if not os.path.exists(os.path.join(R, "TRAIN.LOCK")): sys.exit("REFUSED: no train run on file")
    if os.path.exists(os.path.join(R, "HOLDOUT.LOCK")): sys.exit("REFUSED: the ONE holdout run was already made")
    open(os.path.join(R, "HOLDOUT.LOCK"), "w").write(dt.datetime.now().astimezone().isoformat() + "\n")
    tr = json.load(open(os.path.join(R, "results-train.json"))); frozen = tr["frozen"]; res = {}; ev = []; meta = {}
    for p in PAIRS:
        o, m = load_real(p); meta[p] = m; res[p], e = run_pair_phase(p, o, "holdout", frozen); ev += e
    nlog = n_log(); fin = build_final(res, tr, meta, nlog)
    allp = [v["gates_all_met"] for k in ("S1", "S3") for v in fin[k].values()]
    verdict = "SCREEN GATE MET for at least one hypothesis (information only)" if any(x is True for x in allp) else ("INSUFFICIENT SAMPLE for at least one hypothesis; remaining hypotheses: SCREEN GATE NOT MET (information only)" if any(v["insufficient"] for k in ("S1", "S3") for v in fin[k].values()) else "SCREEN GATE NOT MET (information only)")
    costs = {ASSET[p]: tc.rows(ASSET[p]) for p in PAIRS}
    base = make_base("Pulse taker-flow set v2: S1 veto baseline + S3 Leg A fading (Kraken BTC/ETH)", "experimental", "backtested", START, END, "Kraken spot public trades (flow data)", "Kraken-primary: max(2x0.80% + measured touch/slippage, 0.70%) RT and 2x hurdle (taker_cost.py)", N_OWN["S1"] + N_OWN["S3"], verdict, [],
                     classification_verdict=verdict, holdout_pass=bool(any(x is True for x in allp)), cost_passfail=costs, cost_sensitivity=tc.sensitivity(), dsr_pbo_reason="PBO not applicable to flag statistics; DSR reported per hypothesis in 'final' at N_log and N_log+own", holm_m=HOLM_M, n_cum_at_launch=nlog,
                     controls="hour-matched, vol-matched, trailing-count-matched, shuffled timing (2,000 draws each); cluster t by UTC day", label=LABEL, final=fin, holdout=res, legs_not_run="S2, S3 Leg B, Leg C (Holm slots reserved p=1)",
                     not_applicable_trade_metrics="null = not applicable to a filter/veto study (no strategy trades)")
    ns = "; ".join(f"{k} {h}: n={v['n_events']}" for k in ("S1", "S3") for h, v in fin[k].items())
    base["runs"] = [dict(date=dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), holdout_span_days={p: (res[p]["span"][1] - res[p]["span"][2]) / 86400 for p in PAIRS}, tests=ns, ledger=[dict(date=dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), test="Pulse taker-flow v2 (14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY)", folder=os.path.basename(STUDY), data_range=f"{START} to {END}", n=ns[:200], metrics="see results.md (Welch t, cluster t, Holm, controls, DSR at two N)", t_stat="see results.md", verdict=verdict)])]
    json.dump(jclean(base), open(os.path.join(R, "results-holdout.json"), "w"), indent=1, default=str); json.dump(jclean(base), open(os.path.join(STUDY, "results.json"), "w"), indent=1, default=str)
    write_events(os.path.join(R, "per-trade-holdout.csv"), ev); write_results_md(os.path.join(STUDY, "results.md"), fin, res, costs, nlog, verdict, meta); print(verdict)

# ---------------- self-test ----------------
def synth(seed, days=6, rate=0.35, plant=False, fade=False):
    """Poisson order flow; plant=True adds a veto edge: random 'burst episodes' (rate x8 for 120 s) followed by a -0.4% drift over the next 300 s (adverse excursion for a long)."""
    rng = np.random.default_rng(seed); T = days * 86400; n = int(rate * T * 1.1); t = 1.8e9 + np.sort(rng.uniform(0, T, n)); ret = rng.normal(0, 1.5e-5, n)
    if plant:
        eps = np.sort(rng.uniform(86400, T - 600, int(days * 24 * 3)))
        add = []
        for e in eps:
            add.append(1.8e9 + e + np.sort(rng.uniform(0, 120, int(rate * 8 * 120))))
            k = (t >= 1.8e9 + e + 120) & (t < 1.8e9 + e + 420); ret[k] -= 0.004 / max(k.sum(), 1)
        t2 = np.concatenate([t] + add); r2 = np.concatenate([ret, rng.normal(0, 1.5e-5, sum(len(a) for a in add))]); idx = np.argsort(t2); t = t2[idx]; ret = r2[idx]
    if fade:
        eps = np.sort(rng.uniform(86400, T - 1800, int(days * 24 * 2))); add = []
        for e in eps:
            g = 0.5 * 1.05 ** np.arange(80); c = np.cumsum(g); c = c[c < 600]; add.append(1.8e9 + e + c)
            k = (t >= 1.8e9 + e + 600) & (t < 1.8e9 + e + 1500); ret[k] -= 0.005 / max(k.sum(), 1)
        t2 = np.concatenate([t] + add); r2 = np.concatenate([ret, rng.normal(0, 1.5e-5, sum(len(a) for a in add))]); idx = np.argsort(t2); t = t2[idx]; ret = r2[idx]
    price = 50000 * np.exp(np.cumsum(ret)); s = rng.choice([-1, 1], len(t)); vol = rng.exponential(0.05, len(t)) + 1e-4
    return pd.DataFrame({"t": t, "s": s, "vol": vol, "price": price})
def selftest():
    import tempfile; res = {}; ok = True
    def chk(name, cond): 
        nonlocal ok; res[name] = bool(cond); ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name, flush=True)
    # guard
    pre = "a" * 64; rev = "deadbeef12345678"; lk = "c" * 64
    lock = f"| d | taker flow CODE LOCK {pre[:12]} codehashes {lk} | f | h | n |\n"
    good = lock + f"| d | OVERSEER 3 CLEARED pulse taker flow {pre[:12]} review {rev} | f | h | n |\n| d | LEAD-BRAIN CLEARED pulse taker flow {pre[:12]} review {rev} | f | h | n |\n"
    nolock = good.split("\n", 1)[1]; early = good.split("\n")[1] + "\n" + lock + good.split("\n")[2] + "\n"
    chk("guard: lock row then both keys -> allowed", guard.check_keys(good, pre, lk)[0])
    chk("guard: keys with no CODE LOCK row -> refused", not guard.check_keys(nolock, pre, lk)[0])
    chk("guard: a key filed BEFORE the lock does not count", not guard.check_keys(early, pre, lk)[0])
    chk("guard: lock row quoting a different CODE-HASHES sha -> refused", not guard.check_keys(good, pre, "d" * 64)[0])
    chk("guard: 8-hex review prefix is too short (needs 16)", not guard.check_keys(good.replace(rev, "deadbeef"), pre, lk)[0])
    gl = good.split("\n"); O3r, SAr = gl[1] + "\n", gl[2] + "\n"
    chk("guard: only O3 -> refused", not guard.check_keys(lock + O3r, pre, lk)[0])
    chk("guard: only Lead Brain -> refused", not guard.check_keys(lock + SAr, pre, lk)[0])
    chk("guard: NOT CLEARED rows refused", not guard.check_keys(good.replace("CLEARED", "NOT CLEARED"), pre, lk)[0])
    chk("guard: one row naming both is not two keys", not guard.check_keys(lock + f"| d | OVERSEER 3 and LEAD-BRAIN CLEARED {pre[:12]} review {rev} | f | h | n |\n", pre, lk)[0])
    chk("guard: different review prefixes refused", not guard.check_keys(lock + O3r + SAr.replace(rev, "0123456789abcdef"), pre, lk)[0])
    chk("guard: wrong prereg sha refused", not guard.check_keys(good, "b" * 64, lk)[0])
    # real-log state: must be refused today (no CLEARED rows)
    try: guard.require(STUDY, need_code=False); chk("guard: live log refuses train today", False)
    except SystemExit as e: chk("guard: live log refuses train today", "REFUSED" in str(e))
    # costs
    chk("cost: BTC Kraken pass/fail ~1.657% RT and 2x ~3.314%", abs(tc.rows("BTC")["passfail_rt"] - 0.0165683) < 1e-6 and abs(tc.rows("BTC")["hurdle_2x_rt"] - 0.0331366) < 1e-6)
    chk("cost: ETH ~1.626% RT", abs(tc.rows("ETH")["passfail_rt"] - 0.016258) < 1e-6)
    # holm
    h = sp.holm([0.001, 0.02, 0.5], 12); chk("holm: padded to m=12 (0.001 -> 0.012, 0.02 -> 0.22)", abs(h[0] - 0.012) < 1e-9 and abs(h[1] - 0.22) < 1e-9)
    # shuffled timing sanity: events planted at a quiet-outcome subset give low p; random events give p ~ uniform
    rng = np.random.default_rng(1); n = 8640 * 4; D = np.arange(n); outcome = rng.normal(0, 1, n)
    days = {d: np.arange(d * 8640, (d + 1) * 8640) for d in range(4)}
    ev_rand = np.concatenate([np.sort(rng.choice(8640 // 90, 6, replace=False)) * 90 + d * 8640 for d in range(4)])
    p_r, _, _ = sp.shuffled_timing_p(ev_rand, days, outcome, 90, 500); chk("shuffle: random flags give p not tiny", p_r > 0.02)
    low = np.argsort(outcome)[:24]; low = np.array([x for x in low]); 
    # flags at the 6 lowest outcomes per day (spaced >= 90) -> observed mean far below shuffled
    evl = []
    for d in range(4):
        a = days[d]; o = np.argsort(outcome[a]); sel = []
        for i in o:
            if all(abs(i - j) >= 90 for j in sel): sel.append(i)
            if len(sel) == 6: break
        evl += [a[i] for i in sel]
    p_l, _, _ = sp.shuffled_timing_p(np.array(sorted(evl)), days, outcome, 90, 500); chk("shuffle: flags placed on bad outcomes give p ~ 0", p_l < 0.01)
    # planted edge vs random control through the full S1 pipeline (train-phase code path, synthetic data; no real data, no guard needed)
    for nm, plant in (("planted", True), ("random", False)):
        o = synth(5 if plant else 6, plant=plant); fl, ins, hold, vol_dec, cnt_dec = prep(o)
        cfgs, best, table = s1_select(fl, ins, vol_dec); passed = []; ts = []
        for cond, (t, cfg, thr) in best.items():
            flag = frozen_flag(cfg, thr); r, ev = s1_eval(fl, flag, hold, vol_dec, cnt_dec, "XBTUSD")
            if r.get("n_events", 0) >= 20:
                ts.append((cond, r.get("t_mae5"), r.get("p_mae5_hour"), r.get("p_mae5_shuffled"), r.get("p_mae5_count")))
                if r["t_mae5"] < -3 and r["p_mae5_hour"] < 0.01 and r["p_mae5_vol"] <= 0.05 and r["p_mae5_shuffled"] <= 0.05 and r["p_mae5_count"] <= 0.05: passed.append(cond)
        print(nm, "S1 holdout t/p:", ts, "passing (n>=20 variant of G1-G4):", passed, flush=True)
        if plant: chk("planted edge: at least one burst condition passes t, hour, vol, shuffled and count controls on holdout", len(passed) >= 1)
        else: chk("random control: no condition passes the controls", len(passed) == 0)
    # P9 (i) LOOKAHEAD: truncating the data after time t must not change any raw feature at decisions <= t
    o = synth(21, days=4); T0 = o.t.iloc[0]; tcut = T0 + 3 * 86400 + 20000; flA = pe.Flow(o); flB = pe.Flow(o[o.t <= tcut].reset_index(drop=True)); k = int(flB.n); same = bool(np.array_equal(flA.D[:k], flB.D))
    feats = [("counts30", lambda f: f.feat_counts(30)["ratio_all"]), ("counts300", lambda f: f.feat_counts(300)["ratio_buy"]), ("cv50", lambda f: f.feat_cv(50)), ("hawkes10", lambda f: f.feat_hawkes(10)), ("conc60", lambda f: f.feat_conc(60)), ("slope300", lambda f: f.feat_gap_slope(300)), ("ewma300", lambda f: f.feat_ewma_fade(300))]
    for nm_, fn in feats:
        a = np.asarray(fn(flA))[:k]; b = np.asarray(fn(flB))[:k]; eq = bool(np.allclose(a, b, equal_nan=True)); same &= eq
        if not eq: print("LOOKAHEAD DIFF in", nm_)
    chk("lookahead: deleting all data after t changes no feature at decisions <= t (7 features, %d decisions)" % k, same and k > 1000)
    # P9 (iii) manifest tamper
    td = tempfile.mkdtemp(); fn_ = os.path.join(td, "XBTUSD_2026-01-01.csv.gz"); open(fn_, "wb").write(b"abc"); mp = os.path.join(td, "M.tsv"); open(mp, "w").write("XBTUSD_2026-01-01.csv.gz\t3\t" + hashlib.sha256(b"abc").hexdigest() + "\n")
    try: check_manifest(mp, td); a_ok = True
    except SystemExit: a_ok = False
    open(fn_, "wb").write(b"abd")
    try: check_manifest(mp, td); b_ok = True
    except SystemExit: b_ok = False
    chk("manifest: intact file accepted, tampered file refused", a_ok and not b_ok)
    chk("manifest: the live MANIFEST.tsv has 28 entries and every file verifies", len(manifest_entries()) == 28 and (check_manifest() is None))
    src = open(os.path.abspath(__file__)).read(); chk("runner contains no glob of the data folder (P8)", "glob.glob" not in src.split("def selftest")[0] and "os.listdir" not in src.split("def selftest")[0])
    # cluster t sanity: a flag effect shared across days gives a large |t|, noise gives |t| small
    rng = np.random.default_rng(3); days = np.repeat(np.arange(10), 40); y0 = rng.normal(0, 1, 400) + np.repeat(rng.normal(0, 1, 10), 40); x_ = np.arange(400) % 2 == 0
    t_noise, G_ = cluster_t(y0[x_], days[x_], y0[~x_], days[~x_]); t_eff, _ = cluster_t(y0[x_] - 5, days[x_], y0[~x_], days[~x_]); chk("cluster t: noise |t|<3 and a -5 shift gives t<-3, 10 clusters", abs(t_noise) < 3 and t_eff < -3 and G_ == 10)
    # real data load equivalence: manifest loader == engine loader on the same files (BTC, first 14 days)
    o1, m1 = load_real("ETHUSD"); o2, m2 = pe.load_orders(DATA, "ETHUSD", [d for d in pe.common_window(DATA, PAIRS) if START <= d <= END]); chk("manifest loader returns the same orders as the Dec 3 engine loader (ETH, %d orders)" % len(o1), len(o1) == len(o2) and np.array_equal(o1.t.values, o2.t.values) and np.allclose(o1.vol.values, o2.vol.values))
    # end-to-end train -> ONE holdout on synthetic flow in a temp folder (guard/manifest bypassed ONLY here), incl. Holm, gates, DSR, per-trade file, LOCK refusal of a second holdout
    import shutil
    me = sys.modules[__name__]; real = (me.STUDY, me.load_real, me.check_manifest, guard.require)
    for nm, kw in (("e2e planted-burst", dict(plant=True, days=9)), ("e2e planted-fade", dict(fade=True, days=9)), ("e2e random", dict(days=9))):
        tmp = tempfile.mkdtemp(); me.STUDY = tmp
        me.load_real = lambda p, kw=kw: (synth(11 if p == "XBTUSD" else 12, **kw), {}); me.check_manifest = lambda: None; guard.require = lambda *a, **k: None
        try:
            do_train(); do_holdout(); J = json.load(open(os.path.join(tmp, "results", "results-holdout.json"))); fin = J["final"]
            keys_ok = all(k in J for k in ("method", "category", "status", "test_window", "venue", "cost_model", "dsr", "pbo", "n_trials", "holm_m", "cost_passfail", "verdict"))
            npass = [(k, h) for k in ("S1", "S3") for h, v in fin[k].items() if v["gates_all_met"]]; tops = {k: {h: (round(v["holm_adj_p"], 4), [g for g, x in v["gates"].items() if not x]) for h, v in fin[k].items()} for k in ("S1", "S3")}
            print(nm, "gates_all_met:", npass, "| S1 (n, welch t, cluster t, clusters):", {h: (v["n_events"], round(v["welch_t"] or 0, 2), round(v["cluster_t_pooled_pairs"], 2), v["cluster_count_pooled"]) for h, v in fin["S1"].items()}, "| S3:", {h: (v["n_events"], round(v["welch_t"] or 0, 2), round(v["cluster_t_pooled_pairs"], 2), v["cluster_count_pooled"], round(v["holm_adj_p"], 4)) for h, v in fin["S3"].items()}, flush=True)
            import re as _re; txt = open(os.path.join(tmp, "results.md")).read() + json.dumps(J["verdict"]) + J["label"]
            chk(nm + ": results.md carries the P1 label and no banned words (PASS, CANDIDATE, confirmed, works, paper)", txt.startswith("# 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY") and not _re.search(r"\bPASS\b|\bCANDIDATE\b|\bconfirmed\b|\bworks\b|\bpaper\b", txt))
            chk(nm + ": cluster t, cluster count and by-day table present", all(("cluster_t_pooled_pairs" in v and v["cluster_count_pooled"] >= 3) for v in fin["S1"].values() if v["n_events"] >= 2) and "Cluster t by UTC day" in txt and "What if I had started" in txt and "NOT APPLICABLE" in txt)
            chk(nm + ": train + holdout run end to end, results.json keys present, per-trade files written", keys_ok and os.path.exists(os.path.join(tmp, "results", "per-trade-holdout.csv")))
            try: do_holdout(); chk(nm + ": second holdout refused", False)
            except SystemExit as e: chk(nm + ": second holdout refused", "REFUSED" in str(e))
            g4 = "G4_controls_p<=0.05(vol,shuffled,count)"; g3 = "G3_hour_p<0.01_and_holm<0.05"
            if nm == "e2e planted-burst": chk(nm + ": at least one S1 hypothesis meets G2-G4 (G1 n>=100 not reachable on the 6-day synthetic set)", any(v["gates"]["G2_welch_t<-3_and_cluster_t<-3"] and v["gates"][g3] and v["gates"][g4] for v in fin["S1"].values()))
            if nm == "e2e planted-fade": chk(nm + ": S3 fading flag: Welch t < -2, cluster t < -3, G3 and G4 met on a planted fade edge (n >= 100 not reachable on the synthetic set)", any((v["welch_t"] or 0) < -2 and v["cluster_t_pooled_pairs"] < -3 and v["gates"][g3] and v["gates"][g4] for v in fin["S3"].values()))
            if nm == "e2e random": chk(nm + ": nothing passes every gate", not npass)
        finally:
            me.STUDY, me.load_real, me.check_manifest, guard.require = real; shutil.rmtree(tmp, ignore_errors=True)
    json.dump(res, open(os.path.join(STUDY, "selftest-result.json"), "w"), indent=1); print("SELFTEST", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else ""
    if m == "selftest": selftest()
    elif m == "train": do_train()
    elif m == "holdout": do_holdout()
    else: sys.exit(__doc__)
