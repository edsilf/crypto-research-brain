# Crypto research brain — export and mirror guide

A self-contained guide for handing this folder to another AI (Claude, ChatGPT, or a later Grok bot) or for copying its structure into a stock-market brain. Last checked 2026-12-06, America/Denver (MST).

## What this is

The Owner (goes by the Owner) runs a financial research firm of Grok bots. This folder, `<brain-root>`, is the crypto research brain: a wiki plus the team's live research, backtests, rulings and ops.

It is research and paper only. Real trades, moving funds, or going live need the Owner's own approval. Bots never trade, post, or confirm a purchase.

Everything through the Owner's Ultra upgrade on 2026-12-06 counts as the pilot round. The next round includes trying recurring buys, still under the same approval rule.

## How to read it (load these first)

1. This file (`EXPORT-README.md`) and `HOME.md`
2. `RULES.md` — standing rules (append-only; later dated lines update earlier ones)
3. `decisions.md` — dated log of the Owner's decisions (read the latest entries)
4. `parameters.md` — tunable settings (the only place those live)
5. `FINDINGS.md` — what has been learned; start with Big picture, Conclusions, and Controls
6. `METHODS-CATALOG.md` and `methods-catalog.csv` — the method index (one file per method in `methods/`)
7. `references/SOURCES.md` — every testable idea is logged here before a prereg or test
8. `ops/RESUME-CHECKPOINT.md` — current work and where a stopped job should resume
9. `references/repo-rules/INDEX.md` — read the matching rule before writing code that uses a library

Then go to the study or result file named in the catalog. Do not invent prices, volumes, or other numbers. If it was not measured, write `not measured`.

## Folder map

Top-level files:

- `HOME.md` — wiki index and starting points
- `RULES.md` — standing rules
- `decisions.md` — wiki-level decision log
- `parameters.md` — tunable settings and their change log
- `FINDINGS.md` — what worked and what didn't, with charts
- `METHODS-CATALOG.md` / `methods-catalog.csv` / `methods.md` — method index
- `DATA-INDEX.md` — where data lives
- `ALERTS.md` — stale quotes, box gaps, catalog-checker flags
- `paper-fleet.md` — pointer to the paper-trading fleet
- `usage-pace-log.csv`, `usage-pace-notes.md`, `usage-alert-state.json` — Grok usage pace
- `EXPORT-README.md` — this guide

Top-level folders:

- `pacing-kit/` — generic usage-pacing kit for the v1.1 template: three tier plans (Premium, Super, Ultra) and the speed presets. Files: `PACING-METHOD.md` (the pacing guide), `README.md`, `usage_speeds.py` (speed calculator), `usage-log.example.csv` (speed-log format, example data), `brain_share.py` (brain-only vs all-bots split), `USAGE-REPORT.md` (standard usage report format), `usage_pie.py` (pie chart for the report) and `pacing-findings.example.md` (pacing findings log template, example data)
- `assets/` — one wiki page per market area (BTC, ETH, SOL, ETFs, crypto stocks, memecoins)
- `strategies/` — status levels and stub pages for ranked ideas
- `methods/` — one file per method ID, with results and a research trail
- `backtests/` — preregs, cost rules, runs, results and charts
- `findings/` — market-regime splits, fee charts and archives
- `references/` — `SOURCES.md`, fees, venue studies, repo rules, public write-ups of the study-guide strategies
- `decisions/` — Lead Brain's written approvals and dated rulings (separate from `decisions.md`)
- `dashboard/` — `what-works.md` ledger and paper-fleet views
- `safety/` — risk limits and defensive checks
- `memory/` — loss memory (pattern tags; the gate may only skip a new paper trade)
- `forward/` — forward paper tracking
- `reviews/` — overseer queues
- `raw/` — research notes, overseer reviews, quotes, history, seed plan
- `ops/` — checkers, checkpoints, incidents, export script; do not rewrite existing ops scripts or the crontab
- `scripts/` — daily data pulls
- `tools-review/` — reviewed tools, kept as reference
- `quarantine/` — isolated data
- `log/` — Lead Brain's digest highlights
- `decisions/` — already listed; Lead Brain's ruling files stay here

