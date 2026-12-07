# M-0073 Wallet tools comparison

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This is a comparison of public wallet-labelling tools, not an entry rule. The idea is to understand what those tools claim and how they differ before any of them is used as a signal. It hasn't been turned into a finished trading test. There is not enough data here to say that any tool’s labels would have made money.

| Field | Detail |
|---|---|
| Also known as | whale-tools-comparison |
| What it is | Comparison of public wallet-labelling tools, not an entry rule. |
| Where the idea came from | Tool survey. |
| Suggested by | Dec 3 research |
| Pre-registered / locked | not applicable |
| Run dates | research note |
| PREREG file(s) | raw/research/2026-12-03-whale-tools-comparison.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. This is a tools comparison, not a finished trading test.
- **Results files listed:** raw/research/2026-12-03-whale-tools-comparison.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-whale-tools-comparison.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Wallet-intelligence tools compared — Arkham, Nansen, Bubblemaps, Solscan, Etherscan, Breadcrumbs, DeBank, Cielo, GMGN, Birdeye, Dune, Helius
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: weak on accuracy (no independent accuracy benchmark found for any labeler); moderate on pricing/API facts (vendor pages read 2026-12-03, some re-verified this revision)
papers_2026: n/a (vendor pages)
binance_us: no direct execution path (research only)
legal: review required before person-level attribution; vendor ToS for label use/scraping not reviewed
overseer_verdict: O1/O2/O3 all SHRINK — reference/pricing facts only; REJECT vendor labels as a safety gate; REJECT auto-buy/copy/snipe features
---

# Tools comparison (facts as read from vendor pages on 2026-12-03, with revisions)

## Plain-English summary
For our free-first testing, the useful stack is: Solana RPC (Helius Free) plus the explorers (Solscan, Etherscan Free) for raw funding and transfers, public research datasets for rug labels, and Bubblemaps/Arkham free web views for spot-checks. Packaged "funded-by" APIs are paywalled on the Solana side (Helius needs a paid plan; Solscan Lite excludes it). Dune's pricing page shows the Free plan as view-only (no query execution). Labeled smart-money products (Cielo, GMGN, Nansen, Birdeye money-flow) are vendor-computed; none has an independent accuracy study in what I found, and several double as trading terminals that earn fees on follower trades. After overseer review: no vendor label is admissible as a safety input; auto-buy, copy, and snipe features are rejected.

## Table
Evidence class for all rows: vendor documentation or marketing (b) unless noted. "Not captured" / "unverified" = I could not confirm it, or a third-party figure was not re-checked on the official page. Do not assume a negative.

