## PENDING 2026-12-06 18:31 MST (Lead Technician; do not delete yet)

- `<brain-root>/.venv-phi.broken-20261206` (317 MB, renamed aside during the restore rebuild of `.venv-phi` at about 18:14 MST): keep it until the rebuilt `.venv-phi` completes one successful real study run. After that first successful run, delete the broken copy and log the deletion in `ops/INCIDENTS.csv`. Checked at this stamp: no real study run has used the rebuilt `.venv-phi` since 18:14 MST (the interpreter's access time is 18:14:20 MST, from the rebuild itself; no process is using it; no study result or log under `backtests/` is newer than 18:14 MST and points at it). Do not delete it now.

## STATUS AS OF 2026-12-06 18:23 MST (written by the Lead Technician, audit SA-10; this is the single source for resuming)

This file is the single source for resume notes. `ops/ON-DECK-AFTER-RESET.md` repeats an older subset and now points here; read this section first, then the older sections below (kept as written, add-only). Facts below were read from PREREG-LOG.md, decisions.md, reviews/OVERSEER3-QUEUE.md, ops/cr9/COVERAGE.md and running processes at the time stamped above. Items marked "not re-checked" were not verified in this pass.

Backtester seat
- CB-1 DONE: pulse-taker-flow and throwaway-funding-veto v2 ran once each (RUN COMPLETE rows 16:39 MST). Both are INSUFFICIENT SAMPLE screens (descriptive only). Overseer 3 results review 17:22 MST: ACCEPT AS FILED; text corrections 17:27 MST. Catalog M-0146 and M-0147 = tested.
- What-if 1 / 2.5 / 5 / 10 years backfill DONE: O3 review 17:22 MST ACCEPT-WITH-CONDITIONS, hash list row 387 (17:32 MST); 39 methods have tables, the rest carry a stated reason in `backtests/2026-12-06-what-if-1-5-10/results.md` (M-0146 and M-0147 still read "queued" there although tested; the method pages show their own NOT APPLICABLE sections).
- Binance.US venue row (the Owner via Lead Brain, 2026-12-06 5:26 PM MST): applied to what-if (row 387), cb23 NOTES 4 and 5, hedge-v2 R2, cb5 report spec (18:05 MST) and references/fees.md. Kraken stays the pass/fail venue; Binance.US is never a gate.
- FC (funding carry) official train: still running as of this stamp (process 523093 under 519174; started Dec 5). Holdout runs once after it. The key-less fc-fastcheck cross-check was filed (row 2026-12-06 17:28; O3 17:22: ACCEPT AS CROSS-CHECK ONLY, not evidence). The comparison to the official file waits for the official train output (Lead Brain runs it).
- hedge-v2: PREREG R1 17:28 and R2 17:29 MST, CODE LOCK row 388 at 17:45 MST after synthetic self-test 40/40. No run row yet.
- cb5 (trend harness): O3 PREREG review 17:21 MST CLEARED-WITH-CONDITIONS; conditions file 17:28 MST; v3 synthetic controls 18:05 MST: R4 149 of 200 (74.5 percent) against a bar of 80 percent, so the harness is NOT VALIDATED; no code lock filed; no train or holdout.
- cb23 (TA / Fibonacci chart rules): O3 PREREG review 17:21 MST CLEARED-WITH-CONDITIONS; NOTES 1 to 6; widening extension prereg (cb23w) 17:26 MST; extension controls frozen 17:58 MST; nothing has run on real prices.
- Open Backtester asks from audit SA-03/04/05: five-venue ranking, what-if with 2.5 years, and Rising/Sideways/Falling split for the tested methods that still show NOT YET SUPPLIED (counts in `ops/current-counts.md`; how to supply: `ops/method_blocks/README.md`).

Researcher seat
- Variant catalogs: blocks 1 to 4, timing variants (blocks 1 to 3) and the Overseer 3 errata are filed and linked from the method pages (research_path). Lead Brain's TA research file (sha prefix 7f1a044f) is linked on M-0125 to M-0141.
- Polymarket US forward-paper logger package filed 17:23 MST (O3 ef3c3f2d SHRINK); a decision from O3 on the check-in windows was requested 17:30 MST (see the queue). Paper clock not started.
- ETF-flow source terms check filed (PREREG-LOG row 386, 17:31 MST); Farside already FLAG.

Overseer 3 seat
- Reviews dated today are in raw/reviews/overseer-3/ (CB-1, hedge-v2 / cb5 / cb23 prereg, Hyperliquid Signal 3 REJECT, prediction markets, variant catalogs). Owed or not seen: ruling on the Polymarket logger windows; review of the DexScreener terms check (references/2026-12-06-dexscreener-terms-check.md, filed 17:45 MST; queue line added 18:30 MST); review of the ETF-flow terms check.

Lead Brain / Lead Brain
- Keys: second keys filed for CB-1 (16:26 and 16:34 MST). Audit written: `ops/AUDIT-LEAD-BRAIN-2026-12-06.md`; Lead Technician fixes are recorded in `ops/REPEAT-MISTAKES.md` section 6. CFO notes for M-0148 to M-0152 are in `ops/cfo_notes.json` (152 of 152).
- Still hers: run the FC comparison once the official train file exists; Dec 9 usage projection routine (15:00 MST).

Lead Technician seat
- Done in this pass: see REPEAT-MISTAKES section 6. Not done by me: SA-01 and SA-02 (restore kit, venvs, collectors) are with another worker.
- Collectors: CR-9 layer is live (ops/cr9/ensure-collector.sh; coverage_watch.py cron every 2 minutes). `ops/cr9/COVERAGE.md` at 18:20 MST: qualifying days so far L1 0 and depth10 0 (2026-12-05 about 31 percent of minutes; 2026-12-06 about 81 percent).
- The five "On deck after Dec 9 reset" audit fixes below (restore check wired to the check-in routine, dashboard refresh, outage disclosure, all_trades.csv, DATA-INDEX quote-gap warning): dashboard/all_trades.csv and dashboard/DATA-INDEX.md were rewritten at 17:15 MST today and the repair-path test ran at 15:02 MST (see the 15:10 note in ALERTS.md); whether each of the five is fully closed was not re-checked in this pass.

The Owner decisions today that change how work is reported
- 15:50 MST: every strategy result gets a "what if I had started" view; 2.5 years added later by the Owner via Lead Brain. 16:16 MST: results shown before and after fees with the five cheapest jurisdiction-usable venues. 17:26 MST: Binance.US included as a full ranked row ("status per owner").

---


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

## Backtester status (2026-12-06 15:10 MST, shorts-futures set)
- SA: done and accepted by O3. SA RUN COMPLETE row on backtests/PREREG-LOG.md (15:03 MST) quotes results.md ea3e154b (matches). Catalog M-0078 = tested.
- FC: train still running, NOT stuck (py-spy: slow 1,000-draw control loop, mtm_daily re-sums funding daily). Not killed. Loop rates at 15:10 MST give about 13 h left on the slower worker (around 04:00 MST Dec 7), then the wrapper runs holdout once. Keys 14:00/14:03 still valid.
- FC speed fix drafted, not applied: report/fc-runtime-fix/ (bit-identical on 120 synthetic cases, x95 faster). Applying it changes CODE-HASHES and voids the SA/FC keys, so it needs O3 + Lead Brain to re-clear after a CODE LOCK v3. ops/pretrain_clean.py also refuses this set folder (SA results exist).
- HEDGE v2 draft + O3 packet: backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/ (not locked, not run; MMR source MISSING).
- Catalog check --dry-run exits 1 on 7 gaps owned by other studies (winter-2 entries, two new Dec 6 folders).
