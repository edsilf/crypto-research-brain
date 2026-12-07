# PREREG-TV-EVENT (DRAFT): Calendar, event and Batch-07 screens (each has its own harness)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0084-T3 (parent M-0084 Hour-of-day directional entry)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-time-of-day/results.md` (sha256 prefix 11f974092657). Source file of the cell: block 4.
- Cell: hold 21:00–23:00 UTC → hold 21:00–24:00 UTC.
- Notes: Label is T3. Parent holdout: 337 trades, return -90.37% (catalog).
- Slot: single cell (Researcher label kept: M-0084-T3); T2: none.

### M-0085-T2 (parent M-0085 CME weekend gap)
- **DATA-UNAVAILABLE.** DATA-UNAVAILABLE: weekend-gap data location is not confirmed (parent results live under raw/research). Left out of Holm m. Not run.
- Catalog status: tested. Parent results file: `raw/research/2026-12-03-timing-time-of-day-sessions.md` (sha256 prefix 3280e19f2a1c). Source file of the cell: block 4.
- Cell: enter at the Sunday 17:00 Chicago reopen, exit when the gap or the mirror is hit first → enter at the Sunday 18:00 New York reopen, time exit at next Friday 17:00 New York (source trade with costs).
- Notes: Parent's result file is `raw/research/2026-12-03-timing-time-of-day-sessions.md` (not a backtests folder). Chicago/New York reopen times and a Friday 17:00 New York exit need weekend-gap data whose location is not confirmed: not measured.
- Slot: single cell (Researcher label kept: M-0085-T2); T2: none.

### M-0089-T2 (parent M-0089 FOMC / CPI / NFP fade)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-macro-fomc-cpi-nfp/results.md` (sha256 prefix 3c14a9907093). Source file of the cell: block 4.
- Cell: fade the first 5-minute move over the team's event windows → compare the +5-minute direction with the +1-hour direction (exit at +1 hour).
- Notes: Parent holdout was 7 trades (catalog). Uses 5-minute data around FOMC/CPI/NFP; the cell compares the +5 min and +1 h directions, so it changes the signal as well as timing.
- Slot: single cell (Researcher label kept: M-0089-T2); T2: none.

### M-0092-T7 (parent M-0092 Quiet-vol 4h breakout)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-quiet-vol-breakout/results.md` (sha256 prefix 32702a65d290). Source file of the cell: block 4.
- Cell: next-open entry → close entry (fill timing only, 4h parent unchanged).
- Notes: Label is T7. Fill timing only (next open to close entry), 4h parent unchanged. Parent holdout 18 trades (catalog).
- Slot: single cell (Researcher label kept: M-0092-T7); T2: none.

### M-0095-T1 (parent M-0095 Cross-sectional momentum (Batch 07, long only))
- Catalog status: tested. Parent results file: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` (sha256 prefix 18a314ce93d3). Source file of the cell: block 4.
- Cell: rank on the prior 1 or 2 weeks (J1K1 / J2K2) → rank on the last 3 weeks.
- Notes: Parent: Batch-07 long-only cross-sectional momentum, co-primaries J1K1 (314 entries) and J2K2 (332 entries) over 104 weeks. B07 harness reports per-week excess returns; no $1,000 book function exists.
- Slot: T1 slot, single cell; T2: none.

### M-0096-T2 (parent M-0096 Fear & Greed extreme fear)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` (sha256 prefix 18a314ce93d3). Source file of the cell: block 4.
- Cell: buy at the next 00:00 UTC, sell 30 days later → buy at the close of the print day, hold 30 days (the source also states 7, 90 and 180 days; this cell uses 30 days only, one default).
- Notes: Parent holdout n = 5 (catalog). Needs the Fear & Greed series. Uses the 30-day horizon only (7, 90 and 180 days are not drafted).
- Slot: single cell (Researcher label kept: M-0096-T2); T2: none.

### M-0098-T2 (parent M-0098 MSTR Monday purchase filing)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` (sha256 prefix 18a314ce93d3). Source file of the cell: block 4.
- Cell: Monday 09:00 ET to Tuesday 09:00 ET → announcement-day return.
- Notes: Parent holdout n = 68. Needs the MSTR filing dates. The cell changes the measured window to the announcement-day return.
- Slot: single cell (Researcher label kept: M-0098-T2); T2: none.

### M-0099-T1 (parent M-0099 ETH/BTC rotation)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` (sha256 prefix 18a314ce93d3). Source file of the cell: block 4.
- Cell: weekly Sunday check → daily check (against the 50-day average).
- Notes: Parent holdout: 28 switches over 161 weeks. Daily check against the 50-day average; B07 harness, no $1,000 book function.
- Slot: T1 slot, single cell; T2: none.

Family cell count: 8.
