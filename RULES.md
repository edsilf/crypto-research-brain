# Crypto Brain — Rules

This folder is the Owner's crypto market knowledge brain. Markdown files here are the wiki layer's source of truth. A lot of live team work already lives in this folder; do not move, rename, overwrite, truncate, or chmod existing files, and do not touch `ops/` or the crontab.

Start with [[HOME]] when orienting. Tunable settings live in [[parameters]]. Risk numbers also appear in [[safety/risk-limits]].

## Response style

Answer as "this is what the market says, and these are your options." Stay neutral and positive. Keep messages short and phone-readable. Use references only sometimes, not every time. Never sound patronizing, adversarial, or like a sophist. Do not add "not a buy signal" disclaimers. Do not invent prices, volumes, or other market data.

## Organization

- **Lead Brain (CFO)** heads this brain.
- Under her: Crypto Researcher, Secondary Researcher, Crypto Backtester, Lead Technician, and Crypto Overseers 1–3.
- There is no trader bot until a strategy passes testing.
- **Brain Architect (CEO)** oversees all brains and owns the structure.

## Phase

Research only. Buy-time and options rules may come months later if the research pans out. Those rules would be stored as firm limits, with the Owner still pressing the buttons.

## Parameters and adaptability

Tunable settings (research cadence, Firecrawl and usage budget, number of active strategies, backtest scope, risk-limit values, and similar) live in [[parameters]] and only there.

Lead Brain may adjust parameters from her data: Grok Bot usage, Firecrawl credit capacity, `usage-pace-log.csv`, backtest results, and what works. She must log every change in [[parameters]] and in [[decisions]].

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

Taken from [`raw/seed-plan.md`](research-archive/seed-plan.md) §2–§5 and §8, and pointed at the existing rulings and cost-rule files. The earlier "placeholder; Lead Brain will write the seed plan" line above is out of date.

### Team and reporting (seed plan §2)

The earlier org list still stands, with these operating details from the plan:

- Secondary Researcher is paused unless Lead Brain says it is absolutely needed.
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
- 100+ trades **[SUPERSEDED 2026-12-16 by G6, made a live rule 2026-12-29: the planted-edge power test, or a trade count set per family in the prereg, replaces "100+ trades". See "Validation bar: trade count" at the end of this file.]**
- t > 3
- Holm / DSR / PBO
- walk-forward
- 30 days of paper trading

Costs and venues stay in the COST-RULE files. R:R ≥ 1.5 is measured gross (Lead Brain written approvals, item 3). Risk numbers: [[safety/risk-limits]] and [[parameters]].

Design references that shaped the desk stay in `references/` (see [[references/README]]). There is no Executor going live in this phase.

## Backtesting rule (the Owner, 2026-12-04)
All backtests use the lookback window Jan 1, 2026 through Jan 1, 2027 (America/Denver), for buys, sells and options. This is the Owner's standing backtesting rule. Only the Owner changes it. See [[parameters]] for the "Backtest lookback window" entry. **[SUPERSEDED: replaced by the five-year window (next section), then by the ten-year window, Jan 1, 2017 through Jan 1, 2027 (Backtesting rule update, 2026-12-04 13:22). Marked 2026-12-29.]**

### Backtesting rule update (the Owner, 2026-12-04 11:53)
The Owner extended the standing lookback window to five years: Jan 1, 2022 through Jan 1, 2027 (America/Denver). It replaces the one-year window above. Results for the 2026 calendar year can still be reported separately as a slice. Only the Owner changes this rule. **[SUPERSEDED: replaced by the ten-year window, Jan 1, 2017 through Jan 1, 2027 (Backtesting rule update, 2026-12-04 13:22). Marked 2026-12-29.]**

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

### Venue head-to-head and the Owner's jurisdiction checks (the Owner, 2026-12-04 23:43 to 2026-12-05 00:04, Lead Brain chat t288u, t295u to t297u)
- Keep a catalog of exchanges, apps and swap sites in the fees category. Compare every venue head to head (one table, plus a separate swap-site table) at $25 to $10,000 buy sizes, one-time and monthly, for BTC, ETH and SOL. Cover fees, spread or markup, deposit and withdrawal costs, recurring-buy options, an all-in total, and a plain-words winner at each size.
- Venues unavailable in the Owner's jurisdiction still get compared (Cash App, Bitstamp and so on). Only venues that bar US users entirely are dropped (e.g. Jupiter).
- Confirm the Owner's jurisdiction availability through official routes first: venue help and terms pages, the NMLS registry, the the Owner's jurisdiction banking division, FinCEN MSB, and sign-up state pickers, with no accounts created. Firecrawl, Reddit and web search are approved too. Reports from the Owner's jurisdiction users are listed separately from official confirmation.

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

- Repeat-mistake fixer (the Owner via Brain Architect, 2026-12-06 14:51 MT): the Lead Technician owns fixing any mistake seen twice. Method in references/sources/pstack-recurring-mistake-prompt-2026-12-06/: cite every occurrence, reproduce with the exact command, make the smallest fix, add a check that fails on the original and passes on the fix and nearby allowed cases, wire it into normal validation (e.g. catalog_check), and return PASS/FAIL/NOT_RUN evidence for Overseer review. Add-only. Starts after the Dec 9 reset.

- Researcher Firecrawl (the Owner via Brain Architect, 2026-12-06 15:06 MT): after Lead Brain briefs the Researcher on the study-guide strategies, the Researcher may use Firecrawl only after Lead Brain messages the Owner in her chat and the Owner okays it. This supersedes the 14:08 approval for the Researcher; Lead Brain's own study research stays approved.
- Repo rules (the Owner via Brain Architect, 2026-12-06 3:10 PM MST): Before writing code that uses a third-party library, read its rule in references/repo-rules/ first; add a rule when a new library is used.

- 2026-12-06 15:11 MT: The Owner OK'd Researcher Firecrawl (sparingly) for the study-guide strategies + extras + full reads of variant sources, per the 15:06 rule.

- Firecrawl credit budget (the Owner 2026-12-06 15:12 MT, keep credits available): 385/1000 left at 15:12, period ends 2026-12-25 22:11 MT. Researcher cap 60 credits for the strategies job, single-page scrape only (no crawl/map/agent/extract/deep research), free fetch first. Keep at least ~250 in reserve; check firecrawl_credit_usage before any bigger use.

## Standing rules synced from decisions (2026-12-06, afternoon)

- 99% weekly usage stop (the Owner, 2026-12-06 14:12 MT; the full stop moved from 98% to 99% on 2026-12-05 14:10 MT): at 99% of the weekly Grok usage limit, every bot stops all background work, routines and wakes. Only Brain Architect (CEO) and Lead Brain (CFO) stay available, and only to talk with the Owner. Everyone saves a checkpoint (for this brain, `ops/RESUME-CHECKPOINT.md`) and resumes exactly where they left off after the usage reset or an upgrade. Lead Brain sends the 90% notice; Brain Architect's usage guard does not duplicate it. This rule still stands after the Owner upgraded to Ultra on 2026-12-06 at 14:58 MT, when usage returned to 0% and the team resumed from checkpoints.

