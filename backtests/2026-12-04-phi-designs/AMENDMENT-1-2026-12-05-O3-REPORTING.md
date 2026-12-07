# AMENDMENT 1 to the phi-designs prereg: Overseer 3 report-only conditions

Written 2026-12-05 11:08 MST (America/Denver, box clock; the file mtime is authoritative) by the Crypto Backtester executor. Immutable once hashed: chmod 444 and a "phi-designs O3 REPORTING AMENDMENT" row in backtests/PREREG-LOG.md. Does not edit PREREG.md (sha 6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71, locked 2026-12-04 22:42 MST) or CODE-HASHES.sha256 (sha f770bc55bc37c5daaa3f3e62d8947c343b9d165e417aab74608cdc256c859e23, CODE LOCK 2026-12-05 00:05 MST), or any locked code file. No change to signals, entries, exits, costs, or Holm m = 7. No new CODE LOCK. BACKTEST ONLY. This is not a clearance row.

Authority: Overseer 3 review `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` sha 72b09940b69bdb8ab58046cfe38c7b6c7d08a926dd2998cd5a89e85c01092377 (CLEARED-WITH-CONDITIONS, logged 2026-12-05 11:03 MST); Lead Brain second key logged 2026-12-05 11:06 MST, accepting these label/report conditions as binding. All seven conditions in review section 10 are restated here. None loosens a rule.

## 0. Unchanged

Family of 7, Holm m = 7, cost rule, split, coded G6 at n_trials = 209 in locked code, labels (PHI-SWING-4h-S and PHI-CONF-4h INFORMATION-ONLY; the other five SCREEN), and every locked file. The coded G6 is a floor only.

## 1. DSR at the highest cumulative count (review condition 1)

N* = the highest cumulative n_trials stated in any PREREG-LOG row or logged prereg/amendment on the report date, counting the CX twins without de-duplication. As of this writing that number is 314 (shorts-futures PREREG rows at 2026-12-05 00:49 MST). A draft FC-2 figure of 323 is not locked and is not used unless and until that amendment is hashed and logged before this set's train run. If the cumulative count rises before the train run, N* follows it (review condition 7).

A small report-only script is filed with this amendment:

- path: `2026-12-04-phi-designs/report/dsr_at_nstar.py`
- sha256: `61c7106ef7fee0f849edd189419e0ab5390f986781df877e4c1e7537139c96b2`

It reads only the saved `results/<variant>/equity_daily_returns-<block>.csv` files and the set's `var_sr` from `results-{block}.json`, verifies the locked `round2-2026-12/code/stats.py` sha `8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031`, and calls `stats.dsr` at 209 and at N*. It does not read prices and does not recompute `var_sr`.

results.md must show, per variant and block: DSR at 209 labelled "floor", and DSR at N*. A variant that passes G1–G7 at 209 but has DSR < 0.95 at N* is reported `FAIL (DSR at N*)`, never CANDIDATE.

## 2. CX / phi twin rule (review condition 2; shared with winter-cycle)

Every PHI-* line in results.md, and any message about a PHI-* result, carries the sentence: "same entries as the other family, differs only in exit; not independent confirmation". A pass in this set is never cited as confirming a CX-* result, or the reverse.

The report gives entry overlap and trade overlap with the CX twin from the saved trade files (counts only). Until winter-cycle trade files exist, those overlap counts are `not measured`. A CANDIDATE claim for a twin pair must also survive Holm over all 20 variants (13 winter-cycle + 7 phi-designs), computed from the saved p-values; until those p-values exist, that joint Holm is `not measured`, and no twin pair is called CANDIDATE on the strength of one set alone.

No de-duplication of trial counts, now or later. An "effective" count of 7 distinct entry sets may be printed as information only.

## 3. Underpowered variants / INSUFFICIENT SAMPLE (review condition 3)

If Block A or Block B has under 100 scored trades, the variant is reported `INSUFFICIENT SAMPLE` and FAIL. This applies mechanically to PHI-TIME-1d, PHI-SWING-4h-ST, PHI-CONF-4h and PHI-NEST-4h (Appendix A UNDERPOWERED-BY-COUNT) and to any other variant that finishes a block under 100. Holm m stays 7; no variant is dropped to shrink m. Holm, DSR and PBO are computed with the near-empty series included, and results.md prints PBO with those series flagged.

A p-value from a block with under 100 scored trades is not quoted as evidence for or against the design. Missing values: `not measured`. Numbers are never rounded up.

## 4. Header lines (review condition 4)

results.md and any message about these results open with:

