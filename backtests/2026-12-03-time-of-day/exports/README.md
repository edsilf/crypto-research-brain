# Exports (Amendment 4, Time-of-day)

Built 2026-12-03 23:04 MST from already-published `results.md` tables and `results.json` equity / sensitivity objects. No backtest was rerun and no holdout was re-viewed.

- Markdown tables → one CSV per table (filename from the nearest heading).
- `equity_curve.csv` from the stored `results.json` equity curve (strategy vs baseline).
- `cost_sensitivity_headline.json` is a copy of the already-published headline sensitivity object, when present.

Trade-level series were not in the saved artifacts and were **not** recomputed (that would re-view the holdout). They are noted for the next rerun.
