# Crypto Brain

the Owner's crypto market wiki, headed by Lead Brain (CFO). Rules: [[RULES]]. Tunable settings: [[parameters]].

This is a research-only phase. There is no trader bot until a strategy passes testing. Brain Architect (CEO) oversees all brains and owns the structure.

## How to use

- Start here, then read [[RULES]] and [[parameters]].
- Talk to the Owner in this style: "this is what the market says, and these are your options." Keep it short and phone-readable. No "not a buy signal" disclaimers. Don't invent market data.
- Asset pages are for a dated market log plus an Options section. Leave both empty until there is a real, dated observation.
- Strategy stubs start at status `idea`. Promote only through the levels in [[strategies/README]].
- New backtests follow the template in [[backtests/README]] and the existing cost and pre-registration rules.
- Lead Brain adjusts tunable settings from her data and logs every change in [[parameters]] and [[decisions]].
- Live team research, reviews, quotes, backtests, alerts, and ops already live in this folder. Add to them; don't move or overwrite them. Don't touch `ops/` or the crontab.

## Start here

- [[FINDINGS]] — everything learned so far
- [[RULES]]
- [[parameters]]
- [[decisions]]
- [[safety/risk-limits]]
- [[strategies/README]]
- [[references/README]]
- [[DATA-INDEX]]
- [[ALERTS]]

## Wiki pages

### Assets

- [[assets/btc]]
- [[assets/eth]]
- [[assets/sol]]
- [[assets/etfs]] — crypto ETFs
- [[assets/crypto-stocks]] — MSTR, COIN, and similar
- [[assets/memecoins]]

### Strategies

- [[strategies/README]] — status levels and the suggested plan
- [[strategies/pulse-trade-gap-filter]] — #1, 8no0x8
- [[strategies/trend-following-vol-targeting]] — #2, 51bodila
- [[strategies/validation-gates-and-risk-limits]] — #3, RohOnChain and x_insider4 (the gate)
- [[strategies/kalman-mean-reversion]] — #4, Dan1ro0
- [[strategies/rug-funding-wallet-graveyard]] — #5, mikoggez (kill switch)
- [[strategies/six-agent-desk]] — #6, 0x_exit

### Safety, backtests, references, log, raw

- [[safety/risk-limits]], [[safety/rug-checks]], [[safety/rug-dev-graveyard]], [[safety/pulse-filter]]
- [[backtests/README]] — template; existing runs and cost rules stay where they are
- [[references/README]] — index of X-post pages already in `references/`
- [[log/README]] — Lead Brain owns this log
- `raw/seed-plan.md` — placeholder; Lead Brain will write it
- `raw/research/` and `raw/reviews/` — the team already writes here (see the READMEs added in those folders)

## Already in this folder

Live team work, left in place:

- [[DATA-INDEX]] — path index (a longer dashboard-oriented copy is `dashboard/DATA-INDEX.md`)
- [[ALERTS]] — append-only flags for stale quotes, box gaps, and logger holes
- `usage-pace-log.csv`, `usage-pace-notes.md`, `usage-alert-state.json` — Grok Bot usage pace (inputs for [[parameters]])
- `dashboard/` — including `dashboard/what-works.md` and `dashboard/all_trades.csv`
- `decisions/` — Lead Brain's written approvals and dated rulings (alongside this folder's [[decisions]] log)
- `backtests/` — runs, `LEDGER.md`, `PREREG-LOG.md`, `TRIAGE.md`, binding `COST-RULE-*.md`, and `paper-fleet/`
- `references/` — X-post write-ups, fees, venue and terms checks (index: [[references/README]])
- `raw/research/`, `raw/reviews/`, `raw/history/`, `raw/quotes/`
- `memory/` — including `memory/PATTERN-RULES.md`
- `reviews/OVERSEER3-QUEUE.md`
- `scripts/daily-pulls/`
- `tools-review/`
- `quarantine/`
- `ops/` — live ops and box-watchdog; do not edit from the wiki layer

## Next action

The wiki skeleton is in place so the team has pages for assets, strategies, safety, parameters, and decisions. Lead Brain will write `raw/seed-plan.md`. Research continues under her; this phase stays research-only.

## Folded from the seed plan (2026-12-04)

Lead Brain's seed plan is written at [`raw/seed-plan.md`](research-archive/seed-plan.md) (4 Dec 2026, America/Denver). The earlier "Lead Brain will write" line above is out of date; this section folds the plan in. Existing files stay in place — linked, not moved or copied.

**Status (from `dashboard/what-works.md`, do not invent a second ledger):** as of 4 Dec 2026, America/Denver, 48 methods: **0 works**, **24 doesn't**, **24 not enough data**. Details: [[methods]].
**Status (Dec 6, 2026, America/Denver, from `ops/methods_entries.json` and [METHODS-CATALOG.md](METHODS-CATALOG.md), rebuilt 4:00 PM MST):** 147 methods: **69 tested**, **0 running**, **10 queued**, **13 forward paper**, **55 descriptive only**. Also: [ROLES.md](ROLES.md), [AUDIT.md](AUDIT.md), [WHAT-WORKS-WHEN.md](WHAT-WORKS-WHEN.md), [EXPORT-README.md](EXPORT-README.md). Details: [[methods]] and the catalog.
**Current counts (2026-12-06 18:23 MST, America/Denver; generated from `ops/methods_entries.json` by `ops/methods_build.py`, see [ops/current-counts.md](ops/current-counts.md), which is rewritten on every rebuild; this dated line replaces nothing above):** 152 methods: **71 tested**, **17 queued**, **13 forward paper**, **51 descriptive only**, 0 running. The older counts above (48 methods on Dec 4; 147 methods on Dec 6 at 4:00 PM MST) are out of date.

