"""Holm (padded to family size m), shuffled-timing control, DSR. Holm and DSR formulas copied from round2-2026-12/code/stats.py."""
import math, numpy as np
from scipy import stats as sps
def holm(pvals, m):
    p = np.asarray(pvals, float); k = len(p)
    if m < k: raise ValueError("m < number of observed p-values")
    order = np.argsort(p); adj = np.empty(k); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * p[i]); adj[i] = min(run, 1.0)
    return adj.tolist()
def dsr(r, n_trials, var_sr):
    r = np.asarray(r, float); T = len(r)
    if T < 3 or r.std(ddof=1) == 0: return dict(dsr=None, sr=None, sr0=None, T=T)
    sr = r.mean() / r.std(ddof=1); sk = sps.skew(r); ku = sps.kurtosis(r, fisher=False); g = 0.5772156649015329; N = n_trials
    sr0 = 0.0 if N <= 1 else math.sqrt(max(var_sr, 0.0)) * ((1 - g) * sps.norm.ppf(1 - 1 / N) + g * sps.norm.ppf(1 - 1 / (N * math.e)))
    den = 1 - sk * sr + (ku - 1) / 4 * sr ** 2
    if den <= 0: return dict(dsr=None, sr=float(sr), sr0=float(sr0), T=T)
    return dict(dsr=float(sps.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(den))), sr=float(sr), sr0=float(sr0), T=T)
def shuffled_timing_p(ev, seg_idx_by_day, outcome, gap_dec, B=2000, seed=11, worse="low"):
    """SHUFFLED TIMING control: flag times permuted within the same UTC day, preserving the number of declustered flags per day and the declustering gap (>= gap_dec decisions apart).
    ev = declustered event decision indices; seg_idx_by_day = {day: sorted array of eligible decision indices of the segment on that day}. Returns (p, mean of draws, n_days_unplaceable).
    p = (1 + #draws as bad as observed) / (B + 1); worse='low' counts draw mean <= observed mean."""
    rng = np.random.default_rng(seed); obs = float(np.nanmean(outcome[ev])); days = {}
    for i in ev:
        for d, ix in seg_idx_by_day.items():
            pass
    # count flags per day (map event -> day via searchsorted on day boundaries)
    keys = sorted(seg_idx_by_day); counts = {}; owner = {}
    for d in keys: 
        a = seg_idx_by_day[d]; 
        if len(a): owner[d] = (a[0], a[-1])
    for i in ev:
        for d, (lo, hi) in owner.items():
            if lo <= i <= hi: counts[d] = counts.get(d, 0) + 1; break
    res = np.zeros(B); tot = 0; bad = 0
    for d, k in counts.items():
        a = seg_idx_by_day[d]; n = len(a); kk = k
        while kk > 1 and n - (kk - 1) * (gap_dec - 1) < kk: kk -= 1
        if kk < k: bad += 1
        top = n - (kk - 1) * (gap_dec - 1)
        for b in range(B):
            q = np.sort(rng.choice(top, kk, replace=False)) if kk > 0 else np.array([], int)
            pos = q + np.arange(kk) * (gap_dec - 1); res[b] += np.nansum(outcome[a[pos]])
        tot += kk
    if tot == 0: return float("nan"), float("nan"), bad
    res /= tot
    p = (1 + (res <= obs).sum()) / (B + 1) if worse == "low" else (1 + (res >= obs).sum()) / (B + 1)
    return float(p), float(res.mean()), bad
