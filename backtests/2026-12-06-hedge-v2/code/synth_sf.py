"""SYNTHETIC data for selftest_sf.py. NO real prices or funding. Random walks on the real calendar (2021-06-01 .. END_EXCL) for BTC, ETH, SOL:
Coinbase-style 1h/1d snapshot (placeholder False), Kraken-style spread csv, OKX-style 1h SPOT/SWAP parquet (SWAP = SPOT x (1 + AR(1) basis)),
and 8-hourly funding series (AR(1) around mu; optional planted regimes)."""
import numpy as np, pandas as pd
from pathlib import Path
import sf_params as P
H = P.H
T0 = 1622505600   # 2021-06-01 00:00 UTC
COINS = ("BTC", "ETH", "SOL")

def walk(seed, ts, sig=0.004, drift=None):
    g = np.random.default_rng(seed); n = len(ts); r = g.normal(0, sig, n)
    if drift is not None: r = r + drift
    c = np.exp(np.log(30000.0) + np.cumsum(r)); o = np.concatenate([[c[0]], c[:-1]]); w = np.abs(g.normal(0, sig * 0.6, (2, n)))
    h = np.maximum(o, c) * np.exp(w[0]); l = np.minimum(o, c) * np.exp(-w[1]); v = np.exp(g.normal(0, 0.3, n)) * 1000.0
    return pd.DataFrame(dict(ts=ts, o=o, h=h, l=l, c=c, v=v))

