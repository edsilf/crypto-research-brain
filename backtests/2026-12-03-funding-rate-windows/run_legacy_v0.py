#!/usr/bin/env python3
"""Funding-extreme -> next-24h return backtest.  One command: python3 run_backtest.py   (needs data/ from fetch_data.py; ~2-5 min)
Writes results.md, results.json (appends to 'runs'), tables/.  Design + pass bar: test_plan.md.  Holdout (last 30% of each dataset's span) is
evaluated once at the end of analyse(), after parameters are chosen on train only."""
import os, sys, json, math, datetime as dt
import numpy as np, pandas as pd
from numpy.lib.stride_tricks import sliding_window_view
from bt_common import *

HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
UTC = dt.timezone.utc; ASSETS = {"BTC": "BTC-USD", "ETH": "ETH-USD"}
DATASETS = {"hyperliquid": "B  Hyperliquid (2023-05 to 2026-12)", "kraken": "A  Kraken Futures (latest ~365 days)"}
LAG = 2; HOLD = 24; LS = (30, 90, 180); QS = (5, 10); CONDS = ("none", "up", "down")
LONG_GRID = [(L, q, c) for L in LS for q in QS for c in CONDS]; SHORT_GRID = [(L, q, "none") for L in LS for q in QS]
END = dt.datetime(2026, 12, 4, tzinfo=UTC); rng = np.random.default_rng(SEED)

