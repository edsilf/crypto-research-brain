# backtrader

Event-driven backtesting framework. Not imported in team scripts yet; included as a core research backtest tool. Upstream is quiet (latest tag on the clone: 1.9.78.123, 2023-04-19).

- **Version checked:** 1.9.78.123 (clone tip `b853d7c` and PyPI, 2026-12-06). Repo: https://github.com/mementum/backtrader. Date: 2026-12-06.
- **Install:** `pip install backtrader` or `pip install backtrader[plotting]` (README).

**Research calls** (README example + `cerebro.py` docstrings in 1.9.78.123):

- `import backtrader as bt` then `cerebro = bt.Cerebro()` (README).
- `cerebro.adddata(data, name=None)` — adds a Data Feed; `name` goes to `data._name` for decoration/plotting.
- `cerebro.addstrategy(strategy, *args, **kwargs)` — stores a Strategy class; instantiation happens at `run`. Returns an index.
- `cerebro.run(**kwargs)` — runs the backtest. With no data, it bails out. Return value is a list of strategy instances (or a list of lists when optimizing).
- Broker commission and data-feed constructors are documented in the README/user docs; do not invent commission field names. Set fees to the team's measured venue costs.

**Gotchas / off-limits:** Research/paper only. Some README install notes mention Interactive Brokers bridges (`IbPy`); any live-broker connection is **off-limits without the Owner's approval**. The project has not tagged a release since 2023 — verify behavior against 1.9.78.123, not against assumed newer APIs.

**Don't guess** data-feed or broker arguments — read the README and the `Cerebro` docstrings in this version.
