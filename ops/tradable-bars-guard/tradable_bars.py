"""Tradable-bar guard for Block A crypto backtests.

Rule: RULES.md "No trades on placeholder or zero-volume bars" (added 2026-12-27 14:22:07 MST).
A bar is NOT tradable when it is marked placeholder, or when its volume is zero,
negative, or missing. This module never reads price files itself; callers pass
arrays they already loaded through ops/block-a-guard/block_a_loader.py.

Functions
---------
tradable_mask(placeholder, volume)      -> bool array, True where a fill is allowed
next_tradable(mask)                    -> int array, index of the next tradable bar at or
                                          after i (len(mask) if none remains)
last_tradable(mask)                    -> int array, index of the last tradable bar at or
                                          before i (-1 if none)
resolve_entry(mask, i)                 -> None if bar i is not tradable (skip the entry;
                                          only a new valid signal may enter later), else i
resolve_exit(mask, i)                  -> index of bar i if tradable, else the next tradable
                                          bar (deferred exit/stop/reduction/restoration,
                                          filled at that bar's open), or None if no tradable
                                          bar remains (leave open, mark at last tradable close)
mark_price_index(mask, i)              -> last tradable bar at or before i, for marking an
                                          open position when no tradable bar remains
verify_fills(fills, masks)             -> list of violations; empty means every fill is on a
                                          tradable bar. fills: iterable of dicts with keys
                                          coin, i (bar index) and optional kind/strategy.
aggregate_tradable(ts, placeholder, volume, step)
                                       -> (bucket_ts, bucket_tradable) for bars aggregated
                                          from finer bars: a bucket is tradable when its
                                          total volume is positive and finite and at least
                                          one finer bar in it is not a placeholder.
"""
import numpy as np


def tradable_mask(placeholder, volume):
    v = np.asarray(volume, dtype=np.float64)
    if placeholder is None:
        ph = np.zeros(v.shape, dtype=bool)
    else:
        ph_raw = np.asarray(placeholder)
        if ph_raw.dtype.kind == "f":
            ph = np.isnan(ph_raw) | (ph_raw != 0)
        else:
            ph = ph_raw.astype(bool)
    if ph.shape != v.shape:
        raise ValueError("placeholder and volume shapes differ")
    vol_bad = ~np.isfinite(v) | (v <= 0)
    return ~(ph | vol_bad)


def next_tradable(mask):
    m = np.asarray(mask, dtype=bool)
    n = m.shape[0]
    out = np.full(n + 1, n, dtype=np.int64)
    nxt = n
    for i in range(n - 1, -1, -1):
        if m[i]:
            nxt = i
        out[i] = nxt
    return out


def last_tradable(mask):
    m = np.asarray(mask, dtype=bool)
    n = m.shape[0]
    out = np.full(n, -1, dtype=np.int64)
    prev = -1
    for i in range(n):
        if m[i]:
            prev = i
        out[i] = prev
    return out


def resolve_entry(mask, i):
    m = np.asarray(mask, dtype=bool)
    if i < 0 or i >= m.shape[0]:
        return None
    return int(i) if m[i] else None


def resolve_exit(mask, i, nxt=None):
    m = np.asarray(mask, dtype=bool)
    n = m.shape[0]
    if i < 0:
        i = 0
    if i >= n:
        return None
    if m[i]:
        return int(i)
    if nxt is None:
        nxt = next_tradable(m)
    j = int(nxt[i])
    return None if j >= n else j


def mark_price_index(mask, i, last=None):
    m = np.asarray(mask, dtype=bool)
    if last is None:
        last = last_tradable(m)
    i = min(max(int(i), 0), m.shape[0] - 1)
    return int(last[i])


def verify_fills(fills, masks):
    bad = []
    for f in fills:
        coin = f["coin"]
        i = int(f["i"])
        m = masks.get(coin)
        if m is None:
            bad.append(dict(f, problem="no tradable mask for coin"))
        elif i < 0 or i >= len(m):
            bad.append(dict(f, problem="bar index outside data"))
        elif not bool(m[i]):
            bad.append(dict(f, problem="fill on placeholder or zero/negative/missing-volume bar"))
    return bad


def aggregate_tradable(ts, placeholder, volume, step):
    ts = np.asarray(ts, dtype=np.int64)
    v = np.asarray(volume, dtype=np.float64)
    fine_ok = tradable_mask(placeholder, volume)
    b = (ts // step) * step
    keys, inv = np.unique(b, return_inverse=True)
    vol = np.zeros(keys.shape[0])
    np.add.at(vol, inv, np.where(np.isfinite(v), v, 0.0))
    any_ok = np.zeros(keys.shape[0], dtype=bool)
    np.logical_or.at(any_ok, inv, fine_ok)
    return keys, (vol > 0) & any_ok
