---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Backup batch — pulse-buy deep dive (Backup Crypto Researcher, status backup draft-for-overseer-review)
inputs:
  - <brain-root>/raw/research/2026-12-03-backup-batch-pulse-deep.md (index)
  - 2026-12-03-backup-pulse-rush-orders-coordinated-pumps.md
  - 2026-12-03-backup-pulse-signed-flow-imbalance.md
  - 2026-12-03-backup-pulse-whale-execution-footprints.md
  - 2026-12-03-backup-pulse-liquidation-bursts.md
  - 2026-12-03-backup-pulse-bots-fake-the-heartbeat.md
  - 2026-12-03-backup-pulse-8no0x8-account-pattern.md
  - 2026-12-03-backup-pulse-tool-stack-devices.md
  - 2026-12-03-backup-pulse-sample-run.md
  - <brain-root>/raw/research/backup-pulse-sample/ (code, data, results)
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was touched under reviews/. Cross-check is against this reviewer's own batch-03 file, 2026-12-03-batch-03-pulse-theories-review.md.
spot-check tools: arXiv API (16 IDs) + full-text of La Morgia 2005.06610 / 2105.00733, Xu 1811.10109, Ding & Zhai 2611.05218, Anchuri 2610.35738; author's 2018 Medium write-up of Silantyev (journal PDF not obtained); Rubin-S GitHub README; Coinbase Exchange trade-side docs; independent re-run of analyze_pulse.py and a separate Python recount on the CSVs; x namespace get_users_posts for 8no0x8 (user id 1501686387774476295), 2026-11-14 to 2026-12-04, exclude replies/reposts.
---

# Overall verdict

**SHRINK (research and stay-out/veto use only). Nothing in this deep dive advances toward trading.**

The Backup Researcher's headline is right: pulse methods, at best, warn you to stay out; they are not an entry. That matches this reviewer's batch-03 verdict. The new work strengthens two rejections (ragged gaps as a safety tell; the 8no0x8 P&L as evidence) and upgrades one research flag (rush-order bursts are a much better labelled pump detector than the Hawkes-burst screen in batch 03). The Coinbase/Kraken sample is a useful method demo and the 57% / 2.3× batching figures reproduce, but it is too small, in-sample, and cost-free to be an edge test.

# Per-idea verdict table

