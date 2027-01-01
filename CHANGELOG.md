# Changelog

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

## v1.1 (final staged draft, Jan 1, 2027 — not yet published)

Added
- **Five calibrated pacing speeds** (`pacing-kit/FIVE-SPEEDS.md`, replacing Light/Normal/Push): Speed 1 Slow (~25–40%), Speed 2 Medium Slow (~65–80%), Speed 3 Medium (~95–99%, default), Speed 4 Medium Fast (~96–99%), and Speed 5 Fast (~97–99%, 25–35%/day bursts). Calibrated from four weeks of real usage history and Batches 118–124 (with holiday 2× boost counted at ~half), all under the **99% hard stop**, switchable just by asking.
- **Reliability & "Staying alive" kit** (`STAYING-ALIVE.md`, `ops/reliability/`):
  - 5-minute `auto_restore.py` (heartbeat check, alert-once stale detection, SHA-256 crontab verification and restore, stopped-service restart, `flock` exit 75).
  - 2-hour `BOX-RESTORE-ROUTINE-TEMPLATE.md` + idempotent `restore_all.sh` for full box-replacement recovery.
  - 2-minute `watchdog.py` using `MemAvailable` (avoiding cache-reclaim false alarms).
  - `heavy_job_lock.sh` enforcing a single-heavy-job slot (prevents OOM crashes and lag).
  - `checkpoint_resume.py` atomic save-and-resume module (modeled on OPTC g3 and Batch 4 designs) with bit-exact kill-and-resume self-test.
  - `test_reliability.py` safe `/tmp`-only test suite verifying all reliability layers.
- **Scrubbed research archive labeled as dummy/unvetted example data** (`research-archive/`, `FINDINGS.md`, `METHODS-CATALOG.md`, `WHAT-WORKS-WHEN.md`, `dashboard/what-works.md`, `strategies/`, Batch 114–124 five-venue tables, compact `methods-catalog-summary.csv`, and public reference indexes) — prominently marked at the top of every results file as unvetted example data, not financial advice.
- **Held-back (2024+) results summary** (`HELD-BACK-RESULTS.md`): short, clearly labeled "here's how it did" summary with zero raw 2024+ exchange data, explicitly marked as showcase-only (not research input) and noting Stage 2 OPTC g3 & Batch 4 stress tests as in progress.
- **Governance & workflow rules from Dec 29 – Jan 1:**
  - Lead-brain autonomy as a per-user setting (default: pacing adjusted automatically, every fix queued for owner approval).
  - Daily fix batch (`FIX-QUEUE.md` sent once daily around 6 PM).
  - 30-minute CEO escalation when the owner hasn't replied to a Lead Brain question.
  - Weekly reset audit rule (`audits/README.md`, `integrity/AUDIT-LOG.md`): both CEO and CFO run full audits at reset, file reports in `audits/`, log decisions in `coherence/COHERENCE-LOG.md`, and append to `integrity/AUDIT-LOG.md`.
  - `SEND NOW` packets relayed in the same turn; expire-and-escalate (4h expiry, separate lanes, weekly stale-flag cleanup, no auto-retry).
- **Coherence & guard tools:** `coherence/`, `price-integrity/`, `efficiency/`, `ops/block-a-guard/`, `ops/window-money-guard/`, `ops/tradable-bars-guard/`, `ops/logging-helper/`, and generic `integrity/` tamper-check (CLEAN/INFO/FLAG), witness, and backup tools.

Changed
- Replaced Light/Normal/Push pacing tiers everywhere with the five calibrated speeds.
- Fixed all broken markdown links across the staged template (0 broken links).
- Removed leftover "Secondary Researcher" wording and old v1.0-only text; standardized generic seat names.
- Generalized Binance.US column label to `Binance.US (spot-only)` (no personal account status).
- Aligned Kraken Pro fee wording to actual engine fees (0.40% maker / 0.80% taker per side) and aligned `usage_speeds.py` `CAP = 99.0`.

## v1.0 (Dec 6, 2026)

First public template.
