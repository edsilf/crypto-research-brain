---
date: 2026-12-04
topic: AMENDMENT (collection-code change: pulse-logger clock-jump guard, silent-stream reconnect, venue-silence monitor; no change to what is logged while a feed is live) to PREREG-2026-12-03-backup-pulse-scaled.md and its LOGGER amendment
parent_prereg: raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md
parent_sha256: a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2
also_read_with: LOGGER bac8f95691b50d5df23eafc66fc2f18ae60911efa7ad164fa550a33828f24d5b; ruling decisions/2026-12-04-1110-lead-brain-rulings.md sha256 1aa342df920d1b328feac23fbcbcd0a299caccdcd637dcf522ab78ea6082ead5 (R1, R2)
author: Lead Technician
written: 2026-12-04 11:30 MST, AFTER the code changes below (08:31, 08:48, 11:15, 11:16 MST). Filed to satisfy ruling R2 ("pulse-logger behaviour change gets a dated amendment by the Lead Technician"). No calibration or holdout metric computed. No trade, entry, exit, sizing, cost or validation rule changed.
status: FROZEN at logging time. The parent prereg and earlier amendments are not edited.
---

# 1. What changed (file: <workspace>/backup-pulse-logger/logger.py)

| # | Live from (MST) | Change |
|---|---|---|
| a | 2026-12-04 08:31:45 (restart pid 658687) | **Clock-jump guard `clock_check()`**, called before every emit. If wall time advanced more than 10 s since the last call (VM pause, or the event loop did not run), every cached best bid/ask is dropped. Keepalive rows (chg=0, every 3 s) can then only be produced from a quote that arrived AFTER the gap. Also fixes the in-loop gap alarm (it compared a tuple, never parsed, so it never fired) and appends an ALERTS.md line per gap. |
| b | 2026-12-04 08:48:53 (restart pid 672119) | After writing ALERTS.md the guard and the in-loop alarm append one row to the permanent log ops/INCIDENTS.csv (ops/incident_log.py, flock, append-only, deduped). |
| c | 2026-12-04 11:15:13 (restart pid 704958; re-restart 11:16:45, pid 706250) | **Silent-stream reconnect.** binanceus websocket: `ping_interval=None` -> `20` (library ping/pong; a dead socket now raises and run_forever reconnects). okxus: its own text-ping task now closes the socket after 60 s with no message at all (including 'pong'), which triggers the existing reconnect. |
| d | 2026-12-04 11:16:45 | **Venue-silence monitor (monitoring only).** `status.json` gains `venue_silence_s` (monotonic seconds since the last real bbo/trade message per venue). The box watchdog (ops/box-watchdog, alert-only) reads it. Nothing in the CSV changes. |

# 2. Why
- 2026-12-03/04 host VM pauses (see ops/INCIDENTS.csv, ops/box-watchdog/INCIDENT-2026-12-04.md) froze the box for hours. On resume the old logger re-sent its cached pre-pause bid/ask as chg=0 keepalives stamped with the resume-time ts_utc. Those rows look like live, unchanged quotes but are old (upper-bound stale: a quote that truly did not change is indistinguishable). Windows W1 (02:56:13-02:58:52) and W2 (07:40:35-08:12:23) were found and flagged.
- After the guard went live a second defect surfaced that the stale rows had been masking: after a pause the binanceus and okxus websockets stay "connected" but deliver nothing (half-open) and were never reconnected. Silent: binanceus last real update 09:16:44.392 -> 11:15:14.694 MST; okxus 10:20:40.189 -> 11:15:14.231 MST (INCIDENTS.csv venue_stale rows). Change c fixes it; change d makes it visible within about 3 minutes next time.

# 3. Effect on the data (what the Backtester must assume)
1. **Absence is not "unchanged".** After a gap the first row per pair is the first genuine feed update. There are no chg=0 rows between the gap end and that first update. A pair that does not update (illiquid BONK/WIF) is simply missing until it does. Never forward-fill across an INCIDENTS gap.
2. **Rows written before 08:31:45 are untouched.** W1 and W2 still hold the stale chg=0 rows; the stale_quotes rows in ops/INCIDENTS.csv list them (binanceus 144 + 3735 rows, okxus 1032, coinbase 24 + 71, kraken 12 + 28, gemini 12 + 14, bitstamp 14). ruling R2: exclude them. They are NOT deleted.
3. **Verification of the guard (scan of every raw/quotes/<venue>/2026-12-04.csv.gz, 2026-12-04 11:0x MST):** 70 identical-value chg=0 runs after a >60 s gap exist, all before 08:31:45; **0 after**, across the 8 later gap/resume events (08:44, 08:54, 09:16, 09:21, 09:54, 10:04, 10:20, 11:02). The few chg=1 rows with prices equal to the pre-gap quote after a gap are real feed updates (e.g. a size change), not keepalives.
4. **Venue-level silences** (binanceus 09:16:44-11:15:14, okxus 10:20:40-11:15:14) are data holes for those venues only; the other four venues were live. Use `ops/gap_intervals.py --venue <v>`.
5. **Restart holes.** Each restart leaves a hole of 4-6 s in all venues (stop 08:31:40 -> start 08:31:45; 08:48:48 -> 08:48:53; 11:15:09 -> 11:15:13; 11:16:40 -> 11:16:45). They are shorter than the 10 s clock-guard threshold and are NOT in INCIDENTS.csv; treat any >3 s hole around those minutes as a restart hole.
6. **Unchanged:** CSV columns and header, file names and paths, keepalive interval (3 s), MIN_INT, trade and depth10 logging, venue list, pair list, the 15 s depth10 sampling, sizes, flags (1 = real update, 0 = keepalive, X = invalid). No signal input, cost, entry, exit or slippage rule is touched.

# 4. Backups and hashes (all in <workspace>/backup-pulse-logger/)
| file | sha256 | what it is |
|---|---|---|
| logger.py.bak-20261204 | 1e40693a0923b938b2e9423a83ab9808454fb5e6292cc673749b325be6ecbe8b | before change a (the 08:12 Backtester version, stale-keepalive bug present) |
| logger.py.bak-20261204b | 1a93af87c57e08459cbe78ad4dcc631ebe7076c0b08a5b14c75e32c309591ef6 | after a, before b |
| logger.py.bak-20261204c | 376e143a40af01b4c8ff63e4009b6a2f7d7b97389a131078ef1406bb788ab109 | after b, before c and d |
| logger.py (current) | 81b235c75bbda50b28f08aad16ee651e0193d4d1758ed52016eb90bda8403ae2 | after a, b, c, d |
Also: ops/box-watchdog/watchdog.py.bak-20261204c (adds the venue check), ops/INCIDENTS.csv.bak-20261204c (copy taken before the 11:1x rows were appended; the log itself is append-only).

# 5. How to revert
- Undo only c and d (keep the guard): `cd <workspace>/backup-pulse-logger && ./ctl.sh stop && cp -p logger.py logger.py.reverted-cd && cp -p logger.py.bak-20261204c logger.py && ./ctl.sh start`
- Undo everything (NOT recommended: brings back stale resume-time keepalives and the dead gap alarm): same, with `logger.py.bak-20261204`.
- Any revert needs a restart (4-6 s hole) and a new dated amendment. Rows already written are never edited.

# 6. Companion tools (no effect on the data)
- ops/gap_intervals.py: excluded [start,end) windows per venue from INCIDENTS.csv for ruling R1 (usage: ops/GAP-INTERVALS.md).
- ops/INCIDENTS.csv: permanent append-only incident log.
