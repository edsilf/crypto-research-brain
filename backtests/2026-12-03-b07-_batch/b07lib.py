"""Batch 07 shared library (pre-registered rules in test_plan-COMMON.md). No Binance data anywhere."""
import os, json, math, itertools, datetime as dt
import numpy as np, pandas as pd
from statistics import NormalDist
from scipy import stats as sst
HERE = os.path.dirname(os.path.abspath(__file__)); BT = os.path.dirname(HERE); DATA = os.path.join(HERE, "data")
CUT = pd.Timestamp("2026-12-04", tz="UTC")   # nothing at/after this (in-progress bars)
SEED = 20261203; ND = NormalDist(); N_RAND = 10000
COST_MODEL = json.load(open(os.path.join(BT, "_shared", "cost_model.json")))
FLOOR = 70.0

# ---------------- data ----------------
def load_cb(product, gran=86400, sub="", fill=False):
    f = os.path.join(DATA, sub, f"cb_{gran}_{product}.csv")
    df = pd.read_csv(f); df["t"] = pd.to_datetime(df.ts, unit="s", utc=True)
    df = df[df.t + pd.Timedelta(seconds=gran) <= CUT].set_index("t").sort_index()   # only fully closed bars
    df = df[["open", "high", "low", "close", "volume"]].astype(float)
    if fill:   # Coinbase omits bars with no trades: reindex to a full grid, flat bar at previous close, volume 0
        idx = pd.date_range(df.index[0], df.index[-1], freq=f"{gran}s", tz="UTC"); df = df.reindex(idx)
        pc = df.close.ffill(); miss = df.open.isna()
        for c in ("open", "high", "low", "close"): df.loc[miss, c] = pc.shift(1)[miss] if c != "close" else pc[miss]
        df.loc[miss, "open"] = df.loc[miss, "close"]; df["volume"] = df.volume.fillna(0.0); df["filled"] = miss
    return df

# ---------------- costs ----------------
def measured(asset, venue="kraken"):
    v = COST_MODEL["venues"].get(f"{venue}_{asset}")
    return None if v is None else float(v["spread_bps_p90"] + 2 * v["slip_side_bps"]["10000"]["p90"])
AMEND = "2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md (sha256 52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e)"
def cost_rows(asset):
    """Batch Amendment 1: PF = max(Kraken taker 160 RT + measured Kraken p90 spread + 2x p90 $10k slippage, 70); no measured book -> 160 (lower bound)."""
    m = measured(asset, "kraken"); cb = measured(asset, "coinbase")
    pf = max(160.0 + m, FLOOR) if m is not None else 160.0
    sens = dict(S_FLOOR70=70.0, S_KT1_maker=80.0, S_KT1_mixed=120.0 + (m or 0.0), S_BA4=4.0,
                S_BA14=14.0 if asset in ("BTC", "ETH") else (18.0 if asset == "SOL" else None),
                S_OKXUS_70=70.0, S_BITSTAMP_80=80.0, S_CBA_intro=180.0 + (cb or 0.0), S_BCONV=None)
    return dict(PF=pf, PF2x=2 * pf, measured=m is not None, kraken_measured_bps=m, coinbase_measured_bps=cb, sens=sens)