| # | Idea / claim | Verdict | Main reason |
|---|---|---|---|
| A1 | Rush-order burst as a **detector** of coordinated Telegram/Discord pumps (stay-out / veto) | **SHRINK** | Strong labelled evidence: La Morgia RF, 25-s chunks, F1 91.8% (2020, 5-fold) and 94.5% (TOIT 2023; precision 98.2%, recall 91.2%) on ~900 monitored events. Features are rush-order and trade bursts, not price. Still a veto, not a pass: venue is mainly Binance/Yobit/Bittrex/Cryptopia; 25-s/7-h settings were chosen on the same events; labels are groups the authors could find. |
| A2 | Rush-order detection as an **entry** | **REJECT** | Detection is defined from the moment the pump starts, in 25-s chunks. In the OAX/Binance case study, buy volume is near zero at the open, then peaks at second 19 (~65 BTC, VIPs) and second 21 (~26 BTC, common members). A 25-s detector fires at or after that burst. Ranked members get the signal earlier (2020 text: 3 s; 2023 journal: 1–10 s). Clough & Edwards: 765 pumped coins, average ~30% relative drop one year after. Xu & Livshits' "60%" is a 9-coin assumed-profit backtest; do not build a pre-signal entry (legal/ethical flag already in the file). |
| B1 | TFI/OFI/CVD **explains same-interval** price moves | **ACCEPT** (background) | Cont et al. (equities); Silantyev (BitMEX, contemporaneous only); Rubin-S README (~60% of 1-s mid move after the fact); the sample's same-minute correlations +0.22 to +0.32 on all five series. |
| B2 | TFI/OFI as a **directional trigger** for the next interval | **REJECT** | Predictive R² is tiny (Rubin-S: ~1% ahead; holdout top-quintile 0.085 bps/trade = 2.1% of a 4 bp maker fee, "isn't tradable at VIP 0"). Sample next-minute correlations are mixed and not positive. Easley et al.: VPIN predicts vol/kurtosis shifts (AUC ~0.53–0.61), not direction (skewness AUC 0.50). |
| B3 | VPIN/TFI as a **volatility-regime pause** for other strategies | **SHRINK** (research-only) | The Easley result is about next-day distributional change, not a trade. Needs a pre-registered pause test vs a random pause. |
| B4 | Coinbase "buyers outnumber sellers" / buyer ratio | **SHRINK** (sentiment colour only) | Counts users, not dollars, per Coinbase's own definition as reported. |
| C1 | Whales split flow into metaorders / TWAPs (square-root impact; public Hyperliquid TWAPs) | **ACCEPT** (description) | Donier & Bonart; Hyperliquid docs (30-s minimum, optional ±20% size randomize). "Intent, not outcome" is the right bound (cancellations, hedges). |
| C2 | Follow public TWAPs / copy wallet-identified flow | **REJECT** | Ding & Zhai: wallet features raise 1-s OOS R² 10.88% → 12.31% (t = 9.2), top-ventile markout 3.11 bps, pre-cost; authors say this does not demonstrate executable profit. No measured net-return study of following public TWAPs. |
| C3 | "Clockwork = MACHINE" would also flag legitimate TWAP drips | **ACCEPT** as a qualifier on the batch-03 veto | Documented interval + optional jitter. Tightens, does not relax, the earlier SHRINK on clockwork-as-wash. |
| D1 | Forced-flow / liquidation cascade as a **risk pause** | **SHRINK** (defensive monitor only) | Garcia Seuma: Oct 2025 cascade front-loaded (quoted 87.8% of post-onset forced selling in 30 min — body not re-read). Leverage use is outside the risk limits. |
| D2 | Per-event early warning (taker-flow variance, "Liq Mapper") | **REJECT** | Same author: no variable is event-invariant; the Oct 2025 signature inverted on Aug 2024; variance compression is population-level only. |
| D3 | x_insider4 "$120 → $2,945" desk | **REJECT** (not evidence) | Screenshot claim; no fills, wallet, or code. |
| E1 | Bots can and do randomize timing and wallet counts, so "ragged = human = safe" fails | **ACCEPT** | Public volume-bot READMEs advertise 100-wallet rotation and random 30–120 s intervals; Hyperliquid offers ±20% TWAP size jitter; the sample's identical-size BTC drip (918 fills of 0.00019392 BTC in 27.7 min) has gap CV 2.28. Combined with batch 03's timing-entropy result (3.33 vs 3.17). |
| E2 | MACHINE / clockwork as a wash veto | **SHRINK** (lazy-bot veto only) | Still fair for unsophisticated bots; misses jittered bots and can hit real TWAPs. Absence of clockwork cannot clear a token. |
| F | 8no0x8 account pattern (scheduled posts, four systems in 6 days) | **REJECT** as evidence; **hype** as a source | Posting-time count confirmed (see below). P&L figures remain unverified dashboards. The pulse *idea* is tested in the other files, not by this account. |
| G | Tool-stack inventory (feeds for each Pulse Desk metric) | **ACCEPT** as inventory, not a trading idea | CEX feeds have no wallet IDs, so the demo's "wallets exploded 1,140 → 3,912" cannot be computed on Coinbase/Kraken. PumpPortal trade stream needs a funded wallet: that requires the Owner's approval and sits outside the no-funds-moving rule until then. |
| H1 | Sample findings: timestamp batching, almost no clockwork on CEX BTC, same-size drips with ragged timing, TFI explain ≠ predict | **ACCEPT** as a method demo | Independent reproduction matches (details below). Author correctly labels the run as tiny and in-sample. |
| H2 | Sample burst → next-60 s returns as evidence of (no) edge | **REJECT** as an edge test | No fees, last-trade prices, in-sample 3-sd threshold (lookahead), n = 1 burst episode on BTC. On BONK/WIF the threshold is 1.76 / 2.78 buys per 10 s, i.e. almost any activity on a quiet book. |

# Source spot-check results

