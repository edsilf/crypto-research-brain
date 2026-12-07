**Disclaimer:** For informational and entertainment purposes only. Do your own research.

# Crypto Brain — Rules

This folder is the Owner's crypto market knowledge brain. Markdown files here are the wiki layer's source of truth. A lot of live team work already lives in this folder; do not move, rename, overwrite, truncate, or chmod existing files, and do not touch `ops/` or the crontab.

Start with [[HOME]] when orienting. Tunable settings live in [[parameters]]. Risk numbers also appear in [[safety/risk-limits]].

## Response style

Answer as "this is what the market says, and these are your options." Stay neutral and positive. Keep messages short and phone-readable. Use references only sometimes, not every time. Never sound patronizing, adversarial, or like a sophist. Do not add "not a buy signal" disclaimers. Do not invent prices, volumes, or other market data.

## Organization

- **Lead Brain (CFO)** heads this brain.
- Under it: Crypto Researcher, Backup Crypto Researcher, Crypto Backtester, Lead Technician, and Crypto Overseers 1–3.
- There is no trader bot until a strategy passes testing.
- **Brain Architect (CEO)** oversees all brains and owns the structure.

## Phase

Research only. Buy-time and options rules may come months later if the research pans out. Those rules would be stored as firm limits, with the Owner still pressing the buttons.

## Parameters and adaptability

Tunable settings (research cadence, Firecrawl and usage budget, number of active strategies, backtest scope, risk-limit values, and similar) live in [[parameters]] and only there.

Lead Brain may adjust parameters from its data: Grok Bot usage, Firecrawl credit capacity, `usage-pace-log.csv`, backtest results, and what works. It must log every change in [[parameters]] and in [[decisions]].

Safety limits can be tightened by Lead Brain at any time. Loosening them needs the Owner's OK.

Data inputs for those adjustments include `usage-pace-log.csv`, `usage-pace-notes.md`, and [[DATA-INDEX]].

## Safety

Follow [[safety/risk-limits]]. Related pages: [[safety/rug-checks]], [[safety/rug-dev-graveyard]], [[safety/pulse-filter]]. Binding cost, venue, and paper-research rulings already live in `backtests/COST-RULE-*.md` and `decisions/`; those files stay authoritative for costs and venues. Do not invent a second set of numbers that conflicts with them.

## Locations

Wiki pages added 2026-12-04:

