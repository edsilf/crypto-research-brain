"""four-mood statistics and controls (PREREG sections 9-11). Pure functions. r2_stats_copy.py = round2-2026-12/code/stats.py verbatim (sha 8b8c6efe...1031)."""
import math
import numpy as np
from r2_stats_copy import cluster_t, block_bootstrap, dsr, pbo_cscv, holm, perm_p
from fm_params import H, BANK

def tstat(x):
    x = np.asarray(x, float); n = len(x)
    if n < 3: return None
    sd = x.std(ddof=1)
    return float(x.mean() / (sd / math.sqrt(n))) if sd > 0 else None

def equity_stats(daily):
    """daily = [(ts, equity)] starting with the block-start point"""
    if len(daily) < 2: return dict(total_return_pct=None, max_dd_pct=None, sharpe=None, equity_end=None, daily_rets=np.array([]))
    a = np.array([e for _, e in daily], float); peak = np.maximum.accumulate(a)
    r = a[1:] / a[:-1] - 1; sd = r.std(ddof=1) if len(r) > 2 else 0.0
    return dict(total_return_pct=float((a[-1] / a[0] - 1) * 100), max_dd_pct=float(((a - peak) / peak).min() * 100),
                sharpe=(float(r.mean() / sd * math.sqrt(365)) if sd > 0 else None), equity_end=float(a[-1]), daily_rets=r)

def trade_stats(trades, daily, L_days=7):
    n = len(trades); rets = np.array([t["ret"] for t in trades], float)
    es = equity_stats(daily)
    out = dict(trades=n, wins=int((rets > 0).sum()) if n else 0, win_rate=(float((rets > 0).mean()) if n else None),
               mean_net_ret=(float(rets.mean()) if n else None), total_net_usd=float(sum(t["net"] for t in trades)),
               total_gross_usd=float(sum(t["gross"] for t in trades)), total_cost_usd=float(sum(t["cost"] for t in trades)),
               mean_gross_ret=(float(np.mean([t["gross"] / t["notional"] for t in trades])) if n else None))
    out.update({k: v for k, v in es.items() if k != "daily_rets"})
    out["t_trade"] = tstat(rets)
    ct = cluster_t(rets, [t["entry_ts"] for t in trades], L_days) if n else dict(t=None, n_clusters=0)
    out["t_cl"] = ct["t"]; out["n_clusters"] = ct["n_clusters"]
    ts_ = [x for x in (out["t_trade"], out["t_cl"]) if x is not None]
    out["t_gate"] = (min(ts_) if len(ts_) == 2 else None)
    if n >= 3:
        bb = block_bootstrap(rets, [t["entry_ts"] for t in trades], L_days, B=2000, rng=np.random.default_rng(7)); out["boot_ci95_mean"] = bb["ci95"]
    return out, es["daily_rets"]

def daily_diff_stats(daily_a, daily_b, L_days=7):
    """RF-HOLD primary: daily net return difference a - b on matching day stamps"""
    da = dict(daily_a); db = dict(daily_b); keys = sorted(set(da) & set(db))
    if len(keys) < 3: return dict(n_days=len(keys), mean_diff=None, t=None, t_cl=None, t_gate=None)
    ea = np.array([da[k] for k in keys]); eb = np.array([db[k] for k in keys])
    d = (ea[1:] / ea[:-1] - 1) - (eb[1:] / eb[:-1] - 1); ts_ = np.array(keys[1:], np.int64)
    t1 = tstat(d); ct = cluster_t(d, ts_, L_days)
    tg = min(t1, ct["t"]) if (t1 is not None and ct["t"] is not None) else None
    return dict(n_days=len(d), mean_diff=float(d.mean()), t=t1, t_cl=ct["t"], t_gate=tg, diffs=d, ts=ts_)

