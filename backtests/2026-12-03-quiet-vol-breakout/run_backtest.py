#!/usr/bin/env python3
"""Quiet-volatility 4h breakout (RohOnChain c).  One command: python3 run_backtest.py   (needs data/ hourly CSVs from fetch_data.py, cost_model.json; ~1-3 min)
Design = test_plan.md + test_plan-amendment-20261203-2225.md (hash-logged). Run the funding test first if you want the Holm-over-4 block (reads ../2026-12-03-funding-rate-windows/results.json)."""
import os, json, math, datetime as dt
import numpy as np, pandas as pd
from numpy.lib.stride_tricks import sliding_window_view
from bt_common import *
from bt_stats import *
from run_legacy_helpers import jclean
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data"); UTC = dt.timezone.utc
ROWS = {"BUS": "binance_us", "KT1": "kraken_t1"}; ASSETS = ["BTC", "ETH"]; LS = (10, 20, 40); HOLD = 12; NVOL = 20; WIN = 2190; MINPRIOR = 500; N_TRIALS = 24
rng = np.random.default_rng(SEED); f = lambda x, d=2: fmt(x, d)
START = int(dt.datetime(2019, 1, 1, tzinfo=UTC).timestamp())

class Bars:
    def __init__(self, a):
        h = pd.read_csv(os.path.join(D, f"coinbase_{a}-USD_1h.csv")); h["b"] = h.ts // 14400
        g = h.groupby("b"); full = g.size() == 4; h = h[h.b.isin(full[full].index)]
        g = h.groupby("b"); self.ts = (g.ts.first().values).astype(np.int64)
        self.o = g.open.first().values.astype(float); self.h = g.high.max().values.astype(float); self.l = g.low.min().values.astype(float); self.c = g.close.last().values.astype(float); self.n = len(self.ts)
        keep = np.where(self.ts >= START)[0]; self.i0 = int(keep[0])
        lr = np.full(self.n, np.nan); lr[1:] = np.log(self.c[1:] / self.c[:-1]); lr[1:][np.diff(self.ts) != 14400] = np.nan   # gaps break returns
        vol = np.full(self.n, np.nan)
        if self.n > NVOL: vol[NVOL:] = pd.Series(lr).rolling(NVOL).std(ddof=1).values[NVOL:]
        self.vol = vol; self.rank = self._rank(vol)
        self.quiet = (self.rank <= 0.10) & ~np.isnan(self.rank)
        self.brk = {}
        for L in LS:
            hi = pd.Series(self.h).shift(1).rolling(L).max().values; lo = pd.Series(self.l).shift(1).rolling(L).min().values
            self.brk[L] = dict(long=np.where(self.c > hi)[0], short=np.where(self.c < lo)[0])
            self.brk[L]["long"] = self.brk[L]["long"][self.brk[L]["long"] >= self.i0]; self.brk[L]["short"] = self.brk[L]["short"][self.brk[L]["short"] >= self.i0]
        self.start_t = self.ts[self.i0]; self.end_t = self.ts[-1] + 14400; self.split_t = int(self.start_t + 0.7 * (self.end_t - self.start_t))
    def _rank(self, v):
        out = np.full(self.n, np.nan)
        if self.n <= WIN: return out
        V = sliding_window_view(v, WIN)[:-1]; cur = v[WIN:]
        for a in range(0, V.shape[0], 1000):
            blk = V[a:a + 1000]; c = cur[a:a + 1000][:, None]; ok = ~np.isnan(blk); nv = ok.sum(1)
            less = np.where(ok, blk < c, 0).sum(1); eq = np.where(ok, blk == c, 0).sum(1); pc = (less + 0.5 * eq) / np.maximum(nv, 1)
            good = (nv >= MINPRIOR) & ~np.isnan(c[:, 0]); idx = np.arange(a, a + len(blk)) + WIN; out[idx[good]] = pc[good]
        return out
    def when(self, i): return dt.datetime.fromtimestamp(int(self.ts[i]) if i < self.n else int(self.end_t), UTC)

