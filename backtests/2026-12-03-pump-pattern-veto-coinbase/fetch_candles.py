"""Fetch Coinbase Exchange 1-min candles (public, no auth) for the locked universe and window. Resumable (data/<pair>.csv.gz). usage: python fetch_candles.py [START=2026-11-19] [END=2026-12-02]"""
import requests, time, json, sys, os, pandas as pd, datetime as dt, gzip
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data"); os.makedirs(D, exist_ok=True)
START = sys.argv[1] if len(sys.argv) > 1 else "2026-11-19"; END = sys.argv[2] if len(sys.argv) > 2 else "2026-12-02"
B = "https://api.exchange.coinbase.com"
def get(u, p=None):
    for i in range(6):
        time.sleep(0.13)
        try:
            r = requests.get(B + u, params=p, timeout=30)
            if r.status_code == 200: return r.json()
            if r.status_code == 429: time.sleep(2 + i * 2); continue
            if r.status_code == 404: return None
        except Exception: time.sleep(2)
    return None
uf = os.path.join(D, "universe.json")
if os.path.exists(uf): U = json.load(open(uf))
else:
    prods = [p for p in get("/products") if p["quote_currency"] == "USD" and p["status"] == "online" and not p.get("trading_disabled")]
    vol = []
    for p in prods:
        s = get(f"/products/{p['id']}/stats")
        if s and "volume" in s and "last" in s: vol.append((float(s["volume"]) * float(s["last"]), p["id"]))
    vol.sort(reverse=True); ranked = [(i + 1, v, pid) for i, (v, pid) in enumerate(vol)]
    U = dict(pulled_at=dt.datetime.now().astimezone().isoformat(), ranked_usd_volume_24h=ranked, universe=[pid for r, v, pid in ranked if 21 <= r <= 180 and v > 0])
    json.dump(U, open(uf, "w"))
print("universe", len(U["universe"]), flush=True)
s0 = dt.datetime.fromisoformat(START).replace(tzinfo=dt.timezone.utc); e0 = dt.datetime.fromisoformat(END).replace(tzinfo=dt.timezone.utc) + dt.timedelta(days=1)
for n, pid in enumerate(U["universe"]):
    fn = os.path.join(D, pid + ".csv.gz")
    if os.path.exists(fn): continue
    rows = []; t = s0
    while t < e0:
        t2 = min(t + dt.timedelta(minutes=300), e0)
        c = get(f"/products/{pid}/candles", dict(granularity=60, start=t.isoformat(), end=(t2 - dt.timedelta(seconds=1)).isoformat()))
        if c: rows += c
        t = t2
    df = pd.DataFrame(rows, columns=["t", "low", "high", "open", "close", "volume"]).drop_duplicates("t").sort_values("t")
    df.to_csv(fn, index=False, compression="gzip"); print(n, pid, len(df), flush=True)