def cost_json(assets):
    T = {a: cost_rows(a) for a in assets}
    pf = dict(rule="Batch Amendment 1 (Kraken Pro primary venue, the Owner 2026-12-03 23:22 MST): CEX PF = max(Kraken taker 0.80%/side x2 + measured Kraken touch spread + size-aware slippage, 0.70% RT); must also pass at 2x. Supersedes the 70-bps-binding PF of COST-RULE-2026-12-03-2220.md for batch 07. " + AMEND,
              rows={"PF": dict(formula="max(160 Kraken taker RT + p90 spread + 2 x p90 $10k slippage [Kraken book], 70); assets without a measured Kraken book: 160 fee-only lower bound (spread/slippage not measured)",
                               rt_bps={a: T[a]["PF"] for a in assets}, measured_book={a: T[a]["measured"] for a in assets})},
              hurdle_2x={"PF2x": {a: T[a]["PF2x"] for a in assets}}, cost_model_measured_at=COST_MODEL["measured_at"])
    se = dict(note="sensitivity only, never pass/fail", rows={k: {a: T[a]["sens"][k] for a in assets} for k in T[assets[0]]["sens"]},
              notes=dict(S_FLOOR70="previous batch PF (0.70% floor, COST-RULE 22:20)", S_KT1_maker="Kraken Pro maker 0.40%/side x2 = 80 bps (needs fills; no spread)",
                         S_KT1_mixed="Kraken maker in + taker out 1.20% + measured Kraken spread/slippage", S_BA4="Binance.US fees only 0.04% RT (snapshot 2026-12-03-2258MST-binanceus-fees.html sha256 94a7884d…1bff)",
                         S_BA14="Binance.US Advanced all-in 0.14% RT BTC/ETH, 0.18% SOL; alts null", S_OKXUS_70="OKX US ~70 bps RT taker (references/2026-12-03-venue-alternatives.md; US-entity spread not measured)",
                         S_BITSTAMP_80="Bitstamp ~80 bps RT taker (same reference; jurisdiction availability unverified)", S_CBA_intro="Coinbase Advanced Intro 1.80% + measured Coinbase book (snapshot 2026-12-03-2258MST-coinbase-advanced-vip.html sha256 c9fb1a58…f7f2)",
                         S_BCONV="Binance.US Buy/Convert: null, not measured"),
              fee_verification_note="references/snapshots/2026-12-03-2258MST-fee-verification-note.md (Kraken Pro T1 0.40/0.80 verified, snapshot sha256 ad117b42…c394c6b)")
    return pf, se

# ---------------- stats ----------------
def tstat(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2: return None
    sd = x.std(ddof=1); return None if sd == 0 else float(x.mean() / (sd / math.sqrt(n)))
def p_one(t, n):
    return None if t is None or n < 2 else float(sst.t.sf(t, n - 1))
def holm(ps):
    ps = [1.0 if p is None else p for p in ps]; m = len(ps); order = np.argsort(ps); adj = [0.0] * m; run = 0.0
    for k, i in enumerate(order): run = max(run, min(1.0, (m - k) * ps[i])); adj[i] = run
    return adj
def daily_series(bar_times, bar_ret, start, end):
    """compound bar returns (bar t: open_t -> open_t+1, keyed by bar open time) into UTC-day returns over [start, end)."""
    s = pd.Series(bar_ret, index=bar_times)
    s = s[(s.index >= start) & (s.index < end)]
    d = (1 + s).groupby(s.index.floor("D")).prod() - 1
    idx = pd.date_range(start.floor("D"), (end - pd.Timedelta(seconds=1)).floor("D"), freq="D", tz="UTC")
    return d.reindex(idx, fill_value=0.0)
def curve_stats(daily):
    v = np.cumprod(1 + np.asarray(daily, float))
    if len(v) < 3: return dict(total_pct=None, dd=None, sharpe=None)
    sd = np.std(daily, ddof=1); peak = np.maximum.accumulate(np.r_[1.0, v])[1:]
    return dict(total_pct=float((v[-1] - 1) * 100), dd=float((v / peak - 1).min() * 100), sharpe=float(np.mean(daily) / sd * math.sqrt(365)) if sd > 0 else None)
def seg_stats(gross, rt, daily_net):
    g = np.asarray(gross, float); n = len(g); net = g - rt / 1e4; t = tstat(net)
    c = curve_stats(daily_net)
    return dict(n=n, rt_bps=rt, win=float((net > 0).mean()) if n else None, mean_gross_bps=float(g.mean() * 1e4) if n else None,
                mean_net_bps=float(net.mean() * 1e4) if n else None, sd_bps=float(g.std(ddof=1) * 1e4) if n > 1 else None,
                t=t, p_one=p_one(t, n), total_pct=c["total_pct"], dd=c["dd"], sharpe=c["sharpe"], days=len(daily_net))
def shifted(seg, rt):
    n = seg["n"]
    if n < 2 or seg["mean_gross_bps"] is None or not seg["sd_bps"]: return dict(rt_bps=rt, n=n, net_bps=None, t=None)
    net = seg["mean_gross_bps"] - rt; return dict(rt_bps=rt, n=n, net_bps=float(net), t=float(net / (seg["sd_bps"] / math.sqrt(n))))
def dsr(x, trial_sharpes, n_trials):
    x = np.asarray(x, float); T = len(x)
    if T < 30 or x.std(ddof=1) == 0: return None, "evaluated series too short or constant"
    ts = np.array([s for s in trial_sharpes if s is not None and not np.isnan(s)])
    if len(ts) < 2: return None, "fewer than 2 trial Sharpes"
    sr = x.mean() / x.std(ddof=1); m3 = ((x - x.mean()) ** 3).mean() / x.std() ** 3; m4 = ((x - x.mean()) ** 4).mean() / x.std() ** 4
    g = 0.5772156649; N = max(int(n_trials), 2)
    sr0 = math.sqrt(ts.var(ddof=1)) * ((1 - g) * ND.inv_cdf(1 - 1 / N) + g * ND.inv_cdf(1 - 1 / (N * math.e)))
    den = 1 - m3 * sr + (m4 - 1) / 4 * sr ** 2
    if den <= 0: return None, "non-positive variance term"
    return float(ND.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(den))), None
