# Crypto Research Brain v1.1 — Release Note (Draft)

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

**Crypto Research Brain v1.1** is the final public template release. It upgrades the v1.0 multi-bot research framework with crash/lag/restart protection, five calibrated usage speeds, coherence and bad-price guards, and a scrubbed example research archive.

## Highlights

1. **Five calibrated pacing speeds (`pacing-kit/FIVE-SPEEDS.md`)** — Slow (~25–40%), Medium Slow (~65–80%), Medium (~95–99%, default), Medium Fast (~96–99%), and Fast (~97–99%, bursts up to ~25–35%/day). Calibrated from four weeks of real usage history (with 2× holiday-boost weeks counted at ~half), all under a hard **99% weekly stop**, switchable just by asking.
2. **Staying alive & crash protection (`STAYING-ALIVE.md`, `ops/reliability/`)** — 5-minute auto-restore (heartbeat + SHA-256 crontab restore + service restart), 2-hour box-replacement bootstrap routine, `MemAvailable` box watchdog, single-heavy-job `flock` slot, atomic checkpoint-and-resume for multi-day backtests, and wake-packet expire-and-escalate.
3. **Coherence, bad-price & data guards** — Strict pre-2024 Block A loader, bad-tick & tradable-bars guards, window-and-money guard (mark every money discrepancy, flag every result changed by corrected prices), five-venue comparison table ranked by $1,000 after Kraken Pro fees, and CLEAN/INFO/FLAG tamper checking.
4. **Flexible governance** — Per-user lead-brain autonomy setting, one daily fix batch for owner approval, 30-minute CEO escalation on unanswered questions, and weekly reset audits by both CEO and CFO.
5. **Scrubbed research archive (dummy / unvetted example data)** — Includes scrubbed summaries, catalog, findings, and Batch 114–124 five-venue tables, plus a short held-back (2024+) summary (`HELD-BACK-RESULTS.md`) with zero raw 2024+ exchange data. Everything in the archive is prominently labeled as unvetted example data, not trading advice.

*Note: Stage 2 OPTC g3 and Batch 4 stress tests are in progress and will be shared as a short follow-up update once complete.*