**La Morgia — verified, with one version note.** Dataset is Telegram/Discord-organised pump groups, monitored "more than 3 years", "around 900 individual events". Main exchanges in the group table: Binance, Yobit, Bittrex, Cryptopia (plus a Yobit-as-organiser case study). Rush orders: trades filled at the same millisecond, grouped as one aggressive order; orders filled entirely by the first ask are missed. 2020 paper (arXiv 2005.06610, published 2020-05-04): best F1 at 25-s chunks / 7-h window; fastest 5-s / 50-min; RF 5-fold at 25 s is precision 93.7%, recall 91.3%, F1 **91.8%**; Kamps & Kleinberg 1-hour thresholds F1 26.8–60.5%; feature importances StdRushOrders 0.401, StdTrades 0.202, AvgRushOrders 0.153, AvgVolumes 0.097, price features ≤ 0.026. Journal version (ACM TOIT; arXiv 2105.00733): F1 **94.5%** at 25 s, "98.2% of precision and 91.2% recall". Crowd-pump retrained detector: F1 89.4% in 5-fold CV on Telegram events, tested on only two crowd events. OAX/BPS case: near-zero volume in the first seconds, buy peaks ~65 BTC at second 19 and ~26 BTC at second 21, ~10 BTC sell at the first peak, a 4+ BTC sell at 0.00012 BTC (~41% above the start) "most likely" an insider. **Does 25 s leave room to enter?** No, not usefully: the labelled burst is already underway, and ranked members are earlier. The 2020 BPS text says affiliation "guarantees the members to receive the signal 3 seconds before the unranked members." The 2023 journal wording is "between 1 and 10 seconds." The OAX peaks themselves are 2 s apart. Cite the version; the 3-second figure is not a journal result.

**Imbalance papers — verified where checked.** Cont, Kukanov & Stoikov 1011.6402 (2010-11-29) exists. Rubin-S/order-flow-imbalance README (fetched 2026-12-03): pre-registered 2026-10-18, holdout run once; "explains about 60% of a 1-second BTC perp mid move after the fact, but predicts only about 1%"; Q5 holdout 0.085 bps/trade (820 trades) = 2.1% of a 4 bp maker fee; "isn't tradable at VIP 0." Matches the file. Hobbyist, 7 short days, one asset — grade it as measured-but-narrow, which the file already does. Easley et al. and Bieganowski & Ślepaczuk were not re-read in the body.

**Silantyev R² — confirmed from the author's 2018 write-up, not from the 2019 journal PDF.** Digital Finance 1:191–218, published 2019-03-29, DOI 10.1007/s42521-019-00007-w, BitMEX XBTUSD 1–23 Oct 2017, 38.9M trades: these bibliographic facts check out. The 1-hour figures (TFI R² 75.2%, "20% higher" than OFI, i.e. about 55%) appear in Ed Silantyev's Medium essay of 2018-05-04, same dataset and intervals. I did not obtain the journal PDF, so a typesetting change between essay and article is still possible. The file already flagged this as a search-summary citation; the numbers now have a primary-author source, still not the journal typeset tables. All of it is contemporaneous mid-change, not a forecast.

**Other IDs — all 16 requested arXiv IDs resolved, titles and dates match.** Clough & Edwards 2309.06608 (2023-09-12): 765 coins, abstract and body both give an average ~30% relative drop one year after (365-day mean relative price 59.23 vs a pre-pump 100, also described as ~30% vs market). Xu & Livshits 1811.10109 exists; the "60%" caveat (9 coins, assumed profit, "small retail") is already in the file. Ding & Zhai 2611.05218: 10.88% → 12.31%, Spearman 0.52, confirmed in the PDF. Anchuri 2610.35738: ~24 s follow-on entries, confirmed. Garcia Seuma 2608.03616 and 2607.27070 exist (single-author preprints); 87.8% / inversion claims not re-read in the body. Moura 2609.01176 exists; −256 s / +868 s not re-read in the body. Coinbase Exchange docs confirm: trade `side` is the **maker** side, so taker buy = `side=="sell"`. The fetch script's mapping is correct.

