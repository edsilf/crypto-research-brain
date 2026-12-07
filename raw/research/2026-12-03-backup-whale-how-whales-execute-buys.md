---
date: 2026-12-03
topic: How whales put on size. Splitting, TWAP, burst sweeps, probe-then-scale. What "several wallets buying together" usually means.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK. Context for reading whale-alert posts and data hygiene only. No follow signal. TWAP-follow, wallet copy and convergence entries are REJECT.
binance_us_execution: none as a signal. Evidence is Hyperliquid and Uniswap. On Binance.US the only use is reading "whale bought" posts correctly (count orders, not fills). No trade rule.
builds_on: batch 02 smart-money and bait files. Overlaps backup-pulse-whale-execution-footprints.md (see De-duplication).
evidence_strength: moderate as a mechanism (two 2026 preprints plus one measured wallet-day); none as a buy signal
---

# Change log (revision 2026-12-03)
- Removed the TWAP-follow paper test. Overseer 1 (strictest) puts Hyperliquid TWAP/perp rules outside limits; consistent with the revised pulse execution-footprints file.
- Convergence test kept only as an offline race-vs-information measurement, with no entry.
- The 0x2ea18c case is now labelled one wallet on one event day (2025-10-10, a market-wide liquidation day), not representative. "55.8% taker" is now stated as share of fills by count. Overseer 3.
- 0xb317 fills: claimed, not reproduced (0 returned in my pull and on a live re-pull 2026-12-03 22:30 MST).
- De-duplicated: Karbalaii is cited once (pump-groups file) and the Polymarket timeline once (fresh-wallet file); both are cross-referenced here. Bai is cited here only. Overseers 2, 3.
- Added binance_us_execution and verdict lines.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, W4.1): added the Hyperliquid `last_time + 1 ms` paging caveat to Data limits. My numbers were checked against my saved pull (10,694 Open Short fills, 51 oids, 18,927 unique tids) and are unchanged.

# How whales execute

## Where this came from (the Owner and Lead Brain)
The Owner asked "what whales commonly do as a guy to buy" and "where they're buying" (Lead Brain transcript t70u). The mikoggez WHALE seat ("3 in the same token within 10 min = CLUSTER") and x_insider4's "Whale Watch copies the wallets that actually move size" assume that coordinated buying shows up as several wallets entering together.

## Plain-English summary
Big traders rarely place one huge market order. They split a parent order over time (publicly as a TWAP, or hidden as many child orders), or they sweep the book in a short burst when speed matters. On Hyperliquid, one 2026 study found announced TWAPs had less price impact and "little to no evidence of front-running", so a visible whale TWAP is mostly a liquidity event, not a secret. Another 2026 study finds that many wallets trading the same way within a few blocks is usually a race to the same centralized-exchange price move. On one measured wallet-day, 51 orders became 10,694 fills, so fill counts overstate decisions.

## Sources and evidence class
| Source | Date | Class | Key content |
|---|---|---|---|
| Barone & Lillo, "Trading in the Sunshine or in the Shade: Market Impact and Adverse Selection on Hyperliquid", https://arxiv.org/abs/2606.15715 | 2026-06-14, v2 2026-11-30 (preprint) | measured | 465,000 preannounced TWAP orders vs 4.3 million unannounced split orders. Announced orders "move the price by about 10 basis points less during execution and leave roughly 5 basis points less permanent price impact"; "little to no evidence of front-running". Figures before costs. |
| Bai, "Herding or Racing? Decomposing Cross-Account Order-Flow Persistence in On-Chain Markets", https://arxiv.org/abs/2611.02616 | 2026-11-02, v2 2026-11-14 (single-author preprint) | measured | Uniswap v3 USDC-WETH: "the herding share is 0.65-0.86, but κ is only 0.05-0.10". On an on-chain order book κ is 0.72–0.76; "among Uniswap swaps above USD 100k, it is 0.34-0.52". Where κ is high, co-movement "is mostly a race for the price on a centralized exchange"; a filter using only Binance data removes "about three quarters or more of it". Limits (paper): "An account is not a trader"; 188 hours of one contract plus two weeks of one pool. Applying it to memecoins is my inference. |
| My measurement: Hyperliquid public fills, ETH-short wallet 0x2ea18c23f72a4b6172c55b411823cdc5335923f4 (free info API, pulled 2026-12-03; reproduced by Overseers 1 and 3) | data date 2025-10-10, **one wallet, one event day** | measured (single case) | Opening shorts: 10,694 fills from 51 order IDs, 03:49:47–20:01:26 UTC [21:49 MST Oct 9 to 14:01 MST Oct 10], 95,036.785 ETH, about $412.4M at fill prices. Median fill 0.461 ETH. 55.8% of fills (by count) were taker. Exit: 3 auto-deleveraging fills (65,478.495 ETH; API closedPnl field $52.86M), then 8,230 closing fills from 10 orders (closedPnl field $19.65M). closedPnl is the API field, not net of fees or funding. |
| Probe-then-scale example | Jan 2026 | claimed timeline | See the fresh-wallet file, Case B (not repeated here). |
| Pre-announcement accumulation in pump groups | 2025 | measured, algorithm-flagged events | See the pump-groups file (Karbalaii). |

## What this means for reading "whale tells"
1. **A burst of fills is not many whales.** Group by order ID (Hyperliquid) or tx hash and signer (DEX) before counting.
2. **Several wallets entering in the same few blocks** is usually a race to a public price move (Bai). Strip out the CEX price move first.
3. **Visible TWAPs** are not reliably front-run, and their impact is mostly priced while they run (Barone & Lillo). A TWAP is intent, not outcome, and can be cancelled or hedged (pulse execution-footprints file).
4. **By the time a tracker posts "whale bought", the entry is usually done.**

## Allowed offline measurement (no entries, no money)
- **Race vs information:** for DEX events where ≥3 distinct signers buy the same token within 10 minutes, regress the next 1/5/30-minute return on (a) the event flag and (b) the Coinbase/Kraken move of the base asset (SOL for memecoins) in the prior 60 s, with matched random 3-signer windows as placebo. If (b) absorbs most of (a), it is racing. This informs reading alerts; it never triggers a trade. Prereg, hash and log before code.
- **Fill-to-order compression:** for any vendor "whale alert", count orders, not fills.

## De-duplication with backup-pulse-whale-execution-footprints.md
- The pulse file covers metaorder impact on Bitcoin, Hyperliquid TWAP mechanics and trackers, wallet-identity flow, and the Coinbase/Kraken same-size drip feature. Those stay there.
- This file keeps Barone & Lillo, Bai, and the 0x2ea18c fill measurement. Verdicts agree: context only; TWAP-follow and wallet copy REJECT.

## Risks
- **False clustering:** routers, gateways and aggregators merge many users into one sender (Bai: merging shared senders "over-merges").
- **Bait:** a visible TWAP or public wallet can be a decoy or a hedge leg.
- **Exit liquidity:** following a burst means buying after its impact.
- **Representativeness:** one wallet-day on a liquidation day.
- **Data limits:** the free fills endpoint keeps only recent fills (0 for 0xb317 in Oct 2025). **Paging caveat (method):** paging Hyperliquid `userFillsByTime` by restarting at `last_time + 1 ms` silently drops fills that share that millisecond. The cross-check got 10,276 vs the true 10,694 Open Short fills (3.9% short). Restart each page at the last fill's own timestamp and dedupe by `tid`. My saved pull (<workspace>/backup-whale-deep/fills_all_0x2ea18c….json) has 18,927 unique tids and 10,694 Open Short fills from 51 oids, matching correct paging. I have no reusable script that pages this endpoint.
