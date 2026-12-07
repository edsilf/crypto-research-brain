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

### (c) Simulated / backtest / screenshot profits

- None found with methodology. No backtest with fees, borrow costs or funding was read; U2 itself says whether an edge survives costs is unsettled.

## 4. How to test with our data

**Test 6A: Event study from a calendar (needs data we do not currently have).**
- Source of events: an unlock calendar (Tokenomist/Token Unlocks/CryptoRank export or API; check licensing) with date, % of supply, % of float, recipient type, cliff vs linear, USD value, and average daily volume.
- Price data: Coinbase/Kraken daily and hourly candles for tokens listed on them; benchmark BTC/ETH-adjusted returns and a matched control group (same age bucket and liquidity, no unlock within 60 days), as in U2.
- Windows: [-30,-14], [-14,-7], [-7,-1], [0,+1], [+1,+14] days around the unlock timestamp. Report mean and median abnormal returns with bootstrap CIs.
- Split by: unlock size relative to float and to average daily volume (the U3 metric), token age (<12 months vs older), recipient type, cliff vs linear.
- Pass criterion: a pre-unlock abnormal return that is significantly negative in some bucket *after* peer/BTC adjustment and survives a time split (e.g., fit 2024, test 2025-2026) and cost assumptions.

**Test 6B: Perp funding and positioning.** For events with perps, test the TRUMP-style inversion: when funding is deeply negative before a large unlock, do squeezes happen more often? Needs funding history (Binance/Bybit/OKX public APIs) and ties to idea 2.

**Test 6C: Screen-then-watch.** Use the U3 screen (>25% of daily volume, $30M ADV floor) on the *forward* calendar to list upcoming events, then paper-record price paths without trading; evaluate after 4-6 events.

## 5. Risks and ways it breaks

- **Priced in / crowded:** the unlock calendar is public; U2 itself says "any edge decays" as more traders act on it, and that the main drift occurs before the date.
- **Confounding with the market:** U2's raw median (-16.26% vs BTC, 72.5% lower) collapses to -2.57% for established tokens after matching; U1's "90% negative" is ETH-normalized but has no non-unlock baseline, so altcoin drift may explain part of it (my inference).
- **Selection and dependence:** U1 covers 40 tokens. Its 16,000 "composite events" are vesting tranches (~400 per token) with overlapping 30-day windows, not 16,000 independent observations; only the investor bucket has a stated count (106). Do not treat 16,000 as a power or sample-size figure. U2's glossary figures are n=164 / 236 from a paywalled Part 1; Part 2 is 846 unlocks under a different design (own-coin baseline). U3's 12,350 events are volume-scaled, not return-tested. Source sample definitions differ, so numbers are not comparable across them.
- **Single-cycle sample** (U2); a different regime (bull market, ETF flows) may flip the sign, as with ApeCoin pre-cliff gains.
- **Costs:** shorting small-cap tokens needs perps/borrow with funding and thin books; U2 and U3 flag low-liquidity names as the ones where size matters, which are also the costliest to trade.
- **Event data quality:** schedules change (U3 notes about a third was forward-dated after its snapshot); "unlock" definitions include mining issuance and treasury releases that are not discretionary sell events.
- **Hype signs:** "unlock = guaranteed dump" threads and "90% negative" as a standalone headline. U3's evidence (95.6% of events below a day's volume) and U2's matched-peer null are the counterweights.
- **Not measured:** The Tie's price-return tests; anything from Token Unlocks' own studies; intraday timing on the unlock day; effect on ETH/BTC-quoted majors beyond the sources' samples.


## 6. Binance.US availability for tokens named here

Checked 2026-12-03 21:52 MST via api.binance.us exchangeInfo and bookTicker. Fee model: Advanced Spot 0% maker / 0.02% taker on non-Tier-0 pairs (see the batch index and `batch-01-timing-data/binanceus_spreads_snapshot.csv`). Shorting remains out of scope on Binance.US spot.

| Token | Binance.US TRADING pairs | Snapshot spread (bps) |
|---|---|---|
| SAND | SANDUSDT, SANDUSD | SANDUSDT 2397.82; SANDUSD 3517.33 (extremely wide in this snapshot; do not treat as a typical spread) |
| APE | APEUSDT | 518.73 (wide in this snapshot) |
| TRUMP | TRUMPUSDT, TRUMPUSD | 85.84 / 86.05 |
| HYPE | HYPEUSD, HYPEUSDT | 7.95 / 14.29 |

The Tie screen (>25% of daily volume, $30M ADV floor) has **no return test** in the article I read (U3 says share of volume "measures scale, not realized price impact").


## Revisions (2026-12-03, after Backup Researcher source checks)

Verified against the saved Keyrock and Tokenomist texts (`sources/2026-12-03-backup-keyrock-locked-to-liquidity.txt`, glossary and Part 2 files). Backup Researcher files were not edited.

- **Keyrock:** published 2024-12-05T12:45:06Z. Investor unlocks use **106 events**. The 16,000 "composite events" are vesting tranches (cliff + each linear tranche; ~400 per token across 40 tokens), with overlapping 30-day windows; Keyrock says "this method isn't perfect." Effective independent n is not reported. Fixed any wording that treated 16,000 as a count of independent events or as a power statement.
- **Tokenomist:** Part 1 (2026-06-29) is the source of the glossary figures and is **paywalled**; peer-set construction remains not found. Part 2 (2026-11-17) is public, 846 unlocks, and uses a different design (own-coin ordinary days, not matched peers). Glossary figures remain attributed only to the glossary summary.
