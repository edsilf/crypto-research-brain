**Disclaimer:** For informational and entertainment purposes only. Do your own research. Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

# Crypto research brain — shareable template

This is a sanitized copy of a working crypto market research "brain": a markdown wiki plus the backtests, preregistrations, cost rules, reviews and ops scripts that a small team of AI agents built and audited around it. It was exported on 2026-12-06 so another person can plug in their own agents and reuse the structure, for example as the base for a stock-market or other research brain.

## What the brain is

- A wiki (`HOME.md`, `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `WHAT-WORKS-WHEN.md`, `ROLES.md`, `AUDIT.md`, `EXPORT-README.md`) that holds the standing rules, the dated decision log, what was learned, which strategies worked and under which conditions, and how the brain audits itself.
- A methods catalog (`METHODS-CATALOG.md`, `methods-catalog.csv`, one page per method in `methods/`). Every testable idea is logged in `references/SOURCES.md` before a preregistration or test.
- `backtests/` — preregistrations, cost rules, code, and result summaries. Every result is shown before and after fees and across venues.
- `references/` — source notes, fee and venue studies, terms checks and `repo-rules/` (read the matching rule before writing code that uses a library).
- `findings/`, `strategies/`, `safety/`, `memory/`, `forward/`, `reviews/`, `raw/` (research notes and overseer reviews), `ops/` (checkers, checkpoints, incident log), `scripts/` (daily pulls).

Rules that carry the design: add-only files (never overwrite, move or truncate; back up before an append), preregister before testing, results always net of fees, one dated line per decision, and a periodic "brain audit" that checks the rules, indexes and decisions all match and that the brain is exportable.

## Seats

| Seat | Role |
|---|---|
| Owner | The human. Approves anything live, any spend, and any new sign-up. |
| Brain Architect | Top seat across brains ("CEO" style). Owns structure, audits brains, enforces the usage stop. |
| Lead Brain | Heads this brain ("CFO" style). Collects results, brings questions to the Owner, may audit everything in the brain. |
| Researcher | Finds and documents strategies; logs sources before any test. |
| Secondary Researcher | Same work, paused unless the Lead Brain needs it. |
| Backtester | Runs preregistered tests. |
| Lead Technician | Keeps ops healthy, audits when the Lead Brain asks. |
| Overseer 1–3 | Independent reviewers. Overseer 3 is the routine reviewer; 1 and 2 are reserved for going-live decisions. |

Seat names are generic. Rename "Lead Brain" (for example "Finance Overlord") and "Brain Architect" however you like. There is no trader seat until a strategy passes testing and the Owner agrees.

## How to plug in your own agents and your own name

1. Pick a folder and unpack there. Resolve the path placeholders used in scripts and docs: `<brain-root>` (this folder), `<workspace>`, `<brains>`, `<exports>` and `<home>`. For the brain root, run `grep -rl '<brain-root>' . | xargs sed -i "s|<brain-root>|$PWD|g"` and edit the others to match your layout.
2. Search for "the Owner" and replace it with your name. Search for "Lead Brain" and "Brain Architect" if you renamed those seats, and for "venue status per owner" / "(per owner)" and fill in your own venue and account facts.
3. Point each seat at one agent and give that agent its seat description in `ROLES.md`. Keep the rule that only the Lead Brain talks to the Owner.
4. Put your own contact string in the `User-Agent` of the fetch scripts (the SEC EDGAR fetchers need a real contact), your own jurisdiction in the venue lists (venue pages that say "jurisdiction" were written for the original Owner's location), and your own keys in a private file outside the brain. Any key shows as `[set your own key]`. No key is included; Helius, if you use it, needs your own free key.
5. Tunable settings live only in `parameters.md`. The timezone used for day boundaries in the backtest code is `America/Denver`; change it if you want a different day boundary.
6. Re-pull data with `scripts/daily-pulls/` and the `fetch_*.py` scripts in each backtest folder. Raw data is not included.
7. Run the audit in `AUDIT.md` once to check your copy.

## What was removed from this copy

- Owner identity: names, handles, location, jurisdiction, accounts and venue-status notes, trading habits, personal finances, contact details, private-folder references and any study material the Owner bought (book titles stay only as public citations).
- Bot persona names and agent ids. Seat names are kept.
- Absolute machine paths (now `<brain-root>/…` style placeholders).
- Keys, tokens and secret-file references.
- Not copied because of size or type: raw market data and trade dumps, parquet/zip/gz/jsonl data, virtual environments, caches, `__pycache__`, logs, `*.bak*`/`*.copy` backups and the `backups/` folder, ALERTS files, usage and team-wake logs, third-party tool clones (`tools-review/`), the quarantined data folder, web page dumps (html/htm), images and PDFs other than generated result charts, and any file over 20 MB. See `EXCLUDED.md`.
- Because of these exclusions some cross-links (for example to `ALERTS.md`, backups, raw data folders) point to files that are not here.
- Third-party public people and handles that appear as research citations are kept (for example a cited researcher's name as "D. Winter", and public X handles without the "@").

Starting points: `HOME.md`, then `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `METHODS-CATALOG.md`, `references/SOURCES.md`, `references/repo-rules/INDEX.md`.


## Five calibrated speeds & Staying alive (v1.1)

- See `pacing-kit/FIVE-SPEEDS.md` for the five calibrated pacing speeds (Slow, Medium Slow, Medium [default], Medium Fast, Fast), all under the 99% hard stop.
- See `STAYING-ALIVE.md` and `ops/reliability/` for crash, lag, and restart protection.
- See `research-archive/README.md` for the scrubbed example research archive (labeled as dummy / unvetted example data).
