---
date: 2026-12-03
topic: Pulse deep-dive G — "the devices it uses": what a real Pulse-Desk-style measurement stack needs, which feeds exist, and what each can/can't show
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK (stricter of O1 SHRINK / O2–O3 ACCEPT-as-inventory). Read-only research inventory, not a trading idea. Funded/metered feeds only with the Owner's approval.
evidence_strength: n/a (tooling inventory; each item verified as noted)
---

# Change log (revision 2026-12-03)
- Venue corrected: The Owner buys on a spot venue (per owner). "Matches where the Owner trades" for Coinbase/Kraken is withdrawn; they are proxies (O1 G).
- Added Binance.US public `/api/v3/trades` (O1's measurement): fields id, price, qty, quoteQty, time (ms), isBuyerMaker; latest 1,000 trades only; thin memecoin pairs. Deeper history source not yet checked by Overseers. My availability probe is in `backup-pulse-scaled/FEASIBILITY.md`.
- aggr clarified: Tucsky/aggr (1,163★, last push 2026-05-06) and Tucsky/aggr-server (216★, pushed 2026-11-30) are two repos (O3 #8).
- Kraken timestamp resolution: O1 and O3 saw microsecond-level float seconds in live responses. Kept as **not confirmed from Kraken's spec**, the stricter reading.
- Prints-vs-events wording updated: 57.0% share a timestamp with the previous print; 78.3% of BTC prints sit in a multi-print timestamp.
- Hyperliquid listed as read-only context only; perps/TWAP rules are outside limits (O1).

# Why this file
On Dec 3 (7:10 PM MST) the Owner told Lead Brain: "Please note that 'pulse method' and the devices it uses. Good for crypto buy brain." Lead Brain's video read-out: five agents (Scout picks up ~32 new pairs/minute, Analyst times gaps, Sniper buys ALIVE, Risk kills MACHINE, Banker trails stops). On-screen: buys/min, gap unevenness ("jitter"), unique wallets, market cap, gap chart, trade log, 10-second window. The demo names no data source or code (batch 03). This file maps each on-screen metric to a real, checkable feed.

# Metric → feed map
| Pulse Desk metric | Needs | Feed options (verified how) | Limits |
|---|---|---|---|
| Each buy = one beat; gaps | Per-trade timestamps + aggressor side | **Coinbase Exchange REST** `/products/{id}/trades` (pulled live 2026-12-03, microsecond timestamps, `side` = maker side). **Kraken** `/0/public/Trades` (pulled; rate-limited with "Too many requests" twice; float-second timestamps, µs-level digits seen live, resolution not confirmed from spec). **Binance.US** `/api/v3/trades` (venue the Owner buys on): id, price, qty, quoteQty, time (ms), isBuyerMaker; latest 1,000 trades only (O1). All have WebSocket trade channels (not tested here) | Prints ≠ orders: on Coinbase BTC 57.0% of prints share a timestamp with the previous print, 78.3% sit in a multi-print timestamp, and buy prints overstate buy orders 2.55x (my run). Group into taker events first. Binance.US thin pairs: last 1,000 trades span ~42 days on BONKUSD (O1) |
| Unique wallets / "wallets exploded 1,140 → 3,912" | Wallet-attributed trades | **On-chain only** (Solana swaps) or **Hyperliquid** (wallet-attributed fills, per Ding & Zhai 2026). CEX feeds have **no account IDs** | Aggregators/routers bundle swaps. Collector configuration changes which tokens you see (Kamat, arXiv 2609.18975: two pipelines overlapped on 5 of 623 cohort mints in v2) |
| Scout: new pairs/minute | Token-creation stream | **PumpPortal WebSocket** (docs read 2026-12-03): `subscribeNewToken` and `subscribeMigration` free; `subscribeTokenTrade` / `subscribeAccountTrade` metered at **0.01 SOL per 10,000 messages**, requires API key + wallet with ≥ 0.02 SOL. https://pumpportal.fun/data-api/real-time | Paid per message for trades; one connection only; a funded wallet is required, which is outside our no-funds-moving rule without the Owner's approval |
| Buys/min per coin (coarse) | Rolling buy/sell counts | **DexScreener public API** (`/latest/dex/search`, pulled 2026-12-03): returns `txns` buys/sells for m5/h1/h6/h24 plus volume. Example pumpfun pair: h24 buys 1,306 vs sells 18,407 | 5-minute granularity at best. Counts, not wallets or timing |
| Gap chart / tape visual | Aggregated trade tape | **aggr** (Tucsky/aggr, 1,163★, last push 2026-05-06; separate repo Tucsky/aggr-server, 216★, pushed 2026-11-30). https://github.com/Tucsky/aggr | Visualization; CEX feeds |
| Whale drip / TWAP | Public parent-order intent | **Hyperliquid** info API (`twapHistory`, `userTwapSliceFills`), **Hypurrscan** `/twap/{token}`, trackers (PerpEquities, 0xArchive). Read-only context; not the Owner's venue. See whale-execution file | Market-wide list needs an indexer (0xArchive is paid; pricing not verified) |
| Rush orders / burst | Same as gaps, grouped by timestamp | Implemented: `backup-pulse-sample/analyze_pulse.py` | Venue timestamp resolution differs |
| Wash/bot tells (better than timing) | Wallet funding graph, same-tx buy+sell | Solana RPC/indexers (Helius, Bitquery, etc.; free-tier limits **not verified**) | See batch 02/03 |

# Open-source reference code (read READMEs only; not executed)
- Pump-and-dump detection with dataset: Bayi-Hu/Pump-and-Dump-Detection-on-Cryptocurrency (63★; SIGMOD '23 code).
- OFI replication with pre-registration: Rubin-S/order-flow-imbalance.
- VPIN/OFI toolkit: FaiyazEnayet/toxicflow.
- Hawkes trade-arrival test: hemv-857/hawkes-lob (README: fits branching ratio per session; no results listed).
- AI-trading backtest-to-live gap benchmark: Starlien95/Awesome-TradingAI (Yu et al., arXiv 2609.34510, 2026-09-28, which measures the backtest → paper → live gap across ML/RL/LLM agents; abstract only). https://arxiv.org/abs/2609.34510

# Recommended minimal stack for the Backtester (cheapest first)
1. **Binance.US** public trades/WebSocket (the Owner's venue) plus Coinbase + Kraken as proxies → taker-event grouping → TFI, rush-order z, same-size drips (free; read-only). Binance.US REST gives only the latest 1,000 trades, so history needs a live logger or another source (see `backup-pulse-scaled/FEASIBILITY.md`).
2. Hyperliquid public API → TWAP intents and wallet-attributed fills (free per wallet; context only, no perp rules).
3. DexScreener API → coarse memecoin buy/sell counts for screening (free, coarse).
4. Only with the Owner's (the Owner's) approval: PumpPortal metered trade stream (needs a funded wallet) or a paid Solana indexer, for wallet-level pulse on new tokens.

# Risks
- Every feed has its own timestamp convention (exchange time vs block/slot time vs receipt time). Ding & Zhai note consensus-time vs receipt-time as a limit.
- Paid/metered feeds need keys and funded wallets: credentials and money, so the Owner has to approve.
