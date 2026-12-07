"""Lookback data: Coinbase Exchange public candles (keyless GET). Archive first (raw/history), fetch the rest.
Writes data/1h/<SYM>.parquet and data/1d/<SYM>.parquet (columns ts,o,h,l,c,v). Incremental: only fetches after the last stored bar."""
import sys, time, json
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd, requests
HERE = Path(__file__).resolve().parent
ARCH = Path("<brain-root>/raw/history/coinbase")
UNIVERSE = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE","NEAR",
            "SHIB","APT","SUI","FIL","ETC","HBAR","BONK","WIF","TRUMP","PEPE"]
H1_START = int(datetime(2025, 11, 15, tzinfo=timezone.utc).timestamp())   # warm-up for 300-bar windows
D1_START = int(datetime(2023, 1, 1, tzinfo=timezone.utc).timestamp())    # >= 365 bars before Jan 2026 rank dates
S = requests.Session(); S.headers["User-Agent"] = "owner-personal-research-lookback/1.0 (public candles, read-only)"
def log(m):
    with open(HERE / "data" / "fetch.log", "a") as f: f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} {m}\n")
def get(url, params):
    assert "binance" not in url and "deribit" not in url
    for a in range(6):
        try:
            r = S.get(url, params=params, timeout=30)
            if r.status_code == 200: time.sleep(0.2); return r.json()
            if r.status_code in (429, 500, 502, 503, 504): time.sleep(1.5 * (a + 1)); continue
            return {"error": r.status_code, "text": r.text[:200]}
        except Exception as e:
            time.sleep(1.5 * (a + 1)); last = str(e)
    return {"error": "retries"}
def candles(sym, gran, start, end):
    rows, t = [], start
    while t <= end:
        e = min(t + 300 * gran - gran, end)
        d = get(f"https://api.exchange.coinbase.com/products/{sym}-USD/candles",
                {"granularity": gran, "start": datetime.fromtimestamp(t, timezone.utc).isoformat().replace("+00:00","Z"),
                 "end": datetime.fromtimestamp(e, timezone.utc).isoformat().replace("+00:00","Z")})
        if isinstance(d, dict): log(f"{sym} {gran} {t} -> {d}"); return rows, str(d)
        rows += [(int(r[0]), float(r[3]), float(r[2]), float(r[1]), float(r[4]), float(r[5])) for r in d]
        t = e + gran
    return rows, None
def frame(rows):
    df = pd.DataFrame(rows, columns=["ts","o","h","l","c","v"]).drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    return df
def from_archive(sym, tf):
    p = ARCH / tf / f"{sym}-USD.parquet"
    if not p.exists(): return None
    d = pd.read_parquet(p)
    return frame(list(zip(d.timestamp, d.open, d.high, d.low, d.close, d.volume)))
def update(sym, tf, now):
    gran = 3600 if tf == "1h" else 86400
    out = HERE / "data" / tf / f"{sym}.parquet"; out.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(out) if out.exists() else None
    if df is None:
        a = from_archive(sym, tf)
        if a is not None: df = a[a.ts >= (H1_START if tf == "1h" else D1_START)]; log(f"{sym} {tf}: {len(df)} rows from raw/history archive")
    last_closed = (now // gran) * gran - gran            # open time of the last fully closed bar
    start = (int(df.ts.max()) + gran) if df is not None and len(df) else (H1_START if tf == "1h" else D1_START)
    err = None
    if start <= last_closed:
        rows, err = candles(sym, gran, start, last_closed)
        new = frame(rows) if rows else None
        if new is not None and len(new): new = new[new.ts <= last_closed]
        df = new if df is None else (pd.concat([df, new]) if new is not None else df)
        df = frame(df.values.tolist()) if df is not None else None
        log(f"{sym} {tf}: +{0 if new is None else len(new)} fetched (coinbase public), err={err}")
    if df is not None and len(df):
        df["ts"] = df.ts.astype("int64"); df.to_parquet(out, index=False)
    return (0 if df is None else len(df)), err
if __name__ == "__main__":
    now = int(time.time()); summary = {}
    for sym in UNIVERSE:
        for tf in ("1h", "1d"):
            n, err = update(sym, tf, now); summary[f"{sym}/{tf}"] = dict(rows=n, err=err)
    (HERE / "data" / "fetch_summary.json").write_text(json.dumps(dict(run_at=datetime.now().astimezone().isoformat(timespec="seconds"), series=summary), indent=1))
    print(json.dumps(summary))
