# Amendment to (c) pump-group-avoid-list: disclosure of the 14-day pump-pattern run (2026-11-19 to 2026-12-02)
Logged 2026-12-03 (time in PREREG-LOG.md). Source: Overseer 3 `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` Q5 / (c) required fix, due before any run of (c). This file discloses what was found. It does not run, code, or score (c). No new flag counts or returns were computed on that window.

## Dates that overlap (c)'s holdout
(c)'s registered holdout is 2026-10-10 to 2026-12-02. The earlier pump-pattern plan window is 2026-11-19 00:00 UTC to 2026-12-02 24:00 UTC, which sits inside that holdout.

## What exists on disk
Folder: `backtests/2026-12-03-pump-pattern-veto-coinbase/`.

Quoted from `test_plan.md` (immutable, sha256 87c80378fbcc73aa26725636ae1ebb3ad2caebab970d63ff3d3631fbc4d0c1c3, PREREG-LOG 2026-12-03 22:13 MST: "logged before code written or run"):
> Data: `GET https://api.exchange.coinbase.com/products/<id>/candles?granularity=60` (300 bars per call), window 2026-11-19 00:00 UTC to 2026-12-02 24:00 UTC (14 days). Universe (locked): Coinbase online USD pairs ranked by 24h USD volume … ranks 21-180 …

Quoted from `data/universe.json`: `"pulled_at": "2026-12-03T22:15:14.986677-07:00"` and a 160-name universe. `data/fetch.log` lists 160 pairs at 20160 one-minute bars each (14 × 1440). The fetch log file mtime is 2026-12-03 23:02:58 MST. 160 `data/*.csv.gz` candle files remain.

Quoted from `deviations.md` in full:
> 1. A crash-test of run_pump.py on a partial pull (38 of 160 pairs) was run before the full pull finished; its outputs were deleted and not used for any choice.
> 2. 'Non-spike' matched pool = bars with volume < 5x the trailing median (same pair, same UTC hour-of-day, same segment); fallback to the same pair any hour if the pair-hour pool is empty.
> 3. MAE60 uses the min low over the next up-to-60 existing bars from the fill bar (bars missing for no-trade minutes), not strictly 60 clock minutes.

Quoted from `triage.md` (mtime 2026-12-03 22:29 MST, written before the fetch finished at 23:02) rank 8:
> Pump-pattern veto on exchange minute data (backup coordinated pump groups) | RUN `2026-12-03-pump-pattern-veto-coinbase` | Coinbase 1-min candles | yes (events scarce on 14 days)

PREREG-LOG row at 22:13 MST records the plan hash 87c80378… . `backtests/RERUN-NOTES.md` lists `pump-pattern-veto-coinbase: bash run.sh`. There is no `results.md`, no `results.json`, and no LEDGER.md row for this test.

## What was viewed
- The plan, the 160-pair universe, and the 14-day Coinbase 1-minute candle pull for 2026-11-19 through 2026-12-02 were collected and are still on disk.
- A crash-test of `run_pump.py` ran on a 38-of-160-pair partial pull. `deviations.md` states its outputs were deleted and not used for any choice. No saved flag count, t-statistic, or return from that crash-test was found in the folder, LEDGER, or a leftover results file.
- No completed scoring of the full 160-pair window was found. This amendment does not re-score that window.

## Effect on (c)
Because a scoring script was run on a subset of the same dates that sit inside (c)'s holdout, the overlap 2026-11-19 to 2026-12-02 is labelled CONTAMINATED for (c), even though the crash-test outputs were deleted and no numbers from it remain. (c) is not run or scored by this amendment. Any later run of (c) must keep that label (or shift the holdout start past 2026-12-02 by a further dated amendment before code runs).
