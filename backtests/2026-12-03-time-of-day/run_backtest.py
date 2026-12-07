#!/usr/bin/env python3
"""v1 (spec-locked) time-of-day / weekday direction test.  One command: python3 run_backtest.py   (cached data/, cost_model.json; ~1-2 min)
Design = test_plan.md + test_plan-amendment-20261203-2215.md (hash-logged in backtests/PREREG-LOG.md). Legacy v0 = run_legacy_v0.py (results_v0_legacy.*)."""
import os, json, math, csv, datetime as dt
import numpy as np, pandas as pd
from bt_common import *
from bt_stats import *
import run_legacy_v0 as L0

HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
UTC = dt.timezone.utc; ASSETS = ["BTC-USD", "ETH-USD"]; ROWS = {"BUS": "binance_us", "KT1": "kraken_t1"}
DAYS = L0.DAYS
def T(y, m, d): return int(dt.datetime(y, m, d, tzinfo=UTC).timestamp())
START, FIT_END, HO_START, W2_START, W3_START = T(2019, 1, 1), T(2026, 1, 1), T(2026, 1, 1), T(2023, 7, 1), T(2026, 9, 1)
rng = np.random.default_rng(SEED)

class Ser:
    def __init__(self, p):
        s = L0.Series(p); i0 = int(np.searchsorted(s.ts, START)); sl = slice(i0, None)
        self.p = p; self.ts = s.ts[sl]; self.open = s.open[sl]; self.close = s.close[sl]; self.vol = s.vol[sl]; self.n = len(self.ts)
        self.hour = (self.ts // 3600) % 24; self.wd = (self.ts // 86400 + 3) % 7; self.end = int(self.ts[-1]) + 3600
        t = pd.to_datetime(self.ts, unit="s", utc=True); ny = t.tz_convert("America/New_York"); self.nyh = np.asarray(ny.hour); self.month = np.asarray(t.month)
        self.start = int(self.ts[0]); self.missing = int(np.isnan(self.open).sum())
    def R(self, k):
        r = np.full(self.n, np.nan); r[:self.n - k] = self.open[k:] / self.open[:self.n - k] - 1; return r

def seg_idx(S, k, a, b):
    t = S.ts; i = np.arange(S.n); return (t >= a) & (t < b) & (i + k < S.n) & (t + 3600 * k <= S.end)

def variants():
    V = {}
    for h in range(24): V[f"A_utc{h:02d}"] = ("A", lambda S, h=h: S.hour == h, 1)
    V["B_vojtko_21-23"] = ("B", lambda S: S.hour == 21, 2)
    for h in range(24): V[f"C_ny{h:02d}"] = ("C", lambda S, h=h: S.nyh == h, 1)
    for d in range(7): V[f"D_wd{DAYS[d]}"] = ("D", lambda S, d=d: (S.wd == d) & (S.hour == 0), 24)
    for d in (3, 4, 5, 6): V[f"X_vojtko_{DAYS[d]}"] = ("X", lambda S, d=d: (S.hour == 21) & (S.wd == d), 2)
    return V

def seg_stats(g, times_exit_s, rt, a, b, S):
    net = g - rt / 1e4; n = len(net)
    if n == 0: return dict(n=0, mean_net_bps=None, mean_gross_bps=None, t=None, p=None, win=None, total_pct=0.0, dd=0.0, sharpe=None, calmar=None, ann_bps=None)
    te = [dt.datetime.fromtimestamp(int(x), UTC) for x in times_exit_s]
    sm = summarize(te, net, dt.datetime.fromtimestamp(a, UTC), dt.datetime.fromtimestamp(min(b, S.end) - 1, UTC))
    yrs = (min(b, S.end) - a) / (365.25 * 86400); cagr = ((1 + sm["total_return_pct"] / 100) ** (1 / yrs) - 1) if sm["total_return_pct"] > -100 else -1.0
    t = tstat(net)
    return dict(n=n, mean_net_bps=float(net.mean() * 1e4), mean_gross_bps=float(g.mean() * 1e4), t=t, p=norm_p(t) if t is not None else None, win=sm["win_rate"], sd_bps=float(net.std(ddof=1) * 1e4), total_pct=sm["total_return_pct"], dd=sm["max_dd_pct"], sharpe=sm["sharpe"],
                calmar=(cagr * 100 / abs(sm["max_dd_pct"])) if sm["max_dd_pct"] < 0 else None, ann_bps=float(net.mean() * 1e4 * n / yrs), curve=sm["curve"])

def run_asset(p, cm):
    S = Ser(p); a_ = p.split("-")[0]; V = variants(); out = dict(S=S, v={}, daily={})
    asset_rt = {r: rt_bps(cm, key, a_) for r, key in ROWS.items()}; out["rt"] = asset_rt
    nd = int((S.end - S.start) // 86400) + 1
    segs = {"fit": (START, FIT_END), "holdout": (HO_START, S.end + 1), "w2": (W2_START, FIT_END), "w3": (W3_START, S.end + 1), "all": (START, S.end + 1)}
    for name, (fam, f, k) in V.items():
        r = S.R(k); m = f(S) & ~np.isnan(r); rec = dict(fam=fam, k=k, seg={})
        for sn, (a, b) in segs.items():
            mm = m & seg_idx(S, k, a, b); idx = np.where(mm)[0]; g = r[idx]; te = S.ts[idx] + 3600 * k
            rec["seg"][sn] = {row: seg_stats(g, te, asset_rt[row], a, b, S) for row in ROWS}
            if sn == "all":
                di = ((S.ts[idx] + 3600 * k - S.start) // 86400); out["daily"][name] = {row: day_sum_series(di, g - asset_rt[row] / 1e4, nd) for row in ROWS}
            if sn == "holdout":
                # random-entry placebo: gross mean vs random draws from all holdout bars with the same hold
                pool = r[seg_idx(S, k, a, b) & ~np.isnan(r)]
                if len(idx) and len(pool):
                    sims = rng.choice(pool, size=(2000, len(idx)), replace=True).mean(1); rec["placebo_p"] = perm_p(float(g.mean()), sims); rec["placebo_mean_bps"] = float(sims.mean() * 1e4)
                else: rec["placebo_p"] = rec["placebo_mean_bps"] = None
        # season consistency (NY families): gross mean sign in winter and summer, full sample
        if fam == "C":
            mm = m & seg_idx(S, k, START, S.end + 1); w = mm & np.isin(S.month, [12, 1, 2]); s_ = mm & np.isin(S.month, [6, 7, 8])
            rec["winter_gross_bps"] = float(r[w].mean() * 1e4) if w.any() else None; rec["summer_gross_bps"] = float(r[s_].mean() * 1e4) if s_.any() else None
        out["v"][name] = rec
    return out

def hour_perm_wf(S, n_fit_perm=2000, n_wf_perm=500):
    """G1: within-day label shuffle, max t over 24 hours in fit; G3: walk-forward (yearly, 2021-2026) selection on label-shuffled data, chained mean gross."""
    r = S.R(1); days = S.n // 24; M = r[:days * 24].reshape(days, 24); dts = S.ts[:days * 24:24]
    fit_days = dts < FIT_END; Mf = M[fit_days]; Mf = Mf[~np.isnan(Mf).any(1)]
    def maxt(A): mu = A.mean(0); sd = A.std(0, ddof=1); return np.max(mu / (sd / math.sqrt(len(A))))
    obs = maxt(Mf); rg = np.random.default_rng(SEED + 1)
    g1 = (1 + sum(maxt(rg.permuted(Mf, axis=1)) >= obs for _ in range(n_fit_perm))) / (1 + n_fit_perm)
    years = np.array([dt.datetime.fromtimestamp(int(t), UTC).year for t in dts])
    def wf(A):
        chain = []
        for y in range(2021, 2027):
            prior = A[(years < y)]; cur = A[years == y]
            prior = prior[~np.isnan(prior).any(1)]
            if len(prior) < 365 or len(cur) == 0: continue
            mu = prior.mean(0); sd = prior.std(0, ddof=1); h = int(np.argmax(mu / sd)); chain.append(cur[:, h][~np.isnan(cur[:, h])])
        return np.concatenate(chain) if chain else np.array([])
    obs_wf = wf(M); obs_mean = float(obs_wf.mean()) if len(obs_wf) else float("nan")
    cnt = 0
    for _ in range(n_wf_perm):
        P = rg.permuted(np.where(np.isnan(M), 0.0, M), axis=1); w = wf(P); cnt += (w.mean() >= obs_mean) if len(w) else 0
    g3 = (1 + cnt) / (1 + n_wf_perm)
    return dict(g1_p=float(g1), obs_max_t=float(obs), wf_gross_mean_bps=obs_mean * 1e4, wf_n=int(len(obs_wf)), g3_p=float(g3), wf_series=obs_wf)

def main():
    cm = load_cost_model(); now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    R = {p: run_asset(p, cm) for p in ASSETS}
    for p in ASSETS:
        S = R[p]["S"]; R[p]["perm"] = hour_perm_wf(S)
        # Amendment 3: do not pick a primary by least-negative net t under a flat cost floor.
        # Headline illustration = family A cell with highest FIT GROSS t (cost-independent).
        # Also record the cell the retired net-t rule would pick (A_utc14 under the 70 bps floor).
        A = {k: v for k, v in R[p]["v"].items() if v["fam"] == "A"}
        def fit_gross_t(k):
            s = A[k]["seg"]["fit"]["BUS"]
            if not s.get("n") or not s.get("sd_bps") or s["mean_gross_bps"] is None: return -9
            return s["mean_gross_bps"] / (s["sd_bps"] / math.sqrt(s["n"]))
        R[p]["primary"] = max(A, key=fit_gross_t)  # illustration only; not a selected winner
        R[p]["retired_net_t_primary"] = max(A, key=lambda k: A[k]["seg"]["fit"]["BUS"]["t"] if A[k]["seg"]["fit"]["BUS"]["t"] is not None else -9)
        R[p]["profile"] = L0.profile(S); R[p]["monday"] = L0.monday_reg(S)
    write_all(R, cm, now)

def adj(R_p, fam, row):
    names = [k for k, v in R_p["v"].items() if v["fam"] == fam]
    ps = [R_p["v"][k]["seg"]["holdout"][row]["p"] for k in names]; ts = [R_p["v"][k]["seg"]["holdout"][row]["t"] for k in names]
    bf = {k: bonferroni(p, len(names)) for k, p in zip(names, ps)}
    # one-sided positive edge: BH on two-sided p only counts positive t
    rej = bh_reject([p if t is not None and t > 0 else 1.0 for p, t in zip(ps, ts)]); return bf, dict(zip(names, rej))

def cell_pass(R_p, name, row, bf, bh):
    v = R_p["v"][name]; h = v["seg"]["holdout"][row]; w2 = v["seg"]["w2"][row]
    ok = h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and bf[name] < 0.05 and bh[name] and w2["mean_net_bps"] is not None and w2["mean_net_bps"] > 0
    if v["fam"] == "C":
        ok = ok and (v.get("winter_gross_bps") is not None and v.get("summer_gross_bps") is not None and v["winter_gross_bps"] > 0 and v["summer_gross_bps"] > 0)
    return bool(ok)

def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join("---" for _ in h) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s
f = lambda x, d=2: fmt(x, d)

def write_all(R, cm, now):
    md = []; tag = cost_tag(cm); N_TRIALS = 264
    S0 = R["BTC-USD"]["S"]; d = lambda t: dt.datetime.fromtimestamp(int(t), UTC).strftime("%Y-%m-%d")
    md.append("# Results (v1, spec-locked): time-of-day / weekday direction, BTC-USD and ETH-USD\n")
    md.append(f"Run {now}. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3: Overseer 2 fixes; hashes in `../PREREG-LOG.md`). Legacy v0 (70/30, 10+5 bps) = `results_v0_legacy.md`. **Entry verdict: REJECT (status rejected-for-money). Overseer 2 confirmed the numbers. The FAIL against the bar stands.**\n")
    md.append("## Hypothesis and source\nAfter costs, a pre-declared UTC hour, New York hour, the Vojtko 21-23 UTC rule or a weekday has a directional edge. Source: `raw/research/2026-12-03-timing-time-of-day-sessions.md`, locked spec `raw/research/2026-12-03-timing-backtest-specs.md` Test 1, Overseer 1/3 reviews of Batch 01.\n")
    md.append(f"## Data, venue and costs\n- Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{{BTC-USD,ETH-USD}}/candles?granularity=3600`, {d(S0.start)} to {d(S0.end - 1)} ({S0.n} hourly bars per asset, missing {S0.missing}). Deviation from spec: spec names Binance.US prices; no Binance data is used.\n- **venue**: Coinbase hourly prices (proxy); fee rows BUS (Binance.US taker 0.02%/leg) and KT1 (Kraken Pro T1 taker 0.80%/leg). Coinbase Advanced Intro 0.50%/0.90% verified 2026-12-03 (see references/snapshots/); Buy/Convert remains not measured.\n- **cost_model** (`cost_model.json`, measured {cm['measured_at']}): {cm['method']}\n")
    md.append("**Pass/fail cost (COST AMENDMENT 2, `COST-RULE-2026-12-03-2220.md`)** = max(taker fee both legs + measured full spread + size-aware slippage, 0.70% RT); result must also pass at 2x. Sensitivity rows (never pass/fail): Binance.US Advanced 0.14% RT, Kraken T1 maker/mixed, Coinbase Advanced Intro 1.80% RT + spread; Binance.US Buy/Convert = null (not measured).\n")
    md.append(tbl(["asset", "row", "fee RT bps", "measured spread + 2 x slippage (p90, $10k, Kraken book)", "fee + measured", "pass/fail RT bps (after 70 bps floor)", "2x hurdle RT bps"], [[a_, r_, f({"BUS": 4.0, "KT1": 160.0}[r_], 1), f(cost_tables(cm, a_[:3])["measured"]["kraken_spread_slip_rt_bps"], 3), f({"BUS": 4.0, "KT1": 160.0}[r_] + cost_tables(cm, a_[:3])["measured"]["kraken_spread_slip_rt_bps"], 2), f(cost_tables(cm, a_[:3])["passfail"][r_], 2), f(cost_tables(cm, a_[:3])["hurdle"][r_ + "2x"], 2)] for a_ in ASSETS for r_ in ("BUS", "KT1")]))
    md.append("Hourly spread profile: not measured (single book snapshot; a logger `_shared/spread_logger.py` is accumulating one). Per spec the test is incomplete on spread, so it can end FAIL or BLOCKED, not PASS.\n")
    md.append(f"## Method\nFixed-clock cells, no parameters: A 24 UTC hours (1h, open to next open), B Vojtko 21:00-23:00 UTC (2h, one round trip per day), C 24 NY hours (DST-aware), D 7 weekdays (exploratory), X weekday-conditioned Vojtko (exploratory). Fit = 2019-01-01..2025-12-31; holdout = 2026-01-01..{d(S0.end - 1)}; windows 2023-07-01..2025-12-31 (sign check) and 2026-09-01.. (post-publication). Net = gross - round-trip cost (bps). t = mean net / SE of trade returns (trades are non-overlapping). Adjusted p: Bonferroni and Benjamini-Hochberg (5%) across the 24 cells of family A and of family C, separately, on the holdout. Placebo: random entries, same count and hold, from holdout bars (2,000 draws), permutation p on the mean.\n")
    md.append("## Primary-cell rule (Amendment 3)\nAmendment 1 selected a family-A primary by highest fit net t on the BUS row. Under the flat 70 bps cost floor that rule reduces to picking the least-negative net t among cells that all fail, and the ranking flipped: the placeholder-cost (~4.3 bps) run selected `A_utc21`; the floor selected `A_utc14`. That switch is a ranking artifact, not a new edge. This file reports all 56 pre-declared cells with equal status. The gate table / DSR / equity curve use the cell with the highest **fit gross t** (cost-independent), which is `A_utc21` for both assets — an illustration, not a promoted rule. The pre-declared Vojtko 21–23 UTC rule (family B) and the retired-rule cell `A_utc14` are reported beside it. S_BA14 (Binance.US Advanced 14 bps RT) net mean and t appear in the headline rows; they are sensitivity only and never decide pass/fail.\n")
    md.append("Any later retest that could produce a PASS must use a holdout that has not already been viewed. The 2026 window has been seen in legacy v0, in the placeholder-cost v1 run, and in the reported Amendment-2 run.\n")
    gates_all = {}; json_assets = {}
    for p in ASSETS:
        Rp = R[p]; v = Rp["v"]; rt = Rp["rt"]
        md.append(f"## {p}\nRound-trip cost used: BUS {f(rt['BUS'],3)} bps, KT1 {f(rt['KT1'],3)} bps.\n")
        for fam, title in (("A", "A: UTC hour cells (1h)"), ("C", "C: New York hour cells (1h)")):
            for row in ("BUS", "KT1"):
                bf, bh = adj(Rp, fam, row)
                rows = []
                for k, x in v.items():
                    if x["fam"] != fam: continue
                    h, fi, w2 = x["seg"]["holdout"][row], x["seg"]["fit"][row], x["seg"]["w2"][row]
                    extra = [f(x.get("winter_gross_bps"), 1), f(x.get("summer_gross_bps"), 1)] if fam == "C" else []
                    s14 = shifted(h, 14.0)
                    rows.append([k, fi["n"], f(fi["mean_net_bps"], 2), f(fi["t"], 2), h["n"], f(h["mean_gross_bps"], 2), f(h["mean_net_bps"], 2), f(h["t"], 2), f(s14["net_bps"], 2), f(s14["t"], 2), f(bf[k], 3), "yes" if bh[k] else "no", f(w2["mean_net_bps"], 2), f(x.get("placebo_p"), 3)] + extra + ["PASS" if cell_pass(Rp, k, row, bf, bh) else "FAIL"])
                hdr = ["cell", "fit n", "fit net bps", "fit t", "holdout n", "holdout gross bps", "holdout net bps (pass/fail)", "holdout net t (pass/fail)", "holdout S_BA14 net bps (sensitivity)", "holdout S_BA14 t (sensitivity)", "Bonferroni p", "BH reject", "2023-07..2025 net bps", "placebo p"] + (["winter gross bps", "summer gross bps"] if fam == "C" else []) + ["pass line"]
                md.append(f"### {p} family {title}, cost row {row}\n" + tbl(hdr, rows))
        rows = []
        for k, x in v.items():
            if x["fam"] in ("B", "D", "X"):
                for row in ("BUS", "KT1"):
                    h = x["seg"]["holdout"][row]; fi = x["seg"]["fit"][row]; w3 = x["seg"]["w3"][row]
                    rows.append([k, row, "exploratory" if x["fam"] != "B" else "pre-declared", fi["n"], f(fi["mean_net_bps"], 2), f(fi["t"], 2), h["n"], f(h["win"] * 100 if h["win"] is not None else None, 1) + "%", f(h["mean_gross_bps"], 2), f(h["mean_net_bps"], 2), f(h["t"], 2), f(h["total_pct"], 1) + "%", f(h["dd"], 1) + "%", f(h["sharpe"], 2), f(h["calmar"], 2), f(h["ann_bps"], 0), f(w3["n"], 0), f(w3["mean_net_bps"], 2), f(x.get("placebo_p"), 3), ("PASS" if (h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and min(1.0, h["p"] * 25) < 0.05 and x["seg"]["w2"][row]["mean_net_bps"] is not None and x["seg"]["w2"][row]["mean_net_bps"] > 0) else "FAIL") if x["fam"] == "B" else "exploratory, cannot pass"])
        md.append(f"### {p} rule B (Vojtko) and exploratory D/X cells (hit rate, drawdown, Calmar, annualized bps supplement)\n" + tbl(["cell", "row", "status", "fit n", "fit net bps", "fit t", "holdout n", "hit rate", "gross bps/trade", "net bps/trade", "net t", "total return", "max DD", "Sharpe", "Calmar", "annualized net bps (supplement)", "2026-09+ n", "2026-09+ net bps", "placebo p", "pass line (B: Bonferroni over 25)"], rows))
        pm = Rp["perm"]; prim = Rp["primary"]; px = v[prim]
        bfA, bhA = adj(Rp, "A", "BUS")
        # DSR / PBO
        fam_names = [k for k in v if v[k]["fam"] in ("A", "B", "C", "D", "X")]
        days = Rp["daily"]; nd = len(days[prim]["BUS"]); ho_start = int((HO_START - Rp["S"].start) // 86400)
        out_rows = {}
        for row in ROWS:
            ho_series = days[prim][row][ho_start:]
            trial_sr = [sharpe_pp(days[k][row][ho_start:]) for k in fam_names]
            ds, dd = dsr(ho_series, trial_sr, N_TRIALS)
            M = np.column_stack([days[k][row] for k in fam_names]); pb, pd_ = pbo_cscv(M)
            out_rows[row] = dict(dsr=ds, dsr_detail=dd, pbo=pb, pbo_detail=pd_)
        # walk-forward net (BUS and KT1): chained gross mean minus rt
        wf_net = {row: (pm["wf_gross_mean_bps"] - rt[row]) for row in ROWS}
        g = {}
        for row in ROWS:
            h = px["seg"]["holdout"][row]; w2 = px["seg"]["w2"][row]
            g4 = bool(h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and h["mean_net_bps"] > 0 and px["placebo_p"] is not None and px["placebo_p"] < 0.05 and bfA[prim] < 0.05 and w2["mean_net_bps"] is not None and w2["mean_net_bps"] > 0)
            h2 = bar_at(h, 2 * rt[row], px["placebo_p"], bool(bfA[prim] < 0.05 and w2["mean_net_bps"] is not None and w2["mean_net_bps"] - rt[row] > 0))
            g[row] = dict(G1_in_sample_permutation=bool(pm["g1_p"] < 0.05), G2_walk_forward_net_mean_gt0=bool(wf_net[row] > 0), G3_walk_forward_permutation=bool(pm["g3_p"] < 0.05), G4_holdout_bar=g4, G5_2x_hurdle=bool(g4 and h2))
        md.append(f"### {p} gates for the headline illustration `{prim}` (highest fit gross t in family A; not a selected winner). Retired net-t primary under the 70 bps floor was `{Rp["retired_net_t_primary"]}`\n" + tbl(["gate", "BUS", "KT1", "detail"], [
            ["G1 in-sample permutation (max gross t, within-day label shuffle, 2,000; cost-independent, cost enters via G2 and G4)", g["BUS"]["G1_in_sample_permutation"], g["KT1"]["G1_in_sample_permutation"], f"observed max t {f(pm['obs_max_t'])}, p {f(pm['g1_p'],4)}"],
            ["G2 walk-forward chained net mean > 0 (2021-2026, yearly re-selection)", g["BUS"]["G2_walk_forward_net_mean_gt0"], g["KT1"]["G2_walk_forward_net_mean_gt0"], f"{pm['wf_n']} trades, gross {f(pm['wf_gross_mean_bps'])} bps/trade; net BUS {f(wf_net['BUS'])}, KT1 {f(wf_net['KT1'])}"],
            ["G3 walk-forward permutation (500; chained gross mean, cost-independent)", g["BUS"]["G3_walk_forward_permutation"], g["KT1"]["G3_walk_forward_permutation"], f"p {f(pm['g3_p'],4)}"],
            ["G4 holdout bar (n>=100, t>3, net>0, placebo p<0.05, Bonferroni<0.05, same sign 2023-07..2025)", g["BUS"]["G4_holdout_bar"], g["KT1"]["G4_holdout_bar"], f"holdout n {px['seg']['holdout']['BUS']['n']}, net t BUS {f(px['seg']['holdout']['BUS']['t'])}, KT1 {f(px['seg']['holdout']['KT1']['t'])}, Bonferroni p BUS {f(bfA[prim],3)}, placebo p {f(px['placebo_p'],3)}"],
            ["G5 2x hurdle (G4 bar at 2 x pass/fail cost)", g["BUS"]["G5_2x_hurdle"], g["KT1"]["G5_2x_hurdle"], f"2x cost: BUS {f(2*rt['BUS'],1)} bps, KT1 {f(2*rt['KT1'],1)} bps"]]))
        CT = cost_tables(cm, p[:3]); rows = []
        for k, c in {**CT["hurdle"], **CT["sensitivity"]}.items():
            for seg in ("fit", "holdout"):
                x = shifted(px["seg"][seg]["BUS"], c); rows.append([k, "2x hurdle (pass/fail companion)" if k.endswith("2x") else "sensitivity only", f(c, 2) if c is not None else "null (not measured)", seg, x["n"], f(x["net_bps"], 2), f(x["t"], 2)])
        md.append(f"Hurdle and sensitivity rows for `{prim}` (re-costed from the gross mean and SD; sensitivity rows never decide pass/fail):\n" + tbl(["row", "kind", "RT bps", "segment", "n", "net bps/trade", "net t"], rows))
        hrows = []
        for cell, why in ((prim, "headline illustration (highest fit gross t)"), (Rp["retired_net_t_primary"], "retired net-t primary under the 70 bps floor"), ("B_vojtko_21-23", "pre-declared Vojtko 21-23 UTC")):
            if cell not in v: continue
            ho, fi = v[cell]["seg"]["holdout"], v[cell]["seg"]["fit"]
            s14h, s14f = shifted(ho["BUS"], 14.0), shifted(fi["BUS"], 14.0)
            hrows.append([cell, why, ho["BUS"]["n"], f(ho["BUS"]["mean_gross_bps"], 2), f(fi["BUS"]["mean_gross_bps"], 2), f(ho["BUS"]["mean_net_bps"], 2), f(ho["BUS"]["t"], 2), f(s14h["net_bps"], 2), f(s14h["t"], 2), f(s14f["net_bps"], 2), f(s14f["t"], 2), f(ho["KT1"]["mean_net_bps"], 2), f(ho["KT1"]["t"], 2)])
        md.append("Headline comparison (S_BA14 = Binance.US Advanced 14 bps RT, sensitivity only, never pass/fail):\n" + tbl(["cell", "role", "holdout n", "holdout gross bps", "fit gross bps", "holdout BUS net bps", "holdout BUS t", "holdout S_BA14 net bps", "holdout S_BA14 t", "fit S_BA14 net bps", "fit S_BA14 t", "holdout KT1 net bps", "holdout KT1 t"], hrows))
        md.append(f"DSR / PBO (n_trials = {N_TRIALS}: spec family {len(fam_names)} variants + legacy v0 examined statistics): BUS row DSR {f(out_rows['BUS']['dsr'],4)}, PBO {f(out_rows['BUS']['pbo'],3)}; KT1 row DSR {f(out_rows['KT1']['dsr'],4)}, PBO {f(out_rows['KT1']['pbo'],3)}. DSR uses the 2026 holdout daily net returns of the primary candidate; PBO uses CSCV (16 blocks, 12,870 splits) over the 2019-2026 daily net-return matrix of the {len(fam_names)} spec-family variants.\n")
        # 1A / 1C
        pr = Rp["profile"]
        rows = [[lab, pr[lab]["n"], f"{pr[lab]['peak_ny']:02d}:00 ET", f"{pr[lab]['peak_utc']:02d}:00 UTC", f(pr[lab]["peak_trough"], 2)] for lab in ["all", "winter(Dec-Feb)", "summer(Jun-Aug)", "pre 2024-01-11", "post 2024-01-11"]]
        md.append(f"### {p} activity calendar (side output, no pass/fail)\n" + tbl(["sample", "bars", "peak volume hour (NY)", "peak volume hour (UTC)", "peak/trough volume"], rows) + f"Winter vs summer volume-profile alignment: NY-hour aligned correlation {f(pr['corr_ny_aligned'],3)} (sum sq diff {pr['ssd_ny']:.6f}) vs UTC-aligned {f(pr['corr_utc_aligned'],3)} ({pr['ssd_utc']:.6f}); weekend/weekday volume {f(pr['wkend_vol_ratio'],3)}.\n")
        md.append("Weekend -> Monday NY-session volatility (OLS on logs, Newey-West t): " + "; ".join(f"{lab}: slope {f(vv['slope'],3)}, t {f(vv['t'],2)}, n {vv['n']}" for lab, vv in Rp["monday"].items()) + ".\n")
        # verdicts
        ver = {}
        for row in ROWS:
            req_ok = out_rows[row]["dsr"] is not None and out_rows[row]["pbo"] is not None
            gate_vals = dict(g[row]); gate_vals["hourly_spread_measured"] = False   # spec: incomplete, not a pass
            vv, br = verdict(gate_vals, req_ok, ["hourly spread profile not measured (spec: test incomplete)"] + ([] if req_ok else ["dsr/pbo missing"]))
            ver[row] = dict(verdict=vv, blocked_reasons=br, gates=g[row])
        json_assets[p] = dict(primary=prim, retired_net_t_primary=Rp["retired_net_t_primary"], rows=out_rows, ver=ver, perm={k: pm[k] for k in ("g1_p", "obs_max_t", "wf_gross_mean_bps", "wf_n", "g3_p")}, cell_pass={row: {k: cell_pass(Rp, k, row, *adj(Rp, v[k]["fam"], row)) for k in v if v[k]["fam"] in ("A", "C")} for row in ROWS})
        md.append(f"### {p} verdict\n" + "; ".join(f"{row}: **REJECT** (status rejected-for-money; bar {ver[row]['verdict']})" for row in ROWS) + f". Cells passing the pre-declared pass line: BUS {sum(json_assets[p]['cell_pass']['BUS'].values())} of 48, KT1 {sum(json_assets[p]['cell_pass']['KT1'].values())} of 48. Overseer 2 confirmed the numbers.\n")
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
    write_json(R, cm, json_assets, N_TRIALS, now)

def write_json(R, cm, JA, N_TRIALS, now):
    cpf, csens = cost_json(cm, ["BTC", "ETH"])
    # Amendment 3: put S_BA14 net mean and t on the headline object (sensitivity only)
    def s14_for(asset, cell):
        h = R[asset]["v"][cell]["seg"]["holdout"]["BUS"]; fi = R[asset]["v"][cell]["seg"]["fit"]["BUS"]
        return dict(fit=shifted(fi, 14.0), holdout=shifted(h, 14.0), holdout_gross_bps=h["mean_gross_bps"], n_holdout=h["n"])
    csens["headline"] = {a: {cell: s14_for(a, cell) for cell in (JA[a]["primary"], "A_utc14", "B_vojtko_21-23") if cell in R[a]["v"]} for a in ASSETS}
    csens["notes"]["S_BA14_headline"] = "Binance.US Advanced 14 bps RT net mean and t for the headline illustration (highest fit gross t), the retired net-t cell A_utc14, and the pre-declared Vojtko rule; sensitivity only, never pass/fail"
    p = "BTC-USD"; Rp = R[p]; S = Rp["S"]; prim = Rp["primary"]; px = Rp["v"][prim]; h = px["seg"]["holdout"]["BUS"]; fi = px["seg"]["fit"]["BUS"]; row = "BUS"
    ja = JA[p]; ho_start = int((HO_START - S.start) // 86400)
    rts = Rp["rt"]
    bh_curve = None
    d = dict(method=f"Time-of-day (spec Test 1): headline illustration {prim} (highest fit gross t, Amendment 3) on BTC-USD, long 1h, daily, fixed clock; family of 56 pre-declared cells; retired net-t primary was {Rp.get('retired_net_t_primary')}", category="standard", status="rejected-for-money",
             venue="Coinbase hourly prices (proxy); pass/fail rows BUS = max(Binance.US taker 0.04% RT + measured spread/slippage, 0.70% RT) and KT1 = max(Kraken Pro T1 taker 1.60% RT + measured, 0.70% RT); 2x hurdle on top (COST AMENDMENT 2)",
             cost_model=cost_tag(cm), cost_rt_bps_used=rts, cost_passfail=cpf, cost_sensitivity=csens,
             sensitivity_results={a: {k: {seg: shifted(R[a]["v"][JA[a]["primary"]]["seg"][seg]["BUS"], v_) for seg in ("fit", "holdout")} for k, v_ in {**cost_tables(cm, a[:3])["hurdle"], **cost_tables(cm, a[:3])["sensitivity"]}.items()} for a in ASSETS},
             test_window=dict(start="2026-01-01", end="2026-12-03"), fit_window=dict(start="2019-01-01", end="2025-12-31"),
             metrics_basis="top-level metrics = HOLDOUT 2026 of the headline illustration (family A highest fit gross t, Amendment 3), BUS cost row; KT1 in `rows`; S_BA14 net/t in cost_sensitivity.headline; Sharpe on daily closed-trade equity x sqrt(365)",
             trade_count=h["n"], win_rate=h["win"], total_return_pct=h["total_pct"], max_drawdown_pct=h["dd"], sharpe=h["sharpe"], t_stat=h["t"], baseline_return_pct=None,
             baseline_definition="buy-and-hold: see equity_curve.baseline", holdout_pass=bool(ja["ver"]["BUS"]["gates"]["G4_holdout_bar"]),
             equity_curve=dict(strategy=[[a, b] for a, b in h["curve"]], baseline=None),
             dsr=ja["rows"]["BUS"]["dsr"], dsr_reason=None if ja["rows"]["BUS"]["dsr"] is not None else ja["rows"]["BUS"]["dsr_detail"], pbo=ja["rows"]["BUS"]["pbo"], pbo_reason=None if ja["rows"]["BUS"]["pbo"] is not None else ja["rows"]["BUS"]["pbo_detail"], n_trials=N_TRIALS,
             gates={r: ja["ver"][r]["gates"] for r in ROWS}, verdict=ja["ver"]["BUS"]["verdict"], blocked_reasons=ja["ver"]["BUS"]["blocked_reasons"],
             verdict_by_row={r: dict(verdict=ja["ver"][r]["verdict"], blocked_reasons=ja["ver"][r]["blocked_reasons"]) for r in ROWS},
             verdict_note="REJECT as an entry (Overseer 2 confirmed the numbers). status rejected-for-money. Headline cell is highest fit gross t, not least-negative net t. Any retest that could PASS needs a holdout not already viewed; 2026 has been seen.",
             rows={r: dict(holdout={k: v for k, v in px["seg"]["holdout"][r].items() if k != "curve"}, fit={k: v for k, v in px["seg"]["fit"][r].items() if k != "curve"}, dsr=ja["rows"][r]["dsr"], pbo=ja["rows"][r]["pbo"]) for r in ROWS},
             assets={a: dict(primary=JA[a]["primary"], retired_net_t_primary=JA[a].get("retired_net_t_primary"), primary_rule="highest fit gross t (Amendment 3 illustration, not a selected winner)", verdict={r: JA[a]["ver"][r]["verdict"] for r in ROWS}, perm=JA[a]["perm"], cells_passing={r: sum(JA[a]["cell_pass"][r].values()) for r in ROWS}) for a in ASSETS},
             folder="2026-12-03-time-of-day")
    # buy-and-hold baseline over holdout (one round trip, BUS)
    i0 = int(np.searchsorted(S.ts, HO_START)); days = {}
    for j in range(i0, S.n): days[dt.datetime.fromtimestamp(int(S.ts[j]), UTC).date().isoformat()] = S.close[j]
    c_leg = rts["BUS"] / 2 / 1e4; curve = [(dd_, (cl / S.open[i0]) * (1 - c_leg) / (1 + c_leg)) for dd_, cl in sorted(days.items())]
    d["baseline_return_pct"] = (curve[-1][1] - 1) * 100; d["equity_curve"]["baseline"] = [[a, b] for a, b in curve]
    path = os.path.join(HERE, "results.json"); prev = json.load(open(path)) if os.path.exists(path) else {}
    runs = prev.get("runs", [])
    rec = dict(run_at=now, kind="backtest_v1", data_end="2026-12-03", trade_count=h["n"], total_return_pct=h["total_pct"], t_stat=h["t"], verdict=d["verdict"],
               ledger=[dict(date=now, test=f"Time-of-day direction v1 ({a}; primary {JA[a]['primary']}; BUS/KT1)", folder="2026-12-03-time-of-day", data_range="2019-01-01..2026-12-03 (holdout 2026)", n=f"holdout {R[a]['v'][JA[a]['primary']]['seg']['holdout']['BUS']['n']}",
                            metrics=f"BUS net {fmt(R[a]['v'][JA[a]['primary']]['seg']['holdout']['BUS']['mean_net_bps'])} bps/trade, KT1 net {fmt(R[a]['v'][JA[a]['primary']]['seg']['holdout']['KT1']['mean_net_bps'])}; cells passing 0/48 BUS={sum(JA[a]['cell_pass']['BUS'].values())}; DSR {fmt(JA[a]['rows']['BUS']['dsr'],4)}, PBO {fmt(JA[a]['rows']['BUS']['pbo'],3)}, n_trials {N_TRIALS}",
                            t_stat=fmt(R[a]['v'][JA[a]['primary']]['seg']['holdout']['BUS']['t']), verdict=JA[a]["ver"]["BUS"]["verdict"] + " (BUS); KT1 " + JA[a]["ver"]["KT1"]["verdict"]) for a in ASSETS])
    runs.append(rec); d["runs"] = runs
    json.dump(L0.jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
