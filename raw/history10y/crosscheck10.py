"""Coinbase (history10y) vs Kraken close cross-check. Kraken sources: official OHLCVT archive already extracted in
raw/history/kraken (daily 24 coins; hourly BTC/ETH/SOL) + Kraken public OHLC API (last ~720 candles, all 27 coins, 1h and 1d).
Compares CLOSE on identical bar open timestamps (UTC), 2017-01-01 onward, excluding Coinbase placeholder bars. Writes crosscheck.csv/.json."""
import json, time
from pathlib import Path
from datetime import datetime, timezone
import numpy as np, pandas as pd, requests
HERE = Path(__file__).resolve().parent; KA = Path("<brain-root>/raw/history/kraken")
import sys; sys.path.insert(0, "<brain-root>/backtests/lookback-2026"); from fetch_data import UNIVERSE
KP = {s: f"{s}USD" for s in UNIVERSE}; KP["BTC"] = "XBTUSD"; KP["DOGE"] = "XDGUSD"
W0 = int(datetime(2017, 1, 1, tzinfo=timezone.utc).timestamp())
S = requests.Session(); S.headers["User-Agent"] = "owner-personal-research-lookback/1.0 (public OHLC, read-only)"
def api(pair, interval):
    assert "binance" not in pair.lower()
    for a in range(4):
        try:
            r = S.get("https://api.kraken.com/0/public/OHLC", params=dict(pair=pair, interval=interval), timeout=30); time.sleep(1.1)
            j = r.json()
            if j.get("error"): return None, ";".join(j["error"])
            k = [x for x in j["result"] if x != "last"][0]
            return pd.DataFrame([(int(x[0]), float(x[4])) for x in j["result"][k]], columns=["ts", "kc"]), None
        except Exception as e: err = str(e); time.sleep(2)
    return None, err
def arch(pair, tf):
    p = KA / tf / f"{pair}.parquet"
    if not p.exists(): return None
    d = pd.read_parquet(p); return pd.DataFrame(dict(ts=d.timestamp.astype("int64"), kc=d.close.astype(float)))
def compare(cb, kr, gran):
    last_closed = (int(time.time()) // gran) * gran - gran
    kr = kr[kr.ts <= last_closed]          # Kraken API's last candle is still forming
    m = cb[~cb.placeholder].merge(kr, on="ts"); m = m[m.ts >= W0]
    if not len(m): return None
    bps = (m.c - m.kc).abs() / m.kc * 1e4
    k = int(bps.idxmax())
    return dict(n=len(m), from_utc=datetime.fromtimestamp(int(m.ts.min()), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                to_utc=datetime.fromtimestamp(int(m.ts.max()), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                median_bps=round(float(bps.median()), 2), p95_bps=round(float(bps.quantile(.95)), 2), p99_bps=round(float(bps.quantile(.99)), 2),
                max_bps=round(float(bps.max()), 1), max_at_utc=datetime.fromtimestamp(int(m.ts[k]), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                share_gt_100bps=round(float((bps > 100).mean()), 5), share_gt_500bps=round(float((bps > 500).mean()), 5))
rows = []
for s in UNIVERSE:
    for tf, gran, iv in (("1d", 86400, 1440), ("1h", 3600, 60)):
        cb = pd.read_parquet(HERE / tf / f"{s}.parquet")
        a = arch(KP[s], tf)
        if a is not None:
            r = compare(cb, a, gran); rows.append(dict(coin=s, tf=tf, kraken_source="official OHLCVT archive (raw/history/kraken)", kraken_pair=KP[s], **(r or dict(n=0))))
        d, e = api(KP[s], iv)
        r = compare(cb, d, gran) if d is not None else None
        rows.append(dict(coin=s, tf=tf, kraken_source="Kraken public OHLC API (~720 candles)", kraken_pair=KP[s], **(r or dict(n=0)), error=e))
    print(s, flush=True)
df = pd.DataFrame(rows); df.to_csv(HERE / "crosscheck.csv", index=False)
(HERE / "crosscheck.json").write_text(json.dumps(dict(run_at=datetime.now().astimezone().isoformat(timespec="seconds"), rows=rows), indent=1, default=str))
print("crosscheck done")
