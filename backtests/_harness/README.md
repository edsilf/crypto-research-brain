# backtests/_harness — shared four-gate harness (CB-5), written 2026-12-06 (America/Denver)
Add-only module; no locked file in any other study was touched. Python 3 + numpy + numba + scipy. Reads no data; every function takes arrays.
- hx_core.py — causal rule generators (EMA cross, Donchian stop-and-reverse on closes, TSMOM with vol targeting), bar engine (fill at next open, proportional cost per notional traded), per-trade extraction (entry/exit cost split on flips and resizes), Kraken-primary cost rule.
- hx_gates.py — frozen grids; Masters-style bar permutation; Gate 1 (in-sample excellence), Gate 2 (in-sample permutation, grid re-optimised on every permutation), Gate 3 (rolling walk-forward), Gate 4 (walk-forward permutation); circular-shift timing control.
- hx_pool.py — equal-sleeve pooled portfolio, selection-aware pooled permutation p, DSR / PBO / Holm (via r2_stats_copy.py), plateau pick, per-trade gate stats (n, win rate, t, cluster t), team gates T1-T7, pooled timing control, buy-and-hold baseline.
- r2_stats_copy.py — byte-identical copy of round2-2026-12/code/stats.py (sha 8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031).
- hx_guard.py — two-key clearance logic for any job name (16-hex review prefix).
- hx_synth.py — synthetic GARCH nulls, planted AR(1) drift, random-sign grids.
- selftest.py — 40+ synthetic checks; `--controls` adds the 200-trial controls. tests/CONTROLS-FROZEN.json, tests/calibration-log.txt, tests/selftest-results.json.
Status: harness only. No real-price run exists. The CB-5 run driver is not written or locked yet (see 2026-12-06-cb5-trend-harness/STATUS.md).
Run order for any future real run: python3 <brain-root>/ops/pretrain_clean.py <study-folder> first, then the driver (which refuses without both keys in PREREG-LOG.md).
