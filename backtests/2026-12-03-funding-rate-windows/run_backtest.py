#!/usr/bin/env python3
"""v1 funding-extreme test: spec Test 3 (locked rule) + RohOnChain (a).  One command: python3 run_backtest.py  (cached data/, cost_model.json; ~3-6 min)
Design = test_plan.md + test_plan-amendment-20261203-2215.md (hash-logged). Legacy v0 = run_legacy_v0.py (results_v0_legacy.*)."""
import os, json, math, datetime as dt
import numpy as np, pandas as pd
from numpy.lib.stride_tricks import sliding_window_view
from bt_common import *
from bt_stats import *
import run_legacy_v0 as L0

HERE = os.path.dirname(os.path.abspath(__file__)); UTC = dt.timezone.utc
ROWS = {"BUS": "binance_us", "KT1": "kraken_t1"}; ASSETS = ["BTC", "ETH"]; LAG = 2
DATASETS = {"hyperliquid": "B Hyperliquid funding (2023-05..2026-12)", "kraken": "A Kraken Futures funding (latest ~365 days)"}
def T(y, m, d): return int(dt.datetime(y, m, d, tzinfo=UTC).timestamp())
FIT_END = T(2026, 1, 1); W3 = T(2026, 9, 1)
N_TRIALS = 128; rng = np.random.default_rng(SEED)

