#!/usr/bin/env python3
"""Fetch official Kraken spot OHLCVT for XBTUSD, ETHUSD, SOLUSD (1d and 1h).

Never uses Binance. History through 2026-09-30 comes from Kraken's published
OHLCVT archive (range-extracted). Later bars come from the public OHLC API
and, for any hourly gap, public trades aggregated to 60-minute bars.
Usage: python3 fetch_kraken_ohlc.py [--force] [--out DIR]
"""
from __future__ import annotations
import argparse, calendar, io, os, struct, sys, time, zlib, datetime as dt
from pathlib import Path

import pandas as pd
import requests

UA = "Mozilla/5.0 (compatible; research-ohlc/1.0)"
PART_BASE = "https://assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.part{}"
PART_SIZES = [2097152000, 2097152000, 2097152000, 2097152000, 1157945626]
TOTAL = sum(PART_SIZES)
ARCHIVE_END = dt.datetime(2026, 9, 30, 23, 0, tzinfo=dt.timezone.utc)  # last possible hourly open on 2026-09-30
LAST_CLOSED_LIMIT = dt.datetime(2026, 12, 3, 23, 59, 59, tzinfo=dt.timezone.utc)
PAIRS = ["XBTUSD", "ETHUSD", "SOLUSD"]
INTERVALS = {"1d": 1440, "1h": 60}
# Central-directory facts recorded from the official zip on 2026-12-03 (sparse read).
ARCHIVE_FILES = {
    "ETHUSD_1440.csv": dict(csize=117802, local_off=2636799787),
    "ETHUSD_60.csv": dict(csize=2362224, local_off=2667944798),
    "SOLUSD_1440.csv": dict(csize=53026, local_off=6384213653),
    "SOLUSD_60.csv": dict(csize=1085978, local_off=6399007440),
    "XBTUSD_1440.csv": dict(csize=138652, local_off=8371877212),
    "XBTUSD_60.csv": dict(csize=2569361, local_off=8405177716),
}

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = HERE / "kraken_ohlc"
SESS = requests.Session()
SESS.headers["User-Agent"] = UA


def locate(offset: int):
    acc = 0
    for i, sz in enumerate(PART_SIZES):
        if offset < acc + sz:
            return i, offset - acc
        acc += sz
    raise ValueError(offset)


def fetch_range(gstart: int, gend: int) -> bytes:
    chunks = []
    pos = gstart
    while pos < gend:
        i, lo = locate(pos)
        take = min(gend - pos, PART_SIZES[i] - lo)
        url = PART_BASE.format(f"{i:02d}")
        headers = {"Range": f"bytes={lo}-{lo + take - 1}"}
        last_err = None
        for attempt in range(8):
            try:
                r = SESS.get(url, headers=headers, timeout=180)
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
    return b"".join(chunks)


def extract_csv(name: str, meta: dict) -> bytes:
    # local header + name + extra + compressed payload; 4 KiB slack is plenty
    slack = 4096
    start = meta["local_off"]
    blob = fetch_range(start, start + 30 + slack + meta["csize"])
    if blob[:4] != b"PK\x03\x04":
        raise RuntimeError(f"{name}: bad local header {blob[:4]!r}")
    namelen, extralen = struct.unpack_from("<HH", blob, 26)
    data_off = 30 + namelen + extralen
    comp = blob[data_off: data_off + meta["csize"]]
    if len(comp) != meta["csize"]:
        raise RuntimeError(f"{name}: short compressed payload {len(comp)} != {meta['csize']}")
    return zlib.decompress(comp, -15)