| Tool | What it does | Chains | Free vs paid | API | Known accuracy / reliability notes |
|---|---|---|---|---|---|
| Arkham (https://arkm.com, API https://arkm.com/api, guide https://arkm.com/api/docs) | Entity-labeled explorer; risk scores 0–100 | API page: "16 Supported Chains" (also HyperCore, Polymarket data) | Platform has "Sign up for free"; API "Start free trial" (API credit prices not captured) | Yes, access by request; credit-based per its guide | The API Guide (https://arkm.com/api/docs, "Last updated: January 2026" on the scrape earlier this session) lists a Core Principle: "Attribution is probabilistic, not binary claims." That sentence is on `/api/docs`, not the marketing page `/api` (Overseer 3 correctly did not find it on `/api`). Vendor claims differ by page ("3.9B addresses with intel… 93% value attributed" vs "8 billion address tags and 1.2 million entity profiles" in a research post). A previously cited Lookonchain mis-tag anecdote is dropped (URL did not contain the item). No independent benchmark found |
| Nansen (https://nansen.ai, API https://nansen.ai/api, docs https://docs.nansen.ai/getting-started/credits) | Smart-money labels, wallet profiler, token flows | Not captured | nansen.ai/pricing returned 404 (main product plans unverified). API docs (official): Free = 100 trial credits then daily top-up to 10; Pro $49/mo annual or $69/mo monthly with 2,000 credits topped up monthly; extra credits $10 per 10,000 (Nansen Academy / docs); pay-per-call via x402 at credit cost × $0.01 | Yes | Site now markets a trading app ("follow the most profitable traders"). Label accuracy: not measured |
| Bubblemaps (https://bubblemaps.io; B2B docs https://docs.bubblemaps.io) | Holder bubble maps, wallet clusters, time travel | Not captured | Web app free tier not captured; B2B products: iFrame (used by CoinGecko, DexScreener per its docs) and Data API (holders, transfers, clusters over REST); prices not captured / unverified | Yes (B2B) | Clusters = wallets "likely controlled by the same entity" from on-chain patterns (own blog). Case studies are vendor-selected; its own wording on influencer cases is "analysis and estimates". No independent accuracy study found. API terms not captured (O3: those uses stay rejected until captured) |
| Solscan (https://solscan.io; Pro API https://pro-api.solscan.io) | Solana explorer; "Funded by" field | Solana | Free explorer; Pro API Lite $49/mo = 20,000,000 CU, 1,000 requests/60 s; Lite excludes Account/funded_by, Account/metadata, Market/price-ohlcv and all "multi-" endpoints (free-tier details not captured) | Yes | "Funded by" = first incoming native SOL transfer only; CEX hot wallet shows as funder (Solscan's own docs) |
| Etherscan (https://etherscan.io; https://docs.etherscan.io) | EVM explorer; API V2 | Docs describe "50+ chains" | Free: 3 calls/s, up to 100,000 calls/day, selected chains only, no PRO endpoints; Lite 5/s 100,000/day; Standard 10/s 200,000/day (PRO endpoints available); overage $0.00003 per call on paid plans; daily limit enforced from 2026-11-03 | Yes; `account&action=fundedby` endpoint (tier required not stated on page read) | Address pages show "Funded By" with labels; label accuracy not measured; same CEX-hot-wallet caveat applies by analogy (inference) |
| Breadcrumbs (https://www.breadcrumbs.app) | Investigation graph, monitoring, community labels | Multi-chain per its post (full list not captured) | Retail free plan exists (per Knowledge Hub); Law Enforcement plans from $0/year to $12,000/year per pricing page snippet; retail paid prices not captured / unverified | APIs listed in site nav (details not captured) | Community-powered labels; accuracy not measured |
| DeBank (https://cloud.debank.com; docs https://docs.cloud.debank.com) | Portfolio/wallet profiles; Cloud API | Not captured | Cloud API is unit-based; Pro Plan allows up to 100 requests/s (official docs); a third-party listing says 1 million units = 200 USDC (unverified); docs promise 3 months' notice of pricing changes | Yes | Not measured |
| Cielo (https://cielo.finance; docs https://docs.cielo.finance) | Wallet tracking, trading terminal, copy-trading agents | Docs: tracking across 23 chains; a QuickNode listing says 30+ (inconsistent); trading on Solana, Ethereum, Base and others | No subscription needed to copy trade, per official docs. Fees, from official docs (https://docs.cielo.finance/guides/copy-trading/fees-and-other-costs), re-read this session and also confirmed by Overseer 3: 1% on trading-agent trades, 0.6% on manual trades. Pro/Whale tiers exist (Whale-only: Related Wallets Visualizer); subscription prices not captured | Not captured | Homepage "Copy score", "Simulated PnL" and "500k labeled wallets from fomo, Pump, Axiom, GMGN and more" are vendor claims; feature "Snipe token launches" copies dev wallets. Auto-snipe/copy agents are rejected. No accuracy study |
| GMGN (https://gmgn.ai) | Solana-first meme terminal; smart-money tags; copy trading | Multi-chain, Solana focus (full list not captured) | GMGN's blog says tracking/alerts/rank/radar are free; fees apply to trades. A third-party review claims ~1% per trade (unverified; not confirmed on GMGN's own fee page) | GMGN API with key created by uploading a public key (GMGN blog); pricing and terms not captured (those uses stay rejected until captured) | Labels (smart money/KOL/sniper) vendor-computed; not measured |
| Birdeye Data (https://birdeye.so/data-api) | Token/wallet/trade data; smart-money/KOL/whale money-flow for Solana tokens | Page lists Solana, Base, Ethereum, BNB Chain, Arbitrum, Avalanche, Polygon, Sui, Optimism, Hyperliquid and others | "Get started for free, no credit card required"; tier limits not captured / unverified | Yes (REST + websocket); terms and limits not captured | Vendor claims "7B+ wallets, 30B+ historical trades, 100M+ tokens" are marketing; cohort definitions not documented on page read |
| Dune (https://dune.com/pricing) | SQL over indexed onchain data, dashboards | Many (not enumerated here) | Re-fetched 2026-12-03 with a live Firecrawl scrape (`maxAge: 0`) of https://dune.com/pricing: Free $0/mo, view-only ("Viewing dashboards stays free, paid plans add query execution"); Analyst $65/mo with 4,000 credits; Plus $349/mo with 25,000 credits; Enterprise 100,000+ / custom. Extra-credit prices $0.016 (Analyst) and $0.014 (Plus) also appeared in the feature table. Overseers 2 and 3 did not see the dollar figures in their fetches; this revision keeps the figures as seen on that live scrape, with that disagreement noted in the index. 7-day trial is stated. | Yes; monthly request limits, throttled when exceeded | Data quality depends on query authors; not measured |
| Helius (https://www.helius.dev/pricing) | Solana RPC, Wallet API (Beta) with funded-by, identity | Solana | Free $0: 1M credits, 10 requests/s, community support; Developer $49 (10M credits, 50 rps); Business $499 (100M, 200 rps); Professional $999 (200M, 500 rps) | Yes; funded-by "requires a paid plan" (Free key returns 403) | Funded-by = first incoming SOL transfer; Beta, "endpoints and response formats may change" |

## Fit for our batch-2 tests
- Funding lineage: Helius Free RPC (self-compute first funder) + Solscan/Etherscan UI spot checks; Etherscan Free for EVM within limits.
- Graveyard / bundle backtests: no paid tool needed; public datasets (see the specs file).
- Labeled-list sources (GMGN/Cielo/Birdeye/Nansen/Bubblemaps API): terms and some limits still not captured; those uses stay rejected until they are (O3).


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0073.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0073.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L28; e.g. “/ 7 / [tools comparison](../raw/research/2026-12-03-whale-tools-comparison.md) / Free-first stack: Helius Free RPC + explorers” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-tools-comparison.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L14; e.g. “- 2026-12-03-whale-tools-comparison.md” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L218, L224; e.g. “### Wallet tools comparison” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1230; e.g. “/ Lineage / whale / Wallet tools comparison / not enough data / — / raw/research/2026-12-03-whale-tools-compar” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L623; e.g. “/ M-0073 / Wallet tools comparison / descriptive only / descriptive-only entry: no locked rule set or code tha” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L141; e.g. “/ M-0073 / Wallet tools comparison / descriptive only / descriptive-only entry: no locked rule set or code tha” |

Trail size: 18 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×1; Research note ×2; Results ×1; Study file ×12.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
