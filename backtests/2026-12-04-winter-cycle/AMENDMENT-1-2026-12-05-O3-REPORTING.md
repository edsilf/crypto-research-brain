# AMENDMENT 1 to the winter-cycle prereg: Overseer 3 report-only conditions

Written 2026-12-05 11:07 MST (America/Denver, box clock; the file mtime is authoritative) by the Crypto Backtester executor. Immutable once hashed: chmod 444 and a "winter-cycle AMENDMENT" row in backtests/PREREG-LOG.md. Does not edit PREREG.md (sha 1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa, locked 22:48 MST) or any file listed in prereg/CODE-HASHES.sha256 (CODE-HASHES sha dd1b06a8fe73615c02e4434431b5b26e2e0848a17169e02f03ce7590e39646e1, CODE LOCK 23:04 MST). No locked code is changed. No new CODE LOCK. This amendment itself is not a clearance.

Authority: Overseer 3 review `raw/reviews/overseer-3/2026-12-05-winter-cycle-review.md` (sha256 ca42c21b50634dade4085f4b1cc3cd692320664fe6af06125190dd8d622d8bd3), verdict CLEARED-WITH-CONDITIONS, PREREG-LOG row 2026-12-05 11:01 MST. Lead Brain's 11:06 MST key accepted these label and report conditions as binding and required this report-only amendment before the train run. All seven conditions are label or report fixes. None changes a signal, entry, exit, cost row, locked gate, or Holm m = 13.

BACKTEST ONLY. No paper, no live, no real money, no public posting.

## A1.0 What is unchanged

- The 13 variants, their signals, entries, exits, cooldowns, and the 5% stop.
- Costs: Kraken-primary pass/fail row = max(2 × 0.80% + measured spread, 0.70%) and its 2× hurdle; BUS_TT / BUS_TT_2X remain sensitivity only.
- Holm m = 13, per block, on each variant's PRIMARY control p.
- Coded G6 remains DSR at n_trials = 264 in locked code. It is a floor only.
- Split, window, snapshot, engine risk block, gating controls, PBO S = 16, and the two-key guard.
- No de-duplication of trial counts, now or later.

## A1.1 Condition 1 — R:R labels

Every one of the 13 variants, and any pass, carries:

`R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop)`

A SCREEN variant that otherwise meets the prereg's pass wording is reported as:

`CANDIDATE (SCREEN), R:R-NON-COMPLIANT, not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross`

An INFORMATION-ONLY variant (CX-PHI-SWING-4h-S, CX-PHI-CONF-4h) that otherwise meets the prereg's pass wording keeps its INFORMATION-ONLY label and is reported as an information-only pass with the same R:R-NON-COMPLIANT clause and the same "not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross". It is never promoted to SCREEN or to CANDIDATE (SCREEN).

This overrides the PREREG sec 1 route to paper for all 13 variants. None of these 13 is eligible for paper under this prereg.

## A1.2 Condition 2 — INSUFFICIENT SAMPLE wording

Any variant with fewer than 100 scored trades in either block is reported as `INSUFFICIENT SAMPLE (no verdict)`. It is never worded "tested and failed" and is never used as evidence against Winter's method. A p-value from under 100 scored trades is not quoted as evidence.

This applies mechanically to the nine Appendix A UNDERPOWERED-BY-COUNT variants (WC-1d-200-PHI-HALF, WC-1d-200-PHI-FULL, WC-1d-200-PV-HALF, WC-1d-200-AMP-HALF, WC-1d-MULTI-HALF, CX-PHI-TIME-1d, CX-PHI-SWING-4h-ST, CX-PHI-CONF-4h, CX-PHI-NEST-4h) and to any other variant that has under 100 scored trades in either block.

Locked G1 still fails when n < 100. This amendment changes only the report wording, not the gate.

## A1.3 Condition 3 — CX / phi twin rule

Every CX-* line in this set's report, and every corresponding PHI-* line when this set is discussed with phi-designs, carries:

`same entries as the other family, differs only in exit; not independent confirmation`

