"""Round 2 common helpers (loading, native bars, ATR, eligibility). SIGNAL SUPPORT ONLY: no returns, no P&L, no outcome statistic.
Spec: ../PREREG-round2-2026-12-04.md sections 2 and 4."""
from pathlib import Path
import numpy as np, pandas as pd
SNAP = Path(__file__).resolve().parent.parent / "data-snapshot"
TRAIN_START = 1640995200      # 2022-01-01 00:00:00 UTC
TRAIN_END_EXCL = 1751328000   # 2025-07-01 00:00:00 UTC
END_EXCL = 1796342400         # 2026-12-04 00:00:00 UTC (holdout end 2026-12-03 23:59:59 UTC)
BAR = {"4h": 14400, "1d": 86400, "1w": 604800}
COINS = sorted(p.stem for p in (SNAP / "1h").glob("*.parquet"))
# fixed constants, spec section 4.5 / variant files
MAXHOLD = {"4h": 30, "1d": 20, "1w": 8}
MINHOLD = {"4h": 6, "1d": 3, "1w": 2}
COOLDOWN = {"4h": 6, "1d": 3, "1w": 2}

def load_raw(tf, coin):
    return pd.read_parquet(SNAP / tf / f"{coin}.parquet").sort_values("ts").drop_duplicates("ts").reset_index(drop=True)

def native(coin, tf):
    """Native closed bars on a uniform grid (missing bars = NaN rows). Columns o,h,l,c,v indexed by bar-open ts."""
    if tf == "4h":
        h = load_raw("1h", coin); b = (h.ts // 14400) * 14400
        g = h.groupby(b); n = g.ts.count()
        df = pd.DataFrame({"o": g.o.first(), "h": g.h.max(), "l": g.l.min(), "c": g.c.last(), "v": g.v.sum()})[n == 4]
    elif tf == "1d":
        df = load_raw("1d", coin).set_index("ts")[["o", "h", "l", "c", "v"]]
    elif tf == "1w":
        d = load_raw("1d", coin); day = d.ts // 86400; wk = (day - (day + 3) % 7) * 86400
        g = d.groupby(wk); n = g.ts.count()
        df = pd.DataFrame({"o": g.o.first(), "h": g.h.max(), "l": g.l.min(), "c": g.c.last(), "v": g.v.sum()})[n == 7]
    else:
        raise ValueError(tf)
    df = df[(df.index + BAR[tf]) <= END_EXCL]
    full = np.arange(df.index.min(), df.index.max() + 1, BAR[tf])
    return df.reindex(full)

def atr_wilder(h, l, c, n=14):
    """Wilder ATR on a uniform grid; NaN where any needed bar is missing. ATR[t] uses bars up to and including t."""
    tr = np.maximum(h[1:] - l[1:], np.maximum(np.abs(h[1:] - c[:-1]), np.abs(l[1:] - c[:-1])))
    tr = np.concatenate([[np.nan], tr]); out = np.full(len(c), np.nan)
    if len(c) <= n: return out
    cur = np.nan
    for t in range(n, len(c)):
        if np.isnan(tr[t]): cur = np.nan; continue
        if np.isnan(cur):
            w = tr[t - n + 1:t + 1]
            if np.isnan(w).any(): continue
            cur = w.mean()
        else:
            cur = (cur * (n - 1) + tr[t]) / n
        out[t] = cur
    return out

def eligible_from(df, warmup_bars, tf):
    """Index position of the first bar a coin may signal on: >= 2022-01-01 and >= first bar + warm-up bars (point-in-time)."""
    first = np.flatnonzero(~np.isnan(df.c.values))[0]
    start_pos = first + warmup_bars - 1                     # the bar at which `warmup_bars` bars exist
    ts = df.index.values
    t0 = np.searchsorted(ts, TRAIN_START)                   # first bar at or after 2022-01-01
    return max(start_pos, t0)

def block_slice(df, pos_from, block):
    """positions of bars whose SIGNAL time (bar close = next-bar fill time) falls inside the block. train: fill before 2025-07-01 00:00 UTC."""
    ts = df.index.values; close = ts + (ts[1] - ts[0])
    if block == "train": m = close < TRAIN_END_EXCL
    else: m = (close > TRAIN_END_EXCL) & (close <= END_EXCL)
    pos = np.arange(len(ts)); return pos[m & (pos >= pos_from)]