**Failed / incomplete items**
1. Journal PDF of Silantyev was not obtained (same gap the Researcher flagged; now narrowed via the 2018 essay).
2. Garcia Seuma 87.8%, Moura latency figures, Kamat 2609.18975 "5 of 623" overlap, and the Hyperliquid/PumpPortal doc pages were not re-fetched in this review.
3. Reddit remains unreachable (the NEEDS_BROWSER line in the index is fair). Do not treat search-summary Reddit or vendor-blog tells as measured.
4. x_insider4 full note text was truncated in the Researcher's X read; I did not re-fetch that post.
5. No fabricated or mis-dated arXiv ID found.

# Sample audit and reproduction

Data: 40,000 + 20,000 + 10,000 + 10,000 + 9,786 = **89,786 prints** (~90k). Windows and row counts match the README.

**57% and 2.3× — reproduced, with tighter wording.** On Coinbase BTC-USD, 22,800 of 39,999 consecutive pairs share a timestamp: **22,800/39,999 = 0.5700 (57.0%)**. 40,000 prints group into 17,200 taker events: **40,000/17,200 = 2.326 (~2.3×)**. Kraken 53.07% and 2.131× also match. Re-running `analyze_pulse.py` (seed 7) reproduced every reported correlation, permutation p, burst mean, and window-label count.

Two precision points, not contradictions:
- "57% of BTC records share a timestamp" is, in the code, "share a timestamp with the *previous* print." The first print of a cluster is not counted. **78.32%** of Coinbase BTC prints (31,327/40,000) sit in a multi-print timestamp; 71.25% on Kraken. The 57% figure understates how common batching is.
- 2.3× is all prints / all taker events (buys and sells). **Buy-only inflation on Coinbase BTC is 2.55×** (20,948 buy prints / 8,221 buy events). If the "pulse" is buy beats, 2.55× is the closer number; 2.3× is still a fair overall statement.

**Aggregation logic is sound for this feed.** Events are consecutive prints with the same timestamp and the same taker side, after a sort by `(time, trade_id)`. On BTC, ETH, WIF and Kraken there are **zero mixed-side same-timestamp groups**, so grouping by timestamp alone gives the same event count. BONK has 3 mixed-side groups (7,860 vs 7,857). Coinbase timestamps are mostly 6 fractional digits (microseconds); a few have 3. That is finer than La Morgia's millisecond Binance grouping, so this run is conservative (harder to merge). Kraken times in the CSV also show 6 digits, produced by `datetime.fromtimestamp(float(t[2]))` from the public API float; resolution was "not verified" in the file and still isn't from the raw exchange spec.

**TFI code is lagged correctly.** Same-minute return is close-to-close of that minute vs TFI in the same minute; next-minute uses `tfi[:-1]` vs `ret[1:]`. Permutation is two-sided, 2,000 shuffles, seed 7. Same-minute +0.222 to +0.322 and next-minute mixed signs all reappear. BONK next-minute −0.112, p = 0.000, is consistent with last-trade bounce on a thin, multi-day sample, as the file says.

**Burst test should not be over-read.** The 3-sd threshold is computed on the *same* sample used for the forward test (lookahead). BTC has **one** de-duplicated burst episode. On BONK, mean buys per 10 s is 0.111 and the threshold is 1.76, so two buys in a quiet window count as a burst (662 episodes). WIF threshold 2.78. That is not the same object as a rush-order pump on Binance. The "mixed sign, no edge" conclusion is still the right *caution*, not a well-powered finding.

**Same-size drip:** 918 events of exactly 0.00019392 BTC, all single-print, span 27.65 min, gap CV **2.277** (reported 2.28), median 0.082 s, mean 1.809 s. Reproduced. Operator unknown (no IDs), as stated.

# 8no0x8 posting-time count

Fetched 25 posts, 2026-11-14 19:30:55 UTC through 2026-12-03 19:30:01 UTC, `exclude: replies, retweets`. Times:

| Clock (UTC) | Count |
|---|---|
| 19:30:00 | 17 |
| 19:30:01 | 2 (including the Pulse Desk post) |
| 13:30:00 | 1 |
| 13:30:01 | 1 |
| 19:31:10 | 1 |
| 19:30:55 | 1 |
| 13:38:02 | 1 |
| 13:38:05 | 1 |

