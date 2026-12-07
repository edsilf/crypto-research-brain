# Batch 07 Amendment 2 (all b07 items): write fit_selection.json before any holdout is printed
Logged 2026-12-03 (time in PREREG-LOG.md). Source: Overseer 2 review `raw/reviews/overseer-2/2026-12-03-batch-07-backtests-review.md` (fix 8 / standing rule). Write-up and process rule only; no holdout is re-run, re-costed, or re-cut.

## Standing rule (adds to test_plan-COMMON.md)
`fit_selection.json` must be written to disk, and its sha256 recorded in the run log, after the fit-only selection is complete and BEFORE any holdout trade, statistic, table, or log line is computed or printed. Primary selection remains highest fit GROSS t (or a plan-fixed primary). The holdout is then scored once, in a single scripted run, using only the already-written selection.

## This batch (disclosure, no re-run)
For items 1, 2, 4, 9, 10, 11, 12 and 13, `fit_selection.json` is timestamped 23:24 MST, after the 23:18–23:20 MST PF-70 holdout logs that already named the primary. The selection rule (highest fit gross t) does not use the holdout, and primaries did not change after the Kraken recost (Overseer 2 verified). Items 3 and 6 were first scored after Amendment 1. All 10 holdouts are spent. This amendment does not reopen them. Future tests, including F2 and F3, follow the order above.
