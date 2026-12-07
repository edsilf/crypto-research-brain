# WINTER-CYCLE results (BACKTEST ONLY)

PREREG sha 1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa; CODE-HASHES sha dd1b06a8fe73615c02e4434431b5b26e2e0848a17169e02f03ce7590e39646e1; Binance.US rows: measured

- SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not
- BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib round 1 for BTC/ETH/SOL, round 2, low-fee scalping BTC/ETH/SOL 1m); 2017-2021 is not known to be viewed, not verified
- The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it.
- Holm m = 13; DSR n_trials 13 (set) and 264 (gate)

| variant | label | A n | A mean pf | A cluster t | A Holm p | B n | B mean pf | B cluster t | verdict | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| WC-1d-200-PHI-HALF | SCREEN | 62 | -0.000260 | -0.256 | 1.0000 | 41 | -0.003480 | -3.279 | FAIL | insufficient sample (<100 scored trades); positive only on the maker sensitivity row (status unchanged) |
| WC-1d-200-PHI-FULL | SCREEN | 67 | -0.000456 | -0.409 | 1.0000 | 46 | -0.002029 | -0.753 | FAIL | insufficient sample (<100 scored trades); positive only on the maker sensitivity row (status unchanged) |
| WC-1d-200-STRONG-HALF | SCREEN | 503 | -0.000196 | -0.262 | 1.0000 | 577 | -0.002499 | -5.067 | FAIL | positive only on the maker sensitivity row (status unchanged) |
| WC-1d-200-PV-HALF | SCREEN | 4 | -0.005213 | -3.874 | 1.0000 | 5 | 0.002495 | 0.477 | FAIL | insufficient sample (<100 scored trades) |
| WC-1d-200-AMP-HALF | SCREEN | 24 | 0.000286 | 0.147 | 1.0000 | 20 | -0.004926 | -6.688 | FAIL | insufficient sample (<100 scored trades); not robust to cost doubling |
| WC-1d-MULTI-HALF | SCREEN | 1 | -0.002320 | not measured | 1.0000 | 0 | not measured | not measured | FAIL | insufficient sample (<100 scored trades) |
| CX-PHI-TIME-4h | SCREEN | 1289 | -0.001159 | -3.582 | 1.0000 | 1212 | -0.001555 | -5.019 | FAIL |  |
| CX-PHI-TIME-1d | SCREEN | 224 | -0.001824 | -1.465 | 1.0000 | 256 | -0.002030 | -2.035 | FAIL |  |
| CX-PHI-SWING-4h-ST | SCREEN | 36 | -0.001305 | -0.998 | 1.0000 | 33 | -0.000384 | -0.181 | FAIL | insufficient sample (<100 scored trades); positive only on the maker sensitivity row (status unchanged) |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | 247 | -0.001611 | -3.092 | 1.0000 | 255 | -0.001665 | -3.197 | FAIL |  |
| CX-PHI-SWING-4h-T | SCREEN | 518 | -0.001556 | -4.092 | 1.0000 | 494 | -0.001542 | -3.207 | FAIL |  |
| CX-PHI-CONF-4h | INFORMATION-ONLY | 72 | -0.000937 | -1.199 | 1.0000 | 65 | -0.001176 | -1.411 | FAIL | insufficient sample (<100 scored trades) |
| CX-PHI-NEST-4h | SCREEN | 71 | -0.000646 | -0.726 | 1.0000 | 55 | -0.003226 | -4.786 | FAIL | insufficient sample (<100 scored trades); positive only on the maker sensitivity row (status unchanged) |

Every verdict above: label as shown; SURVIVORSHIP tag, mixed Block A note and split-move disclosure apply to every line. No result is called confirmed.
Full per-row, per-control, per-window, per-coin, fold and baseline numbers: results.json.
