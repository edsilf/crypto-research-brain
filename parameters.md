# Parameters

Single place for this brain's tunable settings. Lead Brain (CFO) may adjust these from her data and must log every change here and in [[decisions]].

Safety limits can be tightened by Lead Brain at any time. Loosening them needs the Owner's OK.

Do not invent values. If a number is not written down yet, say `not set`.

## Data inputs

Lead Brain bases changes on:

- Grok Bot usage
- Firecrawl credit capacity
- `usage-pace-log.csv` (and `usage-pace-notes.md`, `usage-alert-state.json`)
- Backtest results (`backtests/LEDGER.md`, `backtests/PREREG-LOG.md`, `dashboard/`)
- What works (`dashboard/what-works.md`)
- [[DATA-INDEX]] — path index for those sources

## Research cadence

- **Current value:** not set as a formal cadence. Daily pulls already run under `scripts/daily-pulls/`.
- **Who can change it:** Lead Brain, from usage data, backtest results, and what works.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded as `not set`. Reason: wiki skeleton built with adaptability (the Owner, t99u); no formal cadence was written down yet.

## Firecrawl / usage budget per day

- **Current value:** no numeric daily Firecrawl cap is written down. Grok Bot usage is paced to about **0.595% of the weekly budget per hour** over a 168-hour week (`usage-pace-log.csv`, note at 2026-12-04 08:10 MST). The week ending at the reset on **2026-12-09 19:04 MST** is a setup week; its pace numbers are a rough estimate only (`usage-pace-notes.md`, 2026-12-04 11:14 MST). Plan recorded there: likely keep the current pace unless something clearly looks off.
- **Who can change it:** Lead Brain, from Grok Bot usage, Firecrawl credit capacity, and `usage-pace-log.csv`.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the existing pace target (0.595%/h) and setup-week note; Firecrawl daily cap left `not set`. Reason: wiki skeleton built with adaptability (the Owner, t99u); these figures were already in the usage-pace files, not newly chosen here.

## Number of active strategies

- **Current value:** **0** live. Six ranked X ideas are stubbed in `strategies/` at status `idea`. No trader bot until a strategy passes testing.
- **Who can change it:** Lead Brain may start, pause, or reprioritize idea, backtest, and paper work from results and usage data. Promoting a strategy to live still requires a passing test, and the Owner presses the buttons.
- **Change log:**
  - 2026-12-04 (America/Denver): set to 0 live, six stubs at `idea`. Reason: research-only phase at wiki build (the Owner, t96u and t99u).

## Backtest scope

- **Current value:** team practice already in force (batch-05 specs and `backtests/COST-RULE-*.md`): 100+ independent trades; t > 3.0 as a floor; a holdout; log the trial count and apply DSR and/or Holm when many rules are tried; pass/fail costs follow the binding COST-RULE files (Kraken-primary); sizing capped at 0.5% equity risk per trade and 1x exposure.
- **Who can change it:** Lead Brain, from backtest results and what works. Tightening the gates can be done anytime. Loosening a safety-like bar (for example the t > 3.0 floor or the cost floor) needs the Owner's OK.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the existing team scope. Reason: wiki skeleton built with adaptability (the Owner, t99u); these bars were already in team write-ups, not newly invented here.

## Risk-limit values

Canonical wiki page: [[safety/risk-limits]]. Current values:

- 0.5% risk per trade
- 2% daily stop
- max 5 open positions
- reward-to-risk at least 1.5 (gross: planned target distance / planned stop distance, before costs — Lead Brain written approvals, 2026-12-03)
- 1x exposure
- a stop with every buy

- **Who can change it:** Lead Brain may tighten these at any time. Loosening them needs the Owner's OK.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the agreed team limits. Reason: wiki skeleton built with adaptability (the Owner, t99u); values taken from the existing team risk wall and Lead Brain's written approvals, not newly invented here.

## Operating phase

- **Current value:** research only. Buy-time and options rules may come months later if the research pans out, stored as firm limits, with the Owner pressing the buttons.
- **Who can change it:** moving out of research-only, or adding a trader bot, needs a strategy that has passed testing and the Owner's OK. Lead Brain can log a recommended change here first.
- **Change log:**
  - 2026-12-04 (America/Denver): set to research only. Reason: The Owner approved the build on those terms (t96u) and asked for adaptability (t99u).

