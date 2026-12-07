---
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
author: Backup Crypto Researcher (for the Owner, the Owner's jurisdiction, USA)
companion_to: fees.md section 9 "Needs Backup Researcher"
method: curl with browser user-agent, Firecrawl (stealth proxy for 403 pages), public RPC/APIs, read-only user-Coinbase connector call (coinbase_fees). No trades, no orders, no fund moves, no sign-ups, no messages.
rule: every line is tagged (backup, 2026-12-03). "NOT FOUND" = not published on an official page I could read. Third-party figures are labelled THIRD-PARTY and are not for the primary cost model.
---

<!-- 2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST: Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Cost figures below are research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md, references/2026-12-04-jupiter-research-only-flag.md and references/2026-12-04-jupiter-terms-check.md. -->


# Backup fee gap fills, 2026-12-03 (MST)

## 1. Coinbase Advanced (spot) fee tier table, US  -> FILLED (partly via connector + official blog; upper tiers third-party)

- **The Owner's own account tier, read live from the Coinbase connector (coinbase_fees, read-only), 2026-12-03 ~22:05 MST:** pricing tier **Intro**, **maker 0.50% / taker 0.90%**. 30-day spot volume $0, so 30-day volume to next tier is $10,000. Next tier **Advanced 1: maker 0.35% / taker 0.75%** (spot volume $10,000 to <$50,000). Connector rates are fractions: 0.005, 0.009, 0.0035, 0.0075. (backup, 2026-12-03)
- **Official Coinbase blog (Sep 16, 2026), https://www.coinbase.com/blog/were-lowering-fees-for-many-active-traders-on-coinbase-advanced (read 2026-12-03 via Firecrawl):** US entry tier is now 0.50% maker / 0.90% taker (was 0.60% / 1.20%). Advanced tiers now start at $10,000 qualifying volume (was $25,000). Effective Sep 16, 2026. Tier is the best of 30-day spot volume, derivatives volume, or USDC balance. (backup, 2026-12-03)
- **Official tier thresholds (image "Trading Volume" in that blog post, read 2026-12-03), 30-day spot volume or USDC balance:** Intro $0; Advanced 1 $10,000 (or $500,000 USDC); Advanced 2 $50,000 ($1M USDC); Advanced 3 $250,000 ($5M USDC); VIP 1 $1M ($10M USDC); VIP 2 $5M ($15M USDC); VIP 3 $20M; VIP 4 $50M; VIP 5 $100M; VIP 6 $200M; VIP 7 $500M; VIP 8 $1B. (backup, 2026-12-03)
- **Per-tier maker/taker rates for Advanced 2 and above: THIRD-PARTY only** (https://cryptoresearch.news/guides/coinbase-advanced-fees, read 2026-12-03; its thresholds match the official image, and its Intro and Advanced 1 rates match the connector). Advanced 2: 0.15% / 0.30%. Advanced 3: 0.10% / 0.15%. VIP 1: 0.06% / 0.10%. VIP 2: 0.04% / 0.06%. VIP 3: 0.01% / 0.05%. VIP 4-8: 0% maker, taker 0.04% down to 0.02%. Not confirmed on an official page (the login-walled https://www.coinbase.com/advanced-fees redirects to login; help.coinbase.com Advanced fees article returns 403 to curl and, via Firecrawl, only prose with no table). (backup, 2026-12-03)
- Official help text (https://help.coinbase.com/en/coinbase/trading-and-funding/advanced-trade/advanced-trade-fees, read 2026-12-03): taker = filled immediately; maker = resting order; partial fills pay taker on the immediate part; Advanced "fees... will always be displayed on the order preview page"; stablecoin pairs and certain pairs have separate schedules. (backup, 2026-12-03)
- The docs.cdp.coinbase.com "Get Transaction Summary" page only shows an example payload (illustrative numbers, e.g. "<$10k" 0.0010/0.0020). **Do not use it as the live schedule.** (backup, 2026-12-03)
- **Old numbers to stop using:** 0.60% / 1.20% Intro (pre Sep 16, 2026) and the $25K first-tier threshold. The Coinbase Exchange table in fees.md section 3.2 (0.60%/0.40% at $0-10K) is a different product.

## 2. Coinbase retail ACH, wire, debit costs -> PARTLY FILLED

- **US wire (official):** **$10 incoming, $25 outgoing.** Source: https://help.coinbase.com/en/coinbase/trading-and-funding/depositing-or-withdrawing-fiat-money/funding-your-account-namerica-latam (read 2026-12-03, Firecrawl). Same $10/$25 on the Exchange fees page. (backup, 2026-12-03)
- **ACH (official):** Exchange/Advanced ACH deposit and withdrawal = **free** (https://help.coinbase.com/en/exchange/funding/depositing-with-ach: "There is no fee charged by Coinbase for ACH."; Exchange fees table also shows ACH free). (backup, 2026-12-03)
- **Retail simple-buy by ACH or debit card: NOT FOUND as a fixed official number.** Official fees article says the Coinbase fee depends on payment method and is shown in the order preview; simple limit orders can add a 1% limit fee plus a Coinbase fee "may also charge ... 1.875% (varies by payment method)". Spread size is not disclosed. (backup, 2026-12-03)
- THIRD-PARTY only (not for the primary model): bank account 1.49%, debit card 3.99% (smartasset.com/investing/coinbase-review, bitbo.io/tools/coinbase-fee-calc, anytime-capital.com; the latter says as of Sep 2026). Unverified against an official Coinbase page. (backup, 2026-12-03)

## 3. Official jurisdiction availability

| Venue | the Owner's jurisdiction | Official source (read 2026-12-03) |
|---|---|---|
| **Gemini** | **Available** (fiat: USD) | https://www.gemini.com/areas-of-availability/jurisdiction-us , page text "Gemini is available in the Owner's jurisdiction ... Fiats available: USD" (backup, 2026-12-03) |
| **Robinhood Crypto** | **Available** (every US state, USVI, Puerto Rico, DC) | https://robinhood.com/us/en/support/articles/crypto/ , "Robinhood Crypto is currently available in every US state, the US Virgin Islands, Puerto Rico, and the District of Columbia." Per-coin limits can apply by state (not checked for jurisdiction). (backup, 2026-12-03) |
| **River** | **Available** (supports every state except Nevada and New York) | https://support.river.com/hc/en-us/articles/45684651229715-Which-states-are-supported-by-River , "We support every US state except: Nevada, New York" plus Puerto Rico and APO/FPO areas. (backup, 2026-12-03) |
| **Strike** | **Available** ("United States (all 50 states, D.C., and Puerto Rico)") | https://strike.me/support/where-is-strike-available/ (read via curl). Page lists countries only, so it is a US-wide statement, not a state-by-state table. (backup, 2026-12-03) |
| **Coinbase** | **No official the Owner's jurisdiction statement found.** | https://www.coinbase.com/legal/licenses (read 2026-12-03) has no jurisdiction row. the Owner's jurisdiction's own regulator says it does not regulate or license money transmitters (https://doa.mt.gov/BFID/mortgage-consumer-finance/index and https://banking.mt.gov/, from search excerpts), so no jurisdiction row is expected. help.coinbase.com state-availability article: not located (the guessed URL 404s). Third-party aggregators (cryptobystate.com, cryptorestrictions.com) say no state is blocked and spot is open everywhere, with the Owner's jurisdiction flagged "unverified" only because there is no license row. Treat as "very likely available, no official confirmation." (backup, 2026-12-03) |

## 4. River spread disclosure -> FILLED

Source: https://support.river.com/hc/en-us/articles/45688848337811-Does-River-charge-a-spread (read 2026-12-03 via Firecrawl stealth; curl got 403).
- Buy spread "typically falls around **0.25%**"; sell spread "typically around **0.50%**"; exact amounts "can and will vary based on market conditions." River sets final prices and shows the spread on the order preview (river.com: hover info icon; app: "Amount after spread & fee"). River says most brokerages run 0.15% to 1.00%. River may adjust spread at its discretion. Example on the page: mid $100,000 -> buy $100,250, sell $99,500. (backup, 2026-12-03)
- Trading fee line (River's separate "What are River's fees" article) is already in fees.md section 4; not re-read.

## 5. Cash App bitcoin fees and spread -> FILLED

Sources: https://cash.app/help/us/en-US/3103-bitcoin-pricing (read directly 2026-12-03, Firecrawl) and https://cash.app/bitcoin/fees (search excerpt, same table).
- **Market Buy/Sell fee by size:** $1-$499 **2.0%**; $500-$999 **1.5%**; $1,000-$1,999 **0.9%**; **$2,000+ 0%**. Auto Invest, Paid in Bitcoin and Round Ups: 0% fee, no spread. (backup, 2026-12-03)
- **Spread:** "anywhere between 0% and 0.75%," included in the price on the confirmation screen. The $2,000+ tier, Auto Invest, Round Ups and direct-deposit buys are described as spread-free on cash.app/bitcoin/fees. A separate Cash App help page (https://cash.app/help/us/en-US/31074-bitcoin-spread, search excerpt only) says "0% and 1%": the two official pages disagree, so use 0.75% as the pricing-page figure and 1% as the cautious upper bound. (backup, 2026-12-03)
- **Debit-card funding:** card processing fee up to 2% on the debit-funded portion; not charged on Cash balance or ACH funding. Receive-as-bitcoin P2P 0.9%. Lightning from Cash balance 0.9%. On-chain withdrawal: Standard free (min 100,000 sats), Rush pro-rata + up to $2, Priority pro-rata + up to $3. Announced Feb 9, 2026 (https://cash.app/press/cash-bitcoin-updates-fees-withdrawals): buys over $2,000 have no fee or spread. (backup, 2026-12-03)

## 6. Jupiter Swap V2 fee table -> FILLED

Source: https://developers.jup.ag/docs/swap/order-and-execute (and /docs/swap), read 2026-12-03 ~22:04 MST via curl.
- V2 Meta-Aggregator (/order + /execute) platform fee by pair: buying Jupiter tokens (SOL/stable -> JUP/JLP/jupSOL) **0 bps**; pegged (LST-LST, stable-stable) **0 bps**; **SOL-stable (includes SOL/USDC) 2 bps (0.02%)**; LST-stable **5 bps**; everything else **10 bps**; tokens under 24h old **50 bps**. Same as the Ultra table. (backup, 2026-12-03)
- Top-level `feeBps` = total fee including extras (for example a gasless cost recoup, so 5 bps platform + 7 bps recoup shows 12); `platformFee.feeBps` = Jupiter's own fee. Integrator referral fee 50-255 bps, Jupiter keeps 20%. **Router (/build) route: no Jupiter swap fee** (Metis only; you pay your own landing costs). (backup, 2026-12-03)
- **Live check:** api.jup.ag/swap/v2/order for SOL<->USDC returned `feeBps: 2` at $100, $1k and $10k on 2026-12-03 22:04:43 MST. (backup, 2026-12-03)

## 7. Solana fees and SOL/USDC slippage -> FILLED (priority fee is "none observed", not a typical figure)

- **Base fee (official):** **5,000 lamports per signature** (0.000005 SOL, about **$0.00034** at the 22:03 MST Jupiter mid of about $67.30/SOL). Priority fee = ceil(compute_unit_price (micro-lamports) x compute_unit_limit / 1,000,000) lamports, 100% to the validator. Default CU limit 200,000 per instruction, max 1,400,000. Source: https://solana.com/developers/docs/core/fees (read 2026-12-03, Firecrawl). (backup, 2026-12-03)
- **Live priority fees:** `getRecentPrioritizationFees` on api.mainnet-beta.solana.com, 2026-12-03 22:03:22 MST: 150 recent slots, **every slot 0** (min/median/p95/max all 0). Filtered to the Jupiter v6 program account (via publicnode, ~22:03:45 MST): 150 slots, all 0. So the public RPC saw **no priority-fee pressure in that ~1-minute window**. This is a snapshot, not a typical figure; bursts during volatility are not captured. Helius/QuickNode public fee-estimate endpoints need an API key and were not used. Jupiter's /execute sets its own priority fee and tips; that amount is not published. (backup, 2026-12-03)
- **Slippage / execution cost, Jupiter V2 /order, SOL<->USDC, no wallet, 2026-12-03 22:04:43 MST** (SOL about $67.3; round trip = buy USDC->SOL then sell the same SOL back, a few seconds apart, so market drift is mixed in; includes the 2 bps fee on each leg):

| Size | Buy route | Round-trip cost incl. both 2 bps fees | feeBps |
|---|---|---|---|
| $100 | JupiterZ | 2.68 bps | 2 |
| $1,000 | Obsidian | 4.37 bps | 2 |
| $10,000 | Hadron/BisonFi/Obsidian split | 4.45 bps | 2 |

  Net of the 4 bps of fees, the implied price impact + spread is about -1.3 bps (noise), 0.4 bps and 0.5 bps. So **SOL/USDC at $100 to $10k costs roughly 3 to 5 bps round trip all-in on Jupiter, mostly the 2 bps x 2 fee.** Cross-check with the V1 lite-api quote (no platform fee): buy vs. sell reference gap was within about 0 to 4 bps across the same sizes (22:03:32 MST). One-off snapshot; thinner hours or volatility will widen it. (backup, 2026-12-03)

## 8. ETH mainnet and Base gas for a Uniswap swap -> FILLED (computed, assumption stated)

Snapshot 2026-12-03 22:08:43 MST (public RPCs: ethereum-rpc.publicnode.com, mainnet.base.org), ETH = $1,571.77 (Coinbase Exchange ETH-USD ticker, 22:03 MST).
- **Ethereum mainnet:** eth_gasPrice **0.1154 gwei** (baseFee 0.1154 gwei, priority tip about 0.0000006 gwei; block 26,554,604). Etherscan gas oracle (free key-less call, 22:03 MST): Safe 0.137 / Propose 0.137 / Fast 0.151 gwei. (backup, 2026-12-03)
- **Base:** eth_gasPrice **0.006 gwei** (baseFee 0.005 gwei; block 65,852,741). Basescan/Etherscan v2 for Base needs a paid plan, so the public RPC was used instead. (backup, 2026-12-03)
- **Gas-units assumption (NOT a Uniswap-published USD figure):** a one-hop Uniswap v3 swap is about 104k to 107k gas (Universal Router benchmark about 106,693; SwapRouter02 about 104,144, per deepwiki.com/Uniswap/universal-router/5.2-gas-benchmarks, third-party summary of the repo benchmark). I show 105k-ish, 150k (typical w/ some overhead) and 200k (multi-hop or first-time token approvals) as a range.

| Gas units | ETH mainnet cost | Base L2 execution cost |
|---|---|---|
| 100,000 | $0.018 | $0.00094 |
| 150,000 | $0.027 | $0.0014 |
| 200,000 | $0.036 | $0.0019 |

- **Base L1 data fee is extra and not in eth_gasPrice.** GasPriceOracle getL1Fee on a dummy 300-byte payload at 22:08 MST returned about 1.09 gwei-equivalent = about **$0.0000017**, so negligible in this snapshot. The dummy payload is an assumption. (backup, 2026-12-03)
- Takeaway: at this snapshot gas is **pennies or less** on both chains; the 0.05%/0.30%/1% pool fee and slippage dominate, not gas. Mainnet gas is highly volatile; this is a quiet-hour reading. Approvals add a separate transaction not counted here. (backup, 2026-12-03)

## 9. Kraken Pro "Discounted pairs" list -> FILLED

Source: https://www.kraken.com/pro/fees (Spot & Futures > "Discounted pairs" tab), read 2026-12-03 via curl; the list is embedded in the page data (`discountedPairs`).
- Official wording: "**-0.02% off the selected spot pairs below. Applies across all Kraken Pro fee tiers.**" "Show all **634 pairs**." The page does not say whether the 0.02% applies to maker only or to both sides. (BrokerQuant, a third-party aggregator, shows maker 0.38% at the lowest tier vs 0.40% standard, taker unchanged 0.80%; treat as unconfirmed.) (backup, 2026-12-03)
- **Full list of 634 pairs saved:** `<brain-root>/references/2026-12-03-backup-kraken-pro-discounted-pairs.txt` (one pair per line).
- **BTC/USD, ETH/USD, SOL/USD, XRP/USD, ADA/USD, LINK/USD, LTC/USD, USDC/USD, USDT/USD are NOT on the list.** Of the majors, only crosses appear: DOGE/CAD, DOGE/GBP, DOT/ETH, LINK/ETH, LTC/ETH, SOL/EURC, SOL/USD1, WBTC/EUR. 326 of the 634 are /USD pairs, mostly small-cap tokens. So **for BTC and the usual majors, the standard 0.40% maker / 0.80% taker still applies**. (backup, 2026-12-03)

## Not fully closed / caveats
- Coinbase the Owner's jurisdiction: no official yes/no (see section 3).
- Coinbase retail ACH and debit simple-buy cost: no official fixed figure.
- Coinbase Advanced rates above Advanced 1: third-party only.
- Jupiter priority fee / tip on /execute: not published; live public-RPC priority fee was 0.
- Instant Buy/OCBS quote vs mid on any venue still needs a logged-in checkout (not attempted).
- Raw scratch files (HTML, quote scripts): <workspace>/backup-fees/