def sim(B, L, mode, group, quiet, lo_t, hi_t):
    """sequential one-position simulation; entries at signal bars (close t) -> open t+1 within [lo_t, hi_t) by ENTRY time; exit after HOLD bars or at open after an opposite raw breakout; exit must be <= hi_t.
    group 'quiet' uses `quiet` mask, 'notquiet' its complement. returns list of (entry_idx, exit_idx, gross, side)"""
    sides = ["long"] + (["short"] if mode == "ls" else [])
    cand = sorted([(int(i), s) for s in sides for i in B.brk[L][s]])
    out = []; free = 0
    for i, s in cand:
        e = i + 1
        if e >= B.n or e < free or B.ts[e] < lo_t or B.ts[e] >= hi_t: continue
        q = quiet[i]
        if (group == "quiet") != bool(q) or (group == "notquiet" and np.isnan(B.rank[i])): continue
        opp = B.brk[L]["short" if s == "long" else "long"]; k = np.searchsorted(opp, e)
        x = e + HOLD
        if k < len(opp) and opp[k] + 1 < x: x = int(opp[k]) + 1
        if x >= B.n or B.ts[x] > hi_t: continue
        g = B.o[x] / B.o[e] - 1; out.append((e, x, g if s == "long" else -g, s)); free = x
    return out

def stats(B, tr, rt, lo_t, hi_t, curve=False):
    n = len(tr)
    if n == 0: return dict(n=0, mean_net_bps=None, mean_gross_bps=None, sd_bps=None, t=None, win=None, total_pct=0.0, dd=0.0, sharpe=None, ci=(None, None))
    g = np.array([t[2] for t in tr]); net = g - rt / 1e4; te = [B.when(t[1]) for t in tr]
    sm = summarize(te, net, dt.datetime.fromtimestamp(lo_t, UTC), dt.datetime.fromtimestamp(min(hi_t, B.end_t) - 1, UTC)); lo, hi = week_boot_ci(te, net, B=1000)
    d = dict(n=n, mean_net_bps=float(net.mean() * 1e4), mean_gross_bps=float(g.mean() * 1e4), sd_bps=float(net.std(ddof=1) * 1e4) if n > 1 else None, t=tstat(net), win=sm["win_rate"], total_pct=sm["total_return_pct"], dd=sm["max_dd_pct"], sharpe=sm["sharpe"], ci=(None if lo is None else lo * 1e4, None if hi is None else hi * 1e4))
    if curve: d["curve"] = sm["curve"]
    return d

def tval(tr, rt):
    if len(tr) < 30: return None
    return tstat(np.array([t[2] for t in tr]) - rt / 1e4)

def select(B, quiet, rt, lo_t, hi_t):
    best = None; tab = {}
    for L in LS:
        tr = sim(B, L, "long", "quiet", quiet, lo_t, hi_t); t = tval(tr, rt); tab[L] = dict(n=len(tr), t=t, mean=float(np.mean([x[2] for x in tr]) * 1e4 - rt) if tr else None)
        if t is not None and (best is None or t > best[1]): best = (L, t)
    return best, tab

def wf(B, quiet, rt, years=(2022, 2023, 2024, 2025, 2026)):
    tr_all = []
    for y in years:
        y0 = int(dt.datetime(y, 1, 1, tzinfo=UTC).timestamp()); y1 = int(dt.datetime(y + 1, 1, 1, tzinfo=UTC).timestamp())
        best, _ = select(B, quiet, rt, B.start_t, y0)
        if best is None: continue
        tr_all += sim(B, best[0], "long", "quiet", quiet, y0, y1)
    return tr_all

