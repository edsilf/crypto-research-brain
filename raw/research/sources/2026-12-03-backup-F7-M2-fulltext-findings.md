# backup: F7 and M2 full-text findings (2026-12-03, 10:15 PM MST)
Retrieved through the browser (SSRN's Cloudflare check cleared itself; no login needed).
Files: 2026-12-03-backup-F7-ssrn7520320.pdf/.txt, 2026-12-03-backup-M2-ssrn4478184.pdf/.txt

## F7 (Shek, SSRN 7520320, 6 pages): funding-rate extremes, up vs down days
- Data (s3.1): hourly Binance perpetuals, BTC/ETH/SOL, 2021-01-01 to 2026-08-31; extended sample of 13 coins, 2025-26.
- Event (s3.2): an hour when the standardized funding rate is < -1.85 sd and the previous hour was > -0.5 sd. The threshold "was chosen through a grid search to balance event frequency and signal strength" (in-sample selection). The sensitivity section is a broken "Section ??" reference.
- **Up day definition (s3.2): "For each event, I define market direction as the sign of the BTC daily return."** It's the BTC daily return of the event day, with no lag or prior-day wording anywhere (I searched for look-ahead/ex ante/lagged/previous day/real-time and found none).
- **Knowable at entry: NO, as written.** An event at hour h falls inside a day whose sign isn't final until the daily close, and the 24h forward window overlaps the rest of that day. So the up/down split uses future information and the +3.62pp gap is contaminated by look-ahead. The headline Sharpe (3.11 at event level, 8-10 for up-day-only rules) inherits that look-ahead, plus the grid-searched threshold.
- Numbers: 274 events (143 up, 131 down); 228 unique event days; 24h fwd +1.88% up / -1.74% down; positive fraction 0.741 / 0.290; sd 3.68% / 4.74%; 24h block bootstrap.
- Test fix: define direction from the prior completed day (or BTC return from 00:00 UTC to the event hour), freeze the threshold on a pre-period, then rerun.
- Evidence class: measured, but with look-ahead in the conditioning variable.

## M2 (Johansson & Vilhelmsson, Lund Univ., SSRN 4478184, June 14, 2023, 45 pages)
- Data: high-frequency BTC/USD(-stable) prices and volume from Coinbase, Binance, Binance US, Bitfinex, Bitstamp, Gemini and Huobi; main window 2019-03-30 to 2022-11-14.
- Main result: FOMC and CPI announcements massively raise BTC realized volatility and volume, but only since early 2021, as inflation rose. CPI days show no abnormal returns; FOMC days do.
- **4h reversal method (s2.2.1, Table 1, Fig 7):** take the initial 5-minute return after the FOMC release (footnote 11: similar for 2-10 min windows). Measure the fraction of events where the price has reverted and switched sign at t+1h..t+4h. For magnitude, multiply the path by -1 when the initial 5-min move is negative, then average cumulative returns (Fig 7).
- **Magnitudes:** initial 5-min move "around 0.8%, on average" (sign-aligned). Reversal fractions, N=30 FOMC meetings: All 0.57 / 0.63 / 0.60 / 0.63 at 1h / 2h / 3h / 4h. By year at 4h: 2019 0.67 (N=6), 2020 0.78 (N=9), 2021 0.50 (N=8), 2022 0.57 (N=7). The paper notes "around 60%" overall; 2021 looks like a martingale.
- **No significance test is reported for the reversal**, just fractions and a figure. With N=30, 0.63 (about 19/30) is not distinguishable from 0.5 by a simple binomial test (my reading, not the paper's). The size of the reversal in % is shown only graphically (Fig 7); no table value is given, so I don't quote one.
- Evidence class: measured but small-sample and descriptive; ends Nov 2022.
- Test fix: extend to 2023-2026 FOMC meetings (about 25 more) on Coinbase/Kraken 1-min data, with fixed rules (fade the 5-min move, exit at 4h), costs of 0.70%, and a binomial or permutation test.
