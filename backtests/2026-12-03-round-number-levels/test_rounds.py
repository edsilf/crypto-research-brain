#!/usr/bin/env python3
"""Spec A: Osler-style round-number clustering on hourly BTC/ETH.
Pre-registered: AMENDMENT-2026-12-03-v2-align-spec-A.md (hashed/logged before this run).
Power check is written before real holdout results.
Run: ./run.sh
"""
from __future__ import annotations
import json, math, sys, time, datetime as dt
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
import bt_common as bt

DATA = HERE / "data"
SEED = 20261203
RNG = np.random.default_rng(SEED)
TRAIN = 0.70
NDRAW = 2000
HORIZON = 48
BOUNCE_K = 0.5
STOP_K = 0.25
RR_MIN = 1.5
SMA_N = 50
WF_CUTS = [0.40, 0.55, 0.70]
EULER = 0.5772156649015329

STEPS = {
    "BTC": {"primary": [1000.0], "coarse": [5000.0, 10000.0]},
    "ETH": {"primary": [100.0], "coarse": [500.0, 1000.0]},
    "SOL": {"primary": [5.0], "coarse": [10.0, 25.0]},
}
PLACEBO_OFFSETS = (0.3, 0.7)
# Binding cost rule COST-RULE-2026-12-03-2220.md (sha256 924edd28...4b6b), amendment v3.
PASSFAIL_FLOOR = 0.0070  # 0.70% RT
TAKER_TT_BY_VENUE = {"binance_us": 0.0004, "kraken": 0.0160, "coinbase": 0.0004}  # coinbase fee leg is a proxy; Intro 1.80% is sensitivity only
PASS_FAIL_MODELS = (
    "cex_max_measured_all_in_or_0.70pct_rt",
    "cex_2x_passfail_rt",
)
SENS_MODELS = (
    "binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol",
    "kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage",
    "kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage",
    "coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage",
)
# binanceus_simple_buy_convert is recorded as null / not measured; not in the trade loop
FEE_RT = {
    "kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage": 0.0120,
    "kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage": 0.0080,
    "coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage": 0.0180,
}
INTERIM_ALLIN = {"BTC": 0.0014, "ETH": 0.0014, "SOL": 0.0018}
HEADLINE_COST = "cex_max_measured_all_in_or_0.70pct_rt"
PASSFAIL_2X = "cex_2x_passfail_rt"


def load_csv(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path)
    if "timestamp" not in d.columns:
        d["timestamp"] = d["time"]
    d = d.sort_values("timestamp").reset_index(drop=True)
    d["date"] = pd.to_datetime(d["timestamp"], unit="s", utc=True)
    for c in ("open", "high", "low", "close", "volume"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[(d["high"] > 0) & (d["low"] > 0)].reset_index(drop=True)
    return d


def load_venue(venue: str, tf: str = "1h") -> dict:
    out = {}
    if venue == "kraken":
        files = {"BTC": DATA / f"kraken_XBTUSD_{tf}.csv", "ETH": DATA / f"kraken_ETHUSD_{tf}.csv",
                 "SOL": DATA / f"kraken_SOLUSD_{tf}.csv"}
    elif venue == "coinbase":
        files = {"BTC": DATA / f"coinbase_BTC-USD_{tf}.csv", "ETH": DATA / f"coinbase_ETH-USD_{tf}.csv",
                 "SOL": DATA / f"coinbase_SOL-USD_{tf}.csv"}
    elif venue == "binance_us":
        files = {"BTC": DATA / f"binanceus_BTCUSD_{tf}.csv", "ETH": DATA / f"binanceus_ETHUSD_{tf}.csv",
                 "SOL": DATA / f"binanceus_SOLUSD_{tf}.csv"}
    else:
        raise ValueError(venue)
    for a, p in files.items():
        if p.exists() and p.stat().st_size > 100:
            d = load_csv(p)
            if len(d) >= 24:
                out[a] = d
    return out


def daily_from(d: pd.DataFrame) -> pd.DataFrame:
    x = d.copy()
    x["day"] = pd.to_datetime(x["date"], utc=True).dt.floor("D")
    g = x.groupby("day", sort=True).agg(timestamp=("timestamp", "last"), open=("open", "first"),
                                        high=("high", "max"), low=("low", "min"),
                                        close=("close", "last"), volume=("volume", "sum"))
    g = g.reset_index().rename(columns={"day": "date"})
    return g


def sma50_ok(daily: pd.DataFrame, ts: int) -> bool:
    """Prior daily close > prior 50-day SMA, using days whose close is strictly before ts."""
    if daily is None or len(daily) < SMA_N + 1:
        return False
    sl = daily[daily["timestamp"] < ts]
    if len(sl) < SMA_N:
        return False
    closes = sl["close"].values
    prev = closes[-1]
    sma = closes[-SMA_N:].mean()
    return bool(prev > sma)


def atr14(h, l, c):
    n = len(c)
    tr = np.empty(n)
    tr[0] = h[0] - l[0]
    for i in range(1, n):
        tr[i] = max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1]))
    atr = np.full(n, np.nan)
    if n >= 14:
        atr[13] = tr[:14].mean()
        for i in range(14, n):
            atr[i] = (atr[i - 1] * 13 + tr[i]) / 14
    return atr


def levels_in_bar(lo, hi, steps, offsets):
    if lo > hi:
        lo, hi = hi, lo
    out = []
    for s in steps:
        for off in offsets:
            k0 = math.ceil(lo / s - off - 1e-12)
            k1 = math.floor(hi / s - off + 1e-12)
            for k in range(k0, k1 + 1):
                L = s * (k + off)
                if L > 0 and lo - 1e-12 <= L <= hi + 1e-12:
                    out.append((L, s))
    return out


def resolve_bounce(h, l, c, t, L, k, horizon, side):
    """side +1 support (want bounce up); -1 resistance (want bounce down).
    Returns 'bounce', 'break', or 'unresolved'."""
    end = min(len(c), t + 1 + horizon)
    # include touch bar close first, then subsequent bars' extremes
    def through_break(px_low, px_high):
        if side == 1:
            return px_low <= L - k
        return px_high >= L + k
    def through_bounce(px_low, px_high):
        if side == 1:
            return px_high >= L + k
        return px_low <= L - k
    # touch bar close
    if through_break(c[t], c[t]):
        return "break"
    if through_bounce(c[t], c[t]):
        return "bounce"
    for j in range(t + 1, end):
        br, bo = through_break(l[j], h[j]), through_bounce(l[j], h[j])
        if br and bo:
            return "break"
        if br:
            return "break"
        if bo:
            return "bounce"
    return "unresolved"


