# PREREG-TV-FIB (DRAFT): Fibonacci and round-number level rules
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0035-T1 (parent M-0035 61.8% retracement bounce, 4-hour)
- Catalog status: tested. Parent results file: `backtests/round2-2026-12/results.md` (sha256 prefix 710450b51af6). Source file of the cell: timing file.
- Cell: expiry 3×D bars, time stop 30 bars → time exit after 15 days (90 4h bars).
- Notes: Time exit after 15 days (90 4h bars).
- Slot: T1 slot, single cell; T2: none.

### M-0036-T1 (parent M-0036 61.8% retracement bounce, daily)
- Catalog status: tested. Parent results file: `backtests/round2-2026-12/results.md` (sha256 prefix 710450b51af6). Source file of the cell: timing file.
- Cell: time stop 20 bars, expiry 3×D → time exit after 15 days (daily bars).
- Notes: Time exit after 15 days on daily bars.
- Slot: T1 slot, single cell; T2: none.

### M-0039-T1 (parent M-0039 Round-number levels)
- Catalog status: tested. Parent results file: `backtests/2026-12-03-round-number-levels/results.md` (sha256 prefix 20d7fd1801c9). Source file of the cell: timing file.
- Cell: 1h bars, bounce window 24 hours → daily bars, bounce = close returns to the same side.
- Notes: Daily bars; bounce = close returns to the same side (no 24-bar clock).
- Slot: T1 slot, single cell; T2: none.

Family cell count: 3.