## Updates — Folded from the seed plan (2026-12-04)

The values below come from [`raw/seed-plan.md`](research-archive/seed-plan.md) and supersede the earlier "not set" or partial lines where they differ. Who can change a setting is unchanged: Lead Brain, from her data, with every change logged here and in [[decisions]]. Safety limits may be tightened anytime; loosening them needs the Owner's OK.

### Research cadence (updated)

- **Current value:** usage-saving check-in mode. The routine wakes only the Researcher, the Backtester, and Overseer 3, about every 3 hours (six check-ins a day). Overseers 1 and 2 stay reserved for money decisions. The Secondary Researcher stays paused unless Lead Brain says it is absolutely needed. The Lead Technician works on request (and on the 90% audit). Repetitive work runs as box scripts; scripts flag issues in [[ALERTS]] instead of waking a bot. Lead Brain runs the weekday morning crypto trend watch without Firecrawl and asks the Owner before using it.
- **Change log:**
  - 2026-12-04 (America/Denver): set from the seed plan §8. Reason: Lead Brain's seed plan is now the written cadence.

### Firecrawl / usage budget per day (updated)

- **Current value:** pace evenly from 0 to 100% over each weekly window (about 14.3% a day, or 0.595% an hour). Daytime work is twice the overnight pace. The only usage alert is at 90% (shared weekly total), after which Lead Brain and the Owner review cheaper ways to run the team. The pace log also records the crypto team's own share separately from the Owner's other Grok Bot use, and logs Brain Architect's usage apart (`usage-pace-log.csv`, `usage-pace-notes.md`, `usage-alert-state.json`). The week of 4 Dec 2026 is a setup week; treat its pace numbers as a rough estimate only. The overnight keep-awake ping stays off unless freezes become a consistent issue.
- **Firecrawl rule (seed plan §3):** the Lead Technician is the only team bot that may use Firecrawl, and only when it is truly needed, telling Lead Brain each time. Every other team bot needs a specific OK from the Owner or Lead Brain first. No numeric daily Firecrawl credit cap is written down; Lead Brain sets any cap from Firecrawl credit capacity and the usage-pace files.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the 14.3%/day, daytime 2× overnight, 90%-only alert, and Firecrawl role rule from the seed plan §3 and §8. Reason: Lead Brain's seed plan is now the written budget policy.

### Number of active strategies (updated)

- **Current value:** still **0** live. As of 4 Dec 2026, America/Denver, [`dashboard/what-works.md`](dashboard/what-works.md) counts 48 methods: **0 works**, **24 doesn't**, **24 not enough data**. Do not invent a second ledger. See [[methods]].
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the 0 / 24 / 24 count from `dashboard/what-works.md` via the seed plan §7. Reason: fold the seed plan's methods status into the parameter log.

### Backtest scope (updated)

- **Current value:** a method works only if it clears the full team bar at the Kraken-primary cost and the 2x hurdle (seed plan §4; [`dashboard/what-works.md`](dashboard/what-works.md)). A holdout pass alone is not enough: 70/30 holdout; 100+ trades; t > 3; Holm / DSR / PBO; walk-forward; 30 days of paper trading. Pass/fail costs stay in `backtests/COST-RULE-*.md` (Kraken-primary). R:R ≥ 1.5 is measured gross.
- **Change log:**
  - 2026-12-04 (America/Denver): added walk-forward and 30-day paper to the recorded bar, and pointed at the seed plan §4 and the COST-RULE files for costs. Reason: Lead Brain's seed plan is now the written scope.

### Risk-limit values (updated)

- **Current value:** unchanged numbers (0.5% per trade, a stop on every trade, max 1x exposure, 2% daily loss stop, at most 5 open positions), enforced in code for paper books. Additional kill-switch ideas from the seed plan §5, kept in the plan but not a loosening of the wall: down 2% today; watcher silent 2 hours; paper drawdown 1.5× the worst backtest. The live rungs of the RohOnChain promotion ladder are not in scope until the Owner approves a later phase. See [[safety/risk-limits]].
- **Change log:**
  - 2026-12-04 (America/Denver): recorded the extra kill-switch ideas from the seed plan §5. Reason: fold the seed plan. No limits were loosened.

### Operating phase (updated)

