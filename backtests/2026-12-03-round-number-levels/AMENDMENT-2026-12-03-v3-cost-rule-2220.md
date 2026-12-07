# Amendment v3 (2026-12-03 22:21 MST): binding cost rule of 22:20 MST

This file amends the run that follows. It does not edit `test_plan.md`, `AMENDMENT-2026-12-03-v1-osler-clustering-and-binding-costs.md`, or `AMENDMENT-2026-12-03-v2-align-spec-A.md`. Spec A (levels, bounce rule, trade rule, Holm family, data, DSR/PBO, permutation stack) remains as in v2. Only the cost layer and the verdict's cost tests change.

Binding rule file: `<brain-root>/backtests/COST-RULE-2026-12-03-2220.md`
sha256 verified 2026-12-03 22:20 MST: `924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b` (starts 924edd28, ends 4b6b). This supersedes earlier cost notes from 22:06 and 22:19, including v2's use of Binance.US 0.04% + measured spread as a pass/fail row without the 0.70% floor and without the 2x hurdle as a required pass/fail test. Ignore `fees.md` line 467.

This amendment must be hashed and appended to PREREG-LOG before any trade-rule net, equity, or verdict is written under the new cost rule.

## What was already computed under v2 (not a finished result)
A v2 `test_rounds.py` process was still running at 22:20 MST. It had written `power_check.md` (cost-independent) and had printed Kraken (and possibly later Coinbase) bounce-rate train/holdout figures, which do not use costs. No `results.json` or `results.md` had been written. Those bounce prints are not a logged verdict. The process will be stopped after this amendment is logged and the run will be completed under this cost rule. Bounce and permutation code is unchanged (seed 20261203).

## Pass/fail cost (`cost_passfail` in results.json)
CEX (this test is CEX only; DEX is out of scope):
- `measured_all_in` = taker fee on both legs + measured full bid-ask spread + size-aware slippage, as already defined in v2 (venue book snapshots in `data/live_books_2026-12-03.json` and `data/live_books_binanceus_2026-12-03.json`; volume-impact term unchanged).
- Taker-taker fee legs: Binance.US 0.04% RT; Kraken Pro T1 1.60% RT. For the Coinbase *price* venue, the pass/fail fee leg is not Coinbase Advanced Intro (that is sensitivity only); use the Binance.US 0.04% fee leg plus the Coinbase measured book, tagged as a fee-leg proxy, or equivalently the 0.70% floor will bind.
- `passfail_rt` = max(`measured_all_in`, 0.70% RT).
- `passfail_2x_rt` = 2 × `passfail_rt` (Overseer 2 hurdle). The trade rule must meet the edge bar under `passfail_rt` **and** under `passfail_2x_rt`.

Headline `verdict` is PASS only if the v2 edge bar and Holm/same-sign condition hold under **both** `passfail_rt` and `passfail_2x_rt` on the headline venue (Kraken hourly, primary-step rule). A cheaper sensitivity row is not a pass.

## Sensitivity only (`cost_sensitivity` in results.json; never pass/fail)
- `binanceus_advanced_allin_interim_0.14pct_btc_eth_0.18pct_sol` — 0.14% RT BTC/ETH and 0.18% RT SOL for clips <= $10k. Not pass/fail.
- `binanceus_simple_buy_convert` — null / "not measured" until a later measured spec exists.
- `kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage` and `kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage` — fees 1.20% RT and 0.80% RT respectively, plus measured spread and slippage. Labelled that way, not "0.40/0.80".
- `coinbase_advanced_intro_taker_taker_1.80pct_plus_spread_slippage` — 0.50% / 0.90% per side, taker-taker 1.80% RT, plus the Coinbase measured book.

## results.json
Top-level objects `cost_passfail` and `cost_sensitivity` are required. `cost_passfail` records, per headline asset/venue as needed, the measured components, `passfail_rt`, `passfail_2x_rt`, and the trade-rule metrics under each. `cost_model` for the headline pass/fail row is `cex_max_measured_all_in_or_0.70pct_rt`. A sibling 2x row uses `cex_2x_passfail_rt`. Other required fields (dsr, pbo, n_trials, verdict, blocked_reasons, venue, etc.) are unchanged from v2.
