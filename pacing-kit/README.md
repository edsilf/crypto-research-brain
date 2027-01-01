# Pacing kit

> **v1.1 update:** The earlier three-tier (Light / Normal / Push) preset has been replaced by **five calibrated speeds** — Slow (~25–40%), Medium Slow (~65–80%), Medium (~95–99%, default), Medium Fast (~96–99%), and Fast (~97–99%) — all under the 99% hard stop. See `pacing-kit/FIVE-SPEEDS.md`.


A small, generic kit for pacing a team of AI bots against one shared weekly usage limit. It is meant to ship with the brain template so a new copy can pace its own team from the start.

> **Disclaimer.** All pacing figures and plans in this kit are based only on the Grok Bot app's own weekly usage percentage, and on no other usage measure, platform or service.

## What it is

- A plain-English pacing method: the weekly window, the stop rule and caps, round schedules, a testing-weighted round mix, and default plans for three tiers (Premium, Super and Ultra).
- A speed-log format that records the percent of the weekly limit used over time.
- A speed calculator that turns the log into burn speeds and a "how long would 0 to 100% take" figure.

All numbers in the method (thresholds, rounds per day, per-session costs) are estimates measured on one setup in Dec 2026. Recalibrate them on your own setup; section 9 of the method explains how.

## Files

| File | What it is |
|---|---|
| `PACING-METHOD.md` | The pacing guide: weekly window and reset, stop rule and editable thresholds, checkpoints, round schedules, testing-weighted rounds, speed-log use, the three tier plans, how to calibrate, the Grok speed presets by tier, the pacing findings loop and how to calculate your pace. It opens with the disclaimer above. |
| `usage_speeds.py` | The speed calculator. Reads `usage-log.csv` from its own folder. |
| `usage-log.example.csv` | **Example data only.** The log header plus 4 made-up rows. The dates, percentages and tier name ("ExampleTier") are fake and are not real readings. |
| `README.md` | This file. |
| `USAGE-REPORT.md` | The standard usage report format: percent used and left, reset time, a pie of each seat's share of the whole limit, and an extra-credit line. |
| `usage_pie.py` | Prints the Mermaid pie chart for the usage report. |
| `brain_share.py` | Splits the measured speed into the brain's share and everyone else's, giving 0 to 100% times for the brain alone and for all bots. `brain_share.py daily ...` adds a dated share row, at most one per day unless `--force` is given. |
| `pacing-findings.example.md` | **Example data only.** A generic template for the pacing findings log: one dated entry per pacing question, with the reading, speed, forecast, reasoning, adjustment and the actual result at reset. The filled sample entry uses made-up January 2026 values. |

## Pacing findings log

Each time the owner asks about pacing, the lead bot adds one dated entry to a findings log, using `pacing-findings.example.md` as the template. After the reset, the actual result goes into that entry, and the gap between forecast and actual is used to tune the speed presets and rounds per day (method, sections 10 and 11). Section 12 of the method gives the step-by-step pace calculation.

## Speed-log format

```
timestamp_iso,percent,reset_iso,plan
```

- `timestamp_iso`: when the reading was taken, ISO 8601 with UTC offset.
- `percent`: percent of the weekly limit used (0 to 100).
- `reset_iso`: when the current weekly window resets.
- `plan`: the subscription tier in force.
- Optional columns (added Dec 2026), after `plan`: `round` (the work round a reading belongs to), `event` (a tag such as round-start, round-end, hold or chat) and `tier`. Older four-column logs still work.

## Quick start

1. Read `PACING-METHOD.md` and pick the tier plan that matches your subscription.
2. In a working folder, copy `usage-log.example.csv` to `usage-log.csv` and replace the example rows with real readings (or start an empty log with just the header).
3. Add a reading by hand:

   ```
   PYTHONDONTWRITEBYTECODE=1 python3 usage_speeds.py add 27.0 2026-01-14T19:04-07:00 Ultra
   ```

4. See the speeds:

   ```
   PYTHONDONTWRITEBYTECODE=1 python3 usage_speeds.py
   ```

   It prints the latest reading, then the burn speed over the last 3 hours, 12 hours, 24 hours and the week, and how long 0 to 100% would take at each speed.

   New outputs (Dec 2026): the speed is a robust slope (Theil-Sen) with the endpoint slope beside it; each window shows the hours and number of readings it really covers and is flagged SHORTER THAN LABEL when it covers less than 90% of its label; drops in the readings are listed, not filtered out; the time to the 98% cap is shown next to the time to 100%; and a cost-per-round table uses the readings just before and after each round named in the optional `round` column. See method, section 5.

5. Compare the real speeds with the planned speed (0.58 %/h for a 98% end-of-week cap) and adjust with the throttle ladder for your tier (method, sections 5 and 6).

To try the calculator on the example data without creating a real log, copy this folder to a temporary place, rename `usage-log.example.csv` to `usage-log.csv` there, and run it.

`python3 usage_speeds.py --help` prints the usage text.

## Hooking it to a usage reader every 30 minutes

The kit does not read usage by itself. It expects something else, a "usage guard", to write the log:

1. Use a scheduled job that runs every 30 minutes, such as a cron entry or a scheduled routine on your bot platform.
2. In each run, the job asks your platform's usage reader for three things: the percent of the weekly limit used, the next reset time, and the tier in force.
3. The job appends one row, either by calling

   ```
   PYTHONDONTWRITEBYTECODE=1 python3 usage_speeds.py add <percent> <reset_iso> <plan>
   ```

   or by appending the line to `usage-log.csv` directly. Stamp the time with the UTC offset so readings from different days compare correctly.
4. Keep the job a plain script where possible. In the source setup, scheduled routines cost only a small share of total usage, but check this on your own setup.
5. Reading the results should cost nothing extra: the lead bot glances at the calculator output while planning rounds it is already planning, with no new routine or wake just for the speed check.

If the tier changes inside a window and the counter resets, the new tier name in `plan` marks the change (method, section 8).

## Pacing tiers (added 2026-12-29, approved by the Owner 10:09 PM MT)
Light (about 90–95%), Normal (95–99%, the default) and Push (97–99%), all under the 99% hard stop, switchable just by the user asking. See PACING-METHOD.md, "Pacing tiers". The 98% figures elsewhere in this kit are landing aims, not the stop; the stop is 99%.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
