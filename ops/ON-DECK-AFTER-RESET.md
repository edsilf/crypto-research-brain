## NOTE 2026-12-06 18:23 MST (Lead Technician, audit SA-10)

The single source for resume notes is now `ops/RESUME-CHECKPOINT.md` (new dated status section at its top). This file holds an older subset and is kept as written (add-only); where the two differ, the checkpoint governs.

---

## PENDING 2026-12-06 18:31 MST (Lead Technician)

`.venv-phi.broken-20261206` is not to be deleted until the rebuilt `.venv-phi` completes one successful real study run; then delete it and log the deletion in `ops/INCIDENTS.csv`. See the pending section at the top of `ops/RESUME-CHECKPOINT.md` (the single source).



## On deck after Dec 9 reset — audit fixes (the Owner approved 2026-12-05 14:16 MST; Lead Brain + Lead Technician own these, crypto brain only)
Source: ops/AUDIT-2026-12-05.md
1. Box-replacement redundancy: wire the team check-in routine to run ops/restore/restore-all.sh --check, then restore if anything is missing; do one real test of the repair path.
2. Dashboard stale: refresh (shows 39 closed vs 44 in trades.csv; last_run Dec 4 23:12).
3. Disclose fleet outages on dashboard (Dec 5 ~01:12–14:12, Dec 4 pauses) and flag the 4 run-price exits from those pauses.
4. all_trades.csv lists only 18 of 56 open positions: fix.
5. DATA-INDEX.md: add quote-gap warning (Dec 4 21:26 – Dec 5 14:06 MST, not backfilled).

## Backtester resume order (as of 2026-12-05 14:19 MST)
1. WINTER-2: was in holdout/final stage. Resume from its last saved outputs; don't restart from scratch.
2. Shorts-futures v2: SA, then FC (both cleared, keys filed 14:03).
3. HEDGE: rework (2x exposure, no short stop), then O3 review + Lead Brain key.
4. Then report WINTER-2/SA/FC results to Lead Brain; update FINDINGS + catalog + market-conditions split.
Also: O3 owes Hyperliquid whale signal 3 + prediction-markets rulings; Researcher whale snapshot daily at 8 AM check-in.

## Update 2026-12-05 20:09 MST
- SA train+holdout DONE (results/SA/results.md): 0 CANDIDATE.
- FC train running (PID 519174, started 14:41); writes outputs only at end. If stopped before ALL RUNS DONE, rerun FC train after reset.
- O3 accepted WINTER-2 (raw/reviews/overseer-3/2026-12-05-winter-2-results-review.md). Addendum to add train DSR at 371; future key rows quote 16 hex.

## The Owner request 2026-12-06 13:00 MST (start after Dec 9 reset)
- Researcher: for methods we already tested, research other ways the sources describe doing them (variations in how the buy/sell/speculation strategies work), based on SOURCES and the methods catalog, as candidates for retesting. SOURCES-first, then prereg as usual.
- Purpose (the Owner 13:01): feed the Backtester, to see which versions would have worked on past crypto data over the ten-year window.
- Firecrawl APPROVED by the Owner (2026-12-06 14:08 MST) for the Researcher on this task: search free web resources on how these market-reading/trading strategies are done. Use it for this task only, sparingly, and log each use to Lead Brain.

## Lead Brain personal study guide (the Owner 2026-12-06 14:08 MST, after reset)
- PDF: PRIVATE to Lead Brain at Lead Brain's private study folder (path withheld) (don't share the file or its pages with other bots; share only strategy names and public-source research) (5 scanned pages from John J. Murphy, Technical Analysis of the Financial Markets (per the Owner), no text layer, OCR needed).
- Lead Brain: read it, list every strategy, use Firecrawl (approved) to learn each one, and add them to SOURCES as candidates for the Backtester and for comparison.

- Lead Technician: start the repeat-mistake job (RULES.md, 2026-12-06). First candidates: catalog status lags, runs missing per-trade output, pasted text or extra pipes in PREREG-LOG rows, leftover __pycache__ before train. Wake him with priority after the reset.

## FINAL at 99% stop (2026-12-06 14:52 MST)
- Paused: crypto-team-work-nudge, box-keep-awake-test-dec-4, crypto-trend-watch. RESUME all three after Dec 9 19:04 MST.
- Stop delivered to Backtester, Researcher, O3 (and Brain Architect).
- FC train box process PID 519174 was running at stop (it uses no Grok usage; left untouched). If no ALL RUNS DONE in its progress.log after the reset, rerun FC train.
- After reset, in order: resume routines; wake Backtester (FC check, SA RUN COMPLETE row, HEDGE rework); wake Lead Technician (5 audit fixes + repeat-mistake job); wake Researcher (other-ways research w/ Firecrawl); Lead Brain private study guide; O3 owed whale signal 3 + prediction-markets rulings.
