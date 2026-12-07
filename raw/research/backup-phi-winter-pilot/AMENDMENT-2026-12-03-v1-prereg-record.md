# Amendment to PREREG.md (v1 pilot): honest record and corrections
- Written: 2026-12-03 22:05 MST, by Backup Crypto Researcher, after Crypto Overseer 3's review (raw/reviews/overseer-3/2026-12-03-backup-batch-phi-winter-review.md).
- PREREG.md is NOT edited by this amendment. Its sha256 now (2026-12-03 22:05:34 MST): `1c6caaf2023f0cf4f5d3b164d4627321b9acac9af107dd77bb5f68a664729f88`, file mtime 2026-12-03 21:57:50 MST.
- PREREG.md was **not hashed when it was written**, and it **was edited after results existed**. No copy of the original 21:52 text is kept, so its content at 21:52 cannot be proven.

## Timeline (box time, America/Denver; from file mtimes and my own command log)
| Time | Event |
|---|---|
| 21:52:41 | PREREG.md first written (sections 1-10 and the success rule). |
| 21:52:41-21:53:10 | Same command block: one wording edit (a time label "~21:58" corrected to "21:52"), then pilot.py written. |
| 21:53:10-21:53:13 | First run: results.json, run.log, trades_*.csv. That run also produced the phi-variant result phi_n = 0 (the flag never fired, so there was no hit rate). |
| ~21:53:15-21:53:40 | I counted the bin-ratio values (BTC 3/2 = 2,232 of 3,956 days). No return statistics in this step. |
| ~21:53:41 | "Deviation 1" appended to PREREG.md and phi_v2.py written, in one command. |
| 21:53:44 | results_phi_v2.json / run_phi_v2.log written: phi v2 hit rates, which are outcome-based. |
| 21:57:50 | PREREG.md edited again **after all results**: the count in Deviation 1 changed from "3,957" to "3,956" (a typo fix). README.md written. |

## Corrections
1. **Deviation 1 timing.** PREREG.md says "added 21:56 MST … before looking at any phi-variant return statistic." The "21:56" label is wrong; I wrote it from memory, not from a clock. Deviation 1 was appended at about 21:53:41, about 3 s before the phi v2 results were written at 21:53:44. It was written after the first run, so after the main-rule results and the phi_n = 0 result existed, but before any phi v2 hit rate existed. The PREREG.md text was then edited again at 21:57:50, after the v2 results (the 3,957 → 3,956 typo).
2. **Not covered by the original prereg:** the v2 choices (non-adjacent peaks, parabolic interpolation, hit rate on overlapping days as the statistic).
3. **Phi v2 is descriptive only.** "Share of 43 placebo targets as good or better" (0.465 holdout) is not a p-value. The target windows overlap one another and the days overlap in time. It supports only "no phi-specific effect detected."
4. **The rule as coded:** 54 of 57 trades had H = 50, the clip ceiling; the other 3 had H = 33. On 78.6% of pooled days (7,390 of 9,406), the dominant period was exactly 100 days, the band edge (FFT bin k = 2). So v1 mostly tested "extend the slow drift component and hold 50 days." Verified by me from trades_*.csv and a re-run of the signal code. Same figures as Overseer 3's.
5. **Costs:** the v1 base cost of 0.70% was the Kraken-based batch-04 figure. The Owner trades on a spot venue (per owner). v2 uses Binance.US costs (see PREREG_v2).
6. v1 shorted, which is not possible on Binance.US spot, and had no stop. v2 makes long-only primary and adds a stop version.

From now on, every prereg is hashed and logged in `prereg_hashes.log` before running, and is never edited. Changes go in dated amendment files.
