# Fee-page verification (2026-12-03 22:58 MST)
Official public pages fetched with curl (UA: crypto-backtester-research/1.0). HTML snapshots and .meta.txt sit beside this note. Verdicts do not depend on these fees while the 70 bps CEX floor binds; this is a citation record only.

| Venue | Page | HTTP | Snapshot sha256 (html) | What was confirmed |
|---|---|---|---|---|
| Binance.US Advanced (Spot), non-Tier-0 pairs (BTC/ETH) | https://www.binance.us/fees | 200 | 94a7884db8c4fe7c2da27e1ed51eeea10f438dc32268fece26f73d42e4ca1bff | "0% maker and 0.02% taker on all other pairs" (Tier 0 = BNB/USD only at 0%/0.01%). Taker-taker fee leg 0.04% RT. Matches the cost model. |
| Kraken Pro Tier 1 ($0+ spot) | https://www.kraken.com/pro/fees | 200 | ad117b429d9f0e054da1b6f95c6039b416e274c542dae1fcfb55fc1dff394c6b | "Spot fees, Tier 1": 0.40% maker, 0.80% taker. Taker-taker 1.60% RT. Matches the cost model. |
| Coinbase Advanced Intro (public US table) | https://www.coinbase.com/advanced-vip | 200 | c9fb1a5857125e7646a84554fa81e337217ef9a85bd7c5e66aad448e8d95f7f2 | Intro row, ≥ $0 volume: Spot Maker 0.5000%, Spot Taker 0.9000%. Taker-taker 1.80% RT. Also confirmed from the earlier live-tier snapshot `2026-12-03-2222MST-coinbase_fees.txt` (sha256 10362695eb5dcc2b56d7c2848179457240c429c4267ca663490f13e8ec363b91): Intro, maker 0.50%, taker 0.90%, no promotion, 30-day volume 0. The "unverified" label is dropped. |

Buy/Convert (Binance.US simple screen) remains not measured. Event-minute and a finished hourly spread profile remain not measured (see spread-logger status in the Amendment 4 results notes). Nothing here loosens the 70 bps floor or the 2x hurdle.