- `HOME.md` — index and how to use this brain
- `RULES.md` — this file
- `decisions.md` — dated log for wiki-level decisions (the `decisions/` folder already holds Lead Brain's rulings)
- `parameters.md` — tunable settings
- `assets/` — one page per market area, with a dated "What the market says" log and an "Options" section
- `strategies/` — status levels and stub pages for ranked ideas
- `safety/` — risk limits and defensive checks
- `log/` — Lead Brain owns this log (see `log/README.md`)
- `raw/seed-plan.md` — placeholder; Lead Brain will write the seed plan

Already in this folder (do not relocate):

- `DATA-INDEX.md`, `ALERTS.md`, `dashboard/`, `memory/`, `backtests/`, `references/`, `raw/research/`, `raw/reviews/`, `reviews/`, `ops/`, `scripts/`, `tools-review/`, `quarantine/`, `usage-pace-log.csv`, `usage-pace-notes.md`

## Folded from the seed plan (2026-12-04)

Taken from [`raw/seed-plan.md`](raw/seed-plan.md) §2–§5 and §8, and pointed at the existing rulings and cost-rule files. The earlier "placeholder; Lead Brain will write the seed plan" line above is out of date.

### Team and reporting (seed plan §2)

The earlier org list still stands, with these operating details from the plan:

- Backup Crypto Researcher is paused unless Lead Brain says it is absolutely needed.
- Crypto Overseer 3 is the routine reviewer at check-ins. Overseers 1 and 2 are reserved for real-money / going-live decisions and are not woken for ordinary check-ins.
- Lead Technician: box health, loggers, the watchdog, the incident log, and (only at 90% weekly usage, when Lead Brain says so) a data-and-graph audit. Leads any later technician bots and reports on all of them, itself included, to Lead Brain.
- Lead Brain collects team results, owns the graphs and the central data index, runs the weekday morning crypto trend watch, and brings questions and 90% usage reviews to the Owner.
- **Reporting rule:** no team bot messages the Owner directly, not even summaries in its own chat. Everything for the Owner goes through Lead Brain, including questions. The Owner may still talk to a bot himself; that bot may answer him only then.
- **Data and graph audits:** only Lead Brain, the Lead Technician, and Brain Architect may check the data and graphs. The Lead Technician audits only after weekly usage reaches 90%, and only when Lead Brain tells it to start.

### Standing rules (seed plan §3)

Authoritative written rulings already live in `decisions/2026-12-04-lead-brain-written-approvals.md` and `decisions/2026-12-04-1110-lead-brain-rulings.md`. Binding costs live in `backtests/COST-RULE-*.md`. Do not invent a second copy that conflicts with them.

- Research and paper only in this phase. Real trades, moving funds, and going live need the Owner's own approval. Bots never trade or post, and never confirm a purchase.
- Never invent numbers. If it was not measured, write `not measured`.
- No lookahead. Tune only on the first 70% of a sample; keep the last 30% untouched until the final holdout.
- Pre-register every test or amendment, hash it, and append `backtests/PREREG-LOG.md` before results. Changes go in dated amendment files, not by editing a frozen plan. Rulings are append-only dated files under `decisions/`.
- Background data may inform a verdict only through a pre-registered spec, with Overseer review before use. Pass/fail costs stay Kraken-primary. Default use of background data is descriptive context.
- **Firecrawl:** the Lead Technician is the only team bot that may use it, and only when it is truly needed, telling Lead Brain each time. Every other team bot needs a specific OK from the Owner or Lead Brain first. Lead Brain's weekday crypto trend watch runs without Firecrawl and asks the Owner before using it.
- Loss memory: every losing paper trade is saved with one pattern tag / lesson. The memory gate can only skip a new paper trade; it never changes size. Files live in `memory/`. Neither `tradememory-protocol` nor `Vibe-Trading` is installed.
- Test every method on BTC, ETH, SOL and smaller coins. Keep a permanent incident log in `ops/INCIDENTS.csv` (append-only; do not edit `ops/` from the wiki layer). Host VM pauses and stale quotes are excluded per rulings R1–R2.
- **9 Dec 2026** is a no-entry day for all paper methods (the whole calendar day, America/Denver) until the FOMC release time is verified from an official Federal Reserve source and logged. Open positions keep their stops and targets. See `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md`.
- Presentation: live market data from the Coinbase and Kraken connectors; phone-friendly pages; no "this isn't a buy signal" disclaimers.
- **Pre-launch memory (2026-12-06 18:31 MST, Lead Technician):** the box has no swap. Backtest jobs have been seen to leave about 250 MB free. Before starting a train, holdout or other heavy study job, check `MemAvailable` in `/proc/meminfo` and whether another heavy job is already running (for example an `FC train`, a controls run, or a second study `python3` under `backtests/`). If `MemAvailable` is under 1.5 GB (1,572,864 kB), or another heavy job is running, delay or refuse the launch and say why. 1.5 GB is set above the 250 MB floor so a new job of about 1 GB cannot push the box into that zone, and it leaves room for the standing collectors, the paper fleet and the box itself on a 16 GB host. This is a launch check only; it does not stop a job that is already running. There is no shared runner script that every study uses, so each seat applies this in its own launch step. Do not start a second heavy train to "use the rest".


### Validation bar (seed plan §4)

A method **works** only if it clears the full team bar at the Kraken-primary cost and the 2x hurdle. A holdout pass alone is not enough. Ledger: [`dashboard/what-works.md`](dashboard/what-works.md) and [[methods]].

- 70/30 holdout (tune on the first 70%; last 30% untouched until the final test)
- 100+ trades
- t > 3
- Holm / DSR / PBO
- walk-forward
- 30 days of paper trading

Costs and venues stay in the COST-RULE files. R:R ≥ 1.5 is measured gross (Lead Brain written approvals, item 3). Risk numbers: [[safety/risk-limits]] and [[parameters]].

Design references that shaped the desk stay in `references/` (see [[references/README]]). There is no Executor going live in this phase.

## Backtesting rule (the Owner, 2026-12-04)
All backtests use the lookback window Jan 1, 2026 through Jan 1, 2027 (America/Denver), for buys, sells and options. This is the Owner's standing backtesting rule. Only the Owner changes it. See [[parameters]] for the "Backtest lookback window" entry.

### Backtesting rule update (the Owner, 2026-12-04 11:53)
The Owner extended the standing lookback window to five years: Jan 1, 2022 through Jan 1, 2027 (America/Denver). It replaces the one-year window above. Results for the 2026 calendar year can still be reported separately as a slice. Only the Owner changes this rule.

## Data sources rule (the Owner, 2026-12-04)
Use free data sources first. Also note any paid sources, and any that need an account or sign-up, with what they'd cost or require, so the Owner can decide. Don't sign up for or pay for anything without the Owner's OK.

## Focus (the Owner, 2026-12-04)
The brain focuses on the crypto market itself. Crypto ETFs and crypto stocks (IBIT, MSTR, COIN, etc.) are only context or signals for crypto, not things to trade or backtest.

## Recurring buys and benchmarks (the Owner, 2026-12-04, set in Lead Brain's chat)
- **Standard approach:** recurring buys (DCA) on a biweekly and a monthly schedule, with one, two or three buys per interval, timed from data on which days and times tend to work. This is the default approach for any asset going forward.
- **Big three:** Bitcoin, Ethereum and Solana are the core assets.
- **Benchmark:** every strategy result is compared against plain buy-and-hold of BTC, ETH and SOL, each alone and as an even three-way mix, over the five-year window, 2026 alone, and each year separately.
- **Timing sources:** Firecrawl may be used, lightly, to gather popular timing advice from Reddit and crypto sites. Timing picks are made on the first 70% of history and checked on the last 30%. Popularity alone isn't evidence.

## Mission (the Owner, 2026-12-04 12:39)
The point of this brain is to find out whether anything works at all. That covers the unusual crypto buying strategies the Owner has linked: who's buying (wallets, whales, smart money), pulse buys, D. Winter's phi/golden-ratio ideas, and similar. Each one gets tested in more than one way (different timeframes, trade frequency, fee levels, longer windows such as the five-year rule, and larger samples) before it's called dead. A method that failed one test design stays "not enough data" until it has been tried in other reasonable ways.

## Future live phase (the Owner, 2026-12-04 12:40)
If the brain ever goes live with buying, selling or options, it keeps the same rules, settings and tests and only swaps paper money for real money. Every live trade is still logged as research, with the same records, comparison against the controls and buy-and-hold, and the same reviews. Going live, and anything that loosens safety limits, still needs the Owner's own approval.

### Backtesting rule update (the Owner, 2026-12-04 13:22, in Lead Brain's chat t240u)
The Owner extended the standing lookback window to **ten years: Jan 1, 2017 through Jan 1, 2027** (America/Denver). It replaces the five-year window. It covers everything: recurring buys, buy-and-hold, earlier strategies and round 2. Reports also show the 2022 to 2027 stretch and 2026 alone. Coins that started trading later (e.g. SOL around 2020) are tested from their real start, with no made-up history. The Owner said not to hold back on usage for this; he may buy extra. Only the Owner changes this rule.

### Findings and chart archive (the Owner, 2026-12-04 21:34 to 21:43, in Lead Brain's chat t261u, t263u to t265u)
- `FINDINGS.md` is the single place for answers about what works and what doesn't. It's organized by strategy type: recurring buys, active trading, phi and Fibonacci, pulse, whales, mood and regime, scalping, plus new types as they come. Each section covers what the strategy is, a best-to-worst ranking in plain words with the key numbers, what's still being tested, and the newest charts.
- A running "Conclusions" section keeps a short synopsis of every conclusion the Owner and the team reach. It's updated whenever something is discussed or new results land, and conclusions may be revised.
- Each strategy-type folder holds only the newest, best-data charts. Older charts are archived, never deleted, in subfolders by strategy type (e.g. recurring-buys/five-year-charts). Each subfolder has a note on what the charts show, the data used, when they were made, and what replaced them, and one index page lists the whole archive.
- Goal: well-documented research that gives a consistent answer on what works and what doesn't, based on history.
- Also from the Owner (t260u): whale and wallet ideas are forward-only paper tracking starting Dec 4, 2026, since a backtest would cheat with hindsight labels. All pulse ideas and the four phi designs get backtested.

### Sources first (the Owner, 2026-12-04 21:51, t143u)
A new strategy idea that's judged worth testing goes on `references/SOURCES.md` first, with its original link, who posted it, and a plain-words gist. Only then does it get a prereg, a backtest or paper tracking. No idea gets tested without a sources entry.

### Controls block in Conclusions (the Owner, 2026-12-04 21:55, in Lead Brain's chat t269u)
The Conclusions section of `FINDINGS.md` always keeps a "Controls" block, with charts, showing what $1,000 became: lump sum ten years ago, lump sum five years ago, recurring buys on the 1st, recurring buys on the 1st and 15th, and every biweekly variant. It's updated as the data rolls forward.

### Fees, venues and subscriptions category (the Owner, 2026-12-04 23:27, in Lead Brain's chat t286u)
FINDINGS has a standing "Fees, venues and subscriptions" category. It compares subscription plans such as Kraken+ ($4.99/month, which waives app trading fees on up to $10k/month but not the hidden spread) against plain per-trade fees: regular Kraken app, Kraken Pro, Binance.US and Coinbase. It counts fees plus measured or estimated spread, at recurring buy sizes from $100 to $10,000/month. This is research only, and no sign-ups happen without the Owner.

### Venue head-to-head and jurisdiction checks (the Owner, 2026-12-04 23:43 to 2026-12-05 00:04, Lead Brain chat t288u, t295u to t297u)
- Keep a catalog of exchanges, apps and swap sites in the fees category. Compare every venue head to head (one table, plus a separate swap-site table) at $25 to $10,000 buy sizes, one-time and monthly, for BTC, ETH and SOL. Cover fees, spread or markup, deposit and withdrawal costs, recurring-buy options, an all-in total, and a plain-words winner at each size.
- Venues unavailable in the Owner's jurisdiction still get compared (Cash App, Bitstamp and so on). Only venues that bar US users entirely are dropped (e.g. Jupiter).
- Confirm jurisdiction availability through official routes first: venue help and terms pages, the NMLS registry, the Owner's jurisdiction banking division, FinCEN MSB, and sign-up state pickers, with no accounts created. Firecrawl, Reddit and web search are approved too. Reports from the Owner's jurisdiction users are listed separately from official confirmation.

### No prefer/avoid lists in the brain (the Owner, 2026-12-05 00:10, t157u)
The crypto brain is for research and data only. Don't add "prefer", "avoid", buy or skip lists here. Analysis and calls come from the Owner, Brain Architect (CEO) and Lead Brain (CFO), outside the brain. Findings keep plain results and rankings of what tested better or worse.

## Wording (the Owner, Dec 5, 2026, 00:14 MST)
Describe results; don't prescribe. Write "this hasn't worked so far" or "this seems to be doing well here". Never use "use this / avoid that" labels or separate do / don't-do lists. Plain results and rankings are fine.

## Binance data (the Owner, Dec 5, 2026, 12:58 AM MST)
The Owner, own words: "Yeah, go ahead and use Binance for data whenever you need to." Binance data (global Binance and Binance.US) is open for research whenever it is useful. It replaces any earlier no-Binance-data rule. Data only: no accounts, trades or sign-ups. The usual terms check and SOURCES-first rule still apply.

### Binance data opened (the Owner, 2026-12-05 00:58, Lead Brain chat t312u)
Global Binance data (including data.binance.vision and funding history) may be used for any research whenever it's useful. It's data only, with no account or trading, and the usual terms check and source logging apply. This replaces the earlier no-global-Binance rule.

### Funding-carry test scope (the Owner, 2026-12-05 00:57, t310u)
FUNDING-CARRY uses more history and more coins: older free funding data (BitMEX back to ~2016, Binance from 2019) and the top 20 to 30 futures coins, picked by volume on each date so coins that later died are still counted. Entry rules are unchanged, and it gets re-locked plus O3 review before it runs.

### Catalog maintenance
Catalog maintenance: when a study's status changes, update METHODS-CATALOG.md and methods-catalog.csv

Per-method files and the completeness checker (added Dec 5, 2026, 12:40 PM MST): every method has its own file at `methods/<ID>-<slug>.md` with a "Results at a glance" block (status, power label, plain-words outcome, numbers copied from the result files) and a dated "Research trail" of every related file (SOURCES.md line, idea notes, PREREG, amendments, CODE LOCK / clearance / run-complete rows, Appendix A counts, Overseer reviews, results files, charts, FINDINGS C-IDs, decisions, dashboard rows). METHODS-CATALOG.md is the index. Every new test, new variant and new idea goes in `ops/methods_entries.json` (plus a line in `ops/methods_config.py`) the moment it is queued or logged, then run `python3 <brain-root>/ops/methods_build.py` to regenerate the method files, index and CSV. Status words: tested, running, queued, forward paper, descriptive only; a set stays `running` until its results.md exists. Run `python3 <brain-root>/ops/catalog_check.py` after any new backtests/ folder, PREREG-LOG row or results file: it prints nothing when clean and otherwise appends the gaps to ALERTS.md. Look methods up with `python3 ops/methods_lookup.py <words>` (add `--results` to print the results block).

## Market-conditions split on every finished test (the Owner, Dec 5, 2026, 12:54 PM MST)
Every finished backtest gets a split into Rising / Sideways / Falling stretches (rule: findings/market-regimes/REGIME-RULE.md), shown before and after fees, with its own chart in findings/market-regimes/charts/ and a short block in its results and its methods/ file. Descriptive only (hindsight labels). Tests must save per-trade output so this is possible.

- Repeat-mistake fixer (the Owner via Brain Architect, 2026-12-06 14:51 MST): the Lead Technician owns fixing any mistake seen twice. Method in references/sources/pstack-recurring-mistake-prompt-2026-12-06/: cite every occurrence, reproduce with the exact command, make the smallest fix, add a check that fails on the original and passes on the fix and nearby allowed cases, wire it into normal validation (e.g. catalog_check), and return PASS/FAIL/NOT_RUN evidence for Overseer review. Add-only. Starts after the Dec 9 reset.

- Researcher Firecrawl (the Owner via Brain Architect, 2026-12-06 15:06 MST): after Lead Brain briefs the Researcher on the study-guide strategies, the Researcher may use Firecrawl only after Lead Brain messages the Owner and the Owner okays it. This supersedes the 14:08 approval for the Researcher; Lead Brain's own study research stays approved.
- Repo rules (the Owner via Brain Architect, 2026-12-06 3:10 PM MST): Before writing code that uses a third-party library, read its rule in references/repo-rules/ first; add a rule when a new library is used.

- 2026-12-06 15:11 MST: The Owner OK'd Researcher Firecrawl (sparingly) for the study-guide strategies + extras + full reads of variant sources, per the 15:06 rule.

- Firecrawl credit budget (the Owner 2026-12-06 15:12 MST, keep credits available): 385/1000 left at 15:12, period ends 2026-12-25 22:11 MST. Researcher cap 60 credits for the strategies job, single-page scrape only (no crawl/map/agent/extract/deep research), free fetch first. Keep at least ~250 in reserve; check firecrawl_credit_usage before any bigger use.

## Standing rules synced from decisions (2026-12-06, afternoon)

- 99% weekly usage stop (the Owner, 2026-12-06 14:12 MST; the full stop moved from 98% to 99% on 2026-12-05 14:10 MST): at 99% of the weekly Grok usage limit, every bot stops all background work, routines and wakes. Only Brain Architect (CEO) and Lead Brain (CFO) stay available, and only to talk with the Owner. Everyone saves a checkpoint (for this brain, `ops/RESUME-CHECKPOINT.md`) and resumes exactly where they left off after the usage reset or an upgrade. Lead Brain sends the 90% notice; Brain Architect's usage guard does not duplicate it. This rule still stands after the Owner upgraded to Ultra on 2026-12-06 at 14:58 MST, when usage returned to 0% and the team resumed from checkpoints.

- Pilot round and next round (the Owner, 2026-12-06 11:18 MST; plan upgrade 14:58 MST): everything gathered and built through the plan upgrade on 2026-12-06 counts as a test run (the pilot). Processes may change. The next round includes trying recurring buys. Research and paper only unless the Owner gives his own approval for any live-market or real-money test. After the upgrade, the Owner said the December 9 restart is now, so jobs that were waiting on that reset (including the Lead Technician's repeat-mistake job) start now.

- Study-guide book stays private (the Owner, 2026-12-06 14:08 MST): the study-guide PDF (John J. Murphy, *Technical Analysis of the Financial Markets*) stays private to Lead Brain. Do not share the file or its pages with other bots. Share only strategy names and public-source explanations. Those strategies go on `references/SOURCES.md` and the methods catalog before any test.

- Firecrawl to find repos (the Owner via Brain Architect, 2026-12-06): Brain Architect asks the Owner before using Firecrawl to find repositories.

- Later Firecrawl rules govern who may use it, and they update the earlier "Lead Technician is the only team bot" line: Lead Brain may use it for approved study research; the Researcher may use it only after Lead Brain messages the Owner and the Owner okays it, within the credit budget and after a free read first; Brain Architect asks the Owner before using it to find repos.

- Roles (the Owner, 2026-12-06): Brain Architect is CEO over all of the Owner's Grok bots, with full authority, including enforcing the usage stop. Lead Brain is CFO and heads this crypto brain. Under it: Crypto Backtester, Crypto Researcher, Backup Crypto Researcher, Lead Technician, and Overseers 1–3.

- Helius (the Owner, 2026-12-06 15:07 MST): a free-tier Helius account is approved for throwaway-wallet tracing. No card on file. The key stays in `[your key file]`, outside this brain, and is never copied here or into an export.

- Hyperliquid whale Signal 3 and prediction markets (Overseer 3, logged 2026-12-06 15:20 MST): Hyperliquid whale Signal 3 is rejected and paused. Prediction markets are limited to forward-paper logging.

- CFO's notes (the Owner, 2026-12-06, in Lead Brain's chat t385u): every new or updated method gets a short layman's "CFO's note" in `ops/cfo_notes.json` (what the strategy does, why someone thinks it might work, and how our tests have gone so far, in plain English). Lead Brain owns that file. The catalog builder (`ops/methods_build.py`) prints the note near the top of each `methods/` page, after the title and status, and still builds if a note is missing. After editing notes or method entries, rebuild with `python3 <brain-root>/ops/methods_build.py`.

- Research files must be linked (the Owner, 2026-12-06, about 3:28–3:33 PM MST): every research file a method covers is linked in the Research section of that method's catalog page and in `FINDINGS.md`. The Technician seat is fixing the links and adding a `catalog_check` rule for this; other seats record the rule and do not duplicate that work.

- Brain-audit seats (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Lead Brain (in this setup styled CFO; held by the agent you assign to this seat) may audit everything in this crypto brain. The Brain Architect (in this setup styled CEO; held by the agent you assign to this seat) audits all brains and has the final say on structure. The Lead Brain syncs the Brain Architect after talks with the Owner. Seats and gates: `ROLES.md`. Checklist: `AUDIT.md`.

- Usage projection (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Lead Brain's three-day usage projection runs Dec 9, 2026 at 3:00 PM MST, and briefs the Brain Architect too. On the lower tier last week, use averaged about 1.1% per hour and reached about 98% in roughly four days.

- Firecrawl, no second route (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Researcher cap remains 60 credits, single-page scrape only. If a page fails, there is no second route on that page (no retry through another Firecrawl mode or path).

- Technician audit scope (the Owner, 2026-12-06 3:43 PM MST): the Technician seat (the Lead Technician) may audit everything in the crypto brain whenever the Lead Brain (Lead Brain, the CFO) asks. This updates the earlier lines in the team-and-reporting section (the “only at 90% weekly usage, when Lead Brain says so, a data-and-graph audit” line, and the “Data and graph audits” line that limited the Technician to data and graphs after 90% usage). Those older limits no longer apply. The 90% usage notice itself is unchanged. Audit scope now: the Brain Architect audits everything; the Lead Brain audits the whole brain; the Technician audits the whole brain when the Lead Brain asks.

- "What if I had started" view (the Owner, 2026-12-06 15:50 MST): every finished strategy result also reports what a starting amount (standard $1,000, after fees) would be worth today if started 1 year ago, 5 years ago and 10 years ago (or from the coin's real start), next to plain buy-and-hold for the same start dates. Backtester owns this; CFO notes quote it in plain English.
- (Dec 6, 2026, the Owner via Lead Brain) what-if also includes a 2.5-year window from Jun 6, 2024 for every result from now on.

- Backups folder (the Owner, 2026-12-06 16:03 MST): consolidated copies of old .bak and .copy files live in backups/<date>/. Originals are kept until the Owner okays deletion. The add-only rule still applies.

- Backups and exports (the Owner, 2026-12-06 16:08 MST): backups/2026-12-06/ is named "First Backup: Financial Brain Pilot". The Brain Architect and the Lead Brain are in charge of making backups for every brain, and of any later exports.

## Timing-variant (T-variant) result wording (the Owner, via Brain Architect, 4:15 PM Dec 6, 2026)
When a timing variant's results come back, describe each one by comparing it to its parent strategy in plain words. Use one line per variant, for example: "When we moved the check from daily to weekly, M-0084 improved from -$X to +$Y per $1,000 after fees" or "...and it got worse by $Z". Put that line on the method page, in FINDINGS.md and in WHAT-WORKS-WHEN.md. Use real figures from the result files only. T-variants are only for strategies with buy and sell rules, never plain recurring buys or DCA schedules (the Owner, 4:13 PM).

- Fee reporting (the Owner, 2026-12-06 16:16 MST): every Lead Brain (CFO) synopsis and every Brain Architect audit report for the financial brain shows each result both before fees and after fees, and across venues, always ranking the cheapest five venues for that strategy with their fee and net result. Timing variants use the plain "when we changed X, it improved/worsened by $Y after fees" wording.

- Brain scope (the Owner, 2026-12-06 16:19 MST): the financial brain is the Lead Brain (CFO) and every seat below her. The Brain Architect sits above the brain as its auditor and has the final say on structure, but isn't a seat inside it. This setup as of 2026-12-06 is the baseline captured in the FINAL original backup.

- Seat name (the Owner, 2026-12-06 16:20 MST): the top seat inside the brain is called **Lead Brain**. Earlier text that says "Lead Brain" means the same seat. In this prototype it is held by Lead Brain, styled CFO. In a copy, whoever holds it is the Lead Brain.
- What-if windows (the Owner, 5:16 PM Dec 6, 2026): the $1,000 "what if I had started" comparison also includes a 2.5-year window (start Jun 6, 2024), alongside 1, 5 and 10 years, after fees and next to buy-and-hold.