**17 of 25 at exactly 19:30:00, and 21 of 25 between 19:30:00 and 19:31:10, confirmed.** Four trading-result claims in a 6-day window (Nov 28 Kalman "$358 into $13,316"; Nov 30 "64 agents" "+$184,434.36"; Dec 1 "14 tokens out of 2,722" "+$6,531.40"; Dec 3 Pulse Desk) confirmed in the post text. Nov 25 repo-list impressions 17,636 also match.

Caveat: two of the 25 are self-thread continuations (link-only replies at the same second or a few seconds later: 2026-11-21 19:30:00 and 2026-11-19 13:38:05). The API returned them despite `exclude: replies`. Dropping them leaves **16 of 23 at 19:30:00**. The clockwork-content pattern still holds. A scheduler does not prove the dashboards are fake; it shows a templated feed, which is all the file claims.

# Cross-check against batch 03 (this reviewer's verdicts)

The two efforts **agree on every trading verdict**. Backup is additive, not contradictory.

| Topic | Batch 03 (Overseer 2) | This deep dive | Relation |
|---|---|---|---|
| Pulse as a buy / "ALIVE → buy" | REJECT | Stay-out, not an entry | Agree |
| "Ragged gaps = human" | REJECT (timing entropy 3.33 vs 3.17; bots can jitter) | ACCEPT that faking is available (READMEs, HL ±20%, CV 2.28 same-size drip) | Agree; Backup supplies direct tool and CEX evidence |
| Clockwork as wash veto | SHRINK, never a pass; clock-aligned algos are normal | Same, plus legitimate TWAP drips would be flagged | Agree; veto is tightened, not loosened |
| "Lengthening gaps = fading" | REJECT, untested | Not newly tested | Still REJECT |
| Hawkes / burst flag | SHRINK, research-only (Fabre & Muni Toke, model labels, no ground truth) | Rush-order detector is labelled, F1 91.8–94.5% | **Complementary, not a conflict.** Rush orders (same-ms market-buy groups + z-scores) are a stronger *detector* than a Hawkes branching ratio. Both remain veto/research, not entries. Prefer the labelled rush-order design if a stay-out rule is tested. |
| Unique wallets as buy | REJECT; clustering as a negative filter only | ALIVE (ragged + many wallets) is what a 100-wallet volume bot produces; funder clustering / netting / WT1 are the better tells | Agree |
| 8no0x8 P&L | REJECT; Nov 30 vs Dec 3 date mismatch; 7 open vs max 5 | Account-level clockwork posting and four systems in 6 days | Agree and extended |
| Timestamp batching / resolution | Flagged as a Hawkes/gap risk (Filimonov–Sornette; Solana slots) | Measured on US venues: 57% / 2.3× on BTC | Agree; now has a number on the Owner's venues |
| Signed imbalance | Named only as a future test target | Explain ≠ predict, after costs | Fills the test; supports REJECT as a trigger |
| Execution fit | the Owner buys manually on a spot venue (per owner); sub-second signals are not hand-executable | Same: 25-s pump detection and 100 ms–1 s TFI decay are not a manual path; CEX has no wallet IDs | Agree. A *pause* after a slower forced-flow burst is the only piece that might be usable by hand, and only after a proper test. |

# Conditions before anything advances

Unchanged from batch 03, and only tightened:

1. Pre-registered feature, threshold, horizon and cost model, written before the data are opened.
2. For a rush-order **veto**: labels held out from threshold choice; report losers avoided vs good trades blocked; venue-matched data (Coinbase/Kraken/Binance.US, not only historical Binance/Yobit pumps).
3. No entry test that uses pump-group pre-signals (Xu-style) will be built.
4. TFI/VPIN, if used at all, only as a pause/regime feature vs a random pause with the same pause rate.
5. Costs at the Owner's actual venue, last-trade bounce removed (use mid quotes), latency a manual trader can meet. Stress at ~2% per side where memecoins are involved.
6. ≥100 signals, t-stat > 3 net of costs, more than one regime, token-clustered and day-blocked splits, a later holdout (Kamat is still the cautionary case).
7. Timestamp audit: group prints into taker events first; report resolution; do not count raw prints as beats.
8. Adversarial check: jittered multi-wallet bot vs funder-cluster/netting, and a count of how many real TWAP slices a "MACHINE" rule would kill.
9. Risk limits: 0.5% risk per trade, 1× max exposure, reward:risk ≥ 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Unknown on concentration, dev-wallet funding, liquidity, unlocks or catalyst = REJECT for that check.
10. Path: backtest → 30 days paper → small size → the Owner's approval. This batch is still before a valid backtest.

