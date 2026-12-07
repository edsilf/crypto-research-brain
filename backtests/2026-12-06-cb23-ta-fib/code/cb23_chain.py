"""CB-23 four-gate chain on a set grid (per coin) and the T4 pooled OHLCV-permutation p of a primary. Configs that need 1h bars (VR 'ny', FIB 1h-resolved) cannot be
permuted consistently and are not part of the permuted-grid chain (they stay in counts, DSR and PBO); this is stated in every results.md."""
import sys
sys.dont_write_bytecode = True
import numpy as np
import cb23_study as S, cb23_sets as X, hx_event as E, cb23_gates as GP

def needs_1h(set_, cfg): return (set_ == "VR" and cfg.get("day") == "ny") or (set_ == "FIB" and cfg.get("res") == "1h")

def chain_cfgs(set_, grid): return [c for c in grid if not needs_1h(set_, c)]

def single_grid_fn(set_, cfgs, coin):
    def fn(bars, cs):
        S.clear_caches(); out = []
        for cfg in cfgs:
            rows, b = S.rows_cfg(set_, cfg, {coin: bars}, None, coins=(coin,))[coin]
            out.append(E.rows_net(rows, bars["c"], cs))
        return np.vstack(out)
    return fn

def pair_grid_fn(cfgs, coin, partner):
    def fn(bars, pbars, cs):
        S.clear_caches(); dd = {coin: bars, partner: pbars}; out = []
        for cfg in cfgs:
            rows, b = S.rows_cfg("DOW", cfg, dd, None, coins=(coin,))[coin]
            out.append(S.daily_net(rows, b, bars, cs))
        return np.vstack(out)
    return fn

def run_chain(set_, grid, dd, coin, cs, W=E.W_DEFAULT, B2=2000, B4=2000, seed=0, run_all=False):
    cfgs = chain_cfgs(set_, grid); names = [str(sorted(c.items())) for c in cfgs]
    if set_ == "DOW":
        partner = "ETH" if coin == "BTC" else "BTC"; al = X.align(dd)
        r = GP.four_gates_pair(pair_grid_fn(cfgs, coin, partner), names, al[coin], al[partner], cs, W=W, B2=B2, B4=B4, seed=seed, run_all=run_all)
    else:
        r = E.four_gates_event(single_grid_fn(set_, cfgs, coin), names, dd[coin], cs, W=W, B2=B2, B4=B4, seed=seed, run_all=run_all)
    r["n_cfgs_in_chain"] = len(cfgs); return r

def pooled_mean(set_, cfg, dd, d1h, cs_map, t0, t1):
    S.clear_caches(); rc = S.rows_cfg(set_, cfg, dd, d1h); trs = [S.trades_in(rows, b, cs_map[c], t0, t1) for c, (rows, b) in rc.items()]
    x = np.concatenate([t["net"] for t in trs]); return (float(x.mean()) if len(x) else 0.0), len(x)

def primary_perm_p(set_, cfg, dd, d1h, cs_map, t0, t1, B=1000, seed=0):
    """T4: pooled OHLCV-permutation p. Each coin permuted independently (DOW: one index pair on the aligned bars), first bar fixed, rule re-run, pooled net mean per trade."""
    real, n_real = pooled_mean(set_, cfg, dd, d1h, cs_map, t0, t1); rng = np.random.default_rng(seed); cnt = 0; coins = list(dd)
    for _ in range(B):
        if set_ == "DOW":
            al = X.align(dd); pg, pi = E.make_perm(len(al[coins[0]]["c"]), 0, rng); d2 = {c: E.apply_perm(al[c], pg, pi, 0) for c in coins}
        else:
            d2 = {c: E.permute_ohlcv(dd[c], rng, 0) for c in coins}
        m, _ = pooled_mean(set_, cfg, d2, d1h, cs_map, t0, t1)
        if m >= real: cnt += 1
    return dict(p=(1 + cnt) / (1 + B), real_mean=real, n_real=n_real, B=B)
