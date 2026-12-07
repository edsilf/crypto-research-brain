#!/usr/bin/env python3
"""Signal 1 thresholds (one-time, pre-start). Uses only DefiLlama CEX balance history (no returns, no outcomes).
Aggregate daily change in BTC (resp. ETH) balance over the frozen CEX set for the 366 UTC-day deltas ending at the 2026-12-05 00:00Z point;
P10/P90 of that distribution become the frozen thresholds. ETH set = those frozen CEXs with a continuous ETH series over the whole window."""
import json, time, urllib.request, os
UA = 'crypto-researcher-forward-paper/1.0 (read-only research)'
SET = ['okx', 'Bybit', 'bitfinex', 'robinhood', 'bitget', 'Gate', 'gemini', 'mexc', 'htx', 'bitstamp']
END = 1796428800  # 2026-12-05 00:00:00Z
hist = {}
for s in SET:
    j = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.llama.fi/protocol/' + s, headers={'User-Agent': UA}), timeout=90).read())
    hist[s] = {p['date']: p['tokens'] for p in j['tokens'] if p['date'] % 86400 == 0}
    time.sleep(1)
days = [END - 86400 * i for i in range(366)]
out = {'window_end_utc': '2026-12-05 00:00:00', 'n_deltas': 366}
for coin in ('BTC', 'ETH'):
    ok = [s for s in SET if all(hist[s].get(d, {}).get(coin) is not None and hist[s].get(d - 86400, {}).get(coin) is not None for d in days)]
    ser = sorted(sum(hist[s][d][coin] - hist[s][d - 86400][coin] for s in ok) for d in days)
    q = lambda p: ser[int(p * (len(ser) - 1))]
    out[coin] = {'cex_set_required': ok, 'p10': q(0.1), 'p90': q(0.9), 'median': q(0.5), 'min': ser[0], 'max': ser[-1]}
    print(coin, out[coin])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frozen', 'signal1_thresholds_20261204.json'), 'w'), indent=1)
