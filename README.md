**Disclaimer:** For informational and entertainment purposes only. Do your own research. Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

# Crypto research brain

A shareable, self-auditing crypto research "brain": a markdown wiki plus backtests, preregistrations, cost rules, reviews and ops scripts that a small team of AI agents can run. Unpack it, plug in your own agents, and reuse the structure (for example as the base for a stock-market brain).

It is research and paper trading only. Nothing here is financial advice, and no live trading is set up or implied. Going live, moving funds, or any new paid service needs the Owner's own approval. Results are descriptive findings from one pilot round, on the data and fee assumptions written in each page.

## Start here

1. `TEMPLATE-README.md` — what this is, the seats, how to plug in your own agents and your own name, and what was left out of this copy.
2. `HOME.md`, then `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `METHODS-CATALOG.md`.
3. `ROLES.md` — seat descriptions you can assign to your own agents.
4. `AUDIT.md` — how the brain audits itself.
5. `LICENSE` — MIT, copyright 2026 Contributors.

## Seats

Owner, Brain Architect, Lead Brain, Researcher, Secondary Researcher, Backtester, Lead Technician, and Overseers 1–3. Seat names are generic; rename them however you like. There is no trader seat until a strategy passes testing and the Owner agrees.

## What's in the folder

Wiki and indexes at the root. One page per method in `methods/`. Preregistrations, cost rules, code and result summaries in `backtests/`. Source notes, fee and venue studies and `repo-rules/` in `references/`. Also `findings/`, `strategies/`, `safety/`, `memory/`, `forward/`, `reviews/`, `raw/`, `ops/` and `scripts/`.

Raw market data, virtual environments, backups, logs and bulky dumps are not included. See `EXCLUDED.md`.

## License

MIT. See `LICENSE`.

## What's new in v1.1

- **Five calibrated pacing speeds** (`pacing-kit/FIVE-SPEEDS.md`, replacing Light/Normal/Push): **Slow** (~25–40%), **Medium Slow** (~65–80%), **Medium** (~95–99%, the default), **Medium Fast** (~96–99%), and **Fast** (~97–99%, bursts up to ~25–35%/day). Calibrated approximately from four weeks of real usage history (2× holiday-boost weeks count at ~half), all under the **99% hard stop**, switchable just by asking.
- **Staying alive & crash protection** (`STAYING-ALIVE.md`, `ops/reliability/`): 5-minute `auto_restore.py` (heartbeat + SHA-256 crontab restore + service restart), 2-hour box-replacement bootstrap routine, `MemAvailable` watchdog, single-heavy-job `flock` slot, atomic checkpoint-and-resume for multi-day backtests, and wake-packet expire-and-escalate.
- **Scrubbed research archive (DUMMY / UNVETTED EXAMPLE DATA)** (`research-archive/`, `FINDINGS.md`, `METHODS-CATALOG.md`, `WHAT-WORKS-WHEN.md`, `strategies/`, Batch 114–124 five-venue tables): included strictly as unvetted example data (never tested beyond face value, not financial advice).
- **Held-back (2024+) results summary** (`HELD-BACK-RESULTS.md`): short, clearly labeled "here's how it did" summary with zero raw 2024+ exchange data (showcase only, never research input; Stage 2 OPTC g3 and Batch 4 stress tests marked in progress).
- **Governance upgrades:** per-user lead-brain autonomy setting, one daily fix batch (`FIX-QUEUE.md`), 30-minute CEO escalation on unanswered Lead Brain questions, weekly reset audits by both CEO and CFO (`audits/`, `integrity/AUDIT-LOG.md`), and `SEND NOW` same-turn packet relay.
- **Coherence & data guards:** bad-price checks, flag every changed result, mark every money discrepancy, strict pre-2024 Block A loader, tradable-bars guard, five-venue table format (`Binance.US (spot-only)`), and CLEAN/INFO/FLAG tamper checking.

## Staying alive (in plain words)

To prevent lagging, crashes, or services staying dead after a reboot or host replacement, v1.1 ships a tested reliability kit in `ops/reliability/` (see `STAYING-ALIVE.md`): a 5-minute cron auto-restorer with heartbeat and SHA-256 crontab protection, a 2-hour bootstrap routine for full box replacements, a `MemAvailable` watchdog, a single-heavy-job `flock` lock so heavy jobs never collide, and atomic checkpoint-and-resume for multi-day backtests.

See `CHANGELOG.md` for the full list.
