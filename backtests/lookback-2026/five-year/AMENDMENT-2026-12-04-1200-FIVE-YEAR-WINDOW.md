# Amendment 2: five-year window (2022-01-01 to latest complete day, cap 2027-01-01). Hindsight lookback, NOT a gate pass.
Written 2026-12-04 11:57 MST (America/Denver), BEFORE any five-year data fetch or simulation. chmod 444; sha256 in backtests/PREREG-LOG.md.
Authority: The Owner, RULES.md "Backtesting rule update (the Owner, 2026-12-04 11:53)" and parameters.md "Backtest lookback window" change log (t115u); queued steering relayed by Lead Brain (agent-relayed).
Builds on: PLAN-2026-12-04-1140-lookback.md (sha 3022c7f2b916…4c9), AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md (sha 4aecc922…173), fee-aware/PLAN-2026-12-04-1205-fee-aware.md (sha 1ae3c6fcffa7…bff7). Those files and the existing 2025-12-01 results are not edited and are kept.
PAPER / BACKTEST ONLY. No Firecrawl, no Binance, no Deribit (options stay NOT MEASURED).

## Disclosure (read first)
S1 (trend_momentum v1), S2 (J1K1 + 2xATR stop overlay) and the six fee-aware variants were CHOSEN after seeing the 2025-12-01 to 2026-12-03 results. That period falls inside the new 30% holdout block (the 70/30 split of 2022-01-01..2026-12-03 lands in about mid-2025).
So the new holdout (block B) is CONTAMINATED by the selection; it is reported mechanically but is not clean evidence. The 2022-01-01 to mid-2025 in-sample block (block A) is the less-contaminated evidence: none of these strategies was inspected on it before this amendment. It is still not clean (rule choices came from existing registered work and general knowledge, and the universe is a 2026 snapshot).
Nothing is retuned: every setting is the frozen one from the plans above.

## Window and blocks
- Run window: 2022-01-01 00:00 MST to the latest complete America/Denver day; hard cap 2027-01-01 00:00 MST; interim until the cap (final run after Jan 1, 2027).
- 70/30: block A = first 70% of elapsed time of [2022-01-01, end); block B = last 30%. Reported as slices of the continuous book and as fresh $1,000 runs; block boundaries are stated in results (they move as the window extends).
- Continuous book: $1,000 at 2022-01-01. Per-year table: calendar years 2022, 2023, 2024, 2025, 2026 (2026 through the latest day), each as a FRESH $1,000 book starting Jan 1 of that year (primary) and as a slice of the continuous book (by entry date). A 2026-only slice (fresh $1,000 at 2026-01-01) is also reported. Dec 2025 is no longer its own line; it is inside 2025.

## Frozen strategy set (n_trials = 8; Holm across all 8)
S1 combined (registered trend_momentum v1 long+short); S2 J1K1 long with the lookback 2xATR14 stop; fee-aware V1 S1 short-only; V2 S1 min-move 3x; V3 S1 wide/slow (target 6 ATR, hold 96 h); V4 S1 fee cap 0.1% equity; V5 S2 biweekly (anchor 2025-12-07 UTC, absolute); V6 V1+V2. Definitions exactly as in the fee-aware plan; code path unchanged (lookback.py options). Long-only and short-only splits of S1 combined are reporting splits of the combined book's trades, not extra variants.
Holm family: the 8 block-B p-values (pf row) = the gate family (contaminated block). A second Holm over the 8 block-A p-values is reported as the less-contaminated check. A third over full-window p-values is context only.
Gate check (mechanical, per block, pf row, fresh $1,000): n>=100 AND t>3 AND net>0 AND Holm p<0.05 AND pf2x net>0. One-sided Student-t p, H0 mean<=0, per-trade net return on equity at entry.

## Universe and data
- Universe stays the frozen 27 coins (23-coin archive minus MATIC, plus BONK, WIF, TRUMP, PEPE). MATIC is not added (it would change the frozen set). SURVIVORSHIP: the universe is a 2026 snapshot of listed coins, so 2022-2025 results carry survivorship bias (coins that were delisted or collapsed are absent).
- A coin enters when its Coinbase USD history starts: no signal/ranking before it has the bars the registered rule needs (S1: 300 contiguous 1h bars; S2: 365 daily bars before the rank date). The first date per coin is written to five-year/coin-first-dates.csv from the fetched data, not assumed.
- Prices: Coinbase Exchange public candles (keyless), archive first (raw/history/coinbase), then the existing lookback data/ folder, then paced public fetches for missing earlier ranges (about 0.25 s between calls). Kraken hourly is not used (archive gap Oct-Nov 2026). Hourly warm-up starts 2021-11-15; daily from 2020-10-01. Hours with no trades are missing from Coinbase candles and are NOT filled; S1 needs a contiguous 300-bar window, so illiquid coins signal less. Stored in five-year/data/.
- Costs unchanged: Kraken-primary pass/fail (COST-RULE ...2326, sha 1660d5a2…650c); maker row 0.80% RT + the same measured spread proxy as SENSITIVITY only; pf2x hurdle; gross. The Kraken spread proxy is the single 2026-12-03 snapshot applied to all five years (older years' real spreads/fees are not measured; Kraken fee tiers also changed over time and are not modelled). Coins without a Kraken measurement are fee-only (lower bound).
- R1 paused intervals: none inside the window yet (all on or after 2026-12-04 00:10:42 MST).

## Outputs (five-year/)
results.json, results.md, charts/<strategy>.png per strategy and charts/overlay.png, outputs/*_trades.csv (equity_after), outputs/*_daily.csv, coin-first-dates.csv, DATA-SOURCES.md; LEDGER row; DATA-INDEX entry; daily update loop extended to this window (same loop, update.py runs the three windows).
