# M-0091 Token unlocks

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **descriptive only**

## CFO's note

This idea would filter or time entries around token unlocks, when previously locked coins become free to sell. The idea is that a large unlock might pressure the price, or that the market might move ahead of it. It hasn't been given a finished test, and the related plan amendment is marked blocked as unknown. There is not enough data yet to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | token-unlock-filter |
| What it is | Filter or time entries around token unlocks. |
| Where the idea came from | Unlock-calendar claims. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | backtests/preregs/2026-12-04-token-unlock-filter-prereg.md (REJECT-BLOCKED-UNKNOWN amendment) |
| Run dates | no finished results.md found for a dedicated unlock backtest |
| PREREG file(s) | backtests/preregs/2026-12-04-token-unlock-filter-prereg.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. The prereg amendment is labelled REJECT-BLOCKED-UNKNOWN in the filename.
- **Results files listed:** raw/research/2026-12-03-timing-token-unlocks.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-timing-token-unlocks.md (research note; first 40 lines)</summary>

# Timing idea 6: Token unlock events (pre-unlock drift, unlock-day reaction, recipient type and size)

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, batch 1, idea 6 of 6
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Evidence strength (overall):** MODERATE that many tokens drift lower in the weeks *before* a large unlock (three different data providers point the same way, but only one controls for peers and finds the effect concentrated in newly listed tokens); WEAK for a tradable edge (the unlock-day reaction is small or inverted in the sources, and the calendar is public). Providers sell unlock data/market-making, so there is commercial interest.
- Denver is UTC-7 now; convert any unlock timestamp from the calendar you use (tracker time zone not verified here).

## 1. Plain-English summary

Token unlocks release previously locked tokens (team, investors, ecosystem, community) on a published vesting schedule. Three sources I read agree on the timing shape: prices tend to fall in the month before the unlock rather than on the unlock day, and the pattern usually stabilizes within about two weeks afterwards. They disagree on how much is real: Keyrock (a market maker) says 90% of 16,000+ unlock events were negative after normalizing against ETH, with team unlocks worst — but those 16,000 are vesting tranches (~400 per token across 40 tokens), not 16,000 independent events, and the 30-day windows overlap; Tokenomist's glossary figures (established tokens −2.57%, not significant, vs newly listed −16.02% against matched peers) come from a Part 1 study whose body is paywalled, so the peer-set construction was not read; and The Tie (Aug 2026) says that against trading volume, the median unlock is only 0.20% of a day's volume, so most unlocks are immaterial and size relative to liquidity is the variable that matters. Everything is correlational, and the date is public, so the realistic use is risk management (avoid being long a thin-float token into a large cliff), not a clean short signal. There are counterexamples where price rose through a 20%+ supply increase because shorts were crowded (TRUMP).

## 2. Sources (with publication dates)

| # | Source | Date | Type |
|---|---|---|---|
| U1 | Keyrock, "From Locked to Liquidity: What 16,000+ Token Unlocks Teach Us". https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/ (saved: `sources/2026-12-03-backup-keyrock-locked-to-liquidity.txt`) | Published 2024-12-05T12:45:06Z (05:45 Denver MST) per page schema | Market-maker research report (commercial interest: the report itself describes market makers like Keyrock managing token distributions). Method is in the article body; there is no separate methodology appendix. |
| U2 | Tokenomist, glossary entry "Unlock Price Impact" summarizing its unlock study. https://tokenomist.ai/learn/glossary-term/unlock-price-impact (saved: `sources/2026-12-03-backup-tokenomist-unlock-price-impact-glossary.md`) | Date not on the page | Data-vendor educational page. Glossary figures confirmed only as a summary. |
| U2a | Tokenomist, "Tokenomics Insight: When Token Unlocks Actually Move Price" (Part 1; insights.unlocks.app title: "Do Token Unlocks Crash Prices? What 236 Events Show"), Chawapat Peechapat. https://tokenomist.ai/research/do-token-unlocks-crash-prices | Published 2026-06-29 (named as Part 1, June 29, 2026 in Part 2's Sources) | Underlying study for the glossary figures. **Body is paywalled** (insights.unlocks.app subscriber-only; tokenomist.ai page and a 2026-11-26 Wayback copy also lack the body). Peer-set construction for the −2.57% / −16.02% figures: not found. |
| U2b | Tokenomist, "What the Market Does Around a Token Unlock" (Part 2), Chawapat Peechapat. https://tokenomist.ai/research/what-the-market-does-around-a-token-unlock (saved: `sources/2026-12-03-backup-tokenomist-study-what-the-market-does-around-a-token-unlock.md`) | 2026-11-17 | Public. Different design from Part 1: 846 unlocks (2022 to 3 Oct 2026; market data through 2 Nov 2026) compared with each coin's own ordinary days, not with other coins. Independently recaps Part 1's 236 dates. |
| U3 | The Tie (Hari Iyer), "Most Token Unlocks Don't Move the Market". https://www.thetie.io/insights/venture-cliffs-token-unlocks-2026 | 2026-08-25 | Data-vendor analysis; schedules from a 2026-05-07 data snapshot per its methodology note |

