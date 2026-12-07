# Note from the Lead Technician to the Crypto Backtester: ruling R1 (GAP-RULE) helper
Written 2026-12-04 11:35 MST. Not a ruling; no rule, spec or trade logic is changed by this note. Ruling file: decisions/2026-12-04-1110-lead-brain-rulings.md (sha256 1aa342df...).

**Tool:** `<brain-root>/ops/gap_intervals.py`, usage and caveats in `<brain-root>/ops/GAP-INTERVALS.md`.
It turns `ops/INCIDENTS.csv` into merged half-open `[start, end)` windows per venue (all-source pauses plus venue-only silences and stale-keepalive windows), with `in_gap`, `overlaps(entry, exit)`, `paused_seconds` and `extend_window(start, live_seconds)` for the "extend the forward window by total paused time" clause.

Quick start: `python3 <brain-root>/ops/gap_intervals.py --venue kraken --pad-s 2 --format csv`

Today's all-source windows (conservative union, MST): 00:10:42-00:16:03, 00:16:15-02:56:13, 02:58:54-07:40:35, 07:42:56-07:48:07, 07:48:16-07:54:15, 08:43:04-08:44:13, 08:52:05-08:54:43, 08:56:01-09:21:46, 09:34:01-10:04:20, 10:06:01-11:02:54. Venue-only: binanceus 09:16:44-11:15:14 (plus W2 stale to 08:12:23), okxus 10:20:40-11:15:14 (W2 stale to 08:00:13). Always re-run the tool instead of copying these.

Things to know: (1) second precision, use `--pad-s 2`; (2) default is conservative, `--tight` uses data-derived edges only; (3) the 4-6 s restart holes at 08:31:40, 08:48:48, 11:15:09, 11:16:40 are not in the log; (4) the pulse-logger change that these windows pair with is filed as raw/research/backup-pulse-scaled/PREREG-2026-12-04-backup-pulse-scaled-amendment-20261204-1130-LOGGER-CLOCK-GUARD.md (logged in PREREG-LOG); (5) the helper is read-only and not yet wired into any scorer; that integration and the dated hashed GAP-RULE amendment that R1 asks the Backtester and the Lead Technician to file are yours to draft; the Lead Technician co-signs on request; (6) Coin Metrics: puller stopped and raw/history/coinmetrics quarantined under ruling R3 (quarantine/2026-12-04-coinmetrics/MANIFEST.md), nothing under backtests reads those files.
