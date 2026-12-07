"""Data-level random-phase (Theiler) surrogate DIAGNOSTIC for the WINTER-CYCLE variants (PREREG sec 9.5). Reported, not a gate.
Per coin and contiguous run of daily bars: log returns -> FFT -> uniformly random phases (DC and Nyquist kept) -> inverse FFT: same power spectrum
and mean return, phase structure destroyed. Wick sizes and volume are the real ones in the real order. The statistic is a daily signal-level mean
net return (next open fill, 5% stop on daily lows, exit at the open hold bars later, pass/fail cost), identical on real and surrogate data."""
import wc_common as WCC
import numpy as np, pandas as pd
import wc_signals as G
C, R4 = WCC.C, WCC.R4

class DailyMarket:
    def __init__(self, frames): self._f = frames; self.coins = sorted(frames)
    def native(self, coin, tf):
        assert tf == "1d"; return self._f[coin]

def surrogate_frame(df, rng):
    c = df.c.values.astype(float); o = df.o.values; h = df.h.values; l = df.l.values
    out = df.copy(); cs = np.full(len(c), np.nan)
    for s0, s1 in R4.segments(~np.isnan(c)):
        if s1 - s0 < 3: cs[s0:s1] = c[s0:s1]; continue
        r = np.diff(np.log(c[s0:s1])); F = np.fft.rfft(r); ph = rng.uniform(0, 2 * np.pi, len(F)); ph[0] = 0
        if len(r) % 2 == 0: ph[-1] = 0
        rs = np.fft.irfft(np.abs(F) * np.exp(1j * ph), n=len(r))
        rs = rs - rs.mean() + r.mean()
        cs[s0:s1] = c[s0] * np.exp(np.concatenate([[0.0], np.cumsum(rs)]))
    with np.errstate(invalid="ignore", divide="ignore"):
        up = np.log(h / np.maximum(o, c)); dn = np.log(np.minimum(o, c) / l)
    os_ = np.concatenate([[cs[0]], cs[:-1]]); os_ = np.where(np.isnan(os_), cs, os_)
    out["c"] = cs; out["o"] = os_; out["h"] = np.maximum(os_, cs) * np.exp(np.nan_to_num(up)); out["l"] = np.minimum(os_, cs) * np.exp(-np.nan_to_num(dn))
    return out

def daily_stat(frames, sigpos, cost, block_mask_fn):
    """mean net per signal over all coins (no cap, no book). sigpos: coin -> (pos, hold). Entry open[p+1]; stop 5% (daily low, stop first); else exit open[p+1+hold]."""
    x = []
    for coin, (pos, hold) in sigpos.items():
        df = frames[coin]; o, l = df.o.values, df.l.values; rt = cost.rt(coin, "pf"); n = len(o)
        for p, hd in zip(pos, hold):
            if not block_mask_fn(df, p): continue
            i0 = p + 1; i1 = p + 1 + int(hd)
            if i1 >= n or np.isnan(o[i0]) or np.isnan(o[i1]): continue
            e = o[i0]; st = e * (1 - G.STOP); seg = l[i0:i1]
            if np.isnan(seg).any(): continue
            hit = np.flatnonzero(seg <= st)
            px = (min(o[i0 + hit[0]], st) if hit[0] > 0 else st) if len(hit) else o[i1]
            x.append(px / e - 1 - rt)
    return (float(np.mean(x)) if x else 0.0), len(x)

def block_fn(block):
    def f(df, p):
        close = df.index.values[p] + 86400
        return close < C.TRAIN_END_EXCL if block == "train" else (close >= C.TRAIN_END_EXCL and close <= C.END_EXCL)
    return f

def run(mkt, name, block, cost, B=200, seed=None):
    frames = {c: mkt.native(c, "1d") for c in mkt.coins}; bf = block_fn(block)
    real = {c: G.wc_cond(mkt, c, name)[1:] for c in mkt.coins}; obs, n_obs = daily_stat(frames, real, cost, bf)
    rng = np.random.default_rng(seed); vals = []
    for _ in range(B):
        fr = {c: surrogate_frame(frames[c], rng) for c in mkt.coins}; dm = DailyMarket(fr)
        sp = {c: G.wc_cond(dm, c, name)[1:] for c in dm.coins}; vals.append(daily_stat(fr, sp, cost, bf)[0])
    vals = np.array(vals)
    return dict(obs=obs, n_obs=n_obs, B=B, p=float((1 + (vals >= obs).sum()) / (1 + B)), surr_mean=float(vals.mean()), label="diagnostic, not a gate")
