# NOTE: buy-and-hold exit cost (CB-5, dated 2026-12-06). BACKTEST ONLY.

Written 2026-12-06 18:38 MST (America/Denver; the PREREG-LOG row time governs) by Crypto Backtester. Nothing in CB-5 has been run on real prices. No controls were re-run, B is unchanged, no lock row, no key, no train, no holdout. Harness v2 (`backtests/_harness/`, CODE-HASHES sha d981747bfed07c23) was not edited and `sha256sum -c` still reads 0 failures. This note does not change a gate, a threshold or a pass/fail rule.

Cited by sha prefix: PREREG-HX-COMMON 233eae65f750, CONDITIONS-HX-COMMON-2026-12-06-O3 383794ef2245 (section 3 already named this finding; that 444 file is not edited), REPORT-SPEC 29159d5d0eb9, Overseer 3 review 79e41e2f1a2cffc1.

## 1. The bug
`hx_pool.buy_and_hold_pooled` is documented as an "equal-sleeve buy-and-hold baseline over the block: each listed coin held from its first bar of the block, one entry and one exit cost, same cost rule." The function builds a hold path of +1 over the block and passes it to `hx_core.bar_net`. `bar_net` charges `cs * |hold[k] - hold[k-1]|` only when the position changes. The path goes from 0 to 1 at the first bar and never returns to 0 inside the block, so only the entry side is charged. The missing amount on each sleeve is exactly the exit side `cs`, which should be charged on that sleeve's last bar of the block (liquidation at that close).

This is a baseline-reporting bug, not a gate bug. Team gates T1-T7, the four-gate chain, DSR, Holm, PBO and the circular-shift control do not use `buy_and_hold_pooled`.

## 2. The fix (study code only)
New file `code/cb5_bh_fix.py` (sha256 9d704f58e75ae19b4e992e7da85efa1f3efa4fa9b5317476e739efba31f5181a). `buy_and_hold_pooled_corrected` / `bh_pooled_block(..., with_exit=True)` starts from the same entry-charged series as the harness function and subtracts `cs` on each sleeve's last bar of the block. `buy_and_hold_both` returns the corrected figure, the harness entry-only figure, and the daily difference, which equals the equal-sleeve mean of `-cs` on sleeves whose last bar falls on that day (the exact exit-cost effect). The report (`code/cb5_report.py`, sha256 prefix 8d809df5a651) and the what-if (`code/cb5_whatif.py`, sha256 prefix eb86aa634bee, thin re-export of `bh_pooled_block`) use this module. The driver still stores both figures on the holdout record. Harness v2 is imported, never written.

## 3. Both figures, with a correction note
Every buy-and-hold baseline in results.md (Block A, Block B, and the what-if entry-only line) prints the corrected total return (entry and exit) beside the harness entry-only figure, followed by this sentence (constant `CORRECTION_NOTE` in `cb5_bh_fix.py`):

> Correction note: hx_pool.buy_and_hold_pooled (harness v2, not edited) charges the entry cost only, although its docstring says one entry and one exit. The corrected baseline (code/cb5_bh_fix.py) charges both. Both figures are shown; the corrected figure is the one used as the buy-and-hold comparison.

The corrected figure is the comparison used in the tables; the harness figure is shown so a reader can see the size of the fix. Neither figure is a gate.

## 4. Self-test
`PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 code/cb5_selftest_v3.py` on 2026-12-06 18:38 MST: **76 of 76 PASS** (41 of them the v2 checks re-run; the v2 file `_harness/tests/selftest-results.json` was not touched). New checks, all passing:
- N5 (kept): on a 100-bar flat series at cs = 0.01, corrected total return = 0.99 x 0.99 - 1, entry-only = -1%, and the harness function matches entry-only.
- N5b: on a 5-bar synthetic series at the rule cost per side 0.00828414, the corrected total return equals a hand-computed product with both costs (opens 100, 102, 101, 104, 108; closes 102, 101, 104, 108, 110). Hand and function both give 0.08219191618586574.
- N5c: on that same series, the corrected daily series minus the harness daily series equals the exact exit-cost effect: zeros on every bar except the last, which is -0.00828414.
- N5d: the same daily identity holds on the multi-coin synthetic set (staggered last bars).
- N5e: `WI.bh_pooled_block` (what-if re-export) matches `BH.buy_and_hold_pooled_corrected`.
- P4 now also requires the correction note in the generated results.md.

Results file: `controls-v3/selftest-v3-1838.json`, sha256 e3d4fdcb115aa7ae90f6432f0c6486fc7a374407ae59ae07395dbc0ca64f2d9b. No `__pycache__` was left under `_harness/` or the study's `code/`.

## 5. Which earlier results used `hx_pool.buy_and_hold_pooled` as a baseline
A search of the brain (every import of `hx_pool` and every call of `buy_and_hold_pooled`, excluding `.bak` files) found these only:

- `backtests/_harness/hx_pool.py`: the function itself.
- `backtests/_harness/selftest.py` check E6: calls it on synthetic coins (Block B) and only asserts `bh["days"] > 0`. It is not a published baseline and is not used to pass or fail a gate. The v2 control run (R3, R3b, R4) does not call this function at all (it only runs `four_gates` on one synthetic series). Locked v2 files were not edited.
- The CB-5 study files listed above, plus the conditions file 383794ef2245, which already described the bug. CB-5 has no train or holdout results yet, so no locked CB-5 result was changed.

No other study imports `hx_pool` or calls `buy_and_hold_pooled`. There is therefore no earlier published result whose buy-and-hold baseline needs a restatement from this bug. Locked results were not edited.

Size of the effect, computed only on synthetic series (cheap, no real price read):
- 5-bar hand case, cs = 0.00828414: corrected total return 0.08219191618586574 vs harness 0.09106612352941212, difference -0.00887420734354638 (the last-bar daily effect is exactly -cs; the difference in compounded total return is larger than cs because the exit is applied after earlier gains).
- v2 self-test E6 coins (seed 5, cost per side 0.0082124, the 4.248 bps example used in v2): Block A corrected 1.4734708959 vs harness 1.5132168653, difference -0.0397459694, ending equity lower by 1.58147791%; Block B corrected 0.6855272741 vs harness 0.7028806644, difference -0.0173533903, ending equity lower by 1.01906086%. The ending-equity effect is larger than one cs because the four sleeves have different last bars, so four exit charges fall on different days and compound.
- Study self-test `synth_coins()` (not a published result): Block A difference -0.2304830500 on a 26.86 vs 27.09 total return (ending equity lower by 0.82052399%); Block B difference -0.0073016984 (ending equity lower by 0.81506165%).

On a single sleeve whose last day is the block's last day, the ending-equity factor is (1 + R_last - cs) / (1 + R_last), about one cost-per-side (~0.83% at the CB-5 rule cost) when R_last is small.