def matched_random(coins, trades, row_rt, a_ts, b_ts, B, seed, delay=0, regime_strat=False):
    """C1: B random strategies, same entry count, durations permuted, time exit at the open; mean net per trade on notional.
    Eligible = (coin, fill bar g) with fill and exit bars present, g in block, exit before block end. regime_strat: entries drawn from bars whose
    confirmed regime at the signal bar equals the actual entry's (information only)."""
    rng = np.random.default_rng(seed); G = coins[0].G; byname = {c.name: c for c in coins}
    ga = int((a_ts - G[0]) // H); gb = int((b_ts - G[0]) // H)
    dur = np.array([max(1, t["hold_bars"]) for t in trades], int); n = len(dur)
    if n == 0: return np.array([])
    pools = []
    for c in coins:
        gs = np.arange(max(ga, 2), gb)
        ok = c.present[gs] & ~np.isnan(c.o[gs]); pools.append((c, gs[ok]))
    means = np.empty(B)
    for b in range(B):
        d = rng.permutation(dur); tot = 0.0; cnt = 0
        if regime_strat:
            regs = [t.get("regime_at_signal") for t in trades]
        # draw coin by pool size, then bar; reject if exit bar missing/outside -> redraw (bounded)
        sizes = np.array([len(p[1]) for p in pools], float); pc = sizes / sizes.sum(); used = set()
        sides = [t.get("side", "long") for t in trades]
        for k in range(n):
            for _try in range(50):
                ci = rng.choice(len(pools), p=pc); c, gs = pools[ci]
                if regime_strat:
                    gs = gs[c.conf[gs - 1 - delay] == regs[k]]
                    if len(gs) == 0: continue
                g = int(gs[rng.integers(len(gs))]); ge = g + int(d[k])
                if (c.name, g) in used: continue                       # without replacement
                if ge < gb and c.present[ge] and not np.isnan(c.o[ge]):
                    E = c.o[g]; X = c.o[ge]; r = row_rt[c.name] / 2; sg = 1.0 if sides[k] == "long" else -1.0
                    tot += sg * (X / E - 1) - r - r * X / E; cnt += 1; used.add((c.name, g)); break
        means[b] = tot / cnt if cnt else 0.0
    return means

def shuffle_lags(span_bars, B, seed, margin=720):
    rng = np.random.default_rng(seed)
    if span_bars <= 2 * margin: return np.array([], int)
    return rng.integers(margin, span_bars - margin + 1, size=B)

def circ_shift_block(arr, ga, gb, lag):
    """circularly shift arr[ga:gb] by lag inside the block; outside the block unchanged"""
    out = arr.copy(); out[ga:gb] = np.roll(arr[ga:gb], lag); return out

def walk_forward(config_runs, a_ts, b_ts, k=5):
    """config_runs: {name: dict(trades=[...], daily=[(ts,eq)])} all causal over Block A. Anchored WF: pick best daily Sharpe on folds < j, score fold j."""
    edges = [a_ts + (b_ts - a_ts) * i // k for i in range(k + 1)]
    def sharpe_between(daily, lo, hi):
        e = [x for t, x in daily if lo <= t <= hi]
        if len(e) < 5: return -1e9
        e = np.array(e); r = e[1:] / e[:-1] - 1; sd = r.std(ddof=1)
        return r.mean() / sd if sd > 0 else -1e9
    oos = []; folds = []
    for j in range(1, k):
        best = max(config_runs, key=lambda nm: sharpe_between(config_runs[nm]["daily"], edges[0], edges[j]))
        tr = [t for t in config_runs[best]["trades"] if edges[j] <= t["entry_ts"] < edges[j + 1]]
        oos += tr; folds.append(dict(fold=j + 1, chosen=best, trades=len(tr), net_usd=float(sum(t["net"] for t in tr))))
    r = np.array([t["ret"] for t in oos], float)
    return dict(folds=folds, oos_trades=len(oos), oos_mean=(float(r.mean()) if len(r) else None), oos_t=tstat(r),
                pass_=bool(len(r) and r.mean() > 0 and sum(f["net_usd"] > 0 for f in folds) >= 3))

def plateau_verdict(base_t, results):
    """results: list of (name, mean_net, t_gate) for perturbed configs"""
    if not results or base_t is None: return dict(pass_=False, why="no data")
    allpos = all(m is not None and m > 0 for _, m, _ in results)
    ts_ = [t if t is not None else -1e9 for _, _, t in results]; med = float(np.median(ts_))
    return dict(pass_=bool(allpos and med >= 0.5 * base_t), all_mean_positive=allpos, median_t=med, base_t=base_t, n_configs=len(results))