def analyse(a, cm):
    B = Bars(a); rts = {r: rt_bps(cm, k, a) for r, k in ROWS.items()}; res = dict(B=B, rt=rts); sp = B.split_t; res["T"] = cost_tables(cm, a)
    best, tab = select(B, B.quiet, rts["BUS"], B.start_t, sp); res["sel"] = dict(best=best, tab=tab)
    L = best[0] if best else None; res["L"] = L
    # all variants (full-sample trades, daily series) + segments
    var = {}; nd = int((B.end_t - B.start_t) // 86400) + 2
    for Lx in LS:
        for mode in ("long", "ls"):
            for grp in ("quiet", "notquiet"):
                tr = sim(B, Lx, mode, grp, B.quiet, B.start_t, B.end_t)
                var[(Lx, mode, grp)] = dict(tr=tr, daily={r: day_sum_series([(B.ts[t[1]] - B.start_t) // 86400 for t in tr], [t[2] - rts[r] / 1e4 for t in tr], nd) for r in ROWS})
    res["var"] = var; res["nd"] = nd; res["ho_day"] = int((sp - B.start_t) // 86400)
    if L is None: return res
    seg = {}
    for mode in ("long", "ls"):
        for grp in ("quiet", "notquiet"):
            fit = sim(B, L, mode, grp, B.quiet, B.start_t, sp); ho = sim(B, L, mode, grp, B.quiet, sp, B.end_t + 1)
            seg[(mode, grp)] = dict(fit=fit, ho=ho, stat={r: dict(fit=stats(B, fit, rts[r], B.start_t, sp), holdout=stats(B, ho, rts[r], sp, B.end_t, True)) for r in ROWS})
    res["seg"] = seg
    q = seg[("long", "quiet")]; hoq = q["ho"]
    # placebo: random long entries over all holdout bars, same count, 12-bar hold
    ent = np.arange(int(np.searchsorted(B.ts, sp)), B.n - HOLD - 1); gp = B.o[ent + 1 + HOLD] / B.o[ent + 1] - 1 if len(ent) else np.array([])
    if len(hoq) and len(gp):
        gm = float(np.mean([t[2] for t in hoq])); sims = rng.choice(gp, size=(5000, len(hoq)), replace=True).mean(1); res["placebo_p"] = perm_p(gm, sims)
    else: res["placebo_p"] = None
    # quiet - control difference, week-block bootstrap (holdout, same mode)
    def wk(tr, rt):
        d = {}
        for t in tr:
            k = tuple(B.when(t[1]).isocalendar()[:2]); d.setdefault(k, []).append(t[2] - rt / 1e4)
        return d
    res["diff"] = {}
    for mode in ("long", "ls"):
        for row in ROWS:
            dq, dc = wk(seg[(mode, "quiet")]["ho"], rts[row]), wk(seg[(mode, "notquiet")]["ho"], rts[row]); keys = sorted(set(dq) | set(dc))
            if not dq or not dc: res["diff"][(mode, row)] = None; continue
            sq = np.array([sum(dq.get(k, [])) for k in keys]); cq = np.array([len(dq.get(k, [])) for k in keys]); sc = np.array([sum(dc.get(k, [])) for k in keys]); cc = np.array([len(dc.get(k, [])) for k in keys])
            W = rng.multinomial(len(keys), np.ones(len(keys)) / len(keys), size=3000); mq = (W @ sq) / np.maximum(W @ cq, 1); mc = (W @ sc) / np.maximum(W @ cc, 1); df = (mq - mc) * 1e4
            res["diff"][(mode, row)] = dict(diff_bps=float((sq.sum() / cq.sum() - sc.sum() / cc.sum()) * 1e4), lo=float(np.quantile(df, .025)), hi=float(np.quantile(df, .975)), n_q=int(cq.sum()), n_c=int(cc.sum()))
    # G1 selection-aware permutation (shift the quiet flag), G3 walk-forward permutation
    shifts = rng.integers(200, B.n - 200, size=300)
    sims = []
    for s in shifts:
        b2, _ = select(B, np.roll(B.quiet, s), rts["BUS"], B.start_t, sp)
        if b2: sims.append(b2[1])
    res["g1_p"] = float((1 + (np.array(sims) >= best[1]).sum()) / (1 + len(sims))) if sims else None
    trw = wf(B, B.quiet, rts["BUS"]); res["wf"] = dict(n=len(trw), gross_bps=float(np.mean([t[2] for t in trw]) * 1e4) if trw else None, times=[B.when(t[1]) for t in trw])
    obs = np.mean([t[2] for t in trw]) if trw else np.nan; sims = []
    for s in shifts[:150]:
        t2 = wf(B, np.roll(B.quiet, s), rts["BUS"])
        if t2: sims.append(np.mean([t[2] for t in t2]))
    res["g3_p"] = float((1 + (np.array(sims) >= obs).sum()) / (1 + len(sims))) if sims and trw else None
    return res

def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join("---" for _ in h) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s

def holm(ps, alpha=0.05):
    items = sorted(ps.items(), key=lambda kv: kv[1]); m = len(items); out = {}; run = 0.0
    for i, (k, p) in enumerate(items):
        adj = min(1.0, (m - i) * p); run = max(run, adj); out[k] = dict(p=p, holm_adj=run, reject=bool(run < alpha))
    return out

def main():
    cm = load_cost_model(); now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC"); R = {a: analyse(a, cm) for a in ASSETS}
    # Holm across the 4 pre-registered tests
    fp = {}
    fpath = os.path.join(HERE, "..", "2026-12-03-funding-rate-windows", "results.json")
    if os.path.exists(fpath):
        fj = json.load(open(fpath)).get("rohonchain_a", {})
        for a in ASSETS:
            ps = [v["placebo_p"] for k, v in fj.items() if k.startswith(f"hyperliquid|{a}|") and v.get("placebo_p") is not None]
            if ps: fp[f"funding fade {a} (Hyperliquid, best side x2 Bonferroni)"] = min(1.0, 2 * min(ps))
    four = {**fp, **{f"quiet breakout {a} (long-only)": R[a]["placebo_p"] for a in ASSETS if R[a].get("placebo_p") is not None}}
    H = holm(four) if len(four) == 4 else None
    md = ["# Results (v1): quiet-volatility 4h breakouts, BTC-USD and ETH-USD (RohOnChain question c)\n",
          f"Run {now}. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2225.md` (hashes in `../PREREG-LOG.md`). **Verdict = result against the bar, pending Overseer review (never self-approved). Research only; no trade, no funds.**\n",
          "## Hypothesis and source\nBreakouts that occur after the quietest 10% of volatility continue after costs and beat breakouts when volatility is not quiet. Source: RohOnChain pre-registered questions, `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md`, batch 05.\n"]
    B0 = R["BTC"]["B"]
    md.append(f"## Data, venue, costs\nCoinbase Exchange `GET https://api.exchange.coinbase.com/products/{{BTC-USD,ETH-USD}}/candles?granularity=3600`, 2018-01-01..2026-12-03, resampled to 4h bars at 00/04/08/12/16/20 UTC (a bar needs 4 hourly bars); analysis from 2019-01-01 ({B0.n - B0.i0} bars). No Binance data. Deviation: spec venue Binance.US not used for prices.\n**venue**: Coinbase prices (proxy). **cost_model** measured {cm['measured_at']}. Pass/fail cost (COST AMENDMENT 2) = max(taker fee both legs + measured p90 spread + 2 x p90 slippage at $10k [Kraken book], 0.70% RT): BUS (Binance.US 0.04% RT fee) and KT1 (Kraken T1 1.60% RT fee); 2x hurdle on top; sensitivity rows never decide pass/fail.\n")
    md.append(tbl(["asset", "row", "fee RT bps", "measured spread + 2 x slippage bps", "pass/fail RT bps (after 70 floor)", "2x hurdle bps"], [[a, r, f({"BUS": 4.0, "KT1": 160.0}[r], 1), f(R[a]["T"]["measured"]["kraken_spread_slip_rt_bps"], 3), f(R[a]["T"]["passfail"][r], 2), f(R[a]["T"]["hurdle"][r + "2x"], 2)] for a in ASSETS for r in ROWS]))
    md.append("Rule: quiet = std of the last 20 4h log returns ranked (mid-rank) within the previous 2,190 bars' values (>= 500 prior values), rank <= 10%. Breakout at close of bar t: close above the max high (long) / below the min low (short) of the previous L bars. Entry at open of t+1; exit after 12 bars or at the open after an opposite raw breakout; one position at a time. L in {10,20,40} chosen on the first 70% by max net t (BUS, long-only, quiet, >= 30 trades); last 30% run once. Control = same rule on non-quiet bars. Placebo = random long entries over all holdout bars (same count, 12-bar hold, 5,000 draws). Sharpe = daily closed-trade equity x sqrt(365).\n")
    verdicts = {}; gates_rows = []
    for a in ASSETS:
        r = R[a]; B = r["B"]; sp = dt.datetime.fromtimestamp(B.split_t, UTC)
        md.append(f"## {a}-USD\nDevelopment: {B.when(B.i0):%Y-%m-%d} to {sp:%Y-%m-%d %H:%M} UTC; holdout {sp:%Y-%m-%d %H:%M} UTC to {dt.datetime.fromtimestamp(B.end_t, UTC):%Y-%m-%d}.\n")
        if r["L"] is None: md.append("No lookback reached 30 development trades: not evaluated (not measured).\n"); verdicts[a] = None; continue
        md.append("Tuning (BUS, long-only, quiet, development): " + "; ".join(f"L={L}: n={v['n']}, net mean {f(v['mean'],1)} bps, t {f(v['t'],2)}" for L, v in r["sel"]["tab"].items()) + f". **Chosen L = {r['L']}.**\n")
        rows = []
        for (mode, grp), s in r["seg"].items():
            for row in ROWS:
                for sn, key in (("development", "fit"), ("holdout", "holdout")):
                    x = s["stat"][row][key]; rows.append([{"long": "long-only (primary)", "ls": "long+short (secondary)"}[mode], grp, row, sn, x["n"], f(x["mean_gross_bps"], 1), f(x["mean_net_bps"], 1), f(x["t"], 2), f"{f(x['ci'][0],1)} to {f(x['ci'][1],1)}", f(x["win"] * 100 if x["win"] is not None else None, 1) + "%", f(x["total_pct"], 1) + "%", f(x["dd"], 1) + "%", f(x["sharpe"], 2)])
        md.append(tbl(["mode", "group", "row", "segment", "n", "gross bps", "net bps", "net t", "week-block CI (net bps)", "win", "total return", "max DD", "Sharpe"], rows))
        md.append("Quiet minus not-quiet control, holdout, mean net bps per trade (week-block bootstrap 95% CI):\n" + tbl(["mode", "row", "n quiet", "n control", "difference bps", "95% CI"], [[m, rw, v["n_q"], v["n_c"], f(v["diff_bps"], 1), f"{f(v['lo'],1)} to {f(v['hi'],1)}"] if v else [m, rw, "", "", "not measured", ""] for (m, rw), v in r["diff"].items()]))
        # buy-and-hold
        i0 = int(np.searchsorted(B.ts, B.split_t)); bh = (B.c[-1] / B.o[i0] - 1) * 100
        md.append(f"Buy-and-hold over the holdout (no cost): {bh:.2f}%. Holdout placebo p (random long entries): {f(r['placebo_p'],3)}.\n")
        # gates
        sq = r["seg"][("long", "quiet")]["stat"]; ho_day = r["ho_day"]
        for row in ROWS:
            h = sq[row]["holdout"]; d = r["diff"].get(("long", row)); ci_ok = bool(d and d["lo"] > 0)
            hol = H[f"quiet breakout {a} (long-only)"]["reject"] if H else None
            g4 = bool(h["n"] >= 100 and h["t"] is not None and h["t"] > 3 and h["mean_net_bps"] > 0 and r["placebo_p"] is not None and r["placebo_p"] < 0.05 and ci_ok and hol is True)
            wfnet = None if r["wf"]["gross_bps"] is None else r["wf"]["gross_bps"] - r["rt"][row]
            g = dict(G1_in_sample_permutation=None if r["g1_p"] is None else bool(r["g1_p"] < 0.05), G2_walk_forward_net_mean_gt0=None if wfnet is None else bool(wfnet > 0), G3_walk_forward_permutation=None if r["g3_p"] is None else bool(r["g3_p"] < 0.05), G4_holdout_bar=g4,
                     G5_2x_hurdle=bool(g4 and bar_at(h, 2 * r["rt"][row], r["placebo_p"], ci_ok and hol is True)))
            names = list(r["var"]); ser = r["var"][(r["L"], "long", "quiet")]["daily"][row][ho_day:]
            ds_, dd = dsr(ser, [sharpe_pp(r["var"][k]["daily"][row][ho_day:]) for k in names], N_TRIALS)
            pb, pbd = pbo_cscv(np.column_stack([r["var"][k]["daily"][row] for k in names]))
            reasons = []
            if ds_ is None: reasons.append(f"DSR not computable: {dd}")
            if pb is None: reasons.append(f"PBO not computable: {pbd}")
            if H is None: reasons.append("Holm over 4 tests not computable (funding results missing)")
            vv, brs = verdict(g, H is not None, reasons)
            verdicts[(a, row)] = dict(verdict=vv, blocked_reasons=brs, gates=g, dsr=ds_, dsr_reason=None if ds_ is not None else dd, pbo=pb, pbo_reason=None if pb is not None else pbd, insufficient=bool(h["n"] < 100))
            gates_rows.append([a, row, h["n"], f(h["mean_net_bps"], 1), f(h["t"], 2), f(r["placebo_p"], 3), ci_ok, hol, g["G1_in_sample_permutation"], g["G2_walk_forward_net_mean_gt0"], g["G3_walk_forward_permutation"], g4, g["G5_2x_hurdle"], f(ds_, 4), f(pb, 3), f"**{vv}**" + (" (insufficient sample)" if h["n"] < 100 else "")])
        # sensitivity rows
        rows = []
        for k, c in {**r["T"]["hurdle"], **r["T"]["sensitivity"]}.items():
            for key, lab in (("fit", "development"), ("holdout", "holdout")):
                x = shifted(sq["BUS"][key], c); rows.append([k, "2x hurdle" if k.endswith("2x") else "sensitivity only", f(c, 2) if c is not None else "null (not measured)", lab, x["n"], f(x["net_bps"], 1), f(x["t"], 2)])
        md.append("Hurdle and sensitivity rows (long-only quiet, chosen L):\n" + tbl(["row", "kind", "RT bps", "segment", "n", "net bps", "net t"], rows))
    md.append("## Gates, Holm, DSR, PBO, verdict\nG1 = selection-aware permutation (quiet flag circularly shifted, L re-selected, 300) p<0.05; G2 = yearly expanding walk-forward 2022-2026 chained net mean > 0; G3 = walk-forward permutation (150) p<0.05; G4 = holdout bar (n >= 100, t > 3, net > 0, placebo p < 0.05, quiet-minus-control CI excludes 0, Holm over the 4 tests rejects); G5 = G4 at 2x cost. n_trials = 24 (3 L x 2 modes x 2 groups x 2 assets); DSR/PBO over the 12 variants of the asset.\n" + tbl(["asset", "row", "holdout n", "net bps", "net t", "placebo p", "quiet-minus-control CI > 0", "Holm reject", "G1", "G2", "G3", "G4", "G5 (2x)", "DSR", "PBO", "verdict"], gates_rows))
    if H: md.append("Holm correction across the 4 pre-registered tests (placebo p-values; funding fade = Hyperliquid RohOnChain (a), best of long/short x2):\n" + tbl(["test", "p", "Holm adjusted p", "reject at 0.05"], [[k, f(v["p"], 4), f(v["holm_adj"], 4), v["reject"]] for k, v in H.items()]))
    else: md.append("Holm over 4 tests: not computed (needs ../2026-12-03-funding-rate-windows/results.json; not measured).\n")
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
    a = "BTC"; r = R[a]; v = verdicts.get((a, "BUS"))
    cpf, csens = cost_json(cm, ASSETS)
    if v is None: raise SystemExit("no evaluable lookback for BTC")
    h = r["seg"][("long", "quiet")]["stat"]["BUS"]["holdout"]; B = r["B"]; i0 = int(np.searchsorted(B.ts, B.split_t)); c_leg = r["rt"]["BUS"] / 2 / 1e4
    days = {}
    for j in range(i0, B.n): days[B.when(j).date().isoformat()] = B.c[j]
    curve = [(d_, (cl / B.o[i0]) * (1 - c_leg) / (1 + c_leg)) for d_, cl in sorted(days.items())]
    d = dict(method=f"Quiet-volatility 4h breakout, long-only, BTC-USD, L={r['L']} chosen on first 70%; control = non-quiet breakouts; holdout run once", category="experimental", status="backtested",
             venue="Coinbase prices (proxy); pass/fail rows BUS = max(Binance.US taker 0.04% RT + measured, 0.70% RT), KT1 = max(Kraken T1 1.60% RT + measured, 0.70% RT); 2x hurdle (COST AMENDMENT 2)", cost_model=cost_tag(cm), cost_rt_bps_used={a_: R[a_]["rt"] for a_ in ASSETS}, cost_passfail=cpf, cost_sensitivity=csens,
             test_window=dict(start=dt.datetime.fromtimestamp(B.split_t, UTC).strftime("%Y-%m-%d"), end="2026-12-03"), fit_window=dict(start="2019-01-01", end=dt.datetime.fromtimestamp(B.split_t, UTC).strftime("%Y-%m-%d")),
             trade_count=h["n"], win_rate=h["win"], total_return_pct=h["total_pct"], max_drawdown_pct=h["dd"], sharpe=h["sharpe"], t_stat=h["t"], baseline_return_pct=(curve[-1][1] - 1) * 100, baseline_definition="BTC buy-and-hold over the holdout, one BUS round trip",
             holdout_pass=bool(v["gates"]["G4_holdout_bar"]), equity_curve=dict(strategy=[[x, y] for x, y in h["curve"]], baseline=[[x, y] for x, y in curve]), dsr=v["dsr"], dsr_reason=v["dsr_reason"], pbo=v["pbo"], pbo_reason=v["pbo_reason"], n_trials=N_TRIALS,
             gates=v["gates"], verdict=v["verdict"], blocked_reasons=v["blocked_reasons"], verdict_note="result against the bar, pending Overseer review; never self-approved; insufficient sample counts as FAIL per the article's rule",
             holm_four_tests=H, by_asset_row={f"{a_}|{rw}": dict(verdict=vv["verdict"], gates=vv["gates"], dsr=vv["dsr"], pbo=vv["pbo"], L=R[a_]["L"], holdout={k: x for k, x in R[a_]["seg"][("long", "quiet")]["stat"][rw]["holdout"].items() if k not in ("curve", "ci")}) for (a_, rw), vv in verdicts.items() if vv},
             sensitivity_results={a_: {k: {seg: shifted(R[a_]["seg"][("long", "quiet")]["stat"]["BUS"][seg], c) for seg in ("fit", "holdout")} for k, c in {**R[a_]["T"]["hurdle"], **R[a_]["T"]["sensitivity"]}.items()} for a_ in ASSETS if R[a_]["L"] is not None}, folder="2026-12-03-quiet-vol-breakout")
    path = os.path.join(HERE, "results.json"); prev = json.load(open(path)) if os.path.exists(path) else {}; runs = prev.get("runs", [])
    led = []
    for a_ in ASSETS:
        if R[a_]["L"] is None: continue
        hh = R[a_]["seg"][("long", "quiet")]["stat"]["BUS"]["holdout"]; hk = R[a_]["seg"][("long", "quiet")]["stat"]["KT1"]["holdout"]; vv = verdicts[(a_, "BUS")]
        led.append(dict(date=now, test=f"Quiet-vol 4h breakout long-only L={R[a_]['L']} ({a_}; BUS/KT1)", folder="2026-12-03-quiet-vol-breakout", data_range=f"2019-01-01..2026-12-03 (holdout from {dt.datetime.fromtimestamp(R[a_]['B'].split_t, UTC):%Y-%m-%d})", n=f"holdout {hh['n']}",
                        metrics=f"BUS net {fmt(hh['mean_net_bps'],1)} bps/trade, KT1 net {fmt(hk['mean_net_bps'],1)}; DSR {fmt(vv['dsr'],4)}, PBO {fmt(vv['pbo'],3)}, n_trials {N_TRIALS}", t_stat=fmt(hh["t"]), verdict=f"{vv['verdict']} (BUS){' insufficient sample' if vv['insufficient'] else ''}; KT1 {verdicts[(a_,'KT1')]['verdict']}"))
    runs.append(dict(run_at=now, kind="backtest_v1", trade_count=h["n"], t_stat=h["t"], verdict=v["verdict"], ledger=led)); d["runs"] = runs
    json.dump(jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