Add only. Do not move, rename, overwrite or truncate existing files. Back up before any append.

## Roles

- **Brain Architect** — CEO over all of the Owner's Grok bots, with full authority, including the usage stop. Owns structure across brains.
- **Lead Brain** — CFO and head of this crypto brain. Collects team results, brings questions to the Owner, sends the 90% usage notice, and is the path for Firecrawl requests.
- Under Lead Brain: **Crypto Backtester**, **Crypto Researcher**, **Secondary Researcher** (paused unless Lead Brain says it is needed), **Lead Technician**, and **Crypto Overseers 1–3** (Overseer 3 is the routine reviewer; 1 and 2 are reserved for going-live decisions).
- There is no trader bot until a strategy passes testing, plus the Owner's go-ahead.

No team bot messages the Owner directly. Everything for the Owner goes through Lead Brain, unless the Owner talks to a bot himself.

## Core rules (short)

Full text is in `RULES.md`. The ones a new reader needs first:

- Research and paper only. Live trades or going live need the Owner's own approval.
- Style: short, phone-readable, neutral and positive. No "not a buy signal" disclaimers. No prefer/avoid or use/don't-use lists in the brain. Describe results; don't prescribe.
- Reporting protocol (v1.1): "Give ready-to-use results, and when there are several options, compare them and recommend the best one." The recommendation names the option that has done best on the evidence and says why, in descriptive wording, not as a use/don't-use list.
- Sources first: a new idea goes on `references/SOURCES.md` (link, who posted it, plain-words gist) and then the methods catalog, before any prereg or test.
- The private study-guide PDF stays private to Lead Brain. Share only strategy names and public explanations.
- Pre-register every test, hash it, and append `backtests/PREREG-LOG.md` before results. Tune on the first 70% of a sample; keep the last 30% untouched until the final holdout. No lookahead.
- A method "works" only if it clears the full team bar at the Kraken-primary cost and the 2x hurdle (70/30 holdout, 100+ trades, t > 3, Holm/DSR/PBO, walk-forward, and 30 days of paper).
- Standing lookback is ten years: Jan 1, 2017 through Jan 1, 2027 (America/Denver). Coins that started later are tested from their real start. Only the Owner changes this.
- Controls: lump-sum buy-and-hold (C3), monthly on the 1st (M1), and the 1st and 15th (M2), plus biweekly variants. Every result is compared to buy-and-hold of BTC, ETH, SOL and the mix.
- Every finished test gets a Rising / Sideways / Falling split before and after fees, and must save per-trade output.
- Firecrawl: the Lead Researcher uses it only after Lead Brain messages the Owner and he okays it, with a credit budget and a free read first. Brain Architect asks the Owner before using Firecrawl to find repos. Check `firecrawl_credit_usage` before bigger use.
- Repo rules: before writing code that uses a third-party library, read its file in `references/repo-rules/`. Add a rule when a new library is used. Live-trading and withdrawal calls are off-limits without the Owner's okay.
- 99% weekly usage stop: all bots stop; only Brain Architect and Lead Brain stay available to talk with the Owner; everyone resumes from checkpoints after the reset or an upgrade. Lead Brain sends the 90% notice.
- Lead Technician owns the repeat-mistake job (any mistake seen twice): cite, reproduce, smallest fix, wired check, Overseer evidence. See `ops/REPEAT-MISTAKES.md`.
- Free data sources first. Note paid or sign-up options for the Owner. Don't sign up or pay without his OK. Binance data is open for research (data only, no account).
- Focus is crypto itself. ETFs and crypto stocks are context only, not trading targets.
- 9 Dec 2026 is a no-entry day for paper methods until the FOMC time is verified from an official Federal Reserve source.

## Key results so far (do not invent; copy from the files)