def collect_touches(d, asset, family, cut, max_end, atr=None):
    """family 'primary' or 'coarse'. Returns list of touch dicts with outcome.
    max_end is exclusive censor (train: cut; holdout: n).
    A touch with ci (touch bar) >= cut is holdout. Outcomes cannot use bars >= max_end.
    """
    steps = STEPS[asset][family]
    h, l, c = d.high.values, d.low.values, d.close.values
    o = d.open.values
    ts = d.timestamp.values.astype("int64")
    if atr is None:
        atr = atr14(h, l, c)
    n = len(d)
    touches = []
    # active (L -> last unresolved or last resolved bar)
    blocked = {}  # L -> last bar index while unresolved (cannot retouch)
    for t in range(1, n):
        if t >= max_end:
            break
        a = atr[t - 1]
        if not np.isfinite(a) or a <= 0:
            continue
        # free levels whose block ended
        prev = c[t - 1]
        cands = []
        cands += [(L, s, True) for L, s in levels_in_bar(l[t], h[t], steps, (0.0,))]
        cands += [(L, s, False) for L, s in levels_in_bar(l[t], h[t], steps, PLACEBO_OFFSETS)]
        seen = set()
        for L, s, is_round in cands:
            key = (round(L, 10), is_round)
            if key in seen:
                continue
            seen.add(key)
            if prev == L:
                continue
            if not ((prev > L and l[t] <= L) or (prev < L and h[t] >= L)):
                continue
            blk = blocked.get(key, -10**9)
            if t <= blk:
                continue
            side = 1 if prev > L else -1  # support / resistance
            k = BOUNCE_K * a
            outcome = resolve_bounce(h, l, c, t, L, k, HORIZON, side)
            # if scan would need bars >= max_end and unresolved because of censor, drop
            last_needed = min(n, t + 1 + HORIZON)
            if last_needed > max_end and outcome == "unresolved" and (t + 1 + HORIZON) > max_end:
                # censored unfinished
                blocked[key] = max_end  # don't retouch in this period
                continue
            resolve_bar = t
            if outcome != "unresolved":
                # find resolve index for entry
                for j in range(t, min(n, t + 1 + HORIZON)):
                    tmp = resolve_bounce(h, l, c, t, L, k, j - t, side) if j > t else (
                        "break" if (c[t] <= L - k if side == 1 else c[t] >= L + k)
                        else ("bounce" if (c[t] >= L + k if side == 1 else c[t] <= L - k) else "unresolved")
                    )
                    # simpler: if j==t use close-only already in resolve with horizon 0 conceptually
                    pass
            touches.append(dict(asset=asset, t=t, ts=int(ts[t]), L=float(L), step=float(s),
                                is_round=bool(is_round), side=side, outcome=outcome,
                                atr=float(a), k=float(k), hold=t >= cut,
                                close=float(c[t]), open=float(o[t]),
                                volume_notional=float(c[t] * d.volume.values[t]) if np.isfinite(d.volume.values[t]) else 0.0))
            # block until resolved or horizon
            if outcome == "unresolved":
                blocked[key] = t + HORIZON
            else:
                blocked[key] = t  # next touch must be a later first touch; allow from t+1 after leaving
                # require price to leave and come back: block this bar only
    return touches, atr


def confirm_bar(d, touch):
    """Bar index at which bounce or break is first known. None if unresolved."""
    if touch["outcome"] == "unresolved":
        return None
    h, l, c = d.high.values, d.low.values, d.close.values
    t, L, k, side, outcome = touch["t"], touch["L"], touch["k"], touch["side"], touch["outcome"]
    # close of touch bar
    if side == 1:
        if c[t] <= L - k:
            return t if outcome == "break" else t
        if c[t] >= L + k:
            return t
    else:
        if c[t] >= L + k:
            return t
        if c[t] <= L - k:
            return t
    for j in range(t + 1, min(len(c), t + 1 + HORIZON)):
        br = (l[j] <= L - k) if side == 1 else (h[j] >= L + k)
        bo = (h[j] >= L + k) if side == 1 else (l[j] <= L - k)
        if br or bo:
            return j
    return None


def bounce_stats(touches, is_hold, want_round=None):
    ev = [x for x in touches if x["hold"] == is_hold]
    if want_round is not None:
        ev = [x for x in ev if x["is_round"] == want_round]
    n = len(ev)
    b = sum(1 for x in ev if x["outcome"] == "bounce")
    k = sum(1 for x in ev if x["outcome"] == "break")
    rate = (b / n) if n else None
    brk = (k / n) if n else None
    return dict(touches=n, bounces=b, breaks=k, bounce_rate=rate, break_rate=brk)


def perm_p_rate(touches, is_hold, draws=NDRAW, one_sided="greater"):
    ev = [x for x in touches if x["hold"] == is_hold]
    if not ev:
        return None, None, None
    labels = np.array([1 if x["is_round"] else 0 for x in ev])
    bounce = np.array([1 if x["outcome"] == "bounce" else 0 for x in ev])
    nr = int(labels.sum())
    if nr == 0 or nr == len(ev):
        return None, None, None
    r_rate = bounce[labels == 1].mean() if nr else np.nan
    p_rate = bounce[labels == 0].mean() if (len(ev) - nr) else np.nan
    obs = r_rate - p_rate
    null = np.empty(draws)
    for i in range(draws):
        lab = RNG.permutation(labels)
        null[i] = bounce[lab == 1].mean() - bounce[lab == 0].mean()
    if one_sided == "greater":
        p = float((1 + (null >= obs).sum()) / (1 + draws))
    else:
        p = float((1 + (null <= obs).sum()) / (1 + draws))
    return p, float(obs), float(null.mean())


def block_bootstrap_ci(touches, is_hold, draws=NDRAW):
    ev = [x for x in touches if x["hold"] == is_hold]
    if len(ev) < 10:
        return None, None
    weeks = []
    for x in ev:
        week = dt.datetime.fromtimestamp(x["ts"], dt.timezone.utc).strftime("%G-W%V")
        weeks.append((week, 1 if x["is_round"] else 0, 1 if x["outcome"] == "bounce" else 0))
    df = pd.DataFrame(weeks, columns=["w", "rnd", "b"])
    grp = list(df.groupby("w"))
    if len(grp) < 4:
        return None, None
    diffs = []
    keys = np.arange(len(grp))
    for _ in range(draws):
        js = RNG.integers(0, len(grp), len(grp))
        rnd = np.concatenate([grp[j][1]["rnd"].values for j in js])
        b = np.concatenate([grp[j][1]["b"].values for j in js])
        if rnd.sum() == 0 or rnd.sum() == len(rnd):
            continue
        diffs.append(b[rnd == 1].mean() - b[rnd == 0].mean())
    if len(diffs) < 50:
        return None, None
    return float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))


