"""DSR, PBO (CSCV) and the verdict. Nothing here approves anything; verdict is pass/fail/pending/BLOCKED vs the bar."""
import math, itertools
from statistics import NormalDist
N = NormalDist()
EULER = 0.5772156649

def _moments(r):
    n = len(r); m = sum(r) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in r) / (n - 1))
    if sd == 0: return m, sd, 0.0, 3.0
    sk = sum(((x - m) / sd) ** 3 for x in r) / n
    ku = sum(((x - m) / sd) ** 4 for x in r) / n
    return m, sd, sk, ku

def dsr(rets, n_trials, trial_srs):
    """Deflated Sharpe Ratio (Bailey & Lopez de Prado 2014) on per-trade returns; null below 30 closed trades.
    Variance of SR across trials = sample variance of per-trade SRs of registered methods with >=30 trades if >=2,
    else the sampling variance of this SR, (1 + SR^2/2)/(T-1)."""
    T = len(rets)
    if T < 30 or n_trials < 1: return None, "needs 30+ closed trades"
    m, sd, sk, ku = _moments(rets)
    if sd == 0: return None, "zero variance"
    sr = m / sd
    srs = [x for x in trial_srs if x is not None]
    if len(srs) >= 2:
        mu = sum(srs) / len(srs); var = sum((x - mu) ** 2 for x in srs) / (len(srs) - 1); vsrc = "cross-trial"
    else:
        var = (1 + 0.5 * sr * sr) / (T - 1); vsrc = "sampling variance (fewer than 2 trials with 30+ trades)"
    N_ = max(n_trials, 2)
    sr0 = math.sqrt(var) * ((1 - EULER) * N.inv_cdf(1 - 1 / N_) + EULER * N.inv_cdf(1 - 1 / (N_ * math.e)))
    den = math.sqrt(max(1e-12, 1 - sk * sr + (ku - 1) / 4 * sr * sr))
    return N.cdf((sr - sr0) * math.sqrt(T - 1) / den), vsrc

def pbo(series, S=8, min_len=64):
    """CSCV probability of backtest overfitting across methods. series: name -> list of per-run returns aligned by run.
    Returns None unless >= 2 methods and >= min_len aligned runs."""
    names = [k for k, v in series.items() if v]
    if len(names) < 2: return None
    L = min(len(series[k]) for k in names)
    if L < min_len: return None
    M = [[series[k][-L + t] for k in names] for t in range(L)]
    blk = L // S; blocks = [list(range(i * blk, (i + 1) * blk)) for i in range(S)]
    def perf(rows, j):
        x = [M[t][j] for t in rows]; m = sum(x) / len(x)
        sd = math.sqrt(sum((a - m) ** 2 for a in x) / max(1, len(x) - 1))
        return m / sd if sd else 0.0
    lam = []
    for comb in itertools.combinations(range(S), S // 2):
        IS = [t for b in comb for t in blocks[b]]; OOS = [t for b in range(S) if b not in comb for t in blocks[b]]
        isp = [perf(IS, j) for j in range(len(names))]; best = max(range(len(names)), key=lambda j: isp[j])
        oos = [perf(OOS, j) for j in range(len(names))]
        rank = sum(1 for v in oos if v <= oos[best]) / (len(names) + 1)
        rank = min(max(rank, 1e-6), 1 - 1e-6)
        lam.append(math.log(rank / (1 - rank)))
    return sum(1 for l in lam if l <= 0) / len(lam)

REQUIRED = ["method", "category", "status", "test_window", "trade_count", "win_rate", "total_return_pct",
            "max_drawdown_pct", "sharpe", "t_stat", "baseline_return_pct", "random_control_return_pct", "holdout_pass",
            "equity_curve", "venue", "cost_model", "dsr", "pbo", "n_trials", "cost_passfail", "cost_sensitivity"]

def _gt(a, b):
    return a is not None and b is not None and a > b

def verdict(r, days_paper, measurable_reasons):
    missing = [k for k in REQUIRED if k not in r]
    blocked = []
    if missing: blocked.append("missing fields: " + ", ".join(missing))
    blocked += measurable_reasons
    if blocked: return "BLOCKED", blocked
    n = r["trade_count"] or 0
    if n < 100: return "pending", []
    ok = (r["t_stat"] is not None and r["t_stat"] > 3 and r["total_return_pct"] is not None
          and r["baseline_return_pct"] is not None and r["total_return_pct"] > r["baseline_return_pct"]
          and r["random_control_return_pct"] is not None and r["total_return_pct"] > r["random_control_return_pct"]
          and r["dsr"] is not None and r["dsr"] >= 0.95
          and _gt(r.get("total_return_pct_2x"), 0.0)
          and _gt(r.get("total_return_pct_2x"), r["cost_passfail"]["at_2x"]["baseline_return_pct"])
          and _gt(r.get("total_return_pct_2x"), r["cost_passfail"]["at_2x"]["random_control_return_pct"]))
    if ok and days_paper >= 30: return "pass", []
    if ok: return "pending", []
    return "fail", []
