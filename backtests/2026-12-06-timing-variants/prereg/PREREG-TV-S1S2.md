# PREREG-TV-S1S2 (DRAFT): S1 / S2 ten-year active rules
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0011-T1 (parent M-0011 Trend-and-momentum, long and short)
- **NOT EXECUTABLE BY the Owner.** The parent is long and short. The short leg is not executable by the Owner (spot only). Research only on that side.
- Catalog status: tested. Parent results file: `backtests/lookback-2026/ten-year/results.md` (sha256 prefix 69f7d8825e72). Source file of the cell: timing file.
- Cell: 1h bars → daily bars; 48 h time stop → no time stop (Turtle System 1, 20/10). O3's lead cell for this idea.
- Notes: O3's lead cell; the Researcher says source results show breakouts earn little after costs on short windows, so this is a COST TEST, not an edge claim.
- Slot: T1 slot, single cell; T2: none.

### M-0012-T4 (parent M-0012 Cross-section momentum, weekly)
- Catalog status: tested. Parent results file: `backtests/lookback-2026/ten-year/results.md` (sha256 prefix 69f7d8825e72). Source file of the cell: timing file.
- Cell: 1-week formation window → 3-week formation window, weekly rebalance (top-30 study; train/test Sharpe stated).
- Notes: Label is T4 (not T1): the source row is the top-30 study with a 3-week formation window and weekly rebalance.
- Slot: single cell (Researcher label kept: M-0012-T4); T2: none.

### M-0013-T1 (parent M-0013 S1 short-only)
- **NOT EXECUTABLE BY the Owner.** Short-only cell. The whole cell is research only.
- Catalog status: tested. Parent results file: `backtests/lookback-2026/ten-year/results.md` (sha256 prefix 69f7d8825e72). Source file of the cell: timing file.
- Cell: 1h bars → daily bars, short 20-day breakdown, cover above the 10-day high (no funding gate).
- Notes: Locked parent is short-only; cell is a daily 20/10 short breakdown, no funding gate.
- Slot: T1 slot, single cell; T2: none.

### M-0015-T1 (parent M-0015 S1, wider target, longer hold)
- **NOT EXECUTABLE BY the Owner.** The parent is an S1 book (long and short). The short leg is not executable by the Owner (spot only). Research only on that side.
- Catalog status: tested. Parent results file: `backtests/lookback-2026/ten-year/results.md` (sha256 prefix 69f7d8825e72). Source file of the cell: timing file.
- Cell: 1h bars → daily bars; 48 h time stop → no time stop (exit on the opposite channel).
- Notes: Exit on the opposite channel; no time stop.
- Slot: T1 slot, single cell; T2: none.

### M-0017-T1 (parent M-0017 S2, ranked every other Sunday)
- Catalog status: tested. Parent results file: `backtests/lookback-2026/ten-year/results.md` (sha256 prefix 69f7d8825e72). Source file of the cell: timing file.
- Cell: rebalance every other Sunday → rebalance every week.
- Notes: Pure-timing cell (the old file marks 'Other differences: None'). Parent was re-run in the what-if with 419 trades vs 415 locked (data-gap exclusion list): reconcile first.
- Slot: T1 slot, single cell; T2: none.

Family cell count: 5.