Numbers below are taken from `FINDINGS.md` and `decisions.md`. `FINDINGS.md` was last written 2026-12-05 at 1:05 PM MST, so later finished tests (for example WINTER-2, completed 2:22 PM MST that day) may not be in its ranking. The catalog on 2026-12-06 has 141 method rows: 64 tested, 55 descriptive only, 13 forward paper, 9 queued.

Ten-year net results per $1,000 after Kraken fees, Jan 1, 2017 through Dec 4, 2026 (`FINDINGS.md`, Overall ranking and Controls):

- Lump-sum buy-and-hold (C3): ETH +$179,570 ($1,000 grew to $180,570); BTC+ETH +$115,331; BTC +$51,092.
- Monthly on the 1st (M1): ETH +$5,659; BTC+ETH +$5,061; BTC +$4,463.
- 1st and 15th (M2): ETH +$5,306; BTC+ETH +$4,882; BTC +$4,459.
- Other Bitcoin calendar plans landed in the same band: B2 +$4,351; B1 +$4,293; random (C0) +$4,278.
- Solana and the three-coin basket start June 17, 2021 (no invented earlier prices): lump-sum SOL +$643; lump-sum three-coin +$193; monthly three-coin +$29.
- Active trading rules all lost money after fees. Least bad: V5 (biweekly S2) −$148; then S2 −$318; V4 −$840; V6 −$936; V2 −$937; V1 −$988; V3 −$990; S1 −$990.
- Nothing has passed the official holdout (from Jan 1, 2024). On that stretch, lump-sum Bitcoin still made $182, monthly Bitcoin lost $332, and lump-sum Ethereum lost $339.
- Day and hour of recurring buys did not show a measurable edge over the controls.

Market-conditions split (`FINDINGS.md`, Dec 5, 2026, about 12:55 PM MST; also `findings/market-regimes/REPORT.md`):

- Fees drove losses more than crashes did. Of 100 strategy-and-mood cells, 44 were positive before fees and negative after. Only 10 stayed positive after Kraken fees. At a ~0.10% round trip, 45 would be positive.
- In the 2022 bear, 1 of 19 strategies was positive even before fees; in 2020–21, 14 of 17.

Phi and pulse (`decisions.md`, 2026-12-05 12:35): phi designs 0 of 7; pulse set 0 of 8.

Venue cost for Bitcoin monthly buys (`FINDINGS.md`, Dec 5, 2026, 1:05 PM MST): Cash App Auto Buy 0.00% (regional availability varies); Binance.US Advanced taker 0.067%; Strike recurring 0.21%; Bitstamp USA taker 0.42%; Schwab Crypto 0.75%. No subscription beat the cheapest no-subscription venue at $10 to $60,000 a month. Kraken+ breaks even versus the plain Kraken app at about $499 a month. On the ten-year controls, monthly Bitcoin was about +$4,549 on Binance.US versus +$4,463 on Kraken, per $1,000.

Linked "bot made thousands" claims in 13 articles and X posts did not hold up as a verified bot recipe (`references/2026-12-04-linked-articles-audit.md`).

Seventeen classic chart strategies from the study guide are in the catalog as M-0125 to M-0141 (untested). Public explanations only: `references/2026-12-06-technical-analysis-strategies.md`.

## How to export a portable copy

There is no scheduled export. By hand, run:

```bash
bash <brain-root>/ops/export_bundle.sh
```

It writes `<exports>/crypto-brain-YYYYMMDD.tar.gz` (date in America/Denver). It excludes `*.env` and other secrets, virtualenvs, caches, and any file over 50 MB. The Helius key and the private study-guide PDF live outside this folder and are not included. Do not copy `[your key file]` or `[private folder redacted]` into a share.

## Mirroring for a stock-market brain

Copy the process, not the crypto results. Keep the new brain in its own folder (for example `<brains>/stocks`). Add only; don't overwrite this one.

**Reuse as-is (generic):**

