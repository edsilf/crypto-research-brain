---
date: 2026-12-03
topic: Whale accumulation tells on the majors (BTC/ETH). Exchange inflows and outflows, exchange whale ratio, accumulation trend score. The one whale branch on the Owner's venue.
author: Backup Crypto Researcher
status: backup revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK. Context display only. No entry, skip, size change, DCA timing change or stop change may depend on it. BTC netflow, outflow-streak "accumulation", Glassnode score and the CryptoQuant whale ratio are REJECT as signals.
binance_us_execution: the coins (BTC, ETH) are on Binance.US, but there is no execution use. The only allowed use is a dashboard context line. Any future rule would need the offline test below to pass, then 30 days paper, then the Owner's own manual buy on Binance.US with a stop, 0.5% risk, 1x exposure, 2% daily stop. A skip/halve overlay could only reduce size.
builds_on: none in batch 02.
evidence_strength: weak / context (one intraday in-sample preprint for ETH with tiny R² and no costs; one daily BTC paper with reverse causality; one vendor claim)
---

# Change log (revision 2026-12-03)
- ETH netflow downgraded from "moderate" to **weak / context** (strictest: Overseer 1 "weak", Overseer 3 "context"). Stated: in-sample regressions; adjusted R² 0.000–0.003; no costs; only the 1 h and 6 h single-variable cells have |t| >3; out-of-sample claimed in the text but no table found; flow provider not named; hourly flows not free. Checked by me against the PDF (Panel B, read 2026-12-03 22:3x jurisdiction).
- Removed the "$1M of ETH net inflow → −1.70%" figure (scale unreconciled). Overseers 2, 3.
- Hoang & Baur now cited from the primary abstract (JBF 144, 106622; read 2026-12-03 via UWA repository, RePEc and SSRN). Added its reverse causality ("flows onto exchanges are triggered by large negative shocks and increased volatility"). Noted that my earlier "(daily)" is not in the abstract; the daily CryptoQuant 2016-01-01 to 2021-05-30 window is from the author's thesis as read by Overseer 2, not by me. BTC results of Chi and Hoang & Baur conflict in sign.
- Added Coin Metrics data-status and consistency findings (all rows "flash", bulk back-restatement, 2026 consistency breaks), reproduced by me under a frozen prereg.
- Added the overseers' disagreeing daily sanity checks and my reconciliation (prereg sha256 2971f71f…, amendment f8fd07c2…).
- CryptoQuant whale ratio: added "no costs or significance tests reported" (Overseer 2).
- Test design replaced by an offline Coinbase/Kraken price test with costs, point-in-time vintages and the team's bar; DCA overlay demoted to "only after pass". Added binance_us_execution and verdict lines.

# Exchange flows as "whales are buying / about to sell" tells

## Where this came from (the Owner and Lead Brain)
The Owner: "the lineage of certain whales and where they're buying and trends like that" (t70u) and "according to any analytics you might find, like professional research" (t18u). Overseer 1 noted the batch-02 wallet tools fit only DEX tokens, not Binance.US coins. This is the whale angle that touches BTC/ETH.

## Plain-English summary
For BTC and ETH, the closest thing to "whale lineage" is coins moving onto exchanges (read as intent to sell) or off them (read as self-custody). One preprint found ETH net inflows predicted slightly lower ETH returns over the next 1–6 hours in 2017–2023, but the fit is tiny (adjusted R² at most 0.003), it was measured in-sample without costs, and the data provider is not named. A peer-reviewed BTC paper found exchange-reserve increases go with lower BTC returns, but also that inflows follow big price drops, so part of the link runs backwards. The free daily data (Coin Metrics) is all preliminary ("flash"), has been restated in bulk, and stops reconciling in 2026. A quick daily check shows no usable effect. This is a context line on a dashboard, not a signal.

