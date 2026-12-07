# M-0055 Jittered bot simulation

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This is a simulation, not a market backtest: it asks whether a gap-or-bot timing flag still works when bots slightly randomize their timing. The idea is to see if the flag is fragile once bots stop being perfectly regular. In the locked simulation the rule evaded the flag at a modest jitter setting. There are no market returns here, so this does not say how a real trading book would have done; it only suggests the flag was not robust in that synthetic test.

| Field | Detail |
|---|---|
| Also known as | pulse-jittered-bot-sim |
| What it is | Simulation of whether a gap/bot flag still works when bots jitter their timing. |
| Where the idea came from | Pulse gap-filter robustness. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | Dec 3, 2026 (spec in folder) |
| Run dates | Dec 3, 2026 (synthetic; seed 20261203) |
| PREREG file(s) | backtests/2026-12-03-pulse-jittered-bot-sim/ (plan in folder) |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** simulation (no market returns)
- **In plain words:** FAIL against the locked spec-4 bar, pending Overseer review (not self-approved). Synthetic only: 200 trades/run, 500 runs/cell; no returns. The rule evaded the flag at sigma=0.15.
- **On disk now (backtests/2026-12-03-pulse-jittered-bot-sim):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-pulse-jittered-bot-sim/results.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-pulse-jittered-bot-sim/results.md</summary>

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


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0055.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because it is a simulation of bot timing, with no fills to price.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested as a simulation of bot timing patterns; there is no price-based $1,000 book

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0055.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because this is a simulation of bot timing patterns, not trades on a price series.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 22:09 | PREREG-LOG row | `backtests/PREREG-LOG.md#L24` | 2026-12-03-pulse-jittered-bot-sim (sha 45f98ea15d9d) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/ledger_row.txt` | mentions 1 line(s): L1; e.g. “/ 2026-12-03 / pulse-jittered-bot-sim (spec 4) / 2026-12-03-pulse-jittered-bot-sim / synthetic (seed 20261203)” |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-pulse-jittered-bot-sim/results.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-pulse-jittered-bot-sim/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/run_jitter_sim.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-jittered-bot-sim/test_plan.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L6; e.g. “- pulse-jittered-bot-sim: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L11; e.g. “/ 4 / Jittered-bot simulation (spec 4) / RUN `2026-12-03-pulse-jittered-bot-sim` / none (simulation) / yes /” |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | mentions 1 line(s): L6; e.g. “/ Jittered-bot simulation (spec 4) / DONE (M-0055, FAIL vs spec-4 bar; evades at sigma 0.15) / results.md/json” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 1 line(s): L241; e.g. “### M-0055 Jittered bot simulation” |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L9; e.g. “/ 2026-12-03 / pulse-jittered-bot-sim (spec 4) / 2026-12-03-pulse-jittered-bot-sim / synthetic (seed 20261203)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1304; e.g. “`2026-12-03-b07-15m-reversal`, `b07-_batch`, `b07-coinbase-premium`, `b07-ethbtc-rotation`, `b07-fear-greed`, ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L96, L605; e.g. “/ M-0055 / Jittered bot simulation / tested; simulation (no market returns) / FAIL against the locked spec-4 b” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L123; e.g. “/ M-0055 / Jittered bot simulation / tested / tested as a simulation of bot timing patterns; there is no price” |

Trail size: 25 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: FINDINGS.md section ×1; Idea / reference note ×1; PREREG / plan ×1; PREREG-LOG row ×1; Results ×3; Study file ×18.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
