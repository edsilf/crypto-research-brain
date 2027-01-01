# Crypto brain seed plan

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


Written by Lead Brain (CFO, head of the crypto brain) on 4 Dec 2026, America/Denver, for Brain Architect (CEO) to fold into the brain's pages. The Owner gave the go the same day. This file is a seed only. Do not move, rename, or edit any existing file to satisfy this map; point new pages at the paths below.

Paths are under `<brain-root>` unless noted.

## 1. Purpose and scope

One crypto brain at `<brain-root>/`. It covers crypto itself plus crypto ETFs and crypto stocks (for example MSTR and COIN). A broader stocks section can be split off later. Scope includes CEX majors and DEX / Solana memecoins. BTC, ETH and SOL are the big three; every method is also tested on smaller coins.

**This phase is research only.** The team researches, backtests and paper-trades methods, keeps the data, and reports what works. No real trades, no moving funds, and no going live unless the Owner himself approves that specific action. Buy-time rules and options rules come later, and only if the research holds up (see §10).

Keep researching and testing all kinds of methods, especially exotic ones (pulse rhythm, wallet lineage, phi ratio). An overseer reject means no real money yet, not "stop testing."

## 2. Team, roles, and reporting lines

The Owner is the owner. Brain Architect is CEO of the brain effort (skeleton, pages, later structure). Lead Brain is CFO and head of this crypto brain. The team below sits under Lead Brain.

| Role | Reports to | What they do now |
|---|---|---|
| Lead Brain | Brain Architect (CEO); the Owner hears from Lead Brain | Head of the brain. Collects team results, owns the graphs and the central data index, runs the weekday morning crypto trend watch, brings questions and 90% usage reviews to the Owner. |
| Crypto Researcher | Lead Brain | Finds and specifies methods, terms-checks sources, writes research notes under `raw/research/`. Woken at check-ins. |
| Secondary Researcher | Lead Brain | Paused unless Lead Brain says it is absolutely needed. |
| Crypto Backtester | Lead Brain | Turns specs into measured tests and the paper fleet. Woken at check-ins. Results go to the Overseers. |
| Lead Technician | Lead Brain | Box health, loggers, the watchdog, the incident log, and (only at 90% weekly usage, when Lead Brain says so) a data-and-graph audit. Leads any later technician bots and reports on all of them, itself included, to Lead Brain. |
| Crypto Overseer 3 | Lead Brain | Routine reviewer at check-ins. |
| Crypto Overseers 1 and 2 | Lead Brain | Reserved for real-money / going-live decisions. Not woken for ordinary check-ins. |

Reporting rule: no team bot messages the Owner directly, not even summaries in its own chat. Everything for the Owner goes through Lead Brain, including questions. The Owner may still talk to a bot himself; that bot may answer him only then.

Data and graph audits: only Lead Brain, the Lead Technician, and Brain Architect may check the data and graphs. The Lead Technician audits only after weekly usage reaches 90%, and only when Lead Brain tells it to start.

## 3. Standing rules

- Research and paper only in this phase. Real trades, moving funds, and going live need the Owner's own approval. Bots never trade or post, and never confirm a purchase.
- Never invent numbers. If it was not measured, write `not measured`.
- No lookahead. Tune only on the first 70% of a sample; keep the last 30% untouched until the final holdout.
- Pre-register every test or amendment, hash it, and append `backtests/PREREG-LOG.md` before results. Changes go in dated amendment files, not by editing a frozen plan. Rulings are append-only dated files under `decisions/` (`2026-12-04-1110-lead-brain-rulings.md` R6; the 4 Dec approvals file is frozen at sha `1e807d00`).
- Background data may inform a verdict only through a pre-registered spec, with Overseer review before use. Pass/fail costs stay Kraken-primary. Default use of background data is descriptive context. (`decisions/2026-12-04-lead-brain-written-approvals.md` items 14–16.)
- Firecrawl: the Lead Technician is the only team bot that may use it, and only when it is truly needed, telling Lead Brain each time. Every other team bot needs a specific OK from the Owner or Lead Brain first. Lead Brain's weekday crypto trend watch runs without Firecrawl and asks the Owner before using it.
- Loss memory: every losing paper trade is saved with one pattern tag / lesson. The memory gate can only skip a new paper trade; it never changes size. Sunday honesty check: a weekly table of the trades the memory blocked and what those coins did next, so we can see if the memory is helping or just scared. Code and files live in `memory/` (see §9). Neither `tradememory-protocol` nor `Vibe-Trading` is installed; design was borrowed only (`decisions/2026-12-04-1110-lead-brain-rulings.md` R8; review in `raw/research/2026-12-04-github-tools-review.md` and `tools-review/`).
- Test every method on BTC, ETH, SOL and smaller coins. Graphs show account $ over time, with one point per trade, or periodic snapshots for fast methods. Graphs refresh at each check-in. Keep all collected data, easy to re-chart.
- Keep a permanent incident log of every freeze, pause, crash, script error, or data gap (`ops/INCIDENTS.csv`). Append-only.
- Host VM pauses: paused intervals from `ops/INCIDENTS.csv` are excluded from scoring; no trade may be opened or scored on data inside a gap; a forward window is extended by the paused time so it still has its full planned live duration (R1). Stale quote rows are excluded from costs and verdicts (R2).
- 9 Dec 2026 is a no-entry day for all paper methods (the whole calendar day, America/Denver) until the FOMC release time is verified from an official Federal Reserve source and logged. Open positions keep their stops and targets. (`decisions/2026-12-04-lead-brain-written-approvals.md` item 12; `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md`.)
- Presentation: live market data from the Coinbase and Kraken connectors; phone-friendly pages; no "this isn't a buy signal" disclaimers.

