# DATA-QUALITY (Coinbase Exchange 1m candles; measured by code/finalize_data.py; nothing filled)

Generated 2026-12-04 20:58 . Frozen cutoff 2026-12-04T23:00:00Z. Coinbase SPOT is a proxy for Hyperliquid PERPS. Gaps = minutes with no candle (Coinbase emits no candle without trades); flat bar = open=high=low=close; none were filled or removed.

Coin-years expected 26, present 26, missing: none

## Coin start (first bar) and totals
- BTC-USD: first bar 2017-01-01 00:00 UTC, rows 5219940, requests 17401
- ETH-USD: first bar 2017-01-01 00:00 UTC, rows 5219940, requests 17401
- SOL-USD: first bar 2021-06-17 16:08 UTC, rows 2874652, requests 9587

## Per coin-year

| coin | year | rows | expected min | missing min | gap runs | longest gap (min) | runs >=60m | runs >=1d | flat bars | zero-vol | OHLC-inconsistent | first bar | last bar | requests | failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC-USD | 2017 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 63782 | 10800 | 0 | 2017-01-01 00:00 | 2017-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2018 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 12257 | 1741 | 0 | 2018-01-01 00:00 | 2018-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2019 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 6957 | 615 | 0 | 2019-01-01 00:00 | 2019-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2020 | 527040 | 527040 | 0 | 0 | 0 | 0 | 0 | 2217 | 648 | 0 | 2020-01-01 00:00 | 2020-12-31 23:59 | 1757 | 0 |
| BTC-USD | 2021 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 98 | 96 | 0 | 2021-01-01 00:00 | 2021-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2022 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 51 | 51 | 0 | 2022-01-01 00:00 | 2022-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2023 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 349 | 345 | 0 | 2023-01-01 00:00 | 2023-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2024 | 527040 | 527040 | 0 | 0 | 0 | 0 | 0 | 168 | 167 | 0 | 2024-01-01 00:00 | 2024-12-31 23:59 | 1757 | 0 |
| BTC-USD | 2025 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 372 | 367 | 0 | 2025-01-01 00:00 | 2025-12-31 23:59 | 1752 | 0 |
| BTC-USD | 2026 | 486660 | 486660 | 0 | 0 | 0 | 0 | 0 | 741 | 465 | 0 | 2026-01-01 00:00 | 2026-12-04 22:59 | 1623 | 0 |
| ETH-USD | 2017 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 111345 | 40122 | 0 | 2017-01-01 00:00 | 2017-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2018 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 36821 | 3338 | 0 | 2018-01-01 00:00 | 2018-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2019 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 65679 | 11961 | 0 | 2019-01-01 00:00 | 2019-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2020 | 527040 | 527040 | 0 | 0 | 0 | 0 | 0 | 11637 | 2484 | 0 | 2020-01-01 00:00 | 2020-12-31 23:59 | 1757 | 0 |
| ETH-USD | 2021 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 86 | 84 | 0 | 2021-01-01 00:00 | 2021-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2022 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 46 | 46 | 0 | 2022-01-01 00:00 | 2022-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2023 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 395 | 342 | 0 | 2023-01-01 00:00 | 2023-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2024 | 527040 | 527040 | 0 | 0 | 0 | 0 | 0 | 168 | 166 | 0 | 2024-01-01 00:00 | 2024-12-31 23:59 | 1757 | 0 |
| ETH-USD | 2025 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 410 | 403 | 0 | 2025-01-01 00:00 | 2025-12-31 23:59 | 1752 | 0 |
| ETH-USD | 2026 | 486660 | 486660 | 0 | 0 | 0 | 0 | 0 | 3191 | 472 | 0 | 2026-01-01 00:00 | 2026-12-04 22:59 | 1623 | 0 |
| SOL-USD | 2021 | 284152 | 285120 | 968 | 1 | 968 | 1 | 0 | 5067 | 3519 | 0 | 2021-06-17 16:08 | 2021-12-31 23:59 | 951 | 0 |
| SOL-USD | 2022 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 2729 | 184 | 0 | 2022-01-01 00:00 | 2022-12-31 23:59 | 1752 | 0 |
| SOL-USD | 2023 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 20817 | 3779 | 0 | 2023-01-01 00:00 | 2023-12-31 23:59 | 1752 | 0 |
| SOL-USD | 2024 | 527040 | 527040 | 0 | 0 | 0 | 0 | 0 | 306 | 250 | 0 | 2024-01-01 00:00 | 2024-12-31 23:59 | 1757 | 0 |
| SOL-USD | 2025 | 525600 | 525600 | 0 | 0 | 0 | 0 | 0 | 383 | 374 | 0 | 2025-01-01 00:00 | 2025-12-31 23:59 | 1752 | 0 |
| SOL-USD | 2026 | 486660 | 486660 | 0 | 0 | 0 | 0 | 0 | 15735 | 482 | 0 | 2026-01-01 00:00 | 2026-12-04 22:59 | 1623 | 0 |

## Kraken public 1m OHLC spot-check (Kraken serves only the latest ~720 one-minute bars; compared on overlapping minutes with Coinbase 2026)
- BTC-USD: {"kraken_file": "kraken-OHLC-1m-XBTUSD-20261204T232811Z.json", "overlap_bars": 692, "median_abs_close_diff_bps": 3.4366827226361973, "p95_abs_close_diff_bps": 8.01167207778508, "max_abs_close_diff_bps": 26.074180880755193, "mean_signed_close_diff_bps": 3.37519846885986, "corr_1m_log_returns": 0.9900045996772161, "kraken_bars_in_snapshot": 720, "kraken_first": "2026-12-04 11:28", "kraken_last": "2026-12-04 23:27"}
- ETH-USD: {"kraken_file": "kraken-OHLC-1m-ETHUSD-20261204T232813Z.json", "overlap_bars": 692, "median_abs_close_diff_bps": 1.7372170615370663, "p95_abs_close_diff_bps": 6.796149593796254, "max_abs_close_diff_bps": 33.40055457524471, "mean_signed_close_diff_bps": 1.3468814356771006, "corr_1m_log_returns": 0.9853262666099276, "kraken_bars_in_snapshot": 720, "kraken_first": "2026-12-04 11:28", "kraken_last": "2026-12-04 23:27"}
- SOL-USD: {"kraken_file": "kraken-OHLC-1m-SOLUSD-20261204T232815Z.json", "overlap_bars": 692, "median_abs_close_diff_bps": 1.616557732382895, "p95_abs_close_diff_bps": 8.254639998180158, "max_abs_close_diff_bps": 412.07301644677455, "mean_signed_close_diff_bps": 3.50702880066604, "corr_1m_log_returns": 0.8400048420839693, "kraken_bars_in_snapshot": 720, "kraken_first": "2026-12-04 11:28", "kraken_last": "2026-12-04 23:27"}