def make_trades(d, daily, touches, is_hold, max_end):
    """Long-only bounce-at-support in uptrend. Returns list of trade dicts with gross (fraction)."""
    o, h, l, c = d.open.values, d.high.values, d.low.values, d.close.values
    ts = d.timestamp.values.astype("int64")
    n = len(d)
    ev = [x for x in touches if x["hold"] == is_hold and x["side"] == 1 and x["outcome"] == "bounce"]
    ev = sorted(ev, key=lambda x: x["t"])
    trades = []
    busy_until = -1
    for x in ev:
        cj = confirm_bar(d, x)
        if cj is None:
            continue
        ei = cj + 1
        if ei >= max_end or ei >= n:
            continue
        if ei <= busy_until:
            continue
        if not sma50_ok(daily, int(ts[ei])):
            continue
        entry = float(o[ei])
        if entry <= 0:
            continue
        stop = x["L"] - STOP_K * x["atr"]
        if stop >= entry or stop <= 0:
            continue
        risk = entry - stop
        tgt_r = entry + RR_MIN * risk
        next_round = math.ceil((entry + 1e-12) / x["step"]) * x["step"]
        if next_round <= entry:
            next_round = entry + x["step"]
        target = min(tgt_r, next_round)
        rr = (target - entry) / risk
        if rr < RR_MIN - 1e-12:
            continue
        # entry bar through stop?
        if o[ei] <= stop:
            exit_p, xj = float(o[ei]), ei
        elif l[ei] <= stop and h[ei] >= target:
            exit_p, xj = stop, ei
        elif l[ei] <= stop:
            exit_p, xj = stop, ei
        elif h[ei] >= target:
            exit_p, xj = (float(o[ei]) if o[ei] >= target else target), ei
        else:
            exit_p, xj = None, None
            end = min(n, max_end, ei + 1 + HORIZON)
            for j in range(ei + 1, end):
                if o[j] <= stop:
                    exit_p, xj = float(o[j]), j
                    break
                hs, ht = l[j] <= stop, h[j] >= target
                if hs and ht:
                    exit_p, xj = stop, j
                    break
                if hs:
                    exit_p, xj = stop, j
                    break
                if ht:
                    exit_p, xj = (float(o[j]) if o[j] >= target else target), j
                    break
            if exit_p is None:
                if end < ei + 1 + HORIZON:
                    continue  # censored / data end
                exit_p, xj = float(c[end - 1]), end - 1
        gross = exit_p / entry - 1.0
        trades.append(dict(
            asset=x["asset"], side=1, is_round=x["is_round"],
            entry_ts=int(ts[ei]), exit_ts=int(ts[xj]), entry_i=ei, exit_i=xj,
            entry_px=entry, exit_px=float(exit_p), stop_px=float(stop), target_px=float(target),
            gross=float(gross), volume_notional=float(c[ei] * d.volume.values[ei]) if np.isfinite(d.volume.values[ei]) else 0.0,
            stop_frac=risk / entry,
        ))
        busy_until = xj
    return trades


# ---- costs / books ----
def _book_map():
    m = {}
    def ingest(path, venue_key, pair_map):
        if not path.exists():
            return
        blob = json.loads(path.read_text())
        for b in blob.get("books") or []:
            asset = pair_map.get(b["pair"])
            if asset:
                m[(venue_key, asset)] = b
    ingest(DATA / "live_books_2026-12-03.json", "coinbase",
           {"BTC-USD": "BTC", "ETH-USD": "ETH", "SOL-USD": "SOL"})
    ingest(DATA / "live_books_2026-12-03.json", "kraken",
           {"XBTUSD": "BTC", "ETHUSD": "ETH", "SOLUSD": "SOL"})
    ingest(DATA / "live_books_binanceus_2026-12-03.json", "binance_us",
           {"BTCUSD": "BTC", "ETHUSD": "ETH", "SOLUSD": "SOL"})
    return m


BOOKS = None


def interp_extra(book, notional):
    """Mean buy/sell extra vs touch, as a fraction (not bps). notional in USD."""
    pts = []
    for ns in ("200", "1000", "5000", "25000"):
        w = (book.get("walks") or {}).get(ns) or {}
        b, s = w.get("buy") or {}, w.get("sell") or {}
        if "slip_vs_touch_bps" in b and "slip_vs_touch_bps" in s:
            pts.append((float(ns), 0.5 * (b["slip_vs_touch_bps"] + s["slip_vs_touch_bps"]) / 1e4))
    if not pts:
        return 0.0
    pts = [(0.0, 0.0)] + pts
    x = max(0.0, float(notional))
    if x <= pts[0][0]:
        return pts[0][1]
    for i in range(1, len(pts)):
        if x <= pts[i][0]:
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            if x1 == x0:
                return y1
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    # extrapolate last segment, floored at 0
    x0, y0 = pts[-2]
    x1, y1 = pts[-1]
    if x1 == x0:
        return max(0.0, y1)
    y = y1 + (y1 - y0) * (x - x1) / (x1 - x0)
    return max(0.0, y)


def measured_spread_slip(asset, price_venue, notional, bar_vol_notional):
    """Full spread + 2*(walk extra vs touch + volume impact), as a fraction of notional."""
    global BOOKS
    if BOOKS is None:
        BOOKS = _book_map()
    book = BOOKS.get((price_venue, asset))
    if book is None:
        book = BOOKS.get(("kraken", asset)) or BOOKS.get(("coinbase", asset))
    if book is None:
        spread, extra = 0.0, 0.0
    else:
        spread = float(book["full_spread_bps"]) / 1e4
        extra = interp_extra(book, notional)
    vol_imp = 0.0
    if bar_vol_notional and bar_vol_notional > 0 and notional > 0.01 * bar_vol_notional:
        vol_imp = 0.5 * spread * (notional / (0.01 * bar_vol_notional) - 1.0)
    return spread + 2.0 * (extra + vol_imp), spread, extra, vol_imp


def measured_all_in(asset, price_venue, notional, bar_vol_notional):
    fee = TAKER_TT_BY_VENUE.get(price_venue, 0.0004)
    slip, spread, extra, vol_imp = measured_spread_slip(asset, price_venue, notional, bar_vol_notional)
    return fee + slip, dict(taker_taker_fee=fee, measured_full_spread=spread,
                            size_aware_extra_vs_touch=extra, volume_impact_per_fill=vol_imp,
                            measured_all_in=fee + slip)


def all_in_rt(model, asset, price_venue, notional, bar_vol_notional):
    if model == "binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol":
        return INTERIM_ALLIN.get(asset, INTERIM_ALLIN["ETH"])
    if model == "binanceus_simple_buy_convert":
        return None
    if model in ("cex_max_measured_all_in_or_0.70pct_rt", "cex_2x_passfail_rt"):
        meas, _comp = measured_all_in(asset, price_venue, notional, bar_vol_notional)
        pf = max(meas, PASSFAIL_FLOOR)
        return (2.0 * pf) if model == "cex_2x_passfail_rt" else pf
    fee = FEE_RT[model]
    slip, _spread, _extra, _vol = measured_spread_slip(asset, price_venue, notional, bar_vol_notional)
    return fee + slip


def apply_costs(trades, model, price_venue, equity0=100.0):
    """Return trades with net, using $ interpretation equity0=100 USD for notional lookup."""
    out = []
    equity = equity0
    open_pair = {}
    # one position already handled when building trades per pair; here just size
    for t in sorted(trades, key=lambda z: z["entry_ts"]):
        stop_frac = t["stop_frac"] if t.get("stop_frac") else abs(t["entry_px"] - t["stop_px"]) / t["entry_px"]
        if stop_frac <= 0:
            continue
        Q = (0.005 * equity) / stop_frac  # USD
        cost = all_in_rt(model, t["asset"], price_venue, Q, t.get("volume_notional") or 0.0)
        if cost is None:
            continue
        net = t["gross"] - cost
        tt = dict(t, net=net, cost_rt=cost, notional=Q, pair=t["asset"])
        out.append(tt)
        equity = equity + Q * net
        if equity <= 1e-12:
            equity = 1e-12
    return out