- BACKTEST ONLY
- BLOCK B (holdout) was viewed by earlier work and is information-only; it can fail a variant or keep it at its label, never promote it
- BLOCK A is mixed (2022-01-01..2024-01-01 17:00 UTC viewed by earlier studies; 2017–2021 is not known to be viewed)
- survivorship (SURV: 2026 coin list, eligibility point-in-time)
- the 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed; this set inherits it
- the four designs are the team's specs, not Winter's literal method
- historical spreads are a 2026-12-03 proxy (Coinbase prices with Kraken costs; 8 coins use the fee-only 1.60% lower bound)

The words "confirmed" and "validated" do not appear in a verdict. Labels stay as in PREREG: SCREEN (best status `CANDIDATE (SCREEN), viewed window, forward confirmation required`) or INFORMATION-ONLY (best status `information-only pass: no weight; forward or paper confirmation required (paper only with the Owner's approval)`).

## 5. R:R in net terms (review condition 5)

Gross R:R is exactly 1.5 (the minimum: 2.0 ATR stop, 3.0 ATR target). Report, per variant and block, from the saved trade files, counts and ratios only (not a gate):

- median stop distance in percent: median over scored trades of `((entry - stop) * side / entry) * 100`
- pass/fail cost in R: for each scored trade, `cost / ((entry - stop) * side * qty)`, then the median of those ratios, using the pass/fail (`pf`) cost row
- mean R multiple net of cost: mean over scored trades of `net / ((entry - stop) * side * qty)`

If a trade file is missing or a denominator is zero, that figure is `not measured`.

## 6. Paperwork before the train run (review condition 6)

(a) The following Appendix A files are hashed here and will be chmod 444 with this amendment (APPENDIX-A-counts.json was already locked and logged at 00:10 MST):

| file | sha256 | prior state |
|---|---|---|
| APPENDIX-A-counts.json | acac984973f8266fdf84c4f941c04fe3fad71c3951f7841d202de9b926e41bfe | already 444; PREREG-LOG 00:10 MST |
| APPENDIX-A-counts-script.json | d244e214f1647995c2aa0531dda30dc9e294d1bfc185ce2a0b024fb328ef991b | was 644, not in the log |
| APPENDIX-A-counts.tsv | 86f56f4ebdc37eb981786aa03ab174f663ea02d856d10bb91a595b0a52670d13 | was 644, not in the log |

(b) The run log will record that the Binance.US base taker came from parser rule 2 (0.0002 per side; 2 x 0.0002 = 0.0004 round-trip fee) because the machine-line name in the fee file is `BUS_BASE_TAKER_PCT`, not the PREREG name `BUS_BASE_TAKER_PER_SIDE_PCT`. Rule 1 does not match; rule 2 does and gives 0.0002. Value correct. BUS rows remain sensitivity only.

(c) The Kraken spread CSV used for costs, hashed now before the run:

- path: `2026-12-04-phi-designs/data-snapshot/aux/kraken_touch_spread_2026-12-03.csv`
- sha256: `fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581`

This matches AUX-MANIFEST-10y.tsv. The same full sha will be written in the run log.

(d) SOURCES.md sha at amendment time: `9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825`, recorded next to the sha cited at lock, `f70d2903`. The file is add-only; the live sha will be re-recorded at run start in the run log.

(e) Mtime-versus-log note (review section 1): PREREG.md and the code files carry mtime 23:16 MST, later than the 22:42 PREREG lock row, and PREREG line 2 calls the mtime "authoritative". Dozens of unrelated files and PREREG-LOG backups carry the same 23:14–23:16 stamp (a box-wide touch). The current PREREG sha equals the 22:42 logged sha `6ac2bd78…`, and CODE-HASHES equals the 00:05 logged sha `f770bc55…`. The sha is authoritative, not the mtime. This note is repeated in the results.md header and the run log.

## 7. Order and scope (review condition 7)

Train first, then the single holdout, then final, through the guarded driver `code/run_phi.py`. The guard is not bypassed. If the cost rule, the fee file, or any locked file changes, the Overseer 3 clearance lapses and is not treated as still valid.

The locked writer `code/final_phi.py` is not edited. After it writes its output, the operator adds the binding report fields required by sections 1–6 of this amendment to `results.md` (DSR at N*, twin sentence, INSUFFICIENT SAMPLE wording, header lines, net R:R, paperwork notes) without changing any locked file.

## 8. Pre-run hashes collected here

| item | sha256 |
|---|---|
| APPENDIX-A-counts.json | acac984973f8266fdf84c4f941c04fe3fad71c3951f7841d202de9b926e41bfe |
| Kraken spread CSV (`data-snapshot/aux/kraken_touch_spread_2026-12-03.csv`) | fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581 |
| DSR script (`report/dsr_at_nstar.py`) | 61c7106ef7fee0f849edd189419e0ab5390f986781df877e4c1e7537139c96b2 |