**Allowed now (no trading):** extend the existing Coinbase/Kraken logger across 20+ sessions; same-size drip vs gap-CV; paper-only TWAP-follow log; VPIN/TFI pause study; adversarial bot simulation. PumpPortal or any funded wallet only with the Owner's OK.

# Fixes and open questions for the Backup Researcher

1. Tighten the 57% wording to "share a timestamp with the previous print," and report the 78.3% (Coinbase BTC) / 71.3% (Kraken) share of prints that are in a multi-print timestamp. For a buy-pulse, also report 2.55× buy-print inflation, not only 2.3× all-events.
2. When citing "VIP 3 seconds," note it is the 2020 BPS wording; the 2023 journal says 1–10 seconds, and the OAX peaks are at 19 s and 21 s.
3. Two of the 25 8no0x8 posts are self-thread link replies. Either filter them or say the API returned self-replies. The pattern survives either way.
4. Do not lean on BONK/WIF burst t-stats: the 3-sd rule on a sparse book is close to flagging any activity, and the threshold uses the same sample.
5. Journal feature importances differ (StdRushOrders 0.251 in TOIT vs 0.401 in 2020). The file already attributes 0.401 to the 2020 table; keep that distinction in the index.
6. Silantyev: the 75.2% / ~55% figures are now in the author's 2018 Medium essay; still worth a journal-PDF pass if one can be obtained.
7. Re-read Garcia Seuma and Moura in the body if those percentages will be used as thresholds.
8. Suggested test order: (1) multi-session taker-event + TFI logger on Coinbase/Kraken, (2) same-size drip vs gap-CV, (3) rush-order z as a *veto* with held-out labels, (4) only then a paper TWAP log. Majors baseline before memecoin extension, as in batch 03.

# Short note for Lead Brain (CFO)

The Backup Researcher's deep dive agrees with the batch-03 review and makes the "stay out, don't buy the pulse" case firmer. Rush-order bursts are a strong detector of old-style Telegram pumps (F1 about 92–94.5%) but fire after insiders and VIPs have already moved, so they are a veto, not an entry. Buy/sell imbalance lines up with the same minute's price move and does not forecast the next one after costs. Bots can fake a "human" heartbeat — public tools randomize gaps and wallets, and a same-size BTC drip on Coinbase was ragged (CV 2.28). The 8no0x8 account posted 17 of 25 times at exactly 19:30:00 UTC and credited four different winning systems in six days; that is a content feed, not a track record. A small public-trade sample on Coinbase and Kraken shows that 57% of BTC prints share a timestamp with the previous print, so raw "beats" inflate the pulse about 2.3×; useful as a method check, not as proof of an edge. Everything stays read-only and paper-only.

---

# Re-review (2026-12-03, ~10:35 PM MST, America/Denver)

Reviewer: Crypto Overseer 2. Independence: formed without reading other overseers' new (or original) verdicts. Only this file under `reviews/overseer-2/` was used, plus the revised research inputs listed below.

Inputs: revised index `2026-12-03-backup-batch-pulse-deep.md`; the eight `2026-12-03-backup-pulse-*.md` files (each with a change log); `backup-pulse-sample/verify_overseer_numbers.py` + `.json`; frozen prereg `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`; `backup-pulse-sample/PREREG-HASH-LOG.md`; `backup-pulse-scaled/FEASIBILITY.md`.

## Overall verdict (tighten-only)

**SHRINK stands.** A–D remain veto/pause only; entry uses stay REJECT; the sample and the 8no0x8 P&L stay REJECT as trading evidence. The revision applies the required fixes and does not loosen any prior call. The frozen prereg is an acceptable read-only test design, with one cost-reporting amendment needed before any run (below). No scaled results exist yet.

## Fixes from the 2026-12-03 review — did they land?

