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

- K3's commentary: "A blockchain does not get 20 times more useful in five hours. What changed on Wednesday was access, and the market paid for access alone."
- K4: Tiger Research analyst Jay Jo "has said Korean traders often mistake these listing spikes for good news, then lose money when prices fall" (relayed secondhand).
- K6: "wealth effect," "kimchi premium is not exaggerated"; also suggests project-side tactics ("not enabling deposits and withdrawals") that amount to supply manipulation. Treat as a flag, not evidence.
- K7 snippets: "+1600% in 24 hours / RSI 99" for Ritual (BigGo) vs. "more than 20 times" in K3: the same event described with different figures (24h high vs morning-to-evening); don't use either as an executable return.
- Social media "Upbit listing alpha" threads (not retrieved; Datamaxi Medium post returned an error).

### (c) Simulated / backtest / screenshot profits

- None with methodology found. K5 is a model-screening study, not a trading backtest with costs. The "+1600%" and "20x" figures are peak price moves after the fact, not realizable fills.

## 4. How to test with our data

We cannot trade KRW markets from our stack, so the testable question is "what does the price do on *our* venues (Coinbase/Kraken/Binance if available) around the Upbit notice and open?"

**Test 5A: Event study of announcements (needs a listing calendar).**
- Build the list from Upbit's notice page (public): notice timestamp (KST) and trading-start timestamp for each new KRW listing since Jan 2025. Cross-check with K1's counts (58 KRW markets through the first week of August 2026) as a completeness check.
- For tokens that trade on Coinbase/Kraken spot or Binance (via Coinbase/Kraken candles only where listed), compute returns for [-60m, 0], [0, +5m], [0, +60m], [0, +24h], [+24h, +7d] relative to the notice, vs a matched control (same hour-of-day, same token's prior 7 days, BTC beta adjusted).
- Report separately for "fresh" listings (first KRW pair, no prior Upbit market) and "added KRW pair" (K1: median pump 19%).
- Pass criterion: a mean/median return after the earliest bar we could actually have traded (notice + our latency, e.g. +1 minute) that survives fees and slippage. Expect the answer to hinge on that first-minute fill.

**Test 5B: Decay replication.** Split by date at 2026-06-15 and recompute median first-day return; compare with K1's 42% vs 10% using our own listing list (confirms K1 or exposes data-selection differences).

**Test 5C: Listing-mechanics feature.** Flag listings with the K4 style opening protections (buy-order delay, limit-only window) and test whether the first-hour spike is smaller.

**Test 5D: Unwind side.** For tokens that spiked >40% on day 1, measure day-1 high to day-7 close (K1: median -45%); test a rule that only fades the move, which our spot-only stack cannot short on KRW venues but might on perps if listed (check funding/borrow costs first).

## 5. Risks and ways it breaks

- **Hype / pump-and-dump signs (plain):** (1) The effect is driven by an announcement that outsiders can front-run; the late buyer is the exit liquidity. (2) K1 reports early holders always distributed into the print, with the day-7 close a median 45% below the day-1 high for pumps over 40%. (3) K6 openly describes project tactics (limited deposits/withdrawals) to "pull up" price, and the Memecoin example sits 99% below its 2024 peak. (4) Sources like BigGo/K7 headline "RSI 99, +1600%" - attention bait. Treat any "Upbit listing alpha" thread as marketing until a replicable test proves otherwise.
- **Decay is documented, but from one desk:** K1 (returns) and K2 (volume share) both argue the premium is being used up as listings accelerate (K1: Upbit "is no longer selective"; K2: "the premium is built on scarcity"). They are not independent confirmations. Publication of the effect and its overuse both cut it. The post-break return sample is n=14.
- **Access and latency:** KRW deposits require Korean accounts; the move happens within minutes (K3: 40 minutes to double; K4: Upbit now blocks buys for about five minutes at open for new listings). Our candle-based stack would see it late.
- **Fees/slippage:** thin books on small caps; offshore spreads were not measured here.
- **Selection bias:** most narratives remember the winners (ELSA, EDGE, SLX, RITUAL). K1's median figures are the better anchor; K6 is a survivor-flavoured self-tally.
- **Data we lack / not measured:** exact Upbit notice-to-open lag distribution; whether the pre-notice leakage K8 reports in 2019 still exists in 2026; Bithumb-specific stats (no dataset read); the K1 sample size for fresh listings before June 15; K5's out-of-sample hit rates; any measure of pre-announcement leakage (price run-up before notice).

## 6. Per-token safety package (required; entry remains REJECT)

Overseer 3 requires this checklist before any named token from a Korean listing idea could even be discussed as a research event, let alone an entry. **The idea stays REJECT for entry use** until every item is answered, and unknown on any safety check = stay rejected. This package does not create a trade.

For each token (notice date, Upbit/Bithumb pair, and any offshore ticker):

1. **Holder concentration:** top-10 and top-50 wallet share; team/insider/exchange wallets if labeled. Unknown = reject.
2. **Order-book depth:** bid/ask depth at 1% and 2% on any venue the Owner can actually use (Binance.US first; otherwise state "not listed"). A single snapshot is not enough for a live check.
3. **Upcoming unlocks:** next 30 days, size vs float and vs average daily volume (see idea 6). Unknown schedule = no long entry.
4. **Dev-wallet funding trace:** where the deployer and treasury wallets were funded; mixer/bridge hops; prior rug or abandoned-ticker history.
5. **Venue availability:** is the token listed and in TRADING status on Binance.US (or another approved venue)? If not, the Owner cannot trade it by hand on his stack.

### Binance.US listing status for tokens named in this file

Checked 2026-12-03 21:52 MST (America/Denver) via `GET https://api.binance.us/api/v3/exchangeInfo` (TRADING pairs) and a one-shot `bookTicker` for spreads. Fee model (from https://www.binance.us/fees, same day): Advanced Spot is 0% maker / 0.02% taker on all pairs other than the Tier 0 pair (currently BNB/USD, 0% / 0.01%); the 0.02% taker rate falls to 0.01% at $500 million of 30-day volume. The Owner's personal VIP tier was not looked up. Buy/Sell/Convert uses a built-in spread and is out of scope. Spreads below are a single snapshot, not averages; SAND in particular was a very wide book at that moment.

| Token | Binance.US TRADING pairs | Snapshot spread (bps) | Notes |
|---|---|---|---|
| HYPE | HYPEUSD, HYPEUSDT | HYPEUSD 7.95; HYPEUSDT 14.29 | Listed. Still not a listing-chase trade. |
| ELSA, EDGE, SLX, RITUAL, MEME, HOME, HYPER, XCN, CHIP, RE, CAP, QUID, GRVT, KMNO, BSB, MORPHO, OPG | none | n/a | Not listed on Binance.US. Cannot be traded there. |

A longer snapshot file is in `batch-01-timing-data/binanceus_spreads_snapshot.csv`.
