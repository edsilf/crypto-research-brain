"""Shared v1 helpers (identical copy in each timing test folder): cost rows, net returns, multiple-testing, DSR, PBO (CSCV), week-block bootstrap, verdict."""
import json, math, os, itertools, datetime as dt
from statistics import NormalDist
import numpy as np
from bt_common import tstat, norm_p, SEED

HERE = os.path.dirname(os.path.abspath(__file__))
ND = NormalDist()

def load_cost_model(path=None):
    path = path or os.path.join(HERE, "cost_model.json")
    return json.load(open(path))

FLOOR_BPS = 70.0   # COST AMENDMENT 2: CEX pass/fail cost = max(fees + measured spread + slippage, 0.70% RT)
def measured_bps(cm, asset, venue="kraken", clip="10000"):
    """measured full p90 spread + 2 x p90 per-side slippage (bps) from the live book of `venue` ('kraken' or 'coinbase') at the clip"""
    v = cm["venues"][f"{venue}_{asset}"]; return float(v["spread_bps_p90"] + 2 * v["slip_side_bps"][clip]["p90"])

def cost_tables(cm, asset):
    """returns dict(passfail={BUS,KT1}, hurdle={BUS2x,KT12x}, sensitivity={...}) in round-trip bps (None = not measured)"""
    m = measured_bps(cm, asset, "kraken"); cb = measured_bps(cm, asset, "coinbase")
    pf = {"BUS": max(4.0 + m, FLOOR_BPS), "KT1": max(160.0 + m, FLOOR_BPS)}
    return dict(passfail=pf, hurdle={"BUS2x": 2 * pf["BUS"], "KT12x": 2 * pf["KT1"]},
                sensitivity={"S_BA14": 14.0 if asset in ("BTC", "ETH") else None, "S_KT1_maker": 80.0 + m, "S_KT1_mixed": 120.0 + m, "S_CBA_intro": 180.0 + cb, "S_BCONV": None},
                measured=dict(kraken_spread_slip_rt_bps=m, coinbase_spread_slip_rt_bps=cb))

def rt_bps(cm, row, asset, clip="$10000"):
    """pass/fail round-trip cost in bps of notional. row in {'binance_us','kraken_t1'} -> max(fee RT + p90 spread + 2 x p90 slippage at $10k (Kraken book), 70 bps)"""
    t = cost_tables(cm, asset)["passfail"]; return float(t["BUS"] if row == "binance_us" else t["KT1"])

def cost_json(cm, assets):
    """results.json objects cost_passfail / cost_sensitivity"""
    T = {a: cost_tables(cm, a) for a in assets}
    return (dict(rule="max(taker fee both legs + measured full spread + size-aware slippage, 0.70% RT); result must also pass at 2x (COST-RULE-2026-12-03-2220.md, sha256 924edd28...4b6b)",
                 rows={"BUS": dict(formula="max(4.0 fee RT + p90 spread + 2 x p90 slippage [$10k, Kraken book proxy], 70)", rt_bps={a: T[a]["passfail"]["BUS"] for a in assets}),
                       "KT1": dict(formula="max(160.0 fee RT + p90 spread + 2 x p90 slippage [$10k, Kraken book], 70)", rt_bps={a: T[a]["passfail"]["KT1"] for a in assets})},
                 hurdle_2x={k: {a: T[a]["hurdle"][k] for a in assets} for k in ("BUS2x", "KT12x")}, cost_model_measured_at=cm["measured_at"]),
            dict(note="sensitivity only, never pass/fail", rows={k: {a: T[a]["sensitivity"][k] for a in assets} for k in ("S_BA14", "S_KT1_maker", "S_KT1_mixed", "S_CBA_intro", "S_BCONV")},
                 notes=dict(S_BA14="Binance.US Advanced all-in 0.14% RT BTC/ETH (below the 70 bps floor; loosening shown only as sensitivity)", S_KT1_maker="Kraken T1 maker-maker 0.80% + measured Kraken spread/slippage", S_KT1_mixed="Kraken T1 mixed 1.20% + measured", S_CBA_intro="Coinbase Advanced Intro taker-taker 1.80% + spread/slippage measured on the Coinbase book (Intro 0.50%/0.90% verified 2026-12-03: snapshots/2026-12-03-2222MST-coinbase_fees.txt sha256 10362695…3b91 and snapshots/2026-12-03-2258MST-coinbase-advanced-vip.html)", S_BCONV="Binance.US simple Buy/Convert: null, not measured")))

