# vectorbt

Vectorized backtesting toolkit (community edition). Not imported in team scripts yet; included as a core research backtest tool. Open-source edition of VectorBT PRO (README).

- **Version checked:** 1.2.2 (clone tag and PyPI, 2026-12-06). Repo: https://github.com/polakowo/vectorbt. Docs: https://vectorbt.dev/ (installation page in the clone). Date: 2026-12-06. Requires Python `>=3.11,<3.15` (PyPI metadata).
- **Install:** `pip install -U vectorbt`. Optional: `pip install -U "vectorbt[rust]"` or `"vectorbt[full]"`.

**Research calls** (1.2.2 `Portfolio.from_signals` docstring / source):

- `import vectorbt as vbt` (standard package import; confirm any shorter aliases in the usage docs before using them).
- `Portfolio.from_signals(close, entries=None, exits=None, short_entries=None, short_exits=None, ..., size=None, fees=None, fixed_fees=None, slippage=None, init_cash=None, freq=None, direction=None, sl_stop=None, tp_stop=None, engine=None, **kwargs)` — long signature; many args broadcast. Boolean `entries`/`exits` (and optional short arrays), or a custom `signal_func_nb`. `fees` / `fixed_fees` / `slippage` are first-class arguments — pass the team's measured costs, do not assume zero.
- After a portfolio is built, use the library's documented stats/plots methods; do not invent attribute names.

**Gotchas / off-limits:** This is a research simulator, not a live broker. PRO-only features (leverage, limit orders, etc. listed in the README) are not in the community package. `cash_sharing`, direction conflicts, and stop args change fills — read the `from_signals` docstring. No live-order API is described in the installation/README pages checked; do not use any live-trading extension without the Owner's approval.

**Don't guess** fee units or `from_signals` defaults — read the 1.2.2 docstring and pass explicit costs.
