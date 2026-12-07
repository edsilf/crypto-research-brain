#!/usr/bin/env python3
"""Coinbase Exchange public 1m candle puller (BACKTEST DATA ONLY, no orders, no auth).
Endpoint: https://api.exchange.coinbase.com/products/<PAIR>/candles?granularity=60&start=..&end=..  (max 300 rows)
Row format returned: [time, low, high, open, close, volume].
Design: 5h (300-minute) UTC-aligned chunks from each year start; chunks fetched newest-first inside a year;
every chunk appended to data/partial/<PAIR>-<year>.csv and logged in data/reqlog/<PAIR>-<year>.jsonl (never deleted);
a year is finalised into data/coinbase/<PAIR>/<PAIR>-1m-<year>.parquet only when every chunk is done.
Task order: 2026, 2025, 2024, 2023, 2022, 2021, ... 2017. Global rate limiter shared by all threads. Retries on 429/5xx.
Gaps are NOT filled: Coinbase emits no candle for minutes with no trades.
Usage: nice -n 19 python3 fetch_1m.py --cutoff 2026-12-04T23:00:00Z [--workers 2] [--min-interval 0.25] [--coins BTC-USD,ETH-USD,SOL-USD]
"""
import argparse, os, sys, time, json, threading, datetime as dt, urllib.request, urllib.error
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://api.exchange.coinbase.com/products/{pair}/candles?granularity=60&start={s}&end={e}"
STARTS = {"BTC-USD": "2017-01-01", "ETH-USD": "2017-01-01", "SOL-USD": "2021-06-17"}
CHUNK = 300 * 60  # seconds
UA = "lowfee-scalping-backtest-fetch/1.0 (research; contact: local box)"
lock_rate = threading.Lock(); last_req = [0.0]
stats_lock = threading.Lock(); STATS = {"req": 0, "r429": 0, "err": 0, "rows": 0, "t0": time.time()}

def iso(ts): return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def epoch(s): return int(dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).timestamp())

def rate_wait(min_interval):
    with lock_rate:
        now = time.time(); wait = last_req[0] + min_interval - now
        if wait > 0: time.sleep(wait)
        last_req[0] = time.time()

def get(pair, s, e, min_interval):
    url = BASE.format(pair=pair, s=iso(s), e=iso(e))
    for attempt in range(10):
        rate_wait(min_interval)
        t = time.time(); code = None
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                code = r.status; body = json.loads(r.read())
            with stats_lock: STATS["req"] += 1
            return code, body, time.time() - t, attempt
        except urllib.error.HTTPError as ex:
            code = ex.code
            with stats_lock:
                STATS["req"] += 1
                if code == 429: STATS["r429"] += 1
                else: STATS["err"] += 1
            ra = ex.headers.get("Retry-After")
            time.sleep(float(ra) if ra else min(60, 2 ** attempt))
        except Exception:
            with stats_lock: STATS["err"] += 1
            time.sleep(min(60, 2 ** attempt))
    return code, None, 0.0, 9

def year_chunks(year, cutoff, first_ts):
    y0 = epoch(f"{year}-01-01T00:00:00Z"); y1 = epoch(f"{year+1}-01-01T00:00:00Z")
    lo = max(y0, first_ts); hi = min(y1, cutoff)
    if lo >= hi: return []
    # align chunks to y0 grid
    k0 = (lo - y0) // CHUNK; chunks = []
    k = k0
    while y0 + k * CHUNK < hi:
        s = max(y0 + k * CHUNK, lo); e = min(y0 + (k + 1) * CHUNK, hi) - 60  # inclusive end minute
        chunks.append((k, s, e)); k += 1
    return chunks[::-1]  # newest first