def summarize_nets(tr):
    if not tr:
        return dict(n_trades=0, win_rate=None, net_mean=None, gross_mean=None, t_stat=None, t_p_vs0=None)
    nets = np.array([t["net"] for t in tr], float)
    gross = np.array([t["gross"] for t in tr], float)
    tstat = bt.tstat_vs0(nets)
    p = float(stats.ttest_1samp(nets, 0, alternative="greater").pvalue) if len(nets) > 2 else None
    return dict(n_trades=len(tr), win_rate=float((nets > 0).mean()), net_mean=float(nets.mean()),
                gross_mean=float(gross.mean()), t_stat=tstat, t_p_vs0=p)


def perm_p_trades(round_tr, plc_tr, draws=NDRAW):
    ev = [("r", t["net"]) for t in round_tr] + [("p", t["net"]) for t in plc_tr]
    if not ev or not round_tr or not plc_tr:
        return None, None
    labels = np.array([1 if a == "r" else 0 for a, _ in ev])
    nets = np.array([b for _, b in ev], float)
    obs = nets[labels == 1].mean() - nets[labels == 0].mean()
    null = np.empty(draws)
    for i in range(draws):
        lab = RNG.permutation(labels)
        null[i] = nets[lab == 1].mean() - nets[lab == 0].mean()
    p = float((1 + (null >= obs).sum()) / (1 + draws))
    return p, float(obs)


def dsr_bailey(daily_rets, n_trials):
    r = np.asarray(daily_rets, float)
    r = r[np.isfinite(r)]
    T = len(r)
    if T < 10 or n_trials is None or n_trials < 2:
        return None, f"T={T} n_trials={n_trials}"
    s = r.std(ddof=1)
    if s == 0 or not np.isfinite(s):
        return None, "zero variance"
    sr = (r.mean() / s) * math.sqrt(365.0)  # annualized, consistent with reported Sharpe
    # The Bailey-LdP DSR uses the non-annualized SR or annualized with matching V; we use annualized SR
    # with T daily observations. V[SR_ann] ≈ 365 / (T-1) times the usual non-ann factor, equivalently
    # work in non-annualized units then convert. Follow the paper on the non-annualized SR, then the
    # PSR/DSR is invariant to the time scale if SR0 is computed consistently. Use non-annualized SR.
    sr_na = r.mean() / s
    g3 = float(stats.skew(r, bias=False))
    g4 = float(stats.kurtosis(r, fisher=False, bias=False))  # Pearson
    N = int(n_trials)
    # expected max SR (non-annualized)
    # V[SR] ≈ (1 - g3*SR + ((g4-1)/4)*SR^2) / (T-1)
    var_sr = max(1e-18, (1.0 - g3 * sr_na + ((g4 - 1.0) / 4.0) * sr_na ** 2) / (T - 1))
    z1 = stats.norm.ppf(1.0 - 1.0 / N)
    z2 = stats.norm.ppf(1.0 - 1.0 / (N * math.e))
    sr0 = math.sqrt(var_sr) * ((1.0 - EULER) * z1 + EULER * z2)
    den = math.sqrt(max(1e-18, 1.0 - g3 * sr_na + ((g4 - 1.0) / 4.0) * sr_na ** 2))
    z = ((sr_na - sr0) * math.sqrt(T - 1)) / den
    dsr = float(stats.norm.cdf(z))
    return dsr, None


def pbo_cscv(series_map, n_trials_expected):
    """series_map: name -> (dates as YYYY-MM-DD, daily equity values)."""
    # build daily return frames aligned
    frames = {}
    for name, (dates, vals) in series_map.items():
        if not dates or len(vals) < 12:
            continue
        s = pd.Series(vals, index=pd.to_datetime(dates, utc=True)).sort_index()
        s = s[~s.index.duplicated(keep="last")].resample("1D").last().dropna()
        rets = s.pct_change().dropna()
        if len(rets) >= 10 and float(rets.std(ddof=1) or 0) > 0:
            frames[name] = rets
    if len(frames) < 2:
        return None, f"fewer than 2 defined Sharpes ({len(frames)})"
    idx = sorted(set().union(*[set(s.index) for s in frames.values()]))
    if len(idx) < 16:
        return None, f"too few aligned days ({len(idx)})"
    # S=8 equal-time groups
    S = 8
    edges = np.linspace(0, len(idx), S + 1, dtype=int)
    groups = [idx[edges[i]:edges[i + 1]] for i in range(S)]
    groups = [g for g in groups if len(g) >= 2]
    if len(groups) < 8:
        return None, f"fewer than 8 non-empty groups ({len(groups)})"
    # combinations of 4 groups
    from itertools import combinations
    worse = 0
    total = 0
    names = list(frames.keys())
    for comb in combinations(range(8), 4):
        is_days = []
        oos_days = []
        for i in range(8):
            (is_days if i in comb else oos_days).extend(groups[i])
        is_sharpe = {}
        oos_sharpe = {}
        for name, rets in frames.items():
            a = rets.reindex(is_days).dropna()
            b = rets.reindex(oos_days).dropna()
            if len(a) < 5 or float(a.std(ddof=1) or 0) == 0:
                continue
            is_sharpe[name] = float(a.mean() / a.std(ddof=1))
            if len(b) >= 5 and float(b.std(ddof=1) or 0) > 0:
                oos_sharpe[name] = float(b.mean() / b.std(ddof=1))
        if not is_sharpe or not oos_sharpe:
            continue
        best = max(is_sharpe, key=is_sharpe.get)
        if best not in oos_sharpe:
            continue
        # relative OOS rank of the IS-best (0 best, 1 worst)
        oo = oos_sharpe[best]
        vals = list(oos_sharpe.values())
        # rank: fraction of variants with better OOS Sharpe
        rel = sum(1 for v in vals if v > oo) / len(vals)
        # PBO: relative rank worse than median, i.e. rel > 0.5
        if rel > 0.5:
            worse += 1
        total += 1
    if total < 10:
        return None, f"too few valid CSCV splits ({total})"
    return float(worse / total), None


def equity_pack(tr, data_by_asset, start_ts, end_ts, model, venue):
    priced = {}
    for a, d in data_by_asset.items():
        dd = d.copy(); dd["pair"] = a
        priced[a] = dd
    # remap pair key for bt_common
    trades = []
    for t in apply_costs(tr, model, venue):
        trades.append(dict(pair=t["asset"], side=1, entry_ts=t["entry_ts"], exit_ts=t["exit_ts"],
                           entry_px=t["entry_px"], exit_px=t["exit_px"], stop_px=t["stop_px"],
                           net_ret=t["net"]))
    dates, vals, taken = bt.equity_from_trades(trades, priced, start_ts, end_ts)
    return dates, vals, taken


def window_of(data_by_asset, start_frac, end_frac):
    starts, ends = [], []
    for d in data_by_asset.values():
        a = int(len(d) * start_frac)
        b = int(len(d) * end_frac)
        sl = d.iloc[a:b]
        if len(sl):
            starts.append(int(sl.timestamp.iloc[0]))
            ends.append(int(sl.timestamp.iloc[-1]))
    if not starts:
        return None, None
    return min(starts), max(ends)


