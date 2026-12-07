# Batch 07 common pre-registration (applies to every 2026-12-03-b07-* test)
Written 2026-12-03 ~23:10 MST, before any data fetch or backtest code for batch 07. Immutable (chmod 444); changes only via dated, hashed amendment files.
Source spec: raw/research/2026-12-03-batch-07-broad-sweep.md (sha256 2958bbcc1b7075e827456251579b51f6bd8315f17ceaed09a10b43c5c0c7d32e).
Cost rule: backtests/COST-RULE-2026-12-03-2220.md (sha256 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b).

## Scope
Items run: 1, 2, 3, 4, 6, 9, 10, 11, 12, 13. Items 8, 16, 17, 19: not measured, need forward collection. Items 5, 7, 14, 15, 18: not in this assignment.

## Data
- NO Binance price data of any kind (no data.binance.vision zips, no Binance/Binance.US klines). Where the spec names Binance data, a non-Binance substitute is pre-registered in that item's plan.
- Prices: Coinbase Exchange public candles API (https://api.exchange.coinbase.com/products/<p>/candles, paginated 300/call). Kraken public trades endpoint where trade side is needed. Other public non-Binance sources are named per item (DefiLlama, alternative.me, mempool.space, SEC EDGAR, OKX public candles).
- All timestamps UTC. A daily bar dated D covers D 00:00 to D+1 00:00 UTC; its open is the 00:00 UTC price.
- Last bar used: the last fully closed bar before the fetch time. Each folder records fetch time, endpoint, and row counts in data_source.md.

## No lookahead
- Daily third-party series (DefiLlama, mempool.space) dated D are used at the open of D+2 (publication lag unknown; one extra day of lag). alternative.me Fear & Greed dated D is used at the open of D+1. Price-derived signals from bars closed at time T trade at the next bar open after T.
- All trailing windows (percentiles, medians, means, sigma) use only data at or before the signal time.

## Split
- Chronological 70/30 per test on its eligible sample (first day/bar where every input of the primary is defined, through the last closed bar). Trades/events belong to the segment of their ENTRY time. Fit = first 70%, holdout = last 30%.
- Tuning: the only choice made on the fit segment is the primary variant (where an item has a family), chosen by the highest fit GROSS t-stat (per Overseer 3: never select by net t under a constant cost). No thresholds are tuned; thresholds are the spec's numbers.
- The holdout is evaluated once, in a single scripted run, after the fit selection is written to fit_selection.json. Any re-run of the holdout is disclosed in an amendment.

## Costs (round trip, bps of notional)
- PASS/FAIL row PF = max(Binance.US taker 4.0 bps RT + measured p90 full spread + 2 x p90 $10k slippage [Kraken book proxy, _shared/cost_model.json measured 2026-12-03 22:18 MST], 70). BTC 70.0, ETH 70.0 (floor binds). For any asset without a measured book (SOL and all alts) PF = 70 floor and the measured all-in is 'not measured'; a PASS on such an asset is downgraded to BLOCKED until its book is measured.
- 2x hurdle row PF2x = 2 x PF. A result must pass at both.
- Sensitivity only (never pass/fail): S_BA4 Binance.US fees-only 4 bps (Researcher's figure); S_BA14 Binance.US Advanced all-in 14 bps BTC/ETH, 18 bps SOL; S_KT1_taker 160 + measured; S_KT1_mixed 120 + measured; S_KT1_maker 80 + measured; S_CBA_intro 180 + measured Coinbase book; S_BCONV null (not measured). Fee citations: references/snapshots/2026-12-03-2258MST-* (Binance.US 94a7884d…1bff, Kraken ad117b42…c394c6b, Coinbase c9fb1a58…f7f2, note c37166e6…344a). Alts without a measured book: Kraken/Coinbase measured parts not measured -> fee-only figure shown and labelled.
- Cost is charged per round trip (half per side) on traded notional. Portfolio items (3, 10) charge half the RT cost per unit of one-way turnover.

## Metrics (per primary and per variant, per segment)
Trades (round trips), win rate, mean gross and net bps per trade, t-stat of per-trade net returns (one-sample, H0 mean=0), total compounded net return, max drawdown on the daily equity curve, Sharpe = mean/sd of daily strategy returns (zero on flat days) x sqrt(365). Baselines on the same segment: buy-and-hold of the traded asset; random-entry (10,000 draws of the same number of entries, same holding rule, uniform over eligible entry times of that segment, same cost) with p = (1+#sim mean >= obs)/(1+N). Regime/filter items also get a circular-shift placebo (1,000 shifts of the signal series, min shift 30 days).
Walk-forward: expanding yearly inside the fit segment (select the variant by gross t on years < Y, score year Y net at PF); report mean and sign count. Single-rule items report yearly net.
DSR (Bailey/Lopez de Prado) on the holdout daily net series of the primary with trial Sharpes from the fit family; PBO by CSCV (S=16) on the fit daily net matrix when the family has >= 3 variants. Not feasible -> 'not measured' with reason.
Trade-level series exported to CSV in each folder (exports/trades_*.csv).

## Gates (verdict per item; missing required field -> BLOCKED)
G1 fit permutation/random-entry p < 0.05 (primary); G2 walk-forward mean net > 0; G3 holdout bar at PF: n >= 100, net mean > 0, t > 3, random-entry/placebo p < 0.05; G4 same bar at PF2x; G5 batch Holm-adjusted holdout p < 0.05.
PASS only if all gates true. Any false -> FAIL. Insufficient sample (n < 100 holdout) is FAIL of G3 and labelled 'insufficient sample (unproven)'.
Event-study items (9, 12) report the spec's event-study statistic as well; trading-rule gates still decide the verdict.

## Multiple testing across the batch
Each item contributes its primary holdout one-sided p-value (t-test of net mean > 0 at PF). Item 3 contributes two co-primaries (J/K=(1,1) and (2,2)). Holm over all contributed p-values (m = 11). Within-item variants are Holm-corrected inside the item and counted in n_trials for DSR.

## Outputs
Per folder: code, data_source.md, results.md, results.json (Lead Brain dashboard schema copied from 2026-12-03-time-of-day/results.json, with cost_passfail and cost_sensitivity), exports/*.csv, one LEDGER.md row. No trades, no messages, no paper trading.
