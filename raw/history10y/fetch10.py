"""Ten-year shared dataset (standing window 2017-01-01..2027-01-01, the Owner via Lead Brain 2026-12-04 13:23 MST).
Coinbase Exchange public candles only (keyless GET, 300 bars/call, paced). Archive first (raw/history/coinbase,
lookback-2026/five-year/data), then paced fetches for the missing head and tail. NO back-fill, NO forward-fill.
Writes 1h/<SYM>.parquet and 1d/<SYM>.parquet with columns ts,o,h,l,c,v,placeholder (raw as served; placeholder =
flat zero-volume bar that Coinbase serves for hours/days with no trades, e.g. outages or the XRP 2021-01-20..2023-07-12 suspension).
Also writes coin-start-dates.csv, gaps.csv, MANIFEST.sha256, fetch_summary.json. PAPER/BACKTEST ONLY."""
import sys, time, json, hashlib
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd, numpy as np
HERE = Path(__file__).resolve().parent
LB = Path("<brain-root>/backtests/lookback-2026"); sys.path.insert(0, str(LB))
import fetch_data as FD          # paced Coinbase client (0.2 s sleep per call, retries on 429/5xx); asserts no binance/deribit
UNIVERSE = FD.UNIVERSE           # 27 coins (2026 snapshot; MATIC excluded, POL is successor)
ARCH = Path("<brain-root>/raw/history/coinbase"); FIVE = LB / "five-year" / "data"
UTC = timezone.utc
H1_FLOOR = int(datetime(2016, 12, 1, tzinfo=UTC).timestamp())   # 744 h warm-up before 2017-01-01 (S1 needs 300 contiguous bars)
WINDOW_START = int(datetime(2017, 1, 1, 7, tzinfo=UTC).timestamp())  # 2017-01-01 00:00 MST
def log(m):
    with open(HERE / "fetch.log", "a") as f: f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} {m}\n")
def norm(df):
    df = df[["ts", "o", "h", "l", "c", "v"]].copy(); df["ts"] = df.ts.astype("int64")
    df = df.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    df["placeholder"] = (df.v == 0) & (df.o == df.h) & (df.h == df.l) & (df.l == df.c)
    return df
def seeds(sym, tf):
    out = []
    p = HERE / tf / f"{sym}.parquet"
    if p.exists(): out.append(("existing history10y", pd.read_parquet(p)))
    a = FD.from_archive(sym, tf)
    if a is not None and len(a): out.append(("raw/history/coinbase archive", a))
    f = FIVE / tf / f"{sym}.parquet"
    if f.exists(): out.append(("five-year/data", pd.read_parquet(f)))
    return out
def build(sym, tf, now):
    gran = 3600 if tf == "1h" else 86400
    last_closed = (now // gran) * gran - gran
    src = seeds(sym, tf); used = [s for s, _ in src]
    df = norm(pd.concat([d for _, d in src])) if src else None
    floor = H1_FLOOR if tf == "1h" else 0
    ranges = []; err = None; got = 0
    if tf == "1h":
        dd = pd.read_parquet(HERE / "1d" / f"{sym}.parquet")
        listing = int(dd.ts.min())
        lo = max(floor, listing)
        if df is None or not len(df): ranges.append((lo, last_closed))
        else:
            df = df[df.ts >= lo]
            if int(df.ts.min()) > lo: ranges.append((lo, int(df.ts.min()) - gran))
            if int(df.ts.max()) + gran <= last_closed: ranges.append((int(df.ts.max()) + gran, last_closed))
    else:
        if df is None or not len(df):
            ranges.append((int(datetime(2015, 1, 1, tzinfo=UTC).timestamp()), last_closed))
        elif int(df.ts.max()) + gran <= last_closed: ranges.append((int(df.ts.max()) + gran, last_closed))
    for a, b in ranges:
        rows, e = FD.candles(sym, gran, a, b); err = err or e
        if rows:
            new = FD.frame(rows); got += len(new)
            df = norm(new) if df is None else norm(pd.concat([df[["ts","o","h","l","c","v"]], new]))
        log(f"{sym} {tf} fetched {a}..{b}: {len(rows)} rows err={e}")
    df = df[(df.ts <= last_closed) & (df.ts >= floor)].reset_index(drop=True)
    (HERE / tf).mkdir(exist_ok=True); df.to_parquet(HERE / tf / f"{sym}.parquet", index=False)
    return df, dict(seeds=used, fetched_rows=got, err=err, fetch_ranges=[[a, b] for a, b in ranges])
def runs(mask):
    """(start_idx, length) of consecutive True runs"""
    out = []; i = 0; m = mask.values; n = len(m)
    while i < n:
        if m[i]:
            j = i
            while j < n and m[j]: j += 1
            out.append((i, j - i)); i = j
        else: i += 1
    return out
def iso(t): return datetime.fromtimestamp(int(t), UTC).strftime("%Y-%m-%d %H:%M")
if __name__ == "__main__":
    now = int(time.time()); summ = {}; starts = []; gaps = []
    for sym in UNIVERSE:
        d, i1 = build(sym, "1d", now)
        h, i2 = build(sym, "1h", now)
        summ[sym] = {"1d": i1, "1h": i2}
        for tf, df, gran in (("1d", d, 86400), ("1h", h, 3600)):
            ts = df.ts.values; dif = np.diff(ts)
            for k in np.where(dif > gran)[0]:
                gaps.append(dict(coin=sym, tf=tf, kind="missing_bars", from_utc=iso(ts[k] + gran), to_utc=iso(ts[k + 1] - gran), bars=int(dif[k] // gran - 1)))
            for s0, L in runs(df.placeholder):
                gaps.append(dict(coin=sym, tf=tf, kind="placeholder_flat_zero_volume", from_utc=iso(ts[s0]), to_utc=iso(ts[s0 + L - 1]), bars=int(L)))
        lst = int(d.ts.min())
        starts.append(dict(coin=sym, coinbase_first_daily_utc=iso(lst)[:10], coinbase_first_hourly_utc=iso(h.ts.min()),
                           window_entry_utc=iso(max(lst, WINDOW_START)) if lst > WINDOW_START else "2017-01-01 07:00 (window start; listed earlier)",
                           listed_before_window=bool(lst < WINDOW_START), daily_rows=len(d), hourly_rows=len(h),
                           hourly_missing_bars=int(((np.diff(h.ts.values) // 3600) - 1).clip(min=0).sum()),
                           hourly_placeholder_bars=int(h.placeholder.sum()), daily_placeholder_bars=int(d.placeholder.sum()),
                           last_hourly_utc=iso(h.ts.max())))
        print(sym, len(d), len(h), i2["fetched_rows"], i2["err"], flush=True)
    pd.DataFrame(starts).to_csv(HERE / "coin-start-dates.csv", index=False)
    pd.DataFrame(gaps).to_csv(HERE / "gaps.csv", index=False)
    (HERE / "fetch_summary.json").write_text(json.dumps(dict(run_at=datetime.now().astimezone().isoformat(timespec="seconds"), series=summ), indent=1))
    lines = []
    for p in sorted(list((HERE / "1h").glob("*.parquet")) + list((HERE / "1d").glob("*.parquet"))):
        lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(HERE)}")
    (HERE / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    print("fetch10 done", flush=True)