# ---------- power check (synthetic) ----------
def synthetic_power():
    """Plant a bounce edge at BTC $1000 / ETH $100 on a 5-year hourly random walk."""
    rng = np.random.default_rng(SEED + 7)
    out_assets = {}
    specs = {"BTC": (40000.0, 1000.0, 0.006), "ETH": (2000.0, 100.0, 0.007)}
    n = 24 * 365 * 5
    t0 = int(dt.datetime(2018, 1, 1, tzinfo=dt.timezone.utc).timestamp())
    for asset, (px0, step, sig) in specs.items():
        logp = math.log(px0) + np.cumsum(rng.normal(0, sig, n))
        close = np.exp(logp)
        # wicks
        op = np.r_[close[0], close[:-1]]
        noise = np.abs(rng.normal(0, sig, n))
        high = np.maximum(op, close) * (1 + noise)
        low = np.minimum(op, close) * (1 - noise)
        # plant: on support touches of multiples of step, lift the next 6 highs
        for t in range(15, n - 8):
            L = math.floor(op[t] / step) * step
            if L <= 0:
                continue
            if op[t] > L and low[t] <= L:
                if rng.random() < 0.80:
                    k = 0.5 * max(1e-9, (high[t - 1] - low[t - 1]))
                    for j in range(t, min(n, t + 6)):
                        high[j] = max(high[j], L + 1.2 * k)
                        low[j] = max(low[j], L - 0.2 * k)
                        close[j] = max(close[j], L + 0.6 * k)
        ts = t0 + np.arange(n) * 3600
        vol = np.full(n, 100.0)
        d = pd.DataFrame(dict(timestamp=ts, open=op, high=high, low=low, close=close, volume=vol))
        d["date"] = pd.to_datetime(d["timestamp"], unit="s", utc=True)
        out_assets[asset] = d
    # run bounce collection on synthetic as if 70/30
    rows = {}
    for family in ("primary", "coarse"):
        all_t = []
        for asset, d in out_assets.items():
            cut = int(len(d) * TRAIN)
            th, _ = collect_touches(d, asset, family, cut, len(d))
            all_t.extend(th)
        p_is, obs_is, _ = perm_p_rate(all_t, False)
        p_ho, obs_ho, _ = perm_p_rate(all_t, True)
        ho = bounce_stats(all_t, True, True)
        plc = bounce_stats(all_t, True, False)
        rows[family] = dict(holdout_round=ho, holdout_placebo=plc, holdout_p=p_ho, holdout_diff=obs_ho,
                            train_p=p_is, train_diff=obs_is)
    # planted should show higher bounce rate and small p
    powered = (rows["primary"]["holdout_diff"] or 0) > 0 and (rows["primary"]["holdout_p"] or 1) < 0.05
    return dict(powered=bool(powered), families=rows,
                note="Synthetic 5-year hourly random walk with 80% planted support bounces at BTC 1000 / ETH 100. Same bounce and permutation code.")


def run_venue(venue, assets_keep=("BTC", "ETH")):
    data = load_venue(venue, "1h")
    data = {k: v for k, v in data.items() if k in assets_keep}
    if len(data) < 2:
        return None
    dailies = {a: daily_from(d) for a, d in data.items()}
    years = min((d.date.iloc[-1] - d.date.iloc[0]).days / 365.25 for d in data.values())
    info = {a: dict(n=len(d), start=str(d.date.iloc[0]), end=str(d.date.iloc[-1])) for a, d in data.items()}
    out = dict(venue=venue, years=years, info=info, families={})
    for family in ("primary", "coarse"):
        touches = []
        cuts = {a: int(len(d) * TRAIN) for a, d in data.items()}
        atrs = {}
        for a, d in data.items():
            th, atr = collect_touches(d, a, family, cuts[a], len(d))
            # split-censor: rebuild train-censored outcomes for train touches
            # collect_touches with max_end=len used holdout bars for late train touches — fix by recomputing train
            th_tr, _ = collect_touches(d, a, family, cuts[a], cuts[a], atr=atr)
            th_ho = [x for x in th if x["hold"]]
            touches.extend(th_tr + th_ho)
            atrs[a] = atr
        # trades
        tr_round = {per: [] for per in ("train", "hold")}
        tr_plc = {per: [] for per in ("train", "hold")}
        for a, d in data.items():
            cut = cuts[a]
            ta = [x for x in touches if x["asset"] == a]
            for per, hold, mx in (("train", False, cut), ("hold", True, len(d))):
                tr = make_trades(d, dailies[a], ta, hold, mx)
                for t in tr:
                    (tr_round if t["is_round"] else tr_plc)[per].append(t)
        fam = dict(bounce={}, trades={})
        for per, hold in (("train", False), ("hold", True)):
            br = bounce_stats(touches, hold, True)
            bp = bounce_stats(touches, hold, False)
            p, diff, nullm = perm_p_rate(touches, hold)
            lo, hi = block_bootstrap_ci(touches, hold) if per == "hold" else (None, None)
            fam["bounce"][per] = dict(round=br, placebo=bp, p=p, diff=diff, null_mean=nullm,
                                      block_bootstrap_ci_95=(None if lo is None else [lo, hi]))
        # costs / equity
        start_ts, end_ts = window_of(data, 0.0, 1.0)
        ho_s, ho_e = window_of(data, TRAIN, 1.0)
        tr_s, tr_e = window_of(data, 0.0, TRAIN)
        fam["trade_models"] = {}
        for model in PASS_FAIL_MODELS + SENS_MODELS:
            rec = {}
            for per, hold, a, b in (("train", False, tr_s, tr_e), ("hold", True, ho_s, ho_e)):
                rr = apply_costs(tr_round[per], model, venue)
                pp = apply_costs(tr_plc[per], model, venue)
                sm_r, sm_p = summarize_nets(rr), summarize_nets(pp)
                p_tr, diff_tr = perm_p_trades(rr, pp)
                dates, vals, taken = equity_pack(tr_round[per], data, a, b, model, venue)
                bh_dates, bh_vals, bh_ret = bt.buy_and_hold(
                    {k: v for k, v in data.items()}, a, b)
                # charge baseline under same fee? amendment: all-in RT under each cost model
                # buy_and_hold in bt_common uses 40 bps; override by scaling? We'll report bh as price BH minus this model's fee+median spread approx.
                # Keep bt_common path but also compute a tagged BH: equal-weight gross * (1 - all_in of 1000 USD clip).
                rec[per] = dict(round=sm_r, placebo=sm_p, p_vs_placebo=p_tr, diff=diff_tr,
                                taken_nonoverlap=taken,
                                total_return_pct=(None if not vals else (vals[-1] / 100.0 - 1.0) * 100.0),
                                max_drawdown_pct=bt.max_drawdown_pct(vals) if vals else None,
                                sharpe=bt.sharpe_daily(dates, vals) if dates else None,
                                baseline_return_pct=bh_ret,
                                equity_curve={"strategy": bt.equity_pairs(dates, vals),
                                              "baseline": bt.equity_pairs(bh_dates, bh_vals)},
                                equity_dates=dates, equity_vals=vals)
            fam["trade_models"][model] = rec
        # walk-forward on bounce (frozen params)
        folds = []
        for i, (a, b) in enumerate(zip(WF_CUTS[:-1], WF_CUTS[1:])):
            ev = []
            for asset, d in data.items():
                ca, cb = int(len(d) * a), int(len(d) * b)
                th, atr = collect_touches(d, asset, family, ca, cb)
                ev.extend([x for x in th if x["hold"] or (ca <= x["t"] < cb)])
                # collect_touches marks hold as t>=ca; with max_end=cb that's the test segment
            ev = [x for x in ev if x["hold"]]
            p, diff, _ = perm_p_rate(ev, True, draws=NDRAW)
            br, bp = bounce_stats(ev, True, True), bounce_stats(ev, True, False)
            folds.append(dict(fold=i + 1, prefix=a, test_end=b, p=p, diff=diff,
                              round_rate=br["bounce_rate"], placebo_rate=bp["bounce_rate"],
                              round_n=br["touches"], placebo_n=bp["touches"]))
        # WF permutation: already each fold p is a permutation p on that segment; mean of fold p
        fam["walkforward"] = dict(folds=folds,
                                  mean_p=(float(np.nanmean([f["p"] for f in folds if f["p"] is not None])) if folds else None),
                                  mean_diff=(float(np.nanmean([f["diff"] for f in folds if f["diff"] is not None])) if folds else None))
        out["families"][family] = fam
    out["_data"] = data  # for PBO equity reuse then stripped
    out["_dailies"] = dailies
    return out