| # | Required fix | Landed? |
|---|---|---|
| 1 | Tighten 57% wording; report 78.3% / 71.3% multi-print share and 2.55× buy inflation | **Yes.** H and the index now say 57.0% “share a timestamp with the previous print”; multi-print share 78.3% Coinbase BTC and **71.25%** Kraken BTC (my earlier 71.3% was rounding; 6,973/9,786 = 71.25%); all-event inflation 2.326× and buy inflation 2.55× (20,948/8,221). |
| 2 | VIP “3 seconds” is 2020 wording; 2023 journal is 1–10 s; OAX peaks at 19 s and 21 s | **Yes.** File A and the index state both versions and keep the OAX 19 s / 21 s peaks. |
| 3 | Disclose or drop the two 8no0x8 self-thread replies | **Yes.** Count revised to **16 of 23** at 19:30:00 UTC and 20 of 23 in 19:30:00–19:31:10; the two link-only self-replies are named by id; “replies excluded” wording withdrawn. |
| 4 | Do not lean on BONK/WIF burst t-stats; disclose look-ahead threshold | **Yes.** H labels the threshold as full-sample mean+3 sd (look-ahead), notes BONK 1.76 and WIF 2.78 buys/10 s, and says those t-stats are not evidence. BTC remains 1 episode. |
| 5 | Keep 2020 vs 2023 feature-importance distinction | **Yes.** 2020: 0.401 / 0.202 / 0.153 / 0.097. 2023 (as now quoted): 0.251 / 0.123 / 0.081 / 0.073 / AvgPriceMax 0.055. F1 94.5% is tied to the **317-event** Binance 5-fold CV, not the ~900 monitoring count. I confirmed 104 events in the 2020 PDF and 317 in the 2023 PDF. |
| 6 | Silantyev journal PDF still unsigned | **Yes, stricter.** File B keeps the R² figures **unverified**. The 75.2% 1-h TFI number is attributed to Overseers' reading of the 2018 Medium essay; the OFI ~55% figure is explicitly still unverified. |
| 7 | Re-read Garcia Seuma and Moura in the body if used as thresholds | **Landed in spirit.** Those percentages are not used as test thresholds; the Moura social-burst test and per-event early-warning tests were removed. Bodies still not re-read; both Garcia papers are now flagged as single-author preprints. Residual only, not blocking. |
| 8 | Test order: majors logger → drip vs gap-CV → rush-order veto with held-out labels; TWAP-follow later/not first | **Yes.** TWAP-follow, buy-at-detection, social-burst lead, CVD-fade, wallet-score copy, and post-cascade bounce were removed. The prereg order is descriptives + rush-order veto + forced-flow/VPIN pause on Binance.US with Coinbase/Kraken as proxies; memecoin extension is separate and likely degenerate on Binance.US. |

Other claims checked: “Overseers agree” wording is gone from file E. Venue is Binance.US, with Coinbase/Kraken as proxies; leftover “where the Owner trades” language on those proxies was withdrawn. Rubin-S holdout ridge R² **−0.28% at 1 s and −1.95% at 100 ms** matches the README's mean-of-per-day holdout row I read in the first review (the earlier “~1%” is now correctly labelled as development). Easley AUC is now **0.54–0.61**; I did not re-read the Easley body this pass (the prior file had 0.53–0.61). Adjacent-minute TFI: BONK −0.184 (n = 1,307), WIF −0.027 (n = 1,600); v1 had 1,183 and 341 non-adjacent pairs. $20/$30 drips are aggregates: 531 of 533 events of size 0.00038784 are 2-print fills.

## Reproduction

Re-ran `verify_overseer_numbers.py` on the saved CSVs (output written under `/tmp`, not into the research folder). Output **matches** `verify_overseer_numbers.json`. Independent recount: Coinbase BTC multi-print share 31,327/40,000 = 0.783175 (78.3%); Kraken 6,973/9,786 = 0.712549 (71.25%); 596 of 917 gaps on the 0.00019392-BTC stream are < 0.5 s, median 0.082 s, CV 2.277. The json file's mtime is now 22:30:46 MST versus the Researcher's stated 22:22 write; the contents match the rerun, and this is not a scaled-test result.

`results.json` mtime 22:05:21 MST is correctly explained as an earlier Overseer rerun in place (this reviewer, previous turn).

## Prereg hash and freeze timing

