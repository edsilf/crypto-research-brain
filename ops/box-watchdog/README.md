# box-watchdog (Technician, set up 2026-12-04)

A small box-health check that cron runs every 2 minutes. Bot turns don't drive it. It only reads,
except for writing its own files here, appending lines to `<brain-root>/ALERTS.md`
(tag `[Technician box-watchdog]`), and appending rows to `<brain-root>/ops/INCIDENTS.csv`. It never kills or restarts anything, never trades, and never
messages anyone.

## What it does on each run
1. **Heartbeat**: appends one `HB` line to `heartbeat.log` (load, MemAvailable, swap, disk % for `/` and `<workspace>`, process count, uptime).
   The log rotates at 512 KB to `heartbeat.log.1`, so at most about 1 MB is kept.
2. **Gap detection when the box comes back**: if the last heartbeat is more than 300 s old, it adds a `BOX GAP` line with the gap's start and end in MST.
   It then compares how far the wall clock moved with how far `/proc/uptime` moved, and labels the gap as one of these:
   - *VM paused/suspended by host*: the monotonic clock stopped. This is what happened on 2026-12-04.
   - *box running but cron did not run*: cron was down or the box was overloaded.
   - *rebooted/replaced*: uptime went backwards.
   A check running on a frozen box can't fire during the freeze. It reports the gap on the first run after the box resumes, within about 2 min.
3. **Logger and loop liveness/freshness**: checks each row in `targets.tsv`. A row has a process check (pidfile or pgrep), an output file whose mtime must be newer than `max_age_s`, and an optional end date.
   It writes one ALERTS line when a target goes unhealthy. When the target recovers, it writes a `RECOVERED` line to `heartbeat.log` only.
4. **Daily pull**: if `raw/research/daily/<today>/.complete` is missing after 06:10 MST, it runs `catchup-daily-pull.sh` (idempotent, max 3 tries/day); if still missing after 06:45 it writes one alert per day.

State lives in `state/state.json`. The lock is `state/watchdog.lock` (flock -n, so overlapping runs exit at once). Cron errors go to `state/cron.err`.

## Cron line (box user crontab)
```
*/2 * * * * <brain-root>/ops/box-watchdog/watchdog.sh >> <brain-root>/ops/box-watchdog/state/cron.err 2>&1 # box-watchdog (Technician 2026-12-04)
```
Cron is `/usr/sbin/cron`, started by `scripts/daily-pulls/ensure-scheduler.sh`. A box replacement wipes the
cron package. After a fresh box, run `./ensure-watchdog.sh`. It installs and starts cron if needed and adds only this line, without touching any other line.

## Disable / remove
- Pause it: `touch <brain-root>/ops/box-watchdog/DISABLED` (to resume: `rm` that file).
- Remove it: `crontab -l | grep -vF 'box-watchdog/watchdog.sh' | crontab -`. That deletes only this line.
- Stop checking one target: comment out its row in `targets.tsv`.

## Test it (without touching real state)
```
mkdir -p /tmp/wdt/state && cp targets.tsv /tmp/wdt/
python3 -c "import json,time;u=float(open('/proc/uptime').read().split()[0]);json.dump({'last_heartbeat':time.time()-1800,'last_uptime':u-30},open('/tmp/wdt/state/state.json','w'))"
WATCHDOG_DIR=/tmp/wdt WATCHDOG_ALERTS=/tmp/wdt/ALERTS.md python3 watchdog.py --simulate-only && cat /tmp/wdt/ALERTS.md
```

## Added 2026-12-04 08:40
- `check_fleet_runs`: alert-only check of paper-fleet run wall time (>900 s, or >10x median and >300 s) from `fleet_loop.log`.
- `catchup-daily-pull.sh` and the `ensure-scheduler.sh` post-hook. Change log and revert steps: `INCIDENT-2026-12-04.md`.

## Incident log (`<brain-root>/ops/INCIDENTS.csv`)
Standing rule (Lead Brain, 2026-12-04): keep a permanent log of every box freeze, pause, crash, script error or data gap.

- Header: `start,end,duration_s,type,detected_by,affected,cause,fix,notes`
- Timestamps are America/Denver ISO with offset, e.g. `2026-12-04T00:16:15-07:00`.
- **Append-only.** Rows are never rewritten or deleted. Writes are flock-guarded (`INCIDENTS.csv.lock`) so concurrent writers cannot corrupt the file. A write is skipped when the same `start,end,type,detected_by` already exists (one row per episode per detector).
- Shared helper: `<brain-root>/ops/incident_log.py` (import `append_incident`, or CLI). Override the path with `INCIDENTS_CSV` (tests only).
- Who writes:
  - `watchdog.py`: BOX GAP (`vm_pause` / `watchdog_gap` / `box_reboot`), stale or dead targets (`target_stale` / `target_down`), missed daily pull, slow fleet run.
  - `backup-pulse-logger/logger.py`: clock-gap events (`vm_pause` or `event_loop_stall`) and the in-loop quotes gap check (`data_gap`).
  - `fleet_loop.sh`: in-loop gap (`data_gap`), slow run (`slow_fleet_run`), failed run (`script_error`). The running loop still has the pre-hook code until its owner restarts it; the watchdog covers slow runs until then.
- Today's 2026-12-04 events were backfilled by Technician (detected_by `Technician backfill 2026-12-04`). See `INCIDENT-2026-12-04.md`.
- To test without touching the real file:
```
INCIDENTS_CSV=/tmp/inc.csv python3 -c "import json,time,os; os.makedirs('/tmp/wdt/state',exist_ok=True); u=float(open('/proc/uptime').read().split()[0]); json.dump({'last_heartbeat':time.time()-1800,'last_uptime':u-30},open('/tmp/wdt/state/state.json','w')); open('/tmp/wdt/targets.tsv','w').close()"
INCIDENTS_CSV=/tmp/inc.csv WATCHDOG_DIR=/tmp/wdt WATCHDOG_ALERTS=/tmp/wdt/ALERTS.md python3 watchdog.py --simulate-only && cat /tmp/inc.csv
```
Never delete a real row. If a test row ever landed in the real file, leave it and mark it in notes as `TEST - simulated, ignore` (do not do this on purpose).

## Added 2026-12-04 11:2x (Lead Brain rulings R1-R3)
- `check_venues` (alert-only): reads `<workspace>/backup-pulse-logger/status.json` `venue_silence_s`; a venue silent >180 s while the logger runs gets an ALERTS.md line and, on recovery, a `venue_stale` row in INCIDENTS.csv.
- Coin Metrics puller (R3): stopped and disabled; its `targets.tsv` row is commented out with a dated note.
- `../gap_intervals.py` (usage `../GAP-INTERVALS.md`): excluded windows for R1. `PAUSE-COUNT-2026-12-04.md`: today's pause table.
