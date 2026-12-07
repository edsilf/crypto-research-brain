# kraken-cli

Kraken's official CLI (`kraken`, plus `kraken-mcp` and `kraken-shell`). Already installed on the box.

- **Version checked:** 0.5.1 (installed `kraken --version`; clone tag `v0.5.1`, 2026-10-29). Repo: https://github.com/krakenfx/kraken-cli. Docs: https://docs.kraken.com/home/cli and the README. Date: 2026-12-06.
- **Install:** `curl --proto '=https' --tlsv1.2 -LsSf https://github.com/krakenfx/kraken-cli/releases/latest/download/kraken-cli-installer.sh | sh` then `source "$HOME/.cargo/env"`. Do not rerun the installer on this machine without asking the Owner.

**Public / research calls** (README + `kraken <cmd> --help` on 0.5.1):

- `kraken ticker [PAIRS]...` — e.g. `kraken ticker BTCUSD`. `--all` is every tradable pair (forex needs explicit pairs).
- `kraken ohlc <PAIR> [--interval MINUTES] [--since UNIX]` — interval default 60; allowed 1, 5, 15, 30, 60, 240, 1440, 10080, 21600. `--since` is a Unix timestamp.
- `kraken trades <PAIR> [--since ...] [--count ...]`
- `kraken status` / `kraken server-time` / `kraken pairs` / `kraken orderbook <PAIR>`
- Add `-o json` (or `--output json`) to any command; table is the default.

**Gotchas / off-limits:** Experimental software; live commands can move real money (README caution). `kraken order`, `withdraw`, `wallet-transfer`, `earn`, and live `futures` order commands are **off-limits without the Owner's approval**. `kraken paper ...` and `kraken futures paper ...` are simulated; still do not place paper trades unless the Owner asked. Auth (`kraken auth login`) stores keys; do not create keys or sign in unless the Owner asked. Public ticker/OHLC need no account.

**Don't guess** pair names, interval units, or `--since` units — use `--help` and `-o json`.
