# Fibonacci time cycles and time zones (turns at Fibonacci counts or phi multiples of prior swing duration)

- Date: 2026-12-03
- Topic: Do market turns arrive at Fibonacci day counts (13, 21, 34, 55…) or at 0.618 / 1.0 / 1.618 times the previous swing's length?
- Status: draft-for-overseer-review
- Evidence strength: **weak** (essentially untested in the literature; the one rigorous test is negative)

## Plain-English summary
"Fibonacci time zones" draw vertical lines at 1, 2, 3, 5, 8, 13, 21… bars after a chosen high or low, and say turns cluster near those lines. "Time ratios" say a correction lasts 0.618, 1.0 or 1.618 times as long as the move before it.

The problem is freedom. You choose the starting bar, and Fibonacci lines become dense as the counts grow. Some line will always sit near some turn.

## Evidence
| Source | What it shows | Class |
|---|---|---|
| Batchelor & Ramyar, "Magic numbers in the Dow," Sept 2006. https://openaccess.city.ac.uk/id/eprint/16276/1/magic%20numbers%20in%20the%20dow.pdf | Tested *time* (duration) ratios as well as price ratios between successive DJIA trends, 1915–2003, by block bootstrap. Found no more significant Fibonacci clustering than chance. | measured |
| "Predicting key reversal points through Fibonacci retracements," *Journal of Management Info* 9(3), 2022. https://doi.org/10.31580/jmi.v9i3.2638 | Reported visual agreement between Fibonacci time horizons and DJIA/DJTA reversals. I did not read the full text; per the search summary it has no random-anchor control. | claim / weak measured |
| LuxAlgo library, "Fib Time Tools" (accessed 2026-12-03). https://www.luxalgo.com/library/concept/fib-time-tools/ | Practitioner page; notes evidence is sparse once anchor freedom is considered. | claim (practitioner) |
| Trading-platform tutorials (TradingView, Investopedia) | Chart examples only. | screenshot |

Not measured: I found no peer-reviewed study of Fibonacci time zones with a random-anchor null.

## How to test
Use objective swings and compute duration ratio = duration(leg i+1) / duration(leg i). Compare the hit rate within ±7.5% of {0.618, 1, 1.618} against random multiples drawn log-uniformly from [0.4, 2.6]. For time zones, take the turn dates and test whether they fall on Fibonacci bar-counts from the prior pivot more than on random integer sets of the same density. Batch 04 ran the duration-ratio version on crypto; see `2026-12-03-phi-crypto-test.md`.

Caveat on the null: a log-uniform draw of target ratios is not density-matched to real swing-duration ratios, which pile up near 1.0. Overseer 2 showed that a density-matched null (targets drawn from the observed ratios) is not uniformly harsher. On the v1 1h holdout it gave raw p ≈ 0.055, driven by ratios near 1.0 (equal-length legs), not by phi. Phi-only targets {0.618, 1.618} gave p ≈ 0.24. v2 therefore uses a neighbour-matched test (mean hit at {0.618, 1.0, 1.618} minus neighbours {0.5, 0.8, 1.25}, ±7.5% window). That test was also null (1d neighbour-diff 0, p=0.536; 1h diff +0.002, p=0.375). Do not read a time-ratio result as a phi result if it is driven by the 1.0 bin.

## Risks
- Anchor-choice and multiple-line freedom guarantee apparent hits.
- Duration ratios on daily bars are coarse; short legs produce integer-ratio artifacts (1/2, 2/3…).
- Calendar effects (weekends, month-ends) can masquerade as cycles.
