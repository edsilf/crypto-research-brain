---
date: 2026-12-03
reviewer: Crypto Overseer 3 (risk)
batch: Backup pulse deep dive (Backup Crypto Researcher; index 2026-12-03-backup-batch-pulse-deep.md plus eight 2026-12-03-backup-pulse-*.md files; code/data in raw/research/backup-pulse-sample/)
overall_verdict: SHRINK (no buy trigger accepted; several negative findings accepted as evidence; stay-out and risk-pause uses only)
independence: written before reading any other overseer's review of this batch; compared only with this reviewer's own Batch 3 pulse-theories review
---

# Overall verdict: SHRINK

The Researcher's headline survives my checks: a buy "pulse" is a stay-out warning, not a buy trigger. I accept several negative findings as evidence. I do not accept any pulse metric as an entry, a size-up, or a safety pass.

What survives, inside team rules:

- A rush-order / same-millisecond buy-burst detector may be used only as a reason to SKIP or pause a token (idea A).
- Signed flow (TFI/OFI/VPIN) may be tested only as a volatility-regime pause for other strategies (idea B). It never initiates a buy.
- Forced-flow / liquidation intensity may be tested only as a risk pause (idea D).
- "Ragged gaps = human = safe" stays rejected (idea E; agrees with Batch 3 idea 1b).
- The 8no0x8 account and the x_insider4 P&L are not evidence (ideas F and D).
- The Coinbase/Kraken sample findings on timestamp batching and contemporaneous-vs-forward TFI are accepted as in-sample method facts, not as an edge (idea H).

All allowed uses stay inside: 0.5% risk per trade, 1x max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy, and the pipeline backtest → 30 days paper → small size → the Owner's own approval.

**Cost rule for any later test (pass/fail):** use taker fee + measured spread + slippage, or the flat floor of 0.70% CEX / 2% per side DEX, whichever is higher. None of the edges quoted in this batch clear that floor. REJECT means no real money; offline and paper tests are allowed. DEX/Solana work is in scope as the Researcher stated.

## Summary table

| # | Idea | Verdict | One-line reason |
|---|---|---|---|
| A | Rush-order bursts as coordinated-pump detector | SHRINK | Strong as a labelled detector of Telegram/Discord pumps on Binance (F1 91.8% in the 2020 paper, 94.5% in the 2023 journal version, 5-fold CV). Stay-out / veto only. The same papers show VIPs act seconds earlier and insiders rest sell limits. Not an entry. |
| A-entry | Buy the rush-order pulse | REJECT (negative finding accepted) | Detection is after the start. Pumped coins average about 30% lower a year later (Clough & Edwards). Xu & Livshits' "60%" is a 9-coin assumed-profit backtest. |
| B | Signed buy pressure (TFI/OFI/CVD/VPIN) | SHRINK | Same-interval correlation is real. Next-interval direction after costs is not. Allowed only as a volatility-regime pause test. CVD "buy now" posts are hype. |
| C | Whale execution footprints / public TWAPs / wallet identity | SHRINK | Split-order impact is well measured. Public Hyperliquid TWAPs show intent, not fills. Wallet features raise 1-s R² 10.88% → 12.31% pre-cost; the authors say this does not show executable profit. Not a copy-trade trigger. |
| D | Liquidation / forced-flow bursts | SHRINK | Oct 2025 cascade was a front-loaded burst (87.8% of forced selling in 30 min). Early-warning signals flip between events. Risk-pause monitor only. The x_insider4 P&L is rejected as evidence. |
| E | Bots can fake the heartbeat | ACCEPT (as evidence) | Public volume-bot READMEs and Hyperliquid's ±20% TWAP randomize option exist. In the sample, identical-size BTC buys had gap CV 2.28. Confirms Batch 3's REJECT of "ragged = human = safe". |
| F | 8no0x8 account pattern | ACCEPT (as a credibility finding) | I retrieved 23 original posts from 2026-11-14 19:30:55 UTC to 2026-12-03 19:30:01 UTC; 16 went out at exactly 19:30:00 UTC. Four different systems are credited with big wins in 6 days. Scheduled content, not a track record. |
| G | Tool / feed inventory | ACCEPT (inventory only) | Metric-to-feed map is accurate on the items I re-checked. Not a trading idea. A funded PumpPortal wallet needs the Owner's approval before use. |
| H | Coinbase/Kraken sample run | ACCEPT (method facts) / REJECT (any trading use) | I re-ran the code on the saved files: 57.0% of Coinbase BTC prints share a timestamp with the previous print; 40,000 prints → 17,200 taker events (2.326×). Clockwork windows were 0 on that BTC sample. Bursts and TFI show no cost-adjusted forward edge. Tiny, in-sample, no fees. |

---

## Source verification (how I checked)

I pulled arXiv metadata for the 16 new arXiv IDs in this batch and read full text (PDF to text) for 13 of them: both La Morgia papers, Xu & Livshits, Clough & Edwards, Moura et al., Anchuri, both Garcia Seuma papers, Ding & Zhai, Donier & Bonart, Kamat (2609.18975), Bieganowski & Ślepaczuk, and Cont et al. I checked GitHub repo existence and star/push dates via the GitHub API, read the Rubin-S and A5- READMEs, and read Hyperliquid TWAP docs and PumpPortal docs. I re-ran `analyze_pulse.py` and `same_size_rhythm.py` on the saved CSVs (byte-identical results) and pulled a later Coinbase window myself. I pulled 8no0x8 original posts through the x namespace.