**Scope (seed plan §1):** one crypto brain covering crypto, crypto ETFs, and crypto stocks (for example MSTR and COIN). CEX majors and DEX / Solana memecoins. BTC, ETH, and SOL are the big three; every method is also tested on smaller coins. Keep researching and testing all kinds of methods, especially exotic ones (pulse rhythm, wallet lineage, phi ratio). An overseer reject means no real money yet, not "stop testing."

**Later phases (seed plan §10), not in scope until research holds up and the Owner approves:** buy-time rules; options rules (asset Options sections stay empty until then); a RohOnChain-style promotion ladder toward live size stays parked. Alerts-only help for the Owner trading by hand is the intended end state unless he later asks otherwise.

### Page map (existing paths in place)

| Page | Points at (existing) |
|---|---|
| This page (status) | [`raw/seed-plan.md`](research-archive/seed-plan.md); [`dashboard/what-works.md`](dashboard/what-works.md); [[DATA-INDEX]]; `dashboard/DATA-INDEX.md` |
| [[RULES]] | `decisions/2026-12-04-lead-brain-written-approvals.md`; `decisions/2026-12-04-1110-lead-brain-rulings.md`; `backtests/COST-RULE-*.md`; seed plan §3–§5 |
| [[methods]] | `dashboard/what-works.md`; `dashboard/data.json`; `backtests/PREREG-LOG.md`; `backtests/2026-12-03-*/`; `backtests/preregs/` |
| [[paper-fleet]] | `backtests/paper-fleet/` (`trades.csv`, `results/`, `equity/`, `logs/`); `dashboard/all_trades.csv`; `dashboard/page.canvas.tsx`; `dashboard/make_page.py` |
| Research notes | `raw/research/` (including `researcher-backlog.md` and `ideas-backlog.md`) |
| Overseer reviews | `raw/reviews/overseer-1/`, `overseer-2/`, `overseer-3/`; `reviews/OVERSEER3-QUEUE.md` |
| Safety / filters | [[safety/risk-limits]] and the pulse, rug, launch, and macro files already under `raw/research/` and `backtests/` (including `backtests/2026-12-03-launch-bundle-screen` and `backtests/2026-12-03-rug-deployer-graveyard`); loss memory in `memory/` |
| Loss memory and Sunday check | `memory/PATTERN-RULES.md`; `memory/losses.csv`; `memory/gate_skips.csv`; `memory/sunday-check/` |
| Data index and archives | [[DATA-INDEX]]; `dashboard/DATA-INDEX.md`; `raw/history/`; `raw/quotes/`; `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` |
| [[references/README]] | `references/` (desk-design refs, `fees.md`, venue notes, terms checks) |
| Ops, alerts, incidents | [[ALERTS]]; `ops/box-watchdog/README.md`; `ops/INCIDENTS.csv`; `ops/box-watchdog/INCIDENT-2026-12-04.md` (do not edit `ops/` from the wiki layer) |
| Usage pacing | `usage-pace-log.csv`; `usage-pace-notes.md`; `usage-alert-state.json` — inputs for [[parameters]] |
| Tools review (reference only, not installed) | `raw/research/2026-12-04-github-tools-review.md`; `tools-review/` |
| Quarantine | `quarantine/2026-12-04-coinmetrics` |
| Daily pulls / scripts | `scripts/daily-pulls/` |
| Asset pages | [[assets/btc]], [[assets/eth]], [[assets/sol]], [[assets/etfs]], [[assets/crypto-stocks]], [[assets/memecoins]] — source "what the market says" from Lead Brain's weekday watch and from `raw/research/` / `dashboard/` in place. Options stay empty until §10 |
| [[log/README]] | Lead Brain owns the daily digest highlights here. Existing logs stay where they are; do not pour them into `log/` |

- [references/SOURCES.md](research-archive/references/SOURCES.md) — where every strategy idea came from (original posts, articles, videos, plain-words gists). Add new ideas here first.

## Added 2026-12-06, afternoon (index only)

These pages and folders were not yet listed above. Appended so a new reader can find them; nothing earlier was moved.

- [WHAT-WORKS-WHEN.md](WHAT-WORKS-WHEN.md) — what has been measured, under which conditions (regime, fees, venue, cadence), and what has not cleared the official gate
- [EXPORT-README.md](EXPORT-README.md) — how to export this brain or mirror its structure
- [ROLES.md](ROLES.md) — seats (Brain Architect, Lead Brain, and the team), duties, and approval gates
- [AUDIT.md](AUDIT.md) — step-by-step brain-audit checklist for the Lead Brain
- [METHODS-CATALOG.md](METHODS-CATALOG.md), `methods-catalog.csv`, and `methods/` — method index and one page per method
- `findings/` — market-regime splits, fee charts, and archives
- `forward/` — forward paper tracking
- [references/repo-rules/INDEX.md](research-archive/references/repo-rules/INDEX.md) — read the matching rule before coding against a library
- `ops/RESUME-CHECKPOINT.md` — where stopped work should resume
- `ops/REPEAT-MISTAKES.md` — Lead Technician repeat-mistake log
- `ops/export_bundle.sh` — one-shot portable export (not scheduled)

- [references/2026-12-06-ta-strategies-code-ready-rules.md](research-archive/references/2026-12-06-ta-strategies-code-ready-rules.md) — code-ready rules for the study-guide chart strategies

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