Design references that shaped the desk (kept as references, not as live trading bots): RohOnChain's validation and coded risk engine (`references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md`); x_insider4's four-gate validation (`references/2026-12-03-ref-x_insider4-four-validation-gates.md`); 0x_exit six-agent desk — Scout, Analyst, Skeptic, Risk (shrink or block only), Executor (only from a signed plan, with the Owner's approval), Logger (`references/2026-12-03-ref-0x_exit-six-agent-desk-prompt.md`); RetroChainer named seats, plain-English rules shown back, caps enforced in code, majors vs meme books (`references/2026-12-03-ref-retrochainer-groktrading-trading-floor.md`); mikoggez Night Desk rug checks and "lessons can only block" (`references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md`); 8no0x8 Pulse Desk — buys as heartbeats over a 10-second window, sorted Alive / Machine / Flatline (`references/2026-12-03-ref-8no0x8-pulse-desk.md`); 51bodila reading list, including Deflated Sharpe and Probability of Backtest Overfitting (`references/2026-12-03-ref-51bodila-quant-reading-list-20.md`). Those desk designs sit on top of the coded risk engine and the validation gates. There is no Executor going live in this phase.

## 4. Validation gates and cost rule

A method **works** only if it clears the full team bar at the Kraken-primary cost and the 2x hurdle. A holdout pass alone is not enough. The bar (`dashboard/what-works.md`):

- 70/30 holdout (tune on the first 70%; last 30% untouched until the final test)
- 100+ trades
- t > 3
- Holm / DSR / PBO
- walk-forward
- 30 days of paper trading

CEX pass/fail cost (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`, plus later CEX amendments in the same folder):

- Kraken Pro is the primary paper venue.
- Cost = max(2 × Kraken Pro entry-tier taker 0.80% per side + measured Kraken touch spread + size-aware slippage, 0.70% round-trip floor).
- The result must also pass at 2× that cost (at least 3.20% round trip).

DEX pass/fail cost (`backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` and `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md`):

- max(measured all-in, 2% per side), plus the same 2x hurdle.
- Approved DEX cost sources (public, read-only, after a logged terms check): Jupiter quote API and Jito tip floor. GeckoTerminal was dropped (robots.txt treated as binding); the 2%/side floor still binds.

Other venue fees may be logged as sensitivity only. They never decide a Kraken pass/fail. Fee notes: `references/fees.md` and `references/2026-12-03-venue-alternatives.md`.

R:R ≥ 1.5 is measured gross (planned target distance / planned stop distance, before costs). Net viability is judged by the cost gate separately. (`decisions/2026-12-04-lead-brain-written-approvals.md` item 3.)

## 5. Risk limits

Enforced in code, not only in a prompt, for paper books and any later live work:

- 0.5% risk per trade
- a stop on every trade
- max 1x exposure
- 2% daily loss stop
- at most 5 open positions

RohOnChain also described kill switches (down 2% today, watcher silent 2 hours, paper drawdown 1.5× the worst backtest) and a later promotion ladder (holdout, 30-day paper, then small live size, then full). The kill-switch idea stays in the plan; the live rungs of that ladder are not in scope until the Owner approves a later phase.

## 6. Data sources

Allowed for costs, signals, and pass/fail (public / connector; no invented figures):

- Coinbase and Kraken public market data and the Coinbase / Kraken connectors. History archive: `raw/history/` (see `raw/history/README.md` and `raw/history/manifest.json`). Live quotes: `raw/quotes/coinbase/` and `raw/quotes/kraken/`.
- Paper fleet books and costs: `backtests/paper-fleet/` and `backtests/_shared/` (including `spread_log.csv`).
- alternative.me Fear & Greed, descriptive, with required attribution (`decisions/2026-12-04-lead-brain-written-approvals.md` item 5; terms check in `references/2026-12-04-fng-alternative-me-terms-check.md`).

Background only (labelled, after a logged terms check; skip any source whose terms or robots bar automated collection; respect rate limits). May inform a verdict only via a pre-registered spec with Overseer review. Never a cost source. Never trading.

- Binance.US keyless public quotes and depth, labelled "Binance.US".
- Bitstamp, Gemini, and OKX US keyless public top-of-book for BTC/ETH/SOL, labelled by venue.
- Other free, keyless public sources that pass a terms check, including DefiLlama (personal, non-commercial research, with attribution, nothing redistributed or sold; `decisions/2026-12-04-1110-lead-brain-rulings.md` R4; `references/2026-12-04-defillama-terms-check.md`) and mempool.space (`references/2026-12-04-mempool-space-terms-check.md`).
- PatternPlus was approved only to measure unlock-calendar coverage, descriptive, CC BY 4.0. Method (e) is closed as coverage insufficient (4/19 tokens). (`decisions/2026-12-04-lead-brain-written-approvals.md` item 8; R5.)

Banned or disabled:

- Global Binance (binance.com, data.binance.vision and its S3 mirror).
- Coin Metrics: failed its terms check. The vintage puller is disabled. Existing files are quarantined at `quarantine/2026-12-04-coinmetrics` and are not used in any cost or verdict (R3). Do not treat leftover mentions in `raw/history/README.md` as current permission.
- GeckoTerminal (dropped). Crypto.com Exchange (terms bar automated collection). Deribit. Any paid unlock calendar until Lead Brain approves a specific free calendar after a terms check; unknown unlock data on a thin token = no trade.

Quote holes and stale-quote flags: `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` and `ALERTS.md`.

## 7. Current methods status

Source of truth: `dashboard/what-works.md` (header: as of 4 Dec 2026, America/Denver). Counted from that file's method headings and verdict lines (48 methods):

- **works:** 0
- **doesn't:** 24
- **not enough data:** 24

"Works" means the full bar in §4, not a single holdout pass. "Doesn't" is a measured miss, a failed or null test, or a claim that did not hold up. "Not enough data" is researched or still in testing, including a screen or veto that has not cleared the full bar.

Supporting files (do not invent a second ledger): `dashboard/data.json`, `dashboard/all_trades.csv` (13,965 rows at the 11:03 AM America/Denver rebuild on 4 Dec 2026, per `dashboard/DATA-INDEX.md`), and the per-test folders under `backtests/`. Paper-fleet results: `backtests/paper-fleet/results/`.

## 8. Ops

**Check-ins.** Usage-saving check-in mode: the routine wakes only the Researcher, the Backtester, and Overseer 3, about every 3 hours (six check-ins a day). Overseers 1 and 2 stay reserved for money decisions. The Secondary Researcher stays paused. The Lead Technician works on request (and on the 90% audit). Repetitive work runs as box scripts. Scripts flag issues in `ALERTS.md` instead of waking a bot.

**Usage pacing.** Pace evenly from 0 to 100% over each weekly window (about 14.3% a day, or 0.595% an hour). Daytime work is twice the overnight pace. The only usage alert is at 90%. That message includes percent, reset time, a projection, and a speed-up or slow-down recommendation based on how long a full 0→100% week takes; after that message, Lead Brain and the Owner review cheaper ways to run the team. The 90% alert uses the shared weekly total, because the limit is shared. The pace log also records the crypto team's own share separately from the Owner's other Grok Bot use, and logs Brain Architect's usage apart (`usage-pace-log.csv`, `usage-pace-notes.md`, `usage-alert-state.json`). The week of 4 Dec 2026 is a setup week; treat its pace numbers as a rough estimate only (`usage-pace-notes.md`). The overnight keep-awake ping stays off unless freezes become a consistent issue.

**Watchdog and incidents.** `ops/box-watchdog/README.md` describes the box-health check (cron every 2 minutes, heartbeat, gap labels, logger liveness, daily-pull catch-up). It appends to `ALERTS.md` and `ops/INCIDENTS.csv`. It never kills or restarts anything, never trades, and never messages anyone. After a box replacement, run `ops/box-watchdog/ensure-watchdog.sh`. Related loops that may also need a manual restart after a box replacement: `<workspace>/backup-pulse-logger/ctl.sh`. The Coin Metrics vintage puller is disabled (R3).

**Paper fleet.** Hourly loop at :12, `backtests/paper-fleet/fleet_loop.sh`. Equity-per-trade and per-coin logging: `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-EQUITY-AND-PER-COIN-LOGGING.md`. Memory gate (shadow books only until Overseer review): `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-MEMORY-GATE.md`. Sunday check loop: `memory/sunday_loop.sh` (first fire 6 Dec 2026, 6:00 PM America/Denver).

## 9. Proposed page map

New pages should link or quote these existing paths in place. Do not move or rename them. `log/` and `assets/` were discussed as new pages Brain Architect may create; they are not in the tree yet. If `log/` is added, Lead Brain owns the daily digest highlights there. Do not pour existing files into those folders.

| Proposed page | Point it at (existing) |
|---|---|
| HOME (status) | This seed plan; `dashboard/what-works.md` (the 0 / 24 / 24 ledger); `DATA-INDEX.md`; `dashboard/DATA-INDEX.md` |
| RULES | `decisions/2026-12-04-lead-brain-written-approvals.md`; `decisions/2026-12-04-1110-lead-brain-rulings.md`; cost-rule files under `backtests/COST-RULE-*.md`; §3–§5 of this plan |
| Methods ledger | `dashboard/what-works.md`; `dashboard/data.json`; `backtests/PREREG-LOG.md`; per-test folders `backtests/2026-12-03-*/`; veto preregs in `backtests/preregs/` |
| Paper fleet and money graphs | `backtests/paper-fleet/` (especially `trades.csv`, `results/`, `equity/`, `logs/`); `dashboard/all_trades.csv`; `dashboard/page.canvas.tsx` / `dashboard/make_page.py` |
| Research notes | `raw/research/` (including `researcher-backlog.md` and `ideas-backlog.md`) |
| Overseer reviews | `raw/reviews/overseer-1/`, `overseer-2/`, `overseer-3/`; `reviews/OVERSEER3-QUEUE.md` |
| Safety / filters | Pulse, rug, launch, and macro research and tests under `raw/research/` and `backtests/` (including `2026-12-03-launch-bundle-screen` and `2026-12-03-rug-deployer-graveyard`); loss memory in `memory/` |
| Loss memory and Sunday check | `memory/PATTERN-RULES.md`; `memory/losses.csv`; `memory/gate_skips.csv`; `memory/sunday-check/` |
| Data index and archives | `DATA-INDEX.md`; `dashboard/DATA-INDEX.md`; `raw/history/`; `raw/quotes/`; `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` |
| References (design and terms) | `references/` (already a folder: desk-design refs, `fees.md`, venue notes, terms checks) |
| Ops, alerts, incidents | `ALERTS.md`; `ops/box-watchdog/README.md`; `ops/INCIDENTS.csv`; `ops/box-watchdog/INCIDENT-2026-12-04.md` |
| Usage pacing | `usage-pace-log.csv`; `usage-pace-notes.md`; `usage-alert-state.json` |
| Tools review (reference only, not installed) | `raw/research/2026-12-04-github-tools-review.md`; `tools-review/` |
| Quarantine | `quarantine/2026-12-04-coinmetrics` |
| Daily pulls / scripts | `scripts/daily-pulls/` |
| Asset pages (BTC, ETH, SOL, ETFs, crypto stocks, memecoins), if created | Do not move files. Source "what the market says" from Lead Brain's weekday watch and from `raw/research/` / `dashboard/` in place. Options sections stay empty until §10. |

Lead Brain keeps the central copy of collected data and the graphs, and updates the money graphs at each check-in. The Owner can ask for chart adjustments later.

## 10. Later phases (gated on research)

Not in scope until research holds up and the Owner approves the next step:

1. **Buy-time rules** — when, and under what coded checks, a method that has cleared the full bar in §4 could be used to time a purchase. Still no bot-placed live order without the Owner's own approval.
2. **Options rules** — options sections on asset pages, and any options methods, only after the same validation and cost gates, with a written the Owner approval.
3. **Promotion toward live size** — the RohOnChain-style ladder (30-day paper already in the bar; then a small live size, then full) stays parked. Alerts-only help for the Owner trading by hand is the intended end state unless he later asks otherwise.

Until then, the brain stays research, backtests, and paper.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
