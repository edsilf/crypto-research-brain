# Backtests

Template for new backtest write-ups in this folder. Existing runs, ledgers, and binding cost rules already live here — do not move, overwrite, or chmod them.

Tunable scope: [[parameters]]. Risk wall: [[safety/risk-limits]].

## Already here

- `LEDGER.md`, `PREREG-LOG.md`, `TRIAGE.md`, `RERUN-NOTES.md`
- Binding `COST-RULE-*.md` files (authoritative for pass/fail costs and venue rules)
- Dated run folders (batch 07 and earlier pulse, timing, rug, and other tests)
- `paper-fleet/`, `preregs/`, `_shared/`, `_archive/`

New runs go in a new dated folder. Pre-registration is logged in `PREREG-LOG.md` before code. Costs follow the COST-RULE files (Kraken-primary unless a later ruling says otherwise).

## Template for a new results page

Copy this into `backtests/<YYYY-MM-DD>-<short-name>/results.md` (or the folder's existing results filename). Fill only measured figures. If something was not measured, write `not measured`. Do not invent data.

```md
# Backtest: <name>

- Date run:
- Strategy / stub:
- Status:
- Pre-registration (sha, PREREG-LOG entry):
- Dates (sample window):
- Holdout window:
- Venue / data source:
- Fees / cost rule applied:
- Trade count (raw / independent):
- t-stat:
- Holdout result:
- Trial count / multiple-testing correction (DSR, Holm):
- Verdict:
- Notes:
```

A rule does not pass on in-sample fit alone. Team practice: 100+ independent trades, t > 3.0 floor, holdout, and the binding cost floor. See [[parameters]] for the current scope.

## Folded from the seed plan (2026-12-04)

Validation bar, costs, and the methods ledger stay in place: [`raw/seed-plan.md`](../raw/seed-plan.md) §4, the binding `COST-RULE-*.md` files in this folder, [[methods]], and [`dashboard/what-works.md`](../dashboard/what-works.md). Paper fleet pointer: [[paper-fleet]]. Do not move or overwrite existing runs.
