# M-0090 Upbit / Bithumb listings

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This idea trades the first-day pop after a coin is listed on the Korean exchanges Upbit or Bithumb. The idea is that a new listing there can bring a burst of demand. The first-day pop decayed after mid-June 2026, and overseers rejected it as not something a person could reasonably execute by hand (Korean-won rails and very fast timing). This hasn't held up as a usable edge so far.

| Field | Detail |
|---|---|
| Also known as | Korean listings; first-day pop |
| What it is | Trade the first-day pop after Upbit or Bithumb listings. |
| Where the idea came from | Korean-exchange listing pop. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | not in files as a cleared executable test |
| Run dates | Dec 3 research |
| PREREG file(s) | raw/research/2026-12-03-timing-korean-listings.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency). Ledger: doesn't.
- **Results files listed:** raw/research/2026-12-03-timing-korean-listings.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-timing-korean-listings.md (research note; first 40 lines)</summary>

# Timing idea 5: Korean exchange listing effects (Upbit / Bithumb KRW listings: pump timing and decay)

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, batch 1, idea 5 of 6
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Evidence strength (overall):** MODERATE that fresh Upbit KRW listings historically produced a large first-day jump; MODERATE (one research desk, n=14 fresh listings after the June 15 break; pre-break n not stated) that the effect decayed sharply in mid-2026. I previously called the decay "STRONG-ISH" and treated K2 as a second independent source; K2 is volume-share analysis from the same shop (Four Pillars / Rejamong), not an independent return study. WEAK on anything tradable by us. Overseer verdict on entry use: **REJECT**. Allowed only as a "do not chase" flag, and only after the per-token safety package in section 6. **Hype flag: high** (see section 5).
- Seoul is UTC+9 (no DST); Denver is UTC-7 in winter, so Seoul is 16 hours ahead of Denver (e.g., Seoul 13:00 = 21:00 the previous evening in Denver).

## 1. Plain-English summary

When Upbit (or Bithumb) announces it will open a Korean-won trading market for a token, the price often jumps within minutes to hours, because Korean retail gets direct won access and global bots/traders front-run the notice. The latest example is Wednesday Dec 2, 2026: BeInCrypto reports Ritual (RITUAL) went from about two cents to 42 cents by early evening in Seoul after an Upbit notice, and Memecoin (MEME) doubled within about 40 minutes of a second notice. But the best dataset I found (Four Pillars, Aug 2026) says the effect has been dying since mid-June 2026: median first-day gain for fresh listings was 42% through June 14 but only 10% for the 14 fresh listings after June 15, and 8 of those 14 closed the day below the open. Among the winners, the day-7 close sat well below the day-1 high (median 45% below), so even the successful pumps give most gains back. Upbit also changed the opening mechanics on the Hyperliquid listing (Nov 10) with a short buy-order block and limit-orders-only for two hours, which dampens the first-minutes spike. In short: a real but decaying, very short-lived event effect that is very hard to capture for a trader without sub-minute access and KRW rails.

## 2. Sources (with publication dates)