def pbo_cscv(M, S=16):
    M = np.asarray(M, float)
    if M.ndim != 2 or M.shape[1] < 3: return None, "fewer than 3 variants"
    M = M[:, M.std(axis=0) > 0]
    if M.shape[1] < 3: return None, "fewer than 3 non-constant variants"
    T = (M.shape[0] // S) * S
    if T < S * 5: return None, "too few rows"
    B = M[:T].reshape(S, T // S, -1).sum(1); tot = B.sum(0); N = B.shape[1]; lam = []
    for comb in itertools.combinations(range(S), S // 2):
        isr = B[list(comb)].sum(0); oos = tot - isr; best = int(np.argmax(isr))
        rank = (oos < oos[best]).sum() + 0.5 * ((oos == oos[best]).sum() - 1) + 1; w = rank / (N + 1); lam.append(math.log(w / (1 - w)))
    return float(np.mean(np.array(lam) <= 0)), None

# ---------------- trades on a price path ----------------
def trades_to_bars(opn, trades, rt):
    """opn: open prices (len L). trades: list of (ie, ix) bar indices (enter at open ie, exit at open ix). Returns bar returns (len L-1) net of rt."""
    r = np.zeros(len(opn) - 1); o = np.asarray(opn, float)
    for ie, ix in trades:
        r[ie:ix] += o[ie + 1:ix + 1] / o[ie:ix] - 1; r[ie] -= rt / 2e4; r[ix - 1] -= rt / 2e4
    return r
def gross_of(opn, trades):
    o = np.asarray(opn, float); return np.array([o[ix] / o[ie] - 1 for ie, ix in trades])
def random_entry_p(opn, elig, holds, obs_mean_gross, n_draw=N_RAND, seed=SEED):
    """random entries (uniform with replacement over `elig` bar indices of the segment), holding lengths = permutation of observed holds."""
    o = np.asarray(opn, float); holds = np.asarray(holds, int); n = len(holds)
    if n == 0 or len(elig) == 0: return None, None
    rng = np.random.default_rng(seed); elig = np.asarray(elig, int); means = np.empty(n_draw)
    for b in range(n_draw):
        h = rng.permutation(holds); i = rng.choice(elig, n); j = np.minimum(i + h, len(o) - 1); means[b] = np.mean(o[j] / o[i] - 1)
    return float((1 + (means >= obs_mean_gross).sum()) / (n_draw + 1)), float(means.mean() * 1e4)
def split_time(start, end):
    return start + (end - start) * 0.7

def write_json(folder, obj):
    def conv(o):
        if isinstance(o, (np.floating,)): return None if np.isnan(o) else float(o)
        if isinstance(o, (np.integer,)): return int(o)
        if isinstance(o, (np.bool_,)): return bool(o)
        if isinstance(o, pd.Timestamp): return o.isoformat()
        raise TypeError(type(o))
    json.dump(obj, open(os.path.join(folder, "results.json"), "w"), indent=1, default=conv)
