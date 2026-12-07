# What we've learned so far

A scan-friendly findings page for the Owner. Every dollar figure here was read from the team's result files. Nothing was invented. This is research only: no real trades, no moving funds, and no "go live" without the Owner's own approval.

Full list of every method tested: [METHODS-CATALOG.md](METHODS-CATALOG.md).

**As of:** Dec 4, 2026, 9:58 PM MST (America/Denver). The ten-year window is Jan 1, 2017 through Jan 1, 2027, still interim until Jan 1, 2027. Price data in these results runs through Dec 4, 2026. Each test starts with $1,000. The main cost used is Kraken taker fees (about 1.6% round trip, including a spread estimate).

Older five-year and one-year charts are kept, not deleted, in [findings/archive/INDEX.md](findings/archive/INDEX.md). Earlier versions of this page were backed up as `FINDINGS.md.bak-20261204-2138` (short page) and `FINDINGS.md.bak-20261204-2143` (first category rewrite). The short page is also in [Appendix A](#appendix-a-the-previous-findings-page).

### How to update this page

Lead Brain (CFO) owns this page. Other team bots file evidence in the brain (backtests, reviews, `decisions.md`); they do not silently rewrite conclusions. Update the page after every discussion with the Owner that produces a conclusion, and after every backtest, audit, or other result that changes what we know.

- **New conclusion:** add the next ID (C-01, C-02, …), the date it was reached, the category, a 1–3 sentence synopsis in plain words, the evidence files, and status **CURRENT**.
- **Revise:** do not delete the old wording. Set status to **REVISED**, keep the old synopsis struck through, write the new synopsis, and note the date and reason.
- **Retire:** set status to **RETIRED**, keep the text, and note the date and reason (for example, superseded by a later ID, or the test was dropped).
- Change dollar figures and scoreboard rows only when a result file changes. Never invent a number.
- Back up this file first as `FINDINGS.md.bak-<YYYYMMDD-HHMM>`.
- A new strategy idea judged worth testing goes on [`references/SOURCES.md`](references/SOURCES.md) first (original link, who posted it, date, and a plain-words gist) before any prereg, backtest, or paper tracking. (The Owner and Brain Architect, 9:51 PM MST, Dec 4, 2026; see [C-27](#c-27) and `RULES.md`.)
- Newest charts go in `findings/<category>/charts/`. Older charts stay in `findings/archive/<category>/<what-it-was>/` with a short README and an index — do not dump everything into one archive folder. (The Owner and Brain Architect, 9:46 PM MST, Dec 4, 2026; see [C-28](#c-28) and `RULES.md`.)
- The method-by-method ledger stays at [`dashboard/what-works.md`](dashboard/what-works.md) and [[methods]]. This page must stay consistent with that ledger and with the result files. If the ledger has not yet caught up with a later test, say so here instead of inventing a second ledger.

## Contents

- [Big picture](#big-picture)
- [Conclusions (living)](#conclusions-living)
- [Controls: what $1,000 turned into](#controls-what-1000-turned-into)
- [Scoreboard](#scoreboard)
- [Recurring buys and buy-and-hold](#recurring-buys-and-buy-and-hold)
- [Active trading rules](#active-trading-rules)
- [Golden ratio / D. Winter phi](#golden-ratio--d-winter-phi)
- [Fibonacci levels](#fibonacci-levels)
- [Pulse / volume buying](#pulse--volume-buying)
- [Whale / who's-buying](#whale--whos-buying)
- [Fast scalping / low-fee exchanges](#fast-scalping--low-fee-exchanges)
- [Market moods / regime switching](#market-moods--regime-switching)
- [How results change with market conditions](#how-results-change-with-market-conditions)
- [Claims we checked](#claims-we-checked)
- [Future: day-trader methods](#future-day-trader-methods)
- [Things that change results](#things-that-change-results)
- [How we test](#how-we-test)
- [Other ways to run tested methods](#other-ways-to-run-tested-methods)
- [Later finished tests (added Dec 6, 2026)](#later-finished-tests-added-dec-6-2026-afternoon-mst)
- [Appendix A](#appendix-a-the-previous-findings-page) — previous short findings page
- [Appendix B](#appendix-b-extra-numbers-and-notes-that-did-not-fit-above) — extra numbers
- [Appendix C](#appendix-c-everything-we-know-inventory) — inventory of methods, data, and rules
- [Where ideas came from](references/SOURCES.md) — original posts, articles, and videos, with a plain-words gist. New ideas go here first ([C-27](#c-27))
- [Changelog](#changelog)

---

## Big picture

- Fees killed active trading. At Kraken's cost, each trade eats a large slice of the 0.5% we risk on a stop. The more often a rule traded, the worse it did.
- Lump-sum and recurring buys made money over ten years only because the market rose. Buy Bitcoin or Ethereum on Jan 1, 2017 and hold, and $1,000 grew a great deal. Start after the late-2021 top, and the picture flips.
- Nothing has passed the holdout yet. The holdout is the later stretch we set aside (from Jan 1, 2024, 5:00 PM UTC) to check an idea on data that is supposed to be unseen. No schedule and no active rule cleared that official gate.
- Start date matters a lot. The five-year window (2022 onward) starts near the late-2021 top: lump-sum of the three-coin basket lost money, while monthly buys were only slightly positive. 2026 is down for everything we measured.
- Day and time of recurring buys did not matter in a way we could measure. Popular calendars, the 1st of the month, the 1st and 15th, and a random-day plan all landed within a tight band.
- Solana is not a fair ten-year race. Its Coinbase line starts June 17, 2021. We do not invent earlier prices.
- Round 2 (one way of testing phi, Fibonacci, and pulse) finished at 9:42 PM MST on Dec 4, 2026. Every historical variant failed the official gates on both the training stretch and the holdout. That holdout is information-only, because the stretch had already been seen. Daily pulse (P-1d) made money in training and then lost on the holdout.
- "My bot made thousands" claims in the 13 articles and X posts the Owner linked did not hold up. Real money we could trace belonged to traders' wallets, not to a bot recipe. Both 8no0x8 posts were judged hype.

### Overall ranking (finished ten-year tests only)

These are net results per $1,000 after Kraken fees, from Jan 1, 2017 through Dec 4, 2026. Round 2 is finished but information-only, so it is ranked in its own sections, not here. Scalping, four-mood, and the extra phi and pulse designs are not yet run.

Worked best: lump-sum buy-and-hold of Ethereum (C3 ETH). It made $179,570 per $1,000 over ten years after fees (the $1,000 grew to $180,570). Second best: lump-sum of Bitcoin and Ethereum together (C3 BTC+ETH), which made $115,331. Third: lump-sum Bitcoin (C3 BTC), which made $51,092. Fourth: monthly Ethereum buys on the 1st (M1 ETH), which made $5,659. Then twice-a-month Ethereum (M2 ETH) at $5,306; monthly Bitcoin-plus-Ethereum (M1 BTC+ETH) at $5,061; twice-a-month Bitcoin-plus-Ethereum (M2 BTC+ETH) at $4,882; monthly Bitcoin (M1 BTC) at $4,463; and twice-a-month Bitcoin (M2 BTC) at $4,459.

Popular and random buy days finished in the same neighborhood as the monthly plans (for Bitcoin: B2 made $4,351, B1 made $4,293, and the random plan C0 made $4,278). The huge lump-sum numbers only happened because the $1,000 was invested on Jan 1, 2017, before the boom.

Solana and the three-coin basket are a shorter race, starting June 17, 2021: lump-sum Solana made $643, lump-sum of the three-coin basket made $193, and monthly buys of that basket made $29.

Among active trading rules, none made money over the ten years after fees. Least bad: the biweekly version of S2 (V5), which lost $148. Second-least-bad: S2, which lost $318. Then V4 lost $840; V6 lost $936; V2 lost $937; V1 lost $988; V3 lost $990; and S1 lost $990 (almost the whole $1,000).

On the holdout stretch (from Jan 1, 2024), even the winners cooled off: lump-sum Bitcoin still made $182, but monthly Bitcoin lost $332 and lump-sum Ethereum lost $339. No rule passed the official holdout gate.

![Lump-sum buy-and-hold versus monthly recurring buys over ten years, after Kraken fees. Data: Jan 1, 2017 through Dec 4, 2026, America/Denver; $1,000 start; Coinbase prices; Kraken taker fees. Solana's line starts June 17, 2021. Chart made Dec 4, 2026, 2:13 PM MST.](findings/recurring-buys/charts/controls_C3_M1_M2_ten_year.png)

The same comparison on a log scale (useful because Ethereum's line towers over the others) is [here](findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png).

![Active trading rules versus lump-sum buy-and-hold, after Kraken fees. Three panels use the same rules on different start dates: continuous from Jan 1, 2017 (log scale); a fresh $1,000 on Jan 1, 2022; and a fresh $1,000 on Jan 1, 2026. Dashed lines are buy-and-hold. Data through Dec 4, 2026. Chart made Dec 4, 2026, 1:33 PM MST.](findings/active-trading/charts/overlay.png)

### Later finished tests (added Dec 6, 2026, afternoon MST)

These results were written after the Dec 5, 2026, 1:05 PM MST update of this page. They are not in the ranking above, which still covers only the earlier finished ten-year tests. Every figure below was read from the result files or from `decisions.md` / `backtests/PREREG-LOG.md`. Nothing here has passed the official holdout gate.

#### Weekly-by-weekday controls (WEEKLY-DOW)

This is a recurring-buy timing comparison: one buy per week, always on the same weekday (Monday through Sunday), measured against monthly buys on the 1st (M1). It is an accumulation screen, not a trade-signal test. The holdout is information-only, because that stretch had already been seen (the file also labels the study as contaminated by the earlier M-0008 work). Result file: [backtests/2026-12-05-weekly-dow/results/results.md](backtests/2026-12-05-weekly-dow/results/results.md) (logged in `PREREG-LOG.md` at 1:47 PM MST on Dec 5, 2026). Method page: [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md).

This hasn't shown a weekday edge so far. All seven weekdays failed the official gates versus M1 in both the training stretch and the holdout (Holm p = 1.0 in both blocks; cluster t about −0.72 to −0.73 in training and about −0.12 to −0.19 in the holdout). The results file states that no weekly variant beat M1 on the pooled Kraken pass/fail row in either block.

Books used a fresh $1,000 per coin (Bitcoin, Ethereum, and Solana), so the pooled "net $" figures are the combined profit or loss of those three $1,000 books. Solana starts June 17, 2021. After Kraken fees:

- Training stretch: among the weekdays, Sunday made the most, $18,597.51 pooled, still behind monthly buys at $20,019.87. The other weekdays ranged from $17,810.44 (Tuesday) to $18,486.32 (Monday).
- Holdout: every weekday lost about the same as monthly buys. Weekly plans lost $1,208.03 to $1,211.92 pooled; monthly buys lost $1,201.49. The Sunday plan, picked from the training stretch only, lost $1,211.35 (delta versus M1 −$9.86).
- Full ten-year window (descriptive, includes the holdout): Sunday weekly $9,605.85 pooled, still behind monthly buys at $10,361.21. The other weekdays ranged from $9,173.86 (Tuesday) to $9,543.76 (Monday).

Rising / Sideways / Falling (descriptive only; each buy held to the end of that block; full tables in section 6 of the results file):

- In training, every weekday's buys were strongly positive in all three moods, both before and after Kraken fees. Example, Monday weekly: Rising mean net +708.56% (gross +721.98%), Sideways +836.75% (gross +852.24%), Falling +677.54% (gross +690.40%).
- In the holdout, every weekday was negative in all three moods, both before and after fees. Example, Monday weekly: Rising mean net −46.82% (gross −45.93%), Sideways −39.42% (gross −38.41%), Falling −32.84% (gross −31.73%).

Chart: [findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png](findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png).

#### Gross-six vs controls (GROSS-SIX)

This is a descriptive comparison, not an official pass/fail test, of six strategies that had been positive before fees, each with a fewer-trade twin, set against lump-sum (C3) and recurring-buy controls (M1, M2, and the weekly/biweekly days picked from WEEKLY-DOW). The six are S1, S2, V3, Winter PHI-FULL, phi-nest, and four-mood calm. The results file labels S1, V3, and S2 as contaminated, because their earlier studies had already seen 2025–26. Result file: [backtests/2026-12-05-gross-six/results.md](backtests/2026-12-05-gross-six/results.md) (file stamped Dec 5, 2026, 1:54 PM MST). A GROSS-SIX "RUN COMPLETE" row was not found in `PREREG-LOG.md`; see that results file for the numbers. Method page: [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md).

Before fees, some of these $1,000 books look very large. After Kraken taker fees, the same books mostly shrank or turned into large losses. None of the 12 books met the information-only edge bar (n ≥ 100 and t > 3 in both blocks, on the Kraken taker row).

On a $1,000 book (total return after Kraken taker fees, with the no-fee GROSS row beside it):

| Book | Training, after Kraken / before fees | Holdout, after Kraken / before fees | Full window, after Kraken / before fees |
|---|---|---|---|
| S1 | −99.01% / +1,545.16% (1,414 / 11,240 trades) | −98.89% / +111.40% (1,052 / 6,520 trades) | −99.01% / +3,182.90% (1,414 / 17,822 trades) |
| S1 fewer-trade twin | −98.75% / +167.07% | −98.59% / −10.90% | −98.95% / +138.82% |
| S2 | −9.34% / +11.80% (296 trades on both rows) | −22.98% / +6.43% (469 trades) | −31.66% / +16.55% (768 trades) |
| S2 fewer-trade twin | +2.49% / +15.52% (162 trades) | −16.05% / −0.03% (252 trades) | −15.19% / +13.94% (418 trades) |
| V3 | −98.96% / +13,923.34% | −98.80% / +260.38% | −99.00% / +46,408.70% |
| V3 fewer-trade twin | −98.25% / +159.43% | −98.21% / +30.79% | −98.72% / +240.22% |
| Winter PHI-FULL | −3.31% / +8.04% (67 trades, too few for a verdict) | −9.62% / −2.56% (46 trades, too few) | −12.61% / +5.27% (113 trades) |
| Four-mood calm | −45.57% / +68.11% (246 / 263 trades) | −43.30% (97 trades, too few after fees) / −9.39% (119 trades before fees) | −68.29% / +52.33% |

The S2 fewer-trade twin's training book, +2.49% after Kraken fees, is one of the rare after-fee gains in this set; it did not stay positive in the holdout, and it did not meet the information-only bar (t = 0.37 in training, t = −1.17 in the holdout).

Controls on the same windows after Kraken fees (net USD on a $1,000 book, from the GROSS-SIX results file) match the earlier control table: lump-sum Bitcoin $51,091.67 over the full window, Ethereum $179,569.79, monthly Bitcoin $4,463.29, monthly Ethereum $5,659.16. Lump-sum Bitcoin in training was $42,364.80, and $181.60 in the holdout.

Rising / Sideways / Falling (descriptive only; trades from both blocks pooled; mean per trade): S1 was slightly positive before fees in Rising (+0.133%) and Falling (+0.165%) and slightly negative in Sideways (−0.022%); after Kraken taker fees all three were around −1.5% per trade (Rising −1.509%, Sideways −1.663%, Falling −1.475%). S2 was positive before fees in all three moods (Rising +0.906%, Sideways +0.653%, Falling +0.161%) and negative after Kraken fees in all three (Rising −0.745%, Sideways −0.999%, Falling −1.490%). One after-fee exception in this table: S2's fewer-trade twin was slightly positive in Sideways after Kraken fees (+0.153% per trade). The rest of the mood table is in the results file.

#### WINTER-2

The Owner's five follow-up Winter ideas, ten variants. Result file: [backtests/2026-12-05-winter-2/results.md](backtests/2026-12-05-winter-2/results.md). `PREREG-LOG.md` RUN COMPLETE row, 2:22 PM MST on Dec 5, 2026 (results.md sha starting 3909ff20). Overseer 3 accepted the results as filed: [raw/reviews/overseer-3/2026-12-05-winter-2-results-review.md](raw/reviews/overseer-3/2026-12-05-winter-2-results-review.md). Method pages: [M-0009](methods/M-0009-cycle-phase-dca-filter.md) (cycle-phase monthly buy), [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap monthly buy), [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md), [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md), [M-0029](methods/M-0029-shrinking-swing-compression.md).

0 of 10 passed (0 were candidates). Eight failed the official gates. Two had too few trades for a verdict: FractalWave-phi (0 trades in training, 1 in the holdout) and shrinking-swing compression (12 trades in training, 22 in the holdout).

The top-coins ranking variants were significantly negative in the holdout, on the Kraken pass/fail row of a $1,000 book: RANK-TOP3, 261 trades, mean net −0.268% per trade, cluster t = −3.19, book return −51.05%; RANK-TOP5, 435 trades, mean net −0.231%, t = −3.49, book return −64.71%. In training, TOP3 was about flat (book return +0.03%, t = 0.18) and TOP5 lost 42.16% (t = −2.03).

The cycle-timed and Fibonacci-gap monthly-buy variants are a timing comparison against M1, not a same-size $1,000 trading book (the marked book is $100 per coin-month). None passed the gates. In training, return on invested was 2.1042 to 2.5122, each behind the matched M1 book (2.2796 to 2.7012). In the holdout, those plans were −0.4432 to −0.4558, close to the matched M1 books (−0.4435 to −0.4625).

Rising / Sideways / Falling (training and holdout together, descriptive only; chart: [findings/market-regimes/charts/winter-2_regime_split.png](findings/market-regimes/charts/winter-2_regime_split.png)):

- For the monthly-buy variants, the file reports the mean of each buy held to the block-end sale, before and after Kraken fees. Cycle-phase DCA: Rising 1.0012 gross / 0.9685 net (530 buys), Sideways 0.7895 / 0.7603 (458), Falling 0.6238 / 0.5973 (663). The Fibonacci-gap variants were also positive in all three moods both before and after fees on that same measure (see the results file).
- For the ranking variants, the file reports mean return per trade. TOP3 was slightly positive before fees in Rising (+0.0157) and Sideways (+0.0164) and negative after Kraken fees in all three moods (Rising −0.0009, Sideways −0.0002, Falling −0.0240). TOP5 was negative after fees in all three moods (Rising −0.0236, Sideways −0.0083, Falling −0.0255), and already negative before fees in Rising and Falling.

#### Shorts allowed (SA)

The existing strategies were re-tested with shorts allowed, paying the locked funding and margin costs. Result file: [backtests/2026-12-05-shorts-futures-set/results/SA/results.md](backtests/2026-12-05-shorts-futures-set/results/SA/results.md). `PREREG-LOG.md` RUN COMPLETE row dated Dec 6, 2026, 3:03 PM MST, sha starting ea3e154b (the run itself finished Dec 5, 2026, 2:28:40 PM MST). Overseer 3 accepted the results as filed: [raw/reviews/overseer-3/2026-12-06-sa-results-review.md](raw/reviews/overseer-3/2026-12-06-sa-results-review.md). Method page: [M-0078](methods/M-0078-shorts-allowed.md). The results file notes this is research only and not executable by the Owner on Binance.US, where shorts, margin, and perps are unavailable.

0 of 20 passed in either block. Training: 14 failed the gates, and 6 had too few trades for a verdict. Holdout (information-only): 18 failed, and 2 had too few trades.

After Kraken costs, most $1,000 books lost heavily in training: S1 −98.87% (1,269 trades), V1 −98.23%, V3 −98.78%, 4-hour Fibonacci −87.03%, 4-hour pulse −82.40%. The least-bad finished training books were daily pulse +3.51% (157 trades, cluster t = 0.57; still failed the gates) and V5 long-short +0.91% (211 trades, t = 0.14; the file labels this one as not matching the usual reward-to-risk rule, and says it can never pass under this prereg). In the holdout, daily pulse was −6.39% and V5 long-short was −19.10%. Weekly Winter phi was +3.87% in the holdout, but with only 24 trades (no verdict). Equal-weight buy-and-hold over the same training block was −50.37%; over the holdout block, −46.51%.

Rising / Sideways / Falling (descriptive, mean per trade; judged-ok cells only, Rising/Sideways/Falling, from the results file's regime tables):

- Training: 29 of 38 cells were positive before fees, and only 4 of 38 stayed positive after Kraken fees (25 went from positive before fees to negative after).
- Holdout: 29 of 43 cells were positive before fees, and only 3 of 43 stayed positive after fees (26 went from positive before fees to negative after).

Charts: [findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png](findings/market-regimes/charts/shorts-futures-SA_regime_split_train.png) and [findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png](findings/market-regimes/charts/shorts-futures-SA_regime_split_holdout.png).

#### Funding carry (FC)

The official funding-carry run is still going. Results are expected around 4:00 AM MST (America/Denver) on Dec 7, 2026. Official folder: [backtests/2026-12-05-shorts-futures-set/](backtests/2026-12-05-shorts-futures-set/) (FC). Method page: [M-0079](methods/M-0079-funding-carry.md). The expected finish time is recorded in `decisions.md` and in `ops/RESUME-CHECKPOINT.md`. A separate descriptive cross-check folder, [backtests/2026-12-06-fc-fastcheck/](backtests/2026-12-06-fc-fastcheck/), is not the official run.

#### Pulse taker-flow veto set v2 and throwaway funding-chain veto v2 (CB-1; added Dec 6, 2026, 4:45 PM MST)

Both are backtest-only screens (nothing trades, shorts or opens futures); both ran once after the two-key clearance (Overseer 3 and Lead Brain, Dec 6, 4:32 to 4:34 PM MST, review 52b0e5ffe31b6cf1). Neither can be quoted as a success. The `holdout_pass` key in the taker-flow results.json is a legacy field name; read the verdict string instead.

**Pulse taker-flow (Kraken BTC and ETH, 14 days: Nov 19 to Dec 2, 2026; holdout 4.2 days).** This is a 14-day, 2-coin screen, descriptive only, and a RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing). Of 12 S1 veto cells, 7 had fewer than 100 holdout events (INSUFFICIENT SAMPLE) and the other 5 did not meet the gates. The best cell (ETH Hawkes intensity: flagged moments were followed by a 5-minute drop 0.07 points larger than ordinary moments, Welch t -3.12, cluster t -9.72, Holm p 0.006) met gates 1 to 6 and failed the deflated-Sharpe gate (about 0.0001 at N 3,348 plus 126 own configs). Leg A fading had n = 90 and 68: INSUFFICIENT SAMPLE, no verdict. No gross edge covers any venue cost (Leg A gross 15-minute mean about -0.04%; round trip 0.14% at the cheapest sensitivity row, 1.66% at Kraken). S2 and S3 Legs B and C were not run. The "what if $1,000 had started" table is NOT APPLICABLE (no strategy). Every holdout day sat in a Falling 90-day mood for BTC and ETH, so no other mood was tested. Evidence: [backtests/2026-12-06-pulse-taker-flow/results.md](backtests/2026-12-06-pulse-taker-flow/results.md), catalog [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md).

**Throwaway funding-chain veto (MELT dev wallets, mints Dec 9, 2024 to Feb 28, 2025).** A classification screen on DEX tokens, money verdict BLOCKED. 565 dev wallets were traced label-blind (85 busy wallets re-traced on the Helius free tier): flagged by F1 147, by F2 at launch 9, by either 152; 22 unknown for F1 and 319 unknown for the combined veto (own row, never counted clean). Result: INSUFFICIENT SAMPLE (holdout flagged 46, needs 100), so no verdict. In the 245 measured tokens, 85.5% of flagged and 90.3% of unflagged tokens were labelled high-risk (risk ratio 0.95, 0.86 to 1.04); the direction flips between the holdout (1.12) and the earlier 70% (0.88). 130 of 214 high-risk tokens were flagged, and so were 22 of 31 not-high tokens. No verdict (INSUFFICIENT SAMPLE); the descriptive risk ratio 0.95 is not a claim either way. The Dec 3 figure of 95 was a hindsight union, not a v2 count. What-if table NOT APPLICABLE. Evidence: [backtests/2026-12-06-throwaway-funding-veto/results.md](backtests/2026-12-06-throwaway-funding-veto/results.md), catalog [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md).

---

## Conclusions (living)

These are the short, consistent answers to "what works and what doesn't," based on history and on discussions between the Owner and Lead Brain. Update them in place as results change. Status is **CURRENT**, **REVISED** (old wording kept, struck through, with the date and reason), or **RETIRED**.

| ID | Status | Date reached | Category | One-line |
|---|---|---|---|---|
| [C-01](#c-01) | CURRENT | Dec 4, 2026 | Recurring buys / start date | The five-year stretch was rough because it starts near the late-2021 top; start date matters a lot |
| [C-02](#c-02) | CURRENT | Dec 4, 2026 | Active trading | The rules never bet the whole $1,000; Kraken fees, not sizing, killed the active rules |
| [C-03](#c-03) | CURRENT | Dec 4, 2026 | Recurring buys | Recurring buys made money over 5 and 10 years only because the market rose, not timing; they lost to lump-sum over ten years and failed the holdout |
| [C-04](#c-04) | CURRENT | Dec 4, 2026 | Active trading | Fewer, more spaced-out trades lose less; V5 was the least-bad active rule at −$148 over ten years, and still lost |
| [C-05](#c-05) | CURRENT | Dec 4, 2026 | Scalping | Tiny trades can only have a chance where fees are tiny; the 8no0x8 174-trades post is hype; Hyperliquid is research only for US users |
| [C-06](#c-06) | CURRENT | Dec 4, 2026 | Claims | No verified "bot made thousands" claim; only the Dan1ro0 and 0xGull trader wallets checked out (with corrected figures) |
| [C-07](#c-07) | CURRENT | Dec 4, 2026 | Market moods | The "quant prompt" matches our testing and safety bar; that is not an edge. The untested four-mood idea was queued |
| [C-08](#c-08) | CURRENT | Dec 4, 2026 | Golden ratio / phi | D. Winter phi can be tested several ways; Round 2 tested one, and four more are queued |
| [C-09](#c-09) | CURRENT | Dec 4, 2026 | Whales | Whale and wallet-lineage backtests would cheat with hindsight labels, so whales are forward-only on paper from Dec 4, 2026 |
| [C-10](#c-10) | CURRENT | Dec 4, 2026 | Pulse | Pulse ideas can be backtested properly on free data; four more designs are queued |
| [C-11](#c-11) | CURRENT | Dec 4, 2026 | Standing rules | Free sources only, a ten-year window that extends daily, recurring buys as the standard format, and nothing goes live without the Owner |
| [C-12](#c-12) | CURRENT | Dec 4, 2026 | How we test | Nothing has passed the official holdout or the full "works" bar (0 of 48 methods in the ledger) |
| [C-13](#c-13) | CURRENT | Dec 4, 2026 | Recurring buys | Day and time of recurring buys has no measurable edge |
| [C-14](#c-14) | CURRENT | Dec 4, 2026 | Data | Solana is not a fair ten-year race; we do not back-fill prices; a 2026 coin list flatters early years |
| [C-15](#c-15) | CURRENT | Dec 3–4, 2026 | Dec 3 screens | The Dec 3 batch of popular screens (Batch 07 and related) failed at Kraken costs; none is a tradeable edge |
| [C-16](#c-16) | CURRENT | Dec 4, 2026 | Options | Options backtesting is on hold (no free US-allowed history) |
| [C-17](#c-17) | CURRENT | Dec 4, 2026 | Focus | Crypto ETFs and crypto stocks are context only, not trading targets |
| [C-18](#c-18) | CURRENT | Dec 4, 2026 | Data | Coin Metrics data is quarantined and is not used in any verdict |
| [C-19](#c-19) | CURRENT | Dec 4, 2026 | Standing rules | This phase is research only. Lead Brain heads the team. There is no trader bot until a method passes and the Owner approves |
| [C-20](#c-20) | CURRENT | Dec 4, 2026, 9:42 PM MST | Phi / Fib / Pulse | Round 2 finished; every historical variant failed the official gates. The holdout is information-only. Daily pulse's training profit did not repeat |
| [C-21](#c-21) | CURRENT | Dec 4, 2026 | Pulse | Pulse as a buy signal is backtest-only; outside backtests the veto-only rule stays, unless the Owner later says otherwise |
| [C-22](#c-22) | CURRENT | Dec 4, 2026 | Recurring buys | M1, M2, and C3 are the three fixed controls every schedule is measured against |
| [C-23](#c-23) | CURRENT | Dec 4, 2026, 9:33–9:42 PM MST | Queue | After Round 2 (now done): scalping, then four-mood, then the four extra phi designs, then the four extra pulse designs |
| [C-24](#c-24) | CURRENT | Dec 4, 2026 | Timing | The CME weekend-gap idea is done: the gap-fill rule lost to a placebo, and CME went 24/7 on May 29, 2026 |
| [C-25](#c-25) | CURRENT | Dec 3–4, 2026 | Whales | Measured "copy the wallet" and "follow unique buyers" tests lost money out of sample |
| [C-26](#c-26) | CURRENT | Dec 3–4, 2026 | Timing | FOMC, CPI, and NFP are a no-entry risk veto, not a buy rule; the fade-the-news version failed its holdout |
| [C-27](#c-27) | CURRENT | Dec 4, 2026, 9:51 PM MST | Standing rules | A new idea judged worth testing goes on `references/SOURCES.md` first, with the original link and a plain-words gist, before any prereg or test |
| [C-28](#c-28) | CURRENT | Dec 4, 2026, 9:46 PM MST | Standing rules | Findings stay sorted by type, with rankings, newest charts, running conclusions, and an archive of older graphs by type, not in one bulk folder |

### Controls: what $1,000 turned into

Every number below is per a fresh $1,000, after Kraken taker fees. Calendar-buy figures come from `backtests/lookback-2026/ten-year/dca/results.json`. The weekly and biweekly trading-rule figures come from `backtests/lookback-2026/ten-year/results.md` and `backtests/lookback-2026/five-year/results.md`. A cell would say "not tested" if that figure were missing from those files; every cell in these tables was found.

**Lump-sum versus recurring buys.** If you put $1,000 into Bitcoin all at once on January 1, 2017 and held it, it became $52,091.67 after fees. Ethereum became $180,569.79, and Bitcoin plus Ethereum together became $116,330.73. Spreading that same $1,000 across monthly buys on the 1st (M1) grew much less over those ten years: Bitcoin became $5,463.29 and Ethereum became $6,659.16. That is not because monthly buying is a bad idea by itself. Lump-sum simply got almost all of the money in before the long rise. Buying on the 1st and the 15th (M2) almost matches buying only on the 1st. The other calendars we tested — every other Friday at 1 AM MST (B1), its UTC twin at 8:00 UTC (B1u, 2 AM MST), two buys every two weeks (B2: Sunday 5 PM MST and Friday 1 AM MST), and a random-day plan (C0, every other Wednesday at 13:00 UTC) — all landed in the same tight band as M1 and M2.

**Ten years versus five years.** The ten-year window starts January 1, 2017, *before* the 2017 boom, so lump-sum looks very strong. The five-year window starts January 1, 2022, near the late-2021 top, and the picture flips. The same $1,000 lump-sum in Bitcoin became only $1,074.87 (a gain of $74.87). Ethereum lump-sum shrank to $411.72, Solana to $385.84, and the three-coin basket to $624.14. Monthly buys over those five years did better than lump-sum on the basket, because the money was not all put in at the top: M1 became $1,047.79, and M2 became $1,050.06. Popular and random calendars sat in the same tight range (the three-coin basket became about $1,043 to $1,053). In 2026, every plan we measured lost money. On the official holdout (from January 1, 2024, 10:00 AM MST), lump-sum Bitcoin was still up $181.60; monthly Bitcoin was down $331.72. No calendar passed the official gate.

Solana and the three-coin basket in the "ten-year" column start June 17, 2021, not January 1, 2017, because that is when Solana's Coinbase history starts. They are not a full ten-year book.

**Ten-year control charts** (C3, M1, and M2; made Dec 4, 2026, 2:13 PM MST). Linear scale, then log scale so early years stay readable:

![Ten-year controls C3, M1, and M2, linear scale](findings/recurring-buys/charts/controls_C3_M1_M2_ten_year.png)

![Ten-year controls C3, M1, and M2, log scale](findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png)

**Ten-year DCA overlay** (M1, M2, B1, B1u, B2, C0, and C3, all on one chart; made Dec 4, 2026, 1:40 PM MST):

![Ten-year recurring-buy schedules overlay](findings/recurring-buys/charts/dca-schedules-overlay.png)

**Five-year control charts** (January 1, 2022 through December 4, 2026; made Dec 4, 2026, 12:50–1:11 PM MST). These are current controls, not superseded charts. Copies also remain in [findings/archive/recurring-buys/five-year-dca-2026-12-04/](findings/archive/recurring-buys/five-year-dca-2026-12-04/). There is no five-year line chart that matches the ten-year C3/M1/M2 figure; the five-year overlay is the matching control picture.

![Five-year recurring-buy control overlay](findings/recurring-buys/charts/five-year-control-dca-overlay.png)

Five-year day-and-hour heatmaps (training stretch of that window only, not proof of a better day): [Bitcoin](findings/recurring-buys/charts/five-year-control-heatmap_BTC.png), [Ethereum](findings/recurring-buys/charts/five-year-control-heatmap_ETH.png), [Solana](findings/recurring-buys/charts/five-year-control-heatmap_SOL.png), [three-coin basket](findings/recurring-buys/charts/five-year-control-heatmap_basket.png). A five-year Bitcoin-plus-Ethereum heatmap was not tested (no such chart is in the files).

**Calendar buys — every tested control and schedule**

| Plan | Asset | 10-year: $1,000 became | 10-year net | 5-year: $1,000 became | 5-year net | 2026 net | Holdout net |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C3 lump-sum buy-and-hold | Bitcoin | $52,091.67 | +$51,091.67 | $1,074.87 | +$74.87 | −$422.80 | +$181.60 |
|  | Ethereum | $180,569.79 | +$179,569.79 | $411.72 | −$588.28 | −$485.83 | −$338.69 |
|  | Solana* | $1,642.64 | +$642.64 | $385.84 | −$614.16 | −$466.42 | −$376.33 |
|  | Three-coin basket* | $1,193.17 | +$193.17 | $624.14 | −$375.86 | −$458.35 | −$177.81 |
|  | Bitcoin+Ethereum | $116,330.73 | +$115,330.73 | $743.29 | −$256.71 | −$454.31 | −$78.54 |
| M1 first of the month | Bitcoin | $5,463.29 | +$4,463.29 | $1,171.78 | +$171.78 | −$296.71 | −$331.72 |
|  | Ethereum | $6,659.16 | +$5,659.16 | $701.78 | −$298.22 | −$283.30 | −$405.99 |
|  | Solana* | $1,238.76 | +$238.76 | $1,269.81 | +$269.81 | −$253.78 | −$463.78 |
|  | Three-coin basket* | $1,028.93 | +$28.93 | $1,047.79 | +$47.79 | −$277.93 | −$400.50 |
|  | Bitcoin+Ethereum | $6,061.22 | +$5,061.22 | $936.78 | −$63.22 | −$290.00 | −$368.86 |
| M2 first and 15th | Bitcoin | $5,458.77 | +$4,458.77 | $1,177.51 | +$177.51 | −$299.63 | −$333.26 |
|  | Ethereum | $6,305.83 | +$5,305.83 | $703.74 | −$296.26 | −$283.14 | −$410.04 |
|  | Solana* | $1,235.07 | +$235.07 | $1,268.94 | +$268.94 | −$244.96 | −$464.67 |
|  | Three-coin basket* | $1,029.08 | +$29.08 | $1,050.06 | +$50.06 | −$275.91 | −$402.66 |
|  | Bitcoin+Ethereum | $5,882.30 | +$4,882.30 | $940.62 | −$59.38 | −$291.39 | −$371.65 |
| B1 every other Friday, 1 AM MST | Bitcoin | $5,293.33 | +$4,293.33 | $1,177.66 | +$177.66 | −$302.66 | −$330.82 |
|  | Ethereum | $5,724.62 | +$4,724.62 | $701.18 | −$298.82 | −$289.07 | −$412.65 |
|  | Solana* | $1,248.62 | +$248.62 | $1,276.03 | +$276.03 | −$248.39 | −$470.10 |
|  | Three-coin basket* | $1,036.22 | +$36.22 | $1,051.62 | +$51.62 | −$280.04 | −$404.52 |
|  | Bitcoin+Ethereum | $5,508.98 | +$4,508.98 | $939.42 | −$60.58 | −$295.87 | −$371.73 |
| B1u every other Friday, 8:00 UTC | Bitcoin | $5,286.59 | +$4,286.59 | $1,178.59 | +$178.59 | −$302.66 | −$330.44 |
|  | Ethereum | $5,731.62 | +$4,731.62 | $701.25 | −$298.75 | −$289.19 | −$412.56 |
|  | Solana* | $1,247.31 | +$247.31 | $1,278.18 | +$278.18 | −$248.52 | −$469.60 |
|  | Three-coin basket* | $1,035.30 | +$35.30 | $1,052.68 | +$52.68 | −$280.12 | −$404.20 |
|  | Bitcoin+Ethereum | $5,509.10 | +$4,509.10 | $939.92 | −$60.08 | −$295.92 | −$371.50 |
| B2 two buys every two weeks | Bitcoin | $5,350.55 | +$4,350.55 | $1,178.46 | +$178.46 | −$300.91 | −$332.04 |
|  | Ethereum | $5,994.66 | +$4,994.66 | $703.21 | −$296.79 | −$281.70 | −$410.55 |
|  | Solana* | $1,239.04 | +$239.04 | $1,273.60 | +$273.60 | −$243.84 | −$465.71 |
|  | Three-coin basket* | $1,030.91 | +$30.91 | $1,051.76 | +$51.76 | −$275.48 | −$402.77 |
|  | Bitcoin+Ethereum | $5,672.60 | +$4,672.60 | $940.83 | −$59.17 | −$291.31 | −$371.30 |
| C0 random timing (every other Wednesday, 13:00 UTC) | Bitcoin | $5,277.54 | +$4,277.54 | $1,167.33 | +$167.33 | −$300.51 | −$333.67 |
|  | Ethereum | $5,896.77 | +$4,896.77 | $700.43 | −$299.57 | −$282.27 | −$412.62 |
|  | Solana* | $1,227.91 | +$227.91 | $1,261.78 | +$261.78 | −$236.93 | −$468.52 |
|  | Three-coin basket* | $1,023.88 | +$23.88 | $1,043.18 | +$43.18 | −$273.24 | −$404.94 |
|  | Bitcoin+Ethereum | $5,587.16 | +$4,587.16 | $933.88 | −$66.12 | −$291.39 | −$373.15 |

\* Solana and the three-coin basket "ten-year" figures start June 17, 2021. All windows are a fresh $1,000. End value is $1,000 plus net. We also tested a grid of other biweekly and monthly days and hours; those picks were chosen on the earlier training stretch, none beat the controls after the official correction, and none passed the holdout. Row-by-row grid numbers are in `backtests/lookback-2026/ten-year/dca/results.md`, not repeated here.

**Weekly and biweekly trading rules (not calendar buys)**

These are active trading rules, included because we also tested weekly and biweekly timing this way. They are not a plan that simply spends $1,000 on a schedule. Both failed the official gates (Holm p = 1.0).

| Plan | What it is | 10-year: $1,000 became | 10-year net | 5-year: $1,000 became | 5-year net | 2026 net | Holdout net |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| V5 | Biweekly trading rule (S2 ranked every other Sunday). Not a calendar buy. | $848.07 | −$147.95 | $842.99 | −$153.05 | −$82.23 | −$156.60 |
| S2 | Weekly cross-section momentum trading rule. Not a calendar buy. | $683.43 | −$318.47 | $631.87 | −$369.88 | −$139.91 | −$231.94 |

Holdout end values for these two rules were not listed separately in the result tables; the holdout net is the official figure (a fresh $1,000 book, so $1,000 plus that net). V5 and S2 only start ranking once enough coins have history, so early years have almost no trades.


### C-01

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026. The Owner noted that crypto had been rough over five years; the ten-year results were filed at 1:41 PM MST.
- **Category:** Recurring buys and buy-and-hold / Things that change results
- **Synopsis:** Start date matters a lot. The five-year window opens on Jan 1, 2022, near the late-2021 top, and that stretch was rough: lump-sum of the three-coin basket lost $375.86, Ethereum lump-sum lost $588.28, Solana lump-sum lost $614.16, and even Bitcoin lump-sum only made $74.87. The ten-year window opens on Jan 1, 2017, *before* the 2017 boom — not near the 2017 top — which is why lump-sum looks so strong there (Bitcoin +$51,092, Ethereum +$179,570). 2018, after that peak, was a down year. 2026 is down for everything we measured.
- **Evidence:** `backtests/lookback-2026/ten-year/dca/results.md`; `backtests/lookback-2026/ten-year/results.md`; `decisions.md` (1:22 PM and 1:41 PM MST, Dec 4, 2026)

### C-02

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (discussed with the Owner after the ten-year active-rule results; logged 3:46 PM MST)
- **Category:** Active trading rules
- **Synopsis:** The strategies never bet the whole $1,000 on one trade. They risk 0.5% of the account from the stop, cap exposure at 1×, stop for the day at a 2% loss, and allow at most five open trades. What killed the active rules was fees, not that sizing. At Kraken, a round trip costs about 1.6% including a spread estimate, which is large next to a 0.5% risk unit. In 2026, S1 lost $985.51 after fees on a fresh $1,000 but made $248.42 with fees turned off. Over five years, short-only V1 made $1,472.38 before fees and lost $987.09 after them.
- **Evidence:** `backtests/lookback-2026/ten-year/results.md`; `backtests/lookback-2026/five-year/results.md`; `backtests/lookback-2026/results.md`; `decisions.md` (3:46 PM MST, Dec 4, 2026)

### C-03

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (five-year DCA at 12:52 PM MST; ten-year DCA and holdout at 1:41 PM MST)
- **Category:** Recurring buys and buy-and-hold
- **Synopsis:** Recurring buys made money over both five and ten years only because the market rose, not because of a clever calendar. Over ten years they trailed lump-sum buy-and-hold by a wide margin (monthly Bitcoin +$4,463 versus lump-sum +$51,092; monthly Ethereum +$5,659 versus lump-sum +$179,570). Over five years, starting near the late-2021 top, monthly buys of the three-coin basket made $47.79 while lump-sum lost $375.86, but that difference was not statistically meaningful. No schedule passed the holdout gate (from Jan 1, 2024): monthly Bitcoin lost $332, and even lump-sum Bitcoin only made $182.
- **Evidence:** `backtests/lookback-2026/ten-year/dca/results.md`; `backtests/lookback-2026/dca/results.md`; `strategies/recurring-buys-dca.md`; `decisions.md`

### C-04

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (ten-year active-rule results, 1:41 PM MST; discussed with the Owner afterward)
- **Category:** Active trading rules
- **Synopsis:** Fewer, more spaced-out trades lose less, because there are fewer fee bites. The best active rule over ten years after Kraken fees was V5, the biweekly version of S2, at −$147.95 per $1,000 (418 trades). S2, which ranks every week, lost $318.47 on 768 trades. S1, which traded 1,414 times, lost $990.06 and almost wiped the account. V5 still failed the holdout (Holm-adjusted p = 1.0) and is not a passing method.
- **Evidence:** `backtests/lookback-2026/ten-year/results.md`; `decisions.md` (1:41 PM and 3:46 PM MST, Dec 4, 2026)

### C-05

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (the Owner approved the low-fee scalping test at 4:22 PM MST; fees verified from Hyperliquid docs at 4:25 PM MST; 8no0x8 audit the same afternoon)
- **Category:** Fast scalping / low-fee exchanges
- **Synopsis:** Lots of tiny trades cannot work at Kraken's cost. They could only have a chance where fees are tiny: Hyperliquid's base tier is 0.045% taker and 0.015% maker per side, or about 0.09% round trip if you take both sides and 0.03% if you make both sides, compared with about 1.6% on Kraken. That is why a 1-minute scalping backtest was queued; it has not been run on real data yet, so this is not a claim that scalping works. The 8no0x8 post claiming 174 trades per hour on Hyperliquid was judged hype (dashboard clock "Nov 30," trade-count mismatch, truncated wallet not found). Hyperliquid's terms restrict US users, so any result is research only.
- **Evidence:** `references/2026-12-04-linked-articles-audit.md`; `strategies/low-fee-scalping.md`; `backtests/2026-12-04-lowfee-scalping/`; `decisions.md` (4:22 PM MST, Dec 4, 2026)

### C-06

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, about 4:35 PM MST (audit filed; logged 4:35 PM MST)
- **Category:** Claims we checked
- **Synopsis:** Of the 13 articles and X posts the Owner linked, no "bot made thousands" claim held up as a verified bot recipe. Two sets of trader wallets were real. Dan1ro0's Polymarket account exists; the "+$475,961" headline matches gross trade P&L ($475,159 at the post date), but Polymarket's own net economic P&L was $317,649 then, with $349,722 in fees paid, and about 59% of the then-current net came from rebates. The Kalman rule itself is unverified and is in the queued scalping test. 0xGull's four named Hyperliquid traders exist and match the post's size claims; his own bot result is unverified. Both 8no0x8 performance posts were judged hype.
- **Evidence:** `references/2026-12-04-linked-articles-audit.md`; `decisions.md` (4:35 PM MST, Dec 4, 2026)

### C-07

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 6:35 PM MST (the Owner approved the four-mood test)
- **Category:** Market moods / regime switching
- **Synopsis:** The "quant prompt" the Owner shared is useful as a testing and safety framework: its exam matches the team's existing gate (holdout, enough trades, costs, a coded kill switch). That is not an edge by itself. The untested trading piece — switching among calm, ranging, nervous, and free-fall moods — was queued after the scalping test and has not been pre-registered or run.
- **Evidence:** `strategies/four-mood-regime.md`; `decisions.md` (6:35 PM MST, Dec 4, 2026)

### C-08

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:30 PM MST (the Owner approved all four extra phi designs)
- **Category:** Golden ratio / D. Winter phi
- **Synopsis:** D. Winter's phi, or golden-ratio, idea can be tested in more than one way, so one failed setup should not close the book. Round 2 tested one version: flags when the two strongest price cycles are about 1.618 apart, then buys in the direction those cycles point, on 4-hour, daily, and weekly bars, checked against fake ratios. Four more designs are queued and have not been run: PHI-TIME (turns at phi-spaced times after a major high or low), PHI-SWING (phi spacing between swings), PHI-CONFLUENCE (the Round 2 flag plus 0.618 and 1.618 price levels), and PHI-NEST (cycles agreeing on several timeframes at once). See also [C-20](#c-20) for the Round 2 outcome.
- **Evidence:** `backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md`; `decisions.md` (9:30 PM MST, Dec 4, 2026); `RULES.md` (mission: test each method in more than one way)

### C-09

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:33 PM MST (the Owner: a backtest would be cheating, so track forward on paper from today)
- **Category:** Whale / who's-buying
- **Synopsis:** A historical backtest of "follow the smart wallets" would cheat, because old wallet labels are mostly applied after the fact, once it is already known who turned out to be smart. These ideas are tracked forward-only on paper from Dec 4, 2026: exchange net flows, wallet lineage, Hyperliquid top traders, and Whale Alert posts, plus the already-specified Round 2 B1 and B3 forward protocols. No real trades. As of 9:45 PM MST the daily log file had not yet appeared in the brain.
- **Evidence:** `decisions.md` (9:33 PM MST, Dec 4, 2026); `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md`

### C-10

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:33 PM MST
- **Category:** Pulse / volume buying
- **Synopsis:** Unlike whale labels, the pulse ideas can be backtested properly on free data. The Owner approved backtesting all four: PULSE-VOLSPIKE (volume many times typical while price holds), PULSE-TAKER (Coinbase taker buy/sell imbalance), PULSE-QUIETLOUD (quiet volume then a joint jump in volume and price), and PULSE-DIVERGE (a new price low without matching sell volume). They are queued after the four extra phi designs. Round 2 already tested a simpler candle-burst version; see [C-20](#c-20) and [C-21](#c-21).
- **Evidence:** `decisions.md` (9:33 PM MST, Dec 4, 2026)

### C-11

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (built up through the day as the Owner set the rules)
- **Category:** Standing rules
- **Synopsis:** Free data sources only, unless the Owner OKs a paid one (good paid options can be flagged with the price). The standing backtest window is ten years, Jan 1, 2017 through Jan 1, 2027, and it extends daily until that end date; reports also keep a 2022–2027 slice and a 2026-only slice; only the Owner changes the window. Recurring buys (monthly and biweekly) are the standard format going forward, with lump-sum buy-and-hold as a benchmark. Nothing goes live, and no real trades or fund moves happen, without the Owner's own approval.
- **Evidence:** `RULES.md`; `decisions.md`; `parameters.md`

### C-12

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (methods ledger as of that date; ten-year lookback 1:41 PM MST; Round 2 holdout 9:42 PM MST)
- **Category:** How we test
- **Synopsis:** Nothing we have tested has passed the official holdout gate, and nothing has passed the full "works" bar (holdout, 100+ trades, t>3, cost and 2×-fee hurdles, Holm/DSR/PBO, walk-forward, and 30 days of paper). The methods ledger at 7:56 PM MST on Dec 4, 2026 still reads 48 methods: 0 works, 24 doesn't, 24 not enough data. "Works" means that full bar, not a profitable lookback or a single holdout pass. A big ten-year lump-sum gain is the market rising, not a passed method.
- **Evidence:** `dashboard/what-works.md`; `methods.md`; `backtests/lookback-2026/ten-year/results.md`; `backtests/lookback-2026/ten-year/dca/results.md`; `backtests/round2-2026-12/results.md`; `RULES.md` (validation bar)

### C-13

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (five-year DCA 12:52 PM MST; confirmed on the ten-year window)
- **Category:** Recurring buys and buy-and-hold
- **Synopsis:** Day and time of recurring buys did not matter in a way we could measure. On the five-year three-coin basket, monthly buys made $47.79, the 1st-and-15th plan made $50.06, popular calendar B1 made $51.62, B2 made $51.76, and the random-day plan made $43.18 — all within about $10. The ten-year holdout also found no schedule beating random days or the controls after the Holm correction (p = 1.0). One older footnote: in 2017–2021, B2 on Ethereum beat random timing (Holm p = 0.015) but still trailed monthly buys and did not repeat on the later holdout.
- **Evidence:** `backtests/lookback-2026/dca/results.md`; `backtests/lookback-2026/ten-year/dca/results.md`; `strategies/recurring-buys-dca.md`

### C-14

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (the Owner at 1:25 PM MST on Solana's real start; ten-year reports the same day)
- **Category:** Data
- **Synopsis:** Coins are tested from their real first listing on the venues we use, with no made-up earlier prices. Solana's Coinbase line starts June 17, 2021, so it is not a fair ten-year race. A 2026 list of coins also flatters the early years (survivorship), because coins that later died are missing from the old stretch. 2017–2019 in Round 2 is a thin universe (4 to 8 coins).
- **Evidence:** `backtests/lookback-2026/ten-year/dca/results.md` (asset starts); `backtests/round2-2026-12/results.md` (disclosures); `RULES.md`; `decisions.md` (1:25 PM MST, Dec 4, 2026)

### C-15

- **Status:** CURRENT
- **Date reached:** Dec 3–4, 2026
- **Category:** Dec 3 screens / Other
- **Synopsis:** A pre-registered batch of popular screens (Batch 07) all failed at the Kraken cost and at a 0.70% cost floor: stablecoin-supply growth, Coinbase premium, cross-section momentum, Fear & Greed extreme fear, 15-minute reversal after taker flow, MSTR Monday filings, ETH/BTC rotation, a Solana liquidation proxy, hash ribbons, and Solana DEX volume. All three overseers rejected them for trading, and those holdouts are used up. Related earlier tests also missed, including Fibonacci retracements, round-number levels, hour-of-day directional entry, and quiet-volatility breakouts. Details and measured numbers live in the [inventory](#appendix-c-everything-we-know-inventory) and in `dashboard/what-works.md`.
- **Evidence:** `dashboard/what-works.md` (Batch 07 section); `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md`; the `backtests/2026-12-03-*/` folders

### C-16

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 11:50 AM MST (first lookback; still true)
- **Category:** Options
- **Synopsis:** Options backtesting is on hold. Deribit's terms bar US residents, and we have not found a free US-allowed options history. Databento is paid and would need the Owner's OK.
- **Evidence:** `decisions.md`; `backtests/lookback-2026/terms/DERIBIT-TERMS-CHECK-2026-12-04.md`; earlier findings page in Appendix A

### C-17

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 12:07 PM MST (the Owner t120u)
- **Category:** Focus
- **Synopsis:** The brain focuses on the crypto market itself. Crypto ETFs and crypto stocks (for example IBIT, MSTR, COIN) are context or signals for crypto, not things to trade or backtest as targets.
- **Evidence:** `RULES.md` (Focus); `decisions.md` (12:07 PM MST, Dec 4, 2026)

### C-18

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (terms flag in the morning; quarantine logged 12:52 PM MST)
- **Category:** Data
- **Synopsis:** Coin Metrics community-API data is quarantined and is not used in any cost or verdict. Round 2's Coin Metrics idea (B2) was dropped. Nothing in that archive was deleted; restore notes are in the quarantine manifest.
- **Evidence:** `backtests/PREREG-LOG.md` (12:52 PM MST, Dec 4, 2026); `quarantine/2026-12-04-coinmetrics/MANIFEST.md`; `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md`

### C-19

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (brain setup, the Owner t96u, and the later live-phase note at 12:40 PM MST)
- **Category:** Standing rules
- **Synopsis:** This phase is research only. Lead Brain (CFO) heads the crypto team. Brain Architect oversees the brains. There is no trader bot until a method passes testing and the Owner gives his own go-ahead. If the brain ever goes live, it keeps the same rules and still logs every trade as research.
- **Evidence:** `HOME.md`; `RULES.md`; `decisions.md`

### C-20

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:42 PM MST (Round 2 chain finished; `results.md` filed)
- **Category:** Golden ratio / phi, Fibonacci, Pulse
- **Synopsis:** Round 2 finished its official holdout at 9:42 PM MST. Every historical variant failed the official gates on both the training stretch (Block A) and the holdout (Block B). Block B is information-only because that stretch had already been seen, and a 2026 coin list inflates early years, so this is not a clean "doesn't work forever" stamp — but it is also not a pass. Weekly phi (W-1w) made a little money in both stretches (train +$19.91 on 17 trades; holdout +$31.10 on 15 trades) but had far too few trades to trust. Daily pulse (P-1d) made $194.47 in training and then lost $137.26 on the holdout, and it failed when fees were doubled. The faster 4-hour books lost hundreds of dollars per $1,000. The four other phi designs and four other pulse designs remain queued and untested.
- **Evidence:** `backtests/round2-2026-12/results.md`; `backtests/round2-2026-12/results-train-report.md`; `backtests/round2-2026-12/run-logs/chain.log`

### C-21

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 12:41 PM MST (the Owner t129)
- **Category:** Pulse / volume buying
- **Synopsis:** Pulse may be tested as a buy (entry) signal in backtests only. Paper or live use, and any change to the outside-backtests veto-only rule, needs the Owner's later OK.
- **Evidence:** `decisions.md` (12:41 PM MST, Dec 4, 2026); `backtests/round2-2026-12/variants/VARIANT-P-pulse.md`

### C-22

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026 (M1 and M2 at 12:37 PM MST; C3 added at 1:03 PM MST)
- **Category:** Recurring buys and buy-and-hold
- **Synopsis:** The three fixed controls are monthly buys on the 1st (M1), buys on the 1st and the 15th (M2), and lump-sum buy-and-hold (C3). Every other schedule is measured against these three, not treated as a new default. The full set of tested calendars, including B1, B1u, B2, and C0, plus the weekly and biweekly trading rules, is in [Controls: what $1,000 turned into](#controls-what-1000-turned-into).
- **Evidence:** `strategies/recurring-buys-dca.md`; `decisions.md`; `backtests/lookback-2026/ten-year/dca/results.md`

### C-23

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:33 PM MST, then updated in this page at 9:45 PM MST after Round 2 finished
- **Category:** Queue
- **Synopsis:** Agreed order: Round 2, then low-fee scalping, then four-mood, then the four extra phi designs, then the four extra pulse designs. The Backtester may reorder for computer time. Whale ideas stay forward-only. As of 9:45 PM MST, Round 2 is done. Scalping data is pulled and locked, and it is still waiting on Overseer 3 and Lead Brain clearance before it can run.
- **Evidence:** `decisions.md` (9:33 PM MST, Dec 4, 2026); `backtests/round2-2026-12/results.md`; `backtests/PREREG-LOG.md` (scalping rows at 9:36 PM MST)

### C-24

- **Status:** CURRENT
- **Date reached:** Recorded in the methods ledger as of Dec 4, 2026 (Mountain Time)
- **Category:** Timing
- **Synopsis:** The CME weekend-gap idea does not hold up. The gap-fill rule lost to a mirror-level placebo, and the weekend gap itself ended when CME went 24/7 on May 29, 2026.
- **Evidence:** `dashboard/what-works.md` (Timing / CME weekend gap)

### C-25

- **Status:** CURRENT
- **Date reached:** Dec 3–4, 2026 (research and overseer reviews; ledger as of Dec 4)
- **Category:** Whale / who's-buying
- **Synopsis:** Every measured follow-the-wallet test in the research lost money out of sample. The best controlled "follow unique buyers" test lost money in all 32 out-of-sample configurations. X posts about "Grok + smart wallets" described simulated sessions and did not include trade logs. That is separate from, and consistent with, [C-09](#c-09): we do not backtest hindsight-labeled "smart" wallets.
- **Evidence:** `dashboard/what-works.md` (Smart-money copying; Unique-wallet growth; X 'Grok + smart wallets' posts)

### C-26

- **Status:** CURRENT
- **Date reached:** Dec 3–4, 2026
- **Category:** Timing
- **Synopsis:** Overseers kept a no-entry window around NFP, FOMC, and CPI as a risk veto only. It is not an entry rule. A "fade the news" version failed its pre-registered holdout (7 trades, win rate 14.3%, return −4.38%, holdout miss; that row used a legacy fee sensitivity). Dec 9, 2026 is a no-entry day for all paper methods until the FOMC release time is verified from an official Federal Reserve source.
- **Evidence:** `dashboard/what-works.md` (FOMC / CPI / NFP and fade); `RULES.md` (9 Dec 2026 no-entry day); `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md`

### C-27

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:51 PM MST (America/Denver). The Owner told Brain Architect (CEO) at 9:50–9:51 PM MST; Brain Architect logged it immediately.
- **Category:** Standing rules / Sources
- **Synopsis:** When a new strategy idea is judged worth testing, it goes on [`references/SOURCES.md`](references/SOURCES.md) first, with the original link, who posted it, the date, and a plain-words gist. Only then does it get a prereg, a backtest, or paper tracking. No idea gets tested without a sources entry. This includes day-trader methods. The Owner also asked that the original articles and videos be easy to pull up with a short gist — including pulse ("heartbeat of the market"), whale ideas, and D. Winter's phi talk. The sources page already uses a template and lists gaps: the exact D. Winter video the Owner remembers is not on file (the closest recorded talk we have is the 2014 FractalWAVE video and the essay at goldenmean.info/stockmkt); the four-mood "quant prompt" is saved only as an image, with no link, author, or date.
- **Evidence:** Brain Architect's session (`in=[agent-id]`), 9:50:33–9:51:33 PM MST and 9:55:10–9:55:17 PM MST on Dec 4, 2026; `decisions.md` (9:51 PM MST, Dec 4, 2026, t143u); `RULES.md` (Sources first: "A new strategy idea that's judged worth testing goes on `references/SOURCES.md` first, with its original link, who posted it, and a plain-words gist. Only then does it get a prereg, a backtest or paper tracking. No idea gets tested without a sources entry."); `references/SOURCES.md` (including the Missing sources section)

### C-28

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 9:46–9:47 PM MST (America/Denver). The Owner asked Brain Architect to write down the findings layout he had just worked out with Lead Brain.
- **Category:** Standing rules / Findings
- **Synopsis:** The findings page is a living record, sorted by type of strategy, with best-to-worst rankings in plain words, the newest charts in each category, a running conclusions list, and an archive of earlier graphs kept by type — not dumped into one bulk folder — each group with a short note and an index. That is already how this page is organized. It is now a standing rule, not only a one-time cleanup.
- **Evidence:** Brain Architect's session (`in=[agent-id]`), 9:46:50–9:47:19 PM MST on Dec 4, 2026; `decisions.md` (9:46 PM MST, Dec 4, 2026); `RULES.md` (Findings and chart archive); this page and [`findings/archive/INDEX.md`](findings/archive/INDEX.md)

### C-29

- **Status:** CURRENT
- **Date reached:** Dec 4, 2026, 10:20 PM MST (America/Denver)
- **Category:** Fast scalping / low-fee exchanges
- **Synopsis:** Lots of tiny 1–15 minute trades lost money on Bitcoin, Ethereum and Solana, even at Hyperliquid's cheapest maker fee (0.015% per side). All 126 variants were negative after fees in both training and the holdout. The best edge before fees was only about 1–3 hundredths of a percent per trade, which is smaller than even the cheapest fee. Posts like "174 trades an hour" don't hold up on ten years of 1-minute data. Research only.
- **Evidence:** `backtests/2026-12-04-lowfee-scalping/results-summary.md` (sha 1a652986…); PREREG-LOG COMPLETION row, Dec 4, 2026

---

## Scoreboard

Status key:

- **WORKED** — made money and passed the official holdout gate (nothing has this status yet)
- **FAILED** — finished testing and did not pass; usually also lost money after fees
- **MIXED** — made money in some windows (especially the long bull market) but not in others, or did not beat a simple control in a way we can trust
- **RUNNING** — a test is in progress
- **QUEUED** — approved, waiting in line
- **FORWARD-ONLY** — we will only track it from today forward, because a backtest would cheat
- **INFO-ONLY** — we may look at the number, but it is not allowed to count as a pass (the idea or the time window was already seen)

All dollar figures are net per $1,000 after Kraken fees, unless a cell says otherwise. Round 2 training numbers are from Block A only (through Jan 1, 2024, 5:00 PM UTC), not a finished ten-year book.

| Category | Strategy | Status | Ten-year result per $1,000 after Kraken fees | Holdout result (from Jan 1, 2024) | Note |
|---|---|---|---|---|---|
| Recurring buys | Monthly on the 1st (M1) | MIXED | BTC +$4,463.29; ETH +$5,659.16; BTC+ETH +$5,061.22 | BTC −$331.72; ETH −$405.99; BTC+ETH −$368.86 | Control. Made money over ten years because the market rose. Did not pass the holdout gate. |
| Recurring buys | 1st and 15th (M2) | MIXED | BTC +$4,458.77; ETH +$5,305.83; BTC+ETH +$4,882.30 | BTC −$333.26; ETH −$410.04; BTC+ETH −$371.65 | Control. Almost the same as M1. |
| Recurring buys | Lump-sum buy-and-hold (C3) | MIXED | BTC +$51,091.67; ETH +$179,569.79; BTC+ETH +$115,330.73 | BTC +$181.60; ETH −$338.69; BTC+ETH −$78.54 | Control. Best long-run dollars if you bought on Jan 1, 2017. Start date matters a lot. |
| Recurring buys | Popular timing, every other Friday 1 AM MST (B1) | MIXED | BTC +$4,293.33; ETH +$4,724.62; BTC+ETH +$4,508.98 | BTC −$330.82; ETH −$412.65; BTC+ETH −$371.73 | No meaningful edge over M1 or over random days. Holm p = 1.0 on the holdout. |
| Recurring buys | Popular timing, Sun 5 PM + Fri 1 AM MST (B2) | MIXED | BTC +$4,350.55; ETH +$4,994.66; BTC+ETH +$4,672.60 | BTC −$332.04; ETH −$410.55; BTC+ETH −$371.30 | In 2017–2021, B2 on ETH beat random timing (Holm p = 0.015) but still trailed monthly buys and did not pass the later holdout. |
| Recurring buys | Random-day plan (C0) | MIXED | BTC +$4,277.54; ETH +$4,896.77; BTC+ETH +$4,587.16 | BTC −$333.67; ETH −$412.62; BTC+ETH −$373.15 | Noise reference. Lands in the same band as M1, B1, and B2. |
| Active trading | Trend-and-momentum, long and short (S1) | FAILED | −$990.06 (1,414 trades) | −$988.87 (FAIL; Holm p = 1.0) | Almost wiped the $1,000. In 2026 it was −$985.51 after fees, but +$248.42 with fees turned off. |
| Active trading | Cross-section momentum, weekly (S2) | FAILED | −$318.47 (768 trades) | −$231.94 (FAIL; Holm p = 1.0) | Trades less often than S1, so it lost less. Almost no trades before late 2021. |
| Active trading | S1 short-only (V1) | FAILED | −$988.31 | −$985.28 (FAIL; Holm p = 1.0) | Looks good before fees in some windows (five-year gross +$1,472.38) and dies after costs. Short-only choice already saw later data. |
| Active trading | S1, skip small targets (V2) | FAILED | −$936.52 | −$936.10 (FAIL; Holm p = 1.0) | Skips trades where the target is smaller than 3× the fee. Still a loss. |
| Active trading | S1, wider target, longer hold (V3) | FAILED | −$990.02 | −$988.02 (FAIL; Holm p = 1.0) | Huge gross profit in one view, almost a total loss after fees. |
| Active trading | S1, fee cap (V4) | FAILED | −$840.20 | −$840.13 (FAIL; Holm p = 1.0) | Caps trade size so the fee is at most 0.1% of the account. Still a loss. |
| Active trading | S2, ranked every other Sunday (V5) | FAILED | −$147.95 (418 trades) | −$156.60 (FAIL; Holm p = 1.0) | Least-bad active rule. At maker fees (a what-if, not the main row) the ten-year result was −$16.89; five-year maker was −$3.10. |
| Active trading | Short-only plus skip small targets (V6) | FAILED | −$936.45 | −$932.08 (FAIL; Holm p = 1.0) | Combines V1 and V2. Short-only choice already saw later data. |
| Golden ratio / phi | Winter phi on 4-hour bars (W-4h) | FAILED | Descriptive full span (A+B, not a pass): −$867.61. Train: −$447.09 (313 trades) | −$420.52 (303 trades). FAIL; Holm p = 1.0. Label: INFO-ONLY (Block B already seen) | Official gates failed on train and holdout. |
| Golden ratio / phi | Winter phi on daily bars (W-1d) | FAILED | Descriptive full span (A+B, not a pass): −$85.69. Train: −$35.06 (55 trades) | −$50.63 (60 trades). FAIL; underpowered. Label: INFO-ONLY | Too few trades to trust. Gates failed. |
| Golden ratio / phi | Winter phi on weekly bars (W-1w) | FAILED | Descriptive full span (A+B, not a pass): +$51.01. Train: +$19.91 (17 trades) | +$31.10 (15 trades). FAIL; underpowered. Label: INFO-ONLY on holdout (train was SCREEN) | Small gains, far too few trades, gates failed. Not a pass. |
| Golden ratio / phi | Turns at phi-spaced times (PHI-TIME) | QUEUED | — | — | A different way to test phi. After scalping and four-mood. Needs its own write-up and two-key clearance. |
| Golden ratio / phi | Phi spacing between swings (PHI-SWING) | QUEUED | — | — | Time and size between highs and lows. Same queue and clearance. |
| Golden ratio / phi | Phi flag plus 0.618 / 1.618 price levels (PHI-CONFLUENCE) | QUEUED | — | — | Combines the round-2 phi flag with Fibonacci price levels. |
| Golden ratio / phi | Nested phi cycles on several timeframes (PHI-NEST) | QUEUED | — | — | 4-hour, daily, and weekly cycles agreeing at once. |
| Fibonacci | 61.8% retracement bounce, 4-hour (F-4h) | FAILED | Descriptive full span (A+B, not a pass): −$1,689.16. Train: −$795.92 (950 trades) | −$893.24 (786 trades). FAIL; Holm p = 1.0. Label: INFO-ONLY | Official gates failed on train and holdout. |
| Fibonacci | 61.8% retracement bounce, daily (F-1d) | FAILED | Descriptive full span (A+B, not a pass): −$236.81. Train: −$123.07 (146 trades) | −$113.74 (159 trades). FAIL; underpowered. Label: INFO-ONLY | Gates failed. |
| Fibonacci | 61.8% retracement bounce, weekly (F-1w) | FAILED | Descriptive full span (A+B, not a pass): −$11.97. Train: −$10.46 (12 trades) | −$1.51 (20 trades). FAIL; underpowered. Label: INFO-ONLY | Only 12–20 trades. Gates failed. |
| Pulse | Volume-and-range burst, 4-hour (P-4h) | FAILED | Descriptive full span (A+B, not a pass): −$1,791.66. Train: −$902.17 (1,788 trades) | −$889.49 (1,337 trades). FAIL. Label: INFO-ONLY on holdout (train was SCREEN) | Candle-proxy pulse. Gates failed. Backtest only. |
| Pulse | Volume-and-range burst, daily (P-1d) | FAILED | Descriptive full span (A+B, not a pass): +$57.21. Train: +$194.47 (334 trades) | −$137.26 (221 trades). FAIL; at-risk. Label: INFO-ONLY on holdout (train was SCREEN) | Training profit did not repeat on the holdout and failed 2× fees. Backtest only. |
| Pulse | Pulse as a skip filter on S1 (P-veto) | FAILED | Train: filter failed | Holdout: filter failed (2,615 vetoed). Label: INFO-ONLY, research-only, signal-level | Skip-only. It did not remove the worse S1 trades. Dollar totals on this row are not a $1,000 book. |
| Pulse | Volume spike while price holds (PULSE-VOLSPIKE) | QUEUED | — | — | After the four queued phi designs. Needs write-up and two-key clearance. |
| Pulse | Coinbase taker buy/sell imbalance (PULSE-TAKER) | QUEUED | — | — | Uses the public trade feed's buy/sell tags. |
| Pulse | Quiet then loud (PULSE-QUIETLOUD) | QUEUED | — | — | Shrinking volume, then volume and price jump together. |
| Pulse | Volume divergence (PULSE-DIVERGE) | QUEUED | — | — | A new price low without matching sell volume. |
| Whales | Kraken taker imbalance on BTC/ETH/SOL (round-2 B1) | FORWARD-ONLY | Not a backtest | Paper tracking, not a holdout backtest | Historical Kraken trade history is too large to rebuild honestly for 2022–2025. |
| Whales | Smart-wallet filter (round-2 B3) | FORWARD-ONLY | Not a backtest | Paper tracking, not a holdout backtest | Flagged underpowered. Coin Metrics (round-2 B2) was dropped after a terms check. |
| Whales | Exchange net flows (BTC/ETH public chain) | FORWARD-ONLY | Not a backtest | Paper log starting Dec 4, 2026 | Approved Dec 4, 2026, 9:33 PM MST. A backtest would cheat with hindsight labels. |
| Whales | Wallet lineage | FORWARD-ONLY | Not a backtest | Paper log starting Dec 4, 2026 | Wallets with a long record of buying near lows, watched from today forward. |
| Whales | Hyperliquid top traders | FORWARD-ONLY | Not a backtest | Paper log starting Dec 4, 2026 | Public positions. Research only: Hyperliquid restricts US users. |
| Whales | Whale Alert posts on X | FORWARD-ONLY | Not a backtest | Paper log starting Dec 4, 2026 | Timed against what the price did next, scored later. |
| Scalping | Low-fee 1-minute scalping (42 variants per coin) | QUEUED | — | — | Data pull finished Dec 4, 2026, 8:58 PM MST. Still needs Overseer 3 and Lead Brain clearance. Research only (US restriction). |
| Market moods | Four-mood regime switching | QUEUED | — | — | Calm / ranging / nervous / free fall. After scalping. No prereg file found yet. |
| Recurring buys | Weekly recurring buy by weekday (WEEKLY-DOW, M-0123) | MIXED | Ten-year pooled net, $1,000 per coin (BTC+ETH+SOL): Sunday weekly +$9,605.85, still behind M1 +$10,361.21 (see the Dec 6 addendum). | Pooled weekly plans about −$1,208 to −$1,212; M1 −$1,201.49. All 7 weekdays FAIL vs M1 (Holm p = 1.0). INFO-ONLY holdout. | Added Dec 6, 2026. No weekday beat M1. [results](backtests/2026-12-05-weekly-dow/results/results.md); [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md). |
| Active trading | Gross-positive six vs controls (GROSS-SIX, M-0124) | INFO-ONLY | Descriptive only; no official verdict. After Kraken fees, S1 / V3 full-window about −99%; S2 −31.66% (GROSS +16.55%). None of 12 books met the information-only bar. | After Kraken fees, S1 −98.89%, S2 −22.98%, V3 −98.80% (GROSS rows were often still positive). | Added Dec 6, 2026. [results](backtests/2026-12-05-gross-six/results.md); [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md). |
| Golden ratio / phi | WINTER-2 (10 variants; M-0009, M-0010, M-0027, M-0028, M-0029) | FAILED | 0 of 10 passed. 8 FAIL; 2 too few trades for a verdict. | RANK-TOP3 −51.05% (t = −3.19); RANK-TOP5 −64.71% (t = −3.49). Monthly-buy variants about −44% to −46%, close to M1. | Added Dec 6, 2026. Overseer 3 accepted the results as filed. [results](backtests/2026-12-05-winter-2/results.md). |
| Shorting, futures and bets | Shorts allowed (SA, M-0078) | FAILED | 0 of 20 passed. Train: 14 FAIL, 6 too few trades. After Kraken fees, most books lost heavily (S1 −98.87%); daily pulse +3.51% still failed the gates. | 18 FAIL, 2 too few trades. Daily pulse −6.39%; V5 long-short −19.10%. | Added Dec 6, 2026. RUN COMPLETE sha ea3e154b. Overseer 3 accepted the results as filed. [results](backtests/2026-12-05-shorts-futures-set/results/SA/results.md); [M-0078](methods/M-0078-shorts-allowed.md). |
| Shorting, futures and bets | Funding carry (FC, M-0079) | RUNNING | Official run still going. | Official holdout has not run yet. | Results expected around 4:00 AM MST (America/Denver) on Dec 7, 2026. [M-0079](methods/M-0079-funding-carry.md). |

---

## Recurring buys and buy-and-hold

### What it is

Instead of picking a moment to jump in and out, these plans just buy and hold.

- **M1:** buy a fixed slice on the 1st of each month.
- **M2:** buy on the 1st and the 15th.
- **C3:** buy the whole $1,000 on day one and hold (lump-sum).
- **B1 / B2:** two popular calendars (every other Friday at 1 AM MST; and every other week Sunday 5 PM MST plus Friday 1 AM MST).
- **C0:** a random-day plan (every other Wednesday, 1:00 PM UTC), used as a noise reference.

M1, M2, and C3 are the fixed controls. Everything else is measured against them. Coins tested: Bitcoin, Ethereum, Solana, a Bitcoin-plus-Ethereum mix, and a three-coin basket (the three-coin basket and Solana start June 17, 2021).

### What we found

Worked best: lump-sum Ethereum (C3 ETH), which made $179,570 per $1,000 over ten years after fees. Second best: lump-sum Bitcoin-plus-Ethereum, which made $115,331. Third: lump-sum Bitcoin, which made $51,092. Monthly and twice-a-month plans made money too, but much less (monthly Ethereum $5,659; monthly Bitcoin-plus-Ethereum $5,061; monthly Bitcoin $4,463). Popular and random days were nearly the same as the monthly plans.

That ranking is almost entirely about when you started. Over five years starting Jan 1, 2022 (near the late-2021 top), lump-sum of the three-coin basket lost $375.86, while monthly buys of that basket made $47.79 and the 1st-and-15th plan made $50.06. Popular timing B1 made $51.62, B2 made $51.76, and the random plan made $43.18 — all within about $10 of each other. In 2026 alone, monthly buys of the basket lost $277.93 and lump-sum lost $458.35. In 2023, a strong up year, lump-sum of the basket made $3,900.03 and monthly buys made $1,545.70.

No timing schedule passed the holdout gate (Holm-adjusted p = 1.0 versus random days and versus the controls). The full set of end values — every tested calendar, plus the weekly and biweekly trading rules, for ten years, five years, 2026, and the holdout — is in [Controls: what $1,000 turned into](#controls-what-1000-turned-into). One older stretch is worth a footnote, not a pass: in 2017–2021, B2 on Ethereum beat random timing (Holm p = 0.015) but still trailed monthly buys, and it did not repeat on the later holdout.

![Lump-sum versus monthly buys, ten-year window after Kraken fees. Same chart as in Big picture. Data: Jan 1, 2017 through Dec 4, 2026; $1,000; Coinbase prices; Kraken taker fees. Chart made Dec 4, 2026, 2:13 PM MST.](findings/recurring-buys/charts/controls_C3_M1_M2_ten_year.png)

![Recurring-buy schedules versus the controls. Data: ten-year Bitcoin and Bitcoin-plus-Ethereum from Jan 1, 2017; the three-coin basket from Jan 1, 2022; and 2026 only. Kraken taker fees. The monthly, twice-a-month, popular, and random lines sit almost on top of each other. Chart made Dec 4, 2026, 1:40 PM MST, from the ten-year DCA run.](findings/recurring-buys/charts/dca-schedules-overlay.png)

Timing heatmaps (these were used to pick "best" days on the earlier training stretch only, so they are not proof): [Bitcoin](findings/recurring-buys/charts/heatmap_block_A_BTC.png), [Ethereum](findings/recurring-buys/charts/heatmap_block_A_ETH.png), [Bitcoin-plus-Ethereum](findings/recurring-buys/charts/heatmap_block_A_basket_btceth.png), [Solana](findings/recurring-buys/charts/heatmap_block_A_SOL.png), [three-coin basket](findings/recurring-buys/charts/heatmap_block_A_basket.png). Data: Block A of the ten-year run (Jan 1, 2017 through Jan 1, 2024, 10:00 AM MST).

##### Added Dec 6, 2026, afternoon MST

Weekly-by-weekday controls (WEEKLY-DOW) finished on Dec 5. This hasn't shown a weekday edge so far: all seven weekdays failed the gates versus monthly buys, and none beat M1 on the pooled Kraken row. Details and the Rising / Sideways / Falling split are in [Later finished tests](#later-finished-tests-added-dec-6-2026-afternoon-mst). Result file: [backtests/2026-12-05-weekly-dow/results/results.md](backtests/2026-12-05-weekly-dow/results/results.md). Method page: [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md).

### Still testing / ideas

No new recurring-buy designs are in the queue. These three controls stay the benchmark for later tests. The Owner may still bring other calendars.

### Files

- `backtests/lookback-2026/ten-year/dca/results.md` (main ten-year numbers)
- `backtests/lookback-2026/ten-year/results.md` (lump-sum table)
- `backtests/lookback-2026/dca/results.md` (five-year numbers)
- `strategies/recurring-buys-dca.md`
- Current charts: `findings/recurring-buys/charts/`
- Older five-year charts: [archive/recurring-buys/five-year-dca-2026-12-04](findings/archive/recurring-buys/five-year-dca-2026-12-04/README.md)
- [backtests/2026-12-05-weekly-dow/results/results.md](backtests/2026-12-05-weekly-dow/results/results.md) (weekly-by-weekday controls, added Dec 6, 2026)

---

## Active trading rules

### What it is

These rules try to get in and out, instead of just buying on a calendar.

- **S1:** a trend-and-momentum rule that can go long or short (it looks at a breakout band and a moving average, with a stop and a target based on how jumpy the price has been).
- **S2:** each week, buy the coins that have been strongest relative to the others, and hold them with a volatility stop.
- **V1–V6:** tweaks on those two ideas (short-only, skip trades that cannot cover fees, wider targets, a fee cap, ranking every other week, and a short-only plus skip-small-targets mix).

Sizing is the same standing block used across these tests: start $1,000, risk 0.5% of the account from the stop, never more than 1× the account in the market, a 2% daily loss stop, at most 5 open trades, and a $10 minimum trade size on Kraken.

### What we found

Worked best (meaning least bad): V5, the biweekly version of S2, which lost $148 per $1,000 over ten years after Kraken fees. Second: S2, which lost $318. Then V4 lost $840; V6 lost $936; V2 lost $937; V1 lost $988; V3 lost $990; and S1 lost $990.

Fees are the main killer, not the starting account size. In 2026, on a fresh $1,000, S1 lost $985.51 after fees but made $248.42 when fees were turned off. Over five years, V1 (short-only) made $1,472.38 before fees (a strong-looking gross number) and lost $987.09 after Kraken fees. Fewer trades lost less: V5 took 418 trades over ten years, versus 1,414 for S1.

S2 and V5 barely traded before late 2021, because the rule only ranks when enough coins have a year of history. That is why those lines stay flat on the left side of the charts.

All eight failed the holdout gate (Holm-adjusted p = 1.0). The holdout stretch had already been seen in the five-year run, so those holdout numbers are contaminated and cannot count as a clean pass anyway.

![All eight active rules versus buy-and-hold, three start dates, Kraken taker fees, data through Dec 4, 2026. Chart made Dec 4, 2026, 1:33 PM MST.](findings/active-trading/charts/overlay.png)

![V5 (biweekly S2), the least-bad active rule. The main line is after Kraken taker fees; the upper dotted line is the same rule with fees turned off. Data: ten-year window, $1,000 start, through Dec 4, 2026. Chart made Dec 4, 2026, 1:33 PM MST.](findings/active-trading/charts/V5_S2_biweekly.png)

Individual ten-year charts for the other rules: [S1](findings/active-trading/charts/S1_combined.png), [S2](findings/active-trading/charts/S2_J1K1_stop2ATR.png), [V1](findings/active-trading/charts/V1_S1_short_only.png), [V2](findings/active-trading/charts/V2_S1_min_move_3x.png), [V3](findings/active-trading/charts/V3_S1_wide_slow.png), [V4](findings/active-trading/charts/V4_S1_fee_cap_0.1pct.png), [V6](findings/active-trading/charts/V6_S1_short_only_min_move_3x.png).

### Still testing / ideas

These eight are finished for this window (interim until Jan 1, 2027). Later tests may reuse S1 or S2 as a baseline (the four-mood test plans to try its filter on S1/S2). No new S1/S2 variants are in the queue.

### Files

- `backtests/lookback-2026/ten-year/results.md`
- `backtests/lookback-2026/five-year/results.md`
- `backtests/lookback-2026/results.md` (one-year / 2026 slice)
- Current charts: `findings/active-trading/charts/`
- Older charts: [five-year-S1-S2](findings/archive/active-trading/five-year-S1-S2/README.md), [fee-aware five-year](findings/archive/active-trading/fee-aware-five-year-2026-12-04/README.md), [one-year S1/S2](findings/archive/active-trading/one-year-S1-S2-2026-12-04/README.md)

---

## Golden ratio / D. Winter phi

### What it is

The golden ratio, often written as phi, is about 1.618. D. Winter's material uses it in more than one way, so we should not write the idea off from a single test.

Round 2 tests only one version (W-4h, W-1d, W-1w): it looks at the two strongest price cycles and flags times when those cycles are about 1.618 apart, then buys in the direction those cycles point, on 4-hour, daily, and weekly charts. It is checked against fake ratios (a placebo) so a random ratio does not sneak through.

Four other ways are queued, and were approved by the Owner on Dec 4, 2026, 9:30 PM MST:

- **PHI-TIME:** turns at phi-spaced intervals (×0.618, ×1.0, ×1.618, ×2.618) after a major high or low.
- **PHI-SWING:** phi spacing between swing highs and lows, in time and in size.
- **PHI-CONFLUENCE:** the round-2 phi flag combined with 0.618 and 1.618 price levels.
- **PHI-NEST:** phi-nested cycles agreeing on 4-hour, daily, and weekly charts at once.

### What we found

Round 2 finished at 9:42 PM MST on Dec 4, 2026. Every W variant failed the official gates on both the training stretch and the holdout. The holdout is information-only (Block B had already been seen; a 2026 coin list inflates early years). See [C-20](#c-20).

Worked best, if you only look at dollars and ignore the gates: weekly phi (W-1w), which made $20 per $1,000 in training (17 trades) and $31 in the holdout (15 trades). That is far too few trades to trust, and it still failed the gates. Second: daily phi (W-1d), which lost $35 in training and $51 in the holdout, also underpowered. Worst: 4-hour phi (W-4h), which lost $447 in training and $421 in the holdout. A descriptive full-span add-up (training plus holdout trades, no p-value) is W-1w +$51, W-1d −$86, and W-4h −$868.

![Round 2 training stretch only, $1,000 per variant, after Kraken pass/fail fees. Data: Block A through Jan 1, 2024, 5:00 PM UTC. The green line is weekly phi (W-1w); orange is daily (W-1d); blue is 4-hour (W-4h). This is not a pass. Chart made Dec 4, 2026, 6:04 PM MST.](findings/golden-ratio-phi/charts/equity-train.png)

![Round 2 holdout stretch only, $1,000 per variant, after Kraken pass/fail fees. Data: Block B from Jan 1, 2024, 5:00 PM UTC through the frozen end (Dec 4, 2026, 7:00 AM UTC). Information-only. Chart made Dec 4, 2026, 9:42 PM MST.](findings/golden-ratio-phi/charts/equity-holdout.png)

##### Added Dec 6, 2026, afternoon MST

WINTER-2 (ten variants) finished on Dec 5. 0 of 10 passed. RANK-TOP3 and RANK-TOP5 were significantly negative in the holdout (t = −3.19 and −3.49). Overseer 3 accepted the results as filed. Details and the Rising / Sideways / Falling split are in [Later finished tests](#later-finished-tests-added-dec-6-2026-afternoon-mst). Result file: [backtests/2026-12-05-winter-2/results.md](backtests/2026-12-05-winter-2/results.md).

### Still testing / ideas

- The Round 2 holdout is done and did not pass. Required labels stay attached (split moved at 2:16 PM MST on Dec 4; Block A is mixed; Block B is information-only; survivorship of a 2026 coin list).
- After scalping and four-mood, backtest PHI-TIME, PHI-SWING, PHI-CONFLUENCE, and PHI-NEST (at least one version each), each with its own write-up and two-key clearance, on free data only.

### Files

- `backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md`
- `backtests/round2-2026-12/results.md`
- `backtests/round2-2026-12/results-train-report.md`
- `backtests/round2-2026-12/PREREG-round2-2026-12-04.md`
- `decisions.md` (Dec 4, 2026, 9:30 PM MST entry)
- Charts: `findings/golden-ratio-phi/charts/equity-train.png`, `equity-holdout.png`
- [backtests/2026-12-05-winter-2/results.md](backtests/2026-12-05-winter-2/results.md) (WINTER-2, added Dec 6, 2026)

---

## Fibonacci levels

### What it is

After a rise from a swing low to a swing high, this rule waits for the price to fall back to 61.8% of that rise (a common Fibonacci retracement) and buys a bounce, aiming for a return to the high. Round 2 runs it on 4-hour, daily, and weekly bars (F-4h, F-1d, F-1w), and checks it against random levels so "61.8%" has to beat a fake level. All three are labeled information-only, because an earlier Fibonacci test already saw some of this data.

### What we found

Round 2 finished at 9:42 PM MST on Dec 4, 2026. None of the three Fibonacci variants made money, and all failed the official gates on both the training stretch and the holdout. The holdout is information-only. See [C-20](#c-20).

Worked best (least bad): weekly Fibonacci (F-1w), which lost $10 in training (12 trades) and $2 in the holdout (20 trades) — still too few trades to trust. Second: daily (F-1d), which lost $123 in training and $114 in the holdout. Worst: 4-hour (F-4h), which lost $796 in training and $893 in the holdout. A descriptive full-span add-up is F-1w −$12, F-1d −$237, and F-4h −$1,689.

![Same Round 2 training chart as in the phi section. Pink is 4-hour Fibonacci (F-4h); purple is daily (F-1d); brown is weekly (F-1w). Data: Block A through Jan 1, 2024, 5:00 PM UTC, $1,000 per variant, Kraken pass/fail fees. Chart made Dec 4, 2026, 6:04 PM MST.](findings/fibonacci/charts/equity-train.png)

![Same Round 2 holdout chart. Data: Block B from Jan 1, 2024, 5:00 PM UTC through Dec 4, 2026, 7:00 AM UTC, $1,000 per variant, Kraken pass/fail fees. Information-only. Chart made Dec 4, 2026, 9:42 PM MST.](findings/fibonacci/charts/equity-holdout.png)

### Still testing / ideas

- The Round 2 holdout is done (information-only). A later forward or paper check would still be required before any of these could count.
- PHI-CONFLUENCE, already queued, combines Fibonacci price levels with the phi flag.

### Files

- `backtests/round2-2026-12/variants/VARIANT-F-fib-618.md`
- `backtests/round2-2026-12/results.md`
- `backtests/round2-2026-12/results-train-report.md`
- Charts: `findings/fibonacci/charts/equity-train.png`, `equity-holdout.png`

---

## Pulse / volume buying

### What it is

Pulse buying means buying when trading activity suddenly surges.

Round 2 tests a simple candle version, not the raw trade-by-trade flow: a bar is a "burst" when volume is at least 3× its recent typical level and the bar's range is at least 2× typical, and the buy version also needs a close above the open. That runs on 4-hour and daily bars (P-4h, P-1d). A third test, P-veto, only skips an S1 trade if a recent 4-hour bar was a burst; it never adds a trade. Pulse entries are backtest-only unless the Owner later says otherwise.

Four more pulse ideas were approved on Dec 4, 2026, 9:33 PM MST, and can be backtested properly on free data:

- **PULSE-VOLSPIKE:** volume many times its typical level while the price is holding up, not dumping.
- **PULSE-TAKER:** Coinbase's public trade feed tags each trade as a buy or a sell; this buys when aggressive buyers clearly outnumber sellers.
- **PULSE-QUIETLOUD:** a long stretch of shrinking volume, then a sudden jump in volume and price together.
- **PULSE-DIVERGE:** the price makes a new low but selling volume does not follow it down.

### What we found

Round 2 finished at 9:42 PM MST on Dec 4, 2026. All three pulse tests failed the official gates on both stretches. The holdout is information-only. Pulse entries stay backtest-only. See [C-20](#c-20) and [C-21](#c-21).

Worked best on the training stretch only: daily pulse (P-1d), which made $194 per $1,000 on 334 trades. That profit did not repeat: the holdout lost $137 on 221 trades, and the rule already failed when fees were doubled. A descriptive full-span add-up is still slightly positive (+$57) only because of that training stretch. Worst: 4-hour pulse (P-4h), which lost $902 in training and $889 in the holdout. P-veto, a skip filter rather than a buy plan, failed as a filter on both stretches: it did not remove the worse S1 trades.

![Same Round 2 training chart. Gray is daily pulse (P-1d), which ends above $1,000; magenta is 4-hour pulse (P-4h); yellow is the P-veto filter on S1. Data: Block A through Jan 1, 2024, 5:00 PM UTC, $1,000 per variant, Kraken pass/fail fees. Chart made Dec 4, 2026, 6:04 PM MST.](findings/pulse/charts/equity-train.png)

![Same Round 2 holdout chart. Daily pulse (P-1d) does not stay above $1,000 on this stretch. Data: Block B from Jan 1, 2024, 5:00 PM UTC through Dec 4, 2026, 7:00 AM UTC. Information-only. Chart made Dec 4, 2026, 9:42 PM MST.](findings/pulse/charts/equity-holdout.png)

### Still testing / ideas

- The Round 2 holdout is done (information-only; pulse entries stay backtest-only).
- Next up after scalping, four-mood, and the four extra phi designs: backtest PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, and PULSE-DIVERGE (the Backtester may reorder for computer time). Each needs a write-up and two-key clearance, free data only.

### Files

- `backtests/round2-2026-12/variants/VARIANT-P-pulse.md`
- `backtests/round2-2026-12/results.md`
- `backtests/round2-2026-12/results-train-report.md`
- `decisions.md` (Dec 4, 2026, 9:33 PM MST entry)
- Charts: `findings/pulse/charts/equity-train.png`, `equity-holdout.png`

---

## Whale / who's-buying

### What it is

These ideas follow large or "smart" wallets, or big coins moving on and off exchanges, instead of reading a price chart alone.

Round 2 already set two tracks as forward-only: Kraken taker buy/sell imbalance on Bitcoin, Ethereum, and Solana (B1), and a smart-wallet filter (B3). A third idea, Coin Metrics on-chain activity (B2), was dropped after a terms check.

On Dec 4, 2026, 9:33 PM MST, the Owner approved a daily paper log, starting that day, of:

- Exchange net flows (Bitcoin and Ethereum public chain data: large withdrawals often mean holding, large deposits often come before selling).
- Wallet lineage (wallets with a long record of buying near lows, watched for what they do next).
- Hyperliquid top-trader positions (public; research only, because Hyperliquid restricts US users).
- Whale Alert posts on X, timed against what the price did next.

No real trades. The log is scored later against what the price actually did, after a fixed paper period.

### What we found

There is no honest historical ranking to give. Old wallet labels are mostly applied after the fact, once it is already known who turned out to be "smart." A backtest that used those labels would be cheating — like taking a test after seeing the answer key. That is why these are forward-only from Dec 4, 2026.

The article audit did find real wallets in the present, not a bot recipe: Dan1ro0's Polymarket account and four Hyperliquid traders named by 0xGull (see [Claims we checked](#claims-we-checked)). Those checks are about whether the wallets exist, not a trading rule we have scored.

I did not find a daily whale-paper log file in the crypto brain yet, even though the plan was approved at 9:33 PM MST. If that log has since been started elsewhere, it is not in the files I read for this page.

### Still testing / ideas

Start and keep the daily paper log (exchange flows, wallet lineage, Hyperliquid top traders, Whale Alert), plus the already-specified round-2 B1 and B3 forward protocols. Score them later. Do not turn any of this into a backtest that uses hindsight labels.

### Files

- `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md`
- `decisions.md` (Dec 4, 2026, 9:33 PM MST entry)
- `references/2026-12-04-linked-articles-audit.md`

---

## Fast scalping / low-fee exchanges

### What it is

Scalping here means many tiny trades, held for 1, 3, 5, or 15 minutes, to see whether they can make money when fees are much smaller than Kraken's. The trigger was an 8no0x8 post claiming 174 trades per hour on Hyperliquid (the audit judged that post hype) and the Owner's question about whether tiny trades can profit after fees.

Data is free Coinbase 1-minute candles for Bitcoin, Ethereum, and Solana, used as a stand-in for Hyperliquid perpetual futures. Fees used for the test: Hyperliquid base tier 0.045% taker and 0.015% maker per side (read from Hyperliquid docs on Dec 4, 2026, 4:25 PM MST), compared with Kraken spot, plus a 2×-fee row. There are 42 variants per coin (126 tests after a statistics correction), including a Kalman reversal rule from the Dan1ro0 post.

**Important:** Hyperliquid's terms restrict US users, so any result is research only. This is not a plan to trade on Hyperliquid.

### What we found

**FAILED.** Ranking: nothing worked, and nothing came close. These are the best variant per coin, before the team's own fee floor:
- Ethereum (30-bar breakout, 15-minute hold): lost about 0.003% per trade even at Hyperliquid's maker fee.
- Bitcoin (burst-follow, 15-minute hold): lost about 0.010% per trade at the maker fee.
- Solana (Kalman reversal, 15-minute hold): lost about 0.019% per trade at the maker fee.

At normal taker fees, each one lost roughly 0.06–0.08% per trade on Hyperliquid and about 1.6% on Kraken. Over tens of thousands of trades, that wipes out the account. On the holdout, every variant lost money with t below −22. Win rates ran from 29% to 41%. The gross edge before fees was 1.96 bps per trade for Bitcoin, 2.68 for Ethereum and 1.09 for Solana, against about 4.5 bps of taker fee per side. Disclosures: Coinbase spot stands in for Hyperliquid perps, fixed-time exits are labelled non-compliant, and Solana and early-Ethereum data carry cautions.

### Still testing / ideas

Closed for now. Revisit only with a genuinely new, pre-registered idea on an approved venue.

### Files

- `strategies/low-fee-scalping.md`
- `backtests/2026-12-04-lowfee-scalping/` (README, PREREG, DATA-QUALITY, COSTS)
- `backtests/PREREG-LOG.md` (rows at 4:30–4:58 PM and 9:36 PM MST on Dec 4, 2026)

---

## Fees, venues and subscriptions

### Cheapest to most expensive (Dec 5, 2026, 1:05 PM MST)

Full tables, sources and method: `references/2026-12-05-venue-cost-ranking.md`. Cost means fee plus spread plus any subscription, as a share of the money bought. "≥" means the spread wasn't measured, so the true cost is at least that figure.

**Bitcoin, one buy a month, instant or built-in recurring orders (measured or published costs):**

| Rank | $100 a month | $1,000 a month |
|---:|---|---|
| 1 | Cash App Auto Buy: 0.00% ($0.00) | Cash App Auto Buy: 0.00% ($0.00) |
| 2 | Binance.US Advanced taker: 0.067% ($0.07) | Binance.US Advanced taker: 0.067% ($0.67) |
| 3 | Strike recurring: 0.21% ($0.21) | Strike recurring: 0.21% ($2.10) |
| 4 | Bitstamp USA taker: 0.42% ($0.42) | Bitstamp USA taker: 0.42% ($4.24) |
| 5 | Schwab Crypto: 0.75% ($0.75) | Schwab Crypto: 0.75% ($7.50) |
| 6 | Kraken Pro taker: 0.82% ($0.82) | Kraken Pro taker: 0.82% ($8.21) |

After those come Coinbase Advanced 0.91%, Robinhood 0.96%, Webull 1.00%, Gemini ActiveTrader 1.29%, then the app-style buys: Coinbase simple buy about 2.0% (third-party claim), SoFi 2.0%, Uphold 2.05%, Cash App market buys 2.25%, Kraken app 2.47% (all at $500 a month). Rows with an unmeasured spread sit as lower bounds: Crypto.com app ≥0.00%, River recurring ≥0.00%, OKX US ≥0.35%, Crypto.com Exchange ≥0.50%. Weekly buys give the same top five. Limit (maker) orders cost less when they fill (Binance.US 0%, OKX US 0.20%, Crypto.com Exchange 0.25%, Bitstamp 0.30%, Kraken Pro 0.40%) but fills aren't guaranteed, so they're ranked apart.

**Cheapest across several coins:** Binance.US Advanced, 0.067% for Bitcoin and 0.078% for Ethereum (measured). For Solana, Schwab at 0.75% is the lowest published figure; OKX US (≥0.35%) and Crypto.com Exchange (≥0.50%) are lower bounds. Cash App, Strike, River and Swan are Bitcoin only. Easiest built-in recurring buys: Cash App and Strike (Bitcoin only), Robinhood (many coins, about 0.96%).

![Ranked bars, $500 a month](findings/fees-venues-subscriptions/charts/b_ranked_bars_500_per_month.png)
![Monthly cost by budget](findings/fees-venues-subscriptions/charts/a_monthly_cost_by_budget.png)

### Do subscriptions pay off?

Against the same venue without the subscription, each one breaks even at roughly: Kraken+ about $499 a month of buys ($417 on the annual plan); Coinbase One Basic about $335 a month for one monthly buy ($280 annual), or about $45 a month when buying weekly, with the saving staying near $2.46 a month above $500; Coinbase One Preferred about $2,015 a month (about $2,180 against Basic); Coinbase One Premium about $20,130; Preferred with Advanced trading about $16,000; SoFi Plus about $1,000–$1,025 if the 1% match stays in the account; eToro Club about $9,980 (US applicability unconfirmed); Robinhood Gold has none (no crypto fee change found); Crypto.com Level Up can't be computed (the US app fee without it isn't published). Against the cheapest option without any subscription, none of them wins at any size from $10 to $60,000 a month: Cash App Auto Buy (0%) and Binance.US Advanced (0.067%) cost less than every plan with a monthly charge. No subscription was found for Gemini, Uphold, Webull, Public, Cash App, Strike, River, Swan or Binance.US (Kraken Pro and Binance.US state theirs are free).

![Subscription break-even](findings/fees-venues-subscriptions/charts/c_subscription_break_even.png)

Gaps: Crypto.com's US app fee and spread, and the spreads at River, Swan, OKX US, eToro, Public, PayPal, Venmo, Fidelity and every Solana order book; the Owner's jurisdiction still unconfirmed for Cash App, PayPal, Coinbase's official list and Webull. Older detail follows.

### What it is

This compares the real cost of buying crypto at different places and under different plans. The first question is whether Kraken+ ($4.99 a month, or $49.99 a year) is worth it. Kraken+ removes Kraken's 1% app trading fee on up to $10,000 a month of buys, sells and recurring buys, but the built-in spread still applies. It's compared against the Kraken app at 1%, Kraken Pro (0.40% maker and 0.80% taker for new accounts), Binance.US's order book (0% maker and 0.02% taker) and Coinbase.

### What we found

**Ranking (cheapest to buy):** Binance.US Advanced first, then Kraken Pro, then Coinbase Advanced, then Kraken+ (above about $500 a month), then the plain Kraken app. The first three have no built-in recurring buys, so they mean placing buys by hand.

Effective cost per month, central case, buying weekly. The Kraken app spread is assumed at about 1.5%, from one thin outside study of 14 trades:

| Monthly buys | Kraken app | Kraken+ (annual) | Kraken Pro maker | Kraken Pro taker |
|---|---|---|---|---|
| $100 | 2.50% | 5.67% | 0.40% | 0.82% |
| $250 | 2.50% | 3.17% | 0.40% | 0.82% |
| $500 | 2.50% | 2.33% | 0.40% | 0.82% |
| $1,000 | 2.50% | 1.92% | 0.40% | 0.82% |
| $5,000 | 2.50% | 1.58% | 0.30% | 0.62% |
| $10,000 | 2.50% | 1.54% | 0.22% | 0.40% |

In plain words, Kraken+ beats the plain Kraken app above about $417–$499 a month. At $10,000 a month it saves about $96 ($154 instead of $250). It never beats Kraken Pro, which would cost about $22 at that size with maker orders. Binance.US charges 0–0.02% in fees, but its spread isn't measured. Our team's test cost basis stays at 1.60% round trip, because Kraken+ doesn't cover Pro or API trades. Also on file: on the ten-year controls, recurring Bitcoin buys on the 1st net about $4,549 on Binance.US versus $4,463 on Kraken, per $1,000.

Not measured: the app spread at larger sizes or for Kraken+ members, the Binance.US and Coinbase simple-buy spreads, and how often maker orders actually fill.

#### Where to buy: exchange catalog (Dec 4, 2026, 11:53 PM MST)

**Cheapest for small buys ($25–$500), counting the fee plus the spread:**
1. Cash App Auto Buy: 0%. Bitcoin only; jurisdiction availability not confirmed.
2. Strike or River recurring buys: 0% after the first week. Bitcoin only; spread not measured.
3. Binance.US Advanced: about 0.05–0.07%.
4. Bitstamp: 0.30% maker, about 0.42% taker. the Owner's jurisdiction not confirmed.
5. Kraken Pro: 0.40% maker, 0.82% taker.

**Cheapest for larger buys ($1,000–$10,000):** Cash App market buys of $2,000 or more (0%, Bitcoin only), then Binance.US Advanced (about 0.06%), Bitstamp, Kraken Pro, and then Schwab, Coinbase Advanced and Strike at roughly 0.75–0.90%.

**Most popular**, from company filings (each company counts users differently): Coinbase (7.4M monthly transacting users), Robinhood (28.7M funded customers, whole app), Kraken (7.1M funded accounts), Cash App (60M monthly actives, whole app) and Crypto.com (claims 150M users worldwide).

**Best set-and-forget recurring buys:** Cash App, Strike and River, all Bitcoin only. For several coins, Robinhood: no fee but a spread of about 0.96% in its own example, and the Owner's jurisdiction is confirmed.

**Confirmed available in the Owner's jurisdiction:** River (its official help article lists every state except Nevada and New York), Kraken, Binance.US, Gemini, Crypto.com, Robinhood, Strike, Swan, eToro and Fidelity, with Coinbase carried over from the fees study. Not available in the US: Bitget and Bybit.

**Swap sites:** Uniswap charges no interface fee but has pool fees of 0.01–1%. 1inch charges 0–0.30%, CoW Swap 0.02% plus a surplus fee, Matcha/0x 0.25%, and Changelly 0.25% but excludes the US. Jupiter's official Terms bar US persons, the Owner's jurisdiction included; the Dec 3 Jupiter cost numbers are research observations. Gas, slippage and front-running costs are not measured.

Caveats: most app spreads aren't measured, the spreads that were measured come from one 70-second Friday-night window, and official jurisdiction lists for 11 venues weren't found. Cash App and Bitstamp USA are still unconfirmed for the Owner's jurisdiction, since neither publishes an official state list (`references/2026-12-exchange-catalog-addendum-20261204.md`). Report: `references/2026-12-exchange-catalog.md` (sha fe9518f9…).

#### Head-to-head, all venues (Dec 5, 2026, 12:16 AM MST)

All-in cost per buy means fee plus spread plus deposit, using instant (taker) orders. A "≥" means the cost shown is the fee only, because the spread wasn't measured. These are the lowest computed costs so far:
- **Bitcoin, one-time, $25–$1,000:** Bitstamp USA, 0.42%. Binance.US Advanced is about 0.07%, and its ranking is being added.
- **Bitcoin, one-time, $5,000–$10,000:** Cash App, 0%. Cash App publishes a 0% fee and 0% spread on buys of $2,000 or more.
- **Bitcoin, built-in recurring:** Cash App Auto Buy, 0%. Strike was 0.21%, and River is at least 0%.
- **Ethereum:** Bitstamp, 0.41% one-time. Robinhood recurring, 0.96%.
- **Solana:** Schwab, 0.75% one-time. Robinhood recurring, 0.96%. No Solana order-book cost was measured.
- **Bitcoin reference points, one-time:** Kraken Pro 0.82%, Coinbase Advanced 0.91%, Robinhood 0.96%, Gemini ActiveTrader 1.29%, Kraken app 2.47%. Kraken+ ranges from 1.52% to 21.43% depending on size.
- **Withdrawing Bitcoin to your own wallet:** Cash App and Swan publish $0 for standard withdrawals. The network minimum is about $0.06.
- **Swaps on Ethereum:** ParaSwap and CoW quotes came to $0.10–$1.22 in gas and fees for $100–$10,000, with price impact within ±0.04%. Six other swap sites weren't measured, since they need a key or an account.

**Cash App, PayPal, Coinbase and Webull side by side** (Bitcoin, all-in cost per buy at $25 / $100 / $500 / $1k / $5k / $10k; these stay in every comparison whatever their jurisdiction status turns out to be):
- **Cash App:** market buys 2.75% / 2.75% / 2.25% / 1.65% / 0% / 0%. Auto Buy recurring is 0% at every size. Its terms say any US resident and give no state list, so the Owner's jurisdiction is still unconfirmed.
- **PayPal:** at least 2.20% / 2.00% / 1.80% / 1.80% / 1.50% / 1.50%, the same for one-time and recurring. That's the fee only; a third-party claim puts the spread at about 1% more. Its terms say any US resident and give no state list, so the Owner's jurisdiction is still unconfirmed.
- **Coinbase:** Advanced (instant order) is 0.91% at every size, dropping to 0.76% for $10k monthly recurring. Simple buy or recurring, based on third-party claims, comes to 6.46% / 3.49% / 1.99% from $500 up. Coinbase One Basic ($4.99 a month) recurring is 20.46% / 5.49% / 1.50% up to $500. The Owner already holds an account, but Coinbase publishes no official state list.
- **Webull:** about 1.00% at every size (spread). The official signals on the Owner's jurisdiction are mixed.
- The quickest way to settle the Owner's jurisdiction for these four is to open each app's sign-up page and look at the state dropdown.

**the Owner's jurisdiction, from official evidence:** Bitstamp (its FAQ says all of the US except Hawaii and Nevada), River, Schwab, OKX US, Uphold, Venmo, SoFi and Public. That's in addition to the venues confirmed earlier. Cash App, PayPal, Coinbase and Webull have no official state list yet (see the side-by-side above). Full report: `references/2026-12-exchange-head-to-head.md` (sha fcb19148…).

### Still testing / ideas

Measure the real spreads if the Owner ever wants that done on his own account, and compare Coinbase One ($4.99 covers $500 a month; $29.99 covers $10,000 a month).

### Files

- `decisions.md` (Dec 4, 2026, 10:26 PM and 11:27 PM MST)
- `backtests/_shared/fees/` (Binance.US fee snapshot)
- `references/2026-12-fees-venues-subscriptions.md` (sha 7a26d9ff…) and its `-data/` folder
- `references/2026-12-05-venue-cost-ranking.md` and `references/2026-12-05-venue-cost-ranking-data/` (model, grid, break-evens, charts script); charts in `findings/fees-venues-subscriptions/charts/` (Dec 5, 2026, 1:05 PM MST)

---

## Shorting, futures and bets

### What it is

This category covers making money when prices fall, or betting on price moves instead of just buying and holding. It has four parts:
1. **Shorts allowed:** the existing strategies re-tested with the option to bet on prices falling, paying real futures funding and borrowing costs.
2. **Funding carry:** collecting the regular funding payments on perpetual futures while hedging out the price risk.
3. **Hedging a holding:** temporarily protecting a Bitcoin, Ethereum or Solana holding with a short during bad market moods, measuring how much of the drop it saves against what it costs.
4. **Prediction markets:** betting on crypto prices on sites like Polymarket or Kalshi.

The track also checks which of these a US person in the Owner's jurisdiction can legally use.

### What we found

No proper test has run yet. The only data so far is a handful of paper shorts from Dec 3: XRP and UNI made about +$5 each, while Bitcoin and Solana lost about −$10 each. That's far too few trades to mean anything. The Polymarket wallet audit (Dan1ro0) is in Claims we checked.

##### Added Dec 6, 2026, afternoon MST

The shorts-allowed test (SA) has now run. 0 of 20 passed. In most Rising / Sideways / Falling cells the trades were positive before fees, and Kraken costs turned those cells negative. Overseer 3 accepted the results as filed (RUN COMPLETE sha ea3e154b). The official funding-carry (FC) run is still going; results are expected around 4:00 AM MST (America/Denver) on Dec 7, 2026. Details are in [Later finished tests](#later-finished-tests-added-dec-6-2026-afternoon-mst). Result file: [backtests/2026-12-05-shorts-futures-set/results/SA/results.md](backtests/2026-12-05-shorts-futures-set/results/SA/results.md). Method pages: [M-0078](methods/M-0078-shorts-allowed.md), [M-0079](methods/M-0079-funding-carry.md).

### Still testing / ideas

Approved by the Owner on Dec 4, 2026, at 11:56 PM MST. Research and backtests only.

### Files

- `decisions.md` (Dec 4, 2026, 11:56 PM MST)
- `dashboard/what-works.md` (the Dec 3 paper shorts)
- [backtests/2026-12-05-shorts-futures-set/results/SA/results.md](backtests/2026-12-05-shorts-futures-set/results/SA/results.md) (shorts allowed, added Dec 6, 2026)
- Official FC run: `backtests/2026-12-05-shorts-futures-set/` (still going as of Dec 6, 2026, afternoon MST)

---

## Market moods / regime switching

### What it is

A "quant prompt" image the Owner shared described a book exam that matches our testing gate. The idea is to label the market as one of four moods, using only earlier data, and use a different tactic in each mood:

- **Calm:** low jumpiness and a clear trend — follow the trend with a trailing stop.
- **Ranging:** low jumpiness, no trend — fade the edges of the range with tight stops.
- **Nervous:** jumpiness rising fast — half size, wider stops, fewer entries.
- **Free fall:** a sharp drop with jumpiness in its top 10% — no new trades, exits only.
- If the signs conflict, the label is "unknown" and nothing new is opened. The label only changes after 3 bars agree.

A plain-code kill switch is part of the plan: a 15% drop from the peak, a 3% daily loss, 3 losses in a row, at most 3 open trades, and data no more than 2 bars old. Test on ten-year Bitcoin, Ethereum, Solana, and the basket, with Kraken costs as the main row and Hyperliquid fees as a what-if.

### What we found

Not run yet, so there is no ranking. The Owner approved it Dec 4, 2026, 6:35 PM MST. It is queued after the scalping test. I did not find a pre-registration file for it yet, only the strategy page.

### Still testing / ideas

Write the pre-registration, get Overseer 3 and Lead Brain clearance, then run it on free data. Planned extras include trying the mood filter on S1 and S2 versus the mood rules alone.

### Files

- `strategies/four-mood-regime.md`
- `decisions.md` (Dec 4, 2026, 6:35 PM MST entry)

---

## How results change with market conditions

### What we found (Dec 5, 2026, ~12:55 PM MST)

This breaks every finished backtest that had trade-by-trade data into rising, sideways and falling stretches. A stretch is rising when the coin's past 90 days were up more than 15%, falling when they were down more than 15%, and sideways otherwise. There's also a second view by calendar era. Each view is shown before fees and after Kraken costs. The labels use trailing or hindsight data, so this describes what happened. It isn't a signal.

- **Fees, more than crashes, explain most of the losses.** For the sized $1,000 books (four-mood, phi, pulse, Winter cycle, S1/S2), the trades before fees came out slightly positive in every mood. Summed across strategies, that was about +516% of the account in rising stretches, +122% in sideways and +173% in falling. Kraken costs on the same trades were about 5,590%, roughly 7× the market result.
- Of 100 strategy-and-mood cells, 44 were positive before fees and negative after. Only 10 stayed positive after Kraken fees. At a Binance.US-like ~0.10% round trip, 45 would be positive.
- **Crashes still hurt.** In the 2022 bear, only 1 of 19 strategies was positive even before fees, and in 2025–26 only 5 of 29. In the 2020–21 bull it was 14 of 17, and in 2023–24, 21 of 28.
- **Rising stretches, after fees:** Coinbase premium +11.4% per trade (61 trades), Pulse volume-spike daily +4.1% (47), SOL DEX volume +3.2% (37), weekly cross-section momentum +3.1% (288), stablecoin supply +1.9% (490). The long holds among these mostly matched what holding the coin did over the same days.
- **Sideways stretches, after fees:** Winter PHI-FULL +2.7% (31 trades, borderline), Pulse volume-spike daily +2.0% (38), S2 biweekly +0.15% (122). Stablecoin supply made +1.6% per trade before fees, while a random hold made about 0%.
- **Positive before fees, then sunk by costs:** the S1 family (V3 +0.63% per trade, S1 +0.35%), the four-mood calm leg +0.40%, S2 +0.49%, Winter PHI-FULL +0.55%, phi-nest +0.49%. Each would be roughly +0.03% to +0.5% per trade at a ~0.10% fee.
- Phi swing designs, pulse divergence, Fear & Greed and the 15-minute reversal were flat or negative even before fees, in every mood.

![Where the money went: market result in each mood (before fees) vs fees paid, per strategy family](findings/market-regimes/charts/12_fees_vs_market_by_family.png)

![Fee drag per strategy: before fees, at ~0.10% round trip, and at Kraken's ~1.6%](findings/market-regimes/charts/11_fee_drag_all_strategies.png)

![Average % per trade before fees, strategies × calendar eras](findings/market-regimes/charts/10_heatmap_gross_by_era.png)

![Bitcoin price shaded by market mood (trailing 90-day change)](findings/market-regimes/charts/01_regime_timeline_btc.png)

### Files

- Full report: [findings/market-regimes/REPORT.md](findings/market-regimes/REPORT.md). It has the tables for every strategy in every mood and era, the sets with no per-trade data, and the method.
- Rule written before results: `findings/market-regimes/REGIME-RULE.md`. Charts (16): `findings/market-regimes/charts/`. Tables and code: `findings/market-regimes/tables/`, `findings/market-regimes/code/`.

---

## Claims we checked

The Owner asked the team to audit every article and X post he had linked about trading bots. The Researcher checked 13 items on Dec 4, 2026 (0 Firecrawl credits) and filed them in `references/2026-12-04-linked-articles-audit.md`. Verdict words used there: REAL means the claim was checked and matches measured data; UNVERIFIED means nothing checkable was offered, or only part checks out; HYPE means there are checkable signs of inflation, simulation, or inconsistency.

None of the "my bot made thousands" claims held up as a verified bot recipe. Real money we could trace belonged to traders' wallets, not to a reusable rule set.

| # | Item | Verdict | One-line takeaway |
|---|---|---|---|
| 1 | Dan1ro0 Kalman, Polymarket BTC 5-minute (Nov 22, 2026) | REAL account; strategy UNVERIFIED | Wallet found. The "+$475,961" figure matches gross trade P&L ($475,159 at the post date). Polymarket's own net economic P&L was $317,649 then, with $349,722 in fees paid. The Kalman rule is in the queued scalping test. |
| 2 | x_insider4 "$120 → $2,945" on Hyperliquid (Nov 25, 2026) | HYPE / UNVERIFIED | No wallet or transaction hash; blurred screenshot; mismatched numbers in the companion video. |
| 3 | RetroChainer GrokTrading NVDA desk (Nov 26, 2026) | UNVERIFIED (P&L) | A stock desk, not crypto. Figures are screen visualizations. No wallet. |
| 4 | RohOnChain desk rules (Nov 26, 2026; post later deleted) | N/A, no result claimed | Process rules (70/30 split, t>3, 100+ trades, coded risk limits). The "leaked prompt" framing is hype. |
| 5 | 51bodila 20-resource reading list (Nov 28, 2026) | REAL list; HYPE framing | The repos and papers exist. "Gemini 4 Neon #1 trading model" is unsupported. No trading result claimed. |
| 6 | 0x_exit six-agent desk prompt (Nov 29, 2026) | N/A, no result claimed | A workflow prompt only. No P&L, no backtest. |
| 7 | mikoggez Night Desk Solana sniper (Nov 29, 2026) | HYPE | Self-labelled "illustrative build, numbers are simulated." Three inconsistent figure sets. |
| 8 | 8no0x8 Pulse Desk, "+$82,738 → +$161,798 in 4 hours" (Dec 3, 2026) | HYPE | Dashboard dated "NOV 30" on a Dec 3 post. No wallet or hash. |
| 9 | 0xGull "4 insider wallets" (Dec 4, 2026) | Wallets REAL; bot result UNVERIFIED/HYPE | Four Hyperliquid wallets exist and match the post's size claims. The poster's own bot has no wallet. |
| 10 | 0xGull "How to Connect Grok Bot…" article (Nov 9, 2026) | UNVERIFIED | "$100 → $12,418.63 in 7 days" has no named wallet. |
| 11 | 8no0x8 "174 trades an hour on Hyperliquid" (Dec 4, 2026) | HYPE | Dashboard clock "Nov 30." The "174.5 trades/hr" gauge does not match the footer trade count. Wallet truncated and not found. "Share the address?" was unanswered. |
| 12 | 8no0x8 article "Every AI trading tutorial…" (Oct 14, 2026) | REAL (essay) | No performance claims. It argues an AI agent should not sit in the trading path, which contradicts the post that quotes it. |
| 13 | GitHub tools from #10 (tradememory-protocol, Vibe-Trading) | REAL software; no performance audited | tradememory's own README says 14 trades is too small to conclude anything. |

Two knowledge-base posts (tsukiema_, plusxbt) were marked out of scope (no trading claim).

### Still testing / ideas

The Kalman reversal rule from item 1 is already in the scalping pre-registration. No other claim from this list is being treated as a proven method.

### Files

- `references/2026-12-04-linked-articles-audit.md`
- `raw/research/2026-12-04-github-tools-review.md`

---

## Future: day-trader methods

The Owner said he may also find tried-and-true day-trader methods, and perhaps one or two other ideas, and wants those tested in the same way. Nothing in that bucket has been named or queued yet.

When he sends one, it should get a short strategy page, a pre-registration, Overseer 3 and Lead Brain clearance, and a scoreboard row in the matching category (or a new category if it does not fit). We report back when that backtesting is done, and we can always test the same idea more than one way.

---

## Things that change results

These are the variables that most changed the numbers we already have, and the ones we will keep varying on purpose.

- **Start date.** The same lump-sum plan made $51,092 on Bitcoin over ten years from Jan 1, 2017, made $75 from Jan 1, 2022, and lost $423 in 2026. A "good" method can look terrible if it starts near a top.
- **Fees and exchange.** Kraken taker (about 1.6% round trip) is the main row and is what killed S1–V6. The same rule with maker fees, or with fees turned off, can look fine and then fail the main row. The scalping test exists to ask whether Hyperliquid-sized fees (0.045% taker / 0.015% maker per side) change that story. A 2×-fee row is the "do we still believe this if costs are worse?" check.
- **Timeframe.** Weekly and daily books in round 2 took too few trades to trust. 4-hour books traded a lot and lost a lot after fees. The scalping test goes down to 1, 3, 5, and 15 minutes.
- **Coin.** Ethereum's ten-year lump-sum ($179,570) dwarfs Bitcoin's ($51,092). Solana cannot be scored from 2017: its Coinbase line starts June 17, 2021, and we do not back-fill earlier prices. A 2026 list of coins also flatters the early years (survivorship): coins that later died are missing from the old stretch.
- **Window length.** We always keep three views: the standing ten-year window (Jan 1, 2017 through Jan 1, 2027), a 2022–2027 five-year slice, and a 2026-only slice. A method has to be read in all three, not just the flattering one.
- **Holdout.** A number from the training stretch, or from a stretch we have already seen, is not a pass. Block B (from Jan 1, 2024, 5:00 PM UTC) is the official holdout, and for many of today's tests it is already contaminated because the five-year run looked at 2024–2026. When that is true, we label it information-only.
- **Sizing and how often you trade.** These tests risk 0.5% of the account from the stop, cap exposure at 1×, and stop for the day at a 2% loss. Fees, not that sizing, were the main killer. Trading less often (V5 versus S1) lost less, because there were fewer fee bites.

---

## How we test

Plain-language version of the standing rules. Details live in [[RULES]], [[parameters]], and `backtests/PREREG-LOG.md`.

- **Write the rules down first.** Before a test runs, the team files a pre-registration (a locked plan of exactly what will be tested). Changes after that go in a dated amendment, not by quiet editing.
- **Holdout.** We set aside the later part of the window (about the last 30%, starting Jan 1, 2024, 5:00 PM UTC) and only call something a pass if it still works on that stretch. If we already peeked at that stretch, we say so and treat the number as information-only.
- **2× fees.** A method must still make money if we double the trading costs. If it dies when fees are doubled, we do not trust it.
- **Random-strategy comparison.** We compare the real rule to random buys, or to a fake version of the same idea (fake phi ratios, random Fibonacci levels, shuffled timing). If the real rule cannot beat the fake one, it has no edge we can measure.
- **Holm correction.** When we test many strategies at once, we tighten the "is this just luck?" threshold so a lucky one does not sneak through. You will see "Holm p = 1.0" in the results; that means "after this correction, it does not look like a real edge."
- **Two-key clearance.** A new backtest does not run until Overseer 3 and Lead Brain have both logged a clearance on the locked plan. Round 2 was cleared that way at 2:57 PM and 3:00 PM MST on Dec 4, 2026, for a backtest run only. Scalping is locked and still waiting on both keys.
- **Free data first.** We use free sources unless the Owner OKs a paid one. Good paid options can be flagged with the price; we do not sign up without his OK. Coins are tested from their real first listing, with no back-filled history.
- **Every result is a hindsight lookback until it passes the holdout gate.** A big ten-year profit is interesting. It is not a green light to trade.

Options backtesting is on hold: Deribit's terms bar US residents, and we have not found a free US-allowed options history. Databento is paid and would need the Owner's OK.

---

---

## Other ways to run tested methods

On December 6, 2026 the Researcher wrote down how published sources describe running methods the team has already tested, and a separate study of classic chart strategies. These notes are research only. They do not change any test result.

- Recurring buys and active trading rules (M-0001 to M-0008, M-0011 to M-0018, and M-0123): [method variants, block 1](references/2026-12-06-method-variants-block1.md), with later corrections in [block 1 errata](references/2026-12-06-method-variants-block1-errata.md).
- Golden ratio / D. Winter phi and Fibonacci levels (M-0019 to M-0026, M-0030, M-0031, M-0035 to M-0039, and M-0120): [method variants, block 2](references/2026-12-06-method-variants-block2.md).
- Classic chart strategies (catalog entries M-0125 to M-0141, with notes on related catalog methods including M-0001, M-0010, M-0011, M-0023, M-0024, M-0027, M-0030, M-0035 to M-0037, M-0039, M-0092, M-0114, M-0121 and M-0123): [classic chart strategies](references/2026-12-06-technical-analysis-strategies.md).

Each of those methods' catalog page lists the matching file or files in its Research trail.

## Appendix A. The previous findings page

The short findings page as it stood at 6:36 PM MST on Dec 4, 2026, before this rewrite. Kept in full so nothing is lost. Backup file: `FINDINGS.md.bak-20261204-2138`.

# What we've learned so far (trial-and-error log)

Running summary of results to date. Keep each line dated and add new results at the top of the matching section. Details sit in [[decisions]], the backtest folders, and references/. Started 2026-12-04 by Lead Brain at the Owner's request (t256u/t257u).

## Big picture (as of 2026-12-04)
- Nothing we have tested beats simply holding. Over ten years (2017–2026), lump-sum buy-and-hold made BTC +$51,092 and ETH +$179,570 per $1,000. Most of that came from buying before the 2017 boom.
- Fees are what kill active trading. At Kraken spot (~1.6% round trip with spread), each trade costs about 0.4% of the account against a 0.5% risk unit. Fewer trades lose less: S2 biweekly (V5) lost the least.
- Start date matters a lot. The five-year window (2022–) starts near the late-2021 top: lump-sum lost ~$376 and recurring buys were slightly positive. 2026 is down for everything.
- Recurring buys (monthly or biweekly) are the only approach that's positive over both five and ten years, but they trail lump-sum over ten years. Buy timing (day of week, hour, B1/B2 popular schedules) makes no measurable difference: every schedule lands within ~$10, and random days do about the same.
- None of the article and X-post "my bot made thousands" claims the Owner linked held up under audit (13 checked). Real money traced only to big traders' wallets, not to any bot recipe. See references/2026-12-04-linked-articles-audit.md.

## Results by test
- Lookback, one year (Dec 2025–Dec 2026): S1 −$985.51 net (+$248 gross), S2 −$139.91. Both fail the holdout.
- Five years (2022–2026): S1 −$990, S2 −$370, V5 −$153 (−$3.10 at maker fees). V1 short-only is +$1,472 gross (t 2.84) but loses after costs. All fail (Holm p = 1.0).
- Recurring buys, five years: M1 +$47.79, M2 +$50.06, B1 +$51.62, B2 +$51.76, random +$43.18, C3 lump-sum −$375.86.
- Ten years (2017–2026): monthly BTC +$4,463, ETH +$5,659, BTC+ETH +$5,061. Lump-sum BTC +$51,092, ETH +$179,570. Active strategies: S1 −$990, S2 −$318, V5 −$148. The holdout from 2024-01-01 passes nothing. In 2017–2021, B2 on ETH beat random timing (Holm p 0.015) but still trailed M1.
- Round 2 (phi, phi/Fib levels, pulse, who's-buying): cleared 2026-12-04 14:57–15:00. The train run is in progress, and results go into backtests/round2-2026-12/.

## Queued tests
- Low-fee scalping at Hyperliquid fees: [[strategies/low-fee-scalping]].
- Four-mood regime switching: [[strategies/four-mood-regime]].
- Options backtesting is on hold (no free US-allowed data; Deribit bars US users; Databento is paid).

## Standing lessons for the team
- Free data only unless the Owner OKs a paid source; flag good paid options with the price.
- Coins are tested from their real first listing, with no back-filled history. Survivorship flatters the early years.
- Every result is a hindsight lookback until it passes the preregistered holdout gate. Block B is information-only.

---

## Appendix B. Extra numbers and notes that did not fit above

- **Five-year active rules (Jan 1, 2022 through Dec 4, 2026, continuous $1,000, Kraken taker):** S1 −$990.06; S2 −$369.88; V1 −$987.09; V2 −$936.36; V3 −$990.20; V4 −$840.78; V5 −$153.05 (maker-fee sensitivity −$3.10); V6 −$936.00. All failed the holdout (Holm p = 1.0).
- **2026 fresh $1,000, Kraken taker (from the ten-year report):** S1 −$985.51; S2 −$139.91; V1 −$967.34; V2 −$695.94; V3 −$967.43; V4 −$840.05; V5 −$82.23; V6 −$420.01. Lump-sum 2026: BTC −$422.80; ETH −$485.83; SOL −$466.42; three-coin basket −$458.35; BTC+ETH −$454.31.
- **Ten-year Solana and three-coin basket (start June 17, 2021):** C3 SOL +$642.64; C3 basket +$193.17; M1 SOL +$238.76; M1 basket +$28.93; M2 SOL +$235.07; M2 basket +$29.08.
- **Round 2 disclosures that must travel with those results:** the 70/30 split was moved at 2:16 PM MST on Dec 4, 2026, to Jan 1, 2024, 5:00 PM UTC, after the ten-year lookback outcomes already existed. Block A is mixed (2022–2023 was already seen; pre-2022 is cleaner). Block B is information-only. The frozen end is Dec 4, 2026, 7:00 AM UTC, so Block B is 29.5% of the span, not 30%. A 2026 27-coin list inflates early years.
- **Queue order** (the Owner, Dec 4, 2026, 9:33 PM MST): round 2 → scalping → four-mood → the four phi designs → the four pulse designs. The Backtester may reorder for computer time. Whale ideas stay forward-only.
- Earlier Dec 3 screens and the 48-method ledger are now inventoried in [Appendix C](#appendix-c-everything-we-know-inventory). The source of truth for that ledger remains `dashboard/what-works.md`.

---

## Appendix C. Everything we know (inventory)

This appendix is the map of what lives in the crypto brain, so nothing is only in someone's head. Dollar figures and verdicts stay in the files named here; this list does not invent a second ledger. The living answers are in [Conclusions](#conclusions-living). The ten-year and queued tests are in the [Scoreboard](#scoreboard).

### C1. Methods ledger (48 methods as of Dec 4, 2026)

Source of truth: [`dashboard/what-works.md`](dashboard/what-works.md), also pointed at by [[methods]]. Count as of Dec 4, 2026 (Mountain Time), file mtime 7:56 PM MST: **0 works**, **24 doesn't**, **24 not enough data**. "Works" means the full team bar in `RULES.md`, not a single profitable lookback.

Note: the ledger still lists **Trend momentum** as "not enough data" from a Dec 3 paper-fleet sample of 7 trades. The later ten-year lookback of the same rule family (S1) failed after Kraken fees ([C-04](#c-04), [C-12](#c-12)). This page records that lag instead of silently rewriting the ledger.

| Area | Method | Ledger verdict | Why (short) | Source |
|---|---|---|---|---|
| Timing | Hour-of-day / sessions | not enough data | — | raw/research/2026-12-03-timing-time-of-day-sessions.md |
| Timing | Hour-of-day directional entry | doesn't | The pre-registered holdout did not pass. 337 trades; win rate 3.6%; return -90.37%; buy-and-hold -40.13%; drawdown -90.47%; Sharpe -32.44; t=-31.19; holdout miss; Legacy sensiti… | backtests/2026-12-03-time-of-day/results.json |
| Timing | CME weekend gap | doesn't | The gap-fill rule lost to a mirror-level placebo, and the weekend gap itself ended when CME went 24/7 on May 29, 2026. | raw/research/2026-12-03-timing-time-of-day-sessions.md |
| Timing | Funding-rate windows | doesn't | The pre-registered holdout did not pass. 119 trades; win rate 37.8%; return -56.62%; buy-and-hold -40.13%; drawdown -57.75%; Sharpe -3.15; t=-3.09; holdout miss; Legacy sensitiv… | raw/research/2026-12-03-timing-funding-rate-windows.md |
| Timing | ETF flow timing | not enough data | — | raw/research/2026-12-03-timing-etf-flow-timing.md |
| Timing | FOMC / CPI / NFP | not enough data | Overseers kept a no-entry window around NFP, FOMC and CPI as a risk veto only. It is not an entry rule. | raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md |
| Timing | Upbit / Bithumb listings | doesn't | The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency). | raw/research/2026-12-03-timing-korean-listings.md |
| Timing | Token unlocks | not enough data | — | raw/research/2026-12-03-timing-token-unlocks.md |
| Timing | FOMC / CPI / NFP fade | doesn't | The pre-registered holdout did not pass. 7 trades; win rate 14.3%; return -4.38%; buy-and-hold -39.71%; drawdown -4.38%; Sharpe -1.78; t=-2.21; holdout miss; Legacy sensitivity … | backtests/2026-12-03-macro-fomc-cpi-nfp/results.json |
| Timing | Quiet-vol 4h breakout | doesn't | The pre-registered holdout did not pass. 18 trades; win rate 27.8%; return -21.16%; buy-and-hold -17.57%; drawdown -21.85%; Sharpe -1.24; t=-2.09; holdout miss; Legacy sensitivi… | backtests/2026-12-03-quiet-vol-breakout/results.json |
| Pulse | Gap regularity (clockwork flag) | not enough data | — | raw/research/2026-12-03-pulse-inter-trade-gaps.md |
| Pulse | Ragged gaps as 'human' | doesn't | Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork. | raw/research/2026-12-03-pulse-inter-trade-gaps.md |
| Pulse | Lengthening gaps = fading | not enough data | — | raw/research/2026-12-03-pulse-inter-trade-gaps.md |
| Pulse | Hawkes intensity / bursts | not enough data | — | raw/research/2026-12-03-pulse-hawkes-intensity.md |
| Pulse | Unique-wallet growth | doesn't | The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations. | raw/research/2026-12-03-pulse-unique-wallets.md |
| Pulse | Wallet concentration | not enough data | — | raw/research/2026-12-03-pulse-unique-wallets.md |
| Pulse | 8no0x8 Pulse Desk demo | doesn't | The demo has no trade hashes, wallets or code, the dashboard date does not match the post, and the headline compares mid-day P&L to the day total. | raw/research/2026-12-03-pulse-8no0x8-demo-review.md |
| Pulse | Rush-order burst veto | not enough data | — | raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md |
| Lineage / whale | Funding-source tracing | not enough data | — | raw/research/2026-12-03-whale-funding-source-tracing.md |
| Lineage / whale | Mixer / bridge hops | not enough data | — | raw/research/2026-12-03-whale-mixer-bridge-hops.md |
| Lineage / whale | Rug-dev graveyard | doesn't | The pre-registered holdout did not pass. Holdout precision 88.19%; recall 9.38%; FPR 7.58%; rugs caught 1,001/10,675; good tokens wrongly flagged 32/495; t=4.66; holdout miss. | raw/research/2026-12-03-whale-rug-deployer-graveyard.md |
| Lineage / whale | Launch-bundle screen | not enough data | Not enough data (forward test pending; courtesy veto only). The MELT bundled_all holdout is a different object from the live bundled_nojito screen, the 0.40 threshold may not tr… | raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md |
| Lineage / whale | Smart-money copying | doesn't | Every measured follow-the-wallet test in the research lost money out of sample. | raw/research/2026-12-03-whale-smart-money-copy-following.md |
| Lineage / whale | Labeled-wallet bait | not enough data | — | raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md |
| Lineage / whale | Wallet tools comparison | not enough data | — | raw/research/2026-12-03-whale-tools-comparison.md |
| Lineage / whale | X 'Grok + smart wallets' posts | doesn't | The posts describe a simulated session and do not include trade logs. Measured copy-follow tests went the other way. | raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md |
| Lineage / whale | 3-wallet rule | not enough data | All three overseers who split this leg rejected it as an entry rule. | raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md |
| Lineage / whale | Fresh-wallet alerts | not enough data | — | raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md |
| Lineage / whale | Pump-group copying | not enough data | Copying or front-running pump groups and VIP calls was rejected by the overseers. | raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md |
| Lineage / whale | ETH exchange netflow | not enough data | — | raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md |
| Phi | Phi / Fibonacci levels | doesn't | The pre-registered holdout did not pass. 143 trades; win rate 28.0%; return -5.74%; buy-and-hold +239.58%; drawdown +9.59%; Sharpe -0.28; t=-0.72; holdout miss. | raw/research/2026-12-03-phi-crypto-test.md |
| Phi | D. Winter phi-market claims | not enough data | Overseers rejected Winter/phi v3 for trading. The pre-registered test found no passing cell and was underpowered (n=15–75). | raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md |
| Phi | Fibonacci time cycles | not enough data | — | raw/research/2026-12-03-phi-fibonacci-time-cycles.md |
| Phi | Elliott Wave | not enough data | — | raw/research/2026-12-03-phi-elliott-wave.md |
| Phi | Round-number levels | doesn't | The pre-registered holdout did not pass. 934 trades; win rate 3.0%; return -100.00%; buy-and-hold +200.73%; drawdown +100.00%; Sharpe -0.45; t=-64.64; holdout miss. | raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md |
| Other | Trend momentum | not enough data | — | backtests/paper-fleet/results/trend_momentum.json |
| Other | Stablecoin supply growth | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Coinbase premium | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Cross-sectional momentum (long only) | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Fear & Greed extreme fear | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | 15-minute reversal after taker flow | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | MSTR Monday purchase filing | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | ETH/BTC rotation | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Liquidation proxy (SOL) | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Hash ribbons (miner stress) | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | SOL DEX volume | doesn't | Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up. | backtests/2026-12-03-b07-_batch/B07-SUMMARY.md |
| Other | Order-book depth veto | not enough data | — | raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md |
| Other | BTC stablecoin-supply filter | not enough data | — | raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md |

### C2. Ten-year lookback, recurring buys, and Round 2

Already on this page (scoreboard and category sections):

- Recurring buys and buy-and-hold: M1, M2, C3, B1, B1u (in the result files, not a separate scoreboard row), B2, C0, plus grid picks. Files: `backtests/lookback-2026/ten-year/dca/results.md`, `backtests/lookback-2026/dca/results.md`
- Active rules: S1, S2, V1–V6, three windows (ten-year, five-year, 2026 / one-year). Files: `backtests/lookback-2026/ten-year/results.md`, `five-year/results.md`, `results.md`, `fee-aware/`
- Round 2: W-4h/W-1d/W-1w, F-4h/F-1d/F-1w, P-4h/P-1d/P-veto, forward-only B1/B3, dropped B2. File: `backtests/round2-2026-12/results.md` (finished 9:42 PM MST, Dec 4, 2026)

### C3. Queued and forward-only work

- Low-fee scalping: `strategies/low-fee-scalping.md`, `backtests/2026-12-04-lowfee-scalping/` (data and costs locked 9:36 PM MST, Dec 4, 2026; awaiting two-key clearance)
- Four-mood regime switching: `strategies/four-mood-regime.md` (queued; no pre-registration file found yet)
- PHI-TIME, PHI-SWING, PHI-CONFLUENCE, PHI-NEST, and PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE: approved in `decisions.md` (9:30–9:33 PM MST, Dec 4, 2026); no pre-registration files yet
- Whale paper tracking (exchange flows, wallet lineage, Hyperliquid top traders, Whale Alert): approved the same evening; daily log file not yet in the brain as of 9:45 PM MST
- Day-trader methods the Owner may bring: none named yet
- Order-book depth veto: forward-logging; warm-up ends Dec 10, 2026, 11:24 PM MST, then a frozen 60-day window to Feb 8, 2027 (`dashboard/what-works.md`)
- Scaled pulse quote logger: running since 10:44 PM MST, Dec 3, 2026 (`dashboard/what-works.md`)
- Paper fleet: 12 methods scored hourly at :12 under the Kraken cost rule; verdicts pending until 100 closed trades and 30 days. Snapshot in `dashboard/what-works.md` (last run noted there at 7:34 PM MST, Dec 4, 2026). Files: `backtests/paper-fleet/`, [[paper-fleet]]

### C4. Data sources and cost rules

- Path index: [[DATA-INDEX]] and `dashboard/DATA-INDEX.md`
- Free sources first; paid sources need the Owner's OK (`RULES.md`)
- Main price history for the lookbacks: Coinbase public candles (hourly and, for scalping, 1-minute). Solana starts June 17, 2021. No back-fill
- Pass/fail costs: Kraken-primary. Binding files: `backtests/COST-RULE-*.md`. CEX pass/fail = max(Kraken Pro taker 0.80% per side × 2 + measured spread + size-aware slippage, 0.70% round-trip floor), and the 2× hurdle (at least 3.20% round trip). Binance.US and maker rows are sensitivity only
- DEX pass/fail = max(measured all-in, 2% per side) plus 2×
- Hyperliquid fee snapshot (research only): 0.045% taker / 0.015% maker per side, from HL docs on Dec 4, 2026, 4:25 PM MST
- Coin Metrics: quarantined, not used in verdicts (`quarantine/2026-12-04-coinmetrics/`)
- Venues: primary Kraken Pro. Logger also covers Gemini, Bitstamp, OKX US. Skipped: Crypto.com (terms forbid automated collection). Off-limits: Deribit, data.binance.vision
- Gaps and stale quotes: ALERTS (not included in template); `raw/quotes/GAP-DISCLOSURE-2026-12-04.md`; rulings R1–R2
- Usage pace (operational, not a market edge): `usage-pace-log.csv`, `usage-pace-notes.md`

### C5. Standing rules, safety, and reviews

- [[RULES]], [[parameters]], [[decisions]], and the dated files in `decisions/`
- Validation bar: 70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, 30 days of paper, at Kraken-primary cost and the 2× hurdle
- Two-key clearance for new backtests: Overseer 3 and Lead Brain. Pre-registrations: `backtests/PREREG-LOG.md`
- Risk limits: [[safety/risk-limits]], [[safety/rug-checks]], [[safety/rug-dev-graveyard]], [[safety/pulse-filter]]
- Loss memory: `memory/PATTERN-RULES.md`, `memory/losses.csv` (the memory gate can only skip a paper trade, never change size)
- Dec 9, 2026 is a no-entry day for paper methods until the FOMC time is verified: `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md`
- Firecrawl: Lead Technician only, sparingly, telling Lead Brain; everyone else needs a specific OK
- Overseer reviews: `raw/reviews/overseer-1/`, `overseer-2/`, `overseer-3/`; `reviews/OVERSEER3-QUEUE.md`
- Research backlogs: `raw/research/ideas-backlog.md`, `raw/research/researcher-backlog.md`
- Seed plan: `raw/seed-plan.md`
- Claims audit: `references/2026-12-04-linked-articles-audit.md`
- Ops and incidents (do not edit `ops/` from the wiki layer): ALERTS (not included in template), `ops/INCIDENTS.csv`

### C6. Dec 3 backtest folders (left in place)

`2026-12-03-b07-15m-reversal`, `b07-_batch`, `b07-coinbase-premium`, `b07-ethbtc-rotation`, `b07-fear-greed`, `b07-hash-ribbons`, `b07-liquidation-proxy`, `b07-mstr-8k`, `b07-sol-dex-volume`, `b07-stablecoin-supply`, `b07-xs-momentum`, `clean-creator-history`, `fib-kraken-alt-swings`, `funding-rate-windows`, `launch-bundle-screen`, `macro-fomc-cpi-nfp`, `phi-coherence-fft`, `pulse-fresh-token-auc-unique-buyers`, `pulse-jittered-bot-sim`, `pulse-lengthening-gaps-fading`, `pulse-majors-clockwork-hawkes`, `pulse-veto-baseline`, `pump-pattern-veto-coinbase`, `quiet-vol-breakout`, `round-number-levels`, `rug-deployer-graveyard`, `throwaway-funding-chain-veto`, `time-of-day`. Summary of Batch 07: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md`.

Strategy stubs from linked posts also remain under `strategies/` (pulse-trade-gap-filter, trend-following-vol-targeting, validation-gates-and-risk-limits, kalman-mean-reversion, rug-funding-wallet-graveyard, six-agent-desk), plus the later recurring-buys, low-fee-scalping, and four-mood pages.

---

## Changelog

- 2026-12-06 5:26 PM MST — Wording-only corrections per O3 review 1caaadb2 (W1–W5) in the CB-1 later-finished-tests subsection: dropped the n<100 S3 t-values and "no effect" claim; rewrote the veto line as no verdict (INSUFFICIENT SAMPLE), descriptive risk ratio 0.95 not a claim. No number was changed. Backup: `FINDINGS.md.bak-20261206-1726`.
- 2026-12-06 4:45 PM MST — Add-only: pulse taker-flow v2 (M-0146) and throwaway funding-chain veto v2 (M-0147) results added under Later finished tests (both screens, no verdict that clears; figures from their results.md and results.json). No scoreboard row or conclusion was changed. Backup: `FINDINGS.md.bak-20261206-1645`.
- 2026-12-06 4:07 PM MST — Add-only: later finished tests (weekly-by-weekday controls, gross-six vs controls, WINTER-2, shorts allowed, and a line that the official FC run is still going). Figures taken from the result files, `decisions.md`, and `PREREG-LOG.md`. Scoreboard rows and short category notes were appended; earlier text was left in place. Backup: `FINDINGS.md.bak-20261206-audit`.
- 2026-12-06 3:40 PM MST — Added "Other ways to run tested methods", pointing to the December 6 research notes (block 1, block 1 errata, block 2, and the classic chart strategies study). Descriptive only; no test result was changed. Backup: `FINDINGS.md.bak-20261206`.
- 2026-12-04 10:00 PM MST — Added a sources page: [references/SOURCES.md](references/SOURCES.md) traces every unusual strategy idea (pulse, whales, D. Winter phi, four-mood, scalping and more) to its original post, article or video, with a plain-words gist and how we test it. New ideas go there first.
- 2026-12-04 9:58 PM MST — Added a “Controls: what $1,000 turned into” block in Conclusions, with plain-words 10-year vs 5-year and lump-sum vs recurring, a table of every tested calendar (C3, M1, M2, B1, B1u, B2, C0) and the weekly/biweekly trading rules (S2, V5), plus the ten-year control charts, the DCA overlay, and the five-year control charts. Copied the five-year control charts into `findings/recurring-buys/charts/` as `five-year-control-*` (archive copies kept). Added [C-27](#c-27) (sources-first rule) and [C-28](#c-28) (findings layout and chart archive) from the Owner's 9:46–9:55 PM MST talk with Brain Architect. Backup: `FINDINGS.md.bak-20261204-2155`. (Requested by the Owner, t269u.)
- 2026-12-04 9:45 PM MST — Added a living conclusions section (C-01 through C-26), a short "How to update this page" note, and Appendix C so everything we know is listed or pointed to. Updated Round 2 from "holdout still running" to the finished information-only results in `backtests/round2-2026-12/results.md` (chain done 9:42 PM MST) and added the holdout charts. Backup: `FINDINGS.md.bak-20261204-2143`. (Requested by the Owner, t265u.)
- 2026-12-04 9:38 PM MST — Rewrote this page by category so it is easier to scan. Added a scoreboard, plain-language rankings, ten-year charts, and an archive of older five-year and one-year charts. Previous page kept in Appendix A and in `FINDINGS.md.bak-20261204-2138`. (Requested by the Owner, t261u.)
- Dec 4, 2026, 10:22 PM MST: Added C-29 and the low-fee scalping results (all 126 variants failed).
- Dec 4, 2026, 11:28 PM MST: Added the "Fees, venues and subscriptions" category (Kraken+ comparison queued).
- Dec 4, 2026, 11:37 PM MST: Fees, venues and subscriptions results added (Kraken+ study).
- Dec 5, 2026, 1:05 PM MST: Added the "Cheapest to most expensive" ranking, "Do subscriptions pay off?" and three charts to Fees, venues and subscriptions (backup: FINDINGS.md.bak-20261205-1305).
- Dec 4, 2026, 11:54 PM MST: Added the exchange and swap catalog to the fees category.
- Dec 4, 2026, 11:57 PM MST: Added the "Shorting, futures and bets" category (four studies queued).
- Dec 5, 2026, 12:00 AM MST: Jupiter marked unusable (US barred); River confirmed for the Owner's jurisdiction; Cash App and Bitstamp still unconfirmed.
- Dec 5, 2026, 12:13 AM MST: Reworded the Jupiter line as a plain fact, per the Owner's rule of no prefer/avoid lists in the brain.
- Dec 5, 2026, 12:17 AM MST: Added the head-to-head venue comparison.
- Dec 5, 2026, 12:25 AM MST: Added a side-by-side of Cash App, PayPal, Coinbase and Webull to the head-to-head. They stay in every comparison whatever their jurisdiction status (the Owner).
- Dec 5, 2026, 12:55 PM MST: Added "How results change with market conditions". Finished backtests are split into rising, sideways and falling stretches and calendar eras, before and after fees, with 16 charts and findings/market-regimes/REPORT.md. Backup: `FINDINGS.md.bak-20261205-1252`. (The Owner, t333u.)

## Correction 2026-12-06 18:42 MST (SA-15) — "V5 long-short" at line 153 is SA-V5-LS (M-0078), not M-0017

Add-only note. Nothing above was edited. Backup: `FINDINGS.md.bak-20261206-sa0915`.

Line 153 (in the Shorts allowed (SA) subsection of Later finished tests) says the least-bad finished training books included "V5 long-short +0.91% (211 trades, t = 0.14)" and that in the holdout "V5 long-short was −19.10%." Those figures are **SA-V5-LS**, a shorts-allowed variant from **M-0078** (`methods/M-0078-shorts-allowed.md`), not V5 / M-0017 (S2 ranked every other Sunday).

The figures match `backtests/2026-12-05-shorts-futures-set/results/SA/results.md`: SA-V5-LS training, 211 trades, +0.91%, t = 0.14 (line 24); SA-V5-LS holdout, 316 trades, −19.10% (line 77). The same "V5 long-short −19.10%" wording also appears in the scoreboard row at line 583, which already points at M-0078; that row is the same SA-V5-LS result, not M-0017.

M-0017 V5 (no shorts-allowed overlay) is a different book. Its fixed-window and trailing $1,000 figures, and the contaminated-holdout note, are recorded in the 2026-12-06 18:42 MST correction on `WHAT-WORKS-WHEN.md`.
