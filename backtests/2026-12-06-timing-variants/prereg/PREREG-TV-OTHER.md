# PREREG-TV-OTHER (DRAFT): Shorts-futures and four-mood parents (own harness / own data)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0078-T3 (parent M-0078 Shorts allowed (existing rules with shorts))
- **NOT EXECUTABLE BY the Owner.** Shorts-allowed set with OKX funding and borrowing costs. The whole cell is research only.
- Catalog status: tested. Parent results file: `backtests/2026-12-05-shorts-futures-set/results/SA/results.md` (sha256 prefix ea3e154b9867). Source file of the cell: timing file.
- Cell: underlying rule timeframe → daily bars (20-day breakdown, cover above the 10-day high).
- Notes: Label is T3. Parent is the locked SA short-allowed set (OKX funding paid, borrowing costs). A run needs the SA runner; locked SA files are never touched. The existing what-if for M-0078 says 'not measured' (no spot-book function).
- Slot: single cell (Researcher label kept: M-0078-T3); T2: none.

### M-0082-T1 (parent M-0082 Four-mood regime switching)
- **DATA-UNAVAILABLE.** DATA-UNAVAILABLE: needs 15-minute bars (the parent's four-mood data folder is a separate question; ten-year 15-minute coverage in `raw/history10y/` is not on the box). Left out of Holm m. Not run.
- Catalog status: tested. Parent results file: `backtests/2026-12-04-four-mood/results.md` (sha256 prefix 4ceaec6a7495). Source file of the cell: timing file.
- Cell: label changes after 3 bars agree → minimum holding 168 bars of 15 minutes, 3-bar persistence, one-bar position lag (only MEASURED survivor). Needs 15-minute bars.
- Notes: NEEDS 15-MINUTE BARS (the parent's own four-mood data folder, not `raw/history10y/`). The cell adds 3-bar persistence and a one-bar position lag.
- Slot: T1 slot, single cell; T2: none.

Family cell count: 2.