## Sources and evidence class
| Source | Date | Class | What it says |
|---|---|---|---|
| Chi, Chu & Hao, "Return and Volatility Forecasting Using On-Chain Flows in Cryptocurrency Markets", https://arxiv.org/abs/2411.06327 | 2024-11-10, v2 2025 (working paper) | measured, in-sample, no costs | Sample 2017-12-16 to 2023-01-20, 1–6 h bars. ETH-on-ETH single-variable t-stats: −5.81 (1 h), −1.99 (2 h), −1.84 (3 h), −2.49 (4 h), −3.75 (6 h); adjusted R² 0.000–0.002 single-variable, up to 0.003 with a second regressor. "ETH net inflows negatively predict ETH returns and volatility for all intraday intervals"; "BTC net inflows generally lack predictive power for BTC returns (except at 4 hours)", positive sign there. The text says "in-sample and out-of-sample regression tests" were run; no out-of-sample table was found by me or Overseers 1–2. Flow provider not named. The only cost-inclusive application is Deribit option selling on 5 extreme events, not spot. |
| Hoang & Baur, "Loaded for bear: Bitcoin private wallets, exchange reserves and prices", Journal of Banking & Finance 144 (2022) 106622, https://doi.org/10.1016/j.jbankfin.2022.106622 | published 2022 | measured (peer reviewed); I read the abstract only | Abstract: reserve changes "are negatively related to contemporaneous and future bitcoin returns"; "flows onto exchanges are triggered by large negative shocks and increased volatility" (**reverse causality**). Data window per the thesis as read by Overseer 2: CryptoQuant, 20 exchanges, 2016-01-01 to 2021-05-30, daily. No cost-adjusted rule. BTC only; its sign conflicts with Chi's positive 4 h BTC result. |
| CryptoQuant, "Bitcoin Whale Ratio: Tracking Large Exchange Deposits", https://cryptoquant.com/blog/6b00382869f4771eacc5f397-Bitcoin-Whale-Ratio-Tracking-Large-Exchange-Deposits | 2026-11-20 | vendor claim; REJECT as evidence | 60 spike events Jan 2020–Nov 10 2026; 30-day median return −1.2% on spikes vs +1.9% all days; sub-rows 17–38 events. **No costs and no significance tests reported.** "Treat them as tendencies, not rules"; "15 of the 60 events fell in 2022". Counterexample: May 25, 2020. |
| Glassnode Accumulation Trend Score docs; Glassnode whale-address note (2023-07-27) | — | vendor documentation | Relative 30-day score; whale-sized addresses "include ... exchanges, custodians, and ETF products". No test. |
| Herremans & Low, https://arxiv.org/abs/2211.08281 | 2022-10-06 | measured (volatility) | Next-day volatility spikes, not direction. |
| Coin Metrics Community API (free), pulled 2026-12-03 | data to 2026-12-03 | data source | Daily FlowInExNtv, FlowOutExNtv, SplyExNtv: BTC 4,355 days from 2015-01-01, ETH 4,145 days from 2015-07-30. Hourly not free ("not available with supplied credentials"). Saved: <workspace>/backup-whale-deep/cm_flows.json (treat as vintage 2026-12-03). |

## Data status and consistency (Overseer 3's finding, reproduced by me under prereg 2971f71f…; output <workspace>/backup-whale-deep/reconcile_out.txt)
- Every row is status "flash" (BTC 4,355/4,355; ETH 4,145/4,145).
- Rows last written >30 days after the date they describe: BTC 94.0%, ETH 97.4%. Earliest last-write: BTC 2026-04-01, ETH 2026-09-05. History was restated in bulk, consistent with exchange labels applied backwards. A backtest on it sees labels that did not exist on the day (look-ahead).
- Net flow vs change in exchange supply (supply change = end minus day before start):
  - BTC 2025: net −270,849 vs supply −270,430 (consistent).
  - BTC 2026-04-10 to 2026-12-03: net −310,721 vs supply +147,981 (**inconsistent**).
  - ETH 2025: net −4,125,562 vs supply −4,136,814 (consistent).
  - ETH 2026-10-01 to 2026-12-03: net −1,480 vs supply +155,842 (**inconsistent**).
  - Overseer 3's supply-change levels differ from mine (e.g. BTC 2026 +154,990 vs my +147,981; ETH 2026 +95,424 vs my +155,842). The likely cause is the endpoint convention. The conclusion is the same: do not use BTC after about April 2026 or ETH after about October 2026 without a vendor explanation.

