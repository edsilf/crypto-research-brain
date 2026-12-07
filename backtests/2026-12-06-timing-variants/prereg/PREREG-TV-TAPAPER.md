# PREREG-TV-TAPAPER (DRAFT): the four TA paper cells DMA-D, RSI-D, MACD-D, DON-W (conditional)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md`. These are NOT timing variants of a finished parent (no finished parent exists; see CELL-TO-PARENT-MAP.md part B). The Researcher: Part B defaults 'are queued only if the Owner wants them (O3); B2 RSI and B3 MACD were named as lowest priority on source results.' So this family is conditional on the Owner, and has its own Holm family (m = 4). Comparison baselines: buy-and-hold and a random-timing control with the same trades and mean hold (1,000 draws), as the TA file's matched controls state. No parent comparison line applies; the one-line wording would compare against the matched control or buy-and-hold, not a parent (Lead Brain to confirm).

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### DMA-D
- B1 dual moving-average crossover (daily EMA 9/21). no finished parent; nearest catalog row M-0143 EMA fast/slow cross (queued, CB-5, not run).
- Stop and exit cell (Researcher, section 4.6): B1, daily EMA 9/21. Stop 2 ATR14 (S34). Exit on the first of: the stop; a close with EMA9 below EMA21, filled at the next open (S34 opposite-cross); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5). Re-entry only after a fresh cross (S34).

### RSI-D
- B2 plain RSI (RSI14, buy back above 30, sell above 70). no finished parent; no catalog row found for plain RSI.
- Stop and exit cell (Researcher, section 4.6): B2, daily RSI14. Stop 2 ATR14 (S36). Exit on the first of: the stop; a close with RSI above 70, filled at the next open (S40); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5).

### MACD-D
- B3 MACD 12/26/9 signal-line cross. no finished parent; no catalog row found for MACD.
- Stop and exit cell (Researcher, section 4.6): B3, daily MACD 12/26/9. No source in the TA file states a stop or a profit target. Stop 2 ATR14 and take-profit 3 ATR14 are team defaults, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or a close with MACD below the signal line, filled at the next open (S2, S41).

### DON-W
- B4 weekly Donchian 20-in / 10-out. no finished parent; nearest catalog row M-0144 Donchian breakout, daily (queued, CB-5, not run).
- Stop and exit cell (Researcher, section 4.6): B4, weekly 20/10. Stop 2 ATR14 on weekly bars, taken from the Turtle 2N stop (B1#36, TR-TURTLE1) and S20's 2 ATR Donchian stop, applied to weekly bars (no weekly-specific stop is stated in the TA file; the file's 'second report' 3 ATR weekly stop is not used here). Take-profit 3 ATR14 weekly is a team default, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or the 10-week low exit.

Risk per trade 0.5% of equity at the stop (team convention, as stated in the source file). All four daily or weekly BTC/ETH tests would add configs to DSR N.
