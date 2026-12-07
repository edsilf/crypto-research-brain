"""Round 2 statistics (replaces stats_stub.py). PREREG section 7 + Amendment 2 D4/D5. Pure functions; no data access."""
import itertools, math
import numpy as np
from scipy import stats as sps

def cluster_t(x, t_entry, L_days):
    """cluster-robust t of mean(x) vs 0; clusters = epoch-aligned calendar blocks of L_days of entry time. Returns dict(t, mean, se, n, n_clusters)."""
    x = np.asarray(x, float); n = len(x)
    if n == 0: return dict(t=None, mean=None, se=None, n=0, n_clusters=0)
    cid = (np.asarray(t_entry, np.int64) // int(L_days * 86400)); u, inv = np.unique(cid, return_inverse=True)
    m = x.mean(); dev = x - m
    s = np.bincount(inv, weights=dev); se = math.sqrt((s ** 2).sum()) / n
    return dict(t=(m / se if se > 0 else None), mean=float(m), se=float(se), n=n, n_clusters=int(len(u)))

def block_bootstrap(x, t_entry, L_days, B=10000, rng=None):
    """resample whole clusters with replacement. Returns dict(ci95=(lo,hi), p_one_sided_le0, boot_mean_sd, n_clusters)."""
    rng = rng or np.random.default_rng(0); x = np.asarray(x, float)
    if len(x) == 0: return dict(ci95=(None, None), p_le0=None, sd=None, n_clusters=0)
    cid = (np.asarray(t_entry, np.int64) // int(L_days * 86400)); u, inv = np.unique(cid, return_inverse=True)
    G = len(u); sums = np.bincount(inv, weights=x); cnt = np.bincount(inv).astype(float)
    idx = rng.integers(0, G, size=(B, G)); m = sums[idx].sum(axis=1) / cnt[idx].sum(axis=1)
    return dict(ci95=(float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))), p_le0=float((1 + (m <= 0).sum()) / (B + 1)), sd=float(m.std(ddof=1)), n_clusters=int(G))

def dsr(r, n_trials, var_sr):
    """Deflated Sharpe ratio (Bailey & Lopez de Prado). r = daily returns (non-annualised SR). var_sr = variance of Sharpe estimates across trials. n_trials=1 -> SR0=0."""
    r = np.asarray(r, float); T = len(r)
    if T < 3 or r.std(ddof=1) == 0: return dict(dsr=None, sr=None, sr0=None, T=T)
    sr = r.mean() / r.std(ddof=1); sk = sps.skew(r); ku = sps.kurtosis(r, fisher=False)
    g = 0.5772156649015329; N = n_trials
    sr0 = 0.0 if N <= 1 else math.sqrt(max(var_sr, 0.0)) * ((1 - g) * sps.norm.ppf(1 - 1 / N) + g * sps.norm.ppf(1 - 1 / (N * math.e)))
    den = 1 - sk * sr + (ku - 1) / 4 * sr ** 2
    if den <= 0: return dict(dsr=None, sr=float(sr), sr0=float(sr0), T=T)
    return dict(dsr=float(sps.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(den))), sr=float(sr), sr0=float(sr0), T=T, skew=float(sk), kurt=float(ku))

def pbo_cscv(M, S=16):
    """PBO via CSCV over the columns of M (T days x K series); S contiguous equal blocks (remainder dropped from the start); all C(S,S/2) splits; metric = daily Sharpe."""
    M = np.asarray(M, float); T, K = M.shape; bl = T // S; M = M[T - bl * S:]
    blocks = M.reshape(S, bl, K); n = np.full(S, bl, float)
    s1 = blocks.sum(axis=1); s2 = (blocks ** 2).sum(axis=1)                 # S x K
    combos = np.array([[1.0 if i in c else 0.0 for i in range(S)] for c in itertools.combinations(range(S), S // 2)])
    def sharpe(sel):
        nn = sel @ n; m = (sel @ s1) / nn[:, None]; v = (sel @ s2) / nn[:, None] - m ** 2; v = v * nn[:, None] / (nn[:, None] - 1)
        with np.errstate(invalid="ignore", divide="ignore"): sh = m / np.sqrt(v)
        return np.where(np.isfinite(sh), sh, 0.0)
    IS = sharpe(combos); OOS = sharpe(1 - combos)
    best = IS.argmax(axis=1); oos_best = OOS[np.arange(len(best)), best]
    rank = (OOS < oos_best[:, None]).sum(axis=1) + 1 + 0.5 * ((OOS == oos_best[:, None]).sum(axis=1) - 1)   # 1 = worst .. K = best (ties averaged)
    w = rank / (K + 1); logit = np.log(w / (1 - w))
    return dict(pbo=float((logit <= 0).mean()), n_splits=int(len(combos)), K=K, S=S, median_logit=float(np.median(logit)))

def holm(pvals, m):
    """Holm-Bonferroni adjusted p-values at family size m: the observed p-values are padded with (m - len) reserved slots at p=1. Returns adjusted list (same order). Zero-trade variants must be passed as p=1."""
    p = np.asarray(pvals, float); k = len(p)
    if m < k: raise ValueError("m < number of observed p-values")
    order = np.argsort(p); adj = np.empty(k); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * p[i]); adj[i] = min(run, 1.0)
    return adj.tolist()

def perm_p(obs_mean, ctrl_means):
    """one-sided (1 + #{control >= observed}) / (1 + draws). obs_mean None (zero trades) -> 1.0. A control with zero trades must be passed as mean 0."""
    if obs_mean is None: return 1.0
    c = np.asarray(ctrl_means, float); return float((1 + (c >= obs_mean).sum()) / (1 + len(c)))

def perm_p_le(obs, ctrl):
    """one-sided p that control <= observed (veto: D as negative as observed)."""
    c = np.asarray(ctrl, float); return float((1 + (c <= obs).sum()) / (1 + len(c)))

def gates(block):
    """G1..G6 booleans from a dict: n, t, mean_pf, mean_2x, p_holm12, ctrl_ps (dict name->p), dsr76. Missing values -> False. Returns dict + passed."""
    g = {}
    g["G1_n>=100"] = block.get("n", 0) >= 100
    g["G2_t>3"] = block.get("t") is not None and block["t"] > 3
    g["G3_net>0_pf_and_2x"] = (block.get("mean_pf") is not None and block["mean_pf"] > 0 and block.get("mean_2x") is not None and block["mean_2x"] > 0)
    g["G4_holm12<0.05"] = block.get("p_holm12") is not None and block["p_holm12"] < 0.05
    cp = block.get("ctrl_ps") or {}
    g["G5_controls<=0.05"] = len(cp) > 0 and all(v is not None and v <= 0.05 for v in cp.values())
    g["G6_dsr76>=0.95"] = block.get("dsr76") is not None and block["dsr76"] >= 0.95
    g["passed"] = all(g.values()); return g
