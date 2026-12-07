"""Fetch Kraken public trades (spot) day by day, resumable.
Endpoint: GET https://api.kraken.com/0/public/Trades?pair=<PAIR>&since=<ns>&count=1000
Fields per trade: price, volume, time(sec float), side b/s (TAKER/aggressor side), type m/l, misc, trade_id.
Saves data/<PAIR>_<YYYY-MM-DD>.csv.gz (UTC days). Not Binance.
"""
import requests, time, sys, os, gzip, datetime as dt
import pandas as pd
PAIR_API = {"XBTUSD": "XXBTZUSD", "ETHUSD": "XETHZUSD"}
def fetch_day(pair, day):
    out = f"data/{pair}_{day}.csv.gz"
    if os.path.exists(out): return
    d0 = dt.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
    t0 = d0.timestamp(); t1 = t0 + 86400
    since = str(int(t0 * 1e9)); rows = []
    while True:
        for attempt in range(8):
            try:
                r = requests.get("https://api.kraken.com/0/public/Trades",
                                 params={"pair": pair, "since": since, "count": 1000}, timeout=30).json()
                if r["error"]:
                    time.sleep(2 + attempt * 2); continue
                break
            except Exception as e:
                time.sleep(2 + attempt)
        else:
            raise RuntimeError("fetch failed")
        tr = r["result"][PAIR_API[pair]]
        if not tr: break
        done = False
        for x in tr:
            if x[2] >= t1: done = True; break
            if x[2] >= t0: rows.append((x[2], float(x[0]), float(x[1]), x[3], x[4], x[6]))
        if done or r["result"]["last"] == since: break
        since = r["result"]["last"]
        time.sleep(0.9)
    df = pd.DataFrame(rows, columns=["t", "price", "vol", "side", "otype", "id"]).drop_duplicates("id")
    df.to_csv(out, index=False, compression="gzip")
    print(pair, day, len(df), flush=True)
if __name__ == "__main__":
    pair = sys.argv[1]; start = sys.argv[2]; end = sys.argv[3]  # inclusive days
    d = dt.date.fromisoformat(start)
    while d <= dt.date.fromisoformat(end):
        fetch_day(pair, d.isoformat()); d += dt.timedelta(days=1)
