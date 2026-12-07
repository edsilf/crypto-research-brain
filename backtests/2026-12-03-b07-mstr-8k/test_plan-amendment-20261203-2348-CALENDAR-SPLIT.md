# Amendment 2 to B07 item 9: the split used was calendar 70/30, not an event-count 70/30
Logged 2026-12-03 (time in PREREG-LOG.md). Source: Overseer 1 `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` fix 5. Write-up only; the holdout is spent and is not re-cut.

The item plan said "Split 70/30 by event date." The engine applied the COMMON rule: calendar 70/30 of the eligible window (`start + 0.7*(end-start)`), trades assigned by entry time. That produced 23 fit events and 68 holdout events (holdout entries 2025-03-12/17 through 2026-11-30), not a 70/30 split of the 91 events (~64 / 27).

This amendment aligns the item plan with COMMON: the registered split for this already-run test is the calendar 70/30 that was used. The event-count alternative is not applied. The FAIL is unchanged (the holdout is the larger piece and is deeply negative at PF and at 70 bps). Any later test that wants an event-count split needs a new hashed window.