A pass in one set is not cited as confirming the other. The report gives entry overlap and trade overlap with the phi-designs twin from the saved trade files (counts only; "not measured" if the twin's trade file does not yet exist).

Any CANDIDATE claim for a twin pair must also survive Holm over all 20 variants (13 + 7), computed from the saved p-values. No de-duplication of trial counts, now or later.

Twin map (CX name → phi-designs name):

- CX-PHI-TIME-4h → PHI-TIME-4h
- CX-PHI-TIME-1d → PHI-TIME-1d
- CX-PHI-SWING-4h-ST → PHI-SWING-4h-ST
- CX-PHI-SWING-4h-S → PHI-SWING-4h-S
- CX-PHI-SWING-4h-T → PHI-SWING-4h-T
- CX-PHI-CONF-4h → PHI-CONF-4h
- CX-PHI-NEST-4h → PHI-NEST-4h

## A1.4 Condition 4 — DSR at report time

The coded G6 at 264 is a floor. The report states the cumulative trial count on the report date and shows DSR at that count. A CANDIDATE (or information-only pass) also needs DSR >= 0.95 at that count.

N* = the highest cumulative n_trials stated in any PREREG-LOG row or logged prereg/amendment on the report date, counting CX twins without de-duplication. As of this amendment that number is 314 (shorts-futures PREREG rows, 2026-12-05 00:49 MST: 264 + 10 prediction-market + 40 shorts-futures). The 264 already includes this set's 13, so this run does not raise N* by another 13. If a later locked amendment or log row states a higher cumulative n_trials before the report is written (for example an FC-2 figure of 323, which is not locked as of this amendment), N* follows that higher number (raise-only). DSR at 264 is labelled "floor"; DSR at N* is the binding report-time figure. A variant that meets locked G1–G7 at 264 but has DSR < 0.95 at N* is not reported as CANDIDATE.

The Overseer 3 winter-cycle review also described the report-time count as every set that had produced real-price outcomes before this one. The number used here is the highest cumulative n_trials already on the log (314), which is the stricter of the two readings and matches the highest count named in the parent instruction and in the phi-designs review.

DSR at N* is computed after the run from the saved equity-daily-return series and the locked `stats.dsr`, with no change to locked code.

## A1.5 Condition 5 — Header lines

`results.md` and every message about these results carry:

1. `BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it`
2. The STRONG-HALF noise fraction: 57% of 200-day windows on pure noise have at least one strong cycle (PREREG sec 3, from the null table). STRONG-HALF is a timing layer, close to "any cycle".
3. The nine near-empty (UNDERPOWERED-BY-COUNT) series flagged next to PBO and G7, so a PBO number is not read as meaningful for them.
4. The SOURCES.md note in A1.7.

## A1.6 Condition 6 — Binance.US and cost-spread labels

Every Binance.US (BUS_TT / BUS_TT_2X) row is labelled: `sensitivity only, below the 0.70% team floor, never rescues a failure`.

The cost-spread caveat is repeated in the report: one 2026-12-03 Kraken spread snapshot is used for all years; Coinbase prices with Kraken costs (basis mismatch disclosed, not modelled).

## A1.7 Condition 7 — Paperwork

SOURCES.md entry location and sha moved since the lock. Cite: entry now at lines 273-277 (the Overseer 3 review quoted 273-276; the "Planned test" bullet is line 277); file sha 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 at 2026-12-05 11:00 MST (sha prefix 9fb28085, unchanged at this amendment); lock-time sha b1f7d167415275f3785e9bb34a35d078d90b90664a5754272eee7680cf2e94ea. The 22:46 MST entry text itself is unchanged.

After this run, later studies must include this set's 13 trials in the team's cumulative count (they are already inside the 314 figure used here). No de-duplication.

Provenance note from the review, for the record only: the saved method scrapes under `raw/research/d-winter/` are headed "Raw scrape (Firecrawl)" from 2026-12-04 about 10:10 PM MST. Whether that retrieval was approved under the Owner's Firecrawl rule is not measured in this amendment. It is not a rule, gate, or data-source change.

## A1.8 How the report is written

No locked file is edited. The locked final step (`code/final_wc.py`) may write a first `results.md` that does not yet carry every line above. After train, the single holdout, and final, `results.md` is completed from the saved result files (`results-train.json`, `results-holdout.json`, `results.json`, and any saved trade or equity files) so that conditions 1-7 appear in the binding report. That completion does not re-run signals, does not change costs, does not change Holm m, and does not invent or round up numbers. Missing figures are written "not measured".

## A1.9 Run order

Train first, then the single holdout, then final, through the guarded driver:

`nice -n 19 python3 code/run_wc.py train --review ca42c21b50634dad`

then holdout once with the same `--review`, then final. No edit of locked code, no parameter change after seeing train. Nothing is "confirmed". This amendment is not a clearance and does not replace either key.

BACKTEST ONLY.