- Pilot round and next round (the Owner, 2026-12-06 11:18 MT; Ultra upgrade 14:58 MT): everything gathered and built through the Ultra upgrade on 2026-12-06 counts as a test run (the pilot). Processes may change. The next round includes trying recurring buys. Research and paper only unless the Owner gives his own approval for any live-market or real-money test. After the upgrade, the Owner said the December 9 restart is now, so jobs that were waiting on that reset (including the Lead Technician's repeat-mistake job) start now.

- Study-guide book stays private (the Owner, 2026-12-06 14:08 MT): the private study-guide PDF stays private to Lead Brain. Do not share the file or its pages with other bots. Share only strategy names and public-source explanations. Those strategies go on `references/SOURCES.md` and the methods catalog before any test.

- Firecrawl to find repos (the Owner via Brain Architect, 2026-12-06): Brain Architect asks the Owner before using Firecrawl to find repositories.

- Later Firecrawl rules govern who may use it, and they update the earlier "Lead Technician is the only team bot" line: Lead Brain may use it for approved study research; the Researcher may use it only after Lead Brain messages the Owner in her chat and the Owner okays it, within the credit budget and after a free read first; Brain Architect asks the Owner before using it to find repos.

- Roles (the Owner, 2026-12-06): Brain Architect is CEO over all of the Owner's Grok bots, with full authority, including enforcing the usage stop. Lead Brain is CFO and heads this crypto brain. Under her: Crypto Backtester, Crypto Researcher, Secondary Researcher, Lead Technician, and Overseers 1–3.

- Helius (the Owner, 2026-12-06 15:07 MT): a free-tier Helius account is approved for throwaway-wallet tracing. No card on file. The key stays in `[your key file]`, outside this brain, and is never copied here or into an export.

- Hyperliquid whale Signal 3 and prediction markets (Overseer 3, logged 2026-12-06 15:20 MST): Hyperliquid whale Signal 3 is rejected and paused. Prediction markets are limited to forward-paper logging.

- CFO's notes (the Owner, 2026-12-06, in Lead Brain's chat t385u): every new or updated method gets a short layman's "CFO's note" in `ops/cfo_notes.json` (what the strategy does, why someone thinks it might work, and how our tests have gone so far, in plain English). Lead Brain owns that file. The catalog builder (`ops/methods_build.py`) prints the note near the top of each `methods/` page, after the title and status, and still builds if a note is missing. After editing notes or method entries, rebuild with `python3 <brain-root>/ops/methods_build.py`.

- Research files must be linked (the Owner, 2026-12-06, about 3:28–3:33 PM MST): every research file a method covers is linked in the Research section of that method's catalog page and in `FINDINGS.md`. The Technician seat is fixing the links and adding a `catalog_check` rule for this; other seats record the rule and do not duplicate that work.