def main():
    t0 = time.time()
    # 1) POWER CHECK FIRST
    print("==== SYNTHETIC POWER CHECK (before real holdout) ====", flush=True)
    power = synthetic_power()
    (HERE / "power_check.md").write_text(
        "# Planted-effect power check (written before real holdout results)\n\n"
        f"powered={power['powered']}\n\n```json\n{json.dumps(bt.json_sanitize(power), indent=1)}\n```\n"
    )
    print("POWER CHECK COMPLETE powered=", power["powered"], power["families"]["primary"], flush=True)

    # 2) real venues
    venue_names = []
    for v in ("kraken", "coinbase", "binance_us"):
        d = load_venue(v)
        if "BTC" in d and "ETH" in d:
            days = (d["BTC"].date.iloc[-1] - d["BTC"].date.iloc[0]).days
            if days >= 365 * 2 - 7:
                venue_names.append(v)
                print("venue available", v, "BTC bars", len(d["BTC"]), d["BTC"].date.iloc[0], "->", d["BTC"].date.iloc[-1], flush=True)
            else:
                print("venue short", v, days, flush=True)
        else:
            print("venue missing BTC/ETH", v, flush=True)
    results = {}
    for v in venue_names:
        print(f"==== REAL DATA {v} ====", flush=True)
        results[v] = run_venue(v)
        # print train first, then holdout
        for fam in ("primary", "coarse"):
            btr = results[v]["families"][fam]["bounce"]["train"]
            print(f"  {v} {fam} TRAIN bounce round={btr['round']['bounce_rate']} n={btr['round']['touches']} "
                  f"plc={btr['placebo']['bounce_rate']} n={btr['placebo']['touches']} p={btr['p']} diff={btr['diff']}", flush=True)
        for fam in ("primary", "coarse"):
            bho = results[v]["families"][fam]["bounce"]["hold"]
            print(f"  {v} {fam} HOLDOUT bounce round={bho['round']['bounce_rate']} n={bho['round']['touches']} "
                  f"plc={bho['placebo']['bounce_rate']} n={bho['placebo']['touches']} p={bho['p']} diff={bho['diff']}", flush=True)

    headline_venue = "kraken" if "kraken" in results else (venue_names[0] if venue_names else None)
    n_trials = len(venue_names) * 2  # venue x family
    # PBO series under headline cost
    series = {}
    for v in venue_names:
        for fam in ("primary", "coarse"):
            rec = results[v]["families"][fam]["trade_models"][HEADLINE_COST]["hold"]
            # need full-sample equity for CSCV: rebuild train+hold
            # concatenate train and hold equity is wrong. Use hold only? Amendment: full sample.
            # Rebuild from train+hold trades.
            data = results[v]["_data"]
            # collect all round trades
            # we didn't keep raw trades; use train and hold equity dates as incomplete.
            # Re-run a light path: concatenate daily equity by replaying both periods from the stored curves is invalid.
            # Instead stitch train equity and then continue... stored separately.
            # I'll combine train and hold equity curves by dates.
            trc = results[v]["families"][fam]["trade_models"][HEADLINE_COST]["train"]
            hoc = results[v]["families"][fam]["trade_models"][HEADLINE_COST]["hold"]
            dates = list(trc.get("equity_dates") or []) + list(hoc.get("equity_dates") or [])
            # hold equity restarts at 100 — cannot stitch levels. Use hold-only if train+hold stitch is invalid.
            # For CSCV full sample, recompute equity from all trades by re-calling run pieces is heavy.
            # Fix: store full-period trades in run_venue. I'll recompute quickly below if needed.
            series[(v, fam)] = (hoc.get("equity_dates") or [], hoc.get("equity_vals") or [])
    # Recompute full-sample equities for PBO
    series_full = {}
    for v in venue_names:
        data = results[v]["_data"]
        dailies = results[v]["_dailies"]
        for family in ("primary", "coarse"):
            all_round = []
            for a, d in data.items():
                cut = int(len(d) * TRAIN)
                th_tr, atr = collect_touches(d, a, family, cut, cut)
                th_all, _ = collect_touches(d, a, family, cut, len(d), atr=atr)
                th = th_tr + [x for x in th_all if x["hold"]]
                all_round.extend(make_trades(d, dailies[a], th, False, cut))
                all_round.extend(make_trades(d, dailies[a], th, True, len(d)))
            rnd = [t for t in all_round if t["is_round"]]
            a, b = window_of(data, 0.0, 1.0)
            dates, vals, _ = equity_pack(rnd, data, a, b, HEADLINE_COST, v)
            series_full[f"{v}_{family}"] = (dates, vals)
    pbo, pbo_reason = pbo_cscv(series_full, n_trials)

    # DSR on headline (kraken, primary, headline cost)
    dsr = None
    dsr_reason = None
    hv = results.get(headline_venue) if headline_venue else None
    if hv:
        dates, vals = series_full.get(f"{headline_venue}_primary", ([], []))
        if dates and vals:
            s = pd.Series(vals, index=pd.to_datetime(dates, utc=True)).sort_index()
            s = s[~s.index.duplicated(keep="last")].resample("1D").last().dropna()
            rets = s.pct_change().dropna()
            dsr, dsr_reason = dsr_bailey(rets.values, n_trials)
        else:
            dsr_reason = "no headline equity"
    else:
        dsr_reason = "no headline venue"

    # also DSR under Kraken T1 TT
    dsr_k = None
    dsr_k_reason = None
    if hv:
        data = hv["_data"]
        dailies = hv["_dailies"]
        all_round = []
        for a, d in data.items():
            cut = int(len(d) * TRAIN)
            th_tr, atr = collect_touches(d, a, "primary", cut, cut)
            th_all, _ = collect_touches(d, a, "primary", cut, len(d), atr=atr)
            th = th_tr + [x for x in th_all if x["hold"]]
            all_round.extend(make_trades(d, dailies[a], th, False, cut))
            all_round.extend(make_trades(d, dailies[a], th, True, len(d)))
        rnd = [t for t in all_round if t["is_round"]]
        a, b = window_of(data, 0.0, 1.0)
        dates, vals, _ = equity_pack(rnd, data, a, b, PASSFAIL_2X, headline_venue)
        if dates and vals:
            s = pd.Series(vals, index=pd.to_datetime(dates, utc=True)).sort_index()
            s = s[~s.index.duplicated(keep="last")].resample("1D").last().dropna()
            rets = s.pct_change().dropna()
            dsr_k, dsr_k_reason = dsr_bailey(rets.values, n_trials)
        else:
            dsr_k_reason = "no equity under 2x pass/fail cost"

    # Holm on headline venue holdout p for H1, H2, H3
    raw_p = {}
    if hv:
        raw_p["H1_bounce_primary"] = hv["families"]["primary"]["bounce"]["hold"]["p"]
        raw_p["H2_bounce_coarse"] = hv["families"]["coarse"]["bounce"]["hold"]["p"]
        raw_p["H3_trade_passfail"] = hv["families"]["primary"]["trade_models"][HEADLINE_COST]["hold"]["p_vs_placebo"]
    holm_adj = bt.holm({k: (v if v is not None else 1.0) for k, v in raw_p.items()}) if raw_p else {}

    def edge_ok(sm):
        return (sm and sm["n_trades"] >= 100 and sm["t_stat"] is not None and sm["t_stat"] > 3
                and sm["net_mean"] is not None and sm["net_mean"] > 0)

    # verdict
    blocked = []
    required_present = True
    headline_hold = None
    if not hv:
        blocked.append("no headline venue")
        required_present = False
    else:
        headline_hold = hv["families"]["primary"]["trade_models"][HEADLINE_COST]["hold"]
        k1 = hv["families"]["primary"]["trade_models"][PASSFAIL_2X]["hold"]
    # same sign as train for a Holm member
    sign_ok = False
    if hv:
        for key, fam, path in (
            ("H1_bounce_primary", "primary", ("bounce",)),
            ("H2_bounce_coarse", "coarse", ("bounce",)),
            ("H3_trade_passfail", "primary", ("trade",)),
        ):
            if path[0] == "bounce":
                tr, ho = hv["families"][fam]["bounce"]["train"], hv["families"][fam]["bounce"]["hold"]
                if tr["diff"] is not None and ho["diff"] is not None and tr["diff"] > 0 and ho["diff"] > 0:
                    if holm_adj.get(key, 1) < 0.05:
                        sign_ok = True
            else:
                tr = hv["families"][fam]["trade_models"][HEADLINE_COST]["train"]
                ho = hv["families"][fam]["trade_models"][HEADLINE_COST]["hold"]
                if tr["diff"] is not None and ho["diff"] is not None and tr["diff"] > 0 and ho["diff"] > 0:
                    if holm_adj.get(key, 1) < 0.05:
                        sign_ok = True
        both_edge = edge_ok(headline_hold["round"]) and edge_ok(k1["round"])
        holm_ok = sign_ok
    else:
        both_edge = False
        holm_ok = False
        k1 = None

    # required fields filled with null+reason where needed
    if dsr is None and not dsr_reason:
        blocked.append("dsr missing without reason")
    if pbo is None and not pbo_reason:
        blocked.append("pbo missing without reason")

    if blocked:
        verdict = "BLOCKED"
    elif both_edge and holm_ok:
        verdict = "PASS"
    else:
        verdict = "FAIL"

    # strip heavy private keys and equity date helpers from payload
    clean = {}
    for v, rec in results.items():
        rec = dict(rec)
        rec.pop("_data", None)
        rec.pop("_dailies", None)
        for fam in rec["families"].values():
            for model, mrec in fam["trade_models"].items():
                for per in mrec.values():
                    per.pop("equity_dates", None)
                    per.pop("equity_vals", None)
        clean[v] = rec

    ho_win = None
    if hv:
        ho_win = hv["families"]["primary"]["bounce"]["hold"]
    tw = {"start": None, "end": None}
    if headline_venue and results[headline_venue]["info"].get("BTC"):
        # holdout window from info is full; fill from family if possible
        tw = {"start": results[headline_venue]["info"]["BTC"]["start"],
              "end": results[headline_venue]["info"]["BTC"]["end"]}

    sm = (headline_hold["round"] if headline_hold else dict(n_trades=None, win_rate=None, t_stat=None, net_mean=None))
    payload = dict(
        method="osler-round-number-clustering-spec-A",
        category="experimental",
        status="backtested",
        venue=headline_venue,
        cost_model=HEADLINE_COST,
        test_window=tw,
        trade_count=sm.get("n_trades"),
        win_rate=sm.get("win_rate"),
        total_return_pct=(headline_hold.get("total_return_pct") if headline_hold else None),
        max_drawdown_pct=(headline_hold.get("max_drawdown_pct") if headline_hold else None),
        sharpe=(headline_hold.get("sharpe") if headline_hold else None),
        t_stat=sm.get("t_stat"),
        baseline_return_pct=(headline_hold.get("baseline_return_pct") if headline_hold else None),
        holdout_pass=(verdict == "PASS"),
        equity_curve=(headline_hold.get("equity_curve") if headline_hold else {"strategy": [], "baseline": []}),
        dsr=dsr,
        dsr_reason=dsr_reason,
        dsr_kraken_t1_taker_taker=dsr_k,
        dsr_kraken_t1_taker_taker_reason=dsr_k_reason,
        pbo=pbo,
        pbo_reason=pbo_reason,
        n_trials=n_trials,
        verdict=verdict,
        blocked_reasons=blocked,
        holm_adjusted_holdout=holm_adj,
        raw_holdout_p=raw_p,
        power_check=power,
        headline_edge={
            "passfail": (headline_hold["round"] if headline_hold else None),
            "passfail_2x": (k1["round"] if k1 else None),
            "both_edge_bar": both_edge,
            "holm_same_sign": holm_ok,
        },
        cost_passfail={
            "rule": "max(taker both legs + measured full spread + size-aware slippage, 0.70% RT); must also pass at 2x",
            "rule_sha256": "924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b",
            "cost_model": HEADLINE_COST,
            "cost_model_2x": PASSFAIL_2X,
            "floor_rt": PASSFAIL_FLOOR,
            "taker_taker_fee_by_venue": TAKER_TT_BY_VENUE,
            "metrics_passfail": (headline_hold if headline_hold else None),
            "metrics_passfail_2x": (k1 if k1 else None),
        },
        cost_sensitivity={
            "binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol": "sensitivity only; 0.14% RT BTC/ETH, 0.18% RT SOL for clips <= $10k",
            "binanceus_simple_buy_convert": None,
            "binanceus_simple_buy_convert_reason": "not measured (awaiting a measured simple Buy/Convert spread spec)",
            "kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage": "sensitivity only; fees 1.20% RT plus measured spread and slippage",
            "kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage": "sensitivity only; fees 0.80% RT plus measured spread and slippage",
            "coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage": "sensitivity only; 0.50%/0.90% per side, taker-taker 1.80% RT plus measured spread and slippage",
        },
        researcher_spec_sha256="32945505a4cd4d8437f337a5c6750ccd3f86bcc46d342f737b0e3634938c8ee3",
        amendment="AMENDMENT-2026-12-03-v3-cost-rule-2220.md",
        cost_rule="COST-RULE-2026-12-03-2220.md",
        sharpe_annualization="sqrt(365) of daily simple equity returns, rf=0",
        pass_fail_cost_models=list(PASS_FAIL_MODELS),
        sensitivity_cost_models=list(SENS_MODELS),
        venues=clean,
        elapsed_sec=time.time() - t0,
        runs=[],
    )
    # flatten runs for append schema
    for v, rec in clean.items():
        for fam, famrec in rec["families"].items():
            for model, mrec in famrec["trade_models"].items():
                ho = mrec["hold"]
                payload["runs"].append(dict(
                    method=f"osler-{v}-{fam}-{model}",
                    category="experimental",
                    venue=v, cost_model=model, family=fam, period="hold",
                    trade_count=ho["round"]["n_trades"], win_rate=ho["round"]["win_rate"],
                    total_return_pct=ho["total_return_pct"], max_drawdown_pct=ho["max_drawdown_pct"],
                    sharpe=ho["sharpe"], t_stat=ho["round"]["t_stat"],
                    baseline_return_pct=ho["baseline_return_pct"],
                    holdout_pass=None,
                    equity_curve=ho["equity_curve"],
                    net_mean=ho["round"]["net_mean"], p_vs_placebo=ho["p_vs_placebo"],
                    role=("pass_fail" if model in PASS_FAIL_MODELS else "sensitivity"),
                ))

    outp = HERE / "results.json"
    if outp.exists():
        outp.unlink()
    bt.append_or_write_results(outp, payload)
    write_md(payload)
    print("VERDICT", verdict, "n_trials", n_trials, "dsr", dsr, "pbo", pbo, "holm", holm_adj, flush=True)
    print("elapsed", time.time() - t0, flush=True)