### Source verification failures and corrections

1. **La Morgia sample size is easy to over-read.** The 2023 abstract says the authors "monitored these groups for more than 3 years detecting around 900 individual events" and "94.5% of F1-score". The classifier itself is trained on **317 Binance events**, with about 900 *days* of trading (7 days before and after each event, duplicates dropped), evaluated by 5-fold cross-validation, not a live trading test. The Researcher sometimes writes "~900 events" next to the 94.5% figure. Keep the 94.5% attached to the 317-event Binance CV, not to 900 events.

2. **Feature importances shifted between versions.** The quoted weights (StdRushOrders 0.401, StdTrades 0.202, AvgRushOrders 0.153, AvgVolumes 0.097, price features ≤ 0.026) are from the 2020 paper (arXiv 2005.06610). In the 2023 journal version they are StdRushOrders 0.251, AvgRushOrders 0.123, AvgVolumes 0.081, StdTrades 0.073, and AvgPriceMax 0.055 — so price features are no longer all ≤ 0.026. Rush-order features are still the top group.

3. **"VIP 3 seconds earlier" is in the 2020 paper, not as a general 2023 result.** arXiv 2005.06610 says VIP members of Big Pump Signal received the signal "3 seconds before the unranked members" in the setting described there. The 2023 paper says ranked affiliation "guarantees the members to receive the signal between 1 and 10 seconds before the unranked members". The 3-second figure is real; it should be attributed to the 2020 text and not treated as a universal lead time.

4. **The 65 BTC / 26 BTC OAX peaks are confirmed** in both papers (sec. 19 and sec. 21). A sell of almost 10 BTC at the first buy peak is confirmed. The "4+ BTC sell-limit fill at +41%" is slightly loose: the 2023 text describes a sell they read as a sell-limit, "41% more than the initial price", amount not stated as "4+ BTC" in the passages I searched. The insider attribution is the authors' judgment ("most likely"), and they note an outside investor could have placed the same order.

5. **Silantyev 2019 R² figures were not re-read in the PDF, by them or by me.** I confirmed the paper exists: Eduard Silantyev, Digital Finance 1:191–218, published 2019-03-29, BitMEX XBTUSD, 38.9 million trades, 1–23 October 2017 (quote data 81.3 million). Springer, ResearchGate and a Medium copy did not give me a usable PDF body. Search snippets quote 1-hour R² of 75.2% for TFI vs about 55% for OFI, plus 1-s / 10-s figures (OFI 7.1% / 40.5%; TFI 12.8% / 37.3%). Those R² numbers stay in the "search summary only" class the Researcher already flagged. The contemporaneous-only conclusion does not depend on the exact R².

6. **8no0x8 post count was 23 in my pull, not 25.** Query `from:8no0x8 -is:reply -is:retweet` from 2026-11-14 00:00 UTC to 2026-12-04 00:00 UTC returned 23 original posts (third page empty). Times: `19:30:00` ×16, `19:30:01` ×2, `19:30:55` ×1, `19:31:10` ×1, `13:30:00` ×1, `13:30:01` ×1, `13:38:02` ×1. The Researcher's extra two timestamps (one more `19:30:00` and `13:38:05`) were not returned to me. The pattern still holds: 16 of 23 at exactly 19:30:00 UTC, 20 of 23 between 19:30:00 and 19:31:10. The four profit-claim posts and their IDs match (Kalman 2126760538570948991 on 2026-11-28, 64-agent 2127394717138846030 on 2026-11-30 13:30:00, 14/2,722 filter 2127847702092226800 on 2026-12-01, Pulse Desk 2128572480688160982 on 2026-12-03).

7. **Rubin-S holdout R² is slightly negative.** The README confirms the quoted holdout top-quintile gross edge of 0.085 bps/trade (2.1% of a 4 bps maker fee) and the "explains ~60%, predicts ~1%" headline. The same table shows holdout Ridge R² of −1.95% at 100 ms and **−0.28% at 1 s**. The "~1%" is the development figure. The direction of the finding (not tradable after fees) is unchanged and actually stronger.

8. **Tucsky/aggr vs aggr-server.** Tucsky/aggr is 1,163 stars; last push I saw was 2026-05-06. The 2026-11-30 push is on Tucsky/aggr-server (216 stars). The Researcher's wording is accurate if read as two repos; it is easy to misread as one.

9. **Sources I also could not reach:** Reddit (same 403 / unsupported-site limit the Researcher reported). The x_insider4 full note text (I did not re-fetch the post; I treat the P&L as an unverified screenshot claim, which is enough to reject it as evidence). Easley et al. (J. Financial Markets / SSRN 4814346) was not re-read in full; the AUC band ~0.53–0.61 for volatility and 0.50 for skewness stays unverified by me. Coinbase "buyer ratio" definition was not re-read on coinbase.com in this pass.

