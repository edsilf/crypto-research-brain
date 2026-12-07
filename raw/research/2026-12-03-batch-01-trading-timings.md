# Batch 01: Common crypto trading timings (index)

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, research batch 1 (6 ideas)
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Method note:** figures are quoted only from sources actually read, each attributed in the idea file; otherwise marked "not measured". Evidence strength scale: strong / moderate / weak / hype / conflicting. Each file separates (a) measured, (b) claims, (c) backtest/screenshot profits, and gives a test design and risks.
- **Times:** NY 16:00 = 21:00 UTC (EST until mid-March 2027) = 14:00 Denver. Seoul is UTC+9. NFP/CPI 08:30 ET = 06:30 Denver MST. Scheduled FOMC statement 14:00 ET = 12:00 Denver.
- **Fee model used in the specs (Binance.US Advanced Spot, page read 2026-12-03):** 0% maker / 0.02% taker on all pairs other than Tier 0 (currently BNB/USD, 0% / 0.01%). Taker falls to 0.01% at $500M of 30-day volume; the Owner's actual tier was not looked up, so specs use 0.02%. Buy/Sell/Convert is out of scope. Listing/spread snapshot: `batch-01-timing-data/`.
- **Pre-registered tests:** `2026-12-03-timing-backtest-specs.md` (hour-of-day/weekday direction, macro event windows including the live Dec 4/9/10 prints, funding extremes as research only).

## Per-overseer verdicts

Overall: Overseer 1 **SHRINK**, Overseer 2 **SHRINK**, Overseer 3 **SHRINK**. No idea is accepted as an entry signal. Permitted uses only tighten existing limits.

| # | Idea | O1 | O2 | O3 | Researcher (revised) |
|---|---|---|---|---|---|
| 1 | Time-of-day / sessions / weekend-Monday / CME gap | SHRINK. Activity calendar only. Directional hour/weekday and quarter-hour: REJECT. CME gap: REJECT. | Activity profile ACCEPT as execution calendar. 21-23 UTC direction REJECT. Weekend→Monday variance SHRINK (research). Quarter-hour REJECT as a signal. CME gap REJECT. | SHRINK. Hour predicts volume/volatility, not direction. Hourly/weekday edge and CME gap: REJECT. | Unchanged in substance: moderate for activity, weak for direction, no edge for the CME gap. |
| 2 | Funding-rate windows | REJECT as a trade (no perps on Binance.US). Research log only. | Schedule ACCEPT as fact. Pre-funding drift REJECT. Extreme-funding long: SHRINK, research-only, no entry rule. | SHRINK. Info-only; never a trigger. | Strong on the schedule (now including the 2026-01-02 revert-to-4h rule). Weak on price patterns. Specs treat Test 3 as research only. |
| 3 | ETF flow timing | SHRINK. Fixing window goes into the activity calendar. Trade-the-flow: REJECT. ETH-ETF: unknown = REJECT. | Fixing window ACCEPT as calendar. Flows as a leading signal REJECT. 4pm-ET drift REJECT. | SHRINK. Window as slippage context; flow as a signal REJECT. | Moderate for the activity window; weak for flows as a leading signal. DWF primary now read (price leads). |
| 4 | FOMC / CPI / NFP | SHRINK. Volatility calendar, restriction only. Directional trades and the 4-hour reversal: REJECT. | No-entry risk rule ACCEPT; shrink the multipliers. 4-hour reversal REJECT. Pre-event signed drift REJECT. | SHRINK. Avoid-window filter only. Directional "trade the candle" or reversal: REJECT. | Revised to moderate for intraday volatility, conflicting at the daily level, weak on direction. |
| 5 | Korean listings | REJECT (entry); block on chasing. | REJECT. | REJECT. Allowed only as a "do not chase" flag. | Entry remains REJECT. Decay grade cut to moderate (one desk, n=14). Safety package added. |
| 6 | Token unlocks | SHRINK. Avoid/size-down filter on longs. Shorting: REJECT. | Short signal REJECT. Veto for new/thin tokens SHRINK (thresholds unvalidated). TRUMP squeeze REJECT. | SHRINK. Pre-entry avoid filter. Unknown schedule = no entry. Shorting out of scope. | Moderate for pre-drift in new/thin tokens; weak as a tradable edge. The Tie screen has no return test. |

