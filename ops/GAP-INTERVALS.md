# gap_intervals.py: excluded windows for ruling R1 (GAP-RULE)

Tool: `<brain-root>/ops/gap_intervals.py` (read-only; reads `ops/INCIDENTS.csv`; writes nothing). Written 2026-12-04 by the Lead Technician. Does not touch backtest, trade, entry, exit, cost or spec code.

## What it returns
Merged, **half-open [start, end)** windows (a time `t` is excluded when `start <= t < end`), in MST, UTC and epoch seconds.
- **Pause windows, apply to every data source** (quotes, trades, depth, spread_log, fleet, macro): rows of type `vm_pause`, `watchdog_gap`, `event_loop_stall`, `box_reboot`, `data_gap`. Overlaps between detectors are merged.
- **Venue windows, apply to one venue on top of the pause windows**: `venue_stale` (feed silent while the box ran) and `stale_quotes` (resume-time keepalive rows that repeat pre-pause quotes). Pass `--venue binanceus|coinbase|kraken|gemini|bitstamp|okxus`.
- Ignored (not data holes): `target_stale`, `target_down`, `slow_fleet_run`, `missed_daily_pull`, `schedule_drift`, `script_error`, `systemd_watchdog`, `reclassification_note`.

## Commands
```
cd <brain-root>/ops
python3 gap_intervals.py                                   # all-source pause windows (table)
python3 gap_intervals.py --venue kraken --format csv       # windows to exclude for Kraken data
python3 gap_intervals.py --all-venues --format json --pad-s 2
python3 gap_intervals.py --tight --since 2026-12-04T08:00:00-07:00     # data-derived edges only (see below)
python3 gap_intervals.py --paused-between 2026-12-05T00:00:00-07:00 2026-12-06T00:00:00-07:00 --venue kraken
python3 gap_intervals.py --extend-from 2026-12-05T00:00:00-07:00 --live-seconds 86400 --venue kraken   # R1 window extension
```
Python:
```python
import sys; sys.path.insert(0, '<brain-root>/ops'); import gap_intervals as g
W = g.get_windows(venue='kraken', pad_s=2)        # [(start_epoch, end_epoch), ...]
g.in_gap(ts, W)                                   # row-level: drop quote/trade rows whose time is in a gap
g.overlaps(entry_ts, exit_ts, W)                  # trade-level: True = "opened/scored on data inside a gap" -> do not score
g.paused_seconds(a, b, W)                         # total paused time inside [a, b)
g.extend_window(a, 86400, W)                      # end epoch with exactly 86400 s of LIVE time (gaps inside the extension are skipped too)
```
Timestamps accepted: epoch seconds, datetime, or ISO string (a naive string is read as America/Denver).

## How R1 maps to the helper
- "Paused intervals excluded from scoring" -> `in_gap` / `paused_seconds` over the scoring window.
- "No trade opened or scored on data inside a gap" -> `overlaps(entry_time, exit_time, W)` with the venue's windows.
- "Forward window extended by total paused time" -> `extend_window(start, nominal_live_seconds, W)`; do not add `paused_seconds` once, because the extension itself can contain a new gap.

## Read this before relying on it
1. **Second precision.** INCIDENTS.csv stores whole seconds. Use `--pad-s 2` (or `pad_s=2`) so a row at 09:16:44.392 is not left inside a window that began at 09:16:44.
2. **Conservative by default.** The union of all detectors is used. The watchdog only knows "last heartbeat to next heartbeat" (cron every 2 min), so its edges can be up to about 2 min wider than the real silence; the window may hide up to about 15 s of genuinely live data around the edges of an episode (for example 10:20:25-10:20:40 on 2026-12-04). `--tight` removes a watchdog window when a data-derived window (pulse logger, or the backfill from the CSVs) overlaps it; use it only if the loss of those seconds matters.
3. **Pause labels.** Four episodes on 2026-12-04 (08:52-08:54, 08:57-09:16, 09:34-09:54, 10:06-10:20) are typed `event_loop_stall`/`watchdog_gap` because the clock advanced; every logger was silent at the same time, so they are windows like the rest (see the `reclassification_note` row).
4. **Venue holes are not pauses.** binanceus 09:16:44-11:15:14 and okxus 10:20:40-11:15:14 (`venue_stale`) only appear with `--venue binanceus|okxus`. Other venues were live then.
5. **Restart holes of 4-6 s** (08:31:40, 08:48:48, 11:15:09, 11:16:40 MST: Technician restarts) are below the detection threshold and not in INCIDENTS.csv; ignore 4-6 s holes at those times or add them to your own exclusion list.
6. **An episode still in progress is not yet in the file** (rows are written on resume). Re-run the helper right before scoring and again at the end of the forward window.
7. **Pre-08:31:45 stale rows.** `stale_quotes` windows cover W1 (02:56:13-02:58:52) and W2 (07:40:35-08:12:23); ruling R2 handles those rows. Kraken/gemini/bitstamp stale windows use the `until HH:MM:SS` in the row text where present, otherwise the row's own end (conservative).
8. `data_gap` rows (pulse-logger in-loop alarm) are treated as global pauses.

Tested 2026-12-04 11:2x MST on the live INCIDENTS.csv: half-open edges, merge, venue scope, `--tight`, pad, `extend_window` (live seconds in [start, end) equals the request exactly) and window clipping by `--since/--until`.