def extra_rows(gross, assets_tables, asset, tstat_fn):
    """gross: per-trade gross return array (fractions). Returns {row: dict(n, net_bps, t)} for hurdle and sensitivity rows (None cost -> null)."""
    import numpy as _np
    g = _np.asarray(gross, float); T = assets_tables[asset]; out = {}
    for grp in ("hurdle", "sensitivity"):
        for k, c in T[grp].items():
            if c is None or len(g) == 0: out[k] = dict(rt_bps=None, n=len(g), net_bps=None, t=None); continue
            net = g - c / 1e4; out[k] = dict(rt_bps=c, n=len(g), net_bps=float(net.mean() * 1e4), t=tstat_fn(net))
    return out

def cost_tag(cm):
    return dict(source="_shared/cost_model.json", measured_at=cm["measured_at"], method=cm["method"], fee_rt_bps=dict(binance_us=4.0, kraken_t1=160.0), floor_rt_bps=70.0,
                note="spread/slippage measured on live Kraken book (p90); Binance.US row uses it as a proxy (no Binance data); single session snapshot, no hourly profile; Coinbase Advanced fees unknown, not assumed",
                rows={k: dict(total_rt_bps=v["total_rt_bps"], fee_rt_bps=v["fee_rt_bps"], spread_bps=v["spread_bps"], slip_rt_bps=v["slip_rt_bps"]) for k, v in cm["cost_rows"].items() if k.endswith("$10000")})

def bonferroni(p, m): return min(1.0, p * m)

def bh_reject(pvals, alpha=0.05):
    p = np.asarray(pvals, float); m = len(p); order = np.argsort(p); thr = alpha * (np.arange(1, m + 1) / m)
    ok = p[order] <= thr; k = np.max(np.where(ok)[0]) + 1 if ok.any() else 0
    rej = np.zeros(m, bool); rej[order[:k]] = True; return rej

def day_sum_series(day_idx, rets, ndays):
    out = np.zeros(ndays); np.add.at(out, np.asarray(day_idx, int), np.asarray(rets, float)); return out

def sharpe_pp(x):
    x = np.asarray(x, float); s = x.std(ddof=1); return float(x.mean() / s) if len(x) > 2 and s > 0 else None

def dsr(returns, trial_sharpes, n_trials):
    """Deflated Sharpe Ratio (Bailey and Lopez de Prado 2014). returns = daily net returns of the evaluated variant (per-period Sharpe);
    trial_sharpes = per-period Sharpe of the spec-family variants (variance estimate); n_trials = all variants tried. Returns (dsr, detail) or (None, reason)."""
    x = np.asarray(returns, float); T = len(x)
    if T < 30 or x.std(ddof=1) == 0: return None, "evaluated series too short or constant"
    ts = np.array([s for s in trial_sharpes if s is not None and not np.isnan(s)])
    if len(ts) < 2: return None, "fewer than 2 trial Sharpes"
    sr = x.mean() / x.std(ddof=1); m3 = ((x - x.mean()) ** 3).mean() / x.std() ** 3; m4 = ((x - x.mean()) ** 4).mean() / x.std() ** 4
    g = 0.5772156649; N = max(int(n_trials), 2)
    sr0 = math.sqrt(ts.var(ddof=1)) * ((1 - g) * ND.inv_cdf(1 - 1 / N) + g * ND.inv_cdf(1 - 1 / (N * math.e)))
    den = 1 - m3 * sr + (m4 - 1) / 4 * sr ** 2
    if den <= 0: return None, "non-positive variance term"
    z = (sr - sr0) * math.sqrt(T - 1) / math.sqrt(den)
    return float(ND.cdf(z)), dict(sr_daily=float(sr), sr0_daily=float(sr0), T=T, skew=float(m3), kurt=float(m4), n_trials=N, trial_sr_std=float(ts.std(ddof=1)))

