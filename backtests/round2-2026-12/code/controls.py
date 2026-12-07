"""Round 2 controls (replaces controls_stub.py). PREREG 7.6, 8.1, variant files, Amendment 2 D2. Each control builds a signal list for the SAME engine; seeds per section 7.6.
All draws are over signal construction only; outcomes come from engine.run_book."""
import numpy as np
import common_v2 as C
from engine import Sig
import variants as V

def rng_for(block_i, var_i, ctrl_i): return np.random.default_rng(20261204 + 100000 * block_i + 1000 * var_i + ctrl_i)

def eligible_bars(mkt, coin, tf, kind, block):
    df = mkt.native(coin, tf); elig = C.eligible_from(df, V.WARM[kind][tf], tf)
    atr = C.atr_wilder(df.h.values, df.l.values, df.c.values, 14)
    pos = C.block_slice(df, elig, block); pos = pos[~np.isnan(atr[pos])]
    return df, atr, pos

def _mk(coin, tf, df, atr, p, tag, frac=None, hold=None):
    kw = dict(hold_s=C.MAXHOLD[tf] * C.BAR[tf] if hold is None else hold, cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=tag)
    if frac is not None: return Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", stop_frac=frac[0], tgt_frac=frac[1], **kw)
    return Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), **kw)

def raw_counts(sigs, block_bounds):
    """per-coin raw signal count inside the block (by due time)"""
    t0, t1 = block_bounds; d = {}
    for s in sigs:
        if t0 <= s.t_sig < t1: d[s.coin] = d.get(s.coin, 0) + 1
    return d

def matched_random_entry(mkt, tf, kind, block, counts, rng, frac_by_coin=None, tag="rand"):
    """per coin draw `counts[coin]` bars uniformly without replacement among the eligible native bars of the block (long, market). frac_by_coin: for F, list of (stop_frac,tgt_frac,hold_s) of the replaced Fib trades."""
    out = []
    for coin, n in counts.items():
        df, atr, pos = eligible_bars(mkt, coin, tf, kind, block)
        if n == 0 or len(pos) == 0: continue
        pick = rng.choice(pos, size=min(n, len(pos)), replace=False)
        for j, p in enumerate(sorted(pick)):
            if frac_by_coin is not None:
                sf, tf_, hs = frac_by_coin[coin][j % len(frac_by_coin[coin])]
                out.append(_mk(coin, tf, df, atr, p, tag, frac=(sf, tf_), hold=hs))
            else: out.append(_mk(coin, tf, df, atr, p, tag))
    return out

def circular_shift(mkt, tf, kind, block, sigs, rng, tag="shift", frac_by_sig=None):
    """shift each coin's signal bars circularly within the coin's eligible block span by one random offset per coin (spacing preserved). sigs: market signals of the variant (due times). For F pass frac_by_sig = {id(sig): (stop_frac,tgt_frac,hold_s)} built from the Fib trades."""
    out = []; by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s)
    for coin, ss in by.items():
        df, atr, pos = eligible_bars(mkt, coin, tf, kind, block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}      # due time -> index into eligible positions
        off = int(rng.integers(1, max(len(pos), 2)))
        for s in ss:
            k = idx.get(s.t_sig)
            if k is None: continue
            p = pos[(k + off) % len(pos)]
            if frac_by_sig is not None:
                sf, tf_, hs = frac_by_sig[id(s)]; out.append(_mk(coin, tf, df, atr, p, tag, frac=(sf, tf_), hold=hs))
            else: out.append(_mk(coin, tf, df, atr, p, tag))
    return out

def phi_placebo_rho(rng, phi=1.6180339887):
    while True:
        r = rng.uniform(1.30, 2.00)
        if not (0.97 * phi <= r <= 1.03 * phi): return r

def fib_level_placebo_fn(rng):
    """r per (coin, leg) drawn uniformly from {0.45, 0.4525 ... 0.75} excluding [0.598, 0.638]; memoised so one draw assigns each leg one r."""
    grid = np.round(np.arange(0.45, 0.75 + 1e-9, 0.0025), 4); grid = grid[(grid < 0.598) | (grid > 0.638)]; memo = {}
    def fn(coin, i):
        k = (coin, i)
        if k not in memo: memo[k] = float(rng.choice(grid))
        return memo[k]
    return fn

def vol_matched_entry(mkt, tf, block, pulse_sigs, rng, tag="volmatch"):
    """P: replace every raw pulse-buy by a random eligible bar of the same coin whose trailing ATR14/close decile (cut points computed WITHIN the block, per coin: Amendment 2 D2) equals the pulse bar's."""
    out = []; by = {}
    for s in pulse_sigs: by.setdefault(s.coin, []).append(s)
    for coin, ss in by.items():
        df, atr, pos = eligible_bars(mkt, coin, tf, "P", block)
        if len(pos) < 10: continue
        rel = atr[pos] / df.c.values[pos]; cuts = np.quantile(rel, np.linspace(0.1, 0.9, 9)); dec = np.searchsorted(cuts, rel, side="right")
        due = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}
        for s in ss:
            k = due.get(s.t_sig)
            if k is None: continue
            cand = np.flatnonzero(dec == dec[k]); j = pos[int(rng.choice(cand))]
            out.append(_mk(coin, tf, df, atr, j, tag))
    return out

def time_shifted_pulse(mkt, tf, block, pulse_sigs, rng, tag="tshift"):
    """P placebo: each coin's pulse bars shifted by one whole-day offset in {+-1..+-30}, wrapped inside the coin's eligible block span."""
    out = []; by = {}
    for s in pulse_sigs: by.setdefault(s.coin, []).append(s)
    per_day = {"4h": 6, "1d": 1}[tf]
    for coin, ss in by.items():
        df, atr, pos = eligible_bars(mkt, coin, tf, "P", block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}
        d = int(rng.integers(1, 31)) * (1 if rng.random() < 0.5 else -1); off = d * per_day
        for s in ss:
            k = idx.get(s.t_sig)
            if k is None: continue
            out.append(_mk(coin, tf, df, atr, pos[(k + off) % len(pos)], tag))
    return out