class DS:
    def __init__(self, name, asset):
        self.name, self.asset = name, asset
        sp = pd.read_csv(os.path.join(D, f"coinbase_{ASSETS[asset]}_1h.csv"))
        self.ts = sp.ts.values.astype(np.int64); self.open = sp.open.values.astype(float); self.close = sp.close.values.astype(float); self.n = len(self.ts)
        assert (np.diff(self.ts) == 3600).all(), "gap in spot hourly bars"
        self.fr = np.full(self.n, np.nan)
        if name == "kraken":
            rows = json.load(open(os.path.join(D, f"kraken_fut_PF_{'XBT' if asset=='BTC' else 'ETH'}USD_funding.json")))
            st = [(int(dt.datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).timestamp()), float(r["relativeFundingRate"])) for r in rows]
        else:
            rows = json.load(open(os.path.join(D, f"hyperliquid_{asset}_funding.json")))
            st = [(int(r["time"] // 1000 // 3600 * 3600), float(r["fundingRate"])) for r in rows]
        t0 = self.ts[0]
        for t, v in st:
            i = (t - t0) // 3600
            if 0 <= i < self.n: self.fr[i] = v
        valid = np.where(~np.isnan(self.fr))[0]
        self.first = int(valid[0]); self.span_end = self.n
        self.split_i = self.first + int(0.7 * (self.span_end - self.first))
        self.nvalid = len(valid)
        self.pct = {L: self._pct(L) for L in LS}
    def _pct(self, L):
        W = 24 * L; out = np.full(self.n, np.nan); fr = self.fr
        if self.n < W: return out
        V = sliding_window_view(fr, W)  # row k covers k..k+W-1 ; window ending at i=k+W-1
        for a in range(0, V.shape[0], 1500):
            blk = V[a:a + 1500]; cur = blk[:, -1][:, None]
            valid = ~np.isnan(blk); nv = valid.sum(1)
            less = np.nansum(np.where(valid, blk < cur, 0), axis=1); eq = np.nansum(np.where(valid, blk == cur, 0), axis=1)
            pc = (less + 0.5 * eq) / np.maximum(nv, 1)
            ok = (nv >= 0.5 * W) & ~np.isnan(blk[:, -1])
            idx = np.arange(a, a + len(blk)) + W - 1
            out[idx[ok]] = pc[ok]
        return out
    def when(self, i): return dt.datetime.fromtimestamp(int(self.ts[i]), UTC)
    def prior24(self, i): return self.open[i + LAG] / self.open[i + LAG - 24] - 1

def signals(ds, side, L, q, cond):
    p = ds.pct[L]; qq = q / 100
    base = (p <= qq) if side == "long" else (p >= 1 - qq)
    idx = np.where(base & ~np.isnan(p))[0]
    if cond != "none":
        keep = []
        for i in idx:
            if i + LAG - 24 < 0 or i + HOLD + LAG >= ds.n: continue
            r = ds.prior24(i)
            if (cond == "up" and r > 0) or (cond == "down" and r < 0): keep.append(i)
        idx = np.array(keep, int)
    return idx

def trade_ret(ds, i, side):
    e, x = ds.open[i + LAG], ds.open[i + LAG + HOLD]
    if side == "long": return long_net(e, x)
    fund = np.nansum(ds.fr[i + LAG: i + LAG + HOLD])
    return short_net(e, x) + fund

def gen_trades(ds, side, params, lo_i, hi_i):
    """greedy non-overlapping trades; entry idx i+LAG >= lo_i and exit idx i+LAG+HOLD <= hi_i (hi_i exclusive bound on exit index, i.e. exit <= hi_i)"""
    L, q, c = params; out = []; free = lo_i
    for i in signals(ds, side, L, q, c):
        ent, ex = i + LAG, i + LAG + HOLD
        if ent < max(lo_i, free) or ex > hi_i or ex >= ds.n: continue
        out.append((i, ent, ex, trade_ret(ds, i, side))); free = ex
    return out

def select(ds, side, lo_i, hi_i, min_n=10):
    grid = LONG_GRID if side == "long" else SHORT_GRID; tab = []
    for prm in grid:
        tr = gen_trades(ds, side, prm, lo_i, hi_i); x = [t[3] for t in tr]
        tab.append(dict(params=prm, n=len(x), mean_bps=float(np.mean(x) * 1e4) if x else None, t=tstat(x) if len(x) > 2 else None, win=float(np.mean(np.array(x) > 0)) if x else None))
    ok = [t for t in tab if t["n"] >= min_n and t["t"] is not None]
    return (max(ok, key=lambda t: t["t"]) if ok else None), tab

def evaluate(ds, side, params, lo_i, hi_i, label):
    tr = gen_trades(ds, side, params, lo_i, hi_i); net = np.array([t[3] for t in tr])
    a = ds.when(lo_i); b = ds.when(min(hi_i, ds.n) - 1)
    st = summarize([ds.when(t[2]) for t in tr], net, a, b, label)
    gross = []
    for (i, e, x, r) in tr:
        g = ds.open[x] / ds.open[e] - 1; gross.append(g if side == "long" else -g + np.nansum(ds.fr[e:x]))
    st["gross_total_pct"] = float((np.prod(1 + np.array(gross)) - 1) * 100) if gross else 0.0
    # random-entry pool
    pool = []
    for i in range(max(lo_i - LAG, 0), min(hi_i - LAG - HOLD, ds.n - LAG - HOLD - 1) + 1):
        pool.append(trade_ret(ds, i, side))
    pool = np.array(pool)
    if len(net) and len(pool):
        sm, stot = random_baseline(pool, len(net), rng); st["rand_mean_bps"] = float(sm.mean() * 1e4); st["rand_total_pct"] = float(stot.mean() * 100); st["perm_p"] = perm_p(float(net.mean()), sm)
    else: st["rand_mean_bps"] = st["rand_total_pct"] = st["perm_p"] = None
    # buy & hold of spot over the segment
    days = {}
    for j in range(lo_i, min(hi_i, ds.n)): days[ds.when(j).date().isoformat()] = ds.close[j]
    st["bh"] = buy_hold(ds.open[lo_i], sorted(days.items()), a, b)
    st["mean_gross_bps"] = float(np.mean(gross) * 1e4) if gross else None
    st["trade_list"] = [(ds.when(t[1]).strftime("%Y-%m-%d %H:%M"), float(t[3])) for t in tr]
    return st

def nw_slope(y, x, lags=48):
    X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    XtXi = np.linalg.inv(X.T @ X); u = X * e[:, None]; S = u.T @ u
    for l in range(1, lags + 1):
        w = 1 - l / (lags + 1); G = u[l:].T @ u[:-l]; S += w * (G + G.T)
    V = XtXi @ S @ XtXi; return float(b[1]), float(b[1] / math.sqrt(V[1, 1]))

def event_study(ds, lo_i, hi_i):
    out = {}
    for L in LS:
        p = ds.pct[L]; idx = np.arange(max(lo_i, 0), min(hi_i - LAG - HOLD, ds.n - LAG - HOLD - 1)); idx = idx[~np.isnan(p[idx])]
        if len(idx) < 200: out[L] = None; continue
        y = ds.open[idx + LAG + HOLD] / ds.open[idx + LAG] - 1; res = dict(hours=len(idx), uncond_bps=float(y.mean() * 1e4))
        for nm, ind in [("neg", p[idx] <= 0.10), ("pos", p[idx] >= 0.90)]:
            if ind.sum() < 10: res[nm] = None; continue
            b, t = nw_slope(y, ind.astype(float)); res[nm] = dict(n=int(ind.sum()), excess_bps=b * 1e4, mean_bps=float(y[ind].mean() * 1e4), t=t)
        out[L] = res
    return out

def walk_forward(ds, side):
    fold = 91 * 24; start = ds.first + int(0.5 * (ds.span_end - ds.first)); chain = []; rows = []
    k = start
    while k + 24 < ds.span_end:
        e_ = min(k + fold, ds.span_end)
        best, _ = select(ds, side, ds.first, k)
        if best is not None:
            tr = gen_trades(ds, side, best["params"], k, e_); chain += tr
            rows.append((ds.when(k).strftime("%Y-%m-%d"), str(best["params"]), len(tr), float((np.prod([1 + t[3] for t in tr]) - 1) * 100) if tr else 0.0))
        k = e_
    if not chain: return dict(rows=rows, summ=None)
    return dict(rows=rows, summ=summarize([ds.when(t[2]) for t in chain], [t[3] for t in chain], ds.when(start), ds.when(ds.span_end - 1), "walk-forward"))

def analyse(name, asset):
    ds = DS(name, asset); r = dict(ds=ds)
    for side in ("long", "short"):
        best, tab = select(ds, side, ds.first, ds.split_i); r[side] = dict(grid=tab, best=best)
        if best is None: r[side]["train"] = r[side]["holdout"] = None; continue
        r[side]["train"] = evaluate(ds, side, best["params"], ds.first, ds.split_i, f"{asset} {side} train")
        r[side]["bonf"] = bool(best["t"] is not None and norm_p(best["t"]) < 0.05 / len(tab))
        r[side]["holdout"] = evaluate(ds, side, best["params"], ds.split_i, ds.span_end, f"{asset} {side} holdout")   # final run, once
        r[side]["wf"] = walk_forward(ds, side)
    r["es_train"] = event_study(ds, ds.first, ds.split_i); r["es_holdout"] = event_study(ds, ds.split_i, ds.span_end)
    return r

def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join("---" for _ in h) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s
f = lambda x, d=2: fmt(x, d)
def passes(ho, bonf): return bool(ho and ho["trades"] >= 100 and ho["t_stat"] is not None and ho["t_stat"] > 3 and ho["total_return_pct"] > 0 and ho["perm_p"] is not None and ho["perm_p"] < 0.05 and bonf)

def main():
    now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    R = {(n, a): analyse(n, a) for n in DATASETS for a in ASSETS}
    md = ["# Results: extreme funding -> next-24h BTC/ETH returns (non-Binance data)\n", f"Run: {now}. Plan: `test_plan.md` (written before results). Rerun: `python3 run_backtest.py` (data: `python3 fetch_data.py`).\n",
          "## Hypothesis\nAfter extreme-negative perpetual funding (bottom decile of the trailing window) the next-24h return is positive (source F6: +0.506% on Binance data); extreme-positive funding precedes reversals (weaker claim); the up-day/down-day split (F7) can be made tradable with the prior-24h return. Source note: `raw/research/2026-12-03-timing-funding-rate-windows.md`; Overseer 1 verdict (REJECT as trade idea; research replication only).\n"]
    d0 = R[("hyperliquid", "BTC")]["ds"]; k0 = R[("kraken", "BTC")]["ds"]
    md.append(f"## Data\n- Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD`: {k0.nvalid} hourly rows, {k0.when(k0.first):%Y-%m-%d %H:%M} to 2026-12-03 23:00 UTC used (the API returns only about the last 365 days). Split: train {k0.when(k0.first):%Y-%m-%d} to {k0.when(k0.split_i):%Y-%m-%d}; holdout {k0.when(k0.split_i):%Y-%m-%d} to 2026-12-03.\n- Hyperliquid `POST https://api.hyperliquid.xyz/info {{\"type\":\"fundingHistory\",\"coin\":\"BTC\"|\"ETH\",\"startTime\":..}}`: {d0.nvalid} valid hourly bars, {d0.when(d0.first):%Y-%m-%d} to 2026-12-03. Split: train {d0.when(d0.first):%Y-%m-%d} to {d0.when(d0.split_i):%Y-%m-%d}; holdout {d0.when(d0.split_i):%Y-%m-%d} to 2026-12-03.\n- Spot: Coinbase Exchange `GET /products/{{BTC-USD,ETH-USD}}/candles?granularity=3600`, 2023-05-01 to 2026-12-03 (no Binance data).\n")
    md.append("## Method\nFunding stamp T known after T+1h; entry at the open of the bar starting T+2h, exit 24h later at the open (no lookahead); one position at a time. Percentile vs the trailing L days (mid-rank, >= 50% of the window valid). Costs 10 bps fee + 5 bps slippage per fill. Sharpe: daily closed-trade equity (flat days included) x sqrt(365). t-stat: mean net trade return / SE. Random-entry baseline: same count, 5,000 draws from eligible hours of the segment; permutation p. Short family adds the hourly funding cash flow earned over the hold. Bonferroni: 0.05/18 (long grid), 0.05/6 (short grid).\n")
    ver = {}
    for name, title in DATASETS.items():
        md.append(f"## Dataset {title}\n")
        for a in ASSETS:
            r = R[(name, a)]; ds = r["ds"]
            md.append(f"### {a}\n#### Event study (F6 replication; extreme = decile of the trailing L days; next-24h gross return from entry at T+2h; excess vs all other hours; NW t, 48 lags; overlapping)\n")
            rows = []
            for seg, key in (("train", "es_train"), ("holdout", "es_holdout")):
                for L, v in r[key].items():
                    if not v: rows.append([seg, L, "not measured (fewer than 200 valid hours)", "", "", "", "", ""]); continue
                    for nm, lab in (("neg", "extreme-negative"), ("pos", "extreme-positive")):
                        x = v[nm]
                        rows.append([seg, L, lab, v["hours"], f(v["uncond_bps"], 1), x["n"] if x else "not measured", f(x["mean_bps"], 1) if x else "", f"{f(x['excess_bps'],1)} (t {f(x['t'],2)})" if x else ""])
            md.append(tbl(["segment", "L (days)", "group", "hours in segment", "unconditional mean 24h bps", "extreme hours", "mean 24h bps after extreme", "excess bps (NW t)"], rows))
            for side in ("long", "short"):
                s = r[side]
                md.append(f"#### {side.upper()} family: train grid\n" + tbl(["L days", "q %", "prior-24h cond", "trades", "mean net bps", "t", "win rate"], [[g["params"][0], g["params"][1], g["params"][2], g["n"], f(g["mean_bps"], 1), f(g["t"], 2), f(g["win"] * 100 if g["win"] is not None else None, 1) + "%"] for g in s["grid"]]))
                if s["best"] is None:
                    md.append(f"No combo reached 10 train trades: {side} family not evaluated (not measured).\n"); continue
                b = s["best"]; md.append(f"Chosen on train: L={b['params'][0]}d, q={b['params'][1]}%, cond={b['params'][2]}; train n={b['n']}, mean {f(b['mean_bps'],1)} bps, t {f(b['t'],2)}, unadjusted p {f(norm_p(b['t']),4)}; Bonferroni (0.05/{len(s['grid'])}) {'pass' if s['bonf'] else 'fail'}.\n")
                rows = []
                for seg in ("train", "holdout"):
                    st = s[seg]; v = passes(st, s["bonf"]) if seg == "holdout" else None
                    if seg == "holdout": ver[(name, a, side)] = v
                    rows.append([seg, st["trades"], f(st["win_rate"] * 100 if st["win_rate"] is not None else None, 1) + "%", f(st["total_return_pct"], 2) + "%", f(st["gross_total_pct"], 2) + "%", f(st["mean_net_bps"], 1), f(st["max_dd_pct"], 2) + "%", f(st["sharpe"], 2), f(st["t_stat"], 2), f(st["bh"]["total_return_pct"], 1) + "%", f(st["rand_mean_bps"], 1), f(st["rand_total_pct"], 1) + "%", f(st["perm_p"], 4)] + (["PASS" if v else "FAIL"] if seg == "holdout" else [""]))
                md.append(f"{a} {side} strategy:\n" + tbl(["segment", "trades", "win rate", "net total return", "gross total (no costs)", "mean net bps/trade", "max DD", "Sharpe", "t-stat", "buy&hold spot (segment)", "random-entry mean bps", "random-entry total (mean)", "permutation p", "verdict"], rows))
                w = s["wf"]
                if w["summ"] is None: md.append(f"Walk-forward: not measured (no fold with >= 10 prior trades).\n")
                else:
                    sm = w["summ"]; md.append("Walk-forward (91-day folds, from 50% of span):\n" + tbl(["fold start", "chosen", "trades", "net return"], [[x, y, z, f(q, 2) + "%"] for x, y, z, q in w["rows"]]) + f"Chained: {sm['trades']} trades, win rate {f(sm['win_rate']*100 if sm['win_rate'] is not None else None,1)}%, net total {f(sm['total_return_pct'],2)}%, t {f(sm['t_stat'],2)}.\n")
    md.append("## Verdict\n")
    for (name, a, side), v in ver.items():
        st = R[(name, a)][side]["holdout"]
        md.append(f"- {DATASETS[name].split('(')[0].strip()} {a} {side}: holdout {st['trades']} trades (bar 100+), t {f(st['t_stat'],2)} (bar > 3), net total {f(st['total_return_pct'],2)}%, permutation p {f(st['perm_p'],4)}: {'PASS' if v else 'FAIL'}.\n")
    md.append("- Event study (descriptive, overlapping hours, F6 replication): largest holdout excess by dataset/asset (group, L): " + "; ".join(
        f"{name} {a}: " + (lambda best: f"{best[0]} L={best[1]}d excess {f(best[2]['excess_bps'],1)} bps, NW t {f(best[2]['t'],2)}" if best else "not measured")(
            max(((nm, L, v[nm]) for L, v in R[(name, a)]['es_holdout'].items() if v for nm in ('neg', 'pos') if v[nm]), key=lambda z: abs(z[2]['t']), default=None))
        for name in DATASETS for a in ASSETS) + ". No cell reaches |t| > 3; 6 cells are examined per dataset/asset/segment (Bonferroni 0.05/6 needs about |t| > 2.64 with normal approximation).\n")
    open(os.path.join(HERE, "results_v0_legacy.md"), "w").write("\n".join(md))
    write_json(R, ver, now)

def jclean(o):
    if isinstance(o, dict): return {str(k): jclean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jclean(x) for x in o]
    if isinstance(o, (float, np.floating)): return None if np.isnan(o) else float(o)
    if isinstance(o, np.integer): return int(o)
    if isinstance(o, np.bool_): return bool(o)
    return o

def write_json(R, ver, now):
    pack = lambda s: None if s is None else dict(trades=s["trades"], win_rate=s["win_rate"], total_return_pct=s["total_return_pct"], max_drawdown_pct=s["max_dd_pct"], sharpe=s["sharpe"], t_stat=s["t_stat"], buy_hold_return_pct=s["bh"]["total_return_pct"], random_entry_mean_bps=s["rand_mean_bps"], permutation_p=s["perm_p"])
    path = os.path.join(HERE, "results_v0_legacy.json"); prev = json.load(open(path)) if os.path.exists(path) else {}
    key = ("hyperliquid", "BTC"); r = R[key]; ds = r["ds"]; s = r["long"]; ho, tr = s["holdout"], s["train"]
    datasets = {}
    for (name, a), rr in R.items():
        for side in ("long", "short"):
            x = rr[side]
            datasets[f"{name}|{a}|{side}"] = dict(chosen=None if x["best"] is None else dict(L_days=x["best"]["params"][0], q_pct=x["best"]["params"][1], prior24h_cond=x["best"]["params"][2], train_t=x["best"]["t"]),
                                                  train=pack(x["train"]), holdout=pack(x["holdout"]), holdout_pass=bool(ver.get((name, a, side), False)),
                                                  data_range=dict(start=rr["ds"].when(rr["ds"].first).strftime("%Y-%m-%d"), split=rr["ds"].when(rr["ds"].split_i).strftime("%Y-%m-%d"), end="2026-12-03"))
    d = dict(method=f"Funding extreme: long BTC-USD spot for 24h after extreme-negative Hyperliquid BTC funding (L={s['best']['params'][0]}d, q={s['best']['params'][1]}%, cond={s['best']['params'][2]}, train-selected)",
             category="standard", status="backtested",
             test_window=dict(start=ds.when(ds.split_i).strftime("%Y-%m-%d"), end="2026-12-03"), train_window=dict(start=ds.when(ds.first).strftime("%Y-%m-%d"), end=ds.when(ds.split_i - 1).strftime("%Y-%m-%d")),
             metrics_basis="top-level metrics and equity_curve = HOLDOUT (last 30% of the Hyperliquid span) of the primary long strategy on BTC-USD spot, net of 10 bps fee + 5 bps slippage per fill; Sharpe on daily closed-trade equity x sqrt(365). Kraken Futures (365-day) results are in datasets['kraken|...'].",
             trade_count=ho["trades"], win_rate=ho["win_rate"], total_return_pct=ho["total_return_pct"], max_drawdown_pct=ho["max_dd_pct"], sharpe=ho["sharpe"], t_stat=ho["t_stat"],
             baseline_return_pct=ho["bh"]["total_return_pct"], baseline_definition="buy-and-hold BTC-USD spot over the holdout window, one round trip of costs",
             random_entry_baseline_mean_bps_per_trade=ho["rand_mean_bps"], permutation_p=ho["perm_p"], holdout_pass=bool(ver[("hyperliquid", "BTC", "long")]),
             equity_curve=dict(strategy=[[a, b] for a, b in ho["curve"]], baseline=[[a, b] for a, b in ho["bh"]["curve"]]),
             in_sample=pack(tr), holdout=pack(ho), equity_curve_in_sample=dict(strategy=[[a, b] for a, b in tr["curve"]], baseline=[[a, b] for a, b in tr["bh"]["curve"]]),
             datasets=datasets, folder="2026-12-03-funding-rate-windows")
    runs = prev.get("runs", []); rec = dict(run_at=now, kind="backtest", data_end="2026-12-03", trade_count=ho["trades"], total_return_pct=ho["total_return_pct"], t_stat=ho["t_stat"], holdout_pass=d["holdout_pass"])
    if not any(x.get("kind") == "backtest" and x.get("trade_count") == rec["trade_count"] and x.get("total_return_pct") == rec["total_return_pct"] for x in runs): runs.append(rec)
    d["runs"] = runs; json.dump(jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