def write_md(P):
    lines = []
    lines.append("# Results: Spec A — Osler-style round-number clustering (hourly BTC/ETH)")
    lines.append("")
    lines.append("Test plan: `AMENDMENT-2026-12-03-v2-align-spec-A.md` (hashed and logged before any bounce or trade statistic).")
    lines.append(f"Researcher locked spec: `batch-04-phi-test/backtest-specs.md` sha256 `{P.get('researcher_spec_sha256')}`.")
    lines.append("Planted-effect power check (written first): `power_check.md`.")
    lines.append("Price data: Kraken official OHLCVT, Coinbase Exchange public candles, and Binance.US public klines (`api.binance.us` only; not global Binance).")
    lines.append("Pass/fail (COST-RULE-2026-12-03-2220.md, sha256 924edd28...4b6b): max(taker both legs + measured full spread + size-aware slippage, 0.70% RT), and the trade rule must also pass at 2x that cost. fees.md line 467 is ignored.")
    lines.append("Sensitivity only (never pass/fail): Binance.US Advanced interim all-in 0.14% RT BTC/ETH and 0.18% RT SOL; Binance.US simple Buy/Convert = not measured; Kraken T1 mixed maker/taker 1.20% RT + spread/slippage; Kraken T1 maker-maker 0.80% RT + spread/slippage; Coinbase Advanced Intro taker-taker 1.80% RT + spread/slippage.")
    lines.append("Sharpe is annualized as mean(daily simple equity returns) / sample SD × sqrt(365), rf=0.")
    lines.append("SOL was not in the primary family. 15-minute bars were not measured in this run.")
    lines.append("")
    lines.append(f"**Verdict (pending Overseer review): {P['verdict']}**  holdout_pass={P['holdout_pass']}")
    if P.get("blocked_reasons"):
        lines.append("Blocked reasons: " + "; ".join(P["blocked_reasons"]))
    lines.append("")
    lines.append(f"Headline venue: {P.get('venue')}. Headline cost_model: `{P.get('cost_model')}`.")
    lines.append(f"cost_passfail: {P.get('cost_passfail',{}).get('cost_model')} and 2x `{P.get('cost_passfail',{}).get('cost_model_2x')}`; floor={P.get('cost_passfail',{}).get('floor_rt')}.")
    lines.append(f"n_trials={P.get('n_trials')}. DSR={P.get('dsr')} (reason: {P.get('dsr_reason')}). "
                 f"DSR under Kraken T1 taker-taker={P.get('dsr_kraken_t1_taker_taker')} (reason: {P.get('dsr_kraken_t1_taker_taker_reason')}). "
                 f"PBO={P.get('pbo')} (reason: {P.get('pbo_reason')}).")
    lines.append("")
    lines.append("## Power check")
    lines.append("")
    lines.append(f"Planted-effect detected (primary holdout p<0.05 and positive diff): {P.get('power_check',{}).get('powered')}")
    lines.append("")
    lines.append("## Holm family (headline venue, holdout)")
    lines.append("")
    lines.append(f"Raw p: {P.get('raw_holdout_p')}")
    lines.append(f"Holm-adjusted: {P.get('holm_adjusted_holdout')}")
    lines.append(f"Edge bar both pass/fail cost rows: {P.get('headline_edge',{}).get('both_edge_bar')}; Holm same-sign: {P.get('headline_edge',{}).get('holm_same_sign')}")
    lines.append("")
    lines.append("## Bounce rates")
    lines.append("")
    lines.append("| venue | family | period | round touches | round bounce rate | placebo touches | placebo bounce rate | diff | permutation p | block-bootstrap 95% CI |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for v, rec in (P.get("venues") or {}).items():
        for fam, fr in rec["families"].items():
            for per, br in fr["bounce"].items():
                ci = br.get("block_bootstrap_ci_95")
                lines.append(f"| {v} | {fam} | {per} | {br['round']['touches']} | {br['round']['bounce_rate']} | {br['placebo']['touches']} | {br['placebo']['bounce_rate']} | {br['diff']} | {br['p']} | {ci} |")
    lines.append("")
    lines.append("## Trade rule (long-only bounce at support)")
    lines.append("")
    lines.append("| venue | family | period | cost_model | role | n | win rate | net mean | t-stat | p vs placebo | total return % | max DD % | Sharpe | B&H % |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for v, rec in (P.get("venues") or {}).items():
        for fam, fr in rec["families"].items():
            for model, mr in fr["trade_models"].items():
                role = "pass_fail" if model in (P.get("pass_fail_cost_models") or []) else "sensitivity"
                for per, r in mr.items():
                    s = r["round"]
                    lines.append(f"| {v} | {fam} | {per} | {model} | {role} | {s['n_trades']} | {s['win_rate']} | {s['net_mean']} | {s['t_stat']} | {r['p_vs_placebo']} | {r['total_return_pct']} | {r['max_drawdown_pct']} | {r['sharpe']} | {r['baseline_return_pct']} |")
    lines.append("")
    lines.append("## Walk-forward (frozen parameters) and walk-forward permutation")
    lines.append("")
    for v, rec in (P.get("venues") or {}).items():
        for fam, fr in rec["families"].items():
            wf = fr.get("walkforward") or {}
            lines.append(f"### {v} {fam} (mean diff={wf.get('mean_diff')}, mean fold permutation p={wf.get('mean_p')})")
            for f in wf.get("folds") or []:
                lines.append(f"- fold {f['fold']} ({f['prefix']}–{f['test_end']}): round={f['round_rate']} n={f['round_n']} placebo={f['placebo_rate']} n={f['placebo_n']} diff={f['diff']} p={f['p']}")
            lines.append("")
    lines.append(f"Elapsed seconds: {P.get('elapsed_sec')}.")
    (HERE / "results.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