- **Current value:** research, backtests, and paper only. Later phases in seed plan §10 (buy-time rules, options rules, promotion toward live size) stay gated on research holding up and the Owner's own approval of that next step. Alerts-only help for the Owner trading by hand is the intended end state unless he later asks otherwise.
- **Change log:**
  - 2026-12-04 (America/Denver): recorded §10 gates and the alerts-only intended end state from the seed plan. Reason: fold the seed plan.

## Box uptime and keep-awake ping (added 2026-12-04, Brain Architect, per the Owner t101u)
- **Why:** the box froze 13 times on 2026-12-04, about 86% of the time since midnight (see `ops/box-watchdog/PAUSE-COUNT-2026-12-04.md`). The loggers that sample every 2 to 5 minutes lost most of the day's data. Lead Brain is designing the most efficient keep-awake ping, aiming for the most data captured per unit of usage.
- **Current value:** being set by Lead Brain. This supersedes the earlier "overnight keep-awake ping stays off" line, because freezes are now a consistent issue. Record the chosen interval, hours and estimated usage cost here once it's set.
- **Set by Lead Brain 2026-12-04 11:35 MT (the Owner t200u, "smallest possible usage while still effective"):** a one-day test. The routine `box-keep-awake-test-dec-4` pings every 5 minutes from 11:30 to 22:55 MT on Dec 4 only. Each ping runs one `date >> ops/keepawake-pings.log` Shell command and sends no message. The usage cost and pause count will be measured at 23:05 MT by `keep-awake-test-results-dec-4`, then reported to the Owner, who decides whether to keep it on, run it daytime only, or turn it off. The cost per week will be recorded here after that. The R1 gap rule applies to any pauses that remain.
- **Who changes it:** Lead Brain, from `ops/INCIDENTS.csv`, `ops/GAP-INTERVALS.md`, `heartbeat.log` and `usage-pace-log.csv`. Trade the ping interval off against weekly usage pace, and tighten or loosen it as the freeze data and usage numbers change.
- **Data rule (R1):** every INCIDENTS window counts as missing data in backtests and forward tests (helper `ops/gap_intervals.py`), and stale-quote keepalive rows are excluded. Sample counts and forward windows should be read with gap time removed.
- **Change log:**
  - 2026-12-04 (America/Denver): entry created. The value is pending Lead Brain's ping design.

## Backtest lookback window (added 2026-12-04, Brain Architect, per the Owner t109u)
- **Current value:** Jan 1, 2026 to Jan 1, 2027 (America/Denver), one full calendar year. Data after today doesn't exist yet, so runs cover Jan 1, 2026 up to the latest available day and get extended as December fills in. Keep the holdout or out-of-sample slice inside this window, per the validation bar.
- **Who changes it:** The Owner only (standing backtesting rule, t110u).
- **Change log:**
  - 2026-12-04: set by the Owner.
  - 2026-12-04 11:50: Lead Brain reports the Owner clarified in her chat that he wants at least a full year of history, and a bit more is fine. Runs now start Dec 1, 2025. Jan 1, 2026 to Jan 1, 2027 stays the headline year. A five-year backtest may come later. (Recorded by Brain Architect from Lead Brain's note. The standing rule in RULES.md is unchanged.)
  - 2026-12-04 11:53: The Owner extended the standing lookback window to Jan 1, 2022 through Jan 1, 2027 (five years). Current value updated. (t115u)

## Recurring buy schedule (added 2026-12-04, per the Owner in Lead Brain's chat)
- **Current value:** biweekly and monthly, 1 to 3 buys per interval, on BTC, ETH and SOL. Monthly candidates: the 1st of each month, and the 1st plus the 15th. The popular-timing candidates are every other Friday at 1 AM MT, or Sunday at 5 PM plus Friday at 1 AM MT. The final timing gets set from the backtest.
- **Fees:** the tests so far assumed about 1.6% per round trip (Kraken taker fees). They'll be rerun at the Owner's actual Kraken fee tier once he provides it, and Kraken Pro maker fees are far lower.
- **Who changes it:** The Owner; Lead Brain can tune the timing from data, with a logged reason.
  - 2026-12-04 13:22: The Owner extended the standing lookback window to ten years, Jan 1, 2017 through Jan 1, 2027, in Lead Brain's chat (t240u). Usage isn't a constraint for this; the Owner may buy extra.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
