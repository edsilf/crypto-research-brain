# tradememory-protocol

Open-source "memory and brake" for AI trading agents: store fills, surface past losses, and optionally refuse an order that breaks rules you set. The Owner approved a GitHub review (2026-12-04). Clone also lives under `tools-review/tradememory-protocol/`. MIT license.

- **Version checked:** GitHub `master` commit `cb599bd` (2026-10-10), read 2026-12-06. Repo: https://github.com/mnemox-ai/tradememory-protocol. Docs in-repo: `docs/GETTING_STARTED.md`, `docs/API.md`, `LIMITATIONS.md`.
- **Install:** `pip install tradememory-protocol` (README). MCP: `uvx tradememory-protocol` as shown in the README's Claude Desktop example.

**Research / paper-oriented calls** (README):

- `tradememory sync hyperliquid --address 0xYourAddress` — public fills, no key (README). Hyperliquid's API "serves only an address's recent fills, not its whole history."
- `tradememory sync alpaca --env-file ~/.secrets/alpaca.env` — README says read-only calls with keys kept in a local file. Do not add keys unless the Owner asked.
- `recall_memories(order="losses_first")` — puts losing trades first (README).
- `remember_trade` — any agent can record a trade (README). Exact function signature is in `docs/API.md` (not copied here).
- README also mentions MT5 and Binance spot sync scripts under `scripts/`.

**Gotchas / off-limits:** The product is built to sit in front of broker orders. Do not connect a live broker, submit orders, or start the MCP server against a live account without the Owner's approval. Treat `LIMITATIONS.md` as required reading before any integration. Prefer the local record schema for research; do not send the Owner's data to an outside hosted service unless he asked.

**Don't guess** MCP tool names or sync flags — read `docs/API.md` and `LIMITATIONS.md`.
