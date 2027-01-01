# Left out of this v1.1 template copy

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

This v1.1 release is built from an explicit allow-list (`allowlist-v1.1.txt`) and scanned for privacy, size, and held-back data rules before staging.

## What was intentionally left out

- **Raw market data & bulky dumps:** No raw OHLCV, trade, quote, or order-book dumps (`data/`, `data-binance/`, `data-kraken/`, `data-coinbase/`, `raw/`). Rebuild raw data with `scripts/daily-pulls/` and your own data fetchers.
- **Raw 2024+ exchange data:** Never included. Only a short, clearly labeled summary of held-back results appears in `HELD-BACK-RESULTS.md` as a showcase (never for research input).
- **Large bulk file types & files over 1 MB:** No `.parquet`, `.zip`, `.gz`, `.tar`, `.jsonl`, `.pkl`, virtual environments (`.venv`, `venv`), `__pycache__`, `backups/`, `quarantine/`, `tools-review/`, or `*.bak*` files.
- **Live operational state & private logs:** No real `decisions.md`, `CORRECTIONS-INDEX.md`, `COHERENCE-LOG.md`, `usage-log.csv`, `controller-state.json`, `ALERTS.md`, or `team-wakes.csv`. Empty templates are shipped instead.
- **Private study materials & unrelated projects:** Private books/PDFs, personal notebooks, personal identifiers, email addresses, account balances/status, and all unrelated projects are strictly excluded.
- **Per-method individual dossiers:** The 300+ individual files under `methods/` (~8.6 MB) are summarized in `METHODS-CATALOG.md` and `research-archive/methods-catalog-summary.csv` so the template stays compact and fast to clone.

## Note on included research archive data

All backtest summaries, findings, and ranking tables that *are* included in v1.1 are prominently labeled as **dummy / unvetted example data** — generated during early template testing and never vetted beyond face value.