def do_year(pair, year, cutoff, min_interval):
    outdir = os.path.join(ROOT, "data", "coinbase", pair); os.makedirs(outdir, exist_ok=True)
    final = os.path.join(outdir, f"{pair}-1m-{year}.parquet")
    if os.path.exists(final): print(f"skip existing {final}", flush=True); return True
    first_ts = epoch(STARTS[pair] + "T00:00:00Z")
    chunks = year_chunks(year, cutoff, first_ts)
    if not chunks: return True
    part = os.path.join(ROOT, "data", "partial", f"{pair}-{year}.csv")
    rlog = os.path.join(ROOT, "data", "reqlog", f"{pair}-{year}.jsonl")
    done = set()
    if os.path.exists(rlog):
        for l in open(rlog):
            j = json.loads(l)
            if j.get("ok"): done.add(j["k"])
    fp = open(part, "a"); fl = open(rlog, "a")
    if os.path.getsize(part) == 0: fp.write("time,low,high,open,close,volume\n"); fp.flush()
    todo = [c for c in chunks if c[0] not in done]
    print(f"{pair} {year}: {len(chunks)} chunks, {len(todo)} to do", flush=True)
    for (k, s, e) in todo:
        code, body, lat, att = get(pair, s, e, min_interval)
        ok = body is not None and isinstance(body, list)
        n = len(body) if ok else 0
        if ok:
            for r in body:
                fp.write(",".join(str(x) for x in r) + "\n")
            fp.flush()
            with stats_lock: STATS["rows"] += n
        fl.write(json.dumps({"k": k, "s": s, "e": e, "http": code, "ok": ok, "n": n, "lat": round(lat, 3), "attempts": att + 1, "wall": iso(time.time())}) + "\n"); fl.flush()
    fp.close(); fl.close()
    # verify all chunks ok
    okc = set()
    for l in open(rlog):
        j = json.loads(l)
        if j.get("ok"): okc.add(j["k"])
    if not all(c[0] in okc for c in chunks):
        print(f"{pair} {year}: INCOMPLETE (failed chunks), not finalised", flush=True); return False
    df = pd.read_csv(part)
    df = df.drop_duplicates("time").sort_values("time").reset_index(drop=True)
    df = df[(df.time >= chunks[-1][1]) & (df.time <= chunks[0][2])]
    df["time"] = df["time"].astype("int64")
    df.to_parquet(final, index=False)
    print(f"{pair} {year}: wrote {final} rows={len(df)}", flush=True)
    return True

def worker(tasks, cutoff, mi, results):
    while True:
        with stats_lock:
            if not tasks: return
            pair, year = tasks.pop(0)
        try: results[(pair, year)] = do_year(pair, year, cutoff, mi)
        except Exception as ex:
            print(f"ERR {pair} {year}: {ex!r}", flush=True); results[(pair, year)] = False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", required=True); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--min-interval", type=float, default=0.25)
    ap.add_argument("--coins", default="BTC-USD,ETH-USD,SOL-USD")
    ap.add_argument("--years", default="2026,2025,2024,2023,2022,2021,2020,2019,2018,2017")
    a = ap.parse_args(); cutoff = epoch(a.cutoff)
    coins = a.coins.split(","); years = [int(y) for y in a.years.split(",")]
    tasks = [(c, y) for y in years for c in coins if epoch(f"{y+1}-01-01T00:00:00Z") > epoch(STARTS[c] + "T00:00:00Z")]
    results = {}
    def reporter():
        while True:
            time.sleep(60)
            with stats_lock: el = time.time() - STATS["t0"]; print(f"[progress] elapsed={el:.0f}s req={STATS['req']} rate={STATS['req']/el:.2f}/s r429={STATS['r429']} err={STATS['err']} rows={STATS['rows']}", flush=True)
    threading.Thread(target=reporter, daemon=True).start()
    ths = [threading.Thread(target=worker, args=(tasks, cutoff, a.min_interval, results)) for _ in range(a.workers)]
    [t.start() for t in ths]; [t.join() for t in ths]
    print("DONE", {f"{k[0]}-{k[1]}": v for k, v in results.items()}, STATS, flush=True)

if __name__ == "__main__": main()