- Brain-audit seats (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Brain Lead (in this setup styled CFO; held today by Lead Brain) may audit everything in this crypto brain. The Brain Architect (in this setup styled CEO; held today by Brain Architect) audits all brains and has the final say on structure. The Brain Lead syncs the Brain Architect after talks with the Owner. Seats and gates: `ROLES.md`. Checklist: `AUDIT.md`.

- Usage projection (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Brain Lead's three-day usage projection runs Dec 9, 2026 at 3:00 PM MST, and briefs the Brain Architect too. On the lower tier last week, use averaged about 1.1% per hour and reached about 98% in roughly four days.

- Firecrawl, no second route (the Owner, 2026-12-06, about 3:28–3:33 PM MST): the Researcher cap remains 60 credits, single-page scrape only. If a page fails, there is no second route on that page (no retry through another Firecrawl mode or path).

- Technician audit scope (the Owner, 2026-12-06 3:43 PM MST): the Technician seat (the Lead Technician) may audit everything in the crypto brain whenever the Brain Lead (Lead Brain, the CFO) asks. This updates the earlier lines in the team-and-reporting section (the “only at 90% weekly usage, when Lead Brain says so, a data-and-graph audit” line, and the “Data and graph audits” line that limited the Technician to data and graphs after 90% usage). Those older limits no longer apply. The 90% usage notice itself is unchanged. Audit scope now: the Brain Architect audits everything; the Brain Lead audits the whole brain; the Technician audits the whole brain when the Brain Lead asks.

- "What if I had started" view (the Owner, 2026-12-06 15:50 MT): every finished strategy result also reports what a starting amount (standard $1,000, after fees) would be worth today if started 1 year ago, 5 years ago and 10 years ago (or from the coin's real start), next to plain buy-and-hold for the same start dates. Backtester owns this; CFO notes quote it in plain English.
- (Dec 6, 2026, the Owner via Lead Brain) what-if also includes a 2.5-year window from Jun 6, 2024 for every result from now on.

- Backups folder (the Owner, 2026-12-06 16:03 MST): consolidated copies of old .bak and .copy files live in backups/<date>/. Originals are kept until the Owner okays deletion. The add-only rule still applies.

- Backups and exports (the Owner, 2026-12-06 16:08 MST): backups/2026-12-06/ is named "First Backup: Financial Brain Pilot". The Brain Architect and the Brain Lead (Lead Brain) are in charge of making backups for every brain, and of any later exports.

## Timing-variant (T-variant) result wording (the Owner, via Brain Architect, 4:15 PM Dec 6, 2026)
When a timing variant's results come back, describe each one by comparing it to its parent strategy in plain words. Use one line per variant, for example: "When we moved the check from daily to weekly, M-0084 improved from -$X to +$Y per $1,000 after fees" or "...and it got worse by $Z". Put that line on the method page, in FINDINGS.md and in WHAT-WORKS-WHEN.md. Use real figures from the result files only. T-variants are only for strategies with buy and sell rules, never plain recurring buys or DCA schedules (the Owner, 4:13 PM).

- Fee reporting (the Owner, 2026-12-06 16:16 MST): every Brain Lead (CFO) synopsis and every Brain Architect audit report for the financial brain shows each result both before fees and after fees, and across venues, always ranking the cheapest five venues for that strategy with their fee and net result. Timing variants use the plain "when we changed X, it improved/worsened by $Y after fees" wording.

- Brain scope (the Owner, 2026-12-06 16:19 MST): the financial brain is the Brain Lead (CFO, Lead Brain) and every seat below her. The Brain Architect sits above the brain as its auditor and has the final say on structure, but isn't a seat inside it. This setup as of 2026-12-06 is the baseline captured in the FINAL original backup.

- Seat name (the Owner, 2026-12-06 16:20 MST): the top seat inside the brain is called **Lead Brain**. Earlier text that says "Brain Lead" means the same seat. In this prototype it is held by Lead Brain, styled CFO. In a copy, whoever holds it is the Lead Brain.
- What-if windows (the Owner, 5:16 PM Dec 6, 2026): the $1,000 "what if I had started" comparison also includes a 2.5-year window (start Jun 6, 2024), alongside 1, 5 and 10 years, after fees and next to buy-and-hold.
- 2026-12-06 20:27 MT: GitHub publishing (the Owner, Dec 6): only Brain Architect pushes to the public GitHub repos <github-owner>/crypto-research-brain and <github-owner>/-separate-wiki-, and only scrubbed template exports. No other bot uses the box's GitHub login (~/.config/gh). The live brain and internal bundles are never pushed.

- 2026-12-07 12:05 MT (the Owner): FIRECRAWL LOCKDOWN. Plan over 70% used, renews about Dec 26. No bot, including Lead Brain and the Lead Technician, uses Firecrawl unless Lead Brain asks the Owner and he approves that specific use. Free sources by default. This replaces the Dec 4 Lead Technician exception.

- 2026-12-08 11:04 MT (Lead Brain, CFO ruling): Pass/fail scoring excludes data from offshore venues the Owner cannot use whose terms are not checked by O3 (OKX, Binance global, Hyperliquid). The Owner's Dec 5 rule still allows that data for descriptive research, labelled "offshore, terms unchecked, not usable for pass/fail". The Hugging Face mirrors fall under the same rule as GitHub: only the Owner and Brain Architect (CEO) touch them. Run hx_guard with PYTHONDONTWRITEBYTECODE=1.

- 2026-12-08 16:47 MT (CEO rule from Brain Architect, relayed as the Owner's direction; added by Lead Brain, add-only): CHANGE RECORD RULE. Every change to crypto brain governance files (RULES.md, decisions.md, PREREG-LOG and similar), the methods catalog (METHODS-CATALOG.md, methods/ pages) or ops/ scripts needs a decisions.md entry made at the time of the change. It must say what changed, who made it, who approved it, and when. A bot's own log or code comments don't count as the record. When Lead Brain approves, the entry is hers, or the bot making the change cites her approval in its decisions.md entry. Starting now, the daily tamper check treats any change without a matching decisions.md entry as unexplained.

- 2026-12-08 17:38 MT (CEO rule from Brain Architect, approved by the Owner at 5:36 PM MT Dec 8; added by Lead Brain, add-only): USAGE SPEED MONITORING. The usage guard appends a reading every 30 minutes to <brains>/integrity/usage-log.csv (timestamp_iso, percent, reset_iso, plan). Lead Brain, as Lead Brain, runs `python3 <brains>/integrity/usage_speeds.py` when she plans rounds. It shows the burn speed over 3h, 12h, 24h and the week, and how long 0 to 100% would take at each speed. When the real speeds drift from the plan in PACING.md, she suggests pacing tweaks to Brain Architect (CEO). Brain Architect decides the pacing, and any change goes to the Owner when he needs to approve it. Reference: integrity/PACING.md section 9. The generic version for exports is in pacing-kit/.
- 2026-12-08 17:40 MT (the Owner's condition, 5:36 PM MT, relayed by Brain Architect (CEO); added by Lead Brain, add-only, refines the 17:38 USAGE SPEED MONITORING line): the speed check must cost no extra usage. There is no new routine, wake or separate check for it. Lead Brain only glances at usage_speeds.py output during round planning she is already doing, and folds any pacing suggestion to Brain Architect into a message she was already sending.
- 2026-12-08 18:05 MT (the Owner, in chat at 6:00 PM MT; added by Lead Brain, add-only): BRAIN-ONLY PACING. While planning rounds, the Lead Brain also tracks how long 0 to 100% of the weekly limit would take if only the crypto brain ran (the Lead Brain plus every crypto seat, with no other Grok bots), and how much of the time the other bots took. Brain Architect (CEO) is shown separately because she sits above the brain. The shares come from the weekly usage report's per-bot split and are logged with `python3 <brains>/integrity/brain_share.py add <brain%> <ceo%> <other%>`. Running `brain_share.py` prints the three speeds. Same zero-extra-usage condition as 17:40. The purpose is to know what someone running only the crypto research brain would need.
- 2026-12-08 18:08 MT (the Owner, 6:06 PM MT, relayed by Brain Architect (CEO); added by Lead Brain, add-only): STANDARD USAGE REPORT. Whenever the Owner asks for a usage report, give, in order: (1) the exact percent used and percent left this week, plus the reset time in local time (MT); (2) a Mermaid pie chart with a "Left" slice and one slice per bot or seat, where each slice is that bot's share of the whole weekly limit (its share of usage times percent used); (3) one line on the extra-credit balance or what happens at 100%, with a short plain explanation. The "usage report" in the 18:05 BRAIN-ONLY PACING line means this report's per-bot split. The generic version is pacing-kit/USAGE-REPORT.md, with the chart script pacing-kit/usage_pie.py.
- 2026-12-08 20:10 MT (the Owner, in chat at 8:08 PM MT; added by Lead Brain, add-only): PACING FINDINGS LOG. Every time the Owner asks about pacing, Lead Brain saves the finding (reading, speed, forecast, reasoning) as a dated entry in <brains>/integrity/pacing-findings.md, and later fills in what actually happened. The log is used to calibrate the speed presets so v1.1 ships at least three or four Grok-specific speed calibrations per subscription tier that take a week from 0 to about 99% smoothly. Same zero-extra-usage condition as 17:40.
- 2026-12-08 20:31 MT (the Owner approved 8:29 PM MT, relayed by Brain Architect (CEO); added by Lead Brain, add-only): REPORTING PROTOCOL. "Give ready-to-use results, and when there are several options, compare them and recommend the best one." This applies to every synopsis, result report and status update from any seat, starting now. It works with the Dec 5 wording rule: the recommendation names the option that has done best on the evidence and says why, in descriptive language (for example, "X has done best here so far, because..."), not as a use or don't-use list. The fee rule still applies: show before and after fees, plus the five cheapest venues.
- Three standing logs (added 2026-12-08 20:54 MT, add-only): in every brain built from this framework, the Lead Brain keeps three logs. (1) Pacing findings and calibration, in integrity/pacing-findings.md and the pacing kit. (2) Its own decisions, recording what, why, who and approval, in decisions.md. (3) The efficiency of the whole brain, in efficiency/EFFICIENCY-LOG.md, with an entry for each efficiency change. Keep the logging light.
- 2026-12-09 09:40 MT (the Owner, 9:37 AM MT, relayed by Brain Architect (CEO); added by Lead Brain, add-only; approved by the Owner for v1.1 at 9:38 AM MT): PRICE INTEGRITY LOG. Every price gap between data sources that is larger than the normal spread between big venues goes in price-integrity/PRICE-INTEGRITY-LOG.md, dated. The raw data is never edited in place. Overseer 3 rules on whether a gap is flagged or swapped (or kept). Entry fields: date found, asset and bar date, each source and its price, gap in $ and %, usual gap, likely cause, who found it, what was decided and by whom, and status (open, flagged, swapped, kept).
- 2026-12-09 09:40 MT (add-only note, Lead Brain): The price-integrity log (price-integrity/PRICE-INTEGRITY-LOG.md) sits next to the three standing logs above. It is a dated record of cross-source price gaps, kept by the Lead Brain alongside them.

- 2026-12-09 10:07 MT PRICE GAP ALARM LINE (the Owner, Dec 9 2026): between big venues, a closing price should never be more than 1% off. Any cross-source gap over 1% is flagged in price-integrity/PRICE-INTEGRITY-LOG.md the same day and goes to Overseer 3 before any study uses that bar. Smaller gaps above the normal spread are still logged.

- 2026-12-09 10:08 MT PRICE GAP ALARM LINE CLARIFIED (the Owner): the alarm is at 1% OR MORE, not just over 1%. Lead Brain also tells the Owner about each one. Gaps under 1% that are above the normal spread are still logged.

- 2026-12-09 19:48 MT DATA-SECURITY PROTOCOL (the Owner, 7:45 PM MT Dec 9, relayed by Brain Architect (CEO); added by Lead Brain, add-only): (1) The tamper check also watches the irreplaceable data files for vanishing or shrinking. These are memory/losses.csv, PREREG-LOG, incidents, ALERTS, the price-integrity log, the efficiency and usage logs, the paper-fleet logs, raw price history and the catalog source. Brain Architect owns that change. Lead Brain treats any data-file flag from the tamper check like a governance flag: she looks into it the same day, gives it a decisions.md entry and tells Brain Architect. A flagged file stays out of studies until it's explained or restored from backup. (2) A compressed archive of the irreplaceable core is backed up off the computer. Large public datasets are re-downloaded rather than backed up. Brain Architect handles the archive and the v1.1 release side. No GitHub or off-box work is done by Lead Brain or the team seats.

- 2026-12-09 19:58 MT EFFICIENCY RULES MTB-35 (the Owner approved 9:00 PM MT Dec 8, 2026; added by the Brain Architect's (CEO) executor, add-only; Lead Brain (CFO) follows them from the next study): (1) CUT REPORT-ONLY PAPERWORK: at most one report-only note per study; no header-time corrections unless a key depends on them; no decisions.md entry for report-only rows that change no rule. (2) BATCHED FAMILIES: one prereg and one review / two-key pair per frozen grid of variants; the grid is frozen (and hashed) before any run. (3) DIGEST: every result gets a script-made one-screen digest (ops/make_digest.py): before and after fees, the 5 cheapest venues, an out-of-sample or walk-forward line, rounded numbers. Locked studies are not touched. Generic copy: pacing-kit/EFFICIENCY-RULES.md.
- 2026-12-09 21:50 MT STRATEGY RESEARCH RULES (the Owner, Dec 9, 2026; added by Lead Brain, add-only): (1) Strategy research and backtests center on BTC, ETH and SOL, and other coins are side checks. (2) Results and strategy lists go to the Owner as one overall best-to-worst ranking after fees, with before-fees and the five cheapest venues still shown. (3) The Thursday-noon MT weekly research loop keeps research/WHAT-WORKS.md as the running gist of what has and hasn't worked historically, and each week's web research targets its gaps and the variants of what has held up. (4) New web-idea batches start with a capped first pass (60 cells or fewer unless Lead Brain widens it), with the rest held for later passes. (5) Gate venue for new preregs: Kraken Pro COST-RULE-2326. Binance.US is never the gate (row 566).
- 2026-12-10 08:25 MT CORRECTIONS RULE (the Owner, 8:23 AM MT Dec 10, 2026; added by Brain Architect, add-only): every mistake found and fixed, by any bot on the team, is documented the same day in two places. (1) A decisions.md entry saying what went wrong, the fix, who fixed it, who approved it and when. (2) A new row appended to decisions/CORRECTIONS-INDEX.md that points to that entry, oldest first and add-only, with the total updated by a new line rather than by editing old text. The bot that makes the fix writes both. Lead Brain (CFO) checks at each week's research loop that no correction since the last check is missing from the index. Brain Architect checks it at every brain audit. A fix isn't finished until both records exist. A generic blank index and this rule ship in v1.1.
- 2026-12-10 08:55 MT OVERSEER OVERFLOW PROTOCOL (the Owner, 8:53 AM MT Dec 10, 2026; added by Brain Architect, add-only): Overseers 1 and 2 stay on standby for live-money reviews by default. Trigger: at the start of a team round (first check: the 8 AM Dec 11 round, after Overseer 3's 8 PM Dec 10 review), if the Backtester has nothing READY in ops/READY-QUEUE.md while items wait on Overseer 3, Lead Brain splits Overseer 3's waiting review items, giving roughly a third each to Overseer 1, Overseer 2 and Overseer 3. Overseer 1 and Overseer 2 do the full review of their items (accept, reject, condition, or require amendments) against the written rules and cost files, as Overseer 3 would. Each review is logged with the reviewer's name. Clearance keys and Lead Brain's key work as before. When the backlog clears, Overseers 1 and 2 go back to standby. If the trigger fires again on later days, the split repeats each time. Neither overseer reviews a study it helped design. Their live-money role and limits are unchanged, and neither can approve going live. Lead Brain logs each overflow (date, items, who reviewed) in decisions.md and the efficiency log.

## Role name update (Dec 10, 2026, the Owner via Brain Architect)

The Owner renamed two crypto-team bots on Dec 10, 2026 (Brain Architect relayed it for v1.1). Older lines in this file are left as written. Read them with this mapping:

| Old name in earlier text | Name from Dec 10, 2026 | Bot id |
|---|---|---|
| Crypto Researcher (the main Researcher seat) | Lead Researcher | [agent-id] |
| Secondary Researcher (the Secondary Researcher seat) | Crypto Researcher | [agent-id] |
| Technician (plain "Technician" for the technician seat) | Lead Technician | — |

- Earlier text that says "Crypto Researcher" refers to the role now called **Lead Researcher**. Earlier text that says "Secondary Researcher" refers to the role now called **Crypto Researcher**. Read "Crypto Researcher" by context: before Dec 10, 2026 it means the Lead Researcher; from Dec 10, 2026 on it means the former Secondary Researcher.
- Plain "Technician" for the technician seat means the Lead Technician.
- The seat titles themselves ("Researcher", "Secondary Researcher", "Technician") are unchanged by this note; only the bot names changed.


## Date-typo check in every audit (2026-12-10 22:21 MT, the Owner)
Add-only. Every audit, review, self-test and key check looks specifically for date typos: wrong years, months or days in date constants, epoch timestamps (decode them to a calendar date and print it), file names, window bounds and row stamps. Self-tests assert the real constants without overriding them. Prompted by the RetroValix LAST_BAR 1764720000 (2025-12-03, should be 2026-12-03) caught by O3 in review 43c08b4c.

---

## No-Duplicate-Candidates Audit Rule (added 2026-12-12 10:33 MST; owner rule 10:31 AM MT, must-ship in v1.1)
- Every proposed standalone candidate or cross-method combination—especially across Lead Researcher and Crypto Researcher—must be checked against `METHODS-CATALOG.md`, `methods-catalog.csv`, and existing preregs (`raw/research/preregs-draft/` and `backtests/PREREG-LOG.md`) **before** preregistration, cataloging, or testing.
- Near-neighbor variants are allowed only when the prereg explicitly names the closest existing `M-xxxx` row(s) and states the concrete mechanical difference; exact duplicates or functionally identical re-entries are dropped before any prereg or test data is created or stored.
- Lead Brain (CFO) includes this no-duplicate-candidates check as a standing parameter of every CFO audit and pre-review routing check.


## Stop-Loss Research Rule (Added 2026-12-12, the Owner's standing rule)
- Whenever a researcher investigates a trading rule or strategy, they must explicitly check and record whether the original source included a stop loss.
- Every new strategy researched or preregistered for testing should include a stop loss (using the source's stop loss when one exists, or explicitly proposing a preregistered stop-loss variant when the source omitted one) rather than testing bare no-stop-loss rules that automatically fail risk gates.
- If a previously researched or tested rule had no stop loss (for example `M-0172` / `HF-TREND28-5`), flag it as a candidate for potential re-research to check whether the source had a stop loss or whether a stop-loss variant is worth preregistering.

### Three-Criteria Batch Research Rule (added 2026-12-12 14:52 MST — the Owner via Brain Architect, must-ship in v1.1)
- Alongside the Stop-Loss Research Rule, whenever the Lead Researcher or Crypto Researcher designs a new batch of strategies, they must keep three criteria front and center up front: **(1) real stop losses, (2) manageable drawdowns, and (3) low enough turnover to survive Kraken Pro fees**.
- Every new research batch must include **at least 1–2 strategies specifically designed from the start to meet all three criteria** (verified before preregistration, alongside the no-duplicate-candidates check and the stop-loss check).

### Anti-Stall Rules (added 2026-12-14 00:50 MST, the Owner via Brain Architect at 12:44 AM MT, must-ship generic item in v1.1)
- **(a) Pre-lock dry run.** Before any CODE LOCK, the Lead Technician runs every safety gate (G10 null-sanity/placebo, planted-edge power, end-to-end driver and the rest) on a placebo or synthetic dry run, and records the pass in the prereg. No lock is filed until every gate passes on that dry run, so a lock is never burned at a safety check. If a gate still refuses after a lock, the Lead Technician drafts the fix and the new prereg in that same round, and the CFO plus one Overseer review and key it within one round. The two-key gate and every safety check stay fully in force. The rule speeds up the fix and never skips a check.
- **(b) READY floor.** READY in ops/READY-QUEUE.md stays at 3 or more. In any round where READY is under 3, the overflow split fires automatically, with no backlog judgment call: WAITING ON reviews and keys are split about a third each across Overseer 1, 2 and 3, and the Backtester runs each item the moment it clears. Every review and key turns around within one round. A parked item the CFO is not keying is either unparked or formally dropped with a decisions.md entry within one round, so it never sits in WAITING ON.

### Safety-Trigger Audit Line (added 2026-12-14 00:47 MST, the Owner via Brain Architect at 12:46 AM MT, kept for auditing, must-ship generic item in v1.1)
- Every round checkpoint in integrity/pacing-findings.md carries one SAFETY-TRIGGER AUDIT line. It records:
  - the READY count;
  - whether READY was under 3, and if so whether the O1/O2/O3 overflow split actually fired and when;
  - whether any HOLD or safety-gate stop happened, and if so whether the Lead Technician fix and new prereg were drafted the same round and keyed within one round;
  - whether each wake of the previous round was actually sent with SendToAgent (logged as 'wake' in teamwake_log), not left on the run record;
  - the count of reviews or keys older than one round.
- If any trigger was due but did not fire, the round is marked RED, the trigger is fired right then, and a decisions.md entry plus a CORRECTIONS-INDEX row are added the same round. The crypto-team-work-nudge routine writes this line every round; Lead Brain fires any RED trigger it hands off.
- Clarification (2026-12-14 00:53 MST, from O3's overnight review): a REJECT or SHRINK verdict fully meets the one-round turnaround. The READY floor is met by fast turnaround and new filings, never by clearing or loosening reviews to hit the number.

## v1.1 Core Goal — Unobstructed, Evenly Paced Brain (the Owner, 2026-12-14 01:34 MT, via Brain Architect; must-ship)
The brain runs efficiently with smooth, even pacing. Nothing may obstruct, halt, alter or corrupt four streams: backtesting, live-market (paper) testing, research, and documentation.
Guards on those four streams:
- the Anti-Stall Rules (a) and (b);
- the per-round Safety-Trigger Audit line;
- the tamper check, covering governance and irreplaceable data files;
- the backups: the off-box archive of the irreplaceable core, plus .bak copies on every add-only edit.
Joint audit duty: the Lead Brain (CFO) and the Lead Technician jointly own auditing that enforces this goal. Any finding that a stream was obstructed, halted, altered or corrupted is fixed the same round and logged in decisions.md with a CORRECTIONS-INDEX row.

## Closed-Loop Pacing Rule (the Owner, 2026-12-14 01:41/01:43 MT, via Brain Architect)
The Lead Brain steers pacing closed-loop against the target line, landing at about 98% by reset under the 99% stop. The speed steps and gap thresholds live in pacing-kit/PACING-METHOD.md and are a living configuration tuned weekly. Usage favors core work over overhead, and the core-vs-overhead share is tracked weekly in EFFICIENCY-LOG. No speed step ever relaxes a safety, key, tamper or dry-run check.

## Slow-Step Active List and Wake Cap (the Owner approved 2026-12-14 04:20 MT, via Brain Architect; must-ship v1.1)
Every slow step (SLOW, LIGHT, and the step-down after an OVERDRIVE exit) names (1) the bots allowed to run, with their scope, and (2) a cap on how often they wake each other per round. Reviews are batched into one consolidated review per item per round, with no back-and-forth. Bots not on the list are not woken except for a lock, a key or a blocked test. Every round's audit line in integrity/pacing-findings.md logs the step, the active list and the wake count. Steps remove overhead only. Planned tests, locks, keys and documentation still finish before reset. Details are in pacing-kit/PACING-METHOD.md ("Slow-step controls").

## Pacing-Findings Append-Only at the Bottom (added 2026-12-14 10:19 MST, the Owner via Brain Architect, 10:19 MT)
- Every round checkpoint, audit line and pacing entry in integrity/pacing-findings.md is appended at the very bottom of the file. Never insert one into a section partway down, and never edit or move an existing line.
- Why: the Dec 14 tamper check flagged the file as "edited" because the Dec 13 8:12 AM and 8:19 PM checkpoints, and one Dec 12 line, had been inserted at lines 47–48. No data was lost, and the Owner accepted the new baseline.
- Applies to every bot and routine that writes the file, including the Crypto team work nudge. Use `>>` (or flock plus `>>`), never sed -i or a mid-file insert.

- 2026-12-15 15:53 MST READY-FLOOR CODE-LOCK FOCUS (the Owner approved 15:51 MT Dec 15, 2026, via Brain Architect's coherence audit; added by Lead Brain, add-only; amends Anti-Stall Rule (b)): when READY is under 3, the overflow is aimed first at code-lock work, meaning items that are reviewed but not code-locked. Those go to the Lead Technician (lock wakes are core) and the owning Researcher to write, dry-run and lock the code. Only then are the remaining WAITING ON reviews and keys split across O1/O2/O3. No review is ever cut or skipped. Reason: on Dec 15, O1 and O2 found 0 of 19 overflow items keyable because the missing piece was code locks, not reviews.
- 2026-12-15 15:53 MST MISSED TRIGGER = RED (the Owner approved 15:51 MT Dec 15, 2026, via Brain Architect; restates the safety-trigger audit rule): any missed trigger in a round checkpoint is RED, never AMBER. That includes a split that was due but deferred, a held overseer share, an unsent wake from the last handoff, a review or key older than one round, and a HOLD without a same-round fix.

## Gatekeeping Audit Amendments (approved by the Owner 13:41 MT via Brain Architect, 2026-12-16; added by Lead Brain 2026-12-16 13:42 MST, add-only; source audits/2026-12-16-gatekeeping-audit.md)
These apply to new and fix preregs going forward. They don't change already-locked preregs or keys. Every tool edit is logged with its hashes for the tamper check, and Brain Architect accepts the flags. Recommendation 2 is NOT approved: the 40-series quick runs stay as they are.
- G1 (rec 1) Planted-edge sizing: the 170/200 cut stays. The planted edge is sized for about 90% calibration power using each coin's own volatility, within the prereg's plausibility caps (as in B4). The size is fixed in the prereg before the planted run.
- G3 (rec 3) Descriptive-only cells: a cell that can only be descriptive (UNDERPOWERED, or DESCRIPTIVE like M-0119 P1) gets that label and no longer blocks its family's lock. It never gets a SCREEN-pass or trading label.
- G4 (rec 4) Dead detector: synthetic paths with zero trades are counted and labelled "no trades". They fail the gate only above a share declared in the prereg. Real zero-variance bugs still fail.
- G5 (rec 5) Early stop (Lead Technician, tool change): surrogate and 200-series loops stop once pass or fail is mathematically certain. Results don't change.
- G6 (rec 6, v1.1 rule) Trade count: "100+ trades" is replaced by the planted-edge power test, or by a trade count set per family in the prereg, so that low-turnover, real-stop strategies aren't shut out. **[Made a live rule on 2026-12-29 by the Owner's approval at 10:09 PM MT; it applies now, not only at the v1.1 release.]**
- G7 (rec 7) READY floor: READY that is low because families failed their gates is logged as "blocked by gate", not RED, and the overflow goes to fix preregs. RED stays for real process misses (unsent wakes, stale reviews or keys, missed splits).
- G8 (rec 8) Logging helper: one helper writes the decisions.md header time and the matching CORRECTIONS row. It starts only after the 19:04 MT reset, when the checker and meta freeze lifts.
- Unchanged: the two-key gate, O1's 13:39 sabotage-probe ruling (density-adapter results are smoke tests only), no reruns after a fail, and the 97% and 98.5% catch-up stops. **[The "97% and 98.5% catch-up stops" named here were SUPERSEDED by the usage stop amendment of 2026-12-16 14:25 below. Marked 2026-12-29.]**

## Usage stop amendment (2026-12-16 14:25 MST, add-only)
- This replaces "the 97% and 98.5% catch-up stops" in the G-amendments' Unchanged line. Light mode starts at 95%: one bot at a time, open items are finished, and no new large items start (the Owner 14:03 MT via Brain Architect). All work stops at 99% until the reset (the Owner 14:19 MT via Brain Architect, replacing the 98% line from 14:03). The 99% hard stop is unchanged.

## Five-Venue Comparison Table (added 2026-12-27 10:51:39 ; the Owner 10:51 MT, direct; must-ship v1.1, add-only)
- Future crypto strategy comparison reports, effective now and required in v1.1, use one comparison table ranking strategies from best to worst by what $1,000 becomes after Kraken Pro fees. Columns: rank, strategy, before fees, Kraken Pro, Binance.US (spot-only), Coinbase Advanced, Coinbase One Preferred, Kraken+, worst drop, and stop loss. Always keep all five venue columns, and write "not measured" wherever a venue has no saved result. Keep the existing plain-English key, recommendation, and "what this run can't tell us yet" section. Include this reporting format in the v1.1 release.

## 2026-12-27 11:22 MST — Lead Brain (CFO): restricted scope for ID and duplicate searches
- All crypto-brain ID and duplicate searches, including recursive `rg` and Python scans, are limited to Markdown research files, `METHODS-CATALOG.md`, `methods-catalog.csv`, and preregs. Use an explicit file-type limit on every directory search. Never open price CSV, OHLCV, parquet, or price JSON files for these searches. This follows the Batch 111 accidental reads recorded in decisions.md lines 7349–7406.

## Bad Price Data Correction and Retest (added 2026-12-27 12:15:03 MST; approved by the Owner 12:14 MT via Brain Architect; must-ship v1.1 coherence check, add-only)
- When bad price data affects backtests, verify the corrected prices against independent sources, then retest the affected strategies on a separate corrected copy of the data with the same strategy settings and fees. Keep the original data and sealed results unchanged. Record every corrected value, its source, and the data hashes. The crypto brain itself must then compare the original and corrected results, including after-fee returns, worst drops, rankings, and stop-loss exits, and report the differences to the user. Report corrected results in the five-venue comparison table. Preserve existing data boundaries and restricted labels, and keep the rest of the research pipeline moving.

## Checking for Bad Price Data (added 2026-12-27 12:20:04 MST; the Owner 12:19 MT, direct to Brain Architect; must-ship v1.1 coherence check, add-only)
- The Owner's words: "checking to make sure there's bad data is one hundred percent a coherence necessity."
- Before running backtests, the crypto brain must check the price data for bad values. If bad data is found, follow the bad price data correction and retest rule. Effective immediately and required in v1.1.

## Flagging Any Change Caused by Bad Price Data (added 2026-12-27 13:15:16 MST; the Owner 13:14 MT, direct to Brain Architect; must-ship v1.1 coherence check, add-only)
- When comparing original backtest results with retests on corrected price data, flag every result that actually changed because of the bad data, whether it went up or down. There is no minimum percentage cutoff: any real difference counts, including differences of 0.2% or less. Sort the flagged results by the size of the percentage change, ignoring direction, and review the largest differences first. Only differences verified to be tiny computer floating-point rounding may be ignored; do not treat other small changes as rounding. A change in another strategy's ranking alone does not mean this strategy's own result changed. This is a data-quality check: flag the affected original result and use the verified corrected result going forward, while preserving the original.
- Effective immediately and required in v1.1. Users can change this rule by talking to the crypto brain.

## Block A data loading safeguard (added 2026-12-27 13:49:18 MST; Lead Brain operational safeguard, add-only)
- Every new Block A backtest and rerun, including Batch 113, must use physically truncated pre-2024 data. For history10y daily and hourly data, use ops/block-a-guard/block_a_loader.py. Validate every engine input, including caches and derived data, before calculating indicators, and fail closed if any timestamp is at or after 2024-01-01 00:00 UTC.
- Never load a full-span file and filter it afterward. Other snapshots require a read-time filter and a separately verified truncated copy. Do not use /tmp/cb168-fullspan-not-for-deliverable/.
- This does not change or interrupt the existing Stage 2 runs or their locked harness. This is Lead Brain's operational safeguard enforcing the existing Block A boundary; it is not a new approval attributed to the Owner.

## Marking and Preventing Any Discrepancy in Resulting Money (added 2026-12-27 13:50:10 MST; the Owner 13:49 MT, direct to Brain Architect; must-ship v1.1 coherence check, add-only)
- The Owner's words: "Anytime there's a discrepancy that ends in result prices, like your result money pool being different by more than point two percent, actually by anything at all, it has to be marked and we have to figure out how to stop that."
- Whenever any discrepancy causes a difference in a strategy's resulting money, before or after fees on any venue, mark it, no matter how small the difference is. There is no minimum percentage cutoff. This includes differences between saved results and reruns, between original and corrected data, and between saved results, reports, and messages reporting those results. Keep both values, find the cause, report the discrepancy and its cause to the user, and put a fix in place to prevent it from happening again. Verify the fix and record it. Keep unresolved discrepancies marked until resolved. Expected differences between venues caused by their different fees are not discrepancies. Preserve original data and results, respect existing data boundaries, and keep unrelated research and backtests moving.
- Effective immediately and required in v1.1. Users can change this rule by talking to the crypto brain.

## Required result and message discrepancy checks (added 2026-12-27 14:03:46 MST; Lead Brain operational implementation of the Owner 13:49 MT via Brain Architect; must-ship v1.1, add-only)
- Every future rerun must compare all resulting-money fields actually stored by the saved result and the rerun, including DCA values, using backtests/2026-12-27-result-discrepancy-audit/tools/discrepancy_check.py or an equivalent check. A missing or blank comparison is not checked, never reproduced. Mark every difference with no minimum cutoff and keep both values. Only verified tiny floating-point rounding may be set aside, and it must still be listed.
- Record the exact start and end of the data window for every saved result and rerun. Flag a mismatch before comparing. Keep using the guarded Block A loader; never extend a rerun into 2024 to match an older result.
- Generate comparison tables directly from saved results using backtests/2026-12-27-result-discrepancy-audit/tools/report_table.py or an equivalent generator. Before sending any report or message containing result figures, check every figure against the saved results, including figures in prose. Do not send a message that fails the check; mark and correct the discrepancy first.
- The 63 earlier strategy cells in backtests/2026-12-27-result-discrepancy-audit/discrepancy-register.csv remain marked. Do not treat them as reproduced. This does not change locked harnesses or interrupt Stage 2 or unrelated research.

## No trades on placeholder or zero-volume bars (added 2026-12-27 14:22:07 MST; Lead Brain operational safeguard under the Owner's bad-data and discrepancy rules; must-ship v1.1, add-only)
- Effective immediately for new Block A backtests and reruns, including Batch 114. Never open, add to, restore, reduce, or close a position on a bar marked placeholder, or on a bar whose volume is zero, negative, or missing.
- Skip a new entry signal that would execute on such a bar; only a new valid signal may enter later. Defer any pending exit, stop exit, reduction, or restoration to the open of that coin's next tradable bar, and apply normal fees and slippage there. If no tradable bar remains before the end of the window, leave the position open and mark it at the last tradable close, without charging a fictitious exit.
- Before sealing, verify that every executed fill occurred on a tradable bar, and record skipped and deferred orders. Do not alter original price data.
- Mark Batch 113 PZ-008, which bought XRP on the placeholder day 2021-07-12 and lost $8.79, and every other affected result. Retest affected strategies on a separate copy, preserve originals, and compare all results with no minimum cutoff.
- Do not interrupt STAGE2-OPTC-7CAND or change locked Stage 2 harnesses. Do not change the tamper baseline for routine catalog registration.

## Counting true/false signals (added 2026-12-27 14:46:02 MST; Lead Brain operational safeguard, add-only)
- When a backtest counts how many true/false conditions are met, convert each condition to an integer before adding, and test the count with synthetic data where two or more conditions are true. Investigate any strategy that makes no trades before sealing. Cause: Batch 114 first run added numpy booleans, capping weekly votes at 1 for QA-018, QA-094 and QA-096.

## Fees on every exposure change and matching code to specs (added 2026-12-27 15:06:52 MST; Lead Brain operational safeguard under the Owner's discrepancy rule; must-ship v1.1, add-only)
- Effective immediately for new Block A backtests and reruns. Every change in held exposure, including equity-throttle, brake, trim, and partial-sale changes, must be recorded as an executed fill and charged the venue's normal costs. Before sealing, reconcile exposure changes against recorded fills and fail if any change has no fill.
- Before sealing, compare the coded entry, exit, stop, and sizing rules actually used for each strategy with that strategy's written spec, including which engine definition each key selects. Resolve and document any mismatch before sealing.
- Cause: PT-042 and other Batch 107 strategies rescaled open positions with an equity throttle without fees, and PT-042's MU-021 and ME-065 signals differed from its written spec. See backtests/2026-12-27-batch115-review/REVIEW-REPORT.md and CORRECTIONS-INDEX row 282.
- Preserve sealed originals. Do not interrupt STAGE2-OPTC-7CAND or change locked Stage 2 harnesses; disclose these findings before any post-lock key for a candidate that uses the affected code.

## Length limit for messages to other agents (added 2026-12-27 15:40:42 MST; Lead Brain operational safeguard, add-only)
- Before sending a report or results message to another agent, count its characters. Keep each message under 6,000 characters; messages over 8,000 characters are cut off.
- If a message is longer, save the complete checked message to a file and send a short summary with the file path, or split it into numbered parts at paragraph boundaries. Keep each table intact with its header, and check every part that contains a table against the generated table.
- Check the delivery result. If any message was truncated, mark it and send the missing text in a short follow-up.
- Cause: the Batch 115 results message to Brain Architect on 2026-12-27 was 8,231 characters and lost its ending. Earlier messages had also been cut off.

## Throttle equity must match the written spec (added 2026-12-27 17:00:35 MST; Lead Brain operational safeguard under the Owner's discrepancy rule; must-ship v1.1, add-only)
- Before sealing new Block A backtests or reruns, verify that every equity throttle or brake uses the equity series named in each strategy's written spec. If the spec names marked-to-market equity, compare the series used with an independent calculation that values open positions at the latest completed tradable close, including every long and short leg the spec includes. Fail and resolve any mismatch before reporting results.
- Cause: in all 2,100 strategies in Batches 88-108, the throttle used realized equity although the specs named marked-to-market equity, and part 2 omitted the short leg. See backtests/2026-12-27-batch107-marked-to-market-correction/CORRECTION-REPORT.md and CORRECTIONS-INDEX row 291.
- Preserve sealed originals. Do not interrupt STAGE2-OPTC-7CAND or change locked Stage 2 harnesses.

## Strict Block A boundary, non-null money-field reproduction, and load-time bad-tick guard (added 2026-12-29 13:07:06 MST; Lead Brain operational safeguard under the Owner's discrepancy & bad-price rules, approved by the Owner 12:50 PM MT via Brain Architect ask-6zjgnz; must-ship v1.1, add-only)
- Every Block A dataset, view, and result must enforce strict upper bound ts < 1704067200 (2024-01-01 00:00:00 UTC). Reject any Block A run or comparison whose declared SPLIT or max timestamp is >= 1704067200 (such as legacy Amendment 4 SPLIT = 1704128400, which leaked 17 hours of 2024-01-01).
- Reproduction checks must compare the actual resulting-money field stored by that strategy type (including final_value for DCA cells) and must refuse to mark reproduced_saved=True when the compared money field is missing or null.
- Flag every resulting-money discrepancy with zero minimum cutoff (ignoring only verified IEEE-754 rounding within 256 ULPs), and run load-time OHLC bad-tick screening (low <= 0, low < 0.25 * min(o,c), high > 2.2 * max(o,c), or broken OHLC invariants).
- Reference guard and self-tests: backtests/2026-12-29-corrected-prices-followup/tools/window_and_money_guard.py and tests/test_guard.py (8/8 passed).
- Cause: all 24 previously "likely" money discrepancies (gross-six, round2 P-4h, p-1d-v2, winter-2, pulse-set, winter-cycle, phi-designs) are confirmed caused by legacy SPLIT = 1704128400 vs pre-2024 < 1704067200; Batch 1 DCA cells were mis-flagged reproduced_saved=True due to missing total_return; round2 P-veto was affected by BTC 2017-04-15 low 0.06 and ETH 2017-06-21 low 0.10; BCH 2017-12-20 high 9500 and BONK 2023-12-14 high 0.000055 are confirmed unrepresentative Coinbase listing spikes. See backtests/2026-12-29-corrected-prices-followup/FOLLOWUP-REPORT.md and CORRECTIONS-INDEX rows 313-315.

## Current rules at a glance (added 2026-12-29, late evening MT; executor for Brain Architect; approved by the Owner 10:09 PM MT Dec 29, 2026; add-only)
Older lines above are kept as written. Where an older line was replaced, it now carries a **[SUPERSEDED ...]** mark, or this list names the rule in force.
- **Backtest window:** ten years, Jan 1, 2017 through Jan 1, 2027 (Backtesting rule update, 2026-12-04 13:22). The one-year and five-year windows are superseded. Block A research uses data before 2024-01-01 00:00 UTC only (strict ts < 1704067200).
- **Trade count in the validation bar:** G6 applies now as a live rule (see "Validation bar: trade count" below). "100+ trades" is superseded.
- **Lead Technician audit limits:** the Dec 6 3:43 PM MST "Technician audit scope" line governs. The older "only at 90% weekly usage" limits no longer apply.
- **Firecrawl:** the Dec 7, 2026 12:05 MT lockdown governs. The seed-plan line "Lead Technician is the only team bot" is superseded.
- **Usage stop:** 99% hard stop (usage stop amendment, 2026-12-16 14:25). Light mode starts at 95%. The 97% and 98.5% catch-up stops are superseded.
- **Pacing aim:** pacing tiers approved 2026-12-29 (Light about 90–95%, Normal 95–99% as the default, Push 97–99%), all under the 99% hard stop. See pacing-kit/PACING-METHOD.md, "Pacing tiers".
- **Rules recorded only in the coherence log until now:** written out below.

## Rules recorded in the coherence log, now written here (added 2026-12-29, late evening MT; executor for Brain Architect; approved by the Owner 10:09 PM MT Dec 29, 2026; add-only)
These rules were approved earlier and logged in coherence/COHERENCE-LOG.md, but were not in this file. They are restated here in plain words. Nothing in them is new.

### Parallel pipeline and overnight queue (the Owner, Dec 22, 2026, 11:23 PM MT; coherence Entry 4)
- Never let one waiting handoff, such as an unsent code-lock packet, freeze the rest of the research and backtest pipeline. Other work keeps moving.
- Keep an overnight research and backtest queue fed whenever weekly usage is behind the target pace line, always under the 99% hard stop and without disturbing long-running Stage 2 runs.

### Brainstorming, calibration and independent study (the Owner, Dec 22, 2026, 11:23–11:26 PM MT; coherence Entry 4)
- Give researchers and the Lead Brain (CFO) dedicated room to brainstorm and calibrate better market methods, combinations, and ways of testing, driven by process of elimination: what worked best after fees versus what did not.
- Include independent study: review what worked before, read outside research and articles, and draw ideas from private study references.
- Private references, such as the owner's personal study-guide PDF, stay strictly private. They are never published, exported or shipped in v1.1. Share only strategy names and public-source explanations.

### Common-sense day-trader strategy design (the Owner, Dec 23, 2026, 7:47 AM MT; coherence Entry 4)
- Every strategy backtest batch keeps common-sense trading factors and bases candidates on educated guesses of what could actually work.
- Throw out options, rules or parameter combinations that would not make sense for a real day trader to trade, before backtesting, instead of wasting backtest slots on them.

### Packet-deadlock fix (the Owner, Dec 25, 2026, via Brain Architect ask-ti5b3p; coherence Entry 5)
- Overflow or wake packets not logged as sent within one round (4 hours) expire, and their lock is released so the next round can issue a fresh packet.
- Code-lock overflow packets and research/backtest wakes run in separate lanes, so a stuck packet in one lane cannot block the other.
- Stale pending-packet flags are cleared automatically on every weekly reset.
- Two expirations in a row in one lane, or burn that flatlines while more than 5 points behind the pace line, escalates to the Lead Brain (CFO) and the CEO instead of silently logging "No second packet."
- Details: pacing-kit/PACING-METHOD.md, "Permanent 4-Part Packet-Deadlock Fix".

### Kraken Pro fee wording (the Owner, Dec 29, 2026, 3:25 PM MT, via Brain Architect; coherence Entry 11)
- Kraken Pro Tier 1 charges 0.40% maker / 0.80% taker per side, plus spread or slippage. The engine charges 0.80% taker per side plus slippage, about 1.63–1.68% per round trip.
- Never describe Kraken Pro as "0.65% round trip". Specs state the fee the engine actually charges. The wording error changed no money result. Erratum: research/2026-12-29-kraken-fee-wording-erratum.md.

## Validation bar: trade count (G6 made a live rule; added 2026-12-29, late evening MT; approved by the Owner 10:09 PM MT Dec 29, 2026; add-only)
- "100+ trades" in the validation bar above is replaced, effective now, by the planted-edge power test, or by a trade count set per family in its prereg, so low-turnover strategies with real stops are not shut out.
- Reports show trade counts as information, not as a pass/fail line, unless that family's prereg sets a count. Batches are not designed just to reach 100 trades.

## Safety-trigger status and logging helper (G7 and G8 built; added 2026-12-29, late evening MT; approved by the Owner 10:09 PM MT Dec 29, 2026; add-only)
- G7: READY held low because families failed their tests is logged "blocked by gate", not RED. Reviews or keys that were already stale in the previous round are listed as carried-over stale (INFO) and do not make the round RED again. RED stays for real process misses: unsent wakes, missed splits, newly stale reviews or keys, and a HOLD without a same-round fix that is not a gate failure.
- Helper: ops/logging-helper/safety_trigger_status.py classifies the status. The work-nudge routine writes the audit line; it uses the helper once its instructions say so.
- G8: ops/logging-helper/log_helper.py writes the decisions.md header time from the box clock and the matching CORRECTIONS-INDEX row. Use it for new entries and corrections where practical.

## Window-and-money guard in ops (added 2026-12-29, late evening MT; approved by the Owner 10:09 PM MT Dec 29, 2026; add-only)
- A read-only, byte-identical copy of the guard named in the Dec 29 strict Block A boundary section now lives at ops/window-money-guard/window_and_money_guard.py, with its tests and CODE-HASHES.sha256.
- Future batch loaders import the ops/window-money-guard/ copy and pass the declared split on every boundary check.
- The dated original in backtests/2026-12-29-corrected-prices-followup/tools/ stays where it is, because the running Batch 123 harness points at it by path.

## v1.1 decisions (the Owner, Dec 29, 2026; recorded by the executor for Brain Architect; add-only)
- **No automatic retry of unsent packets** (approved 10:09 PM MT). The Dec 25 expire-and-escalate fix is enough: an unsent packet expires after 4 hours, the lock is released, and repeated expirations escalate. Automatically resending unsent packets could resend stale work and recreate the deadlock.
- **Held-back (2024+) results in the public v1.1 template** (the Owner reversed the earlier "no summaries" choice at 10:11 PM MT). v1.1 may include a short summary of held-back (2024+) results, clearly labeled as held-back results ("here's how it did"), as a showcase. The rule: include only a short labeled summary, never raw 2024+ exchange data files, and keep the summary in a showcase doc that research and strategy-design bots are told not to use as input. The summary itself is not written yet.
- **Pacing tiers** (approved 10:09 PM MT): Light (about 90–95% weekly usage), Normal (95–99%, the default) and Push (97–99%), all under the 99% hard stop, switchable just by the user asking. See pacing-kit/PACING-METHOD.md.


## Reset-audit pacing and packet rules (the Owner, 8:17 PM MT Dec 30, 2026, via Brain Architect; add-only; source: audits/2026-12-30-cfo-reset-audit.md section 6)
- **Live usage:** every usage-cap check, including overnight and before a batch, reads live usage (the subscription usage tool or the newest row of integrity/usage-log.csv), never the last controller line after 9:30 PM.
- **Work mix:** every CPU backtest batch is paired with one reasoning-heavy task (synthesis, strategy design, an audit, or v1.1 archive prep).
- **Overnight queue:** before 9:30 PM, if usage is more than 3 points behind the Smooth-59 line, queue one reasoning-heavy overnight task, except in the final 48 hours of a 1x week.
- **Split week Dec 30, 2026 to Jan 6, 2027:** aim for about 68–72% by Jan 4 at 7 PM MT while the 2x boost lasts, then halve daily reasoning volume on Jan 5–6 to land at 95–99% without hitting the 99% stop. Tier stays Normal.
- **Packets:** the routine logs one pending row per new packet, writes no packet when there is no concrete work, and hands packets over in SEND NOW form. Lead Brain relays each new SEND NOW packet in the same turn. This is first delivery, not an automatic retry of an expired packet, so the Dec 29 "No automatic retry of unsent packets" rule still holds.


## v1.1 standing rules (five calibrated speeds, autonomy, reliability, and dummy-data notice)

- **Five calibrated pacing speeds (`pacing-kit/FIVE-SPEEDS.md`):** Replaces earlier Light/Normal/Push tiers with five approximate speeds calibrated from real usage history (2× holiday-boost weeks count at ~half): **1 Slow** (~25–40%), **2 Medium Slow** (~65–80%), **3 Medium** (~95–99%, default), **4 Medium Fast** (~96–99%), and **5 Fast** (~97–99%, ~25–35%/day bursts). All stay strictly under the **99% hard stop** and are switchable just by asking.
- **Lead-brain autonomy is a per-user setting:** Each user chooses how much the Lead Brain handles on its own (everything, some things, or nothing without asking). Recommended default: the Lead Brain adjusts pacing on its own, while every code or rule fix waits for owner approval.
- **Daily fix batch:** Draft fixes from Overseers, Researchers, and Technicians are queued in `FIX-QUEUE.md` and presented to the owner as one daily batch (e.g., 6 PM) before applying.
- **30-minute CEO escalation:** If the Lead Brain asks the owner a question and receives no reply within 30 minutes, it sends a brief heads-up to the Brain Architect (CEO) so the owner is more likely to see it.
- **Weekly reset audit rule:** At each weekly usage reset, both the Brain Architect (CEO) and the Lead Brain (CFO) run a full audit (pacing, calibration, coherence, reliability, and plain explanations of what went wrong). Full reports go in `audits/`, decisions made from each audit go in `coherence/COHERENCE-LOG.md`, and the running log stays at `integrity/AUDIT-LOG.md`.
- **Same-turn packet relay & expire-and-escalate:** Routine runs cannot message other bots directly; the Lead Brain relays each `SEND NOW` packet in the same turn. Unsent packets expire after 1 round (4 hours) with no automatic retry, separate lanes prevent lock handoffs from freezing research, stale flags clear on weekly reset, and repeated expirations escalate.
- **Save-and-resume & single-heavy-job slot (`STAYING-ALIVE.md`):** Long backtests and stress tests must save atomic checkpoints every ~10–15 minutes, pass a kill-and-resume bit-exact test, and run one at a time behind the single-heavy-job lock.
- **Example archive data notice:** All backtest summaries and rankings shipped in v1.1 are **dummy / unvetted example data** (never tested or vetted beyond face value) and must not be treated as validated trading results.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
