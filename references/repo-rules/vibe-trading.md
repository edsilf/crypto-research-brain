# Vibe-Trading

Open-source AI trading / research-agent project (HKUDS). The Owner approved a GitHub review (2026-12-04). A clone also lives under `tools-review/Vibe-Trading/`. Use it as a reference for paper-trade and journal design, not as a live desk.

- **Version checked:** GitHub `main` commit `bd7b97d` (2026-12-06, same-day docs/news). Repo: https://github.com/HKUDS/Vibe-Trading. README news cites `v0.1.20` and `pip install -U vibe-trading-ai`. Date: 2026-12-06.
- **Install:** `pip install -U vibe-trading-ai` (README news / badge alt text). Read the README Quick Start before running anything.

**What to use it for:** README news and features describe research, backtests, paper-trade replay (`paper_trade_reconcile` is named in the 2026-11-30 news), journals, and data tools. A stable, short public-function table was not in the README sections checked — exact call signatures are **not in docs** at the README top level; open the project's own CLI/API docs in the repo before calling a symbol.

**Gotchas / off-limits:** The project also has live-trading / broker paths (README news discusses "fail-closed live trading" and broker API errors). Live trading, wallet connections, and any order placement are **off-limits without the Owner's approval**. Generated-code sandboxes and credential isolation are mentioned in the 2026-11-28 notes — still do not run those live paths here. Team stance from the earlier review: reference only (including `paper_trade_reconcile` as design reference).

**Don't guess** CLI flags or Python entry points from memory — open the README Quick Start and in-repo docs, and stay on paper/research commands.
