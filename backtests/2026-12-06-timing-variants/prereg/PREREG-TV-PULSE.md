# PREREG-TV-PULSE (DRAFT): Volume-and-range pulse rules
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0040-T2 (parent M-0040 Volume-and-range burst, 4-hour)
- Catalog status: tested. Parent results file: `backtests/round2-2026-12/results.md` (sha256 prefix 710450b51af6). Source file of the cell: timing file.
- Cell: max hold 30 bars → hold cap of 8 candles (same 4h timeframe).
- Notes: Label is T2. Same 4h timeframe; hold cap 8 candles.
- Slot: single cell (Researcher label kept: M-0040-T2); T2: none.

### M-0041-T3 (parent M-0041 Volume-and-range burst, daily)
- Catalog status: tested. Parent results file: `backtests/round2-2026-12/results.md` (sha256 prefix 710450b51af6). Source file of the cell: timing file.
- Cell: exit at 2 ATR / 3 ATR or 20-bar max hold → exit on a close below the 10-bar low (daily).
- Notes: Label is T3: exit becomes a close below the 10-bar low; this replaces the 2 ATR / 3 ATR exits, so it changes exit logic, not only timing.
- Slot: single cell (Researcher label kept: M-0041-T3); T2: none.

### M-0044-T1 (parent M-0044 Quiet then loud)
- Catalog status: tested. Parent results file: `backtests/2026-12-04-pulse-set/results.md` (sha256 prefix 87d8978af593). Source file of the cell: timing file.
- Cell: quiet window of 6 4h or 5 daily bars, ATR stop/target → NR7 on daily bars, hold 10 days.
- Notes: NR7 replaces the quiet window and ATR stop/target; hold 10 days. Changes entry logic as well as timing.
- Slot: T1 slot, single cell; T2: none.

### M-0045-T3 (parent M-0045 Volume divergence)
- Catalog status: tested. Parent results file: `backtests/2026-12-04-pulse-set/results.md` (sha256 prefix 87d8978af593). Source file of the cell: timing file.
- Cell: ATR stop/target, max hold 30 or 20 → daily bars, exit when the close crosses below SMA(50) (fees included in the source).
- Notes: Label is T3: exit becomes a close below SMA(50) on daily bars; changes exit logic as well as timing.
- Slot: single cell (Researcher label kept: M-0045-T3); T2: none.

Family cell count: 4.