## Upcoming calendar (verified 2026-12-03)

| Event | Date and time | Source | Denver (MST) |
|---|---|---|---|
| NFP (Employment Situation, Nov 2026) | Fri 2026-12-04, 08:30 Eastern | https://www.bls.gov/schedule/news_release/empsit.htm | 06:30 |
| FOMC statement (meeting Dec 8-9*) | Wed 2026-12-09, scheduled 2:00 p.m. ET | Dates: federalreserve.gov/monetarypolicy/fomccalendars.htm (no clock time). Scheduled times: federalreserve.gov/json/calendar.json (fetched 2026-12-03). Re-check the release page on Dec 8. December is EST, not EDT. | 12:00 |
| FOMC press conference | Wed 2026-12-09, scheduled 2:30 p.m. ET | Same JSON | 12:30 |
| CPI (Nov 2026) | Thu 2026-12-10, 08:30 Eastern | https://www.bls.gov/schedule/news_release/cpi.htm | 06:30 |

## Idea list (revised takeaways)

| # | Idea | One-line takeaway | Evidence strength | File |
|---|---|---|---|---|
| 1 | Time-of-day, sessions, weekend/Monday, CME gap | Activity clusters at NY-clock hours (10:00 and 15:00-16:00 ET; Schmidt & Kraft, FRL, online 2026-10-13). No confirmed hourly direction edge. CME gap is moot (24/7 since 2026-05-29) and lost a placebo test (TradeWize, 2026-09-26). | moderate (activity); weak (direction); no edge (CME gap) | [2026-12-03-timing-time-of-day-sessions.md](2026-12-03-timing-time-of-day-sessions.md) |
| 2 | Funding-rate windows (8h perps) | Settlement is 00/08/16 UTC, with 1h at caps since 2025-05-02 and a revert to 4h after 16 calm hourly cycles since 2026-01-02. Pre-funding price behavior is not measured. F6 (full PDF): +0.506% 24h after extreme-negative funding (867 of 7,255 events); non-overlapping phases +0.516 / +0.406 / +0.604%; tail difference not robust; no costs modelled. F7 (full PDF): up/down split is look-ahead-contaminated (event day's own BTC daily return, no lag); the +3.62 pp gap and Sharpe 3.11 / 8–10 are not tradable. F6 and F7 are not directly comparable. | strong (schedule); weak-to-moderate (F6 bounce, cost-free); weak (F7 split) | [2026-12-03-timing-funding-rate-windows.md](2026-12-03-timing-funding-rate-windows.md) |
| 3 | Spot BTC/ETH ETF flow timing | ETFs strike at 16:00 ET and activity concentrates there. Flows publish after the close. DWF (2026-10-22) finds flows correlate 0.54 with the prior five days and 0.03 with the next five. The $314.4M figure is the 1 Dec single-day net outflow, not the streak; the 10-session streak (17 Nov–1 Dec) was $4.18B (Bitfinex). Closed CME shorts equal *up to* ~40% of ETF-shed coins (Glassnode wording; Bitfinex: 6 Oct–24 Nov, 35,900 of 86,700 BTC, "upper estimate"). | moderate (activity window); weak (flows as a leading signal) | [2026-12-03-timing-etf-flow-timing.md](2026-12-03-timing-etf-flow-timing.md) |
| 4 | FOMC / CPI / NFP | A short-lived volatility lift is reported around these releases (M2: vol/volume effect only from early 2021). M1's multiples do not divide out from its 0.2% baseline; Coin Metrics (as quoted there) found Fed decisions "close to baseline" in 2025-26. Daily evidence conflicts. Direction is weak: M2 finds no abnormal returns on CPI days; the FOMC 4h reversal (N=30, no test, ~19/30, binomial p ≈ 0.20) is not distinguishable from a coin flip. | moderate (intraday vol, 2021+); conflicting (daily); weak (direction / FOMC reversal) | [2026-12-03-timing-macro-fomc-cpi-nfp.md](2026-12-03-timing-macro-fomc-cpi-nfp.md) |
| 5 | Korean listings (Upbit/Bithumb) | Four Pillars (2026-08-12): median first-day gain 42% through 2026-06-14 vs 10% for 14 fresh listings after. Entry: REJECT. K2 is the same desk and measures volume, not returns. | moderate (historical effect, one desk, n=14 post-break); weak (tradable); hype-heavy; REJECT for entry | [2026-12-03-timing-korean-listings.md](2026-12-03-timing-korean-listings.md) |
| 6 | Token unlocks | Pre-unlock weakness is real in uncontrolled data and, in Tokenomist's glossary summary, in new/thin tokens vs peers; established tokens are a null (−2.57%, p=0.42). That peer test is from Part 1, which is paywalled. Keyrock's 16,000 "events" are overlapping vesting tranches, not independent (investor bucket n=106). Most unlocks are small vs volume (The Tie, 2026-08-25); that screen has no return test. | moderate (pre-drift in new/thin tokens); weak (tradable edge) | [2026-12-03-timing-token-unlocks.md](2026-12-03-timing-token-unlocks.md) |

## Overseer responses (disagreements and reconciliations)

1. **Quarter-Hour paper version date.** Overseer 1 dated v2 as 2026-08-24. Overseer 3 dated v2 as 2026-07-16. Official arXiv record (API and abs page, checked 2026-12-03): v1 submitted 2026-07-10 13:55:07 UTC, v2 last revised 2026-07-16 19:00:40 UTC. The HTML full text I read is headed "August 24, 2026". I follow the official arXiv timestamps (v2 = 2026-07-16) and note the manuscript heading. Authors are Chan Kim and Peter Reinhard Hansen (two authors). The thanks line's "independent replication" is only an acknowledgment of Wade Kimbrough, not a published result I read. The cost table is as both overseers said in substance: BTC gross 0.375 bps/trade, six-asset mean 0.510 bps, vs a 5.0 bps taker fee (~one-tenth of one taker fee).

2. **Dec 9 FOMC clock time.** Overseers 1 and 2 said the time was not confirmed on a Fed page (the FOMC calendars page lists dates only). Overseer 3 used federalreserve.gov/json/calendar.json and reported 2:00 p.m. / 2:30 p.m. I fetched that JSON on 2026-12-03 and confirm those scheduled entries for 2026-12-09. I therefore do **not** leave the time labelled simply "unconfirmed," but I also do **not** treat it as a published statement time: there is still no Dec 9 release page, December is EST not EDT, and the time should be re-checked on Dec 8. O2's caution stands in that narrower sense.

3. **M1 byline and grade.** Agreed with Overseer 2: the "AI Generated" byline is on the Bitkub republication; the original Bitcoin.com article is by Linas Kmieliauskas (2026-11-01, 2:30 AM EST). I now cite the original, still as an unaudited media analysis. I added the Coin Metrics "close to baseline" caveat for Fed decisions and dropped idea 4 from moderate-to-strong to moderate (intraday) / conflicting (daily).

4. **Basis-unwind "40%".** Agreed with all three overseers. The figure is an upper-bound estimate (closed CME shorts as a share of ETF-shed coins), not a measurement of how much of the outflow was a basis unwind. Wording is now "up to ~40%." Primaries now read: Glassnode, "Up to that share of the outflow could be this trade unwinding" (window only "since early October"); Bitfinex, 6 Oct–24 Nov, 35,900 of 86,700 BTC, "41 percent is an upper estimate." Decrypt's sub-head is not cited.

5. **K1/K2 independence and decay grade.** Agreed with Overseers 2 and 3. Decay is one desk, post-break n=14; grade is moderate, not "STRONG-ISH." K2 is volume share, not returns, and the same text appears as Four Pillars "Upbit in 2026."

6. **Items I applied in full, with no disagreement:** Mazur & Polyzos is published in the Journal of Alternative Investments (2025). TradeWize is dated 2026-09-26 and counts no fees. The Dec 3 CoinGlass row is preliminary. Schmidt & Kraft was published online 2026-10-13. Quantpedia is dated 2023-09-13; I added the base strategy 40.64% / −22.7% max DD / Calmar 1.79 next to the 37.26% variant, and noted a clean holdout starts after 2023-06-30. "58 listings in 7 months" includes a week of August. The Bybit snapshot is stale and is marked as such (not refreshed). Binance 2026-01-02 revert-to-4h rule is now in the funding note. S10 Thursday outlier is located (2026-12-03 UTC crash day) and the script+CSV are saved. Korean entry stays REJECT, with the safety package added.

## Binance.US listings for named tokens (snapshot 2026-12-03 21:52 MST)

From `GET https://api.binance.us/api/v3/exchangeInfo` and `bookTicker`. Spreads are one shot, not averages.

| Token | TRADING on Binance.US? | Snapshot spread (bps) |
|---|---|---|
| BTC | BTCUSDT, BTCUSDC, BTCUSD | BTCUSDT 0.88; BTCUSD 1.75 |
| ETH | ETHUSDT, ETHBTC, ETHUSDC, ETHUSD | ETHUSDT 0.89; ETHUSD 1.71 |
| HYPE | HYPEUSD, HYPEUSDT | 7.95 / 14.29 |
| TRUMP | TRUMPUSDT, TRUMPUSD | 85.84 / 86.05 |
| SAND | SANDUSDT, SANDUSD | 2397.82 / 3517.33 (extremely wide at this moment) |
| APE | APEUSDT | 518.73 (wide at this moment) |
| ADA, SOL, DOGE, XRP | yes (USD/USDT; some also BTC) | ADA ~4–5; SOL ~1.5–3; DOGE 3.59; XRP 1.18 |
| ELSA, EDGE, SLX, RITUAL, MEME, HOME, HYPER, XCN, CHIP, RE, CAP, QUID, GRVT, KMNO, BSB, MORPHO, OPG | **not listed** | n/a |

## Backup Researcher follow-ups (2026-12-03)

Resolved from saved source texts (Backup Researcher files were not edited):

| Item | Status |
|---|---|
| F6 Memon et al. full PDF | **Resolved.** 14-page PDF read. Counts, per-horizon returns, every-third-settlement non-overlap, and "no costs modelled" (p.12) are now in the funding note. |
| F7 Shek SSRN 7520320 full PDF | **Resolved.** 11-page PDF read. Direction is the event day's own BTC daily return, no lag — look-ahead-contaminated. "13 coins" is the 2025–2026 extended sample. |
| M2 Johansson & Vilhelmsson SSRN 4478184 full PDF | **Resolved.** 45-page PDF read. Magnitudes, N=30 method, and the absence of a significance test are now in the macro note. FOMC reversal downgraded. |
| Glassnode and Bitfinex primary ETF notes | **Resolved.** Primaries read. "Up to ~40%"; Bitfinex window 6 Oct–24 Nov, 35,900 of 86,700 BTC; $314.4M is the 1 Dec single-day net; 10-session streak $4.18B. |
| Keyrock method | **Resolved in the article body** (no separate appendix exists). 16,000 composite events are vesting tranches, not independent; investor bucket n=106. |
| Tokenomist Part 1 body and peer-set construction | **Still open.** Part 1 (2026-06-29) is paywalled. Part 2 is public (846 unlocks, different design) and is now cited separately. |

Still not obtained, if a later pass can get them: Tokenomist Part 1 body (peer-set method; why 164 < 236).

## Changelog (2026-12-03 revision)

- Status on the index, six idea notes, and the new specs file set to `revised-after-overseer-review`. Overseer 1/2/3 verdicts recorded above.
- S5 / quarter-hour paper: authors, official v2 date 2026-07-16, manuscript heading 2026-08-24, cost table (0.375 / 0.510 bps vs 5.0 bps taker), acknowledgment-only "replication."
- S3 / Quantpedia: dated 2023-09-13; base strategy 40.64% annualized, −22.7% max DD, Calmar 1.79 added next to the 37.26% variant; clean holdout after 2023-06-30.
- S1 dated online 2026-10-13. S6 TradeWize dated 2026-09-26 (no fees counted). S10 Thursday outlier located (2026-12-03 UTC); script and 675-bar CSV saved under `batch-01-timing-data/`.
- F3 Bybit snapshot marked stale. F1/F schedule: added the 2026-01-02 revert-to-4h rule. F6 abstract claim of non-overlapping 24h subsamples added. F7 universe inconsistency and unresolved look-ahead flagged; full PDFs listed for Backup Researcher.
- E2 relabelled as Journal of Alternative Investments (2025). E3: DWF primary read (2026-10-22) with 0.54 / 0.03 correlations. E4 Decrypt URL added. Basis unwind changed to "up to ~40%" (upper-bound estimate). E5 Dec 3 CoinGlass row marked preliminary.
- M1: cite the original Bitcoin.com piece by Linas Kmieliauskas; flag that the stated multiples do not divide out from the 0.2% baseline; add Coin Metrics "close to baseline" for Fed decisions; idea 4 grade cut to moderate/conflicting. NFP Dec 4 and CPI Dec 10 verified on bls.gov. FOMC Dec 9 scheduled times taken from the Fed calendar JSON, with the caveats above.
- K1 dated 2026-08-12; "58 in 7 months" includes a week of August; K2 marked same desk / volume not returns; decay grade cut to moderate (n=14). Korean entry stays REJECT. Section 6 safety package added (holder concentration, depth, unlocks, dev-wallet funding, venue availability).
- The Tie screen explicitly has no return test. Binance.US listing/spread snapshot and fee model recorded. Pre-registered backtest specs written for Tests 1–3, all using Binance.US fees and spread, no look-ahead, 100+ independent trades, t>3, time-split holdout, and multiple-testing correction.

## Which are testable soonest

1. **Test 1 (direction, expected fail) and Test 2 (macro windows)** in `2026-12-03-timing-backtest-specs.md`. Test 2 includes a live log for NFP Dec 4 08:30 ET, FOMC Dec 9, and CPI Dec 10.
2. **Test 3 funding extremes:** research only; needs public funding history plus Binance.US spot.
3. ETF lead/lag remains a cheap later check (DWF already points to a null). Unlocks need a licensed calendar. Korean listings stay REJECT and need the safety package per token; most named names are not on Binance.US.

## Revisions (2026-12-03, after Backup Researcher source checks)

Verified against the saved source texts in `raw/research/sources/2026-12-03-backup-*` before editing the idea notes, this index, and the specs. Backup Researcher files were not edited.

- F6 confirmed with event counts, non-overlap phases, HAC, Welch p-values, and no costs. F7 full text: look-ahead confirmed; claim marked contaminated. M2 full text: reversal fractions added; idea downgraded (19/30, binomial p ≈ 0.20).
- ETF: $314.4M is the 1 Dec single-day net, not the streak; streak is $4.18B. "Up to ~40%" with Bitfinex 6 Oct–24 Nov, 35,900/86,700. Decrypt sub-head not cited.
- Keyrock: 106 investor events; 16,000 composite events are non-independent tranches. Tokenomist Part 1 paywalled; Part 2 (846, different design) added.
- Specs: Test 3 exploratory split and F7 expected-effect sizes changed; Test 2C method and downgrade. Cost model and n≥100 pass lines unchanged. Details in `2026-12-03-timing-backtest-specs.md` Revisions.
