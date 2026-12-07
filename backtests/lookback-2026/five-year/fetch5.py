"""Five-year data (Amendment 2). Coinbase public candles, archive first, then lookback-2026/data, then paced fetches
(fetch_data.get sleeps 0.2 s per call). Incremental: fills the missing head and the tail only. PAPER/BACKTEST ONLY."""
import sys, time, json
from pathlib import Path
from datetime import datetime, timezone
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import pandas as pd
import fetch_data as FD
DATA = HERE / "data"; OLD = HERE.parent / "data"
H1_START = int(datetime(2021, 11, 15, tzinfo=timezone.utc).timestamp()); D1_START = int(datetime(2020, 10, 1, tzinfo=timezone.utc).timestamp())
def log(m):
    DATA.mkdir(exist_ok=True)
    with open(DATA / "fetch.log", "a") as f: f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} {m}\n")
def seed(sym, tf, start):
    p = DATA / tf / f"{sym}.parquet"
    if p.exists(): return pd.read_parquet(p), "existing"
    a = FD.from_archive(sym, tf)
    if a is not None and len(a): return a[a.ts >= start].reset_index(drop=True), "raw/history archive"
    o = OLD / tf / f"{sym}.parquet"
    if o.exists(): return pd.read_parquet(o), "lookback-2026/data"
    return None, "none"
def update(sym, tf, now, first_daily=None):
    gran = 3600 if tf == "1h" else 86400
    start = H1_START if tf == "1h" else D1_START
    if tf == "1h" and first_daily is not None: start = max(start, (first_daily // gran) * gran)
    last_closed = (now // gran) * gran - gran
    df, src = seed(sym, tf, start); err = None; got = 0
    if df is not None and len(df): df = df[df.ts >= start]
    ranges = []
    if df is None or not len(df): ranges.append((start, last_closed))
    else:
        if int(df.ts.min()) > start + gran and not (tf == "1d" and sym in ("BONK","WIF","TRUMP","PEPE","POL") and int(df.ts.min()) > start):
            ranges.append((start, int(df.ts.min()) - gran))
        if int(df.ts.max()) + gran <= last_closed: ranges.append((int(df.ts.max()) + gran, last_closed))
    for a, b in ranges:
        rows, e = FD.candles(sym, gran, a, b); err = err or e
        if rows:
            new = FD.frame(rows); new = new[new.ts <= last_closed]; got += len(new)
            df = new if df is None else FD.frame(pd.concat([df, new]).values.tolist())
    if df is not None and len(df):
        df = df[df.ts <= last_closed]; df["ts"] = df.ts.astype("int64"); (DATA / tf).mkdir(parents=True, exist_ok=True); df.to_parquet(DATA / tf / f"{sym}.parquet", index=False)
    log(f"{sym} {tf}: seed={src} fetched={got} rows={0 if df is None else len(df)} err={err}")
    return df, err
if __name__ == "__main__":
    now = int(time.time()); summ = {}; first = []
    for sym in FD.UNIVERSE:
        d, e1 = update(sym, "1d", now)
        fd = int(d.ts.min()) if d is not None and len(d) else None
        h, e2 = update(sym, "1h", now, fd)
        summ[sym] = dict(daily_err=e1, hourly_err=e2)
        first.append(dict(coin=sym, first_daily_utc=(datetime.fromtimestamp(fd, timezone.utc).date().isoformat() if fd else "not measured"),
                          daily_rows=0 if d is None else len(d), first_hourly_utc=(datetime.fromtimestamp(int(h.ts.min()), timezone.utc).strftime("%Y-%m-%d %H:%M") if h is not None and len(h) else "not measured"),
                          hourly_rows=0 if h is None else len(h)))
    pd.DataFrame(first).to_csv(HERE / "coin-first-dates.csv", index=False)
    (DATA / "fetch_summary.json").write_text(json.dumps(dict(run_at=datetime.now().astimezone().isoformat(timespec="seconds"), series=summ), indent=1))
    print("fetch5 done")
