# Repo rules index

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


Short usage rules so team bots stop guessing third-party APIs. Research and paper use only. Live trading, withdrawals, and wallet moves need the Owner's approval. Checked 2026-12-06 (America/Denver). Add a new file here when a new library is used.

| Name | Repo | Rule | Why the team uses it |
|---|---|---|---|
| NumPy | https://github.com/numpy/numpy | `numpy.md` | Arrays and numeric helpers in most backtests |
| pandas | https://github.com/pandas-dev/pandas | `pandas.md` | CSV/Parquet I/O, datetimes, tables in backtests |
| SciPy | https://github.com/scipy/scipy | `scipy.md` | `scipy.stats` in backtest statistics |
| Requests | https://github.com/psf/requests | `requests.md` | HTTP pulls of public market and research data |
| Matplotlib | https://github.com/matplotlib/matplotlib | `matplotlib.md` | Result and regime charts |
| Numba | https://github.com/numba/numba | `numba.md` | JIT kernels in the low-fee scalping engine |
| scikit-learn | https://github.com/scikit-learn/scikit-learn | `scikit-learn.md` | Logistic screens and AUC in two launch/fresh-token tests |
| tqdm | https://github.com/tqdm/tqdm | `tqdm.md` | Progress bars in a shared melt-feature script |
| kraken-cli | https://github.com/krakenfx/kraken-cli | `kraken-cli.md` | Official Kraken CLI (installed 0.5.1); public ticker/OHLC |
| coinbase-advanced-py | https://github.com/coinbase/coinbase-advanced-py | `coinbase-advanced-py.md` | Official Advanced Trade SDK (core tool; not imported yet) |
| ccxt | https://github.com/ccxt/ccxt | `ccxt.md` | Unified multi-venue market data (core tool; not imported yet) |
| vectorbt | https://github.com/polakowo/vectorbt | `vectorbt.md` | Vectorized backtesting (core tool; not imported yet) |
| backtrader | https://github.com/mementum/backtrader | `backtrader.md` | Event-driven backtesting (core tool; not imported yet) |
| tradememory-protocol | https://github.com/mnemox-ai/tradememory-protocol | `tradememory-protocol.md` | the Owner-approved review (2026-12-04); loss-memory design reference |
| Vibe-Trading | https://github.com/HKUDS/Vibe-Trading | `vibe-trading.md` | the Owner-approved review (2026-12-04); paper-trade design reference |
| websockets | https://github.com/python-websockets/websockets | `websockets.md` | Installed for the backup pulse logger |
| sortedcontainers | https://github.com/grantjenks/python-sortedcontainers | `sortedcontainers.md` | Installed for the backup pulse logger |

## Noted, no rule built

**pstack** (repeat-mistake prompt the Owner shared, 2026-12-06). Screenshots: ``sources/pstack-recurring-mistake-prompt-2026-12-06/``. Upstream lives in the Cursor plugins tree ([pstack/skills/correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md); also documented around [backnotprop/pstack](https://github.com/backnotprop/pstack)). The repeat-mistake skill belongs to the Lead Technician; this index does not build it.

GitHub links found in `references/` / `raw/` that are not team libraries (for example pump-fun volume bots, topic pages, or one-off reading-list repos) were not given rules.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
