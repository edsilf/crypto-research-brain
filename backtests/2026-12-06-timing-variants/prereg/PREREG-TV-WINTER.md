# PREREG-TV-WINTER (DRAFT): Winter phi and cycle rules
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Common rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `references/2026-12-06-variants-o3-fixes-da2a346d.md`.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

### M-0020-T1 (parent M-0020 Winter phi on daily bars)
- Catalog status: tested. Parent results file: `backtests/round2-2026-12/results.md` (sha256 prefix 710450b51af6). Source file of the cell: timing file.
- Cell: window of 128 daily closes, 10-bar forecast → window of 90 daily closes, 14-day forecast (only MEASURED survivor for this method).
- Notes: Only MEASURED survivor for this method (per the Researcher).
- Slot: T1 slot, single cell; T2: none.

### M-0024-T1 (parent M-0024 Phi flag plus 0.618 / 1.618 price levels)
- **DATA-UNAVAILABLE.** DATA-UNAVAILABLE: needs 15-minute bars; `raw/history10y/` holds only 1d and 1h. Left out of Holm m. Not run.
- Catalog status: tested. Parent results file: `backtests/2026-12-04-phi-designs/results.md` (sha256 prefix 952de478b671). Source file of the cell: timing file.
- Cell: 4h bars, 3×D / 30-bar time stop → 15-minute entry chart, 24 h hold (only MEASURED survivor). Needs 15-minute bars; ten-year 15-minute coverage in `raw/history10y/` is not measured here.
- Notes: NEEDS 15-MINUTE BARS. `raw/history10y/` holds only 1d and 1h directories (listed this run), so ten-year 15-minute coverage is not on the box: not measured. Cell also swaps the entry chart and the hold, not only timing.
- Slot: T1 slot, single cell; T2: none.

### M-0025-T1 (parent M-0025 Nested phi cycles on several timeframes)
- Catalog status: tested. Parent results file: `backtests/2026-12-04-phi-designs/results.md` (sha256 prefix 952de478b671). Source file of the cell: timing file.
- Cell: 4h entry → hourly entry with a daily trend filter; exit at the first negative hourly candle (only MEASURED survivor).
- Notes: Also adds a daily trend filter and a new exit (first negative hourly candle): more than timing, kept as the Researcher defined it.
- Slot: T1 slot, single cell; T2: none.

### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- Catalog status: tested. Parent results file: `raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md` (sha256 prefix a65a5fabc25a). Source file of the cell: timing file.
- Cell: 200-day window, exit at t + half cycle (5 to 50 days) → 90-day window with a 14-day projection (only MEASURED survivor).
- Notes: Label is T2. Parent is a raw/research pilot (`raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md`), underpowered (17 holdout trades in v1).
- Slot: single cell (Researcher label kept: M-0120-T2); T2: none.

Family cell count: 4.
