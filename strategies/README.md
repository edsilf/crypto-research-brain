# Strategies

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


Status levels, the suggested plan for the ranked X ideas, and links to each stub. All six stubs start at status **idea**. Promoting a strategy requires a passing test; there is no trader bot until then. The Owner presses the buttons.

Tunable count of live strategies: [[parameters]]. Risk wall: [[safety/risk-limits]].

## Status levels

- **idea** — written up, not yet a pre-registered backtest that has passed the gates
- **backtested** — pre-registered, run, and written up under `backtests/`, with dates, fees, trade count, t-stat, and holdout
- **paper** — running in paper (see `backtests/paper-fleet/`) after a passing backtest
- **live** — only after a strategy passes testing, and only with the Owner pressing the buttons

## Suggested plan

1. Use **#3** (validation gates and coded risk limits) as the gate for everything else.
2. Backtest **#2** (trend-following with vol targeting) and **#4** (Kalman mean reversion).
3. Log live trade tapes for **#1** (pulse / trade-gap filter) rather than treating author P&L as evidence.
4. Use **#5** (rug funding-wallet graveyard) as a kill switch.
5. **#6** (six-agent desk) stays a process pattern, not a signal.

Team ratings already on the reference pages still stand. A stub at status `idea` does not override a REJECT or SHRINK of someone else's P&L claims.

## Stubs

| # | Page | Source | Status | Role in the plan |
|---|---|---|---|---|
| 1 | [[strategies/pulse-trade-gap-filter]] | 8no0x8 | idea | Log live trade tapes |
| 2 | [[strategies/trend-following-vol-targeting]] | 51bodila | idea | Backtest |
| 3 | [[strategies/validation-gates-and-risk-limits]] | RohOnChain + x_insider4 | idea | The gate |
| 4 | [[strategies/kalman-mean-reversion]] | Dan1ro0 | idea | Backtest |
| 5 | [[strategies/rug-funding-wallet-graveyard]] | mikoggez | idea | Kill switch |
| 6 | [[strategies/six-agent-desk]] | 0x_exit | idea | Process pattern |

Related team research already lives under `raw/research/` and `backtests/`. Use it; don't copy it over or overwrite it.

## Folded from the seed plan (2026-12-04)

From [`raw/seed-plan.md`](research-archive/seed-plan.md) §1 and §7: keep researching and testing all kinds of methods, especially exotic ones (pulse rhythm, wallet lineage, phi ratio). An overseer reject means no real money yet, not "stop testing."

The methods ledger stays in [`dashboard/what-works.md`](dashboard/what-works.md) (as of 4 Dec 2026, America/Denver: 0 works, 24 doesn't, 24 not enough data). Pointer page: [[methods]]. Do not invent a second ledger or copy those files here.
- [[strategies/recurring-buys-dca]]: recurring buys of the big three (the Owner's standard approach)

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
