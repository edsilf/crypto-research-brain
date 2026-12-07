# Batch 07 Amendment 3: F2 (USDC_BTC) is SHELVED
Logged 2026-12-03 (time in PREREG-LOG.md). Sources: Overseer 3 `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` Q3; Overseer 1 / Lead Brain steer to retire F2 as a money primary. Write-up and forward-plan only; no holdout is re-run.

## Ruling
The single permitted item-1 forward filter is the Researcher's (g) total-supply BTC filter with a stop (`backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md`, sha256 b2cc59e6f44457ee72f942c2e60ace8d…, Holm m=2 as registered). F2 (frozen USDC_BTC, no stop, selected on fit gross t) is SHELVED: no scoring, no forward arm, not a money primary, not a paper candidate.

## What continues
Daily DefiLlama stablecoin-supply pulls (raw JSON archived with fetch time UTC/MST and sha256) stay, because (g) needs them and because a record of the series remains useful. The collector is `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py`. It must not write a forward log before the registered start (entry dates from 2026-12-05). It does not score F2.

## Item-1 trial log
Count F2 as one more trial in the item-1 trial log: 9 historical variants (already scored, holdout spent) + F2 (shelved, not scored forward) + L1/L2 under (g). Holm for (g) stays m=2 as registered. This amendment does not code or score (g).

F3 (item 9 Monday collection) is unchanged. F1 is unchanged by this file (see the separate F1 amendment).
