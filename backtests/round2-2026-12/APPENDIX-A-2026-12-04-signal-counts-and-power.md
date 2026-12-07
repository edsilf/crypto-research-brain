# APPENDIX A to PREREG-round2-2026-12-04.md: TRAIN signal counts, power flags, compute estimates
STATUS: DRAFT pending Overseer 3 + Lead Brain review, NOT RUN (no backtest, no outcome statistic). Written 2026-12-04 13:08 MST (America/Denver, box clock), AFTER the master (sha256 2041b0eb...739d), the four variant files and Amendment 1 were hashed and logged, so counting could not change a rule. Does not edit any hashed file.

## What was and was not computed
- Computed: entry-condition signal counts on the TRAIN block (2022-01-01 .. 2025-06-30, fill before 2025-07-01 00:00 UTC) with the frozen parameters: phi flags and sine-direction sign, confirmed ATR-zigzag up-legs and 0.618 limit-order fills (touch before cancel or expiry, no stop/target outcome), candle bursts and pulse-buys, S1 entry conditions and 4h burst veto membership. No return, P&L, stop or target outcome, t-stat or any other outcome statistic was computed or read. The HOLDOUT was not counted; expected holdout n is 0.408 x the train count only.
- The only existing-results file touched: S1_combined_pf_trades.csv, columns sym and entry_mst only (entry dates), which motivated Amendment 1 (disclosed there). The earlier planned P-veto estimate from that list (1,281 train entries, 114 would-be vetoed) is superseded.
- No parameter was changed after seeing a count. Every flag below follows from the written rule.

## Variant counts (TRAIN)
| variant | raw entry signals (train, after eligibility, declustering) | UPPER (post-cooldown spacing, no cap) | LOWER approx. (cap 5, every position runs to max hold) | expected holdout n (0.408 x UPPER / x LOWER) | flag (rule: UPPER < 245 = UNDERPOWERED-CONFIRMED; LOWER < 245 <= UPPER = AT-RISK) |
|---|---|---|---|---|---|
| W-4h | 382 | 382 | 267 | 156 / 109 | ok |
| W-1d | 55 | 55 | 39 | 22 / 16 | UNDERPOWERED-CONFIRMED |
| W-1w | 47 | 47 | 25 | 19 / 10 | UNDERPOWERED-CONFIRMED |
| F-4h | 1212 | 1210 | 662 | 494 / 270 | ok |
| F-1d | 179 | 178 | 111 | 73 / 45 | UNDERPOWERED-CONFIRMED |
| F-1w | 16 | 16 | 15 | 6 / 6 | UNDERPOWERED-CONFIRMED |
| P-4h | 2756 | 2566 | 859 | 1047 / 350 | ok |
| P-1d | 446 | 380 | 147 | 155 / 60 | AT-RISK |

P-veto (Amendment 1, S1 entry signals, conditions only): S1 signals UPPER 34428, LOWER (48 h spacing per coin) 8852; would be vetoed by the 3-closed-4h-bar BURST rule: UPPER 4662, LOWER 636 (approximate; S1 signal logic mirrored from lookback.py, parity check still owed per Amendment 1 item 3). Both bounds exceed 100 vetoed trades, so P-veto is NOT flagged underpowered on the train count; expected holdout vetoed about 0.408 x LOWER = 259 (at least 100 only if the vetoed share holds).

## Power flags (rule: expected train trades < about 245)
- UNDERPOWERED-CONFIRMED (UPPER < 245): W-1d, W-1w, F-1d, F-1w. Cause: slow bars (daily and weekly), a 128-bar or 64-bar warm-up that removes the newer coins, flags that need two spectral peaks near 1.618 (W), and a Fib setup that needs a confirmed leg plus an uncrossed 0.618 level plus an unbroken order (F). Expected holdout n is far below 100 for each, so their verdict will be "insufficient sample" unless the uncapped signal-level secondary is used descriptively.
- AT-RISK (LOWER < 245 <= UPPER): P-1d (the cap of 5 with 20-day holds could push it under 245; it clears 245 only if trades exit early).
- Not flagged: W-4h, F-4h, P-4h, P-veto. Note the holdout counts must still reach 100 in the single holdout run; the LOWER-bound holdout expectations are W-4h about 109, F-4h about 270, P-4h about 351.
- Forward-only (flagged by construction, no historical count): B1, B3 (B3 also underpowered per Overseer 3).
- No review item was dropped for lack of signal counts: counting signals is not outcome peeking, so the estimate was made.