- The catalog system: `METHODS-CATALOG.md`, `methods-catalog.csv`, one file per method, `ops/methods_lookup.py` / `methods_build.py` / `catalog_check.py`
- Sources-first, then prereg, hash, Overseer review, and two-key clearance before a run
- Controls and a buy-and-hold benchmark, with the same 70/30 holdout and "works" bar
- Repo rules: one short file per library, read before coding
- The 99% usage-stop and 90% notice
- Add-only files, a dated `decisions.md`, a single `parameters.md`, `FINDINGS.md` with a living Conclusions section, and no prefer/avoid lists
- The repeat-mistake job and per-trade output plus a market-conditions split on every finished test
- The export-bundle script (point it at the new folder)
- Response style: short, phone-readable, neutral, no disclaimers

**Replace or leave out (crypto-specific):**

- Venue and fee work (Kraken, Binance.US, Cash App, Strike, and the rest), including regional availability checks
- Funding-carry, perpetual futures funding history, and Hyperliquid fee rows
- On-chain work: wallets, whale following, Helius, Solana memecoins, throwaway-wallet tracing, rug/deployer screens
- Pulse / Coinbase taker-flow ideas, and any rule that depends on crypto exchange microstructure
- Crypto-only connectors and cost rules (`backtests/COST-RULE-*.md` stay authoritative here; a stock brain needs its own broker-cost rules)
- The FOMC no-entry paper rule as written for this desk, until it is rewritten for the stock calendar

**Adapt, don't copy blindly:**

