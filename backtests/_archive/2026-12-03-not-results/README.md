# Archive: not results (moved 2026-12-03 23:00 MST, Amendment 4)

These files were previously left inside the four timing-test results folders under `debug_placeholder_cost/`. They are **not** the reported results. The reported results remain `backtests/2026-12-03-<test>/{results.md,results.json}`.

## What is in here

- `time-of-day/placeholder-cost/` — runs whose `cost_model.measured_at` is FAKE (22:13 and 22:23 MST).
- `time-of-day/real-cost-intermediate-2026-12-03-2228MST/` — `results_run3_premove.*`, a **real-cost** run (measured_at 2026-12-03 22:18:27 MST, file mtime 22:28:12 MST) that had been misfiled under `debug_placeholder_cost/`. The Amendment-2 final run followed at 22:29:24 MST; Amendment 3 later rewrote `results.*` the same evening. The 2026 holdout was seen in this intermediate as well.
- `funding-rate-windows/placeholder-or-fake-measured-at/` and `macro-fomc-cpi-nfp/placeholder-or-fake-measured-at/` — earlier v1 outputs with FAKE or placeholder measured_at (not the reported Amendment-2/3 results).
- `quiet-vol-breakout/real-cost-intermediate-2026-12-03-2227MST/` — `results_run2.*`. This is **not** a placeholder-cost run. It used the measured cost model (measured_at 2026-12-03 22:18:27 MST) and has file mtime **22:27:19 MST**. The final quiet-vol `results.json` has mtime **22:28:23 MST** and differs mainly in the Holm-over-4 block. The rules did not change between the two runs. The quiet-vol holdout was therefore viewed twice (22:27:19 and 22:28:23 MST), as disclosed in quiet-vol Amendment 4.

Do not reuse anything in this archive as results or as a pass/fail input.
