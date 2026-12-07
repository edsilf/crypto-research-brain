#!/usr/bin/env python3
"""Non-price and non-Coinbase public data for batch 07 (no Binance). Saves raw JSON under data/."""
import json, time, requests, os
def get(url, out, **kw):
    for a in range(6):
        r = requests.get(url, timeout=60, **kw)
        if r.status_code == 200:
            open(out, "w").write(r.text); print(out, len(r.text), flush=True); return r.json()
        time.sleep(2 + 2 * a)
    raise RuntimeError(f"{url} -> {r.status_code}")
get("https://stablecoins.llama.fi/stablecoincharts/all", "data/llama_stable_all.json")
get("https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=1", "data/llama_stable_usdt.json")
get("https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=2", "data/llama_stable_usdc.json")
get("https://api.llama.fi/overview/dexs/solana?excludeTotalDataChartBreakdown=true", "data/llama_dex_solana.json")
get("https://api.llama.fi/overview/dexs/ethereum?excludeTotalDataChartBreakdown=true", "data/llama_dex_ethereum.json")
get("https://api.alternative.me/fng/?limit=0&format=json", "data/fng.json")
get("https://mempool.space/api/v1/mining/hashrate/all", "data/mempool_hashrate_all.json")
# OKX BTC-USDT daily (UTC bars), paginate backwards with `after`
rows = {}; after = None
while True:
    p = dict(instId="BTC-USDT", bar="1Dutc", limit=100)
    if after: p["after"] = after
    for a in range(6):
        r = requests.get("https://www.okx.com/api/v5/market/history-candles", params=p, timeout=30)
        if r.status_code == 200 and r.json().get("code") == "0": break
        time.sleep(2 + a)
    d = r.json()["data"]
    if not d: break
    for x in d: rows[int(x[0])] = x
    after = min(int(x[0]) for x in d); time.sleep(0.25)
json.dump([rows[k] for k in sorted(rows)], open("data/okx_BTC-USDT_1Dutc.json", "w")); print("okx", len(rows), flush=True)