class DS1(L0.DS):
    def _pct(self, L):   # STRICT: current rate vs the preceding L days of rates (current excluded)
        W = 24 * L; out = np.full(self.n, np.nan); fr = self.fr
        if self.n <= W: return out
        V = sliding_window_view(fr, W)[:-1]   # row k = fr[k:k+W], current = fr[k+W]
        cur_all = fr[W:]
        for a in range(0, V.shape[0], 1500):
            blk = V[a:a + 1500]; cur = cur_all[a:a + 1500][:, None]; valid = ~np.isnan(blk); nv = valid.sum(1)
            less = np.nansum(np.where(valid, blk < cur, 0), axis=1); eq = np.nansum(np.where(valid, blk == cur, 0), axis=1)
            pc = (less + 0.5 * eq) / np.maximum(nv, 1); ok = (nv >= 0.5 * W) & ~np.isnan(cur[:, 0])
            idx = np.arange(a, a + len(blk)) + W; out[idx[ok]] = pc[ok]
        return out
    def build_splits(self):
        """direction splits using only information known at the funding stamp (spec revision): S1 = BTC prior completed UTC day sign, S2 = BTC return 00:00 UTC -> open of the stamp's hour bar"""
        b = pd.read_csv(os.path.join(L0.D, "coinbase_BTC-USD_1h.csv")); assert (b.ts.values.astype(np.int64) == self.ts).all(); bo = b.open.values.astype(float)
        hod = (self.ts // 3600) % 24; i = np.arange(self.n); d0 = i - hod; s1 = np.full(self.n, np.nan); s2 = np.full(self.n, np.nan)
        ok = d0 - 24 >= 0; s1[ok] = bo[d0[ok]] / bo[d0[ok] - 24] - 1; ok2 = hod > 0; s2[ok2] = bo[i[ok2]] / bo[d0[ok2]] - 1; self.sc = {"s1": s1, "s2": s2}
    def idx_of(self, ts): return int((ts - self.ts[0]) // 3600)

def sig_idx(ds, pct, side, q):
    qq = q / 100; return np.where(((pct <= qq) if side == "long" else (pct >= 1 - qq)) & ~np.isnan(pct))[0]

def gen(ds, pct, side, q, hold, lo_i, hi_i, cond="none"):
    out = []; free = lo_i
    for i in sig_idx(ds, pct, side, q):
        e, x = i + LAG, i + LAG + hold
        if e < max(lo_i, free) or x > hi_i or x >= ds.n: continue
        if cond != "none":
            v = ds.sc["s1" if cond.startswith("s1") else "s2"][i]
            if np.isnan(v) or not ((cond.endswith("up") and v > 0) or (cond.endswith("down") and v < 0)): continue
        g = ds.open[x] / ds.open[e] - 1
        out.append((e, x, g if side == "long" else -g + float(np.nansum(ds.fr[e:x])))); free = x
    return out

def stats(ds, tr, rt, lo_i, hi_i, with_curve=True):
    n = len(tr)
    if n == 0: return dict(n=0, mean_net_bps=None, mean_gross_bps=None, t=None, win=None, total_pct=0.0, dd=0.0, sharpe=None, ci=(None, None))
    g = np.array([t[2] for t in tr]); net = g - rt / 1e4
    te = [ds.when(t[1]) for t in tr]
    sm = summarize(te, net, ds.when(lo_i), ds.when(min(hi_i, ds.n) - 1), "")
    lo, hi = week_boot_ci(te, net, B=1000)
    d = dict(n=n, sd_bps=float(net.std(ddof=1) * 1e4) if n > 1 else None, mean_net_bps=float(net.mean() * 1e4), mean_gross_bps=float(g.mean() * 1e4), t=tstat(net), win=sm["win_rate"], total_pct=sm["total_return_pct"], dd=sm["max_dd_pct"], sharpe=sm["sharpe"], ci=(lo * 1e4 if lo is not None else None, hi * 1e4 if hi is not None else None))
    if with_curve: d["curve"] = sm["curve"]
    return d

def placebo(ds, side, hold, lo_i, hi_i, g_mean, n):
    ent = np.arange(max(lo_i - LAG, 0), min(hi_i - LAG - hold, ds.n - LAG - hold - 1) + 1)
    if len(ent) == 0 or n == 0: return None
    e, x = ent + LAG, ent + LAG + hold; g = ds.open[x] / ds.open[e] - 1
    if side == "short":
        cs = np.concatenate([[0], np.cumsum(np.nan_to_num(ds.fr))]); g = -g + (cs[x] - cs[e])
    sims = rng.choice(g[~np.isnan(g)], size=(2000, n), replace=True).mean(1); return perm_p(g_mean, sims)

def daily_series(ds, tr, rt, nd):
    di = [(ds.ts[t[1]] - ds.ts[0]) // 86400 for t in tr]; return day_sum_series(di, [t[2] - rt / 1e4 for t in tr], nd)

def shift_pct(pct, s): return np.roll(pct, s)

def analyse(name, a, cm):
    ds = DS1(name, a); ds.build_splits(); rts = {r: rt_bps(cm, k, a) for r, k in ROWS.items()}; res = dict(ds=ds, rt=rts)
    nd = ds.n // 24 + 2; first_t = ds.when(ds.first)
    fit_hi = ds.idx_of(FIT_END); ho_lo = fit_hi; w3_lo = ds.idx_of(W3)
    P180, P90 = ds.pct[180], ds.pct[90] if 90 in ds.pct else None
    # ---------- Test 3 locked: L=180, q=10, long, non-overlapping blocks
    t3 = {}
    for hold in (1, 4, 8, 24):
        allt = gen(ds, P180, "long", 10, hold, ds.first, ds.n)
        seg = {"fit": [t for t in allt if t[1] <= fit_hi], "holdout": [t for t in allt if t[0] >= ho_lo], "w3": [t for t in allt if t[0] >= w3_lo]}
        t3[hold] = dict(all=allt, seg={k: {r: stats(ds, v, rts[r], ds.first if k == "fit" else ho_lo if k == "holdout" else w3_lo, fit_hi if k == "fit" else ds.n) for r in ROWS} for k, v in seg.items()}, segraw=seg)
    # placebo for 24h holdout
    h24 = t3[24]["segraw"]["holdout"]; t3[24]["placebo_p"] = placebo(ds, "long", 24, ho_lo, ds.n, float(np.mean([t[2] for t in h24])) if h24 else 0, len(h24))
    # exploratory prior-24h-return split
    expl = {}
    if len(t3[24]["segraw"]["holdout"]) >= 100:
        for cond in ("s1up", "s1down", "s2up", "s2down"):
            allt = gen(ds, P180, "long", 10, 24, ds.first, ds.n, cond); ho = [t for t in allt if t[0] >= ho_lo]; fi = [t for t in allt if t[1] <= fit_hi]
            expl[cond] = {r: dict(fit=stats(ds, fi, rts[r], ds.first, fit_hi, False), holdout=stats(ds, ho, rts[r], ho_lo, ds.n, False)) for r in ROWS}
    # overlapping robustness (all extreme hours, NW t)
    ov = {}
    idx = sig_idx(ds, P180, "long", 10); allh = np.arange(max(0, ds.first), ds.n - LAG - 24 - 1); allh = allh[~np.isnan(P180[allh])]
    y = ds.open[allh + LAG + 24] / ds.open[allh + LAG] - 1; ind = np.isin(allh, idx).astype(float)
    for seg, m in (("fit", allh + LAG + 24 <= fit_hi), ("holdout", allh + LAG >= ho_lo)):
        if m.sum() > 200 and ind[m].sum() >= 10:
            b, t = L0.nw_slope(y[m], ind[m]); ov[seg] = dict(hours=int(m.sum()), extreme=int(ind[m].sum()), excess_bps=b * 1e4, t=t)
        else: ov[seg] = None
    # ---------- permutation G1/G3 for T3 (signal-shift null; fixed rule): fit sample and whole post-warmup sample
    def blocks_mean(pct, lo, hi):
        tr = gen(ds, pct, "long", 10, 24, lo, hi); return float(np.mean([t[2] for t in tr])) if len(tr) >= 5 else np.nan
    shifts = rng.integers(24 * 30, ds.n - 24 * 30, size=300)
    obs_fit = blocks_mean(P180, ds.first, fit_hi) if fit_hi > ds.first + 500 else np.nan
    obs_all = blocks_mean(P180, ds.first, ds.n)
    g1 = g3 = None
    if not np.isnan(obs_fit):
        sims = np.array([blocks_mean(shift_pct(P180, s), ds.first, fit_hi) for s in shifts]); sims = sims[~np.isnan(sims)]; g1 = float((1 + (sims >= obs_fit).sum()) / (1 + len(sims)))
    sims = np.array([blocks_mean(shift_pct(P180, s), ds.first, ds.n) for s in shifts]); sims = sims[~np.isnan(sims)]; g3 = float((1 + (sims >= obs_all).sum()) / (1 + len(sims))) if len(sims) and not np.isnan(obs_all) else None
    res["t3"] = t3; res["expl"] = expl; res["ov"] = ov; res["g1_p"] = g1; res["g3_p"] = g3
    res["t3_all_net_mean_bps"] = {r: (obs_all * 1e4 - rts[r]) if not np.isnan(obs_all) else None for r in ROWS}
    # ---------- RohOnChain (a): L=90, q in {10,5,1}; tune on first 70%; test once on last 30%; both sides
    ro = {}
    sp = ds.split_i
    for side in ("long", "short"):
        tab = {}
        for q in (10, 5, 1):
            tr = gen(ds, P90, side, q, 24, ds.first, sp); net = np.array([t[2] for t in tr]) - rts["BUS"] / 1e4
            tab[q] = dict(n=len(tr), mean=float(net.mean() * 1e4) if len(tr) else None, t=tstat(net) if len(tr) > 2 else None)
        ok = {q: v for q, v in tab.items() if v["n"] >= 10 and v["t"] is not None}
        if not ok: ro[side] = dict(tab=tab, q=None); continue
        q = max(ok, key=lambda k: ok[k]["t"]); hold = gen(ds, P90, side, q, 24, sp, ds.n); fit = gen(ds, P90, side, q, 24, ds.first, sp)
        gm = float(np.mean([t[2] for t in hold])) if hold else 0.0
        ro[side] = dict(tab=tab, q=q, fit={r: stats(ds, fit, rts[r], ds.first, sp, False) for r in ROWS}, holdout={r: stats(ds, hold, rts[r], sp, ds.n) for r in ROWS}, placebo_p=placebo(ds, side, 24, sp, ds.n, gm, len(hold)),
                        daily=daily_series(ds, gen(ds, P90, side, q, 24, ds.first, ds.n), rts["BUS"], nd))
        # G1 selection-aware permutation on first 70%: re-run selection on shifted signal
        best_obs = ok[q]["t"]; sims = []
        for s in shifts[:150]:
            ps = shift_pct(P90, s); tt = []
            for qq in (10, 5, 1):
                tr = gen(ds, ps, side, qq, 24, ds.first, sp)
                if len(tr) >= 10:
                    net = np.array([t[2] for t in tr]) - rts["BUS"] / 1e4; tt.append(tstat(net))
            if tt: sims.append(max(tt))
        ro[side]["g1_p"] = float((1 + (np.array(sims) >= best_obs).sum()) / (1 + len(sims))) if sims else None
    res["ro"] = ro
    # ---------- DSR / PBO series: variants = legacy grid (24) + T3 (1) + RohOnChain (6)
    variants = {}
    for L in (30, 90, 180):
        for q in (5, 10):
            for cond in ("none", "s1up", "s1down", "s2up", "s2down"):
                variants[f"leg_long_L{L}_q{q}_{cond}"] = gen(ds, ds.pct[L], "long", q, 24, ds.first, ds.n, cond)
            variants[f"leg_short_L{L}_q{q}"] = gen(ds, ds.pct[L], "short", q, 24, ds.first, ds.n)
    variants["t3_L180_q10_long"] = t3[24]["all"]
    for q in (10, 5, 1):
        for side in ("long", "short"): variants[f"ro_L90_q{q}_{side}"] = gen(ds, P90, side, q, 24, ds.first, ds.n)
    res["daily"] = {r: {k: daily_series(ds, v, rts[r], nd) for k, v in variants.items()} for r in ROWS}
    res["nd"] = nd; res["ho_day"] = int((ds.ts[ho_lo] - ds.ts[0]) // 86400) if ho_lo < ds.n else nd
    return res

def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join("---" for _ in h) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s
f = lambda x, d=2: fmt(x, d)

def main():
    cm = load_cost_model(); now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    R = {(n, a): analyse(n, a, cm) for n in DATASETS for a in ASSETS}
    md = ["# Results (v1): extreme funding -> next-24h spot return (spec Test 3) + RohOnChain (a) funding fade\n",
          f"Run {now}. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` (hashes in `../PREREG-LOG.md`). Legacy v0 = `results_v0_legacy.md`. **Research only (cannot enter paper trading without a new Overseer review). Verdict = result against the bar, pending Overseer review (never self-approved).**\n",
          "## Hypothesis and source\nAfter extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Test 3), and a 24h fade after extreme funding works (RohOnChain (a), batch 05). Source note `raw/research/2026-12-03-timing-funding-rate-windows.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md`.\n"]
    d0 = R[("hyperliquid", "BTC")]["ds"]; k0 = R[("kraken", "BTC")]["ds"]
    md.append(f"## Data, venue, costs\n- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` ({k0.nvalid} hourly rows from {k0.when(k0.first):%Y-%m-%d %H:%M} UTC; endpoint serves ~365 days only). Funding B: Hyperliquid `POST https://api.hyperliquid.xyz/info {{\"type\":\"fundingHistory\",\"coin\":\"BTC\"|\"ETH\"}}` ({d0.nvalid} hourly rows from {d0.when(d0.first):%Y-%m-%d}). Spot: Coinbase Exchange `GET /products/{{BTC-USD,ETH-USD}}/candles?granularity=3600`, 2023-05-01..2026-12-03. Deviation: spec prefers Binance USD-M funding / Binance.US spot; no Binance data used.\n- **venue**: Coinbase spot prices (proxy), funding from Kraken Futures / Hyperliquid; pass/fail cost rows (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage ($10k, live Kraken book), 0.70% RT) and KT1 = max(Kraken Pro T1 taker 1.60% RT + the same measurement, 0.70% RT); the result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) are reported separately and never decide pass/fail. **cost_model** measured {cm['measured_at']}; Coinbase Advanced Intro 0.50%/0.90% verified 2026-12-03 (see references/snapshots/); Buy/Convert remains not measured. Shorts: same round-trip cost plus actual hourly funding received; no borrow.\n")
    md.append(tbl(["asset", "row", "pass/fail RT bps = max(fee + measured spread + 2 x slippage, 70)"], [[a, r, f(rt_bps(cm, k, a), 3)] for a in ASSETS for r, k in ROWS.items()]))
    md.append("Method: percentile = mid-rank of the funding rate at T within the preceding L days of rates (strictly prior). Entry open of the bar T+2h, exit after the hold at that bar's open; non-overlapping blocks (first event kept). Net = gross - round-trip cost (+ funding for shorts). t = mean net / SE; CI = week-block bootstrap (1,000). Placebo = random entries from segment hours (2,000 draws). Fit = through 2025-12-31, holdout = 2026-01-01.., also 2026-09-01...\n")
    allout = {}
    for name, title in DATASETS.items():
        md.append(f"## Dataset {title}\n")
        for a in ASSETS:
            r = R[(name, a)]; ds = r["ds"]; rts = r["rt"]
            md.append(f"### {a}\nSplit for RohOnChain (a): first 70% of the funding span = {ds.when(ds.first):%Y-%m-%d} to {ds.when(ds.split_i):%Y-%m-%d}; last 30% afterwards.\n")
            rows = []
            for hold in (1, 4, 8, 24):
                for row in ("BUS", "KT1"):
                    for seg in ("fit", "holdout", "w3"):
                        s = r["t3"][hold]["seg"][seg][row]
                        rows.append([f"{hold}h" + (" (primary)" if hold == 24 else " (supplement)"), row, {"fit": "fit (signals from first 180d warm-up end through 2025-12-31; none for Kraken)", "holdout": "holdout 2026", "w3": "2026-09+"}[seg], s["n"], f(s["mean_gross_bps"], 1), f(s["mean_net_bps"], 1), f(s["t"], 2), f"{f(s['ci'][0],1)} to {f(s['ci'][1],1)}", f(s["win"] * 100 if s["win"] is not None else None, 1) + "%", f(s["total_pct"], 2) + "%", f(s["dd"], 2) + "%", f(s["sharpe"], 2)])
            md.append("#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks\n" + tbl(["horizon", "row", "segment", "n", "gross bps", "net bps", "net t", "week-block 95% CI (net bps)", "win", "total return", "max DD", "Sharpe"], rows))
            md.append(f"24h holdout placebo p (random entries): {f(r['t3'][24].get('placebo_p'),3)}. Overlapping-hours robustness (excess bps vs other hours, NW t): fit {('%s bps, t %s, %d extreme hours' % (f(r['ov']['fit']['excess_bps'],1), f(r['ov']['fit']['t'],2), r['ov']['fit']['extreme'])) if r['ov']['fit'] else 'not measured'}; holdout {('%s bps, t %s, %d extreme hours' % (f(r['ov']['holdout']['excess_bps'],1), f(r['ov']['holdout']['t'],2), r['ov']['holdout']['extreme'])) if r['ov']['holdout'] else 'not measured'}.\n")
            rows = [[c, row, v["fit"]["n"], f(v["fit"]["mean_net_bps"], 1), f(v["fit"]["t"], 2), v["holdout"]["n"], f(v["holdout"]["mean_net_bps"], 1), f(v["holdout"]["t"], 2)] for c, d_ in r["expl"].items() for row, v in d_.items()]
            md.append("Exploratory only, direction splits known at the stamp (S1 = BTC prior completed UTC day sign; S2 = BTC return 00:00 UTC to the event hour; no F7 same-day label; no pass line)" + ("" if r["expl"] else " NOT RUN: holdout n < 100 (spec: report and stop)") + ":\n" + tbl(["split", "row", "fit n", "fit net bps", "fit t", "holdout n", "holdout net bps", "holdout t"], rows))
            for side in ("long", "short"):
                x = r["ro"][side]
                md.append(f"#### RohOnChain (a) {side} (L=90d; tail chosen on first 70%)\nTuning table (BUS net on first 70%): " + "; ".join(f"q={q}%: n={v['n']}, mean {f(v['mean'],1)} bps, t {f(v['t'],2)}" for q, v in x["tab"].items()) + ".\n")
                if x["q"] is None: md.append("No tail reached 10 trades in the first 70%: not evaluated (not measured).\n"); continue
                rows = []
                for row in ("BUS", "KT1"):
                    for seg in ("fit", "holdout"):
                        s = x[seg][row]; rows.append([f"q={x['q']}%", row, seg, s["n"], f(s["mean_gross_bps"], 1), f(s["mean_net_bps"], 1), f(s["t"], 2), f"{f(s['ci'][0],1)} to {f(s['ci'][1],1)}", f(s["total_pct"], 2) + "%", f(s["dd"], 2) + "%"])
                md.append(tbl(["tail", "row", "segment", "n", "gross bps", "net bps", "net t", "CI (net bps)", "total return", "max DD"], rows) + f"Holdout placebo p {f(x['placebo_p'],3)}; selection-aware in-sample permutation p {f(x.get('g1_p'),3)}.\n")
    # ---- gates, DSR, PBO, verdicts
    md.append("## Gates, DSR, PBO and verdicts\n")
    verdicts = {}; rows = []
    for (name, a), r in R.items():
        ds = r["ds"]; rts = r["rt"]
        for row in ROWS:
            h = r["t3"][24]["seg"]["holdout"][row]; fi = r["t3"][24]["seg"]["fit"][row]
            pb_p = r["t3"][24].get("placebo_p")
            same_sign = (fi["mean_net_bps"] is not None and h["mean_net_bps"] is not None and (fi["mean_net_bps"] > 0) == (h["mean_net_bps"] > 0)) if fi["n"] else None
            g = dict(G1_in_sample_permutation=None if r["g1_p"] is None else bool(r["g1_p"] < 0.05), G2_walk_forward_net_mean_gt0=None if r["t3_all_net_mean_bps"][row] is None else bool(r["t3_all_net_mean_bps"][row] > 0),
                     G3_walk_forward_permutation=None if r["g3_p"] is None else bool(r["g3_p"] < 0.05),
                     G4_holdout_bar=bool(h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and h["mean_net_bps"] is not None and h["mean_net_bps"] > 0 and pb_p is not None and pb_p < 0.05 and same_sign is not False))
            g["G5_2x_hurdle"] = bool(g["G4_holdout_bar"] and bar_at(h, 2 * rts[row], pb_p, same_sign is not False))
            ho_day = r["ho_day"]; names = list(r["daily"][row])
            ser = r["daily"][row]["t3_L180_q10_long"][ho_day:]
            ds_, dd = dsr(ser, [sharpe_pp(r["daily"][row][k][ho_day:]) for k in names], N_TRIALS)
            pb, pbd = pbo_cscv(np.column_stack([r["daily"][row][k] for k in names]))
            reasons = []
            if g["G1_in_sample_permutation"] is None: reasons.append("G1 not computable: no fit-period signals (or fewer than 5 non-overlapping blocks)")
            if ds_ is None: reasons.append(f"DSR not computable: {dd}")
            if pb is None: reasons.append(f"PBO not computable: {pbd}")
            vv, br = verdict({k: v for k, v in g.items()}, True, reasons)
            if vv == "BLOCKED" and not reasons: br = ["a gate was not computable"]
            verdicts[(name, a, row)] = dict(verdict=vv, blocked_reasons=br, gates=g, dsr=ds_, dsr_detail=dd if ds_ is not None else None, dsr_reason=None if ds_ is not None else dd, pbo=pb, pbo_reason=None if pb is not None else pbd)
            rows.append([name, a, row, h["n"], f(h["mean_net_bps"], 1), f(h["t"], 2), f(pb_p, 3), g["G1_in_sample_permutation"], g["G2_walk_forward_net_mean_gt0"], g["G3_walk_forward_permutation"], g["G4_holdout_bar"], g["G5_2x_hurdle"], f(ds_, 4), f(pb, 3), f"**{vv}**"])
    md.append("Test 3 locked rule, 24h, per dataset / asset / cost row (G1 = signal-shift permutation on the fit period [no selection in the locked rule], G2 = net mean over the whole out-of-sample post-warm-up sample > 0, G3 = signal-shift permutation on the whole post-warm-up sample, G4 = holdout bar; n_trials = 128):\n" + tbl(["dataset", "asset", "row", "holdout n", "net bps", "net t", "placebo p", "G1", "G2", "G3", "G4", "G5 (2x)", "DSR", "PBO", "verdict"], rows))
    CTt = {a: cost_tables(cm, a) for a in ASSETS}; srows = []
    for (name, a), r_ in R.items():
        for k, c in {**CTt[a]["hurdle"], **CTt[a]["sensitivity"]}.items():
            for seg in ("fit", "holdout"):
                x = shifted(r_["t3"][24]["seg"][seg]["BUS"], c); srows.append([name, a, k, "2x hurdle" if k.endswith("2x") else "sensitivity only", f(c, 2) if c is not None else "null (not measured)", seg, x["n"], f(x["net_bps"], 1), f(x["t"], 2)])
    md.append("Hurdle (2 x pass/fail cost) and sensitivity rows, Test 3 locked rule 24h (re-costed from gross mean and SD):\n" + tbl(["dataset", "asset", "row", "kind", "RT bps", "segment", "n", "net bps", "net t"], srows))
    ro_rows = []
    for (name, a), r in R.items():
        for side in ("long", "short"):
            x = r["ro"][side]
            if x["q"] is None: ro_rows.append([name, a, side, "-", "not evaluated", "", "", "", ""]); continue
            for row in ROWS:
                h = x["holdout"][row]; bar = bool(h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and h["mean_net_bps"] is not None and h["mean_net_bps"] > 0 and x["placebo_p"] is not None and x["placebo_p"] < 0.05)
                ro_rows.append([name, a, side, f"q={x['q']}%", row, h["n"], f(h["mean_net_bps"], 1), f(h["t"], 2), f(x["placebo_p"], 3), ("PASS" if bar and bar_at(h, 2 * R[(name, a)]["rt"][row], x["placebo_p"]) else "FAIL")])
    md.append("RohOnChain (a) bar (holdout net mean > 0, t > 3, n >= 100, placebo p < 0.05; Holm across 4 tests recorded in results.json):\n" + tbl(["dataset", "asset", "side", "tail", "row", "holdout n", "net bps", "net t", "placebo p", "bar incl. 2x hurdle"], ro_rows))
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
    write_json(R, verdicts, cm, now)

def write_json(R, V, cm, now):
    key = ("hyperliquid", "BTC"); r = R[key]; ds = r["ds"]; h = r["t3"][24]["seg"]["holdout"]["BUS"]; v = V[key + ("BUS",)]
    i0 = ds.idx_of(FIT_END); days = {}
    for j in range(i0, ds.n): days[ds.when(j).date().isoformat()] = ds.close[j]
    c_leg = r["rt"]["BUS"] / 2 / 1e4; curve = [(dd_, (cl / ds.open[i0]) * (1 - c_leg) / (1 + c_leg)) for dd_, cl in sorted(days.items())]
    p_ro = {}
    for (name, a), rr in R.items():
        for side in ("long", "short"):
            x = rr["ro"][side]
            if x["q"] is not None: p_ro[f"{name}|{a}|{side}"] = dict(q=x["q"], holdout_BUS={k: v_ for k, v_ in x["holdout"]["BUS"].items() if k not in ("curve", "ci")}, placebo_p=x["placebo_p"], g1_p=x.get("g1_p"))
    cpf, csens = cost_json(cm, ASSETS)
    d = dict(method="Funding extreme (spec Test 3 locked rule): long BTC-USD spot 24h after bottom-decile Hyperliquid BTC funding (180d strictly-prior mid-rank), non-overlapping blocks; plus RohOnChain (a) fade", category="standard", status="backtested",
             venue="Coinbase spot prices (proxy); funding Hyperliquid (headline) and Kraken Futures; fee rows BUS = Binance.US taker 0.04% RT, KT1 = Kraken Pro T1 taker 1.60% RT", cost_model=cost_tag(cm), cost_rt_bps_used=r["rt"], cost_passfail=cpf, cost_sensitivity=csens,
             sensitivity_results={f"{n}|{a}": {k: {seg: shifted(R[(n, a)]["t3"][24]["seg"][seg]["BUS"], c) for seg in ("fit", "holdout")} for k, c in {**cost_tables(cm, a)["hurdle"], **cost_tables(cm, a)["sensitivity"]}.items()} for (n, a) in R},
             test_window=dict(start="2026-01-01", end="2026-12-03"), fit_window=dict(start=ds.when(ds.first).strftime("%Y-%m-%d"), end="2025-12-31"),
             metrics_basis="top-level metrics = 2026 holdout of the Test 3 locked rule (24h long after extreme-negative funding), Hyperliquid BTC, BUS cost row; Kraken, ETH and KT1 in `datasets`",
             trade_count=h["n"], win_rate=h["win"], total_return_pct=h["total_pct"], max_drawdown_pct=h["dd"], sharpe=h["sharpe"], t_stat=h["t"], baseline_return_pct=(curve[-1][1] - 1) * 100, baseline_definition="buy-and-hold BTC-USD spot over 2026-01-01..2026-12-03, one BUS round trip",
             holdout_pass=bool(v["gates"]["G4_holdout_bar"]), equity_curve=dict(strategy=[[a, b] for a, b in h.get("curve", [])], baseline=[[a, b] for a, b in curve]),
             dsr=v["dsr"], dsr_reason=v["dsr_reason"], pbo=v["pbo"], pbo_reason=v["pbo_reason"], n_trials=N_TRIALS, gates=v["gates"], verdict=v["verdict"], blocked_reasons=v["blocked_reasons"], verdict_note="result against the bar, pending Overseer review; never self-approved; research only",
             datasets={f"{n}|{a}|{row}": dict(verdict=vv["verdict"], blocked_reasons=vv["blocked_reasons"], gates=vv["gates"], dsr=vv["dsr"], pbo=vv["pbo"], holdout={k: x for k, x in R[(n, a)]["t3"][24]["seg"]["holdout"][row].items() if k not in ("curve", "ci")}, fit={k: x for k, x in R[(n, a)]["t3"][24]["seg"]["fit"][row].items() if k not in ("curve", "ci")}) for (n, a, row), vv in V.items()},
             rohonchain_a=p_ro, folder="2026-12-03-funding-rate-windows")
    path = os.path.join(HERE, "results.json"); prev = json.load(open(path)) if os.path.exists(path) else {}
    runs = prev.get("runs", [])
    led = []
    for (n, a, row), vv in V.items():
        if row != "BUS": continue
        hh = R[(n, a)]["t3"][24]["seg"]["holdout"]["BUS"]; hk = R[(n, a)]["t3"][24]["seg"]["holdout"]["KT1"]
        led.append(dict(date=now, test=f"Funding extreme 24h long, locked rule v1 ({n} {a}; BUS/KT1)", folder="2026-12-03-funding-rate-windows", data_range=f"{R[(n,a)]['ds'].when(R[(n,a)]['ds'].first):%Y-%m-%d}..2026-12-03 (holdout 2026)", n=f"holdout {hh['n']}",
                        metrics=f"BUS net {fmt(hh['mean_net_bps'],1)} bps/trade, KT1 net {fmt(hk['mean_net_bps'],1)}; DSR {fmt(vv['dsr'],4)}, PBO {fmt(vv['pbo'],3)}, n_trials {N_TRIALS}", t_stat=fmt(hh["t"]), verdict=f"{vv['verdict']} (BUS); KT1 {V[(n,a,'KT1')]['verdict']}"))
    runs.append(dict(run_at=now, kind="backtest_v1", data_end="2026-12-03", trade_count=h["n"], t_stat=h["t"], verdict=v["verdict"], ledger=led)); d["runs"] = runs
    json.dump(L0.jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
