# Left out of this template copy

Raw data and bulky material were not copied. Rebuild raw data with the fetch scripts and `scripts/daily-pulls/`.

Files over 20 MB, listed rather than copied (paths are inside the original brain):

- `backtests/2026-12-03-round-number-levels/results.json` (about 314 MB, full per-trade results)
- `raw/quotes/coinbase/trades/2026-12-04.csv.gz` (about 51 MB)
- `raw/quotes/coinbase/trades/2026-12-05.csv.gz` (about 30 MB)
- `raw/quotes/coinbase/trades/2026-12-06.csv.gz` (about 44 MB)
- (virtual-environment libraries over 20 MB — pyarrow, scipy, numpy — were also left out with their virtual environments)

Folders left out: `backups/`, virtual environments (`.venv`, `.venv-phi`, `venv`), `tools-review/` (cloned third-party repos), `quarantine/`, every backtest `data/`, `data-binance/`, `data-kraken/` and `logs/` folder, every `__pycache__`, every `*bak*`/`backups-*` snapshot folder.

File types left out: parquet, zip, gz, tar, jsonl, html/htm page dumps, logs, pid/lock files, mp4, ttf, pkl, `*.bak*`, `*.copy`, ALERTS files, usage and team-wake logs, `raw.json` third-party dumps, csv/json/txt over 1 MB (over 300 KB inside `backtests/`), and images and PDFs other than generated result charts.

Also removed because they point at the original Owner's location or name a third-party person in an image: `raw/research/sources/<state>/` (a location-specific state regulator report and note) and one result chart whose title named a third-party researcher (`findings/market-regimes/charts/02_bars_*.png`).