## Compute-time estimates (ESTIMATES, not measurements; 8 cores, 15 GB on this box)
- Measured: signal generation and counting for all variants = 0m7.383s wall (W 2.5 s, F 2.0 s, P 0.8 s, S1/veto 1.3 s).
- Control books are the cost driver: 1,000 draws per control per variant per block = W 3 controls, F 3 controls, P entries 4 controls, P-veto 1 shifted-veto control; about 54,000 book-runs across both blocks. Assumed 0.1 to 0.4 s per event-driven book-run on precomputed signals.
- Idea W (3 variants, about 18,000 control runs plus 24 main runs): 0.5 to 2 h single-core; F (about 18,000 runs, extra for limit-order fill scans per placebo level): 1 to 4 h; P entries (about 16,000 runs): 0.5 to 2 h; P-veto (2,000 shifted runs, 10,000 label permutations, S1 signal-level run, parity check): 0.2 to 0.5 h; statistics (bootstrap 10,000 per variant per block, DSR, PBO over 12,870 splits): under 0.3 h.
- Whole round single-core: about 2.5 to 8.5 h; with 8 workers about 0.4 to 1.5 h, plus engine writing and the parity check (not included). Free data only; no network calls are needed once the snapshot exists; no Firecrawl.

## Hashes
| file | sha256 |
|---|---|
| code/common.py | 2a3929ef2ca86cecb5f43941850a5741f9b3f01c1026565b7f08f8bc0bc90f82 |
| code/controls_stub.py | 59b93bd8159f2712d2cdba9b3ef9295d0c8cfb9369c70e1b72e87e31b4d8b6c4 |
| code/count_signals.py | 007b56a3637eed75b4090f78f1c60a4e248ec35b6f3c647839e87d0464a1d16d |
| code/engine_stub.py | a7424e1b629d7360ccfdff4724b60b3009981e97f969c49ffe29e78df072eecb |
| code/inventory.py | aa3108e7950c2613bb797c10a94dda3db720cf00390733b3a62de864742c814a |
| code/make_snapshot.py | e4817678613fd70a484a0d9a815065b9487c5d4f2c99be248c4a464408e9f51b |
| code/signals.py | 0fce18b7e27b3b75e76f442daa95b710ebdf91e9029a74077cebbd400c631dba |
| code/stats_stub.py | 1e7845fb0b57cc3183e7829145f0fdf4338c30c9976c526838ee2ee199b0d797 |
| COUNTS-train-entries-F-1d.csv | 67ef87f85489c812f2af951e13b47c17149af320a5b585922a3325af21ef3786 |
| COUNTS-train-entries-F-1w.csv | 5bf4f3f07cfe0cb9e6025ea37a941f3a692a629d3dbe6bcc60f9e90470268cc5 |
| COUNTS-train-entries-F-4h.csv | 5b0440b7a552e5f3e39164b3d6ba38812cd9cf2b26fea5dccf29101992d4962b |
| COUNTS-train-entries-P-1d.csv | b79689eb1295de03aff83588944cb0c083895c1344dbc66e8340e51d6c2e46e2 |
| COUNTS-train-entries-P-4h.csv | f174e39fc51d8e7954aae43606791cf2e643fcd5e5fb17d576314a795aa04c52 |
| COUNTS-train-entries-W-1d.csv | 2ba640a8750facee974eee49d816042f17f6b356b6e392524e19e6f9295c595e |
| COUNTS-train-entries-W-1w.csv | cdb85c619d55c266aa895b266270c048b81dbcf529859632e3b3d95dd793e5d2 |
| COUNTS-train-entries-W-4h.csv | b509cd9038a528c3e64e2991c247ffaf81ea586dbea2b232bd2a62468f48f922 |
| COUNTS-train-veto.json | e4f388d58ac5c68f2bbfdc28046f21f4f495fa887360f2d069ec4e138d46b1a0 |
| COUNTS-train.tsv | 26f318770e0f956c8a1d8444e64091d0ea1affb2599f7dfd35fead78539a1bb7 |
