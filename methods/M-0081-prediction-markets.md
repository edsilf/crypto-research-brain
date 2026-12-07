# M-0081 Prediction markets (crypto forward)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Shorting, futures and bets** · Status: **forward paper**

## CFO's note

This is forward tracking of crypto price bets on prediction markets such as Polymarket, not a hindsight backtest. The idea is that those event contracts might be a different way to express a view on Bitcoin or other prices. There is no backtest results file for this book. Review has limited this to paper logging on the US Polymarket gateway, with a dry run required before any paper clock starts; a related wallet audit of a public account is a claims review, not this method’s score. It hasn't been judged as a finished strategy.

| Field | Detail |
|---|---|
| Also known as | Polymarket / Kalshi crypto bets; prediction-markets-crypto-forward |
| What it is | Forward tracking of crypto price bets on prediction markets such as Polymarket or Kalshi, not a hindsight backtest. |
| Where the idea came from | the Owner's shorts / futures / bets track, part 4. Related: the Dan1ro0 Polymarket wallet audit in Claims. |
| Suggested by | the Owner, Dec 4, 2026 |
| Pre-registered / locked | backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md (amendments 2026-12-05 00:08 and 00:16) |
| Run dates | forward only; no backtest results.md |
| PREREG file(s) | backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** No backtest results file. Overseer 3 had noted the prediction-markets ruling in a later review window, with no objection yet in that message. The Dan1ro0 wallet audit (claims item 1) found a real wallet: '+$475,961' matched gross trade P&L ($475,159 at the post date); Polymarket's net economic P&L was $317,649 then, with $349,722 in fees paid. That audit is not this prereg's forward book.
- **Results files listed:** not in files as a study results.md; claims audit in references/2026-12-04-linked-articles-audit.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0116](M-0116-polymarket-odds-lead-lag.md) Polymarket odds lead-lag (descriptive only)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0081.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0081.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 7 line(s): L43, L222, L223, L224, L227, L264 (+1 more); e.g. “/ 18 / Polymarket odds lead-lag / none / unverified / likely coincident /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 8 line(s): L61, L98, L326, L327, L328, L331 (+2 more); e.g. “/ 18 / Polymarket odds lead-lag / Placeholders; no evidence / REJECT / REJECT /” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-pulse-deep.md` | mentions 1 line(s): L54; e.g. “/ x.com/Dan1ro0/status/2124620166893891891 (Kalman, Polymarket 5-min BTC) / Nov 25 / Not a pulse method; simil” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-whale-deep.md` | mentions 1 line(s): L8; e.g. “binance_us_execution: only two items touch the Owner's venue. Exchange-flow (file 5) is a dashboard context line onl” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md` | mentions 3 line(s): L8, L39, L51; e.g. “binance_us_execution: none. Cases are Hyperliquid perps and Polymarket. Neither is executable on Binance.US. N” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-how-whales-execute-buys.md` | mentions 1 line(s): L18; e.g. “- De-duplicated: Karbalaii is cited once (pump-groups file) and the Polymarket timeline once (fresh-wallet fil” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 2 line(s): L26, L82; e.g. “/ 5 / [smart-money copy following](../raw/research/2026-12-03-whale-smart-money-copy-following.md) / Wallet informativeness pe” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 8 line(s): L61, L98, L326, L327, L328, L331 (+2 more); e.g. “/ 18 / Polymarket odds lead-lag / Placeholders; no evidence / REJECT / REJECT /” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md` | mentions 1 line(s): L27; e.g. “/ Jia & Sun, Polymarket copy test https://arxiv.org/abs/2610.34754 / created 2026-10-26 (preprint, not confirm” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 5 line(s): L17, L23, L29, L33, L47; e.g. “Two different questions get blurred. (1) Do some wallets carry real, persistent information? The best measured” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-tools-comparison.md` | mentions 1 line(s): L24; e.g. “/ Arkham (https://arkm.com, API https://arkm.com/api, guide https://arkm.com/api/docs) / Entity-labeled explor” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-keyrock-locked-to-liquidity.txt` | mentions 1 line(s): L198; e.g. “Prediction Markets, The Next Frontier of Financial Markets” |
| 2026-12-03 | Research note | `raw/research/sources/jurisdiction/MBDITF-Final-Report_2026-12-03.txt` | mentions 2 line(s): L216, L217; e.g. “(proving age or citizenship without revealing personal data), decentralized prediction markets” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md` | mentions 1 line(s): L33; e.g. “/ 3 / Fresh-wallet pre-event funding (Hyperliquid, Polymarket) / (a) timelines as published; (b) attributions;” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-02-whale-lineage-verdict.md` | mentions 2 line(s): L15, L28; e.g. “- **Binance.US applicability: none shown.** Every method and dataset is about Solana/pump.fun/Raydium/Meteora,” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L115; e.g. “- 18 Polymarket odds lead-lag: thresholds are placeholders, no evidence; 1-hour hold cannot clear 0.70%; read-” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-whale-deep-review.md` | mentions 6 line(s): L31, L44, L52, L99, L109, L113; e.g. “Practical fit: The Owner buys manually on a spot venue (per owner). Most of this batch is Solana launch lineage or Hyperliquid/Pol” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L115; e.g. “/ 18 / Polymarket lead-lag / REJECT / No evidence at all, thresholds are placeholders, history and API unverif” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 3 line(s): L16, L130, L349; e.g. “2. The Maduro/Polymarket wallet paragraph still sits next to a DOJ release, so a reader can rebuild a person-l” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 2 line(s): L21, L143; e.g. “/ 5 / Smart-money copy following / REJECT / Direct follow tests lost money (32 of 32 configs negative; Polymar” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L206; e.g. “/ 18 Polymarket odds lead-lag / REJECT / No study found, placeholder thresholds, likely contemporaneous; data ” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-backup-reddit-algotrading-1pgsphr.md` | mentions 1 line(s): L62; e.g. “[4] u/Taltalonix (−1, 21:16): "Definitely, but you probably won't even be able to break even unless you have l” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md` | mentions 1 line(s): L22; e.g. “@RohOnChain "Roan", id 1970191005510180866, account created 2025-09-22, **90,787 followers**, bio "building my” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-1-2026-12-04-R1-KALMAN-R2X-M126.md` | mentions 1 line(s): L7; e.g. “Source rule (quoted in the audit): Estimate_t = Estimate_{t-1} + K x (price_t - Estimate_{t-1}); Z = (price - ” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md` | listed in the catalog (prereg_path); mentions 9 line(s): L2, L3, L7, L9, L14, L21 (+3 more); e.g. “id: prediction-markets-crypto-forward” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 | Research note | `raw/research/2026-12-04-crosscheck-backup-deep-dives.md` | mentions 2 line(s): L42, L136; e.g. “- The 210.18M USDC leg hash; the Specter/Bubblemaps attributions (claims); the Polymarket "Case B" wallet (onl” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | listed in the catalog (results_path); mentions 16 line(s): L6, L22, L41, L42, L49, L51 (+10 more); e.g. “sources_read: x namespace (posts, X Articles via article.plain_text, thread via conversation_id search, video ” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-polymarket-terms-check.md` | mentions 19 line(s): L1, L9, L10, L11, L12, L13 (+13 more); e.g. “# Terms check: Polymarket (international, polymarket.com: Gamma / CLOB / Data APIs) and Polymarket US (QCX LLC” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-ref-dan1ro0-kalman-mean-reversion.md` | mentions 1 line(s): L18; e.g. “- `raw/research/2026-12-03-backup-batch-pulse-deep.md`: the post is described as "Kalman, Polymarket 5-min BTC” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 29 line(s): L3, L5, L11, L12, L13, L25 (+23 more); e.g. “<!-- CORRECTION 2026-12-05 00:16 MST: This file has no prefer/avoid list and no "NOT USABLE" label. Verdict-li” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 7 line(s): L43, L222, L223, L224, L227, L264 (+1 more); e.g. “/ 18 / Polymarket odds lead-lag / none / unverified / likely coincident /” |
| ~2026-12-04 23:14 | Strategy note | `strategies/kalman-mean-reversion.md` | mentions 1 line(s): L8; e.g. “- **Team rating:** no dedicated batch-05 page or formal Lead Brain verdict was found. Existing research only notes” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L23; e.g. “/ 18 / Polymarket odds lead-lag / No evidence / REJECT / REJECT / Placeholders; likely coincident. /” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/scalping-8no0x8-174-trades.md` | mentions 2 line(s): L11, L13; e.g. “## Dan1ro0, Kalman on Polymarket” |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/cb-deriv-fees.txt` | mentions 1 line(s): L15; e.g. “Prediction markets” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/kraken-fut-us.txt` | mentions 1 line(s): L1026; e.g. “Bitnomial, Inc., headquartered in Chicago, is a derivatives exchange company that owns and operates U.S. CFTC-” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/poly-docs-fees.txt` | mentions 10 line(s): L2, L8, L10, L30, L37, L91 (+4 more); e.g. “Fees - Polymarket Documentation” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/poly-geo.txt` | mentions 7 line(s): L1, L12, L15, L16, L25, L165 (+1 more); e.g. “Geographic Restrictions / Polymarket Help Center” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/poly-geoblock-api.txt` | mentions 14 line(s): L2, L8, L10, L313, L316, L323 (+8 more); e.g. “Geographic Restrictions - Polymarket Documentation” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/poly-tos.txt` | mentions 17 line(s): L1, L4, L33, L34, L35, L40 (+11 more); e.g. “Terms of Use / Polymarket” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/poly-web-vs-app.txt` | mentions 16 line(s): L1, L12, L16, L17, L18, L21 (+10 more); e.g. “Website vs App - What's the Difference? / Polymarket Help Center” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/polyus-trust.txt` | mentions 48 line(s): L1, L5, L7, L9, L17, L30 (+42 more); e.g. “Trust & Safety Hub / Polymarket” |
| ~2026-12-04 23:58 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/kalshi-quickstart-md.txt` | mentions 1 line(s): L741; e.g. “Kalshi’s orderbook structure is unique due to the nature of binary prediction markets. The API only returns bi” |
| ~2026-12-04 23:59 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/polyus-intro.txt` | mentions 16 line(s): L2, L10, L13, L181, L184, L185 (+10 more); e.g. “Introduction - Polymarket US Documentation” |
| ~2026-12-04 23:59 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/polyus-terms.txt` | mentions 5 line(s): L6, L10, L14, L18, L22; e.g. “Use your friend's code TERMS and get $25 to trade on Polymarket.” |
| ~2026-12-04 23:59 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/polyus-tos.txt` | mentions 1 line(s): L1; e.g. “Terms of Service / Polymarket” |
| ~2026-12-04 23:59 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/polyus-website-tou.txt` | mentions 30 line(s): L6, L32, L33, L34, L35, L322 (+24 more); e.g. “BY USING WWW.POLYMARKETEXCHANGE.COM YOU ACCEPT AND AGREE TO” |
| 2026-12-05 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/TERMS-US-ACCESS-2026-12-05.md` | mentions 1 line(s): L15; e.g. “/ Kalshi (mention only; prediction markets are the Researcher's) / CFTC lists KalshiEX LLC as a designated con” |
| 2026-12-05 | Amendment / addendum | `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0008.md` | mentions 5 line(s): L1, L3, L6, L8, L23; e.g. “# Amendment: prediction-markets-crypto-forward prereg, Lead Brain rulings, 2026-12-05 00:07 MST” |
| 2026-12-05 | Amendment / addendum | `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0016-correction.md` | mentions 5 line(s): L1, L3, L4, L11, L16; e.g. “# Amendment (correction): prediction-markets-crypto-forward prereg, withdraw "NOT USABLE" wording, 2026-12-05 ” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-jupiter-wording-correction.md` | mentions 1 line(s): L25; e.g. “[2026-12-04-us-derivatives-prediction-markets-access.md](2026-12-04-us-derivatives-prediction-markets-access.m” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states.md` | mentions 20 line(s): L1, L5, L9, L17, L19, L20 (+14 more); e.g. “# Neighboring-state check: Kalshi and Polymarket US crypto event contracts (WA, ID, WY, ND, SD, plus the Owner's jurisdiction)” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-verdict-wording-corrections.md` | mentions 4 line(s): L13, L17, L34, L51; e.g. “### 1.1 `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0008.md` (chmod 444, sh” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/fetch-log.txt` | mentions 20 line(s): L4, L8, L21, L23, L24, L25 (+14 more); e.g. “2026-12-04 23:57:01 MST/poly-tos/https://polymarket.com/tos/200/510567/7e1ea87820317cedbdad24f2b4bb7b81b721cc3” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/bitnomial-exchange.txt` | mentions 2 line(s): L48, L98; e.g. “Leveraged spot, perpetuals, futures, options, and prediction markets, all on one CFTC-regulated exchange with ” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/ibkr-cme-fees.txt` | mentions 6 line(s): L3, L41, L81, L238, L264, L297; e.g. “Prediction markets are live” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/ibkr-fut-comm.txt` | mentions 7 line(s): L3, L41, L81, L238, L264, L297 (+1 more); e.g. “Prediction markets are live” |
| ~2026-12-05 00:02 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/webfetch-excerpts.md` | mentions 5 line(s): L27, L28, L29, L30, L34; e.g. “- Action Network (Dec 3, 2026, CLAIM): Polymarket US available in 41 states + DC; "AZ, IL, MD, MA, MI, jurisdiction, NV,” |
| 2026-12-05 00:06 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L226` | prediction-markets-crypto-forward PREREG (Polymarket US BTC UD60 x {55m,30m,10m} + ABD daily x {6h,1h}; T1 model-vs-market Brier diff + T2 paper net P&L at Theta 0.11; Ho (sha d07be7c0e5e5) |
| 2026-12-05 00:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L227` | prediction-markets-crypto-forward AMENDMENT: Lead Brain rulings 00:07 MST. Polymarket US gateway PASS WITH CONDITIONS (6 conditions), Kalshi no data without written permissio (sha 3fab7e85564a) |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/ca-ag-amicus.txt` | mentions 1 line(s): L143; e.g. “. “Prediction markets cannot use federal loopholes to bypass state consumer protection, sports gaming, and gam” |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/ca-amicus-pdf.txt` | mentions 4 line(s): L380, L871, L1624, L1726; e.g. “Selig, Michael S., States Encroach on Prediction Markets,” |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/id-ag-letter.txt` | mentions 1 line(s): L77; e.g. “This week, I joined a bipartisan coalition of 44 attorneys general opposing an effort by a federal regulatory ” |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/polyus-participant.txt` | mentions 33 line(s): L8, L9, L11, L12, L14, L15 (+27 more); e.g. “entered into by and among QCX LLC d/b/a Polymarket US (“Polymarket US”), QC Clearing LLC d/b/a Polymarket” |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/polyus-trust.txt` | mentions 48 line(s): L1, L5, L7, L9, L17, L30 (+42 more); e.g. “Trust & Safety Hub / Polymarket” |
| ~2026-12-05 00:14 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/pages/wa-order-0812.txt` | mentions 1 line(s): L297; e.g. “9 21. Some researchers have noted that prediction markets share “structural” |
| ~2026-12-05 00:15 | Idea / reference note | `references/2026-12-05-kalshi-polymarket-us-neighbor-states-data/fetch-log.txt` | mentions 2 line(s): L3, L14; e.g. “2026-12-05 00:13:53 MST/polyus-trust/https://polymarket.us/trust/200/1019511/b9cc485ebede6da07c37ee41b2f17cdb4” |
| 2026-12-05 00:17 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L229` | prediction-markets-crypto-forward CORRECTION amendment (withdraws 'Kalshi is NOT USABLE for the Owner' from the 00:08 amendment sha 3fab7e85; replaces it with the Owner's jurisdiction GCD 2026- (sha 465815ef8e52) |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 1 line(s): L6; e.g. “- decisions.md 2026-12-04 23:56 MST "the Owner approves a shorting, futures and betting research track (t293u)" (lin” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 1 line(s): L6; e.g. “- decisions.md 2026-12-04 23:56 MST "the Owner approves a shorting, futures and betting research track (t293u)" (lin” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 1 line(s): L6; e.g. “- decisions.md 2026-12-04 23:56 MST "the Owner approves a shorting, futures and betting research track (t293u)" (lin” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 1 line(s): L6; e.g. “- decisions.md 2026-12-04 23:56 MST "the Owner approves a shorting, futures and betting research track (t293u)" (lin” |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 2 line(s): L124, L133; e.g. “- Kalshi (mention only; prediction markets are the Researcher's): CFTC lists KalshiEX LLC as a DCM. https://ww” |
| 2026-12-06 | Amendment / addendum | `backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261206-logger.md` | mentions 13 line(s): L1, L3, L6, L12, L14, L23 (+7 more); e.g. “# Amendment: prediction-markets-crypto-forward logger package, 2026-12-06 17:23 MST” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-prediction-markets-review.md` | mentions 19 line(s): L3, L11, L12, L13, L14, L16 (+13 more); e.g. “Verdict: **SHRINK**. FORWARD-PAPER LOGGING ONLY. Research-only / not executable as a Polymarket or Kalshi trad” |
| 2026-12-06 15:20 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L152` | 2026-12-06 15:20 MST: Brain Architect sync with the Owner and Lead Brain (14:58 to 15:16) |
| ~2026-12-06 17:21 | README | `forward/predmarkets/README.md` | mentions 1 line(s): L1; e.g. “# Polymarket US forward-paper logs” |
| 2026-12-06 17:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L369` | prediction-markets-crypto-forward LOGGER PACKAGE amendment (O3 review ef3c3f2d SHRINK, FORWARD-PAPER LOGGING ONLY; paper clock not started). Endpoints scripts/predmarkets (sha 6b4af3d50fb7) |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 3 line(s): L29, L35, L37; e.g. “- 2026-12-04 16:34 MST: The Owner-approved linked-articles audit (executor job for Lead Brain): references/2026-12-04-li” |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 4 line(s): L15, L17, L19, L24; e.g. “- 2026-12-05 00:06 MST, Crypto Researcher: references/2026-12-04-us-derivatives-prediction-markets-access.md (” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L199; e.g. “- Hyperliquid whale Signal 3 and prediction markets (Overseer 3, logged 2026-12-06 15:20 MST): Hyperliquid wha” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L206, L248; e.g. “- Measured: A pump.fun follower was negative in all 32 out-of-sample configs (Gafarov). Jia & Sun's Polymarket” |
| ~2026-12-06 18:37 | Idea / reference note | `references/2026-12-06-jurisdiction-venue-pages/coinbase_licenses.txt` | mentions 1 line(s): L22; e.g. “Skip to content Skip to site index Crypto Individuals Trade 󰨂 Crypto Buy and sell cryptocurrencies 󰨈 Predictio” |
| ~2026-12-06 18:37 | Idea / reference note | `references/2026-12-06-jurisdiction-venue-pages/kraken.txt` | mentions 1 line(s): L126; e.g. “window.__INITIAL_PROPS__={"updatedAt":1775728613000,"config":{"header":{"_id":"config.header-support","_system” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 8 line(s): L200, L223, L224, L230, L231, L234 (+2 more); e.g. “- [Dan1ro0, Kalman on Polymarket 5-minute Bitcoin](https://x.com/Dan1ro0/status/2124620166893891891) · Nov 22” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L336, L815, L980, L986, L1071; e.g. “- **Synopsis:** Of the 13 articles and X posts the Owner linked, no "bot made thousands" claim held up as a verified” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L631, L665; e.g. “/ M-0081 / Prediction markets (crypto forward) / forward paper / forward paper only: needs live or forward dat” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 2 line(s): L149, L183; e.g. “/ M-0081 / Prediction markets (crypto forward) / forward paper / forward paper only: needs live or forward dat” |

Trail size: 90 items. FINDINGS.md conclusion IDs mentioning this method: C-06.

By type: Amendment / addendum ×4; Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×3; FINDINGS.md section ×1; Idea / reference note ×37; Overseer review / clearance ×11; PREREG / plan ×5; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; README ×1; Research note ×14; Results ×1; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Strategy note ×1; Study file ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