def daily(h1):
    day = (h1.ts // 86400) * 86400; g = h1.groupby(day)
    return pd.DataFrame(dict(ts=g.ts.first().index.values, o=g.o.first().values, h=g.h.max().values, l=g.l.min().values, c=g.c.last().values, v=g.v.sum().values))

def build(root, seed=1, drifts=None, t1=None):
    root = Path(root); (root / "snap" / "1h").mkdir(parents=True, exist_ok=True); (root / "snap" / "1d").mkdir(parents=True, exist_ok=True)
    (root / "okx").mkdir(parents=True, exist_ok=True)
    ts = np.arange(T0, t1 or P.END_EXCL, H, dtype=np.int64); rows = []
    for i, c in enumerate(COINS):
        h1 = walk(seed * 100 + i, ts, drift=(drifts or {}).get(c))
        x = h1.copy(); x["placeholder"] = False; x.to_parquet(root / "snap" / "1h" / f"{c}.parquet", index=False)
        d = daily(h1); d["placeholder"] = False; d.to_parquet(root / "snap" / "1d" / f"{c}.parquet", index=False)
        h1[["ts", "o", "h", "l", "c"]].to_parquet(root / "okx" / f"{c}-SPOT-1h.parquet", index=False)
        g = np.random.default_rng(seed * 100 + 50 + i); b = np.zeros(len(ts))
        for k in range(1, len(ts)): b[k] = 0.98 * b[k - 1] + g.normal(0, 0.0002)
        sw = h1[["ts", "o", "h", "l", "c"]].copy()
        for k in "ohlc": sw[k] = sw[k] * (1 + b)
        sw.to_parquet(root / "okx" / f"{c}-SWAP-1h.parquet", index=False)
        rows.append(dict(symbol=c, buy_cost_bps_usd300=5.0, sell_cost_bps_usd300=5.0, touch_spread_bps=2.0))
    pd.DataFrame(rows * 2).to_csv(root / "spread.csv", index=False)
    return root

def funding(seed, mu=0.0001, sd=0.0001, phi=0.9, regimes=None, t0=1638316800, t1=None):
    """8-hourly settlements from 2021-12-01. regimes: list of (start_ts, end_ts, level) added to the mean."""
    T = np.arange(t0, t1 or P.END_EXCL, 8 * H, dtype=np.int64); g = np.random.default_rng(seed); e = np.zeros(len(T))
    for k in range(1, len(T)): e[k] = phi * e[k - 1] + g.normal(0, sd)
    r = mu + e
    for a, b, lv in (regimes or []): r[(T >= a) & (T < b)] += lv
    return T, r

# ---------------- synthetic Binance Vision archive (AMENDMENT FC-2 self-test; NO real data) ----------------
BN_T0 = 1577836800      # 2020-01-01 00:00 UTC
BN_T1 = 1796083200      # 2026-12-01 00:00 UTC
BN_PERPS = {            # perp: (spot or None, mult, listed_from, delisted_at, volume scale)
    "BTCUSDT": ("BTCUSDT", 1.0, BN_T0, None, 50.0), "ETHUSDT": ("ETHUSDT", 1.0, BN_T0, None, 30.0), "AAAUSDT": ("AAAUSDT", 1.0, BN_T0, None, 5.0),
    "BBBUSDT": ("BBBUSDT", 1.0, BN_T0, None, 4.0), "1000CCCUSDT": ("CCCUSDT", 1000.0, BN_T0, None, 3.0), "USDCUSDT": ("USDCUSDT", 1.0, BN_T0, None, 40.0),
    "DDDUSDT": ("DDDUSDT", 1.0, 1648771200, 1717200000, 100.0), "IDXUSDT": (None, 1.0, BN_T0, None, 60.0)}

def _zip_month(path, rows, header):
    import zipfile, io
    path.parent.mkdir(parents=True, exist_ok=True); buf = io.StringIO()
    if header: buf.write(header + "\n")
    for r in rows: buf.write(",".join(str(x) for x in r) + "\n")
    with zipfile.ZipFile(path, "w") as z: z.writestr(path.name.replace(".zip", ".csv"), buf.getvalue())

def build_bn(root, seed=11):
    """monthly zips like data.binance.vision: um-1d, um-1h, spot-1h, funding; headers only from 2023 on; spot timestamps in microseconds from 2025;
    funding calc_time with +3 ms jitter. DDDUSDT lists 2022-04 and delists 2024-06 (point-in-time test); IDXUSDT has no spot; USDCUSDT is a stablecoin."""
    import json
    root = Path(root); ts = np.arange(BN_T0, BN_T1, H, dtype=np.int64); KH = "open_time,open,high,low,close,volume,close_time,quote_volume,count,taker_buy_volume,taker_buy_quote_volume,ignore"
    spot_syms = []; smap = {}
    for i, (perp, (spot, mult, lf, dl, vs)) in enumerate(BN_PERPS.items()):
        sel = (ts >= lf) & (ts < (dl or BN_T1)); t = ts[sel]
        h1 = walk(seed * 100 + i, t); h1["v"] = h1["v"] * vs
        g = np.random.default_rng(seed * 100 + 70 + i); b = np.zeros(len(t))
        for k in range(1, len(t)): b[k] = 0.98 * b[k - 1] + g.normal(0, 0.0002)
        mon = pd.to_datetime(t, unit="s", utc=True).strftime("%Y-%m")
        perp_rows = h1.assign(o=h1.o * (1 + b) * mult, h=h1.h * (1 + b) * mult, l=h1.l * (1 + b) * mult, c=h1.c * (1 + b) * mult)
        for m in sorted(set(mon)):
            k = mon == m; hd = KH if m >= "2023-01" else None
            pr = perp_rows[k]; _zip_month(root / "um-1h" / perp / f"{perp}-1h-{m}.zip", [(int(a) * 1000, o, hh, l, c, v, int(a) * 1000 + 3599999, v * c, 10, 0, 0, 0) for a, o, hh, l, c, v in zip(pr.ts, pr.o, pr.h, pr.l, pr.c, pr.v)], hd)
            dd = daily(pr); _zip_month(root / "um-1d" / perp / f"{perp}-1d-{m}.zip", [(int(a) * 1000, o, hh, l, c, v, int(a) * 1000 + 86399999, v * c, 10, 0, 0, 0) for a, o, hh, l, c, v in zip(dd.ts, dd.o, dd.h, dd.l, dd.c, dd.v)], hd)
            if spot:
                sp = h1[k]; mul = 1000 if m >= "2025-01" else 1
                _zip_month(root / "spot-1h" / spot / f"{spot}-1h-{m}.zip", [(int(a) * 1000 * mul, o, hh, l, c, v, (int(a) * 1000 + 3599999) * mul, v * c, 10, 0, 0, 0) for a, o, hh, l, c, v in zip(sp.ts, sp.o, sp.h, sp.l, sp.c, sp.v)], None)
        T, r = funding(seed * 10 + i, t0=int(t[0]), t1=int(t[-1]) + H)
        fm = pd.to_datetime(T, unit="s", utc=True).strftime("%Y-%m")
        for m in sorted(set(fm)):
            k = fm == m; _zip_month(root / "funding" / perp / f"{perp}-fundingRate-{m}.zip", [(int(a) * 1000 + 3, 8, x) for a, x in zip(T[k], r[k])], "calc_time,funding_interval_hours,last_funding_rate" if m >= "2023-01" else None)
        if spot:
            spot_syms.append(spot); smap[perp] = [dict(spot=spot, mult=mult, months=sorted(set(mon)))]
    (root / "listing").mkdir(parents=True, exist_ok=True)
    (root / "listing" / "um-symbols.json").write_text(json.dumps(sorted(BN_PERPS) + ["BTCUSDT_240628"]))
    (root / "listing" / "spot-symbols.json").write_text(json.dumps(sorted(spot_syms))); (root / "listing" / "perp-spot-map.json").write_text(json.dumps(smap))
    return root