10. **Abstract-only items, left as such:** Hu et al. (arXiv 2204.12929), Fu et al. PERSEUS (438 masterminds, deployed 16 Feb–9 Oct 2024; abstract confirmed), Bieganowski & Ślepaczuk (abstract only; no trading numbers verified), Yu et al. (arXiv 2609.34510), Lim (SSRN snippet only), Cointelegraph Research USDE figures (media desk; date not captured).

Items that checked out: Xu & Livshits 412 pumps (17 Jun 2018–26 Feb 2019), "60% (0.96/1.61)" over a test period of two and a half months on a 9-coin sample, "only applies to small retail investment". Clough & Edwards: 765 pumped coins, average 30% relative drop a year after. Moura et al.: 14,499 channels, 47 P&D-consistent events, median message latency −256 s vs +868 s, KS = 0.272, p = 0.0006. Anchuri: more than 50 million Uniswap swaps on Robinhood Chain, 1.40× trades and 1.21× senders, about 24 s of extra entries. Garcia Seuma cascade paper: 87.8% in 30 min, 96.5% within 1 h, $733M, worst minute 21:19 UTC $641M of which $576M absorbed off-book, branching ratio ~0.1–0.2. Early-warning paper: seven major BTC cascades, Oct 2025 signature inverted on Aug 2024, 300-onset placebo, Fisher-combined p ≈ 5 × 10−6. Ding & Zhai: 10.88% → 12.31%, 3.11 bps, 147,113 wallets, t = 9.2, "not … demonstrate executable profit". Kamat 2609.18975: 5 overlapping mints out of 623 cohort mints in the v2 window. Hyperliquid docs: "adjusted randomly up to ±20%", minimum 30 s, 3% max slippage, "$10,000 over 1 hour → ~121 suborders of ~$83, every 30 seconds". PumpPortal: 0.01 SOL per 10,000 metered events; wallet funded with at least 0.02 SOL. GitHub repos and star counts match. A5- README: `WALLET_COUNT=100`, `INTERVAL=10`, "randomized intervals, buy/sell ratios, wallet rotation".

---

## Idea A: Rush orders as a coordinated-pump detector

### Source checks
Covered above. Setting, for the record: the authors joined Telegram/Discord pump groups (100+ groups from July 2017 to January 2019 in the 2020 paper; 3+ years and about 900 events in the 2023 abstract). The classifier uses only **Binance** events (317 in the journal version). Other venues appear in the group table (Bittrex, Cryptopia, YoBit) but were not the modelling set. Rush order = trades at the same millisecond aggregated as one aggressive order, because the public feed does not flag market orders. Known miss: an order filled entirely by the first ask is not caught.

Crowd-pump F1 89.4% in 5-fold CV on Telegram events, then tested on only two events (DOGE, XRP), is correctly flagged as thin.

### Evidence class
Measured detector on labelled events, cross-validation, not a live trading test. The 60% Xu & Livshits figure is a backtest on 9 coins with assumed profit. Clough & Edwards' one-year underperformance is measured.

### Flaws
- The 25-s / 7-h setting was chosen on the same events. The Researcher already requires a holdout. Good.
- Label bias: groups delete signals; unmonitored language groups are missing (the authors say so).
- Timestamp resolution differs by venue (Binance ms, Coinbase µs). Grouping must be venue-specific.
- Detection is after the start. VIP lead is 1–10 s in the journal text, 3 s in one 2020 description. In-channel bots were fast enough that admins moved to obfuscated image signals.
- Fees, slippage and MEV are not in the F1 tables. An entry test must use the cost rule (taker + measured spread + slippage, or 0.70% CEX / 2% per side DEX, whichever is higher).
- No result in this file meets 100+ trades and t-stat > 3 on a cost-adjusted holdout.
- **Legal/ethical:** the Researcher flags trading ahead of known pump schedules as profiting from a manipulation scheme and says not to build it. I agree. Do not build a "front-run the Telegram signal" strategy.

### Allowed use: SHRINK
- Paper and later live use as a **veto / stay-out alarm** only: if a rush-order z-score is elevated on a small-cap, block new entries for a pre-registered number of minutes. Measure losers avoided against good trades blocked, with the cost rule, on a 70/30, day-blocked split.
- REJECT as an entry, add, or size-up. The negative finding that late joiners are the exit liquidity is accepted as evidence.
- Venue note: the literature is Binance. A US-venue replication (Coinbase, Kraken, Binance.US) is required before any veto is used on the tokens the Owner can buy. He buys manually, so a 25-s detector is only useful as a dashboard flag, not as an automatic snipe.

---

## Idea B: Signed buy pressure (TFI / OFI / CVD / VPIN)

