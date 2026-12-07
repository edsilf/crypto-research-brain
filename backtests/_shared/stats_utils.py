import numpy as np, pandas as pd, json, os, datetime as dt
from scipy import stats

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"), float("nan"))
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)

def confusion(flag, pos):
    flag = np.asarray(flag, bool); pos = np.asarray(pos, bool)
    tp = int((flag & pos).sum()); fp = int((flag & ~pos).sum()); fn = int((~flag & pos).sum()); tn = int((~flag & ~pos).sum())
    prec = tp / (tp + fp) if tp + fp else float("nan"); rec = tp / (tp + fn) if tp + fn else float("nan")
    fpr = fp / (fp + tn) if fp + tn else float("nan")
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, precision=prec, recall=rec, fpr=fpr, base_rate=(tp + fn) / max(1, len(pos)), flagged=tp + fp)

def lift_ci(flag, pos, z=1.96):
    """risk ratio P(pos|flag)/P(pos|~flag) with log-RR normal CI."""
    c = confusion(flag, pos); a, b, cc, d = c["tp"], c["fp"], c["fn"], c["tn"]
    if a + b == 0 or cc + d == 0 or a == 0 or cc == 0: return (float("nan"),) * 3
    rr = (a / (a + b)) / (cc / (cc + d)); se = np.sqrt(1 / a - 1 / (a + b) + 1 / cc - 1 / (cc + d))
    return rr, rr * np.exp(-z * se), rr * np.exp(z * se)

def mantel_haenszel(flag, pos, strata, z=1.96):
    flag = np.asarray(flag, bool); pos = np.asarray(pos, bool); s = pd.Series(strata).reset_index(drop=True)
    num = den = 0.0; P = Q = R = S = 0.0
    for _, idx in s.groupby(s).groups.items():
        f = flag[idx]; p = pos[idx]; n = len(idx)
        a = (f & p).sum(); b = (f & ~p).sum(); c = (~f & p).sum(); d = (~f & ~p).sum()
        r_ = a * d / n; s_ = b * c / n
        num += r_; den += s_
        p_ = (a + d) / n; q_ = (b + c) / n
        P += p_ * r_; Q += p_ * s_ + q_ * r_; R += q_ * s_; 
    if num == 0 or den == 0: return (float("nan"),) * 3
    OR = num / den
    var = P / (2 * num ** 2) + Q / (2 * num * den) + R / (2 * den ** 2)
    se = np.sqrt(var)
    return OR, OR * np.exp(-z * se), OR * np.exp(z * se)

def net_multiple(r, c):
    return (1 + np.asarray(r, float)) * (1 - c) / (1 + c)

def day_block_bootstrap_diff(values, flag, days, B=2000, seed=1):
    """CI of mean(values[~flag]) - mean(values[all]) with resampling of whole days."""
    rng = np.random.default_rng(seed)
    v = np.asarray(values, float); f = np.asarray(flag, bool); d = pd.Series(days).reset_index(drop=True)
    groups = [np.where(d.values == k)[0] for k in d.unique()]
    out = []
    for _ in range(B):
        pick = rng.integers(0, len(groups), len(groups)); idx = np.concatenate([groups[i] for i in pick])
        vv = v[idx]; ff = f[idx]
        if (~ff).sum() == 0: continue
        out.append(vv[~ff].mean() - vv.mean())
    out = np.array(out)
    return float(np.mean(out)), float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))

def welch_t(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    if len(a) < 2 or len(b) < 2: return float("nan")
    return float(stats.ttest_ind(a, b, equal_var=False).statistic)

def fnum(x, nd=4):
    if x is None: return "not measured"
    try:
        if np.isnan(x): return "not measured"
    except Exception: pass
    return f"{x:.{nd}f}"

def jclean(o):
    if isinstance(o, dict): return {k: jclean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jclean(v) for v in o]
    if isinstance(o, (np.floating, float)): return None if (np.isnan(o) or np.isinf(o)) else float(o)
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    return o

def append_results_json(path, base, run):
    """results.json keeps top-level latest-run summary + a 'runs' list; reruns/paper/shadow runs append."""
    runs = []
    if os.path.exists(path):
        try: runs = json.load(open(path)).get("runs", [])
        except Exception: runs = []
    runs.append(run); base = dict(base); base["runs"] = runs
    json.dump(jclean(base), open(path, "w"), indent=1)

def ts_date(t): return dt.datetime.fromtimestamp(float(t), dt.timezone.utc).strftime("%Y-%m-%d")