(Token Unlocks / CryptoRank / CoinGecko calendars are named in U1 as tools but I did not retrieve their own studies in this pass: not measured.)

## 3. Evidence, classed

### (a) Measured results

- **U1 (Keyrock):** "16,000+ unlock events across 40 tokens." Those 16,000 are **composite vesting tranches, not 16,000 independent events**: Keyrock splits each vesting period into individual unlock events (a cliff is one event; each linear tranche is one event; example given: 12 events from one team allocation). "We began by breaking down vesting periods over 16,000 composite events." 16,000 / 40 tokens ≈ 400 tranches per token (arithmetic mine). Each event uses a 30-day pre and 30-day post price window, so adjacent monthly linear unlocks have **overlapping windows**. Keyrock itself: "The unlocks preceding the next linear one can affect our analysis. While this method isn't perfect..." Effective independent n is not reported. The 90% "negative price pressure" figure therefore counts overlapping windows and cannot be treated as a 16,000-observation power statement. Investor unlocks are the one bucket with a stated count: "**data from 106 events** showing a consistent trend: slow, minimal price declines." Price series normalized against ETH. Other headline findings in its own words: "90% of unlocks create negative price pressure, regardless of size or type"; "token price impacts often start 30 days before the unlock event"; bigger unlocks lead to sharper price drops (2.4x) and higher volatility; team unlocks "trigger the worst crashes (-25%)"; ecosystem development unlocks are among the few positive (+1.18% on average). For larger unlocks: "In the 30 days prior, we typically see consistent price drawdowns, with the decline accelerating in the final week. After the unlock, prices tend to stabilise within roughly 14 days." Volume by category "frequently peaks 28 or 14 days prior." Huge unlocks (>10% of supply) "perform as well or even better than" large (5%-10%) ones. First-day volatility is large but "largely subsides within 14 days." Beyond 7 days the correlation of size with impact weakens; frequency matters. The report does not give confidence intervals or a base-rate comparison against non-unlock periods (not measured in the text I read). It notes that over $600 million of tokens unlock every week.
- **U2 (Tokenomist glossary figures, confirmed only as a glossary summary):** pre-event drift across 164 unlocks: one-month pre-event median -14.7% (p < 0.001, n=164), two-week median -9.1%; labelled descriptive and uncontrolled ("correlational rather than causal"). Raw one-month median across 236 tracked events: -16.26% relative to Bitcoin; 72.5% of 236 closed lower a month later. Versus matched non-unlocking peers: established tokens median -2.57% (p=0.42, not significant); newly listed tokens median -16.02%; overall matched-peer median -4.85%; one control returned -1.07% with p=0.47. "Unlock size relative to a thin float drives the drop, not whether the tokens go to insiders or to the community." The glossary says the study spans a single market cycle and cannot settle whether a tradeable edge survives once borrowing cost, timing and sizing are accounted for. The underlying study is **Part 1**, published 2026-06-29; **its body is paywalled**, so the peer-set construction for −2.57% / −16.02% was not found, and why n=164 is smaller than 236 was not found.
- **U2b (Tokenomist Part 2, public, different design — do not mix with U2's peer-matched results):** 846 unlocks on 239 coins, January 2022 to 3 October 2026 (market data through 2 November 2026), each compared with **the same coin on ordinary dates** at least 45 days from any unlock, not with other coins. Sample filter: unlock at least 1% of market cap, coin worth at least $10 million, no other unlock of that size within 30 days either side. Part 2 independently confirms that Part 1 "read 236 of those dates against price... the price effect sat in young tokens with a thin float... most of the move came before the date." Part 2's own figures (not substitutes for the glossary medians): for unlocks of 10%+ of market cap, funding was negative on 44% of unlock days vs 24% on ordinary days (41% on the day before); 7-day volatility about 7 pp above the coin's own level in the week before (8 pp on the day), a 2024–2026 result not seen for 3–10% unlocks or in 2022–23; MACD turning down on 34% of coins in the week after vs 27% ordinary; 46% of unlocks have no Binance perpetual.
- **U2 case examples:** SAND, with BTC influence removed, fell about 9% in the five days before one unlock and about 14% in the ten days after; ApeCoin's monthly cliffs saw a size-weighted gain of about 16% in the 15 days before the cliff (max +97%, max -23%); TRUMP rose through a supply increase of more than 20% after deeply negative funding set up a short squeeze.
- **U3 (The Tie):** At least $21 billion unlocked across 101 tokens in 2026 through August 19; investor allocations were $780 million (<4%); Bitcoin mining 35%, Ripple escrow 24%, WhiteBIT treasury token 10%, Solana 7% = 77% of the total. Across 12,350 priced unlock events the median was worth 0.20% of the coin's average daily volume; 95.6% were below a single day's volume; 544 events exceeded a full day's volume (median $189, thin names); WhiteBIT's $2.19 billion unlock was about 28x daily volume (largest single event); Ondo's two January unlocks were four and six times daily volume. Proposed screen: unlock notional above 25% of a day's volume and $30 million average daily volume floor, which returned 27 events on the 2026 set. The article states that "share of volume measures scale, not realized price impact" (no price-return test in this piece).

### (b) Claims and anecdotes

- U1's explanations (hedging by sophisticated recipients 1-2 weeks or a month ahead; retail pre-anticipation in the last week; market makers placing maker asks; ApeCoin team-unlock dumping with price -77% over seven months while ETH fell 9%). These are narrative interpretations from a firm that sells market-making; the Optimism governance-fund recovery story is a case study.
- U1's practical advice: review unlock calendars (CryptoRank, Tokonomist [sic], CoinGecko) before entering long-term trades.
- Social posts of the form "short before every unlock" (not retrieved).


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0091.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0091.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L268; e.g. “/ Tokenomist (Token Unlocks) / DefiLlama unlocks / vesting schedules / https://tokenomist.ai/, https://defilla” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L376; e.g. “/ Token Unlocks / DefiLlama unlocks / vesting schedules / tokenomist.ai, defillama.com/unlocks (excerpt) / not” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/token-unlock-filter-prereg-amendment-20261203-2348-REJECT-BLOCKED-UNKNOWN.md` | mentions 3 line(s): L2, L3, L4; e.g. “id: token-unlock-filter-amendment-20261203-2348-REJECT-BLOCKED-UNKNOWN” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-01-source-checks.md` | mentions 1 line(s): L41; e.g. “- The glossary's "study" = Part 1, "Tokenomics Insight: When Token Unlocks Actually Move Price", 2026-06-29. B” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 2 line(s): L23, L43; e.g. “/ 6 / Token unlocks / SHRINK. Avoid/size-down filter on longs. Shorting: REJECT. / Short signal REJECT. Veto f” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L36; e.g. “- **Uncovered red flags:** this batch does not test thin liquidity as a rule, token unlocks, clockwork wash-bo” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L376; e.g. “/ Token Unlocks / DefiLlama unlocks / vesting schedules / tokenomist.ai, defillama.com/unlocks (excerpt) / not” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-token-unlocks.md` | listed in the catalog (results_path); mentions 7 line(s): L12, L18, L20, L22, L24, L49 (+1 more); e.g. “Token unlocks release previously locked tokens (team, investors, ecosystem, community) on a published vesting ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-backtest-specs.md` | mentions 1 line(s): L74; e.g. “- Token unlocks (unlock calendar vs the decision time).” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-funding-source-tracing.md` | mentions 1 line(s): L63; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md` | mentions 1 line(s): L52; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md` | mentions 1 line(s): L60; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-mixer-bridge-hops.md` | mentions 1 line(s): L46; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-rug-deployer-graveyard.md` | mentions 1 line(s): L57; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 1 line(s): L53; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-tools-comparison.md` | mentions 1 line(s): L52; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-keyrock-locked-to-liquidity-NOTE.md` | mentions 1 line(s): L3; e.g. “- **Title:** From Locked to Liquidity: What 16,000+ Token Unlocks Teach Us. **Author:** Keyrock (market maker)” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-keyrock-locked-to-liquidity.txt` | mentions 8 line(s): L2, L11, L22, L34, L36, L176 (+2 more); e.g. “From Locked to Liquidity: What 16,000+ Token Unlocks Teach Us” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-NOTE.md` | mentions 1 line(s): L4; e.g. “- **The underlying study is Part 1 of a series:** "Tokenomics Insight: When Token Unlocks Actually Move Price"” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-study-part1-do-token-unlocks-crash-prices.md` | mentions 3 line(s): L3, L7, L137; e.g. “Token Unlocks” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-study-what-the-market-does-around-a-token-unlock.md` | mentions 2 line(s): L203, L330; e.g. “- [Tokenomist: When Token Unlocks Actually Move Price (Part 1, June 29, 2026)](https://tokenomist.ai/research/” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md` | mentions 1 line(s): L22; e.g. “/ 6 / Token unlocks / Pre-unlock weakness: moderate for new/thin tokens only (Tokenomist matched peers: -16.02” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L19; e.g. “/ 6 / Token unlocks / SHRINK / Effect is concentrated in new/thin-float tokens and uncontrolled elsewhere. All” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L75; e.g. “/ Rug/pump red flags / Covered in part: dev/linked funding (1, 3), concentrated supply (4), wash trading as a ” |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L99` | veto spec (e) token-unlock filter F-LARGE/F-YOUNG/F-UNKNOWN m=3 (sha 00f81874f22d) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L112` | DATED AMENDMENT (e): Amendment to (e) token-unlock filter: stays REJECT / DATA-BLOCKED, unknown = no trade, calendar terms check (candidate not approved) (sha bbdc29bc0589) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L19; e.g. “/ token-unlock-filter / large scheduled unlock within 30 days; young token / forward 365 days after a calendar” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-token-unlock-filter-prereg.md` | listed in the catalog (prereg_path); mentions 3 line(s): L2, L3, L38; e.g. “id: token-unlock-filter” |
| 2026-12-04 | Research note | `raw/research/2026-12-04-patternplus-coverage-e.md` | mentions 2 line(s): L14, L60; e.g. “Source: `backtests/preregs/2026-12-04-token-unlock-filter-prereg.md` (sha256 `00f81874f22db9719bbe288c3b2c2ace” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 1 line(s): L27; e.g. “/ (e) token-unlock-filter / 2026-12-04-token-unlock-filter-prereg.md / 00f81874f22db9719bbe288c3b2c2ace858969c” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 1 line(s): L15; e.g. “/ (e) token-unlock-filter / 00f81874f22db9719bbe288c3b2c2ace / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-unlock-calendar-terms-check.md` | mentions 1 line(s): L19; e.g. “- **Free, keyless, daily files.** https://pattern.plus/developers: "Token unlocks and how each one is known, a” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L268; e.g. “/ Tokenomist (Token Unlocks) / DefiLlama unlocks / vesting schedules / https://tokenomist.ai/, https://defilla” |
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
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L70; e.g. “### Token unlocks” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1213; e.g. “/ Timing / Token unlocks / not enough data / — / raw/research/2026-12-03-timing-token-unlocks.md /” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L640; e.g. “/ M-0091 / Token unlocks / descriptive only / descriptive-only entry: no locked rule set or code that opens po” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L158; e.g. “/ M-0091 / Token unlocks / descriptive only / descriptive-only entry: no locked rule set or code that opens po” |

Trail size: 49 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×6; PREREG / plan ×2; PREREG-LOG row ×1; PREREG-LOG: amendment ×1; Research note ×19; Results ×1; Study file ×14.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