## Daily sanity checks (not evidence; Coin Metrics PriceUSD, restated labels, no costs, one threshold z >2 on a trailing 365-day net-inflow z)
- The overseers disagreed. Overseer 1: next-day +2.00% (n=58, train) and +0.84% (n=38, holdout). Overseer 3: same-day +1.54% (t 2.09), next-day −0.19%.
- My prereg run reproduces Overseer 1 exactly: all days r1 (t→t+1) +1.54% vs +0.21%, t +2.09; train +2.00% vs +0.28%, t +1.73; holdout +0.84% vs +0.02%, t +1.48; 7-day holdout −1.17% (n=37) vs +0.41%, t −0.96. Same-day (t−1→t) all −0.57% vs +0.26%, t −0.88.
- Alignment check (prereg amendment 1, **written after Part A/B had already run**, to explain the disagreement; it added one check and changed nothing else): Coin Metrics ETH PriceUSD at row 2025-10-10 is 3,867.08, near Coinbase's 2025-10-10 close of 3,836.15 and far from its open of 4,370.72. Row t is a close, so P(t+1)/P(t) is the **next-day** return. Overseer 3's "same day +1.54%" is the next-day return under this convention. Its "next day" is one day further out.
- Reading: the sign at one day is positive (opposite to the "inflow = bearish" story), naive t is below 3 everywhere, and events number about 96 over ten years. Nothing here supports a rule.

## Allowed use now
- A dashboard line: daily ETH net-inflow z-score and the sign of the last 7 days, printed with the data status ("flash"), last-write date and the supply-consistency check. No decision may use it.

## Offline test that would be needed (not run; prereg, hash and log before any code)
- Store each daily Coin Metrics pull from 2026-12-03 onward to build point-in-time vintages. Note: that needs a scheduled job, which I have not created.
- Prices: Coinbase/Kraken daily (and hourly where free), not Coin Metrics PriceUSD.
- Rule fixed before looking: signal at the daily close, act at the next open; 70/30 split; costs = taker-taker fee + measured spread + slippage, **at least 0.70% CEX round trip, with a 2x hurdle (1.40%)** (team floor; the earlier "10 bp per side" was below it); block-bootstrap p-values; random-day baseline; largest winner removed; drop-2022 run; post-2024 (ETF era) subsample; reverse-causality check (regress flows on lagged returns, per Hoang & Baur).
- Bar: t >3 net of costs on 100+ events in a never-tuned holdout. At z >2 that needs about a decade of clean data, which does not exist yet, so a lower threshold or vintage build-up is required.
- State the flow vendor and address-set definition. Coin Metrics, CryptoQuant and Glassnode disagree, and label accuracy is unknown.

## Risks
- **Label drift / look-ahead:** vendor address sets change and are applied backwards ("flash", bulk restatement).
- **Reverse causality:** inflows follow price drops (Hoang & Baur).
- **Bait / noise:** ETF custodians and internal reshuffles look like whale flows; large deposits are often not sold.
- **Regime:** Chi ends Jan 2023; 15 of 60 vendor events are in 2022.
- **Hype check:** "whales accumulating X BTC" posts usually cite one vendor metric with no baseline.
- **Unknowns:** exchange-label accuracy unknown; revision schedule unknown.
- 2026-12-03 22:52 MST: cost floor raised to ≥0.70% CEX round trip with 2x hurdle 1.40% for any future netflow backtest; stated that amendment 1 was written after Part A/B ran; still unresolved: Chi et al. out-of-sample table not located and flow provider not named.