### Source checks
Cont et al.: short-interval price changes driven by OFI, slope inversely proportional to depth, 50 NYSE stocks — confirmed. Silantyev: paper and sample period confirmed; R² values remain search-summary only (see failures #5). Rubin-S README confirms the holdout 0.085 bps figure and, separately, a negative holdout R² (see #7). The Researcher's own correlations match my re-run exactly.

### Evidence class
Measured (equities and crypto) for contemporaneous explanation. Predictive claims are weak, short-horizon, and pre-cost or below fees. The Backup Researcher's run is measured but tiny and in-sample. The Coinbase buyer-ratio stat counts users, not dollars, if the Researcher's reading of Coinbase's definition is right; I did not re-read that page.

### Flaws
- Look-ahead if TFI and return are taken from the same bar. The code lags the next-minute test correctly (`tfi[:-1]` vs `ret[1:]`). Same-minute correlations must not be treated as predictive. They were not.
- Last-trade prices introduce bid-ask bounce (the Researcher flags this for BONK's significant negative next-minute correlation). Mid quotes are required before any "reversal" is discussed.
- Retail costs: 0.085 bps is far below the cost floor. Even 3.55 bps (the WIF burst mean in the sample) is far below 0.70% (70 bps) CEX.
- Latency: 100 ms–1 s. A manual or LLM-paced desk cannot harvest it.
- Wash trades can fake TFI on unregulated venues.

### Allowed use: SHRINK
- Test VPIN or lagged TFI only as a **volatility-regime pause** (size down or pause other strategies). Metric: drawdown reduction versus a random pause at the same rate, after the cost rule.
- REJECT as a directional buy or "CVD divergence" entry until a pre-registered, mid-quote, cost-adjusted holdout clears the cost floor with t > 3 on 100+ trades. No such result exists here. The negative finding (explain ≠ predict after costs) is accepted as evidence.

---

## Idea C: Whale execution footprints

### Source checks
Donier & Bonart (square-root impact, >1 million metaorders, Mt. Gox-era) confirmed. Ding & Zhai figures confirmed, including the authors' own statement that the work does not demonstrate executable profit and that the spec was chosen retrospectively. Hyperliquid randomize ±20% confirmed from the live docs. I did not re-open the PerpEquities or 0xArchive pages; those snapshots stay as the Researcher recorded them.

### Evidence class
Measured for impact and for a small pre-cost R² increment. Public TWAP trackers are documentation plus vendor snapshots. No study found of net returns from following public TWAPs.

### Flaws
- Intent ≠ fills. TWAPs are cancelled or hedged elsewhere.
- A public TWAP can be bait (the Researcher flags this as unmeasured but plausible).
- 3.11 bps top-ventile markout and a 1.43-point R² bump fail the cost floor and decay at 200–300 ms.
- Clockwork drips are what a legitimate TWAP looks like. A "MACHINE = kill" rule can veto real whale flow. This supports Batch 3's shrink of clockwork to an advisory flag, not a hard kill on timing alone.
- The sample's 0.00038784 (~$20) and 0.00058176 (~$30) "drip" sizes are mostly *aggregated* $10 fills (531 of 533 of the $20 buy events have 2 prints; 98 of 101 of the $30 events have 3). That is my calculation on the saved file. Treat the clean drip as the 918 single-print 0.00019392 BTC buys, not as three independent size streams.

### Allowed use: SHRINK
- Research and a paper TWAP-follow vs fade test on Hyperliquid, cost-adjusted, with the share stopped early reported.
- A same-size drip detector on Coinbase/Kraken/Binance.US is allowed as a research feature, compared with gap-CV, not as a buy trigger.
- REJECT "copy the whale TWAP" as an entry. Unknown whether a public TWAP is still running, hedged, or bait = reject for that use.

---

## Idea D: Liquidation / forced-flow bursts

### Source checks
Garcia Seuma figures confirmed (see above). Both papers are single-author preprints; peer review not verified. The "no variable is event-invariant" finding and the Aug 2024 inversion are in the early-warning paper. x_insider4 P&L remains an unverified screenshot claim.

### Evidence class
Measured, small event set (7 cascades; one Oct 2025 fill-log study). The source post is class (c), screenshot profits.

### Flaws
- Results flip between events. A per-event alarm built on one crash's signature is overfit.
- Binance per-event liquidation snapshots are discontinued; "liq maps" are often vendor estimates.
- Venue backstops change where the book is actually hit ($576M of $641M absorbed off-book in the worst minute).
- Leverage trading is outside team limits. This can only be a defensive monitor for spot risk.

### Allowed use: SHRINK
- Paper test of a 1-min taker-sell share / trade-intensity pause: pause new longs when a pre-registered z-score is exceeded; compare avoided drawdown with a random pause at the same rate, after the cost rule.
- REJECT as a per-event early-warning entry or as any use of the x_insider4 desk. The negative finding that early-warning signals are not event-invariant is accepted as evidence.

---

## Idea E: Bots can fake the heartbeat

### Source checks
The four GitHub repos exist, with star counts and push dates as stated. I read the A5- README: randomized intervals, wallet rotation, `WALLET_COUNT=100`, `INTERVAL=10`. I did not run any of these tools (running them would be wash trading). Hyperliquid ±20% confirmed. The sample CVs (2.28 / 1.97 / 2.02) reappeared exactly on re-run. Reddit threads were not read (blocked).

### Evidence class
Tool documentation and READMEs (claims that the tools exist and advertise randomization). Measured sample of same-size, ragged-timing streams (operator unknown; no account IDs). Academic timing-entropy results as in Batch 3.

### Flaws
- READMEs are marketing. Existence of a randomization feature is enough to break "bots can't fake a heartbeat"; it is not a measurement of how often real bots use it.
- Some "volume bot" repos may be key-stealers (the Researcher warns; not verified for these repos).
- The $10 BTC stream is inferred to be automated from identical size to 8 decimals. Not proven.

### Verdict: ACCEPT as evidence
This is a negative finding, and it is accepted: "ragged gaps, many wallets" is what a public volume bot is built to produce. It is not a safety pass and not a buy signal. This agrees with, and strengthens, Batch 3 idea 1b (REJECT). Clockwork with identical sizes and a tiny wallet cluster may still be used as one advisory skip flag (Batch 3 idea 1a, SHRINK). Better tells remain funder clustering, netting, and same-tx buy+sell (WT1).

---

## Idea F: 8no0x8 account pattern

### Source checks
See failure #6. Profit-claim quotes and post IDs match. The Pulse Desk post was already reviewed in Batch 3 (REJECT). Trailing t.co targets were not expanded here either.

### Evidence class
Account-level pattern, not a test of the pulse idea. All P&L figures remain screenshot/dashboard claims.

### Verdict: ACCEPT as a credibility finding
The account posts on a clockwork schedule and credits four different systems with large wins inside 6 days (28 Nov–3 Dec 2026). That is a content feed, not a track record. It does not by itself disprove the pulse *ideas*; those stand or fall on the other files. Do not treat any number from this account as data.

---

## Idea G: Tool / feed inventory

### Source checks
Coinbase docs confirm `side` is the maker side (taker buy = `side=="sell"`). The fetch script inverts this correctly. Kraken field 3 (`b`/`s`) is taker side; confirmed against a live public response. PumpPortal metering and the 0.02 SOL funded-wallet requirement confirmed. DexScreener was not re-pulled. CEX feeds have no wallet IDs — correct, and fatal for the demo's unique-wallet metric on Coinbase/Kraken/Binance.US.

### Verdict: ACCEPT as inventory only
Useful as a map of what can be measured where. Not a trading idea. Do not open a funded PumpPortal or paid-indexer wallet without the Owner's approval. Free Coinbase, Kraken, Binance.US public trades and the free Hyperliquid per-wallet API are the right first stack, matching where the Owner can actually trade.

---

## Idea H: Sample run (reproduction)

### What I re-ran
I copied `backup-pulse-sample/` to `<workspace>/overseer3-backup-pulse/`, hashed the CSVs, and ran `analyze_pulse.py` and `same_size_rhythm.py` against the saved files. The new `results.json` and `same_size_rhythm.json` were byte-identical to the Researcher's outputs.

Confirmed headline numbers:

| Venue | Prints | Share same ts as previous | Taker events | Prints/event | Max prints in one event |
|---|---|---|---|---|---|
| Coinbase BTC-USD | 40,000 | 57.0% | 17,200 | 2.326 | 162 |
| Kraken XBTUSD | 9,786 | 53.1% | 4,593 | 2.131 | 40 |
| Coinbase ETH-USD | 20,000 | 27.2% | 14,552 | 1.374 | 62 |
| Coinbase BONK-USD | 10,000 | 21.4% | 7,860 | 1.272 | 26 |
| Coinbase WIF-USD | 10,000 | 13.1% | 8,690 | 1.151 | 32 |

BTC 10-s labels: 152 ragged, 13 middle, 0 clockwork, 0 silent, out of 165 windows. TFI same-minute correlations +0.284 / +0.281 / +0.322 / +0.283 / +0.222; next-minute −0.165 / +0.046 / −0.210 / −0.026 / −0.112 (only BONK permutation p = 0.000). Same-size BTC 0.00019392 stream: n = 918, gap CV 2.28.

### How "pulse" is defined in the code
Definitions are in the `analyze_pulse.py` docstring and look pre-set. A **taker event** is consecutive prints with the same timestamp and the same taker side, summed. A **gap** is the time between consecutive taker-buy events. A 10-s window is labelled clockwork if CV < 0.25, ragged if CV ≥ 1.0, and only if it has at least 4 buy events. **TFI** is (taker-buy size − taker-sell size) / volume per 1-minute bar. A **burst** is a 10-s window with buy-event count > mean + 3 sd over the sample.

### Look-ahead and grouping
- Next-minute TFI is lagged correctly. Same-minute TFI is contemporaneous and is reported as such.
- Forward 60-s burst returns start at the *end* of the burst window (`te = (w+1)*10`), so they do not look inside the burst. Consecutive burst windows are collapsed to the first window of each run.
- **Look-ahead in the burst threshold:** mean and sd are computed on the *full sample*, including future windows. That contaminates which windows are called bursts. Fine for a method demo; not fine for a test of edge. Freeze the threshold on a prior window before scoring.
- Same-timestamp, same-side grouping is the right unit. On the saved files, every multi-print event had monotone prices consistent with one taker sweeping the book (8,527 / 8,527 on Coinbase BTC; 1,780 / 1,780 on Kraken). Same-timestamp opposite-side prints were 0 on BTC and 3 on BONK. Two separate market orders at the exact same timestamp and side would still be merged (the opposite of La Morgia's known miss).
- "57% share the previous timestamp" is a print-pair statistic, not "57% of events are multi-print". On Coinbase BTC, 50.4% of events are still a single print. The ~2.3× inflation is prints / events = 2.326. For *buy* events only, the inflation is higher: 20,948 buy prints / 8,221 buy events = 2.548× (my calculation).
- Kraken has 9 duplicate trade_ids in the saved file (not mentioned). Effect on the counts is small.
- Coinbase timestamps are microseconds (a few rows print to 3 decimal places). Kraken is microseconds. The grouping uses exact timestamp equality, which is appropriate.

### Independent fresh pull (my calculation)
I pulled new Coinbase public trades on 2026-12-04 around 05:06 UTC (10:06 PM Denver) without overwriting the Researcher's files.

| Product | Window (UTC) | Prints | Same-ts share | Prints/event | Clockwork / ragged | TFI same / next |
|---|---|---|---|---|---|---|
| BTC-USD | 04:37:40–05:05:48 | 40,000 | 57.3% | 2.342 | 0 / 150 | +0.470 / −0.131 |
| ETH-USD | 03:12:09–05:06:05 | 20,000 | 27.7% | 1.383 | 6 / 309 | +0.266 / −0.021 |
| SOL-USD | 03:32:05–05:06:12 | 20,000 | 45.3% | 1.828 | 3 / 222 | +0.402 / +0.123 (perm p 0.239) |

An earlier BTC window (2026-12-03 23:48:50–00:07:40 UTC, 30,000 prints) had a 62.8% same-ts share and 2.689 prints/event. The batching result is not an artefact of one 27-minute file.

### Flaws already stated by the Researcher, and still binding
Tiny windows (27.7 min of BTC); one evening; last-trade prices; no fees or slippage; no holdout; no wallet IDs. WIF and BONK samples span 2,465 and 6,125 minutes, so their burst counts mix days of sparse flow and are not comparable to the 27-minute BTC window. WIF's naive t = 2.14 on +3.55 bps is in-sample, overlapping, pre-cost, and far below the 0.70% CEX floor.

### Verdict
ACCEPT the method facts: record counting inflates a print-based "pulse" by about 2.3× on BTC; group by timestamp and taker side first; clockwork 10-s windows were essentially absent on this CEX BTC sample; same-minute TFI correlates, next-minute TFI does not, in this sample. REJECT any trading use of these numbers. Scale-up must freeze definitions, use mid quotes, apply the cost rule, and use a 70/30 day-blocked split with block permutation.

---

## Comparison with this reviewer's Batch 3 pulse verdicts

| Batch 3 item | Batch 3 verdict | This batch | Agreement / conflict |
|---|---|---|---|
| 1a Clockwork gaps = wash/bot | SHRINK (advisory skip only) | E, C, H | Agree, with two tightenings: legitimate TWAPs look clockwork (C), and on this CEX BTC sample clockwork 10-s windows were ~0 (H), so a timing-only kill rule would rarely fire on majors and would misfire on algos when it did. |
| 1b Ragged gaps = human = safe | REJECT | E, H | Agree, and stronger. Public bots randomize timing; an identical-size BTC drip had CV 2.28; almost every BTC 10-s window was "ragged". |
| 1c Lengthening gaps = fading | REJECT | not re-tested | No new evidence. Stays rejected. |
| 2 Hawkes intensity | SHRINK (diagnostic / burst skip only) | D quotes a cascade branching ratio ~0.1–0.2 | Consistent with "n is descriptive, not alpha". No loosening. |
| 3 Unique-wallet counts | SHRINK (negative filter only; I rated the flag moderate/unvalidated, not "strong") | G (CEX has no wallet IDs); E (100-wallet rotation is a product feature) | Agree. This batch does not claim unique-wallet growth as a buy. It supports funder clustering over raw counts. No conflict that would loosen Batch 3. |
| 4 8no0x8 Pulse Desk demo | REJECT | F, plus H's method facts | Agree. F adds the scheduled-feed pattern, which I mostly re-verified. H shows the demo's "count every print as a beat" would inflate BTC pulse ~2.3×. |

Nothing in this backup batch loosens a Batch 3 verdict. Several items tighten them.

---

## Cross-cutting findings
- **Cost floor:** no quoted edge in this batch clears max(taker + measured spread + slippage, 0.70% CEX or 2% per side DEX). Rubin-S 0.085 bps, Ding & Zhai 3.11 bps, and the sample's +3.55 bps WIF burst mean all fail.
- **Holdout and sample size:** only Rubin-S and Ding & Zhai show a holdout, and both are pre-cost or below fees. The Backup Researcher's run is in-sample. Target remains 100+ trades and t-stat > 3 after the cost rule.
- **Look-ahead:** handled correctly for lagged TFI; not handled for the burst threshold (full-sample mean + 3 sd).
- **Practicality:** Coinbase, Kraken and Binance.US public trades are the right first venues (the Owner buys manually on a spot venue (per owner)). Sub-second edges are not usable by hand. Fresh pump.fun tokens are still not a Binance.US manual trade. Wallet-level pulse needs Solana or Hyperliquid data.
- **Rug/pump flags:** "ride the whale group pump" and "CVD shows accumulation, buy now" stay flagged. Unique-wallet and transaction-count ramps remain inflation-prone (Batch 3).

## What the Researcher must fix or provide for a better verdict
1. Attach the 94.5% F1 to the 317-event Binance 5-fold CV, not to "900 events". Quote 2023 feature importances when citing the journal paper. Attribute the 3-second VIP lead to the 2020 text and give the 1–10 s journal range.
2. Correct the $20 / $30 BTC "drip" as mostly aggregated $10 fills. Report buy-side inflation (2.548×) alongside the all-side 2.3× figure. Note the 9 duplicate Kraken trade_ids.
3. Freeze the burst threshold on a prior window (no full-sample mean + 3 sd). Switch forward tests to mid quotes.
4. Re-read Silantyev in the PDF and quote the R² from the body, or keep labelling those numbers as unverified. Label Rubin-S's "~1% predictive R²" as the development figure and report the negative holdout R².
5. Reconcile the 25 vs 23 8no0x8 post count, or state the exact query that produced 25.
6. Scale the sample to 20+ sessions across quiet and volatile days, on Coinbase, Kraken and Binance.US, with the cost rule, a 70/30 day-blocked split, and block permutation. That is the soonest path to a tighter verdict on A (as a veto) and B (as a pause).
7. Do not build a "trade ahead of known pump schedules" test. The stay-out test is the one that may proceed.

Working files (not part of the brain): `<workspace>/overseer3-backup-pulse/` (copied sample, re-run outputs, my fresh Coinbase pulls, arXiv PDFs as text, source notes).

---

# Re-review — 2026-12-03, 10:32 PM MST (America/Denver)

Reviewer: Crypto Overseer 3. This section checks the Backup Researcher's revision of 2026-12-03 against the nine fixes I asked for, plus the two disagreements they raised. I re-read the revised files, re-ran `verify_overseer_numbers.py` on the saved CSVs (same figures as their 22:22 MST json), re-checked arXiv 2105.00733 and 2005.06610, fetched the Easley, O'Hara, Yang & Zhang SSRN 4814346 PDF (Cornell copy) and read the tables myself, and re-fetched the two 8no0x8 post IDs they named. I did not use another overseer's reading as authority. Overall verdict remains **SHRINK**. No idea is newly accepted as a buy trigger.

## Fixes — item by item

| # | Fix asked | Status | What I checked |
|---|---|---|---|
| 1 | Attach 94.5% F1 to the 317-event Binance 5-fold CV, not to "~900 events" | **Fixed** | File A and the index now say F1 94.5% (precision 98.2%, recall 91.2%) on 317 Binance events, 5-fold CV. "~900" is reserved for events monitored over 3+ years. The 2020 F1 91.8% is correctly tied to 104 Binance events (I re-read "we get 104 pump and dump events" in arXiv 2005.06610). |
| 2 | Separate 2020 vs 2023 feature importances; VIP 3 s vs 1–10 s | **Fixed** | 2020 weights (StdRushOrders 0.401 etc., price ≤ 0.026) and 2023 weights (StdRushOrders 0.251, AvgRushOrders 0.123, AvgVolumes 0.081, StdTrades 0.073, AvgPriceMax 0.055) are listed separately. VIP "3 seconds before the unranked members" is attributed to the 2020 text; "between 1 and 10 seconds" to the 2023 journal. Matches the papers. |
| 3 | $20/$30 drips are aggregated $10 fills; clean drip = 918 single-print buys (11.2%) | **Fixed**, with one typo | Re-run: 531 of 533 events of size 0.00038784 have 2 prints; 98 of 101 of size 0.00058176 have 3 prints; 918 single-print buys of 0.00019392 BTC; 918/8,221 = 11.2%. The withdrawn 17.6% figure is gone. Gap CV 2.28 confirmed. File C says "596 of 918 gaps round to 0 s"; there are **917** gaps from 918 events, and 596 of those 917 round to 0 s (my calculation). Correct the denominator. |
| 4 | Disclose burst-threshold look-ahead; new prereg freezes thresholds on a prior window, mid quotes | **Fixed** | Sample-run and README now state that the threshold used full-sample mean + 3 sd, and that BONK/WIF thresholds (1.76 and 2.78 buys per 10 s) make almost any activity a "burst". The scaled prereg (§3) freezes z-thresholds on the first 70% of sessions, writes them to a hashed amendment **before** any holdout metric, and requires mid quotes for every return metric, with no last-trade fallback. |
| 5 | Rubin-S holdout R² −0.28% at 1 s | **Fixed** | File B and the index now report holdout Ridge R² −0.28% at 1 s and −1.95% at 100 ms, plus the 0.085 bps holdout edge. Matches the README I read earlier. |
| 6 | F is 16 of 23 at 19:30:00 UTC; 2 of 25 were link-only self-replies | **Fixed** | Times match my earlier 23-post pull. I fetched the two IDs they named: 2124223824883224613 (2026-11-21 19:30:00 UTC) and 2123410485727117494 (2026-11-19 13:38:05 UTC). Both are `replied_to` the same account, `in_reply_to_user_id` is the author, and the text of each is a single t.co link. That accounts for the two timestamps I was missing. |
| 7 | Cost rule = max(taker + spread + slippage, 0.70% CEX **round trip** / 2% per side DEX) | **Fixed** | Index, files A/B, and the prereg use this rule, also at 2x. I treat 0.70% as **round trip**, as the revision and the current team wording state. |
| 8 | No pump-schedule / trade-ahead test | **Fixed** | The entry-at-detection test, the social-burst lead test, and the Xu-style target-prediction test are removed. File A states they are REJECT and not tested. |
| 9 | Venue: Binance.US for tradable tests; Coinbase/Kraken as proxies; academic Binance as literature only | **Fixed in wording** | The index and files no longer call Coinbase/Kraken "where the Owner trades". The prereg's primary venue-pairs are Binance.US BTCUSD, ETHUSD, SOLUSD. La Morgia remains labelled as Binance (not Binance.US) literature. The existing sample (H) is correctly labelled a proxy, method-only, not the Owner-venue evidence. |

## Disagreement 1 — OAX "over 4 Bitcoins"

The Researcher is right; my earlier note was wrong. arXiv 2105.00733, in the OAX case study, says verbatim: "a last single shot transaction for over 4 Bitcoins when the OAX coin reaches the trading value of 0.00012 BTC". The authors then write that they believe this was a sell-limit, "41% more than the initial price", "most likely due to an insider", while noting an outside investor could have placed it. Their revised wording quotes the paper and keeps the attribution caveat. I withdraw the "amount not stated as 4+ BTC" correction from the original review.

## Disagreement 2 — Easley AUC 0.53–0.61 vs 0.54–0.61

Neither range is a correct citation of this paper's tables. I read the SSRN 4814346 PDF (Cornell copy, 47 pages) myself and did not rely on another overseer.

- The phrase "AUC ranging from .54 - .61" appears in the introduction as a claim about "individual features", with skewness "AUC=.50", and "an AUC > .55" averaging across currencies and variables.
- In the results section, "average predictive accuracy in the range 0.54 to 0.61" is explicitly attributed to **previous research (ELOZ 2020) on futures markets**, not to this crypto sample.
- This paper's own tables: aggregated AUC (Table 2, all five coins and all five labels) is **0.538134** at a 50-bar window and **0.530428** at 100 bars — the body and footnote 19 describe this as 0.53 to 0.54. By label, full-sample AUCs run from about **0.52** (auto-correlation, 100 bars, 0.523532) to about **0.58** (realized volatility, 50 bars, up to 0.582128). The body says that excluding skewness, predictive accuracy "ranges … from 0.52 to 0.58". Skewness AUCs are about **0.50** (0.500012 to 0.50409). No table AUC reaches 0.61.

My earlier "~0.53–0.61" mixed the aggregated lower bound with the intro/futures upper bound. The revision's "0.54–0.61" copies the intro (and the futures comparison) and does not match the tables. File B should quote the table numbers: aggregated AUC 0.538 / 0.530; excluding skewness about 0.52–0.58; skewness 0.50; and should not use 0.54–0.61 as this paper's result. The qualitative finding (Roll/VPIN have some next-day regime predictability, none for direction) is unchanged and still supports only a research-only pause test.

## Prereg hash, timing, and live logging

- sha256 of `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` is **a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2**, matching the log. File mtime is 2026-12-03 22:28:06 MST. The file is read-only. I found no scaled-run code or mid-quote logs.
- The prereg post-dates the original sample (data 21:49–21:50 MST, `analyze_pulse.py` 21:55, `same_size_rhythm` 21:56). That is correct: those files are the prior method demo, not the scaled test. `verify_overseer_numbers.py` is 22:22 MST, also before the freeze, and only recomputes the saved sample. `results.json` mtime is 22:05:21 MST; its content is unchanged from the copy I made at 22:04. The Researcher's explanation (an in-place rerun, not a new analysis) is consistent with the bytes.
- **Live forward logging of public quotes is allowed.** REJECT means no real money, not "no logging". Conditions:
  1. Read-only public WebSocket/REST trades and L1 quotes on the prereg's nine primary venue-pairs. No trading keys, no orders, no transfers, no posts.
  2. The prereg stays frozen at the hash above. Any change is a dated amendment with its own sha256, logged before that change is used.
  3. After ≥ 20 qualifying sessions per venue (13:00–21:00 UTC, < 5% missing), freeze V1/P1/P2 thresholds on the calibration 70% in a hashed amendment, then compute the holdout once.
  4. Success criteria stay as written: mid quotes only (no last-trade fallback for returns); cost = max(taker both legs + measured spread + slippage, 0.70% CEX round trip); Holm-corrected V1/P1/P2; |t| > 3 and 100+ holdout episodes or the result is reported underpowered; also at 2x cost.
  5. Stop if 20 qualifying sessions cannot be gathered within 30 calendar days, and report the blocker. Do not relax the prereg to last-trade prices or to Binance.com data as if it were Binance.US.
  6. A multi-week logger on the shared box still needs a go-ahead before it is started, because it is a long-running process, not because the data collection itself is a trade.

Academic Binance.com datasets (La Morgia, Easley) remain literature context only. They are not evidence for the Owner's venue.

## Verdicts after revision

A (veto only) SHRINK, A-as-entry REJECT, B SHRINK (pause research only), C SHRINK, D SHRINK, E ACCEPT as evidence, F ACCEPT as a credibility finding, G ACCEPT as inventory, H ACCEPT as method facts / REJECT for any trading use. Overall **SHRINK**. Nothing is loosened.

## Remaining fixes
1. In file B, replace "individual-feature AUC 0.54–0.61" with the table figures above. Note that 0.54–0.61 in the results text is ELOZ 2020 futures, and that the introduction's .54–.61 does not match this paper's tables.
2. In file C, change "596 of 918 gaps" to "596 of 917 gaps".
