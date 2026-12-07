# Risk limits

Firm risk wall for this brain. Current values are also listed in [[parameters]]. Lead Brain may tighten these at any time. Loosening them needs the Owner's OK. Every change is logged in [[parameters]] and [[decisions]].

Binding cost and venue rules already live in `backtests/COST-RULE-*.md` and `decisions/`. Those files stay authoritative for costs. This page does not replace them.

## Current limits

- **0.5% risk per trade**
- **2% daily stop**
- **Max 5 open positions**
- **Reward-to-risk at least 1.5** (gross: planned target distance / planned stop distance, before costs — Lead Brain written approvals, 2026-12-03)
- **1x exposure** (volatility targeting and Kelly may only lower size)
- **A stop with every buy**

## Kill switches

- Hit the 2% daily stop: no new risk that day.
- [[safety/rug-dev-graveyard]] — funding-wallet / deployer graveyard used as a veto / kill switch (#5 in the strategy plan).
- Missing, stale, or paused data: no new trade scored or opened on that data (see Lead Brain rulings R1–R2 in `decisions/`).

## Phase

Research only. There is no trader bot until a strategy passes testing. The Owner presses the buttons. Buy-time and options rules, if they come later, will be stored as firm limits here and in [[parameters]].

## Folded from the seed plan (2026-12-04)

From [`raw/seed-plan.md`](../raw/seed-plan.md) §5 and §3. The numeric wall above is unchanged. Extra kill-switch ideas kept in the plan:

- Down 2% today (already in the wall).
- Watcher silent 2 hours.
- Paper drawdown 1.5× the worst backtest.

The live rungs of the RohOnChain promotion ladder (small live size, then full) are not in scope until the Owner approves a later phase (seed plan §10).

**9 Dec 2026** is a no-entry day for all paper methods (the whole calendar day, America/Denver) until the FOMC release time is verified from an official Federal Reserve source and logged. Open positions keep their stops and targets. See `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md` and `decisions/2026-12-04-lead-brain-written-approvals.md` item 12.