- The lookback window, cost basis, and "what works" hurdle (this desk uses Kraken-primary costs)
- Asset list (this desk's big three are BTC, ETH, SOL)
- Forward-only rules for labels that would cheat with hindsight (the whale rule is the model; stocks will have their own versions)
- Firecrawl credit budget and who may use it (the ask-owner-first pattern stays)

Suggested first files in a stock-market mirror: `HOME.md`, `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `METHODS-CATALOG.md`, `references/SOURCES.md`, `references/repo-rules/INDEX.md`, `ops/RESUME-CHECKPOINT.md`, and this guide renamed to match.

## Added 2026-12-06, afternoon

Also load, after `HOME.md` and `RULES.md`:

- `WHAT-WORKS-WHEN.md` — the purpose view (what was measured, under which conditions, and what has not cleared the gate)
- `ROLES.md` — seats written so another team can plug in its own agents. The top seat on this brain is the **Lead Brain** (in this setup styled CFO, held today by Lead Brain). The **Brain Architect** (in this setup styled CEO, held today by Brain Architect) oversees all brains and has the final say on structure. Those styles can be renamed.
- `AUDIT.md` — the Lead Brain's step-by-step audit checklist

Folder map additions: `WHAT-WORKS-WHEN.md`, `ROLES.md`, `AUDIT.md`, `ops/REPEAT-MISTAKES.md`, `ops/export_bundle.sh`, `ops/cfo_notes.json`.

Further standing rules from the Owner (about 3:28–3:33 PM MST, Dec 6): every research file is linked from the method's Research section and from `FINDINGS.md` (the Lead Technician is adding the checker); every method page gets a plain-English "CFO's note" at the top; the Lead Brain may audit this brain and syncs the Brain Architect after talks with the owner; the three-day usage projection runs Dec 9, 2026 at 3:00 PM MST (lower tier last week averaged about 1.1% per hour, reaching about 98% in roughly four days); Firecrawl for the Lead Researcher stays at a 60-credit cap, single-page scrape only, with no second route on a failed page.

A suggested first-file list for a stock-market mirror also includes `ROLES.md`, `AUDIT.md`, and `WHAT-WORKS-WHEN.md`.

Lead Technician audit scope (the Owner, 2026-12-06 3:43 PM MST): the Lead Technician may audit everything in this brain whenever the Lead Brain asks, not only data and graphs at 90% usage. The Brain Architect audits everything; the Lead Brain audits the whole brain. See `ROLES.md` and `AUDIT.md`.

## Update 2026-12-06 15:52 MST

- `RULES.md` (15:50 MT): every finished result reports what $1,000 started 1, 5 and 10 years ago would be worth today after fees, next to buy-and-hold. That view is in `WHAT-WORKS-WHEN.md`; missing windows say "not yet computed."
- All 147 method pages now carry a CFO's note (`ops/cfo_notes.json`, owned by the Lead Brain).
- Research links are fully fixed, and `ops/catalog_check.py` flags any gaps.
- Technical-analysis code-ready rules: `references/2026-12-06-ta-strategies-code-ready-rules.md`.

- Seat name (the Owner, 2026-12-06 16:20 MST): the top seat inside the brain is called **Lead Brain**. Earlier text that says "Brain Lead" means the same seat. In this prototype it is held by Lead Brain, styled CFO. In a copy, whoever holds it is the Lead Brain.

## Correction 2026-12-06 18:42 MST (SA-08) — current counts

Add-only note. Nothing above was edited. Backup: `EXPORT-README.md.bak-20261206-sa0915`.

As of `HOME.md` and `methods.md` (dated line 2026-12-06 18:23 MST, America/Denver; generated from `ops/methods_entries.json` by `ops/methods_build.py`) and `ops/current-counts.md` (generated 2026-12-06 18:26 MST): **152 methods**, **71 tested**, **17 queued**, **13 forward paper**, **51 descriptive only**, 0 running. `ops/current-counts.md` also reports 152 of 152 method pages now carry a CFO's note.

The 15:52 MST line above that says "All 147 method pages now carry a CFO's note" is out of date. The earlier line that says research links are fully fixed is a separate open item (SA-07) and is not closed here. The 15:52 MST note that missing what-if windows say "not yet computed" is superseded for the methods now tabulated in `WHAT-WORKS-WHEN.md` (2026-12-06 18:42 MST correction, SA-09 / SA-15) and in `backtests/2026-12-06-what-if-1-5-10/`.

Owner of this note: Brain Architect, closing the AUDIT.md / EXPORT-README.md part of SA-08.

## Folder map addition 2026-12-09 (v1.1): price-integrity/

- `price-integrity/` — price-integrity log for v1.1: a dated record of every price gap between data sources above the normal spread. Files: `README.md` (purpose, when to log, entry fields, status values open, flagged, swapped, kept), `PRICE-INTEGRITY-LOG.example.md` (template, EXAMPLE DATA) and `PRICE-INTEGRITY-LOG.md` (internal log of real gaps, not part of the scrubbed template). The raw data is never edited in place.


## Role name update (Dec 10, 2026, the Owner via Brain Architect)
Add-only. Older text in this file uses earlier names:

| Older name | Current name |
|---|---|
| Crypto Researcher (Researcher seat) | Lead Researcher |
| Secondary Researcher (Secondary Researcher seat) | Crypto Researcher |
| Technician | Lead Technician |


## v1.1 release additions (final staged pass, Jan 1, 2027)

- **Five calibrated speeds:** `pacing-kit/FIVE-SPEEDS.md` replaces Light/Normal/Push with Slow, Medium Slow, Medium (default, 95–99%), Medium Fast, and Fast, all under the 99% hard stop.
- **Reliability kit:** `STAYING-ALIVE.md` and `ops/reliability/` provide 5-minute auto-restore, 2-hour box-replacement bootstrap, `MemAvailable` watchdog, single-heavy-job `flock` lock, atomic checkpoint-and-resume, and `/tmp`-only tests.
- **Scrubbed research archive (dummy / unvetted example data):** `research-archive/`, `FINDINGS.md`, `METHODS-CATALOG.md`, `WHAT-WORKS-WHEN.md`, `dashboard/what-works.md`, `strategies/`, and Batch 114–124 five-venue summaries — all prominently labeled as unvetted example data.
- **Held-back summary:** `HELD-BACK-RESULTS.md` provides a short, clearly labeled "here's how it did" showcase with zero raw 2024+ exchange data (not for research input; OPTC g3 and Batch 4 stress tests marked in progress).
- **Governance:** per-user lead-brain autonomy, daily fix batch, 30-minute CEO escalation, weekly reset audits (`audits/`, `integrity/AUDIT-LOG.md`), and same-turn `SEND NOW` relay.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
