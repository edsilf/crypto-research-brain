"""HX pooled (multi-coin) layer: equal-sleeve portfolio per config, pooled in-sample permutation (selection-aware), team gates, Holm / DSR / PBO,
plateau selection. coins = {name: dict(o, c, ts, a_end, cs)} where ts = epoch seconds of each bar's OPEN, a_end = index of the first Block B bar
(Block A = bars [0, a_end)), cs = per-side cost. Pure functions on arrays; no file access."""
import math
import numpy as np
import hx_core as H, hx_gates as G
from r2_stats_copy import cluster_t, dsr, pbo_cscv, holm

DAY = 86400


def _span(v, which):
    return (0, v["a_end"]) if which == "A" else (v["a_end"], len(v["ts"]))


def _day_index(coins, which):
    live = [v for v in coins.values() if _span(v, which)[1] > _span(v, which)[0]]
    lo = min(int(v["ts"][_span(v, which)[0]]) for v in live) // DAY
    hi = max(int(v["ts"][_span(v, which)[1] - 1]) for v in live) // DAY
    return lo, hi - lo + 1


def pooled_daily(grid, coins, which="A", cost_mult=1.0, o_c_override=None):
    """K x days matrix: equal-sleeve mean (over coins listed that day) of per-config net bar returns, Block `which` ('A' or 'B').
    o_c_override: {coin: (o, c)} replaced series (permutation); ts and a_end unchanged."""
    lo, nd = _day_index(coins, which); acc = np.zeros((len(grid), nd)); cnt = np.zeros(nd)
    for name, v in coins.items():
        o, c = (o_c_override[name] if o_c_override and name in o_c_override else (v["o"], v["c"]))
        a0, a1 = _span(v, which)
        if a1 <= a0: continue          # coin has no bars in this block
        HK, R, NK = G.grid_net(grid, o, c, cost_mult * v["cs"])   # v['cs'] is cost per side; c_side(rt) = rt/2 -> pass 2*cs
        di = (np.asarray(v["ts"][a0:a1]) // DAY - lo).astype(int)
        acc[:, di] += NK[:, a0:a1]; cnt[di] += 1
    cnt[cnt == 0] = np.nan
    return acc / cnt, cnt


def config_stats(D):
    """per-config pooled Sharpe (annualised), mean daily, over days with at least one coin listed"""
    ok = ~np.isnan(D[0]); X = D[:, ok]; m = X.mean(axis=1); sd = X.std(axis=1, ddof=1)
    return m, np.where(sd > 0, m / sd * math.sqrt(H.BARS_PER_YEAR), 0.0), X


def pooled_perm_p(grid, coins, B=1000, seed=0):
    """selection-aware pooled in-sample permutation (Gate P2): permute every coin's Block A bars independently (Masters bar permutation), re-grid, take the best
    pooled Sharpe across the whole grid; p = (1 + #{perm best >= real best}) / (1 + B)."""
    rng = np.random.default_rng(seed); D, _ = pooled_daily(grid, coins, "A"); _, sh, _ = config_stats(D); real = float(sh.max()); cnt = 0
    for b in range(B):
        ov = {}
        for name, v in coins.items():
            a = v["a_end"]
            if a < 3: continue
            o2, c2 = G.permute_bars(v["o"][:a], v["c"][:a], rng, 0)
            ov[name] = (np.concatenate([o2, v["o"][a:]]), np.concatenate([c2, v["c"][a:]]))
        Dp, _ = pooled_daily(grid, coins, "A", o_c_override=ov); _, shp, _ = config_stats(Dp)
        if float(shp.max()) >= real: cnt += 1
    return dict(p=(1 + cnt) / (1 + B), real_best_sharpe=real, B=B)


def pooled_trades(cfg, coins, which="A", cost_mult=1.0):
    """all trades of one config over Block `which`; entries assigned by entry bar; trades open at the block end are dropped as right-censored and counted"""
    net, ts, coin, side, gross = [], [], [], [], []; cens = 0
    for name, v in coins.items():
        a0, a1 = _span(v, which)
        if a1 <= a0: continue
        hold = G.holds_for(cfg, v["c"]); R = H.bar_returns(v["o"], v["c"])
        t = H.trades(hold, R, cost_mult * v["cs"], a0, a1)
        keep = t["open"] == 0; cens += int((~keep).sum())
        net += list(t["net"][keep]); gross += list(t["gross"][keep]); side += list(t["side"][keep])
        ts += [int(v["ts"][e]) for e in t["entry"][keep]]; coin += [name] * int(keep.sum())
    return dict(net=np.array(net), gross=np.array(gross), ts=np.array(ts, np.int64), coin=np.array(coin), side=np.array(side), censored=cens)


def trade_gate_stats(tr, L_days=14):
    n = len(tr["net"]); x = tr["net"]
    t1 = H.tstat(x); ct = cluster_t(x, tr["ts"], L_days) if n else dict(t=None, n_clusters=0)
    ts_ = [q for q in (t1, ct["t"]) if q is not None]
    return dict(n=n, wins=int((x > 0).sum()) if n else 0, win_rate=float((x > 0).mean()) if n else None, mean_net=float(x.mean()) if n else None,
                total_return_sum=float(x.sum()) if n else None, t_trade=t1, t_cluster=ct["t"], n_clusters=ct["n_clusters"],
                t_gate=(min(ts_) if len(ts_) == 2 else None), censored=tr["censored"])


def plateau_pick(grid, scores, min_pos_share=0.75, rel=0.5):
    """frozen plateau policy. plateau score of a config = mean of `scores` over configs of the same family and side whose grid coordinates differ by <= 1
    in every coordinate (itself included). Pick argmax plateau score. Plateau check: >= min_pos_share of the neighbourhood has score > 0 and the
    neighbourhood median >= rel * chosen config's own score. Returns dict(idx, name, plateau_score, passed, neighbours)."""
    K = len(grid); ps = np.empty(K); nb = []
    for k, g in enumerate(grid):
        ids = [j for j, h in enumerate(grid) if h["fam"] == g["fam"] and h["ls"] == g["ls"] and all(abs(a - b) <= 1 for a, b in zip(g["coord"], h["coord"]))]
        nb.append(ids); ps[k] = float(np.mean(scores[ids]))
    k = int(np.argmax(ps)); ids = nb[k]; s = scores[ids]
    ok = bool((s > 0).mean() >= min_pos_share and (scores[k] <= 0 or np.median(s) >= rel * scores[k]))
    return dict(idx=k, name=grid[k]["name"], plateau_score=float(ps[k]), own_score=float(scores[k]), passed=ok, neighbours=[grid[j]["name"] for j in ids])


def family_block_a(grid, coins, n_trials_cum, B=1000, seed=0, S_pbo=16):
    """everything the family-level Block A step needs, in one place: pooled grid Sharpes, pooled permutation p, DSR of the plateau pick at n_trials_cum,
    PBO (CSCV on the pooled daily series of the whole grid), plateau pick, per-trade gate stats for the pick at pass/fail and 2x cost."""
    D, cnt = pooled_daily(grid, coins, "A"); m, sh, X = config_stats(D)
    pick = plateau_pick(grid, sh)
    perm = pooled_perm_p(grid, coins, B, seed)
    k = pick["idx"]; x = X[k]
    sd_all = X.std(axis=1, ddof=1); sr_daily = np.where(sd_all > 0, m / np.where(sd_all > 0, sd_all, 1.0), 0.0)
    var_sr = float(np.var(sr_daily, ddof=1)) if len(grid) > 1 else 0.0     # variance of the non-annualised Sharpe across this family's grid
    d = dsr(x, n_trials_cum, var_sr if np.isfinite(var_sr) else 0.0)
    pb = pbo_cscv(X.T, S_pbo) if X.shape[1] >= S_pbo * 5 else dict(pbo=None, note="too few days")
    t1 = trade_gate_stats(pooled_trades(grid[k], coins, "A", 1.0)); t2 = pooled_trades(grid[k], coins, "A", 2.0)
    return dict(pick=pick, perm=perm, dsr=d, pbo=pb, trades_pf=t1, mean_net_2x=(float(t2["net"].mean()) if len(t2["net"]) else None),
                grid_sharpes={g["name"]: float(s) for g, s in zip(grid, sh)})


def team_gates(block, holm_p=None, dsr_v=None, pbo_v=None, ctrl_p=None, n_min=100, t_min=3.0):
    """frozen team bar for one family on one block. block = trade_gate_stats dict (+ 'mean_net_2x'). Missing value -> False. Returns dict + 'passed'."""
    g = {}
    g["T1_n>=100"] = block.get("n", 0) >= n_min
    g["T2_t>3"] = block.get("t_gate") is not None and block["t_gate"] > t_min
    g["T3_net>0_pf_and_2x"] = bool(block.get("mean_net") is not None and block["mean_net"] > 0 and block.get("mean_net_2x") is not None and block["mean_net_2x"] > 0)
    if holm_p is not None: g["T4_holm<0.05"] = holm_p < 0.05
    if dsr_v is not None: g["T5_dsr>=0.95"] = dsr_v >= 0.95
    if pbo_v is not None: g["T6_pbo<=0.5"] = pbo_v <= 0.5
    if ctrl_p is not None: g["T7_timing_control_p<=0.05"] = ctrl_p <= 0.05
    g["passed"] = all(g.values()); return g


def pooled_circ_shift_p(cfg, coins, which, n=200, seed=0, margin=30):
    """pooled timing control: every coin's realised position path of `cfg` is rolled circularly inside the block by its own random lag (>= margin bars);
    statistic = annualised Sharpe of the equal-sleeve daily series; p = (1 + #{shifted >= actual}) / (1 + n)."""
    rng = np.random.default_rng(seed); lo, nd = _day_index(coins, which); paths = {}
    for name, v in coins.items():
        a0, a1 = _span(v, which)
        if a1 - a0 <= 2 * margin: continue
        hold = G.holds_for(cfg, v["c"]); R = H.bar_returns(v["o"], v["c"]); paths[name] = (hold[a0:a1], R[a0:a1], (np.asarray(v["ts"][a0:a1]) // DAY - lo).astype(int), v["cs"])
    def sharpe_of(hs):
        acc = np.zeros(nd); cnt = np.zeros(nd)
        for name, (h0, Rb, di, cs) in paths.items():
            h = hs[name]; acc[di] += H.bar_net(h, Rb, cs); cnt[di] += 1
        ok = cnt > 0; x = acc[ok] / cnt[ok]; sd = x.std(ddof=1)
        return float(x.mean() / sd * math.sqrt(H.BARS_PER_YEAR)) if sd > 0 else 0.0
    act = sharpe_of({k: p[0] for k, p in paths.items()}); c = 0
    for _ in range(n):
        hs = {}
        for k, p in paths.items():
            L = len(p[0]); hs[k] = np.roll(p[0], int(rng.integers(margin, L - margin + 1)))
        if sharpe_of(hs) >= act: c += 1
    return dict(p=(1 + c) / (1 + n), actual_sharpe=act, n=n)


def buy_and_hold_pooled(coins, which, cost_mult=1.0):
    """equal-sleeve buy-and-hold baseline over the block: each listed coin held from its first bar of the block, one entry and one exit cost, same cost rule."""
    lo, nd = _day_index(coins, which); acc = np.zeros(nd); cnt = np.zeros(nd)
    for name, v in coins.items():
        a0, a1 = _span(v, which)
        if a1 <= a0: continue
        hold = np.zeros(len(v["c"])); hold[a0:a1] = 1.0; R = H.bar_returns(v["o"], v["c"])
        net = H.bar_net(hold, R, cost_mult * v["cs"])[a0:a1]
        di = (np.asarray(v["ts"][a0:a1]) // DAY - lo).astype(int); acc[di] += net; cnt[di] += 1
    ok = cnt > 0; x = acc[ok] / cnt[ok]
    return dict(sharpe=H.sharpe_ann(x), total_return=H.total_return(x), max_dd=H.max_drawdown(x), days=int(ok.sum()))