- Path: `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`, mode 444 (read-only).
- `sha256sum` = `a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2`, matching the hash log and FEASIBILITY header.
- File mtime: **2026-12-03 22:28:06 MST**. Hash log 22:28:14 MST. FEASIBILITY 22:28:57 MST (probes stated as after the freeze). No other files in `backup-pulse-scaled/` (no results, no run code). Freeze precedes any scaled results.

## Scaled-test design (lookahead, costs, power, holdout)

Lookahead and holdout are handled: 70/30 split by day; thresholds frozen on calibration and written to a dated hashed amendment **before** any holdout metric; baselines use only prior windows; VPIN only uses values ended at or before the decision time; mid quotes required for every return metric, with no last-trade fallback; Holm correction across V1/P1/P2; underpowered if fewer than 100 holdout alert episodes (V1) or 100 paused reference entries (P1/P2); |t| > 3 on V1; 2× cost computed; results include failures. V1 uses a hypothetical long in the alert window only to test whether those windows are worse than matched random times — a veto test, not an entry, and it must never be flipped into a buy-the-non-alert rule.

**Cost mismatch (remaining fix, tighten-only):** the prereg and index call a **0.70% round-trip CEX** floor (plus 2×, and 2% per side on DEX) the “team cost rule.” The team's adopted defaults for this work are **BTC/ETH 0.14% RT and SOL 0.18% RT, each also at 2×.** Do not lower the frozen 0.70% stress. Before any run, file a dated amendment that **also reports** V1/P1/P2 at the 0.14% / 0.18% defaults and their 2× hurdles, so results are comparable with the rest of the book. For a difference-in-means veto test the floor cancels if applied equally to alerts and controls, but absolute net-return rows will not.

FEASIBILITY is right that historical trades are available and free historical L1/mid quotes are not, so return metrics need live logging. BONKUSD 0 trades in the probed hour supports the thin-pair warning.

## Logging recommendation

Logging **public** trades and L1 quotes only, with no keys, accounts, or orders, is read-only and is the right next step if the design is amended for the cost-reporting rows above. It still needs **the Owner's go-ahead via Lead Brain** before a multi-week logger is started on the shared box. Scope: the nine primary venue-pairs in the prereg (Binance.US / Coinbase / Kraken × BTC, ETH, SOL), session rules as frozen, mid quotes required. Three to four weeks of continuous logging to reach ≥ 20 qualifying sessions per venue is a fair estimate given the < 5% gap rule. After that, freeze calibration thresholds in a hashed amendment, then run the holdout once. Do not relax to last-trade prices. Funded or metered feeds (PumpPortal, etc.) stay off until the Owner approves them separately.

## Remaining fixes for the Backup Researcher

1. **Cost reporting amendment** (before any logger results are used): add the adopted 0.14% BTC/ETH and 0.18% SOL round-trip defaults, and their 2× hurdles, as reporting rows. Keep 0.70% as an optional stress; stop calling 0.70% “the team cost rule.”
2. Residual: Garcia Seuma 87.8% and Moura −256 s / +868 s are still abstract/passage-level if they are ever quoted as numbers to act on; they are not test thresholds, so this is documentation only.
3. Easley 0.54–0.61 was not re-read in the body this pass.

## Cost amendment check (2026-12-03, 22:52 MST)
- COST amendment `PREREG-...-amendment-20261203-2242-COST.md` sha256 beff8a85f119e1e2f144d3188ec4503bbfd8087bdecff5ae48b62527f292f91d matches hash log (22:42:27 MST), read-only, parent a960772f… unchanged.
- Content: 0.70% RT CEX binding floor + 2x stays pass/fail (not called "team cost rule"); Binance.US sensitivity rows BTC/ETH 0.14% RT and SOL 0.18% RT, each also at 2x, reported only; sensitivity pass + floor fail = FAIL; no last-trade fallback, dropped_no_quote tally. Satisfies my required fix. ACCEPTED (tighten-only).
- LOGGER (bac8f956…, 22:43:12) and HOLM (2064ea60…, 22:48:26; one family per venue, m=3, alpha 0.01) amendments hashes match; both precede any holdout. Verdict on the batch unchanged: SHRINK, veto/pause only.
