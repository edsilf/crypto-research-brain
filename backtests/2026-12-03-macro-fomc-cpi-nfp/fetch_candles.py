#!/usr/bin/env python3
"""Fetch Coinbase Exchange 1-minute candles (BTC-USD, ETH-USD) ONLY for the windows the test needs (no Binance).
Endpoint: GET https://api.exchange.coinbase.com/products/{product}/candles?granularity=60&start=..&end=..   (300 bars/call; rows [time,low,high,open,close,volume], time = bar open, UTC epoch s)
Windows: for every event in data/events.csv with event time <= 2026-12-03 23:59 UTC: [t0-2h, t0+4h30m); plus up to 4 control windows at the SAME weekday and SAME Eastern clock time
         on the nearest non-event weeks (k = +1,-1,+2,-2,... +/-8 weeks; a control date is skipped if it carries any FOMC/CPI/NFP release).
Output: data/candles_<product>_1m.csv (merged, de-duplicated), data/windows.csv (window id, kind, event, event_utc, control_for), data/fetched.txt (resume log).
Usage: python3 fetch_candles.py     (resumable; ~10-20 min cold)
"""
import os, csv, sys, time, threading, datetime as dt, requests
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
ET = ZoneInfo("America/New_York"); UTC = dt.timezone.utc
DATA_END = dt.datetime(2026, 12, 4, tzinfo=UTC)
PRE, POST = dt.timedelta(hours=2), dt.timedelta(hours=4, minutes=30)

def et_to_utc(date, hhmm):
    h, m = map(int, hhmm.split(":"))
    return dt.datetime(date.year, date.month, date.day, h, m, tzinfo=ET).astimezone(UTC)

def read_events():
    out = []
    for r in csv.DictReader(open(os.path.join(D, "events.csv"))):
        d = dt.date.fromisoformat(r["date"]); out.append(dict(event=r["event"], date=d, time_et=r["time_et"], t0=et_to_utc(d, r["time_et"])))
    return out

def build_windows(n_controls=4):
    ev = read_events(); ev_dates = {e["date"] for e in ev}
    wins = []
    for e in ev:
        if e["t0"] + POST > DATA_END or e["date"] < dt.date(2020, 1, 1): continue
        wins.append(dict(kind="event", event=e["event"], date=e["date"], t0=e["t0"], ref=e["date"].isoformat()))
        got = 0
        for k in range(1, 9):
            for sgn in (1, -1):
                cd = e["date"] + dt.timedelta(days=7 * k * sgn)
                if cd in ev_dates or cd < dt.date(2020, 1, 1): continue
                t0 = et_to_utc(cd, e["time_et"])
                if t0 + POST > DATA_END: continue
                if got < n_controls:
                    wins.append(dict(kind="control", event=e["event"], date=cd, t0=t0, ref=e["date"].isoformat())); got += 1
    return wins

_lock = threading.Lock(); _last = [0.0]
def get(url, params):
    for a in range(8):
        with _lock:
            w = 0.11 - (time.time() - _last[0])
            if w > 0: time.sleep(w)
            _last[0] = time.time()
        try:
            r = requests.get(url, params=params, timeout=30)
            if r.status_code == 200: return r.json()
            if r.status_code == 429: time.sleep(2 + a)
        except requests.RequestException: time.sleep(1 + a)
    raise RuntimeError(f"failed {url} {params}")

def fetch_window(product, start, end):
    rows = {}; t = start
    while t < end:
        e = min(t + dt.timedelta(minutes=300), end)
        j = get(f"https://api.exchange.coinbase.com/products/{product}/candles",
                dict(granularity=60, start=t.strftime("%Y-%m-%dT%H:%M:%SZ"), end=(e - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ")))
        for ts, lo, hi, op, cl, vol in j: rows[ts] = (ts, op, hi, lo, cl, vol)
        t = e
    return rows

def fetch_hourly():
    """Coinbase hourly candles 2020-01-01 -> 2026-12-04 (buy-and-hold baseline): data/coinbase_<product>_1h.csv"""
    for product in ("BTC-USD", "ETH-USD"):
        out = os.path.join(D, f"coinbase_{product}_1h.csv")
        if os.path.exists(out): continue
        rows = {}; t = dt.datetime(2020, 1, 1, tzinfo=UTC)
        while t < DATA_END:
            e = min(t + dt.timedelta(hours=300), DATA_END)
            j = get(f"https://api.exchange.coinbase.com/products/{product}/candles",
                    dict(granularity=3600, start=t.strftime("%Y-%m-%dT%H:%M:%SZ"), end=(e - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ")))
            for ts, lo, hi, op, cl, vol in j: rows[ts] = (ts, op, hi, lo, cl, vol)
            t = e
        with open(out, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["ts", "open", "high", "low", "close", "volume"])
            for ts in sorted(rows): w.writerow(rows[ts])
        print(product, "hourly", len(rows))

def main():
    os.makedirs(D, exist_ok=True)
    fetch_hourly()
    wins = build_windows()
    with open(os.path.join(D, "windows.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["wid", "kind", "event", "date", "t0_utc", "ref_event_date"])
        for i, x in enumerate(wins): w.writerow([i, x["kind"], x["event"], x["date"], x["t0"].strftime("%Y-%m-%dT%H:%M:%SZ"), x["ref"]])
    print(len(wins), "windows", sum(x["kind"] == "event" for x in wins), "events")
    done_path = os.path.join(D, "fetched.txt")
    done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
    for product in ("BTC-USD", "ETH-USD"):
        out = os.path.join(D, f"candles_{product}_1m.csv")
        have = {}
        if os.path.exists(out):
            for r in csv.reader(open(out)):
                if r[0] != "ts": have[int(r[0])] = tuple(r)
        todo = [(i, x) for i, x in enumerate(wins) if f"{product}:{i}" not in done]
        print(product, "todo", len(todo)); lk = threading.Lock(); cnt = [0]
        def job(a):
            i, x = a
            rows = fetch_window(product, x["t0"] - PRE, x["t0"] + POST)
            with lk:
                for ts, v in rows.items(): have[ts] = v
                done.add(f"{product}:{i}"); cnt[0] += 1
                if cnt[0] % 100 == 0:
                    print(product, cnt[0], "/", len(todo), flush=True)
                    open(done_path, "w").write("\n".join(sorted(done)))
        with ThreadPoolExecutor(3) as ex: list(ex.map(job, todo))
        with open(out, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["ts", "open", "high", "low", "close", "volume"])
            for ts in sorted(have): w.writerow(have[ts])
        open(done_path, "w").write("\n".join(sorted(done)))
        print(product, len(have), "bars")

if __name__ == "__main__":
    main()