| # | Source | Date | Type |
|---|---|---|---|
| K1 | Four Pillars (FP Research), "The Dying Upbit Listing Pump" (author "Ponyo"). https://research.4pillars.io/en/data/content/the-dying-upbit-listing-pump | 2026-08-12 (Overseers 1 and 3 confirmed the page date; I did not re-open the page in this revision) | Research desk (crypto-native; discloses author may hold tokens) |
| K2 | Foresight News (translated, via Futu News), "Upbit Accelerates Token Listings: Total Trading Volume Halved, New Tokens Account for Nearly 30% of Share" (analysis by r2Jamong / Rejamong using Surf AI). https://news.futunn.com/en/post/78200100/upbit-accelerates-token-listings-total-trading-volume-halved-new-tokens | Aug 25, 2026 (page context). The same text also appears as an FP Research article dated 2026-08-21, "Upbit in 2026" (author Rejamong, joint with SurfAI), so K1 and K2 are one research desk, not two independent sources. | Same desk as K1; K2 measures listing *volume share*, not first-day returns. |
| K3 | BeInCrypto, "2 Altcoins Upbit Just Listed, and What Happened Within Hours". https://beincrypto.com/2-altcoins-skyrocketed-after-upbit-listing/ | Updated 2026-12-02 11:12 UTC | News (descriptive) |
| K4 | 24/7 Wall St. (Sam Daodu), "Hyperliquid Listed on Upbit and Bithumb. Why Is HYPE Still Down 14% in a Week?" https://247wallst.com/investing/cryptocurrency/2026/11/10/hyperliquid-listed-on-upbit-and-bithumb-why-is-hype-still-down-14-in-a-week/ | 2026-11-10 | News with price/mechanics detail |
| K5 | Park, Lee & Kim (Yonsei), "A Machine Learning-Based Analysis of Short-Term Surges and Listing Premiums for Newly Listed Altcoins on Korean Exchanges Using Offshore Prices and Social Signals", J. Korea Society of Computer and Information 31(2):87-96. https://journal.kci.go.kr/jksci/archive/articleView?artiId=ART003305943 | Published 2026-02-27 | Peer-reviewed (Korean KCI journal); only the abstract was read |
| K6 | Cryptotodamoon, "Comparison of Wealth Effects Between Upbit and Binance" (Binance Square post). https://www.binance.com/en/square/post/15457853481714 | 2024-10-27 | Individual's opinion/data post |
| K8 | Lennart Ante, "Market Reaction to Exchange Listings of Cryptocurrencies" (Blockchain Research Lab working paper, dated 8 Sept 2019). https://www.blockchainresearchlab.org/wp-content/uploads/2019/10/Exploring-Market-Reactions-to-Exchange-Listings-of-Cryptocurrencies-BRL-working-paper3.pdf | 2019-09-08 | Working paper (old sample; pre-2020 market structure) |
| K7 | Search-result snippets only (pages not read): BigGo Finance, "Ritual Token Jumps Over 1600% After Upbit and Bithumb Listing Announcements, RSI Hits 99" (https://finance.biggo.com/news/fdf9aa7f-f10b-494b-807e-0837745e6058); CryptoBriefing "Upbit lists MEME token, causing 165% price surge" (https://cryptobriefing.com/upbit-lists-meme-token-165-percent-surge/; date not captured, an older MEME listing); Datamaxi "The Rise of Korean Exchange Listing Alpha" (Medium, 500 error when fetched, not read). | various | Snippets only |

## 3. Evidence, classed

### (a) Measured results

- **K1 (best data, method details limited):** Upbit opened 58 KRW markets in a window the source headlines as "the first seven months of 2026," but the counts given are 42 in H1 + 10 in July + 6 in the first week of August = 58, so the 58 includes a week of August (source wording copied through in my first draft). Through June 14, the median fresh listing rose 42% on its first day on median turnover of 142 billion won, and ten printed triple-digit gains (ELSA +144% in January, EDGE +230% in March, SLX +198% on June 1; SLX was the last). The 14 fresh listings from June 15 on carry a median first-day gain of 10% on median turnover of 54 billion won; the best (HOME) was +90%; 8 of 14 closed their first day below the open. Pairs that only added a KRW market after trading on the BTC market pumped a median 19% all year ("surprise is the product"). Restricting to fresh listings only, the median still fell from 42% to 10%. Among listings that pumped more than 40%, the day-7 close sat 20-65% below the day-1 high, median 45%, in both regimes (so the distribution into the pump predates the decay). Upbit average daily volume fell from $1.9 billion (Feb) to $590 million (July) and $460 million (so far in Aug), about -70% YTD and -85% year over year. Sample is Upbit fresh listings in 2026 (n of fresh listings before June 15 is not stated in the text I read: not measured).
- **K2:** Upbit KRW-pair monthly volume fell from 72.7 trillion won (Jan) to 27.1 trillion (July), -63%; 61 tokens had launched KRW pairs as of August; share of new listings in total volume rose from 5% (Jan) to 27.6% (Aug); new listings average 1.2% of total market volume within the first 30 days (standouts CHIP 4.8%, RE 4.0%, SLX 3.8%, CAP 4.5% in its first 16 days). The article's framing: listing is becoming a defensive volume tool, not a demand creator.
- **K3 (anecdotal but dated, recent):** On Wednesday Dec 2, 2026, "shortly after lunch in Seoul" Upbit announced Ritual (RITUAL) against the won; it was about two cents that morning and touched 42 cents by early evening in Seoul, entering the top 100 tokens by CoinGecko. A second notice around 7 p.m. local for Memecoin (listed as MEME2): "within about 40 minutes, the price had doubled" (the token is "still about 99% below its 2024 peak"). Prior examples cited: Hyperlane (HYPER) more than doubled in July 2025 after Upbit and Bithumb announced support; Onyxcoin (XCN) gained more than 64% this April.
- **K4:** Hyperliquid (HYPE) went live in won on Upbit and Bithumb on Nov 10, 2026 (Upbit trading from 06:00 UTC). Upbit "blocked buy orders for about five minutes after launch and blocked sell orders more than 10% below the previous close for the same window"; "for the first two hours, it allowed only limit orders." HYPE was $74 at the time, down 13.1% over the week and 24.5% below its all-time high of $98 (Sept 23), i.e. no listing pop for a large, already-global coin (about $17.7 billion by the article's estimate). On Binance it "fell 4.5% right after that listing" per the same article.
- **K5 (abstract only):** a machine-learning study of Upbit new listings combining pre-listing Binance data and social sentiment; an MLP model is best at detecting short-term surges, and a logistic regression augmented with social factors is best at identifying surge-and-"kimchi premium" events; it concludes this combination "provides a robust basis for screening structural inefficiencies." Performance metrics (hit rates, returns) were not in the abstract: not measured by me.
- **K8 (old, academic, all-exchange context):** 327 exchange listings of 180 cryptocurrencies on 22 exchanges; significant average abnormal return of 5.7% on the listing day and 9.2% in the window from three days before to three days after; individual exchanges differ ("up to 25.5% on the day of the listing" for a few; others none or negative, which the author reads as informed trading or manipulation). Bithumb (18 listings in the sample) had a significant +6.9% cumulative abnormal return in the pre-listing window [-3,-2] and Upbit (15 listings) was the only exchange with a significant negative effect in that window (-3%), with 73% of Upbit listings showing negative abnormal returns; the author concludes that "information about listing events likely leak[s]". Sample period predates Upbit's 2026 pattern, so it is context for leakage/informed trading, not a current estimate.
- **K6 (own tally from a post, unaudited):** of 44 tokens listed on Upbit in 2023-2024 (through Oct 2024), 17 were exclusive to Upbit, 6 on both Binance and Upbit, 19 on Binance first; 7 had market caps below $100 million, 14 between $100 and $500 million, 22 above $500 million; the poster claims no listed token "went to zero." Listing counts: 21 in 2023, 23 in 2024 by the post date.

### (b) Claims and anecdotes



</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0090.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: research write-up only, no trade log.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0090.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the Upbit / Bithumb listing idea has a research write-up (`raw/research/2026-12-03-timing-korean-listings.md`) and no trade log.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 2 line(s): L21, L113; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 2 line(s): L20, L192; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 3 line(s): L22, L42, L105; e.g. “/ 5 / Korean listings / REJECT (entry); block on chasing. / REJECT. / REJECT. Allowed only as a "do not chase"” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 2 line(s): L20, L192; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-korean-listings.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L109; e.g. “/ Flag / Korean listings (5) / Unlocks (6) / Status /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L8; e.g. “- **OVERALL VERDICT: SHRINK.** No idea in this batch is accepted as an entry signal. Five ideas survive only a” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 2 line(s): L21, L113; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L20; e.g. “/ 13 / Time-of-day / FOMC-CPI-NFP / funding windows / ETF flow / Korean listings / token unlocks (timing notes” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 12 line(s): L21, L246, L248, L250, L254, L546 (+6 more); e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L45; e.g. “- M-0090 Upbit / Bithumb listings (tested): T1 to T6 not queued: no listing-announcement history in the ten-ye” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L61, L63; e.g. “### Upbit / Bithumb listings” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L47; e.g. “- M-0090 Upbit / Bithumb listings (tested): T1 to T6 not queued: no listing-announcement history in the ten-ye” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1212; e.g. “/ Timing / Upbit / Bithumb listings / doesn't / The first-day pop decayed after mid-June 2026, and the oversee” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L134, L639; e.g. “/ M-0090 / Upbit / Bithumb listings / tested / The first-day pop decayed after mid-June 2026, and the overseer” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L47; e.g. “- M-0090 Upbit / Bithumb listings (tested): T1 to T6 not queued: no listing-announcement history in the ten-ye” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L157; e.g. “/ M-0090 / Upbit / Bithumb listings / tested / tested, but its own harness reports per-trade returns / pooled ” |

Trail size: 29 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×3; Research note ×3; Results ×1; Study file ×18.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
