# M-0061 Hyperliquid top traders

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This is a paper log of public Hyperliquid top-trader positions, starting December 4, 2026. The idea is that seeing what highly ranked traders are holding might be informative. It is research only, because Hyperliquid restricts US users, and later review kept a related automated-read idea paused over an unresolved safety question. There is no backtest and no finished results file. It hasn't been judged as a trading rule.

| Field | Detail |
|---|---|
| Also known as | HL whale; HL top traders |
| What it is | Paper log of public Hyperliquid top-trader positions, from Dec 4, 2026 forward. Research only: Hyperliquid restricts US users. |
| Where the idea came from | Public HL leaderboard / positions. |
| Suggested by | the Owner, Dec 4, 2026, 9:33 PM MST |
| Pre-registered / locked | whale-forward-paper prereg 2026-12-04; Overseer 3 later noted the HL whale ruling moves to a later window |
| Run dates | paper log starting Dec 4, 2026 |
| PREREG file(s) | backtests/preregs/whale-forward-paper-prereg-20261204.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** No backtest. Research only because of the US-user restriction. No finished results.md was found.
- **Results files listed:** not in files as a finished results.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0061.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0061.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 11 line(s): L41, L202, L203, L204, L206, L207 (+5 more); e.g. “/ 16 / Hyperliquid whale positioning / claim / no (forward collection) / history /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 8 line(s): L59, L96, L302, L303, L307, L371 (+2 more); e.g. “/ 16 / Hyperliquid whale positioning / Forward collection only / REJECT / REJECT /” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-funding-rate-windows/test_plan-amendment-20261203-2215.md` | mentions 1 line(s): L4; e.g. “Data deviation: the spec prefers Binance USD-M funding; no Binance data is used. Funding A = Kraken Futures PF” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-pulse-deep.md` | mentions 4 line(s): L27, L37, L39, L69; e.g. “- Removed tests: "buy at detection" entry, social-burst lead / trade-ahead-of-pump-schedules, CVD divergence f” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-whale-deep.md` | mentions 4 line(s): L8, L11, L30, L72; e.g. “binance_us_execution: only two items touch the Owner's venue. Exchange-flow (file 5) is a dashboard context line onl” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` | mentions 2 line(s): L18, L28; e.g. “The core claim in the 8no0x8 post the Owner flagged is: "Bots can draw any candle they want. They still can't fake” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-liquidation-bursts.md` | mentions 3 line(s): L13, L26, L44; e.g. “- Test venue: spot only (Binance.US, the venue where the Owner buys, with Coinbase/Kraken as proxies). Perp and Hy” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-tool-stack-devices.md` | mentions 4 line(s): L17, L26, L30, L43; e.g. “- Hyperliquid listed as read-only context only; perps/TWAP rules are outside limits (O1).” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-whale-execution-footprints.md` | mentions 11 line(s): L12, L14, L19, L21, L27, L28 (+5 more); e.g. “- Framing: context and research-only feature. TWAP-follow/fade and wallet-score tests removed as trading tests” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md` | mentions 7 line(s): L8, L22, L32, L33, L36, L51 (+1 more); e.g. “binance_us_execution: none. Cases are Hyperliquid perps and Polymarket. Neither is executable on Binance.US. N” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-how-whales-execute-buys.md` | mentions 9 line(s): L8, L14, L20, L28, L33, L35 (+3 more); e.g. “binance_us_execution: none as a signal. Evidence is Hyperliquid and Uniswap. On Binance.US the only use is rea” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-worked-lineage-traces.md` | mentions 10 line(s): L8, L11, L26, L33, L49, L52 (+4 more); e.g. “binance_us_execution: none. These are Solana, Arbitrum and Hyperliquid traces. Nothing here can be executed on” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 2 line(s): L26, L82; e.g. “/ 5 / [smart-money copy following](../raw/research/2026-12-03-whale-smart-money-copy-following.md) / Wallet informativeness pe” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 8 line(s): L59, L96, L302, L303, L307, L371 (+2 more); e.g. “/ 16 / Hyperliquid whale positioning / Forward collection only / REJECT / REJECT /” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-funding-rate-windows.md` | mentions 2 line(s): L38, L61; e.g. “- **F4 (commercial, Nov 2026):** annualized BTC funding paid in Nov 2026: Hyperliquid 6.83%, Binance 6.06%, By” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-korean-listings.md` | mentions 3 line(s): L12, L21, L34; e.g. “When Upbit (or Bithumb) announces it will open a Korean-won trading market for a token, the price often jumps ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-backtest-specs.md` | mentions 1 line(s): L137; e.g. “- Delay ladder: include 60 s and 120 s (not only 5–15 s). Zhai's one-second Hyperliquid result is not a fill a” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 4 line(s): L17, L22, L29, L32; e.g. “Two different questions get blurred. (1) Do some wallets carry real, persistent information? The best measured” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-tools-comparison.md` | mentions 1 line(s): L33; e.g. “/ Birdeye Data (https://birdeye.so/data-api) / Token/wallet/trade data; smart-money/KOL/whale money-flow for S” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-F7-ssrn7520320.txt` | mentions 1 line(s): L217; e.g. “nals and the Hyperliquid backstop. Our analysis addresses a different question—whether” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-study-part1-do-token-unlocks-crash-prices.md` | mentions 1 line(s): L57; e.g. “Bitway's $130.08M BTW release (3.26% of released supply) headlines over $828M in scheduled cliff unlocks led b” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-study-what-the-market-does-around-a-token-unlock.md` | mentions 1 line(s): L250; e.g. “Bitway's $130.08M BTW release (3.26% of released supply) headlines over $828M in scheduled cliff unlocks led b” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` | mentions 6 line(s): L126, L128, L141, L142, L143, L144; e.g. “Confirms the Batch-01 REJECT of funding windows as entries. Locked rule: long spot 24h after bottom-decile Hyp” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | mentions 5 line(s): L27, L51, L89, L97, L139; e.g. “/ C / Whale execution footprints: TWAP-follow, wallet-identity features, same-size drip as entry / Moderate on” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md` | mentions 7 line(s): L33, L34, L72, L73, L74, L114 (+1 more); e.g. “/ 3 / Fresh-wallet pre-event funding (Hyperliquid, Polymarket) / (a) timelines as published; (b) attributions;” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-02-whale-lineage-verdict.md` | mentions 2 line(s): L15, L28; e.g. “- **Binance.US applicability: none shown.** Every method and dataset is about Solana/pump.fun/Raydium/Meteora,” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L113; e.g. “- 16 Hyperliquid whale positioning: forward collection only; perp venue not US-accessible (data-read only); wh” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 3 line(s): L36, L42, L61; e.g. “/ C1 / Whales split flow into metaorders / TWAPs (square-root impact; public Hyperliquid TWAPs) / **ACCEPT** (” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-whale-deep-review.md` | mentions 8 line(s): L15, L31, L41, L44, L97, L99 (+2 more); e.g. “verification_done: arXiv metadata for 16 cited IDs; full-text reads of Marino et al. (2602.14860) and Chi et a” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L48; e.g. “/ 5 / Smart-money copy-following / **REJECT** as an entry signal or copy-trading. A paper-only shadow test is ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L113; e.g. “/ 16 / Hyperliquid whale positioning / REJECT / Claim from news snapshots; whale definition varies by outlet; ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L38; e.g. “/ 3 / Funding-extreme 24h spot long (Hyperliquid BTC, locked Test 3 rule) and RohOnChain (a) fade / **REJECT**” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 9 line(s): L33, L35, L44, L68, L122, L135 (+3 more); e.g. “/ C / Whale execution footprints / public TWAPs / wallet identity / SHRINK / Split-order impact is well measur” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 9 line(s): L13, L46, L58, L101, L123, L130 (+3 more); e.g. “The batch is mostly careful. The worked traces and the Hyperliquid/Arbitrum facts reproduce. The writing is ho” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L35; e.g. “- **F4 Renesis:** funding figures match (BTC: Hyperliquid 6.83%, Binance 6.06%, Bybit 4.77%, OKX 4.53%; negati” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L138; e.g. “- Zhai is measured, but at one-second horizons on Hyperliquid perps, so it informs market makers, not delayed ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-05-x-references-review.md` | mentions 1 line(s): L115; e.g. “- **Evidence class:** method (not a result). Companion post is **simulated/screenshot**. I extracted the video” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 2 line(s): L204, L293; e.g. “/ 16 Hyperliquid whale positioning / REJECT / Claim-only; perp venue not accessible to the Owner; whale definitions ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md` | mentions 4 line(s): L15, L34, L75, L131; e.g. “/ Funding bottom-decile, long spot 24h / REJECT / Yes. Reproduced exactly. The gross edge decays: +31.1 bps (f” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-venue-alternatives-review.md` | mentions 1 line(s): L71; e.g. “Other non-US venues are handled more carefully: Bybit and Hodl Hodl are excluded; Bitget is not added to the l” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md` | mentions 1 line(s): L34; e.g. “- 0x_exit pickup_crypto: "I tried the ai agents on hyperliquid too ended up on cheetah because the fills actu” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-backup-x-article-images-and-embeds.md` | mentions 2 line(s): L46, L48; e.g. “2. immortalhowwl 2126288856253075521 (2026-11-27 12:15:42 UTC; 97,914 impressions): "I used Grok Bot to build” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md` | mentions 1 line(s): L13; e.g. “- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK, plus the Backup Researcher's image and” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-x_insider4-four-validation-gates.md` | mentions 2 line(s): L48, L53; e.g. “/ Companion post: "$100 TO $2,158 BY MORNING", "31 trades. 71% win rate. Max drawdown -9.8%. Funding earned +$” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-venue-alternatives.md` | mentions 4 line(s): L25, L190, L191, L252; e.g. “4. **Free keyless best bid/ask exists for:** Kraken, Coinbase Exchange, Gemini, Bitstamp, Binance.US, Crypto.c” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-3-2026-12-04-O3-CHANGES.md` | mentions 1 line(s): L31; e.g. “LABEL: "RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live with” |
| 2026-12-04 | Study file | `backtests/2026-12-04-lowfee-scalping/fees/HL-fees-snapshot-2026-12-04.md` | mentions 7 line(s): L1, L4, L18, L65, L71, L86 (+1 more); e.g. “<!-- SNAPSHOT of https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees (markdown variant: append .md) -” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/whale-forward-paper-prereg-20261204.md` | listed in the catalog (prereg_path); mentions 5 line(s): L15, L17, L29, L67, L68; e.g. “/ 3 / Hyperliquid top-trader positions / PAUSED 2026-12-04: pending HL terms ruling (script flag PAUSED in wha” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` | mentions 6 line(s): L7, L11, L13, L17, L38, L43; e.g. “## 1. Lead Brain's Hyperliquid ruling (verbatim in substance), 2026-12-04 21:53 MST” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2233.md` | mentions 1 line(s): L36; e.g. “Horizons, metric, baseline, Holm family (m=24), paper period, minimum n, cost hurdle, "INSUFFICIENT (unproven)” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 | Research note | `raw/research/2026-12-04-crosscheck-backup-deep-dives.md` | mentions 10 line(s): L6, L13, L15, L35, L49, L55 (+4 more); e.g. “method: second source or re-run on free public data only: arXiv full-text PDFs (pdftotext), Hyperliquid public” |
| 2026-12-04 | Overseer review / clearance | `raw/research/2026-12-04-github-tools-review.md` | mentions 3 line(s): L56, L79, L207; e.g. “- `tradememory sync hyperliquid` POSTs to `https://api.hyperliquid.xyz/info` for public `userFillsByTime` (rea” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 4 line(s): L31, L88, L138, L144; e.g. “- Data venue is Coinbase (approved). Costs are Hyperliquid-style (not approved, US-restricted). The prereg alr” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-lowfee-scalping-clearance.md` | mentions 1 line(s): L26; e.g. “/ 6 / Research-only label hard-coded / MET / engine.LABEL and NOTES are copied into every verdict and into the” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-hyperliquid-info-api-terms-check.md` | mentions 23 line(s): L1, L4, L8, L13, L14, L15 (+17 more); e.g. “# Terms check: Hyperliquid public read-only info API and stats-data leaderboard (US person, personal research)” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | mentions 26 line(s): L6, L14, L23, L30, L32, L37 (+20 more); e.g. “sources_read: x namespace (posts, X Articles via article.plain_text, thread via conversation_id search, video ” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-polymarket-terms-check.md` | mentions 2 line(s): L4, L33; e.g. “Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u), item 4; approvals items 15-16 (logged te” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 2 line(s): L38, L52; e.g. “/ **Hyperliquid** / **NO**: ToS §1.6 (last updated June 15 2026, OFFICIAL, see 2026-12-04-hyperliquid-info-api” |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:33 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L71` | 2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking |
| 2026-12-04 21:51 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L199` | whale forward-only paper tracking PREREG (4 signals x BTC/ETH x +24h/+72h/+7d, Holm m=24, min n=30 events/signal-coin, paper 2026-12-05..2027-03-04, scoring >= 2027-03-12 (sha 0d8265f4a09b) |
| 2026-12-04 21:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L200` | whale-forward-paper AMENDMENT 1: Lead Brain HL ruling PASS WITH CONDITIONS (21:53 MST); S3 stays PAUSED until later amendment after O3 review window with no objection; S2 aut (sha 3b0121b7c7d2) |
| 2026-12-04 22:34 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L218` | whale-forward-paper AMENDMENT 2: S2 frozen selection BLOCKED (0 of 60 wallets qualified, none had >=30 BTC/ETH buy events); S2 stays PAUSED in code; S3 stays PAUSED pendi (sha ac2ad11c5186) |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-funding-rate-windows/results.md` | mentions 45 line(s): L15, L16, L24, L25, L36, L315 (+39 more); e.g. “/ hyperliquid / BTC / 119 / 2.9 / -67.1 / -3.09 / -11.1 / -0.51 / -162.1 / -7.46 / REJECT /” |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-funding-rate-windows/results_v0_legacy.md` | mentions 7 line(s): L10, L16, L366, L368, L370, L372 (+1 more); e.g. “- Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"/"ETH","startTime":.” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 11 line(s): L41, L202, L203, L204, L206, L207 (+5 more); e.g. “/ 16 / Hyperliquid whale positioning / claim / no (forward collection) / history /” |
| ~2026-12-04 23:14 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/farside-legal.txt` | mentions 1 line(s): L1; e.g. “LEGAL NOTICE: DR CRAIG STEVEN WRIGHT IS NOT SATOSHI NAKAMOTO &#8211; Farside Investors Skip to the content Fun” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | README | `backtests/2026-12-03-funding-rate-windows/README.md` | mentions 1 line(s): L2; e.g. “Rerun: `python3 run_backtest.py` (about 25 s). Refetch: `python3 fetch_data.py` (Kraken Futures historicalfund” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-funding-rate-windows/test_plan.md` | mentions 1 line(s): L6; e.g. “- Funding B (longer public non-Binance history): Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"f” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-quiet-vol-breakout/results.md` | mentions 3 line(s): L151, L155, L157; e.g. “Holm correction across the 4 pre-registered tests (placebo p-values; funding fade = Hyperliquid RohOnChain (a)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-four-mood/DATA-SOURCES.md` | mentions 1 line(s): L4; e.g. “- Costs: Kraken Pro Tier 1 0.40% maker / 0.80% taker (COST-RULE-2026-12-03-2326, sha 1660d5a2...650c); measure” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/DATA-QUALITY.md` | mentions 1 line(s): L3; e.g. “Generated 2026-12-04 20:58 . Frozen cutoff 2026-12-04T23:00:00Z. Coinbase SPOT is a proxy for Hyperliquid PERP” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/DATA-SOURCES.md` | mentions 3 line(s): L9, L10, L14; e.g. “/ Perp funding history / Hyperliquid public info API `POST https://api.hyperliquid.xyz/info {"type":"fundingHi” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-lowfee-scalping/PREREG.md` | mentions 7 line(s): L7, L13, L18, L53, L60, L61 (+1 more); e.g. “Does fast, low-fee scalping make money after fees? Trigger: an X post claiming 174 trades/hour on Hyperliquid ” |
| ~2026-12-04 23:15 | README | `backtests/2026-12-04-lowfee-scalping/README.md` | mentions 1 line(s): L3; e.g. “Question: does fast, low-fee 1-minute scalping (long+short) make money after Hyperliquid-style fees? Trigger: ” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-holdout.md` | mentions 1 line(s): L3; e.g. “**RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a ” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-summary.md` | mentions 1 line(s): L3; e.g. “**RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a ” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L22; e.g. “/ 15 / Fresh-wallet pre-event funding / how whales execute buys / whale execution footprints / NOT RUN / forwa” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L21; e.g. “/ 16 / Hyperliquid whale positioning / Forward collection only / REJECT / REJECT / Claim-only; perp not US-tra” |
| ~2026-12-04 23:15 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/farside-privacy.txt` | mentions 1 line(s): L1; e.g. “Privacy Policy &#8211; Farside Investors Skip to the content Fund ETF Flows Bitcoin Ethereum Solana Hyperliqui” |
| ~2026-12-04 23:15 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/whale-hl-robots-api.meta.txt` | mentions 1 line(s): L1; e.g. “url=https://api.hyperliquid.xyz/robots.txt fetched=2026-12-04 21:39:38 MST sha256=e3b0c44298fc1c149afbf4c8996f” |
| ~2026-12-04 23:15 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/whale-hl-robots-app.meta.txt` | mentions 1 line(s): L1; e.g. “url=https://app.hyperliquid.xyz/robots.txt fetched=2026-12-04 21:39:38 MST sha256=95f06b47879296b2b7b3abb66c0d” |
| ~2026-12-04 23:15 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/whale-hl-robots-stats.meta.txt` | mentions 1 line(s): L1; e.g. “url=https://stats-data.hyperliquid.xyz/robots.txt fetched=2026-12-04 21:39:38 MST sha256=a824bc7739e226e1b40ea” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/scalping-8no0x8-174-trades.md` | mentions 3 line(s): L1, L5, L8; e.g. “# Gist: "174 trades an hour on Hyperliquid" (8no0x8) and the Kalman post (Dan1ro0)” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/whale-0xgull-insider-wallets.md` | mentions 2 line(s): L7, L23; e.g. “- **What the team measured (Dec 4, 4:27 PM MST):** the four wallets are **real** on Hyperliquid (public data),” |
| ~2026-12-04 23:15 | Strategy note | `strategies/four-mood-regime.md` | mentions 1 line(s): L17; e.g. “Test on ten-year data, BTC/ETH/SOL plus the basket, with Kraken costs as the main row and Hyperliquid fees as ” |
| ~2026-12-04 23:15 | Strategy note | `strategies/low-fee-scalping.md` | mentions 3 line(s): L5, L9, L12; e.g. “- **Source:** 8no0x8 "174 trades/hr on Hyperliquid" post (hype per audit) and the Owner's question whether tiny tra” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-four-mood/PREREG.md` | mentions 1 line(s): L79; e.g. “/ HL_TT / 2 x 0.045% = 0.0009 / sensitivity only (Hyperliquid perps base tier taker, fee snapshot 2026-12-04, ” |
| ~2026-12-04 23:16 | Results | `backtests/2026-12-04-lowfee-scalping/results-train.md` | mentions 1 line(s): L3; e.g. “**RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a ” |
| ~2026-12-04 23:16 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/whale-hl-terms-rendered.txt` | mentions 25 line(s): L1, L5, L11, L12, L13, L15 (+19 more); e.g. “Hyperliquid” |
| ~2026-12-04 23:16 | Idea / reference note | `references/snapshots/2026-12-04-terms-checks/whale-hl-terms.meta.txt` | mentions 1 line(s): L1; e.g. “url=https://app.hyperliquid.xyz/terms fetched=2026-12-04 21:39:37 MST sha256=7db4be14c25de078128bb933900583ba1” |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/hl-terms.txt` | mentions 1 line(s): L2; e.g. “Hyperliquid” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/rh-perps.txt` | mentions 2 line(s): L331, L341; e.g. “Hyperliquid perpetual futures specifications” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 1 line(s): L10; e.g. “references/SOURCES.md checked 2026-12-05 01:27 MST: sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be926472282” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 1 line(s): L10; e.g. “references/SOURCES.md checked 2026-12-05 01:08 MST: sha256 79686fbe5fad37a9a22354aa7ac9177d7377d8746a24d25dffe” |
| 2026-12-05 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/TERMS-US-ACCESS-2026-12-05.md` | mentions 2 line(s): L13, L19; e.g. “/ Hyperliquid / app.hyperliquid.xyz/terms "Last updated on June 15, 2026"; section 1.6 defines Restricted Pers” |
| 2026-12-05 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/hyperliquid-terms-SEARCH-2026-12-05-0027MST.md` | mentions 3 line(s): L1, L2, L4; e.g. “# Search-index capture (hyperliquid.xyz/terms returned HTTP 403 to curl and to the fetch tool; app.hyperliquid” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 1 line(s): L10; e.g. “references/SOURCES.md checked 2026-12-05 01:27 MST: sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be926472282” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` | mentions 1 line(s): L93; e.g. “- The recurring DCA buys still have no stop, and Hyperliquid terms are unreviewed (older open items, unchanged” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 1 line(s): L57; e.g. “- Funding sources on scored paths: OKX realized funding IS the PRIMARY cashflow on scored paths: the 12 locked” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-verdict-wording-corrections.md` | mentions 2 line(s): L51, L53; e.g. “- **Data-licence / terms-check results:** "FAIL (do not use)", "FLAG means do not use", and similar in `refere” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/fetch-log.txt` | mentions 1 line(s): L6; e.g. “2026-12-04 23:57:01 MST/hl-terms/https://app.hyperliquid.xyz/terms/200/8483/7db4be14c25de078128bb933900583ba17” |
| ~2026-12-05 00:02 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/SNAPSHOTS.tsv` | mentions 2 line(s): L10, L13; e.g. “hyperliquid-terms https://hyperliquid.xyz/terms 403 111 a824bc7739e226e1b40ea0f8c4e4f4c6f796fc3b4abfa6e9abe3bd” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 5 line(s): L9, L15, L26, L47, L73; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 4 line(s): L9, L26, L41, L71; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 4 line(s): L9, L27, L67, L94; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 5 line(s): L9, L15, L26, L47, L73; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 5 line(s): L42, L64, L112, L122, L141; e.g. “Lead Brain's clearance row is also taken as acceptance of the data-terms facts in terms/TERMS-US-ACCESS-2026-12-05” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-hyperliquid-signal3-review.md` | mentions 10 line(s): L1, L3, L16, L28, L30, L32 (+4 more); e.g. “# Overseer 3 — Hyperliquid Signal 3 ruling review (2026-12-06)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | mentions 1 line(s): L360; e.g. “**Current tested definition (catalog, T7):** Coinbase 1-minute candles for BTC, ETH, SOL with Hyperliquid-styl” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | mentions 5 line(s): L17, L193, L201, L207, L445; e.g. “- Many sources use Binance, Bybit, Hyperliquid or CME-futures prices. The team's own data is Coinbase/Kraken (” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-ta-strategies-code-ready-rules.md` | mentions 2 line(s): L352, L468; e.g. “/ DMA-V10 Keel golden cross, default settings (S59, excerpt) / Hyperliquid perps, 2024-08-15 to 2026-12-01, ne” |
| 2026-12-06 15:03 | PREREG-LOG row | `backtests/PREREG-LOG.md#L301` | whale signal-3 ruling: OVERSEER 3 OBJECTION (status REJECT, Signal 3 stays PAUSED, FORWARD-PAPER LOGGING ONLY, NOT EXECUTABLE ON HL; review sha prefix 56d0f0791d8ac1ea) (sha 56d0f0791d8a) |
| ~2026-12-06 15:08 | Idea / reference note | `references/repo-rules/tradememory-protocol.md` | mentions 1 line(s): L10; e.g. “- `tradememory sync hyperliquid --address 0xYourAddress` — public fills, no key (README). Hyperliquid's API "s” |
| ~2026-12-06 15:15 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/PREREG-HEDGE-V2.md` | mentions 1 line(s): L42; e.g. “- Funding: OKX realized rate x q x swap mark per settlement in (entry, exit] (PRIMARY); Hyperliquid sensitivit” |
| 2026-12-06 15:20 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L152` | 2026-12-06 15:20 MST: Brain Architect sync with the Owner and Lead Brain (14:58 to 15:16) |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 5 line(s): L12, L13, L64, L65, L66; e.g. “/ 2026-12-04 05:27 UTC / Funding extreme 24h long, locked rule v1 (hyperliquid BTC; BUS/KT1) / 2026-12-03-fund” |
| ~2026-12-06 17:27 | PREREG / plan | `backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md` | mentions 1 line(s): L24; e.g. “- Sensitivity rows (reported, never used for a gate): `two_way` (the base text's original PRIMARY: r x q x mar” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 2 line(s): L29, L30; e.g. “- 2026-12-04 16:34 MST: The Owner-approved linked-articles audit (executor job for Lead Brain): references/2026-12-04-li” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/godric-oi.txt` | mentions 3 line(s): L116, L127, L133; e.g. “Dec 6, 2026 · Binance, Bybit, OKX, Bitget, Hyperliquid and 12 more” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/markettrace.txt` | mentions 2 line(s): L958, L1007; e.g. “BTC at $76,000. Cross-venue open interest $17.44 billion: Binance $8.13 billion, Bybit $4.37 billion, Hyperliq” |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 2 line(s): L8, L28; e.g. “/ 2026-12-04 22:33 MST / Whale forward-paper: (a) Hyperliquid terms ruling (Lead Brain 21:53 MST, PASS WITH CONDIT” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L199; e.g. “- Hyperliquid whale Signal 3 and prediction markets (Overseer 3, logged 2026-12-06 15:20 MST): Hyperliquid wha” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L248; e.g. “- Measured: Fresh-wallet pre-event funding is described on Hyperliquid and Polymarket. No team holdout measure” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L64; e.g. “Hyperliquid TWAP following: not built (no public all-market TWAP feed found that does not need a wallet list).” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 7 line(s): L165, L167, L199, L203, L224, L282 (+1 more); e.g. “- **Gist:** The idea is to watch accounts that look profitable and buy what they buy, or what they are likely ” |
| ~2026-12-06 18:42 | Study file | `EXPORT-README.md` | mentions 1 line(s): L156; e.g. “- Funding-carry, perpetual futures funding history, and Hyperliquid fee rows” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 23 line(s): L186, L326, L328, L336, L360, L520 (+17 more); e.g. “/ [C-05](#c-05) / CURRENT / Dec 4, 2026 / Scalping / Tiny trades can only have a chance where fees are tiny; t” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 3 line(s): L112, L611, L625; e.g. “/ M-0075 / Low-fee 1-minute scalping / tested; 0 of 42 BTC variants underpowered on the gate row (n<100); ETH/” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 2 line(s): L129, L143; e.g. “/ M-0061 / Hyperliquid top traders / forward paper / forward paper only: needs live or forward data; no histor” |

Trail size: 142 items. FINDINGS.md conclusion IDs mentioning this method: C-05, C-06, C-09, C-29.

By type: Amendment / addendum ×7; Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×5; FINDINGS.md section ×1; Idea / reference note ×28; Overseer review / clearance ×26; PREREG / plan ×10; PREREG-LOG row ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×2; README ×3; Research note ×22; Results ×7; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Strategy note ×2; Study file ×24.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