def pbo_cscv(M, S=16):
    """Probability of Backtest Overfitting by CSCV. M = (T, N) daily net returns of the N variants. Returns (pbo, detail) or (None, reason)."""
    M = np.asarray(M, float)
    if M.ndim != 2 or M.shape[1] < 3: return None, "fewer than 3 variants"
    keep = M.std(axis=0) > 0; M = M[:, keep]
    if M.shape[1] < 3: return None, "fewer than 3 non-constant variants"
    T = (M.shape[0] // S) * S
    if T < S * 5: return None, "too few rows"
    B = M[:T].reshape(S, T // S, -1).sum(1); tot = B.sum(0); N = B.shape[1]; lam = []
    for comb in itertools.combinations(range(S), S // 2):
        idx = list(comb); isr = B[idx].sum(0); oos = tot - isr
        best = int(np.argmax(isr)); rank = (oos < oos[best]).sum() + 0.5 * ((oos == oos[best]).sum() - 1) + 1
        w = rank / (N + 1); lam.append(math.log(w / (1 - w)))
    lam = np.array(lam); return float(np.mean(lam <= 0)), dict(splits=len(lam), variants=N, rows=T, S=S)

def week_boot_ci(times, vals, B=2000, seed=SEED):
    """block bootstrap by calendar week of trade-level values; returns (lo, hi) of the mean."""
    rng = np.random.default_rng(seed); vals = np.asarray(vals, float)
    if len(vals) < 5: return None, None
    wk = np.array([t.isocalendar()[:2] for t in times]); keys = {}
    for i, k in enumerate(map(tuple, wk)): keys.setdefault(k, []).append(i)
    blocks = [np.array(v) for v in keys.values()]; nb = len(blocks); means = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, nb, nb); sel = np.concatenate([blocks[j] for j in pick]); means[b] = vals[sel].mean()
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))

def verdict(gates, required_fields_ok, blocked_reasons):
    """gates: dict name -> True/False/None(not computable). FAIL if any False; BLOCKED if a required field is missing and nothing failed; PASS only if all True."""
    if any(v is False for v in gates.values()): return "FAIL", []
    if not required_fields_ok or any(v is None for v in gates.values()): return "BLOCKED", blocked_reasons
    return "PASS", []

def shifted(seg, rt):
    """re-cost a segment summary at round-trip rt bps (net = gross mean - rt; SD of per-trade returns is cost-independent). Needs mean_gross_bps and sd_bps."""
    n = seg.get("n") or 0
    if rt is None or n < 2 or seg.get("mean_gross_bps") is None or not seg.get("sd_bps"): return dict(rt_bps=rt, n=n, net_bps=None, t=None)
    net = seg["mean_gross_bps"] - rt; return dict(rt_bps=rt, n=n, net_bps=float(net), t=float(net / (seg["sd_bps"] / math.sqrt(n))))

def bar_at(seg, rt, placebo_p, extra_ok=True):
    """holdout bar at a given cost: n>=100, t>3, net>0, placebo p<0.05 (+ any cost-independent conditions)"""
    x = shifted(seg, rt)
    return bool(x["n"] >= 100 and x["t"] is not None and x["t"] > 3 and x["net_bps"] > 0 and placebo_p is not None and placebo_p < 0.05 and extra_ok)
