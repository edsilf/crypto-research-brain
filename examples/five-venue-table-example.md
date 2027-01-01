# Five-venue comparison table: example

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.

Small example of the required five-venue comparison table, showing the header and top rows of one
Block A screen (2017-2023 data only). Strategies are ranked by what $1,000 becomes after Kraken Pro fees.

| rank | strategy | before fees | Kraken Pro | Binance.US (spot-only) | Coinbase Advanced | Coinbase One Preferred | Kraken+ | worst drop | stop loss |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | QI-079 | $3,427,233.43 | $1,566,695.15 | $3,254,788.54 | $1,423,548.28 | $1,766,143.00 | $2,299,091.36 | -72.41% | reference row (sealed Batch 122) |
| 2 | QI-050 | $1,466,906.57 | $801,806.90 | $1,409,355.68 | $744,550.90 | $879,589.21 | $1,078,246.29 | -52.59% | reference row (sealed Batch 122) |
| 3 | QI-015 | $1,187,385.96 | $562,586.29 | $1,129,892.71 | $513,422.31 | $630,725.85 | $811,181.00 | -39.66% | reference row (sealed Batch 122) |
| 4 | QJ-480 | $437,351.16 | $333,060.21 | $429,264.98 | $322,154.03 | $347,215.66 | $380,520.63 | -57.04% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |
| 5 | QJ-485 | $417,004.42 | $315,855.45 | $408,308.70 | $305,360.41 | $329,488.67 | $361,613.75 | -65.37% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |
| 6 | QJ-477 | $401,036.66 | $301,070.34 | $393,612.24 | $290,643.14 | $314,631.59 | $346,604.68 | -49.78% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |
| 7 | ETH buy-and-hold | $279,542.89 | $277,281.39 | $279,389.23 | $277,006.63 | $277,625.62 | $278,385.93 | -94.01% | none (buy and hold) |
| 8 | QJ-353 | $340,221.82 | $243,002.91 | $331,326.68 | $233,251.02 | $255,767.34 | $286,255.78 | -48.79% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |
| 9 | QJ-491 | $329,312.76 | $242,085.58 | $322,689.61 | $233,155.46 | $253,733.37 | $281,423.61 | -44.23% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |
| 10 | QJ-486 | $309,750.42 | $237,776.24 | $304,444.55 | $230,181.11 | $247,621.07 | $270,727.95 | -54.80% | Hard initial stop at the actual fill minus 2.50 x ATR(14)[t], strictly below the actual fill. |

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
