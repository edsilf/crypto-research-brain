# CR-9 minute coverage (generated; do not hand-edit)

Updated 2026-12-06 18:50:01 MST by ops/cr9/coverage_watch.py (cron, every 2 min). UTC days; day qualifies for a pair at >=1368/1440 minutes with >=1 row.
Sources: raw/quotes/binanceus/<UTC>.csv.gz (L1) and raw/quotes/binanceus/depth10/<UTC>.csv.gz. Window day 1 = 2026-12-05, day 30 = 2027-01-03.

| UTC day | series | BTC min | ETH min | SOL min | worst % | gaps (all 3 pairs) | longest gap min | qualifies |
|---|---|---|---|---|---|---|---|---|
| 2026-12-05 | L1 | 456 | 456 | 456 | 31.67 | 46 | 892 | no |
| 2026-12-05 | depth10 | 445 | 444 | 445 | 30.83 | 53 | 892 | no |
| 2026-12-06 | L1 | 1173 | 1176 | 1177 | 81.46 | 132 | 6 | no |
| 2026-12-06 | depth10 | 1163 | 1161 | 1160 | 80.56 | 140 | 6 | no |
| 2026-12-07 | L1 | 111 | 111 | 111 | 7.71 | 0 | 0 | (day in progress, max reachable 100.00%) |
| 2026-12-07 | depth10 | 110 | 109 | 109 | 7.57 | 1 | 1 | (day in progress, max reachable 99.93%) |

Qualifying days so far: L1 0, depth10 0.

## Hours since last write

Generated with the coverage watch (every 2 min). A continuous collector (pulse_L1, pulse_depth10, spread_logger, depth_logger) should stay well under 1 hour; daily pulls (item1, whales) are expected to sit at several hours after their slot.

| collector | hours since last write | last write (MST) | note |
|---|---|---|---|
| pulse_L1 | 0.00h (0 min) | 2026-12-06 18:50:00 | CR-9 L1, Binance.US |
| pulse_depth10 | 0.00h (0 min) | 2026-12-06 18:50:00 | CR-9 depth10, Binance.US |
| spread_logger | 0.08h (5 min) | 2026-12-06 18:45:27 | 5-min REST, Coinbase+Kraken |
| depth_logger | 0.05h (3 min) | 2026-12-06 18:47:00 | 5-min REST, Coinbase+Kraken |
| item1_defillama | 3.79h | 2026-12-06 15:02:54 | daily, 08:15 MST |
| whale_snapshot | 10.51h | 2026-12-06 08:19:31 | daily, 08:00 MST check-in |
| live_macro | 43.57h | 2026-12-04 23:15:57 | event rows; loop may be up with no new event |

Hours since last write (2026-12-06 18:50:01 MST): pulse_L1 0.00h (0 min), pulse_depth10 0.00h (0 min), spread_logger 0.08h (5 min), depth_logger 0.05h (3 min), item1_defillama 3.79h, whale_snapshot 10.51h, live_macro 43.57h.
