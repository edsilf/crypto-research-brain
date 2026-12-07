#!/usr/bin/env python3
"""Build and top up a keyless historical OHLCV archive for the crypto research brain.

Sources (public, no keys): Coinbase Exchange candles, Kraken published OHLCVT
archive + public OHLC API, Coin Metrics community asset metrics, alternative.me
Fear & Greed Index (with required attribution).

Never uses Binance global or data.binance.vision. Does not run backtests.
Resumable: existing parquet files are kept and only missing tails (and earlier
history, if the file starts late) are fetched.

Usage:
  <brain-root>/backtests/.venv/bin/python fetch_history.py
  python fetch_history.py --only coinbase,kraken,fng,chart,manifest
  # Coin Metrics is opt-in only as of 2026-12-04 (Lead Brain ruling R3): pass --only coinmetrics,...
  # and only with a new dated ruling. A plain run must not regenerate the quarantined files.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import struct
import sys
import time
import traceback
import zlib
from datetime import datetime, timezone
from pathlib import Path

# Prefer the research venv that already has pandas/pyarrow/matplotlib.
if __name__ == "__main__":
    _venv = Path("<brain-root>/backtests/.venv/bin/python")
    if _venv.exists() and Path(sys.executable).resolve() != _venv.resolve():
        try:
            import pandas  # noqa: F401
            import pyarrow  # noqa: F401
            import matplotlib  # noqa: F401
        except ImportError:
            os.execv(str(_venv), [str(_venv), *sys.argv])

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests

ROOT = Path("<brain-root>/raw/history")
CACHE = ROOT / ".cache"
UA = "Mozilla/5.0 (compatible; crypto-research-history/1.0; personal research archive)"
CB_BASE = "https://api.exchange.coinbase.com"
KR_OHLC = "https://api.kraken.com/0/public/OHLC"
CM_TIMESERIES = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
CM_CATALOG = "https://community-api.coinmetrics.io/v4/catalog-v2/asset-metrics"
FNG_URL = "https://api.alternative.me/fng/?limit=0&format=json"
FNG_ATTR = (
    "Crypto Fear & Greed Index data from alternative.me "
    "(https://alternative.me/crypto/fear-and-greed-index/)"
)

# Official Kraken OHLCVT split zip (same archive used by backtests/_shared/fetch_kraken_ohlc.py).
KR_PART_BASE = "https://assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.part{}"
KR_PART_SIZES = [2097152000, 2097152000, 2097152000, 2097152000, 1157945626]
KR_ZIP_TOTAL = sum(KR_PART_SIZES)

# Import already-fetched local files instead of re-downloading.
LOCAL_CB = Path("<brain-root>/raw/research/batch-04-phi-test/data")
LOCAL_KR_ARCH = Path("<brain-root>/backtests/_shared/kraken_ohlc")

# Coin universe: BTC/ETH/SOL first, then major USD books on Coinbase or Kraken.
# MATIC is kept as historical (Coinbase-delisted; POL is the successor).
COINS = [
    # symbol, coinbase product, kraken altname, coinmetrics asset, role
    ("BTC", "BTC-USD", "XBTUSD", "btc", "primary"),
    ("ETH", "ETH-USD", "ETHUSD", "eth", "primary"),
    ("SOL", "SOL-USD", "SOLUSD", "sol", "primary"),
    ("XRP", "XRP-USD", "XRPUSD", "xrp", "major"),
    ("DOGE", "DOGE-USD", "XDGUSD", "doge", "major"),
    ("ADA", "ADA-USD", "ADAUSD", "ada", "major"),
    ("AVAX", "AVAX-USD", "AVAXUSD", "avax", "major"),
    ("LINK", "LINK-USD", "LINKUSD", "link", "major"),
    ("DOT", "DOT-USD", "DOTUSD", "dot", "major"),
    ("LTC", "LTC-USD", "LTCUSD", "ltc", "major"),
    ("BCH", "BCH-USD", "BCHUSD", "bch", "major"),
    ("POL", "POL-USD", "POLUSD", "pol", "major"),
    ("UNI", "UNI-USD", "UNIUSD", "uni", "major"),
    ("ATOM", "ATOM-USD", "ATOMUSD", "atom", "major"),
    ("XLM", "XLM-USD", "XLMUSD", "xlm", "major"),
    ("AAVE", "AAVE-USD", "AAVEUSD", "aave", "major"),
    ("NEAR", "NEAR-USD", "NEARUSD", "near", "major"),
    ("SHIB", "SHIB-USD", "SHIBUSD", "shib", "major"),
    ("APT", "APT-USD", "APTUSD", "apt", "major"),
    ("SUI", "SUI-USD", "SUIUSD", "sui", "major"),
    ("FIL", "FIL-USD", "FILUSD", "fil", "major"),
    ("ETC", "ETC-USD", "ETCUSD", "etc", "major"),
    ("HBAR", "HBAR-USD", "HBARUSD", "hbar", "major"),
    ("MATIC", "MATIC-USD", "MATICUSD", "matic", "historical"),
]

CM_EXTRA = ["usdt", "usdc", "dai"]  # for market-cap context
GRAN = {"1d": 86400, "1h": 3600}
SESSION = requests.Session()
SESSION.headers["User-Agent"] = UA


def log(msg: str) -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    line = f"{datetime.now().astimezone().strftime('%F %T %Z')} {msg}"
    print(line, flush=True)
    with open(ROOT / "fetch.log", "a") as f:
        f.write(line + "\n")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def last_closed_open(granularity_sec: int, now: datetime | None = None) -> int:
    now = now or now_utc()
    ts = int(now.timestamp())
    open_ts = ts - (ts % granularity_sec)
    if ts < open_ts + granularity_sec:
        open_ts -= granularity_sec
    return open_ts


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def http_get(url: str, params=None, headers=None, timeout=120, expect=(200, 206), sleep=0.3):
    hdrs = dict(SESSION.headers)
    if headers:
        hdrs.update(headers)
    delay = 2.0
    last_err = None
    for attempt in range(8):
        try:
            r = SESSION.get(url, params=params, headers=hdrs, timeout=timeout)
            if r.status_code in expect:
                time.sleep(sleep)
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                last_err = f"HTTP {r.status_code}"
                time.sleep(delay)
                delay = min(delay * 2, 120)
                continue
            raise RuntimeError(f"GET {url} -> {r.status_code} {r.text[:300]}")
        except (requests.RequestException, TimeoutError) as e:
            last_err = repr(e)
            time.sleep(delay)
            delay = min(delay * 2, 120)
    raise RuntimeError(f"GET failed {url} {params}: {last_err}")


def ohlcv_frame(rows, source: str, pair: str, timeframe: str) -> pd.DataFrame:
    if rows is None or len(rows) == 0:
        return pd.DataFrame(
            columns=["timestamp", "time_utc", "open", "high", "low", "close", "volume", "trades", "source", "pair", "timeframe"]
        )
    df = pd.DataFrame(rows)
    for c in ("timestamp",):
        df[c] = df[c].astype("int64")
    for c in ("open", "high", "low", "close", "volume"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    if "trades" not in df.columns:
        df["trades"] = pd.Series([pd.NA] * len(df), dtype="Int64")
    else:
        df["trades"] = pd.to_numeric(df["trades"], errors="coerce").astype("Int64")
    df = df.dropna(subset=["timestamp", "open", "high", "low", "close"])
    df = df[(df["high"] > 0) & (df["low"] > 0)]
    df = df.drop_duplicates("timestamp", keep="last").sort_values("timestamp")
    df["time_utc"] = pd.to_datetime(df["timestamp"], unit="s", utc=True)
    df["source"] = source
    df["pair"] = pair
    df["timeframe"] = timeframe
    return df.reset_index(drop=True)[
        ["timestamp", "time_utc", "open", "high", "low", "close", "volume", "trades", "source", "pair", "timeframe"]
    ]


def clip_closed(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    if df.empty:
        return df
    last = last_closed_open(GRAN[timeframe])
    return df[df["timestamp"] <= last].reset_index(drop=True)


def gap_ranges(df: pd.DataFrame, timeframe: str) -> list[dict]:
    if df is None or len(df) < 2:
        return []
    step = GRAN[timeframe]
    ts = df["timestamp"].astype("int64").to_numpy()
    diffs = np.diff(ts)
    holes = np.where(diffs > step)[0]
    out = []
    for i in holes:
        start = int(ts[i] + step)
        end = int(ts[i + 1] - step)
        n = (end - start) // step + 1
        out.append(
            {
                "from_utc": datetime.fromtimestamp(start, timezone.utc).isoformat(),
                "to_utc": datetime.fromtimestamp(end, timezone.utc).isoformat(),
                "missing_bars": int(n),
            }
        )
    return out


def parquet_path(source: str, timeframe: str, pair: str) -> Path:
    return ROOT / source / timeframe / f"{pair}.parquet"


def write_ohlcv(df: pd.DataFrame, source: str, timeframe: str, pair: str) -> Path:
    df = clip_closed(ohlcv_frame(df, source, pair, timeframe) if "time_utc" not in getattr(df, "columns", []) else df, timeframe)
    path = parquet_path(source, timeframe, pair)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not df.empty:
        old = pd.read_parquet(path)
        df = (
            pd.concat([old, df], ignore_index=True)
            .drop_duplicates("timestamp", keep="last")
            .sort_values("timestamp")
            .reset_index(drop=True)
        )
        df = clip_closed(df, timeframe)
    if df.empty:
        return path
    df.to_parquet(path, index=False)
    return path


def read_ohlcv(source: str, timeframe: str, pair: str) -> pd.DataFrame:
    path = parquet_path(source, timeframe, pair)
    if not path.exists():
        return ohlcv_frame([], source, pair, timeframe)
    return pd.read_parquet(path)


# ---------------------------------------------------------------------------
# Coinbase
# ---------------------------------------------------------------------------

def coinbase_candles(product: str, granularity: int, start_ts: int, end_ts: int) -> list[dict]:
    """Paginate Coinbase Exchange candles (max 300 per call) from start_ts to end_ts inclusive."""
    if start_ts > end_ts:
        return []
    window = 300 * granularity
    t = start_ts
    rows = []
    empty_streak = 0
    while t <= end_ts:
        e = min(t + window - granularity, end_ts)
        r = http_get(
            f"{CB_BASE}/products/{product}/candles",
            params={
                "granularity": granularity,
                "start": datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "end": datetime.fromtimestamp(e, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            },
            sleep=0.25,
        )
        try:
            data = r.json()
        except Exception:
            data = []
        if not isinstance(data, list):
            # delisted / unknown product often returns an error object
            msg = data if isinstance(data, dict) else str(data)[:200]
            log(f"  coinbase {product} unexpected {msg}")
            break
        if not data:
            empty_streak += 1
            # before a listing, many empty windows; skip ahead but stop after a long empty run once we already have data
            if rows and empty_streak >= 3:
                break
        else:
            empty_streak = 0
            for rec in data:
                # [time, low, high, open, close, volume]
                ts = int(rec[0])
                if start_ts <= ts <= end_ts:
                    rows.append(
                        {
                            "timestamp": ts,
                            "low": rec[1],
                            "high": rec[2],
                            "open": rec[3],
                            "close": rec[4],
                            "volume": rec[5],
                        }
                    )
        t = e + granularity
    return rows


def import_local_coinbase() -> None:
    if not LOCAL_CB.is_dir():
        return
    mapping = {
        "BTC-USD_1d.csv": ("BTC-USD", "1d"),
        "ETH-USD_1d.csv": ("ETH-USD", "1d"),
        "SOL-USD_1d.csv": ("SOL-USD", "1d"),
        "BTC-USD_1h.csv": ("BTC-USD", "1h"),
        "ETH-USD_1h.csv": ("ETH-USD", "1h"),
        "SOL-USD_1h.csv": ("SOL-USD", "1h"),
    }
    for fname, (pair, tf) in mapping.items():
        src = LOCAL_CB / fname
        dest = parquet_path("coinbase", tf, pair)
        if dest.exists() or not src.exists():
            continue
        raw = pd.read_csv(src)
        # columns: time, low, high, open, close, volume, date
        raw = raw.rename(columns={"time": "timestamp"})
        df = ohlcv_frame(raw, "coinbase", pair, tf)
        df = clip_closed(df, tf)
        dest.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(dest, index=False)
        log(f"imported local Coinbase {fname} -> {dest.name} n={len(df)} {df['time_utc'].iloc[0]} -> {df['time_utc'].iloc[-1]}")


def fetch_coinbase(hourly_primaries: bool = True) -> None:
    import_local_coinbase()
    for symbol, product, _kr, _cm, role in COINS:
        tfs = ["1d"]
        if hourly_primaries and role == "primary":
            tfs.append("1h")
        for tf in tfs:
            gran = GRAN[tf]
            end_ts = last_closed_open(gran)
            existing = read_ohlcv("coinbase", tf, product)
            if tf == "1h":
                daily = read_ohlcv("coinbase", "1d", product)
                origin = int(daily["timestamp"].iloc[0]) if not daily.empty else 1420070400  # 2015-01-01
            else:
                origin = 1262304000  # 2010-01-01
            windows = []
            if existing.empty:
                windows.append((origin, end_ts, "full"))
            else:
                first_ts = int(existing["timestamp"].iloc[0])
                last_ts = int(existing["timestamp"].iloc[-1])
                if origin < first_ts:
                    windows.append((origin, first_ts - gran, "backfill"))
                if last_ts + gran <= end_ts:
                    windows.append((last_ts + gran, end_ts, "tail"))
            if not windows:
                log(f"coinbase {product} {tf} already current {existing['time_utc'].iloc[0]} -> {existing['time_utc'].iloc[-1]}")
            for start_ts, stop_ts, kind in windows:
                if start_ts > stop_ts:
                    continue
                log(f"coinbase {product} {tf} {kind} {datetime.fromtimestamp(start_ts, timezone.utc)} -> {datetime.fromtimestamp(stop_ts, timezone.utc)}")
                rows = coinbase_candles(product, gran, start_ts, stop_ts)
                if rows:
                    write_ohlcv(ohlcv_frame(rows, "coinbase", product, tf), "coinbase", tf, product)
                    got = read_ohlcv("coinbase", tf, product)
                    log(f"  wrote n={len(got)} {got['time_utc'].iloc[0]} -> {got['time_utc'].iloc[-1]}")
                else:
                    log(f"  no new rows for {product} {tf} {kind}")
            # If daily is still empty, the product may be delisted; try a recent window so we don't miss it
            got = read_ohlcv("coinbase", tf, product)
            if got.empty and tf == "1d":
                recent_start = end_ts - gran * 300 * 20  # ~16 years of daily pages, but will stop on empty
                log(f"  retry {product} daily from recent/mid history")
                rows = coinbase_candles(product, gran, max(1262304000, recent_start), end_ts)
                if rows:
                    write_ohlcv(ohlcv_frame(rows, "coinbase", product, tf), "coinbase", tf, product)
                    got = read_ohlcv("coinbase", tf, product)
                    log(f"  wrote n={len(got)} {got['time_utc'].iloc[0]} -> {got['time_utc'].iloc[-1]}")


# ---------------------------------------------------------------------------
# Kraken official OHLCVT archive + public OHLC API
# ---------------------------------------------------------------------------

def kraken_locate(offset: int):
    acc = 0
    for i, sz in enumerate(KR_PART_SIZES):
        if offset < acc + sz:
            return i, offset - acc
        acc += sz
    raise ValueError(offset)


def kraken_fetch_range(gstart: int, gend: int) -> bytes:
    chunks = []
    pos = gstart
    while pos < gend:
        i, lo = kraken_locate(pos)
        take = min(gend - pos, KR_PART_SIZES[i] - lo)
        url = KR_PART_BASE.format(f"{i:02d}")
        last_err = None
        for attempt in range(8):
            try:
                r = SESSION.get(url, headers={"Range": f"bytes={lo}-{lo + take - 1}"}, timeout=180)
                if r.status_code in (200, 206) and len(r.content) == take:
                    chunks.append(r.content)
                    break
                last_err = f"status {r.status_code} got {len(r.content)} want {take}"
            except Exception as e:
                last_err = repr(e)
            time.sleep(1 + attempt)
        else:
            raise RuntimeError(f"range failed part{i:02d} {lo} {take}: {last_err}")
        pos += take
        time.sleep(0.05)
    return b"".join(chunks)


def load_kraken_cd() -> list[dict]:
    cache = CACHE / "kraken_ohlcvt_cd.json"
    if cache.exists():
        return json.loads(cache.read_text())
    # Last 4 MiB of part04 contains the ZIP64 EOCD and the central directory.
    want = 4 * 1024 * 1024
    lo = KR_PART_SIZES[-1] - want
    url = KR_PART_BASE.format("04")
    r = SESSION.get(url, headers={"Range": f"bytes={lo}-{KR_PART_SIZES[-1] - 1}"}, timeout=180)
    if r.status_code not in (200, 206):
        raise RuntimeError(f"CD tail fetch {r.status_code}")
    data = r.content
    tail_start = KR_ZIP_TOTAL - len(data)
    idx = data.rfind(b"PK\x05\x06")
    if idx < 0:
        raise RuntimeError("EOCD not found")
    loc = data[idx - 20 : idx]
    if loc[:4] != b"PK\x06\x07":
        raise RuntimeError("ZIP64 locator missing")
    _, _disk, eocd64_off, _ndisks = struct.unpack_from("<IIQI", loc, 0)
    off = int(eocd64_off - tail_start)
    _sig, _sz, _ver, _vern, _disk, _cddisk, _nthis, _ntotal, cd_size, cd_off = struct.unpack_from("<IQHHIIQQQQ", data, off)
    cd = data[cd_off - tail_start : cd_off - tail_start + cd_size]
    if len(cd) != cd_size:
        raise RuntimeError(f"short CD {len(cd)} != {cd_size}")
    files = []
    i = 0
    while i < len(cd):
        if cd[i : i + 4] != b"PK\x01\x02":
            break
        (_vm, _vn, _flag, method, _jurisdiction, _md, _crc, csize, usize, namelen, extralen, commentlen, _disk, _ia, _ea, local_off) = struct.unpack_from(
            "<HHHHHHIIIHHHHHII", cd, i + 4
        )
        name = cd[i + 46 : i + 46 + namelen].decode("utf-8", "replace")
        extra = cd[i + 46 + namelen : i + 46 + namelen + extralen]
        real_usize, real_csize, real_local = usize, csize, local_off
        if usize == 0xFFFFFFFF or csize == 0xFFFFFFFF or local_off == 0xFFFFFFFF:
            j = 0
            while j + 4 <= len(extra):
                eid, esz = struct.unpack_from("<HH", extra, j)
                payload = extra[j + 4 : j + 4 + esz]
                if eid == 1:
                    k = 0
                    if usize == 0xFFFFFFFF:
                        real_usize = struct.unpack_from("<Q", payload, k)[0]
                        k += 8
                    if csize == 0xFFFFFFFF:
                        real_csize = struct.unpack_from("<Q", payload, k)[0]
                        k += 8
                    if local_off == 0xFFFFFFFF:
                        real_local = struct.unpack_from("<Q", payload, k)[0]
                    break
                j += 4 + esz
        files.append({"name": name, "csize": int(real_csize), "usize": int(real_usize), "local_off": int(real_local), "method": method})
        i += 46 + namelen + extralen + commentlen
    CACHE.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(files))
    log(f"cached Kraken OHLCVT central directory ({len(files)} files)")
    return files


def extract_kraken_csv(name: str, meta: dict) -> bytes:
    cache = CACHE / "kraken_archive" / name
    cache.parent.mkdir(parents=True, exist_ok=True)
    local_copy = LOCAL_KR_ARCH / f"archive_{name}"
    if cache.exists() and cache.stat().st_size == meta["usize"]:
        return cache.read_bytes()
    if local_copy.exists() and local_copy.stat().st_size == meta["usize"]:
        data = local_copy.read_bytes()
        cache.write_bytes(data)
        log(f"reused local Kraken archive {name}")
        return data
    log(f"extracting Kraken archive {name} ({meta['csize']} compressed bytes)")
    slack = 4096
    start = meta["local_off"]
    blob = kraken_fetch_range(start, start + 30 + slack + meta["csize"])
    if blob[:4] != b"PK\x03\x04":
        raise RuntimeError(f"{name}: bad local header {blob[:4]!r}")
    namelen, extralen = struct.unpack_from("<HH", blob, 26)
    data_off = 30 + namelen + extralen
    comp = blob[data_off : data_off + meta["csize"]]
    if len(comp) != meta["csize"]:
        raise RuntimeError(f"{name}: short payload {len(comp)} != {meta['csize']}")
    raw = zlib.decompress(comp, -15)
    cache.write_bytes(raw)
    return raw


def parse_ohlcvt(raw: bytes) -> pd.DataFrame:
    df = pd.read_csv(io.BytesIO(raw), header=None, names=["timestamp", "open", "high", "low", "close", "volume", "trades"])
    return df


def kraken_ohlc_api(pair: str, interval_min: int) -> pd.DataFrame:
    r = http_get(KR_OHLC, params={"pair": pair, "interval": interval_min}, sleep=0.5)
    j = r.json()
    if j.get("error"):
        raise RuntimeError(f"Kraken OHLC {pair}: {j['error']}")
    result = j["result"]
    key = next(k for k in result if k != "last")
    rows = result[key]
    df = pd.DataFrame(rows, columns=["timestamp", "open", "high", "low", "close", "vwap", "volume", "trades"])
    return df[["timestamp", "open", "high", "low", "close", "volume", "trades"]]


def fetch_kraken(hourly_primaries: bool = True) -> None:
    cd = {f["name"]: f for f in load_kraken_cd()}
    for symbol, _cb, alt, _cm, role in COINS:
        tfs = [("1d", 1440)]
        if hourly_primaries and role == "primary":
            tfs.append(("1h", 60))
        for tf, minutes in tfs:
            fname = f"{alt}_{minutes}.csv"
            if fname not in cd:
                log(f"kraken {alt} {tf}: not in OHLCVT archive, trying API only")
                arch = pd.DataFrame(columns=["timestamp", "open", "high", "low", "close", "volume", "trades"])
            else:
                raw = extract_kraken_csv(fname, cd[fname])
                arch = parse_ohlcvt(raw)
                log(f"kraken archive {fname} n={len(arch)}")
            # Extend with public OHLC (most recent ~720 candles). Do not fill holes.
            try:
                api = kraken_ohlc_api(alt, minutes)
                log(f"  api {alt} {tf} n={len(api)}")
            except Exception as e:
                log(f"  api {alt} {tf} failed: {e!r}")
                api = pd.DataFrame(columns=arch.columns)
            parts = [x for x in (arch, api) if x is not None and len(x)]
            if not parts:
                log(f"  no data for {alt} {tf}")
                continue
            df = ohlcv_frame(pd.concat(parts, ignore_index=True), "kraken", alt, tf)
            df = clip_closed(df, tf)
            path = write_ohlcv(df, "kraken", tf, alt)
            got = read_ohlcv("kraken", tf, alt)
            gaps = gap_ranges(got, tf)
            miss = sum(g["missing_bars"] for g in gaps)
            log(f"  wrote {path.name} n={len(got)} {got['time_utc'].iloc[0]} -> {got['time_utc'].iloc[-1]} gaps={len(gaps)} missing_bars={miss}")


# ---------------------------------------------------------------------------
# Coin Metrics community API
# ---------------------------------------------------------------------------

def cm_get(url: str, params=None) -> dict:
    r = http_get(url, params=params, sleep=2.0)
    return r.json()


def cm_timeseries(assets: list[str], metrics: list[str], start: str = "2010-01-01") -> list[dict]:
    rows = []
    params = {
        "assets": ",".join(assets),
        "metrics": ",".join(metrics),
        "frequency": "1d",
        "start_time": start,
        "page_size": 10000,
        "pretty": "false",
    }
    url = CM_TIMESERIES
    first = True
    while url:
        j = cm_get(url, params if first else None)
        first = False
        rows.extend(j.get("data") or [])
        url = j.get("next_page_url")
        params = None
    return rows


def fetch_coinmetrics() -> None:
    assets = [c[3] for c in COINS] + CM_EXTRA
    # Price + market cap for selected assets (community tier). Batch so one unknown asset cannot fail the rest.
    log(f"coinmetrics PriceUSD,CapMrktCurUSD for {len(assets)} assets")
    rows = []
    batch_size = 6
    for i in range(0, len(assets), batch_size):
        batch = assets[i : i + batch_size]
        try:
            part = cm_timeseries(batch, ["PriceUSD", "CapMrktCurUSD"])
            rows.extend(part)
            log(f"  batch {batch} rows={len(part)}")
        except Exception as e:
            log(f"  batch {batch} failed ({e!r}); trying one at a time")
            for a in batch:
                try:
                    part = cm_timeseries([a], ["PriceUSD", "CapMrktCurUSD"])
                    rows.extend(part)
                    log(f"    {a} rows={len(part)}")
                except Exception as e2:
                    # Community tier does not publish CapMrktCurUSD for every asset (e.g. SOL).
                    try:
                        part = cm_timeseries([a], ["PriceUSD"])
                        rows.extend(part)
                        log(f"    {a} PriceUSD only rows={len(part)} (CapMrktCurUSD not on community tier: {e2!r})")
                    except Exception as e3:
                        log(f"    {a} failed: {e2!r} / PriceUSD also failed: {e3!r}")
    if rows:
        df = pd.DataFrame(rows)
        df["time_utc"] = pd.to_datetime(df["time"], utc=True, format="ISO8601")
        df["date"] = df["time_utc"].dt.strftime("%Y-%m-%d")
        for col in ("PriceUSD", "CapMrktCurUSD"):
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")
        out_dir = ROOT / "coinmetrics" / "daily"
        out_dir.mkdir(parents=True, exist_ok=True)
        for asset, g in df.groupby(df["asset"].str.lower()):
            g = g.sort_values("time_utc").drop_duplicates(["date"], keep="last")
            # drop today if the bar is still open (CM daily dated D is D's value; last_closed daily open is yesterday until 00:00+1d)
            last = last_closed_open(86400)
            g = g[g["time_utc"].astype("int64") // 10**9 <= last]
            path = out_dir / f"{asset}.parquet"
            keep = [c for c in ["asset", "date", "time_utc", "PriceUSD", "CapMrktCurUSD"] if c in g.columns]
            g[keep].reset_index(drop=True).to_parquet(path, index=False)
        log(f"  wrote {df['asset'].nunique()} coinmetrics daily files, rows={len(df)}")

        # Coverage-universe cap (sum of selected assets + stables). This is NOT official total market cap.
        caps = df.dropna(subset=["CapMrktCurUSD"]).copy()
        last = last_closed_open(86400)
        caps = caps[caps["time_utc"].astype("int64") // 10**9 <= last]
        pivot = caps.pivot_table(index="date", columns="asset", values="CapMrktCurUSD", aggfunc="last")
        summary = pd.DataFrame(
            {
                "date": pivot.index,
                "coverage_cap_usd": pivot.sum(axis=1, min_count=1).values,
                "n_assets_with_cap": pivot.notna().sum(axis=1).values,
            }
        )
        if "btc" in pivot.columns:
            summary["btc_cap_usd"] = pivot["btc"].values
            summary["btc_share_of_coverage"] = summary["btc_cap_usd"] / summary["coverage_cap_usd"]
        else:
            summary["btc_cap_usd"] = pd.NA
            summary["btc_share_of_coverage"] = pd.NA
        summary["note"] = (
            "Sum of Coin Metrics CapMrktCurUSD for the archive's selected assets "
            "plus USDT/USDC/DAI. Not official total crypto market cap or BTC dominance."
        )
        cov_path = ROOT / "coinmetrics" / "coverage_cap_daily.parquet"
        cov_path.parent.mkdir(parents=True, exist_ok=True)
        summary.reset_index(drop=True).to_parquet(cov_path, index=False)
        log(f"  wrote coverage cap {cov_path.name} n={len(summary)}")
    else:
        log("  no coinmetrics rows")


# ---------------------------------------------------------------------------
# alternative.me Fear & Greed
# ---------------------------------------------------------------------------

def fetch_fng() -> None:
    log("alternative.me Fear & Greed (limit=0)")
    r = http_get(FNG_URL, sleep=1.0)
    j = r.json()
    data = j.get("data") or []
    rows = []
    last = last_closed_open(86400)
    for rec in data:
        ts = int(rec["timestamp"])
        # The value dated D is published for calendar day D; drop an in-progress today if present.
        if ts > last:
            continue
        rows.append(
            {
                "timestamp": ts,
                "time_utc": datetime.fromtimestamp(ts, timezone.utc),
                "date": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d"),
                "value": int(rec["value"]),
                "value_classification": rec.get("value_classification"),
                "attribution": FNG_ATTR,
            }
        )
    df = pd.DataFrame(rows).drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
    out_dir = ROOT / "alternative_me"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "fear_greed_daily.parquet"
    df.to_parquet(path, index=False)
    # raw payload kept for provenance
    raw_path = out_dir / "fear_greed_daily.raw.json"
    raw_path.write_text(json.dumps(j))
    (out_dir / "ATTRIBUTION.txt").write_text(FNG_ATTR + "\n")
    log(f"  wrote F&G n={len(df)} {df['date'].iloc[0] if len(df) else ''} -> {df['date'].iloc[-1] if len(df) else ''}")


# ---------------------------------------------------------------------------
# Sanity, cross-check, manifest, README, chart
# ---------------------------------------------------------------------------

def file_stats(path: Path, source: str, pair: str, timeframe: str) -> dict:
    df = pd.read_parquet(path)
    if "timestamp" in df.columns:
        first = pd.to_datetime(df["timestamp"], unit="s", utc=True).iloc[0] if len(df) else None
        last = pd.to_datetime(df["timestamp"], unit="s", utc=True).iloc[-1] if len(df) else None
        dups = int(df["timestamp"].duplicated().sum()) if len(df) else 0
        gaps = gap_ranges(df, timeframe) if timeframe in GRAN and len(df) else []
    elif "date" in df.columns:
        first = str(df["date"].iloc[0]) if len(df) else None
        last = str(df["date"].iloc[-1]) if len(df) else None
        dups = int(df["date"].duplicated().sum()) if len(df) else 0
        gaps = []
    else:
        first = last = None
        dups = 0
        gaps = []
    def fmt(x):
        if x is None:
            return None
        if hasattr(x, "isoformat"):
            return x.isoformat()
        return str(x)

    return {
        "file": str(path.relative_to(ROOT)),
        "source": source,
        "pair": pair,
        "timeframe": timeframe,
        "rows": int(len(df)),
        "first_timestamp": fmt(first),
        "last_timestamp": fmt(last),
        "duplicate_timestamps": dups,
        "gap_count": len(gaps),
        "missing_bars": int(sum(g.get("missing_bars", 0) for g in gaps)),
        "gaps": gaps[:25],  # first 25 ranges; full count is in gap_count/missing_bars
        "bytes": int(path.stat().st_size),
        "sha256": sha256_file(path),
    }


def collect_parquet_stats() -> list[dict]:
    stats = []
    for source, tf_dir_is_ohlcv in (
        ("coinbase", True),
        ("kraken", True),
        ("coinmetrics", False),
        ("alternative_me", False),
    ):
        base = ROOT / source
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.parquet")):
            rel = path.relative_to(base)
            # coinbase/daily/BTC-USD.parquet or coinmetrics/daily/btc.parquet
            parts = rel.parts
            if source in ("coinbase", "kraken") and len(parts) >= 2:
                tf, name = parts[0], path.stem
                stats.append(file_stats(path, source, name, tf))
            elif source == "coinmetrics":
                tf = "1d"
                stats.append(file_stats(path, source, path.stem, tf))
            else:
                stats.append(file_stats(path, source, path.stem, "1d"))
    return stats


def crosscheck_btc() -> dict:
    cb = read_ohlcv("coinbase", "1d", "BTC-USD")
    kr = read_ohlcv("kraken", "1d", "XBTUSD")
    out = {"n_coinbase": int(len(cb)), "n_kraken": int(len(kr)), "n_overlap": 0}
    if cb.empty or kr.empty:
        out["error"] = "missing series"
        return out
    m = pd.merge(
        cb[["timestamp", "close"]].rename(columns={"close": "close_cb"}),
        kr[["timestamp", "close"]].rename(columns={"close": "close_kr"}),
        on="timestamp",
        how="inner",
    )
    if m.empty:
        out["error"] = "no overlapping dates"
        return out
    abs_diff = (m["close_cb"] - m["close_kr"]).abs()
    mid = (m["close_cb"] + m["close_kr"]) / 2.0
    bps = 1e4 * abs_diff / mid.replace(0, np.nan)
    top = m.assign(abs_diff=abs_diff, bps=bps).nlargest(3, "abs_diff")
    outliers = []
    for _, row in top.iterrows():
        outliers.append(
            {
                "date": datetime.fromtimestamp(int(row["timestamp"]), timezone.utc).strftime("%Y-%m-%d"),
                "close_coinbase": float(row["close_cb"]),
                "close_kraken": float(row["close_kr"]),
                "abs_diff_usd": float(row["abs_diff"]),
                "abs_diff_bps": float(row["bps"]),
            }
        )
    out.update(
        {
            "n_overlap": int(len(m)),
            "overlap_first": datetime.fromtimestamp(int(m["timestamp"].iloc[0]), timezone.utc).isoformat(),
            "overlap_last": datetime.fromtimestamp(int(m["timestamp"].iloc[-1]), timezone.utc).isoformat(),
            "median_abs_diff_usd": float(abs_diff.median()),
            "mean_abs_diff_usd": float(abs_diff.mean()),
            "max_abs_diff_usd": float(abs_diff.max()),
            "median_abs_diff_bps": float(bps.median()),
            "p95_abs_diff_bps": float(bps.quantile(0.95)),
            "largest_abs_diffs": outliers,
        }
    )
    return out


def write_chart() -> Path:
    """Phone-friendly stacked log-scale daily closes for BTC, ETH, SOL."""
    series = []
    for symbol, product, alt, _cm, _role in COINS[:3]:
        cb = read_ohlcv("coinbase", "1d", product)
        if cb.empty:
            kr = read_ohlcv("kraken", "1d", alt)
            df = kr
            src = "Kraken"
        else:
            df = cb
            src = "Coinbase"
        if df.empty:
            continue
        series.append((symbol, src, df))
    if not series:
        raise RuntimeError("no daily data for overview chart")

    plt.rcParams.update(
        {
            "font.size": 13,
            "axes.titlesize": 16,
            "axes.labelsize": 13,
            "xtick.labelsize": 11,
            "ytick.labelsize": 11,
            "figure.facecolor": "#f7f5f0",
            "axes.facecolor": "#fbfaf6",
            "axes.edgecolor": "#3d3a36",
            "text.color": "#1c1a17",
            "axes.labelcolor": "#1c1a17",
            "xtick.color": "#1c1a17",
            "ytick.color": "#1c1a17",
            "grid.color": "#d4cfc4",
            "grid.linestyle": "-",
            "grid.linewidth": 0.6,
        }
    )
    colors = {"BTC": "#e6a817", "ETH": "#5b6ee8", "SOL": "#c44b8a"}
    fig, axes = plt.subplots(len(series), 1, sharex=True, figsize=(9.0, 14.5), dpi=160)
    if len(series) == 1:
        axes = [axes]
    for ax, (symbol, src, df) in zip(axes, series):
        ax.plot(df["time_utc"], df["close"], color=colors.get(symbol, "#333"), lw=1.3, solid_capstyle="round")
        ax.set_yscale("log")
        ax.grid(True, which="both", axis="both")
        ax.set_ylabel(f"{symbol} (USD)")
        first = df["time_utc"].iloc[0].strftime("%Y-%m-%d")
        last = df["time_utc"].iloc[-1].strftime("%Y-%m-%d")
        last_px = float(df["close"].iloc[-1])
        ax.set_title(f"{symbol}    {first}  →  {last}    last ${last_px:,.2f}", loc="left", pad=8)
        ax.text(0.99, 0.06, f"{src} daily", transform=ax.transAxes, ha="right", va="bottom", fontsize=10, color="#5a554c")
        ax.yaxis.set_major_formatter(
            matplotlib.ticker.FuncFormatter(lambda x, _p: f"${x:,.0f}" if x >= 1 else f"${x:.4g}")
        )
    axes[-1].xaxis.set_major_locator(mdates.YearLocator())
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    axes[-1].set_xlabel("Date (UTC)")
    asof = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    fig.suptitle("BTC, ETH, SOL — daily close (log scale)", fontsize=20, fontweight="bold", y=0.995)
    fig.text(
        0.5,
        0.005,
        f"Research archive  ·  as of {asof}  ·  Coinbase daily closes  ·  not a backtest",
        ha="center",
        fontsize=10,
        color="#5a554c",
    )
    fig.tight_layout(rect=(0.02, 0.03, 0.98, 0.97))
    path = ROOT / "overview.png"
    fig.savefig(path, dpi=160)
    plt.close(fig)
    log(f"wrote chart {path} ({path.stat().st_size} bytes)")
    return path


def write_manifest_and_readme(cross: dict) -> tuple[Path, Path]:
    stats = collect_parquet_stats()
    manifest = {
        "created_utc": now_utc().isoformat(),
        "created_denver": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
        "root": str(ROOT),
        "notes": [
            "Keyless public endpoints only. Binance global and data.binance.vision were not used.",
            "No backtests were run on this archive.",
            "Gaps are listed, not forward-filled.",
            "Kraken hourly series use the official OHLCVT archive through 2026-09-30 and the public OHLC API for the most recent ~720 hours; the window in between is a recorded gap.",
            "Coin Metrics coverage_cap_daily is the sum of CapMrktCurUSD for this archive's selected assets plus USDT/USDC/DAI. It is not official total market cap or BTC dominance.",
            FNG_ATTR,
        ],
        "crosscheck_btc_daily_closes_coinbase_vs_kraken": cross,
        "files": stats,
        "totals": {
            "files": len(stats),
            "rows": int(sum(s["rows"] for s in stats)),
            "bytes": int(sum(s["bytes"] for s in stats)),
        },
    }
    path = ROOT / "manifest.json"
    path.write_text(json.dumps(manifest, indent=2, default=str))

    def group(source, timeframe=None, role_filter=None):
        rows = [s for s in stats if s["source"] == source and (timeframe is None or s["timeframe"] == timeframe)]
        return rows

    lines = []
    lines.append("# Crypto historical market-data archive")
    lines.append("")
    lines.append(f"Built {manifest['created_denver']}. Path: `{ROOT}`.")
    lines.append("")
    lines.append("This folder holds daily (and, for BTC/ETH/SOL, hourly) OHLCV from public, keyless sources, plus the alternative.me Fear & Greed history. Coin Metrics reference prices/market caps that used to live in `coinmetrics/` were quarantined under Lead Brain ruling R3 on 2026-12-04 to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/` and are not to be used in any cost or verdict. It is a research archive only. **No backtests were run on it.**")
    lines.append("")
    lines.append("Resume / top-up later:")
    lines.append("")
    lines.append("```bash")
    lines.append("<brain-root>/backtests/.venv/bin/python <brain-root>/raw/history/fetch_history.py")
    lines.append("```")
    lines.append("")
    lines.append("## Sources")
    lines.append("")
    lines.append("- **Coinbase Exchange** public candles (`api.exchange.coinbase.com/products/<pair>/candles`), 300 candles per call, paginated. As far back as each USD book goes.")
    lines.append("- **Kraken** official published OHLCVT historical CSVs (`assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.partXX`, range-extracted) plus the public OHLC API for the most recent ~720 candles. The public OHLC API alone cannot cover full multi-year history.")
    lines.append("- **Coin Metrics community API** (`PriceUSD`, `CapMrktCurUSD`, daily) — QUARANTINED 2026-12-04 under Lead Brain ruling R3 (decisions/2026-12-04-1110-lead-brain-rulings.md). Files moved to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/`. Not fetched on a plain run of this script (`coinmetrics` is opt-in only, and only with a new dated ruling). The vintage puller is stopped; its output is at `quarantine/2026-12-04-coinmetrics/raw/coinmetrics-vintages/`.")
    lines.append("- **alternative.me** Fear & Greed Index API (`limit=0`). " + FNG_ATTR + ".")
    lines.append("- **Not used:** Binance.com, data.binance.vision, GeckoTerminal, or any site whose terms forbid automated collection.")
    lines.append("")
    lines.append("## Coins")
    lines.append("")
    lines.append("Primary: BTC, ETH, SOL. Other major USD markets: XRP, DOGE, ADA, AVAX, LINK, DOT, LTC, BCH, POL, UNI, ATOM, XLM, AAVE, NEAR, SHIB, APT, SUI, FIL, ETC, HBAR. MATIC is stored as historical context (Coinbase status: delisted; POL is the successor). DOGE is `XDGUSD` on Kraken.")
    lines.append("")
    lines.append("## Coverage")
    lines.append("")

    def table(rows):
        if not rows:
            lines.append("_None._")
            lines.append("")
            return
        lines.append("| Pair | Rows | First (UTC) | Last (UTC) | Gaps (missing bars) | Size |")
        lines.append("|---|---:|---|---|---:|---:|")
        for s in rows:
            first = (s["first_timestamp"] or "")[:19].replace("T", " ")
            last = (s["last_timestamp"] or "")[:19].replace("T", " ")
            lines.append(
                f"| {s['pair']} | {s['rows']:,} | {first} | {last} | {s['gap_count']} ({s['missing_bars']:,}) | {s['bytes']:,} |"
            )
        lines.append("")

    lines.append("### Coinbase daily")
    lines.append("")
    table(group("coinbase", "daily") or group("coinbase", "1d"))
    # timeframe folder is "1d" / "1h" in our writer — check both in case
    if not group("coinbase", "daily") and not group("coinbase", "1d"):
        pass
    lines.append("### Coinbase hourly (BTC, ETH, SOL)")
    lines.append("")
    table(group("coinbase", "hourly") or group("coinbase", "1h"))
    lines.append("### Kraken daily")
    lines.append("")
    table(group("kraken", "daily") or group("kraken", "1d"))
    lines.append("### Kraken hourly (BTC, ETH, SOL)")
    lines.append("")
    table(group("kraken", "hourly") or group("kraken", "1h"))
    lines.append("Kraken hourly combines the official archive through 2026-09-30 23:00 UTC with the public OHLC API's most recent ~720 hours. The month-plus window between those two segments (roughly 2026-10-01 through early 2026-11) is a recorded gap and is not forward-filled. Additional hourly 'missing bars,' especially on BTC and ETH in the early years, are hours with no trades in the official archive. Daily series do not have the 2026 join hole, because 720 daily API candles comfortably cover the post-archive period. Kraken's MATICUSD book ends 2025-03-31 (pair retired; use POLUSD after that). Kraken HBARUSD only starts 2025-07-10; Coinbase HBAR-USD goes back to 2022-10-13.")
    lines.append("")
    lines.append("### Coin Metrics daily (PriceUSD, CapMrktCurUSD)")
    lines.append("")
    table([s for s in stats if s["source"] == "coinmetrics"])
    lines.append("`coverage_cap_daily` sums `CapMrktCurUSD` across the selected coins plus USDT, USDC and DAI. It is a **coverage sum**, not official total crypto market cap, and `btc_share_of_coverage` is not official BTC dominance. Coin Metrics community does not serve `CapMrktCurUSD` for SOL; that file is `PriceUSD` only.")
    lines.append("")
    lines.append("### Fear & Greed")
    lines.append("")
    table([s for s in stats if s["source"] == "alternative_me"])
    lines.append(FNG_ATTR + ".")
    lines.append("")
    lines.append("## BTC daily close cross-check (Coinbase vs Kraken)")
    lines.append("")
    if cross.get("n_overlap"):
        lines.append(
            f"- Overlap: {cross['n_overlap']:,} days, {cross['overlap_first'][:10]} → {cross['overlap_last'][:10]}."
        )
        lines.append(
            f"- Median absolute difference: **${cross['median_abs_diff_usd']:.2f}** "
            f"(median {cross['median_abs_diff_bps']:.2f} bps; p95 {cross['p95_abs_diff_bps']:.2f} bps; "
            f"max ${cross['max_abs_diff_usd']:.2f})."
        )
        lines.append("- A non-zero difference is expected: these are two venues' official daily closes, not a single tape.")
        if cross.get("largest_abs_diffs"):
            bits = []
            for o in cross["largest_abs_diffs"]:
                bits.append(
                    f"{o['date']} (Coinbase ${o['close_coinbase']:,.2f} vs Kraken ${o['close_kraken']:,.2f}, "
                    f"${o['abs_diff_usd']:,.2f} / {o['abs_diff_bps']:.0f} bps)"
                )
            lines.append("- Largest absolute differences: " + "; ".join(bits) + ".")
            lines.append("- On 2026-11-13 Coinbase's daily close equals its session low ($64,113) while Kraken closed $68,236; Coinbase's next open ($68,236.54) matches the Kraken close. Dec 2017 differences are from the 2017 blow-off, when venue prints often diverged.")
    else:
        lines.append(f"- Cross-check could not be completed: {cross}")
    lines.append("")
    lines.append("## Already on disk (not re-downloaded)")
    lines.append("")
    lines.append("- Coinbase BTC/ETH/SOL daily and hourly already fetched for other research (`raw/research/batch-04-phi-test/data/`) were imported, then topped up to the last closed bar.")
    lines.append("- Kraken official archive CSVs already extracted for XBTUSD, ETHUSD and SOLUSD (`backtests/_shared/kraken_ohlc/archive_*.csv`) were reused.")
    lines.append("- Coin Metrics flow/supply vintages were quarantined 2026-12-04 under R3 to `quarantine/2026-12-04-coinmetrics/raw/coinmetrics-vintages/`.")
    lines.append("- Workspace-root `crypto_5y_coinbase.json` only covers 2021-11-05 → 2026-11-06 for three coins and was not copied; the Coinbase series here go back to each book's listing date and through the last closed session.")
    lines.append("")
    lines.append("## Files")
    lines.append("")
    lines.append("- `coinbase/<1d|1h>/<PAIR>.parquet` — venue OHLCV, bar-open Unix timestamp (UTC), no gap fill.")
    lines.append("- `kraken/<1d|1h>/<PAIR>.parquet` — same schema; Kraken pair names (`XBTUSD`, `XDGUSD`, …).")
    lines.append("- Coin Metrics parquets (quarantined 2026-12-04, R3): `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/daily/<asset>.parquet` and `.../coverage_cap_daily.parquet`.")
    lines.append("- `alternative_me/fear_greed_daily.parquet` plus `ATTRIBUTION.txt`.")
    lines.append("- `overview.png` — phone-friendly log-scale daily closes for BTC, ETH and SOL.")
    lines.append("- `manifest.json` — per-file first/last timestamp, rows, gaps, sha256.")
    lines.append("- `fetch_history.py` — this builder; safe to re-run.")
    lines.append("")
    tot = manifest["totals"]
    lines.append(f"Totals: {tot['files']} parquet files, {tot['rows']:,} rows, {tot['bytes']:,} bytes of parquet.")
    lines.append("")
    readme = ROOT / "README.md"
    readme.write_text("\n".join(lines) + "\n")
    log(f"wrote {path} and {readme}")
    return path, readme


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="coinbase,kraken,fng,chart,manifest",
                    help="comma-separated steps. coinmetrics removed from the default 2026-12-04 12:51 MST (Technician) per Lead Brain ruling R3: Coin Metrics failed its terms check; files quarantined under quarantine/2026-12-04-coinmetrics/. Pass --only coinmetrics explicitly to opt in, only with a new dated ruling.")
    args = ap.parse_args()
    steps = {s.strip() for s in args.only.split(",") if s.strip()}
    ROOT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    log(f"start steps={sorted(steps)} last_closed_daily={datetime.fromtimestamp(last_closed_open(86400), timezone.utc)} last_closed_hourly={datetime.fromtimestamp(last_closed_open(3600), timezone.utc)}")
    errors = []
    if "coinbase" in steps:
        try:
            fetch_coinbase(hourly_primaries=True)
        except Exception:
            errors.append("coinbase")
            log("COINBASE FAILED\n" + traceback.format_exc())
    if "kraken" in steps:
        try:
            fetch_kraken(hourly_primaries=True)
        except Exception:
            errors.append("kraken")
            log("KRAKEN FAILED\n" + traceback.format_exc())
    if "coinmetrics" in steps:
        try:
            fetch_coinmetrics()
        except Exception:
            errors.append("coinmetrics")
            log("COINMETRICS FAILED\n" + traceback.format_exc())
    if "fng" in steps:
        try:
            fetch_fng()
        except Exception:
            errors.append("fng")
            log("FNG FAILED\n" + traceback.format_exc())
    cross = {}
    if "chart" in steps or "manifest" in steps:
        try:
            cross = crosscheck_btc()
            log(f"cross-check {cross}")
        except Exception:
            errors.append("crosscheck")
            log("CROSSCHECK FAILED\n" + traceback.format_exc())
            cross = {"error": "failed"}
    if "chart" in steps:
        try:
            write_chart()
        except Exception:
            errors.append("chart")
            log("CHART FAILED\n" + traceback.format_exc())
    if "manifest" in steps:
        try:
            write_manifest_and_readme(cross)
        except Exception:
            errors.append("manifest")
            log("MANIFEST FAILED\n" + traceback.format_exc())
    log(f"done errors={errors or 'none'}")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