def parse_ohlcvt(raw: bytes) -> pd.DataFrame:
    df = pd.read_csv(io.BytesIO(raw), header=None,
                     names=["timestamp", "open", "high", "low", "close", "volume", "trades"])
    df["timestamp"] = df["timestamp"].astype("int64")
    for c in ("open", "high", "low", "close", "volume"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["trades"] = pd.to_numeric(df["trades"], errors="coerce").fillna(0).astype("int64")
    df = df.dropna(subset=["timestamp", "open", "high", "low", "close"])
    df = df[(df["high"] > 0) & (df["low"] > 0)].drop_duplicates("timestamp").sort_values("timestamp")
    return df.reset_index(drop=True)


def calendar_fill(df: pd.DataFrame, freq_min: int) -> pd.DataFrame:
    if df.empty:
        return df
    step = freq_min * 60
    start, end = int(df["timestamp"].iloc[0]), int(df["timestamp"].iloc[-1])
    # snap start/end already on grid (Kraken uses bar-open unix)
    idx = pd.RangeIndex(start, end + 1, step, name="timestamp")
    out = df.set_index("timestamp").reindex(idx)
    # fill empty bars from previous close
    prev_close = out["close"].ffill()
    empty = out["close"].isna()
    for c in ("open", "high", "low", "close"):
        out.loc[empty, c] = prev_close[empty]
    out.loc[empty, "volume"] = 0.0
    out.loc[empty, "trades"] = 0
    out = out.dropna(subset=["close"]).reset_index()
    return out


def kraken_ohlc_api(pair: str, interval: int, since: int | None = None) -> pd.DataFrame:
    params = {"pair": pair, "interval": interval}
    if since is not None:
        params["since"] = since
    last_err = None
    for attempt in range(8):
        try:
            r = SESS.get("https://api.kraken.com/0/public/OHLC", params=params, timeout=60)
            j = r.json()
            if r.status_code == 200 and not j.get("error"):
                result = j["result"]
                key = next(k for k in result if k != "last")
                rows = result[key]
                # [time, open, high, low, close, vwap, volume, count]
                df = pd.DataFrame(rows, columns=["timestamp", "open", "high", "low", "close", "vwap", "volume", "trades"])
                df["timestamp"] = df["timestamp"].astype("int64")
                for c in ("open", "high", "low", "close", "volume"):
                    df[c] = pd.to_numeric(df[c], errors="coerce")
                df["trades"] = pd.to_numeric(df["trades"], errors="coerce").fillna(0).astype("int64")
                return df[["timestamp", "open", "high", "low", "close", "volume", "trades"]]
            last_err = j.get("error") or r.status_code
        except Exception as e:
            last_err = repr(e)
        time.sleep(1 + attempt)
    raise RuntimeError(f"OHLC API {pair} {interval}: {last_err}")


def trades_to_hourly(pair: str, start: dt.datetime, end: dt.datetime) -> pd.DataFrame:
    """Paginate public trades from start and aggregate to 60-minute bars up to end (exclusive of unclosed)."""
    since_ns = int(start.timestamp() * 1_000_000_000)
    end_s = int(end.timestamp())
    rows = []
    last_since = None
    nreq = 0
    t0 = time.time()
    while True:
        nreq += 1
        last_err = None
        for attempt in range(8):
            try:
                r = SESS.get("https://api.kraken.com/0/public/Trades",
                             params={"pair": pair, "since": since_ns, "count": 1000}, timeout=60)
                j = r.json()
                if r.status_code == 200 and not j.get("error"):
                    result = j["result"]
                    key = next(k for k in result if k != "last")
                    batch = result[key]
                    last = int(result["last"])
                    break
                last_err = j.get("error") or r.status_code
            except Exception as e:
                last_err = repr(e)
            time.sleep(1 + attempt)
        else:
            raise RuntimeError(f"Trades API {pair}: {last_err}")
        if not batch:
            break
        for rec in batch:
            # [price, volume, time, side, type, misc, id?]
            ts = float(rec[2])
            if ts >= end_s:
                batch = []
                break
            if ts >= start.timestamp():
                rows.append((ts, float(rec[0]), float(rec[1])))
        if nreq % 50 == 0:
            last_t = rows[-1][0] if rows else None
            print(f"  trades {pair} req={nreq} stored={len(rows)} last={last_t} elapsed={time.time()-t0:.0f}s", flush=True)
        if last == last_since or not batch:
            # either end of history or we hit end_s
            if not batch or (rows and rows[-1][0] >= end_s - 1):
                break
            if last == last_since:
                print(f"  trades {pair} pagination stalled at {last}", flush=True)
                break
        last_since = last
        since_ns = last
        time.sleep(0.15)
        # safety: if the API cannot go back to `start`, the first trades may be later
        if nreq == 1 and rows and rows[0][0] > start.timestamp() + 3600 * 6:
            print(f"  trades {pair} first trade at {rows[0][0]} later than requested start {start}", flush=True)
    if not rows:
        return pd.DataFrame(columns=["timestamp", "open", "high", "low", "close", "volume", "trades"])
    tdf = pd.DataFrame(rows, columns=["ts", "price", "volume"])
    tdf["timestamp"] = (tdf["ts"] // 3600 * 3600).astype("int64")
    g = tdf.groupby("timestamp", sort=True)
    out = pd.DataFrame({
        "timestamp": g.size().index,
        "open": g["price"].first().values,
        "high": g["price"].max().values,
        "low": g["price"].min().values,
        "close": g["price"].last().values,
        "volume": g["volume"].sum().values,
        "trades": g.size().values,
    })
    return out


def last_closed_bar_open(freq_min: int, now: dt.datetime | None = None) -> int:
    now = now or dt.datetime.now(dt.timezone.utc)
    if now > LAST_CLOSED_LIMIT:
        now = LAST_CLOSED_LIMIT
    step = freq_min * 60
    ts = int(now.timestamp())
    open_ts = ts - (ts % step)
    # if we are still inside this bar, the last closed open is the previous one
    if ts < open_ts + step:
        open_ts -= step
    return open_ts


def merge_and_fill(arch: pd.DataFrame, extra: pd.DataFrame, freq_min: int) -> pd.DataFrame:
    last_closed = last_closed_bar_open(freq_min)
    parts = [arch]
    if extra is not None and len(extra):
        parts.append(extra)
    df = pd.concat(parts, ignore_index=True)
    df = df.drop_duplicates("timestamp", keep="last").sort_values("timestamp")
    df = df[df["timestamp"] <= last_closed].reset_index(drop=True)
    df = calendar_fill(df, freq_min)
    df = df[df["timestamp"] <= last_closed].reset_index(drop=True)
    return df


def extend_pair(pair: str, freq_min: int, arch: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    last_arch = int(arch["timestamp"].iloc[-1])
    last_closed = last_closed_bar_open(freq_min)
    note = f"archive last {last_arch}"
    if last_arch >= last_closed:
        return calendar_fill(arch[arch["timestamp"] <= last_closed], freq_min), note + "; no extension needed"
    # always try the public OHLC API (most recent 720 candles)
    api = kraken_ohlc_api(pair, freq_min)
    api = api[(api["timestamp"] > last_arch) & (api["timestamp"] <= last_closed)]
    note += f"; api rows after archive {len(api)}"
    if api.empty:
        extra = api
    else:
        extra = api
        gap_start = last_arch + freq_min * 60
        first_api = int(api["timestamp"].iloc[0])
        if first_api > gap_start and freq_min == 60:
            # Pre-registered fallback: do not leave a hole in the middle of the
            # hourly series. Public OHLC only returns the last 720 hours, and a
            # full public-trades backfill of the Oct-Nov 2026 gap is too large
            # for a single run. Hourly series are therefore cut at the archive
            # end (2026-09-30). Pass --fill-trades to attempt the backfill.
            if "--fill-trades" in sys.argv:
                start = dt.datetime.fromtimestamp(gap_start, dt.timezone.utc)
                end = dt.datetime.fromtimestamp(first_api, dt.timezone.utc)
                print(f"filling hourly gap {pair} {start} -> {end} from trades", flush=True)
                tr = trades_to_hourly(pair, start, end)
                tr = tr[(tr["timestamp"] >= gap_start) & (tr["timestamp"] < first_api)]
                note += f"; trades gap bars {len(tr)}"
                extra = pd.concat([tr, api], ignore_index=True)
            else:
                extra = pd.DataFrame(columns=arch.columns)
                note += f"; hourly API starts at {first_api}, gap not backfilled (no --fill-trades); will cut at archive end"
        elif first_api > gap_start and freq_min == 1440:
            note += f"; daily gap of {(first_api-gap_start)//86400} days could not be filled from 720-candle API"
    out = merge_and_fill(arch, extra, freq_min)
    # if a hole remains after fill, either cut at archive end (hourly, as pre-registered) or keep daily with fill
    step = freq_min * 60
    expected = set(range(int(out["timestamp"].iloc[0]), int(out["timestamp"].iloc[-1]) + 1, step))
    have = set(out["timestamp"].astype("int64"))
    missing = sorted(expected - have)
    if missing:
        # calendar_fill should have removed interior holes; if the series jumps, cut at first jump for hourly
        if freq_min == 60:
            cut = last_arch
            out = calendar_fill(arch[arch["timestamp"] <= cut], 60)
            note += f"; HOURLY CUT AT ARCHIVE END because of unfilled gap ({len(missing)} missing bars)"
        else:
            note += f"; daily still missing {len(missing)} bars after fill"
    return out, note


def write_pair_tf(out_dir: Path, pair: str, tf: str, df: pd.DataFrame, note: str):
    df = df.copy()
    df["date"] = pd.to_datetime(df["timestamp"], unit="s", utc=True)
    path = out_dir / f"{pair}_{tf}.csv"
    df.to_csv(path, index=False)
    with open(out_dir / "fetch.log", "a") as f:
        f.write(f"{pair} {tf} n={len(df)} {df['date'].iloc[0]} -> {df['date'].iloc[-1]} | {note}\n")
    print(pair, tf, len(df), df["date"].iloc[0], "->", df["date"].iloc[-1], note, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    needed = [f"{p}_{tf}.csv" for p in PAIRS for tf in INTERVALS]
    if not args.force and all((out_dir / n).exists() for n in needed):
        print("cached", out_dir)
        return
    # extract archive files
    raws = {}
    for fname, meta in ARCHIVE_FILES.items():
        dest = out_dir / f"archive_{fname}"
        if dest.exists() and not args.force:
            raws[fname] = dest.read_bytes()
            print("cached archive", fname, len(raws[fname]))
        else:
            print("extracting", fname, flush=True)
            raw = extract_csv(fname, meta)
            dest.write_bytes(raw)
            raws[fname] = raw
            print("  wrote", dest, "bytes", len(raw), flush=True)
    log_path = out_dir / "fetch.log"
    if args.force and log_path.exists():
        log_path.unlink()
    for pair in PAIRS:
        for tf, minutes in INTERVALS.items():
            fname = f"{pair}_{minutes}.csv"
            arch = parse_ohlcvt(raws[fname])
            print(f"archive {pair} {tf} n={len(arch)} last={arch['timestamp'].iloc[-1]}", flush=True)
            df, note = extend_pair(pair, minutes, arch)
            write_pair_tf(out_dir, pair, tf, df, note)


if __name__ == "__main__":
    main()
