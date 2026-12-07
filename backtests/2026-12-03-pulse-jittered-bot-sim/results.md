# Results — jittered-bot simulation (spec 4)
Run: 2026-12-03T22:10:21.705876-07:00

**Hypothesis:** a timing-only MACHINE rule (CV<0.35 and metronome share>30%) flags jittered bots but not human-like flow.
**Source:** Researcher spec 4 (`raw/research/2026-12-03-pulse-backtest-specs.md`); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).
**Venue:** n/a (simulation). **cost_model:** none (no returns). **Data:** synthetic, seed 20261203, 200 trades/run, 500 runs/cell.
**Rerun:** `bash run.sh`

## Flag rate of the MACHINE rule
| process | flag rate (95% Wilson) | CV<0.35 alone | metronome>30% alone | median CV | median metronome share |
|---|---|---|---|---|---|
| bot sigma=0 (6 wallets, 0% size jitter) | 1.000 (0.992-1.000) | 1.000 | 1.000 | 0.000 | 1.000 |
| bot sigma=0.05 (6 wallets, 0% size jitter) | 1.000 (0.992-1.000) | 1.000 | 1.000 | 0.050 | 0.648 |
| bot sigma=0.15 (6 wallets, 0% size jitter) | 0.108 (0.084-0.138) | 1.000 | 0.108 | 0.151 | 0.266 |
| bot sigma=0.3 (6 wallets, 0% size jitter) | 0.000 (0.000-0.008) | 0.984 | 0.000 | 0.306 | 0.151 |
| bot sigma=0.5 (6 wallets, 0% size jitter) | 0.000 (0.000-0.008) | 0.000 | 0.000 | 0.526 | 0.101 |
| human null poisson | 0.000 (0.000-0.008) | 0.000 | 0.000 | 0.995 | 0.060 |
| human null hawkes_n0.5_2s | 0.000 (0.000-0.008) | 0.000 | 0.000 | 1.520 | 0.045 |

All 40 bot cells (5 sigma x 2 wallet counts x 4 size-jitter settings) are in `results.json`; wallets and size jitter cannot change a timing-only rule and the cells agree within sampling noise.

## Spec-4 success rule
- Minimum bot flag rate at sigma<=0.15, 6 wallets, 0-1% size jitter: 0.104 (bar >= 0.80)
- Poisson false-flag rate: 0.000 (bar <= 0.05)
- Hawkes-human false-flag rate: 0.000 (bar <= 0.05)
- Rule usable as a skip flag: **FAIL** vs spec-4 bar; evades at sigma=0.15: True

**Verdict:** FAIL against the locked spec-4 bar, pending Overseer review (not self-approved).

Notes: metronome share uses a modal-gap estimate from log-spaced bins (ratio 1.10, plan). Synthetic data only; no market calibration run (optional in spec).