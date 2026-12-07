# Planned one-line comparison format (filed with the T-variant preregs)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN.
Source of the wording: RULES.md, "Timing-variant (T-variant) result wording" (the Owner via Brain Architect, 4:15 PM Dec 6, 2026) and the 16:16 MST fee-reporting line. One line per variant, real figures from the result files only, the same line on three pages: the method page, FINDINGS.md and WHAT-WORKS-WHEN.md. (WHAT-WORKS-WHEN.md is Brain Architect's file: the Backtester hands the lines to Lead Brain.)

## Template (placeholders in angle brackets; no figure below is a result)
`When we changed <the 'Change from parent' text in plain words, for example "the check from daily to weekly">, <M-xxxx> <improved from -$A to +$B | improved from $A to $B | got worse from $A to $B | did not change at $A> per $1,000 after fees (<signed difference, $D>; holdout <start> to <end>, <coins>; <n_parent> vs <n_variant> trades; before fees <$A0> vs <$B0>; paired test p = <p>, Holm-adjusted <p_h>: <significant | not significant>).`

Rules for the line:
1. $A is the PARENT's after-fee end value per $1,000 on the holdout; $B is the variant's, from the same run on the same data. Both use the Kraken-primary cost row. If the variant has fewer than 100 trades the line ends with "INSUFFICIENT SAMPLE (n = <n>)".
2. 'Improved' or 'got worse' is purely the sign of B - A. Whether it is more than noise is the paired-test clause at the end; the line never says 'edge' unless the edge bar in PREREG-TV-COMMON.md section 9 is met.
3. The line is written for every variant, pass or fail. If a figure is missing the line says 'not measured' for that figure.
4. Under the line, a four-window table (the Owner's rule a with the 2.5-year window; the variant column holds the parent's single cell, and the TA paper cells, which have no parent, compare with buy-and-hold and the matched control): 

| Window | Start (America/Denver) | Parent, $1,000 became | Variant (the parent's one cell) | Buy-and-hold, same start | First entry date |
|---|---|---:|---:|---:|---|
| 1 year | 2025-12-06 00:00 MST | <$> | <$> | <$> | <date> |
| 2.5 years | 2024-06-06 00:00 MST | <$> | <$> | <$> | <date> |
| 5 years | 2021-12-06 00:00 MST | <$> | <$> | <$> | <date> |
| 10 years | 2016-12-06 00:00 MST (or the earliest data date, written) | <$> | <$> | <$> | <date> |
All windows end at the latest closed bar (date and time written in the file); after-fee values; before-fee values in a second table; plus the five-cheapest-venues table for the same trade log ((Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed group first (Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US as a full row labelled "status per owner"); OKX US, Bitstamp and Crypto.com Exchange after, marked "the Owner's jurisdiction not confirmed"; ranked by fee; Binance.US never a gate; Kraken the only pass/fail venue).

## Layout per page
- Method page (`methods/M-xxxx-*.md`, built from `ops/methods_entries.json` under the catalog lock): one line per variant under a heading "Timing variants versus this parent".
- FINDINGS.md: one block per parent with the variant line and a pointer to the results file.
- WHAT-WORKS-WHEN.md: the same line inside the parent's row (Brain Architect edits).

## Example form with obviously fake placeholders (not a result)
"When we changed the check from daily bars to 4-hour bars, M-XXXX improved from -$X to +$Y per $1,000 after fees (+$Z; holdout ...)." This only repeats the Owner's example wording; X, Y and Z are not numbers.
