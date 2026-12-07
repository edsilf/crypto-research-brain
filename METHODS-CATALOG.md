# Methods catalog (index)

One line per research method, with a link to its own file under `methods/`. Each method file holds the plain-words result, the numbers pulled from the result files, and a dated Research trail of every related file. Rebuilt 2026-12-06 18:49 MST by `ops/methods_build.py`.

## How to look a method up

- By ID, name or alias: `python3 <brain-root>/ops/methods_lookup.py <words>` (prints the entry and its method file path; add `--status running`, `--id M-0043`, `--csv`).
- By file: `methods/<ID>-<slug>.md`. Spreadsheet: `methods-catalog.csv` (one row per method, with the file list).
- Completeness check (run any time; prints nothing when clean, appends gaps to ALERTS.md): `python3 <brain-root>/ops/catalog_check.py`.
- Adding a method: add its record to `ops/methods_entries.json` (and a line in `ops/methods_config.py`), then `python3 ops/methods_build.py`. Status words: tested, running, queued, forward paper, descriptive only. A set stays `running` until its results.md exists.

## Counts: 152 methods

- descriptive only: 51; forward paper: 13; queued: 17; tested: 71

## Recurring buys and buy-and-hold

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0001 | Monthly on the 1st | tested | This has made money over the ten-year window because the market rose, and it did not pass the holdout gate. | [M-0001-monthly-on-the-1st.md](methods/M-0001-monthly-on-the-1st.md) |
| M-0002 | 1st and 15th | tested | This has almost matched M1 so far. | [M-0002-1st-and-15th.md](methods/M-0002-1st-and-15th.md) |
| M-0003 | Lump-sum buy-and-hold | tested | This has produced the largest long-run dollars if the buy was Jan 1, 2017, and the picture flips on the five-year window that starts near the late-2021 top. | [M-0003-lump-sum-buy-and-hold.md](methods/M-0003-lump-sum-buy-and-hold.md) |
| M-0004 | Popular timing, every other Friday 1 AM MST | tested | This has landed in the same tight band as M1 so far, with no meaningful edge over M1 or over random days (Holm p = 1.0 on the holdout). | [M-0004-popular-timing-every-other-friday-1-am-mt.md](methods/M-0004-popular-timing-every-other-friday-1-am-mt.md) |
| M-0005 | Popular timing, every other Friday 8:00 UTC | tested | This has almost matched B1. | [M-0005-popular-timing-every-other-friday-8-00-utc.md](methods/M-0005-popular-timing-every-other-friday-8-00-utc.md) |
| M-0006 | Two buys every two weeks (Sun 5 PM + Fri 1 AM MST) | tested | This has also landed near M1. | [M-0006-two-buys-every-two-weeks.md](methods/M-0006-two-buys-every-two-weeks.md) |
| M-0007 | Random-day plan | tested | This has landed in the same band as M1, B1, and B2. | [M-0007-random-day-plan.md](methods/M-0007-random-day-plan.md) |
| M-0008 | DCA day-and-hour grid | tested | The training-stretch picks did not beat the controls after the official correction, and none passed the holdout. | [M-0008-dca-day-and-hour-grid.md](methods/M-0008-dca-day-and-hour-grid.md) |
| M-0009 | Cycle-phase DCA filter | tested | This hasn't worked. | [M-0009-cycle-phase-dca-filter.md](methods/M-0009-cycle-phase-dca-filter.md) |
| M-0010 | Fibonacci-gap DCA | tested | This hasn't worked. | [M-0010-fibonacci-gap-dca.md](methods/M-0010-fibonacci-gap-dca.md) |
| M-0123 | Weekly recurring buy by weekday (WEEKLY-DOW) | tested | ACCUMULATION SCREEN, info-only, CONTAMINATED. | [M-0123-weekly-recurring-buy-by-weekday.md](methods/M-0123-weekly-recurring-buy-by-weekday.md) |

## Active trading rules

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0011 | Trend-and-momentum, long and short | tested | This hasn't worked so far after fees. | [M-0011-trend-and-momentum-long-and-short.md](methods/M-0011-trend-and-momentum-long-and-short.md) |
| M-0012 | Cross-section momentum, weekly | tested | This hasn't worked so far after fees, though it lost less than S1 because it trades less often. | [M-0012-cross-section-momentum-weekly.md](methods/M-0012-cross-section-momentum-weekly.md) |
| M-0013 | S1 short-only | tested | This hasn't worked so far after costs. | [M-0013-s1-short-only.md](methods/M-0013-s1-short-only.md) |
| M-0014 | S1, skip small targets | tested | This hasn't worked so far. | [M-0014-s1-skip-small-targets.md](methods/M-0014-s1-skip-small-targets.md) |
| M-0015 | S1, wider target, longer hold | tested | This hasn't worked so far after fees. | [M-0015-s1-wider-target-longer-hold.md](methods/M-0015-s1-wider-target-longer-hold.md) |
| M-0016 | S1, fee cap | tested | This hasn't worked so far. | [M-0016-s1-fee-cap.md](methods/M-0016-s1-fee-cap.md) |
| M-0017 | S2, ranked every other Sunday | tested | This was the least-bad active rule in the finished ten-year book, and it still failed the official gates (Holm p = 1.0). | [M-0017-s2-ranked-every-other-sunday.md](methods/M-0017-s2-ranked-every-other-sunday.md) |
| M-0018 | Short-only plus skip small targets | tested | This hasn't worked so far. | [M-0018-short-only-plus-skip-small-targets.md](methods/M-0018-short-only-plus-skip-small-targets.md) |
| M-0124 | Gross-positive six vs recurring controls (GROSS-SIX) | descriptive only | DESCRIPTIVE COMPARISON (no gate, no verdict). | [M-0124-gross-positive-six-vs-recurring-controls.md](methods/M-0124-gross-positive-six-vs-recurring-controls.md) |
| M-0143 | EMA fast/slow cross, daily (incl. EMA 20/50) | queued | Not run. | [M-0143-ema-fast-slow-cross-daily.md](methods/M-0143-ema-fast-slow-cross-daily.md) |
| M-0144 | Donchian breakout, daily | queued | Not run. | [M-0144-donchian-breakout-daily.md](methods/M-0144-donchian-breakout-daily.md) |
| M-0145 | Time-series momentum with volatility targeting (TSMOM) | queued | Not run. | [M-0145-time-series-momentum-with-volatility-targeting.md](methods/M-0145-time-series-momentum-with-volatility-targeting.md) |

## Golden ratio / D. Winter phi

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0019 | Winter phi on 4-hour bars | tested | This hasn't worked so far. | [M-0019-winter-phi-on-4-hour-bars.md](methods/M-0019-winter-phi-on-4-hour-bars.md) |
| M-0020 | Winter phi on daily bars | tested | This hasn't worked so far, and the trade count is too small to trust. | [M-0020-winter-phi-on-daily-bars.md](methods/M-0020-winter-phi-on-daily-bars.md) |
| M-0021 | Winter phi on weekly bars | tested | Small gains showed up, far too few trades, and the gates failed. | [M-0021-winter-phi-on-weekly-bars.md](methods/M-0021-winter-phi-on-weekly-bars.md) |
| M-0022 | Turns at phi-spaced times | tested | This hasn't worked so far. | [M-0022-turns-at-phi-spaced-times.md](methods/M-0022-turns-at-phi-spaced-times.md) |
| M-0023 | Phi spacing between swings | tested | This hasn't worked so far. | [M-0023-phi-spacing-between-swings.md](methods/M-0023-phi-spacing-between-swings.md) |
| M-0024 | Phi flag plus 0.618 / 1.618 price levels | tested | This hasn't worked so far, and the trade count is too small to judge either way. | [M-0024-phi-flag-plus-0-618-1-618-price-levels.md](methods/M-0024-phi-flag-plus-0-618-1-618-price-levels.md) |
| M-0025 | Nested phi cycles on several timeframes | tested | This hasn't worked so far, and the trade count is too small to judge either way. | [M-0025-nested-phi-cycles-on-several-timeframes.md](methods/M-0025-nested-phi-cycles-on-several-timeframes.md) |
| M-0026 | Winter cycle rules (FFT cycle forecast family) | tested | CANDIDATE or information-only pass: 0 of 13. | [M-0026-winter-cycle-rules.md](methods/M-0026-winter-cycle-rules.md) |
| M-0027 | FractalWave-length cycle windows | tested | This hasn't worked, and one variant could not be judged. | [M-0027-fractalwave-length-cycle-windows.md](methods/M-0027-fractalwave-length-cycle-windows.md) |
| M-0028 | Cross-coin harmonic ranking | tested | This hasn't worked, and the sign is negative. | [M-0028-cross-coin-harmonic-ranking.md](methods/M-0028-cross-coin-harmonic-ranking.md) |
| M-0029 | Shrinking-swing compression | tested | Could not be judged. | [M-0029-shrinking-swing-compression.md](methods/M-0029-shrinking-swing-compression.md) |
| M-0030 | Phi / Fibonacci levels (Dec 3 pre-registered test) | tested | The pre-registered holdout did not pass. | [M-0030-phi-fibonacci-levels.md](methods/M-0030-phi-fibonacci-levels.md) |
| M-0031 | D. Winter phi-market claims (Dec 3 review) | tested | Overseers rejected Winter/phi v3 for trading at that stage. | [M-0031-d-winter-phi-market-claims.md](methods/M-0031-d-winter-phi-market-claims.md) |
| M-0032 | Fibonacci time cycles | descriptive only | Ledger verdict: not enough data. | [M-0032-fibonacci-time-cycles.md](methods/M-0032-fibonacci-time-cycles.md) |
| M-0033 | Elliott Wave | descriptive only | Ledger verdict: not enough data. | [M-0033-elliott-wave.md](methods/M-0033-elliott-wave.md) |
| M-0034 | Winter FFT phi-coherence | descriptive only | No results were computed under the Dec 3 plan. | [M-0034-winter-fft-phi-coherence.md](methods/M-0034-winter-fft-phi-coherence.md) |
| M-0108 | Anchored Fibonacci day counts (descriptive only) | descriptive only | Not run. | [M-0108-anchored-fibonacci-day-counts.md](methods/M-0108-anchored-fibonacci-day-counts.md) |
| M-0109 | Cepstrum-style coherence score | descriptive only | Not run; mentioned in the Winter review as a lower-priority idea only. | [M-0109-cepstrum-style-coherence-score.md](methods/M-0109-cepstrum-style-coherence-score.md) |
| M-0110 | Square-root-of-phi time steps | descriptive only | Not run; mentioned in the Winter review as a lower-priority idea only. | [M-0110-square-root-of-phi-time-steps.md](methods/M-0110-square-root-of-phi-time-steps.md) |
| M-0120 | Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) | tested | No evidence of an edge in any version; underpowered. | [M-0120-backup-phi-winter-harmonic-pilot.md](methods/M-0120-backup-phi-winter-harmonic-pilot.md) |

## Fibonacci levels

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0035 | 61.8% retracement bounce, 4-hour | tested | This hasn't worked so far. | [M-0035-61-8-retracement-bounce-4-hour.md](methods/M-0035-61-8-retracement-bounce-4-hour.md) |
| M-0036 | 61.8% retracement bounce, daily | tested | This hasn't worked so far. | [M-0036-61-8-retracement-bounce-daily.md](methods/M-0036-61-8-retracement-bounce-daily.md) |
| M-0037 | 61.8% retracement bounce, weekly | tested | This was the least-bad Fibonacci variant and still failed the gates, with only 12–20 trades. | [M-0037-61-8-retracement-bounce-weekly.md](methods/M-0037-61-8-retracement-bounce-weekly.md) |
| M-0038 | Fibonacci Kraken alt swings | tested | A results.md exists in the study folder. | [M-0038-fibonacci-kraken-alt-swings.md](methods/M-0038-fibonacci-kraken-alt-swings.md) |
| M-0039 | Round-number levels | tested | The pre-registered holdout did not pass. | [M-0039-round-number-levels.md](methods/M-0039-round-number-levels.md) |
| M-0149 | FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) | queued | Queued, not run (CB-23 preregs only). | [M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md](methods/M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md) |
| M-0150 | FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) | queued | Queued, not run (CB-23 preregs only). | [M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md](methods/M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md) |

## Pulse / volume buying

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0040 | Volume-and-range burst, 4-hour | tested | This hasn't worked so far. | [M-0040-volume-and-range-burst-4-hour.md](methods/M-0040-volume-and-range-burst-4-hour.md) |
| M-0041 | Volume-and-range burst, daily | tested | Training profit did not repeat on the holdout and failed the 2× fees gate. | [M-0041-volume-and-range-burst-daily.md](methods/M-0041-volume-and-range-burst-daily.md) |
| M-0042 | Pulse as a skip filter on S1 | tested | The skip filter did not remove the worse S1 trades. | [M-0042-pulse-as-a-skip-filter-on-s1.md](methods/M-0042-pulse-as-a-skip-filter-on-s1.md) |
| M-0043 | Volume spike while price holds | tested | Train and holdout both done. | [M-0043-volume-spike-while-price-holds.md](methods/M-0043-volume-spike-while-price-holds.md) |
| M-0044 | Quiet then loud | tested | Train and holdout both done. | [M-0044-quiet-then-loud.md](methods/M-0044-quiet-then-loud.md) |
| M-0045 | Volume divergence | tested | Train and holdout both done, using a candle-volume proxy (not taker-side data). | [M-0045-volume-divergence.md](methods/M-0045-volume-divergence.md) |
| M-0046 | Coinbase taker buy/sell imbalance | queued | NOT MEASURED in either block of the pulse-set run (p=1, Holm slot kept, m stays 8): no complete data/taker/MANIFEST.tsv was hashed in PREREG-LOG before the train launch. | [M-0046-coinbase-taker-buy-sell-imbalance.md](methods/M-0046-coinbase-taker-buy-sell-imbalance.md) |
| M-0047 | Gap regularity (clockwork flag) | forward paper | Ledger: not enough data as a confirmed edge. | [M-0047-gap-regularity.md](methods/M-0047-gap-regularity.md) |
| M-0048 | Ragged gaps as 'human' | tested | Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork. | [M-0048-ragged-gaps-as-human.md](methods/M-0048-ragged-gaps-as-human.md) |
| M-0049 | Lengthening gaps = fading | forward paper | Ledger: not enough data. | [M-0049-lengthening-gaps-fading.md](methods/M-0049-lengthening-gaps-fading.md) |
| M-0050 | Hawkes intensity / bursts | descriptive only | Ledger: not enough data. | [M-0050-hawkes-intensity-bursts.md](methods/M-0050-hawkes-intensity-bursts.md) |
| M-0051 | Unique-wallet growth | tested | The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations. | [M-0051-unique-wallet-growth.md](methods/M-0051-unique-wallet-growth.md) |
| M-0052 | Wallet concentration | descriptive only | Ledger: not enough data. | [M-0052-wallet-concentration.md](methods/M-0052-wallet-concentration.md) |
| M-0053 | 8no0x8 Pulse Desk demo | descriptive only | The demo has no trade hashes, wallets or code; the dashboard date does not match the post; and the headline compares mid-day P&L to the day total. | [M-0053-8no0x8-pulse-desk-demo.md](methods/M-0053-8no0x8-pulse-desk-demo.md) |
| M-0054 | Rush-order burst veto | descriptive only | Ledger: not enough data. | [M-0054-rush-order-burst-veto.md](methods/M-0054-rush-order-burst-veto.md) |
| M-0055 | Jittered bot simulation | tested | FAIL against the locked spec-4 bar, pending Overseer review (not self-approved). | [M-0055-jittered-bot-simulation.md](methods/M-0055-jittered-bot-simulation.md) |
| M-0056 | Pulse veto baseline (Dec 3 folder) | descriptive only | The folder has a plan, runner and some fetch logs, but no results.md. | [M-0056-pulse-veto-baseline.md](methods/M-0056-pulse-veto-baseline.md) |
| M-0118 | Backup pulse sample run (what a pulse looks like on public trades) | descriptive only | Method demo only (Overseers: method demo ACCEPTED; any trading use of the numbers REJECTED). | [M-0118-backup-pulse-sample-run.md](methods/M-0118-backup-pulse-sample-run.md) |
| M-0119 | Backup pulse scaled test (rush-order veto, forced-flow pause) | queued | Not run. | [M-0119-backup-pulse-scaled-test.md](methods/M-0119-backup-pulse-scaled-test.md) |
| M-0146 | Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) | tested | 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; RISK-RULE-NON-COMPLIANT SCREEN. | [M-0146-pulse-taker-flow-veto-and-fading-set-v2.md](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) |

## Whale / who's-buying

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0057 | Kraken taker imbalance on BTC/ETH/SOL | forward paper | Not a backtest. | [M-0057-kraken-taker-imbalance-on-btc-eth-sol.md](methods/M-0057-kraken-taker-imbalance-on-btc-eth-sol.md) |
| M-0058 | Smart-wallet filter | forward paper | Not a backtest. | [M-0058-smart-wallet-filter.md](methods/M-0058-smart-wallet-filter.md) |
| M-0059 | Exchange net flows | forward paper | No backtest. | [M-0059-exchange-net-flows.md](methods/M-0059-exchange-net-flows.md) |
| M-0060 | Wallet lineage | forward paper | No backtest (hindsight labels would cheat). | [M-0060-wallet-lineage.md](methods/M-0060-wallet-lineage.md) |
| M-0061 | Hyperliquid top traders | forward paper | No backtest. | [M-0061-hyperliquid-top-traders.md](methods/M-0061-hyperliquid-top-traders.md) |
| M-0062 | Whale Alert posts on X | forward paper | No backtest. | [M-0062-whale-alert-posts-on-x.md](methods/M-0062-whale-alert-posts-on-x.md) |
| M-0063 | Funding-source tracing | descriptive only | Ledger: not enough data. | [M-0063-funding-source-tracing.md](methods/M-0063-funding-source-tracing.md) |
| M-0064 | Mixer / bridge hops | descriptive only | Ledger: not enough data. | [M-0064-mixer-bridge-hops.md](methods/M-0064-mixer-bridge-hops.md) |
| M-0065 | Smart-money copying | tested | Every measured follow-the-wallet test in the research lost money out of sample. | [M-0065-smart-money-copying.md](methods/M-0065-smart-money-copying.md) |
| M-0066 | Rug-dev graveyard | tested | The pre-registered holdout did not pass as a trading filter. | [M-0066-rug-dev-graveyard.md](methods/M-0066-rug-dev-graveyard.md) |
| M-0067 | Launch-bundle screen | forward paper | Ledger: not enough data (forward test pending; courtesy veto only). | [M-0067-launch-bundle-screen.md](methods/M-0067-launch-bundle-screen.md) |
| M-0068 | Labeled-wallet bait and frontrunning | descriptive only | Ledger: not enough data. | [M-0068-labeled-wallet-bait-and-frontrunning.md](methods/M-0068-labeled-wallet-bait-and-frontrunning.md) |
| M-0069 | 3-wallet rule | descriptive only | Ledger: not enough data. | [M-0069-3-wallet-rule.md](methods/M-0069-3-wallet-rule.md) |
| M-0070 | Fresh-wallet alerts | descriptive only | Ledger: not enough data. | [M-0070-fresh-wallet-alerts.md](methods/M-0070-fresh-wallet-alerts.md) |
| M-0071 | Pump-group copying | descriptive only | Copying or front-running pump groups and VIP calls was rejected by the overseers. | [M-0071-pump-group-copying.md](methods/M-0071-pump-group-copying.md) |
| M-0072 | X 'Grok + smart wallets' posts | descriptive only | The posts describe a simulated session and do not include trade logs. | [M-0072-x-grok-smart-wallets-posts.md](methods/M-0072-x-grok-smart-wallets-posts.md) |
| M-0073 | Wallet tools comparison | descriptive only | Ledger: not enough data. | [M-0073-wallet-tools-comparison.md](methods/M-0073-wallet-tools-comparison.md) |
| M-0074 | Clean creator history | tested | Classification verdict: FAIL ('clean history means something' = lower high-risk rate, all four bars). | [M-0074-clean-creator-history.md](methods/M-0074-clean-creator-history.md) |
| M-0147 | Throwaway funding-chain veto v2 (MELT dev wallets) | tested | CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED. | [M-0147-throwaway-funding-chain-veto-v2.md](methods/M-0147-throwaway-funding-chain-veto-v2.md) |

## Fast scalping / low-fee exchanges

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0075 | Low-fee 1-minute scalping | tested | This hasn't worked so far. | [M-0075-low-fee-1-minute-scalping.md](methods/M-0075-low-fee-1-minute-scalping.md) |

## Fees, venues and subscriptions

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0076 | Kraken+ subscription vs fee venues for recurring buys | descriptive only | Kraken+ saved money only against the plain Kraken app, and only above about $500 a month (break-even about $499 monthly or $417 annual). | [M-0076-kraken-subscription-vs-fee-venues-for-recurring.md](methods/M-0076-kraken-subscription-vs-fee-venues-for-recurring.md) |
| M-0077 | Exchange and swap head-to-head | descriptive only | A comparison study, not a trading method. | [M-0077-exchange-and-swap-head-to-head.md](methods/M-0077-exchange-and-swap-head-to-head.md) |
| M-0122 | Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive | descriptive only | Cash App Auto Buy (0%), Binance.US Advanced taker (0.067%), Strike recurring (0.21%), Bitstamp USA taker (0.42%) and Schwab (0.75%) are the lowest measured or published… | [M-0122-venue-cost-ranking-fees-spreads-and-subscription.md](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md) |

## Shorting, futures and bets

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0078 | Shorts allowed (existing rules with shorts) | tested | This hasn't worked. | [M-0078-shorts-allowed.md](methods/M-0078-shorts-allowed.md) |
| M-0079 | Funding carry | queued | No results file yet. | [M-0079-funding-carry.md](methods/M-0079-funding-carry.md) |
| M-0080 | Hedging a holding | queued | No results file yet. | [M-0080-hedging-a-holding.md](methods/M-0080-hedging-a-holding.md) |
| M-0081 | Prediction markets (crypto forward) | forward paper | No backtest results file. | [M-0081-prediction-markets.md](methods/M-0081-prediction-markets.md) |
| M-0148 | Funding-carry train-block fast-check (cross-check, not official) | descriptive only | CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. | [M-0148-funding-carry-train-block-fast-check.md](methods/M-0148-funding-carry-train-block-fast-check.md) |

## Market moods / regime switching

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0082 | Four-mood regime switching | tested | This hasn't worked so far. | [M-0082-four-mood-regime-switching.md](methods/M-0082-four-mood-regime-switching.md) |
| M-0121 | Results by market condition (rising / sideways / falling and calendar eras) | descriptive only | Fees explain more of the losses than crashes. | [M-0121-results-by-market-condition.md](methods/M-0121-results-by-market-condition.md) |

## Timing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0083 | Hour-of-day / sessions | descriptive only | Ledger: not enough data as an edge. | [M-0083-hour-of-day-sessions.md](methods/M-0083-hour-of-day-sessions.md) |
| M-0084 | Hour-of-day directional entry | tested | The pre-registered holdout did not pass. | [M-0084-hour-of-day-directional-entry.md](methods/M-0084-hour-of-day-directional-entry.md) |
| M-0085 | CME weekend gap | tested | The gap-fill rule lost to a mirror-level placebo (gap level first in 161 of 392 decided races vs 231 for the mirror, 41%), and the weekend gap itself ended when CME went… | [M-0085-cme-weekend-gap.md](methods/M-0085-cme-weekend-gap.md) |
| M-0086 | Funding-rate windows | tested | The pre-registered holdout did not pass. | [M-0086-funding-rate-windows.md](methods/M-0086-funding-rate-windows.md) |
| M-0087 | ETF flow timing | descriptive only | Ledger: not enough data. | [M-0087-etf-flow-timing.md](methods/M-0087-etf-flow-timing.md) |
| M-0088 | FOMC / CPI / NFP no-entry window | forward paper | Overseers kept this as a risk veto only, not an entry rule. | [M-0088-fomc-cpi-nfp-no-entry-window.md](methods/M-0088-fomc-cpi-nfp-no-entry-window.md) |
| M-0089 | FOMC / CPI / NFP fade | tested | The pre-registered holdout did not pass. | [M-0089-fomc-cpi-nfp-fade.md](methods/M-0089-fomc-cpi-nfp-fade.md) |
| M-0090 | Upbit / Bithumb listings | tested | The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency). | [M-0090-upbit-bithumb-listings.md](methods/M-0090-upbit-bithumb-listings.md) |
| M-0091 | Token unlocks | descriptive only | Ledger: not enough data. | [M-0091-token-unlocks.md](methods/M-0091-token-unlocks.md) |
| M-0092 | Quiet-vol 4h breakout | tested | The pre-registered holdout did not pass. | [M-0092-quiet-vol-4h-breakout.md](methods/M-0092-quiet-vol-4h-breakout.md) |
| M-0151 | Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed) | queued | Prereg filed 2026-12-06 18:44 MST, not code-locked, not run, no keys. | [M-0151-timing-variants-of-finished-buy-sell-strategies.md](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) |

## Dec 3 screens / Other

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0093 | Stablecoin supply growth | tested | Failed the pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. | [M-0093-stablecoin-supply-growth.md](methods/M-0093-stablecoin-supply-growth.md) |
| M-0094 | Coinbase premium | tested | CONTEXT ONLY (OKX global is not an allowed venue). | [M-0094-coinbase-premium.md](methods/M-0094-coinbase-premium.md) |
| M-0095 | Cross-sectional momentum (Batch 07, long only) | tested | Both co-primaries failed. | [M-0095-cross-sectional-momentum.md](methods/M-0095-cross-sectional-momentum.md) |
| M-0096 | Fear & Greed extreme fear | tested | FAIL (insufficient sample). | [M-0096-fear-greed-extreme-fear.md](methods/M-0096-fear-greed-extreme-fear.md) |
| M-0097 | 15-minute reversal after taker flow | tested | FAIL. | [M-0097-15-minute-reversal-after-taker-flow.md](methods/M-0097-15-minute-reversal-after-taker-flow.md) |
| M-0098 | MSTR Monday purchase filing | tested | FAIL (insufficient sample). | [M-0098-mstr-monday-purchase-filing.md](methods/M-0098-mstr-monday-purchase-filing.md) |
| M-0099 | ETH/BTC rotation | tested | FAIL (insufficient sample). | [M-0099-eth-btc-rotation.md](methods/M-0099-eth-btc-rotation.md) |
| M-0100 | Liquidation proxy (SOL) | tested | FAIL (insufficient sample) and DISALLOWED as a buy/primary (no stop). | [M-0100-liquidation-proxy.md](methods/M-0100-liquidation-proxy.md) |
| M-0101 | Hash ribbons (miner stress) | tested | FAIL (insufficient sample). | [M-0101-hash-ribbons.md](methods/M-0101-hash-ribbons.md) |
| M-0102 | SOL DEX volume | tested | FAIL (insufficient sample). | [M-0102-sol-dex-volume.md](methods/M-0102-sol-dex-volume.md) |
| M-0111 | Google Trends attention shock | descriptive only | Not run. | [M-0111-google-trends-attention-shock.md](methods/M-0111-google-trends-attention-shock.md) |
| M-0112 | US-exchange listing announcements | descriptive only | Not run. | [M-0112-us-exchange-listing-announcements.md](methods/M-0112-us-exchange-listing-announcements.md) |
| M-0113 | BTC options risk-reversal | descriptive only | Not run. | [M-0113-btc-options-risk-reversal.md](methods/M-0113-btc-options-risk-reversal.md) |
| M-0114 | STH cost-basis (Glassnode) | descriptive only | Not run. | [M-0114-sth-cost-basis.md](methods/M-0114-sth-cost-basis.md) |
| M-0115 | Crowd-euphoria veto | descriptive only | Not run. | [M-0115-crowd-euphoria-veto.md](methods/M-0115-crowd-euphoria-veto.md) |
| M-0116 | Polymarket odds lead-lag | descriptive only | Not run. | [M-0116-polymarket-odds-lead-lag.md](methods/M-0116-polymarket-odds-lead-lag.md) |
| M-0117 | Fear & Greed spread multiplier | descriptive only | Not run. | [M-0117-fear-greed-spread-multiplier.md](methods/M-0117-fear-greed-spread-multiplier.md) |
| M-0142 | Four-gate permutation harness (CB-5) | queued | Built (not a trading rule; no results file). | [M-0142-four-gate-permutation-harness.md](methods/M-0142-four-gate-permutation-harness.md) |

## Filters and vetoes

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0103 | Order-book depth veto | forward paper | Ledger: not enough data. | [M-0103-order-book-depth-veto.md](methods/M-0103-order-book-depth-veto.md) |
| M-0104 | BTC stablecoin-supply filter | descriptive only | Ledger: not enough data. | [M-0104-btc-stablecoin-supply-filter.md](methods/M-0104-btc-stablecoin-supply-filter.md) |
| M-0105 | Common veto-filter clauses | descriptive only | This is shared legal/cost/allowlist language for other filters, not a method with its own trade results. | [M-0105-common-veto-filter-clauses.md](methods/M-0105-common-veto-filter-clauses.md) |

## Forward paper / paper fleet

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0106 | Paper fleet (12 hourly books) | forward paper | No book has reached 100 closed trades and 30 days in the files reviewed. | [M-0106-paper-fleet.md](methods/M-0106-paper-fleet.md) |

## Claims we checked

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0107 | Linked-articles claims audit (13 items) | descriptive only | None of the 'my bot made thousands' claims held up as a verified bot recipe. | [M-0107-linked-articles-claims-audit.md](methods/M-0107-linked-articles-claims-audit.md) |

## Classic chart strategies

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0125 | Dow Theory confirmation (crypto analog) | queued | Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). | [M-0125-dow-theory-confirmation.md](methods/M-0125-dow-theory-confirmation.md) |
| M-0126 | Failure swings (price) | descriptive only | Not run. | [M-0126-failure-swings.md](methods/M-0126-failure-swings.md) |
| M-0127 | Support and resistance with role reversal | descriptive only | Not run as a swing-level role-reversal rule. | [M-0127-support-and-resistance-with-role-reversal.md](methods/M-0127-support-and-resistance-with-role-reversal.md) |
| M-0128 | Trendline bounce and break | queued | Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). | [M-0128-trendline-bounce-and-break.md](methods/M-0128-trendline-bounce-and-break.md) |
| M-0129 | Fan principle (third-line break) | descriptive only | Not run. | [M-0129-fan-principle.md](methods/M-0129-fan-principle.md) |
| M-0130 | Trendline slope and 45-degree lines | descriptive only | Not run. | [M-0130-trendline-slope-and-45-degree-lines.md](methods/M-0130-trendline-slope-and-45-degree-lines.md) |
| M-0131 | Trend channels | queued | Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). | [M-0131-trend-channels.md](methods/M-0131-trend-channels.md) |
| M-0132 | Classic percentage retracements (1/3, 1/2, 2/3) | descriptive only | Not run as a 1/3–1/2–2/3 set. | [M-0132-classic-percentage-retracements.md](methods/M-0132-classic-percentage-retracements.md) |
| M-0133 | Fibonacci retracement zone (38/50/62) | descriptive only | Partly tested in a close form: M-0035, M-0036 and M-0037 ran a 61.8% bounce on 4-hour, daily and weekly bars and have not worked so far (gates failed). | [M-0133-fibonacci-retracement-zone.md](methods/M-0133-fibonacci-retracement-zone.md) |
| M-0134 | Speed resistance lines | descriptive only | Not run. | [M-0134-speed-resistance-lines.md](methods/M-0134-speed-resistance-lines.md) |
| M-0135 | Internal trendlines | descriptive only | Not run. | [M-0135-internal-trendlines.md](methods/M-0135-internal-trendlines.md) |
| M-0136 | Reversal days and selling climaxes | queued | Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). | [M-0136-reversal-days-and-selling-climaxes.md](methods/M-0136-reversal-days-and-selling-climaxes.md) |
| M-0137 | Double tops and double bottoms | descriptive only | Not run. | [M-0137-double-tops-and-double-bottoms.md](methods/M-0137-double-tops-and-double-bottoms.md) |
| M-0138 | Point-and-figure signals | descriptive only | Not run. | [M-0138-point-and-figure-signals.md](methods/M-0138-point-and-figure-signals.md) |
| M-0139 | Multi-timeframe and degrees of trend | queued | Queued, not run (CB-23 preregs only; needs the event-harness extension, a code lock and two keys). | [M-0139-multi-timeframe-and-degrees-of-trend.md](methods/M-0139-multi-timeframe-and-degrees-of-trend.md) |
| M-0140 | Volume and open-interest confirmation | descriptive only | Not run as a confirmation filter. | [M-0140-volume-and-open-interest-confirmation.md](methods/M-0140-volume-and-open-interest-confirmation.md) |
| M-0141 | Logarithmic-scale trendlines | descriptive only | Not run. | [M-0141-logarithmic-scale-trendlines.md](methods/M-0141-logarithmic-scale-trendlines.md) |
| M-0152 | CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries) | queued | Queued, not run (prereg only; needs Overseer 3 review, hx_event.py, a cb23w code lock and two keys, and starts only after the CB-23 primaries are filed). | [M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md) |

## Alphabetical index

- 0.618-0.65 zone → [M-0150](methods/M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md) (FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist))
- 1.272 time ratio → [M-0110](methods/M-0110-square-root-of-phi-time-steps.md) (Square-root-of-phi time steps)
- 126 variants → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- 15-minute reversal after taker flow → [M-0097](methods/M-0097-15-minute-reversal-after-taker-flow.md)
- 1st and 15th → [M-0002](methods/M-0002-1st-and-15th.md)
- 2026-12-03-funding-rate-windows → [M-0086](methods/M-0086-funding-rate-windows.md) (Funding-rate windows)
- 2026-12-04-linked-articles-audit → [M-0107](methods/M-0107-linked-articles-claims-audit.md) (Linked-articles claims audit (13 items))
- 2026-12-06-fc-fastcheck → [M-0148](methods/M-0148-funding-carry-train-block-fast-check.md) (Funding-carry train-block fast-check (cross-check, not official))
- 2026-12-06-pulse-taker-flow → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- 2026-12-06-throwaway-funding-veto → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- 27-coin 4h widening → [M-0152](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md) (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- 3-box reversal → [M-0138](methods/M-0138-point-and-figure-signals.md) (Point-and-figure signals)
- 3-wallet rule → [M-0069](methods/M-0069-3-wallet-rule.md)
- 38.2 50 61.8 → [M-0133](methods/M-0133-fibonacci-retracement-zone.md) (Fibonacci retracement zone (38/50/62))
- 45-degree trendline → [M-0130](methods/M-0130-trendline-slope-and-45-degree-lines.md) (Trendline slope and 45-degree lines)
- 50 percent retracement → [M-0132](methods/M-0132-classic-percentage-retracements.md) (Classic percentage retracements (1/3, 1/2, 2/3))
- 61.8% retracement bounce, 4-hour → [M-0035](methods/M-0035-61-8-retracement-bounce-4-hour.md)
- 61.8% retracement bounce, daily → [M-0036](methods/M-0036-61-8-retracement-bounce-daily.md)
- 61.8% retracement bounce, weekly → [M-0037](methods/M-0037-61-8-retracement-bounce-weekly.md)
- 8no0x8 Pulse Desk demo → [M-0053](methods/M-0053-8no0x8-pulse-desk-demo.md)
- _harness → [M-0142](methods/M-0142-four-gate-permutation-harness.md) (Four-gate permutation harness (CB-5))
- a MOM → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- A_W7 → [M-0094](methods/M-0094-coinbase-premium.md) (Coinbase premium)
- anchored day counts → [M-0108](methods/M-0108-anchored-fibonacci-day-counts.md) (Anchored Fibonacci day counts (descriptive only))
- Anchored Fibonacci day counts (descriptive only) → [M-0108](methods/M-0108-anchored-fibonacci-day-counts.md)
- b MR → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- B-Mon → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- B-Sun → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- b07-15m-reversal → [M-0097](methods/M-0097-15-minute-reversal-after-taker-flow.md) (15-minute reversal after taker flow)
- b07-coinbase-premium → [M-0094](methods/M-0094-coinbase-premium.md) (Coinbase premium)
- b07-ethbtc-rotation → [M-0099](methods/M-0099-eth-btc-rotation.md) (ETH/BTC rotation)
- b07-fear-greed → [M-0096](methods/M-0096-fear-greed-extreme-fear.md) (Fear & Greed extreme fear)
- b07-hash-ribbons → [M-0101](methods/M-0101-hash-ribbons.md) (Hash ribbons (miner stress))
- b07-liquidation-proxy → [M-0100](methods/M-0100-liquidation-proxy.md) (Liquidation proxy (SOL))
- b07-mstr-8k → [M-0098](methods/M-0098-mstr-monday-purchase-filing.md) (MSTR Monday purchase filing)
- b07-sol-dex-volume → [M-0102](methods/M-0102-sol-dex-volume.md) (SOL DEX volume)
- b07-stablecoin-supply → [M-0093](methods/M-0093-stablecoin-supply-growth.md) (Stablecoin supply growth)
- b07-xs-momentum → [M-0095](methods/M-0095-cross-sectional-momentum.md) (Cross-sectional momentum (Batch 07, long only))
- B1 → [M-0004](methods/M-0004-popular-timing-every-other-friday-1-am-mt.md) (Popular timing, every other Friday 1 AM MST)
- B1 UTC twin (2 AM MST) → [M-0005](methods/M-0005-popular-timing-every-other-friday-8-00-utc.md) (Popular timing, every other Friday 8:00 UTC)
- B1u → [M-0005](methods/M-0005-popular-timing-every-other-friday-8-00-utc.md) (Popular timing, every other Friday 8:00 UTC)
- B2 → [M-0006](methods/M-0006-two-buys-every-two-weeks.md) (Two buys every two weeks (Sun 5 PM + Fri 1 AM MST))
- backlog item 14 → [M-0114](methods/M-0114-sth-cost-basis.md) (STH cost-basis (Glassnode))
- backlog item 15 → [M-0115](methods/M-0115-crowd-euphoria-veto.md) (Crowd-euphoria veto)
- backlog item 18 → [M-0116](methods/M-0116-polymarket-odds-lead-lag.md) (Polymarket odds lead-lag)
- backlog item 19 → [M-0117](methods/M-0117-fear-greed-spread-multiplier.md) (Fear & Greed spread multiplier)
- backlog item 5 → [M-0111](methods/M-0111-google-trends-attention-shock.md) (Google Trends attention shock)
- backlog item 7 → [M-0112](methods/M-0112-us-exchange-listing-announcements.md) (US-exchange listing announcements)
- backlog item 8 → [M-0113](methods/M-0113-btc-options-risk-reversal.md) (BTC options risk-reversal)
- Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) → [M-0120](methods/M-0120-backup-phi-winter-harmonic-pilot.md)
- Backup pulse sample run (what a pulse looks like on public trades) → [M-0118](methods/M-0118-backup-pulse-sample-run.md)
- Backup pulse scaled test (rush-order veto, forced-flow pause) → [M-0119](methods/M-0119-backup-pulse-scaled-test.md)
- backup-phi-winter-pilot → [M-0120](methods/M-0120-backup-phi-winter-harmonic-pilot.md) (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- backup-pulse-sample → [M-0118](methods/M-0118-backup-pulse-sample-run.md) (Backup pulse sample run (what a pulse looks like on public trades))
- backup-pulse-scaled → [M-0119](methods/M-0119-backup-pulse-scaled-test.md) (Backup pulse scaled test (rush-order veto, forced-flow pause))
- binanceus-depth-veto → [M-0103](methods/M-0103-order-book-depth-veto.md) (Order-book depth veto)
- biweekly and monthly day/hour grid → [M-0008](methods/M-0008-dca-day-and-hour-grid.md) (DCA day-and-hour grid)
- biweekly trading rule → [M-0017](methods/M-0017-s2-ranked-every-other-sunday.md) (S2, ranked every other Sunday)
- BTC ETH confirmation → [M-0125](methods/M-0125-dow-theory-confirmation.md) (Dow Theory confirmation (crypto analog))
- BTC options risk-reversal → [M-0113](methods/M-0113-btc-options-risk-reversal.md)
- BTC stablecoin-supply filter → [M-0104](methods/M-0104-btc-stablecoin-supply-filter.md)
- BTC/ETH public chain net flows → [M-0059](methods/M-0059-exchange-net-flows.md) (Exchange net flows)
- bundled_nojito → [M-0067](methods/M-0067-launch-bundle-screen.md) (Launch-bundle screen)
- ByStock 0.382 → [M-0149](methods/M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md) (FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock))
- c PULSE → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- C-06 family → [M-0107](methods/M-0107-linked-articles-claims-audit.md) (Linked-articles claims audit (13 items))
- C0 → [M-0007](methods/M-0007-random-day-plan.md) (Random-day plan)
- C3 → [M-0003](methods/M-0003-lump-sum-buy-and-hold.md) (Lump-sum buy-and-hold)
- caduceus shape → [M-0029](methods/M-0029-shrinking-swing-compression.md) (Shrinking-swing compression)
- candle-proxy pulse → [M-0040](methods/M-0040-volume-and-range-burst-4-hour.md) (Volume-and-range burst, 4-hour)
- CB-23 widening → [M-0152](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md) (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries) → [M-0152](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md)
- cb23w → [M-0152](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md) (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- cepstral coherence → [M-0109](methods/M-0109-cepstrum-style-coherence-score.md) (Cepstrum-style coherence score)
- Cepstrum-style coherence score → [M-0109](methods/M-0109-cepstrum-style-coherence-score.md)
- channel breakout → [M-0144](methods/M-0144-donchian-breakout-daily.md) (Donchian breakout, daily)
- channel return line → [M-0131](methods/M-0131-trend-channels.md) (Trend channels)
- cheapest way to buy bitcoin → [M-0122](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md) (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- Classic percentage retracements (1/3, 1/2, 2/3) → [M-0132](methods/M-0132-classic-percentage-retracements.md)
- Clean creator history → [M-0074](methods/M-0074-clean-creator-history.md)
- clean-creator-history → [M-0074](methods/M-0074-clean-creator-history.md) (Clean creator history)
- CLEAN_2 → [M-0074](methods/M-0074-clean-creator-history.md) (Clean creator history)
- clockwork → [M-0047](methods/M-0047-gap-regularity.md) (Gap regularity (clockwork flag))
- CME weekend gap → [M-0085](methods/M-0085-cme-weekend-gap.md)
- Coinbase premium → [M-0094](methods/M-0094-coinbase-premium.md)
- Coinbase taker buy/sell imbalance → [M-0046](methods/M-0046-coinbase-taker-buy-sell-imbalance.md)
- Common veto-filter clauses → [M-0105](methods/M-0105-common-veto-filter-clauses.md)
- common-veto-filter-clauses → [M-0105](methods/M-0105-common-veto-filter-clauses.md) (Common veto-filter clauses)
- Cross-coin harmonic ranking → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md)
- Cross-section momentum, weekly → [M-0012](methods/M-0012-cross-section-momentum-weekly.md)
- Cross-sectional momentum (Batch 07, long only) → [M-0095](methods/M-0095-cross-sectional-momentum.md)
- Crowd-euphoria veto → [M-0115](methods/M-0115-crowd-euphoria-veto.md)
- CX-PHI-* → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- Cycle-phase DCA filter → [M-0009](methods/M-0009-cycle-phase-dca-filter.md)
- cycle-timed monthly buy → [M-0009](methods/M-0009-cycle-phase-dca-filter.md) (Cycle-phase DCA filter)
- D. Winter phi-market claims (Dec 3 review) → [M-0031](methods/M-0031-d-winter-phi-market-claims.md)
- DCA day-and-hour grid → [M-0008](methods/M-0008-dca-day-and-hour-grid.md)
- Dec 3 phi/fib → [M-0030](methods/M-0030-phi-fibonacci-levels.md) (Phi / Fibonacci levels (Dec 3 pre-registered test))
- degrees of trend → [M-0139](methods/M-0139-multi-timeframe-and-degrees-of-trend.md) (Multi-timeframe and degrees of trend)
- Deribit snapshots → [M-0113](methods/M-0113-btc-options-risk-reversal.md) (BTC options risk-reversal)
- Donchian breakout, daily → [M-0144](methods/M-0144-donchian-breakout-daily.md)
- double bottom → [M-0137](methods/M-0137-double-tops-and-double-bottoms.md) (Double tops and double bottoms)
- double top → [M-0137](methods/M-0137-double-tops-and-double-bottoms.md) (Double tops and double bottoms)
- Double tops and double bottoms → [M-0137](methods/M-0137-double-tops-and-double-bottoms.md)
- Dow Theory confirmation (crypto analog) → [M-0125](methods/M-0125-dow-theory-confirmation.md)
- dow-theory-confirmation → [M-0125](methods/M-0125-dow-theory-confirmation.md) (Dow Theory confirmation (crypto analog))
- DV-1d → [M-0045](methods/M-0045-volume-divergence.md) (Volume divergence)
- DV-4h → [M-0045](methods/M-0045-volume-divergence.md) (Volume divergence)
- Elliott Wave → [M-0033](methods/M-0033-elliott-wave.md)
- EMA 20/50 crossover → [M-0143](methods/M-0143-ema-fast-slow-cross-daily.md) (EMA fast/slow cross, daily (incl. EMA 20/50))
- EMA fast/slow cross, daily (incl. EMA 20/50) → [M-0143](methods/M-0143-ema-fast-slow-cross-daily.md)
- ETF flow timing → [M-0087](methods/M-0087-etf-flow-timing.md)
- ETH exchange netflow → [M-0059](methods/M-0059-exchange-net-flows.md) (Exchange net flows)
- ETH/BTC rotation → [M-0099](methods/M-0099-eth-btc-rotation.md)
- ETH_20_100 → [M-0099](methods/M-0099-eth-btc-rotation.md) (ETH/BTC rotation)
- euphoria veto → [M-0115](methods/M-0115-crowd-euphoria-veto.md) (Crowd-euphoria veto)
- event_24h → [M-0098](methods/M-0098-mstr-monday-purchase-filing.md) (MSTR Monday purchase filing)
- every other Wednesday 13:00 UTC → [M-0007](methods/M-0007-random-day-plan.md) (Random-day plan)
- Exchange and swap head-to-head → [M-0077](methods/M-0077-exchange-and-swap-head-to-head.md)
- Exchange net flows → [M-0059](methods/M-0059-exchange-net-flows.md)
- F-1d → [M-0036](methods/M-0036-61-8-retracement-bounce-daily.md) (61.8% retracement bounce, daily)
- F-1w → [M-0037](methods/M-0037-61-8-retracement-bounce-weekly.md) (61.8% retracement bounce, weekly)
- F-4h → [M-0035](methods/M-0035-61-8-retracement-bounce-4-hour.md) (61.8% retracement bounce, 4-hour)
- F1 depth logger → [M-0103](methods/M-0103-order-book-depth-veto.md) (Order-book depth veto)
- F2 → [M-0093](methods/M-0093-stablecoin-supply-growth.md) (Stablecoin supply growth)
- F2 filter (later prereg) → [M-0104](methods/M-0104-btc-stablecoin-supply-filter.md) (BTC stablecoin-supply filter)
- failure swing → [M-0126](methods/M-0126-failure-swings.md) (Failure swings (price))
- Failure swings (price) → [M-0126](methods/M-0126-failure-swings.md)
- failure to reach channel → [M-0131](methods/M-0131-trend-channels.md) (Trend channels)
- fan lines → [M-0129](methods/M-0129-fan-principle.md) (Fan principle (third-line break))
- fan principle → [M-0129](methods/M-0129-fan-principle.md) (Fan principle (third-line break))
- Fan principle (third-line break) → [M-0129](methods/M-0129-fan-principle.md)
- FC cross-check → [M-0148](methods/M-0148-funding-carry-train-block-fast-check.md) (Funding-carry train-block fast-check (cross-check, not official))
- FC widened → [M-0079](methods/M-0079-funding-carry.md) (Funding carry)
- FC-BE15 → [M-0079](methods/M-0079-funding-carry.md) (Funding carry)
- FC-BE30 → [M-0079](methods/M-0079-funding-carry.md) (Funding carry)
- FC-FASTCHECK → [M-0148](methods/M-0148-funding-carry-train-block-fast-check.md) (Funding-carry train-block fast-check (cross-check, not official))
- FC-SIGN → [M-0079](methods/M-0079-funding-carry.md) (Funding carry)
- Fear & Greed extreme fear → [M-0096](methods/M-0096-fear-greed-extreme-fear.md)
- Fear & Greed spread multiplier → [M-0117](methods/M-0117-fear-greed-spread-multiplier.md)
- fee ranking → [M-0122](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md) (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- fees-venues-subscriptions → [M-0076](methods/M-0076-kraken-subscription-vs-fee-venues-for-recurring.md) (Kraken+ subscription vs fee venues for recurring buys)
- Fib retracement zone → [M-0133](methods/M-0133-fibonacci-retracement-zone.md) (Fibonacci retracement zone (38/50/62))
- fib-kraken-alt-swings → [M-0038](methods/M-0038-fibonacci-kraken-alt-swings.md) (Fibonacci Kraken alt swings)
- Fibonacci day gaps 13/21/34/55 → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- Fibonacci Kraken alt swings → [M-0038](methods/M-0038-fibonacci-kraken-alt-swings.md)
- Fibonacci retracement zone (38/50/62) → [M-0133](methods/M-0133-fibonacci-retracement-zone.md)
- Fibonacci time cycles → [M-0032](methods/M-0032-fibonacci-time-cycles.md)
- Fibonacci-gap DCA → [M-0010](methods/M-0010-fibonacci-gap-dca.md)
- first-day pop → [M-0090](methods/M-0090-upbit-bithumb-listings.md) (Upbit / Bithumb listings)
- fleet_loop :12 → [M-0106](methods/M-0106-paper-fleet.md) (Paper fleet (12 hourly books))
- FM-CALM → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- FM-CALM-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- FM-FULL → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- FM-NERV → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- FM-RANGE → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- fng spread multiplier → [M-0117](methods/M-0117-fear-greed-spread-multiplier.md) (Fear & Greed spread multiplier)
- fng-spread-context → [M-0096](methods/M-0096-fear-greed-extreme-fear.md) (Fear & Greed extreme fear)
- FOMC / CPI / NFP fade → [M-0089](methods/M-0089-fomc-cpi-nfp-fade.md)
- FOMC / CPI / NFP no-entry window → [M-0088](methods/M-0088-fomc-cpi-nfp-no-entry-window.md)
- forced-flow z → [M-0119](methods/M-0119-backup-pulse-scaled-test.md) (Backup pulse scaled test (rush-order veto, forced-flow pause))
- Four-gate permutation harness (CB-5) → [M-0142](methods/M-0142-four-gate-permutation-harness.md)
- FOUR-MOOD → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- Four-mood regime switching → [M-0082](methods/M-0082-four-mood-regime-switching.md)
- FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) → [M-0150](methods/M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md)
- FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) → [M-0149](methods/M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md)
- FractalWave forecast pilot → [M-0120](methods/M-0120-backup-phi-winter-harmonic-pilot.md) (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- FractalWave-length cycle windows → [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md)
- fresh-token AUC unique buyers → [M-0051](methods/M-0051-unique-wallet-growth.md) (Unique-wallet growth)
- fresh-wallet → [M-0070](methods/M-0070-fresh-wallet-alerts.md) (Fresh-wallet alerts)
- Fresh-wallet alerts → [M-0070](methods/M-0070-fresh-wallet-alerts.md)
- funded just before launch → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- Funding carry → [M-0079](methods/M-0079-funding-carry.md)
- FUNDING-CARRY → [M-0079](methods/M-0079-funding-carry.md) (Funding carry)
- Funding-carry train-block fast-check (cross-check, not official) → [M-0148](methods/M-0148-funding-carry-train-block-fast-check.md)
- Funding-rate windows → [M-0086](methods/M-0086-funding-rate-windows.md)
- Funding-source tracing → [M-0063](methods/M-0063-funding-source-tracing.md)
- Gap regularity (clockwork flag) → [M-0047](methods/M-0047-gap-regularity.md)
- gap-fill → [M-0085](methods/M-0085-cme-weekend-gap.md) (CME weekend gap)
- GECKO → [M-0105](methods/M-0105-common-veto-filter-clauses.md) (Common veto-filter clauses)
- golden pocket → [M-0150](methods/M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md) (FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist))
- Google Trends attention shock → [M-0111](methods/M-0111-google-trends-attention-shock.md)
- google-trends → [M-0111](methods/M-0111-google-trends-attention-shock.md) (Google Trends attention shock)
- Gould speed resistance → [M-0134](methods/M-0134-speed-resistance-lines.md) (Speed resistance lines)
- grok-smart-wallet-hype-posts → [M-0072](methods/M-0072-x-grok-smart-wallets-posts.md) (X 'Grok + smart wallets' posts)
- gross vs net by regime → [M-0121](methods/M-0121-results-by-market-condition.md) (Results by market condition (rising / sideways / falling and calendar eras))
- Gross-positive six vs recurring controls (GROSS-SIX) → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md)
- GROSS-SIX → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- GROSS-SIX vs CONTROLS → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- Hash ribbons (miner stress) → [M-0101](methods/M-0101-hash-ribbons.md)
- Hawkes intensity / bursts → [M-0050](methods/M-0050-hawkes-intensity-bursts.md)
- head-to-head venues → [M-0077](methods/M-0077-exchange-and-swap-head-to-head.md) (Exchange and swap head-to-head)
- heatmap picks → [M-0008](methods/M-0008-dca-day-and-hour-grid.md) (DCA day-and-hour grid)
- HEDGE → [M-0080](methods/M-0080-hedging-a-holding.md) (Hedging a holding)
- Hedging a holding → [M-0080](methods/M-0080-hedging-a-holding.md)
- HG-FF → [M-0080](methods/M-0080-hedging-a-holding.md) (Hedging a holding)
- HG-NF → [M-0080](methods/M-0080-hedging-a-holding.md) (Hedging a holding)
- HL top traders → [M-0061](methods/M-0061-hyperliquid-top-traders.md) (Hyperliquid top traders)
- HL whale → [M-0061](methods/M-0061-hyperliquid-top-traders.md) (Hyperliquid top traders)
- Hour-of-day / sessions → [M-0083](methods/M-0083-hour-of-day-sessions.md)
- Hour-of-day directional entry → [M-0084](methods/M-0084-hour-of-day-directional-entry.md)
- Hyperliquid top traders → [M-0061](methods/M-0061-hyperliquid-top-traders.md)
- internal trendline → [M-0135](methods/M-0135-internal-trendlines.md) (Internal trendlines)
- Internal trendlines → [M-0135](methods/M-0135-internal-trendlines.md)
- J1K1 → [M-0095](methods/M-0095-cross-sectional-momentum.md) (Cross-sectional momentum (Batch 07, long only))
- J2K2 → [M-0095](methods/M-0095-cross-sectional-momentum.md) (Cross-sectional momentum (Batch 07, long only))
- Jittered bot simulation → [M-0055](methods/M-0055-jittered-bot-simulation.md)
- K2 windows → [M-0088](methods/M-0088-fomc-cpi-nfp-no-entry-window.md) (FOMC / CPI / NFP no-entry window)
- key reversal day → [M-0136](methods/M-0136-reversal-days-and-selling-climaxes.md) (Reversal days and selling climaxes)
- Korean listings → [M-0090](methods/M-0090-upbit-bithumb-listings.md) (Upbit / Bithumb listings)
- Kraken taker imbalance on BTC/ETH/SOL → [M-0057](methods/M-0057-kraken-taker-imbalance-on-btc-eth-sol.md)
- Kraken+ study → [M-0076](methods/M-0076-kraken-subscription-vs-fee-venues-for-recurring.md) (Kraken+ subscription vs fee venues for recurring buys)
- Kraken+ subscription vs fee venues for recurring buys → [M-0076](methods/M-0076-kraken-subscription-vs-fee-venues-for-recurring.md)
- Kraken+ vs Coinbase One vs Cash App → [M-0122](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md) (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- labeled-wallet bait → [M-0068](methods/M-0068-labeled-wallet-bait-and-frontrunning.md) (Labeled-wallet bait and frontrunning)
- Labeled-wallet bait and frontrunning → [M-0068](methods/M-0068-labeled-wallet-bait-and-frontrunning.md)
- Launch-bundle screen → [M-0067](methods/M-0067-launch-bundle-screen.md)
- launch-bundle-cluster-screen → [M-0067](methods/M-0067-launch-bundle-screen.md) (Launch-bundle screen)
- Lengthening gaps = fading → [M-0049](methods/M-0049-lengthening-gaps-fading.md)
- lengthening-gaps fading (taker flow) → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- lineage_graveyard → [M-0066](methods/M-0066-rug-dev-graveyard.md) (Rug-dev graveyard)
- Linked-articles claims audit (13 items) → [M-0107](methods/M-0107-linked-articles-claims-audit.md)
- Liquidation proxy (SOL) → [M-0100](methods/M-0100-liquidation-proxy.md)
- listing-announcements → [M-0112](methods/M-0112-us-exchange-listing-announcements.md) (US-exchange listing announcements)
- live mid-quote logger → [M-0119](methods/M-0119-backup-pulse-scaled-test.md) (Backup pulse scaled test (rush-order veto, forced-flow pause))
- log-scale trendline → [M-0141](methods/M-0141-logarithmic-scale-trendlines.md) (Logarithmic-scale trendlines)
- Logarithmic-scale trendlines → [M-0141](methods/M-0141-logarithmic-scale-trendlines.md)
- Low-fee 1-minute scalping → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md)
- lowfee-scalping → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- Lump-sum buy-and-hold → [M-0003](methods/M-0003-lump-sum-buy-and-hold.md)
- M-xxxx-T1 → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- M-xxxx-T2 → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- M1 → [M-0001](methods/M-0001-monthly-on-the-1st.md) (Monthly on the 1st)
- M2 → [M-0002](methods/M-0002-1st-and-15th.md) (1st and 15th)
- MACRO → [M-0105](methods/M-0105-common-veto-filter-clauses.md) (Common veto-filter clauses)
- macro no-entry → [M-0088](methods/M-0088-fomc-cpi-nfp-no-entry-window.md) (FOMC / CPI / NFP no-entry window)
- macro-fomc-cpi-nfp fade → [M-0089](methods/M-0089-fomc-cpi-nfp-fade.md) (FOMC / CPI / NFP fade)
- market-regimes → [M-0121](methods/M-0121-results-by-market-condition.md) (Results by market condition (rising / sideways / falling and calendar eras))
- Masters / neurotrader888 permutation stack → [M-0142](methods/M-0142-four-gate-permutation-harness.md) (Four-gate permutation harness (CB-5))
- MCPT harness → [M-0142](methods/M-0142-four-gate-permutation-harness.md) (Four-gate permutation harness (CB-5))
- Mixer / bridge hops → [M-0064](methods/M-0064-mixer-bridge-hops.md)
- Monthly on the 1st → [M-0001](methods/M-0001-monthly-on-the-1st.md)
- most harmonic ranking → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md) (Cross-coin harmonic ranking)
- moving-average cross → [M-0143](methods/M-0143-ema-fast-slow-cross-daily.md) (EMA fast/slow cross, daily (incl. EMA 20/50))
- MSTR Monday purchase filing → [M-0098](methods/M-0098-mstr-monday-purchase-filing.md)
- Multi-timeframe and degrees of trend → [M-0139](methods/M-0139-multi-timeframe-and-degrees-of-trend.md)
- multi-timeframe trend → [M-0139](methods/M-0139-multi-timeframe-and-degrees-of-trend.md) (Multi-timeframe and degrees of trend)
- N-day high/low breakout → [M-0144](methods/M-0144-donchian-breakout-daily.md) (Donchian breakout, daily)
- neckline close → [M-0137](methods/M-0137-double-tops-and-double-bottoms.md) (Double tops and double bottoms)
- Nested phi cycles on several timeframes → [M-0025](methods/M-0025-nested-phi-cycles-on-several-timeframes.md)
- nonfailure swing bottom → [M-0126](methods/M-0126-failure-swings.md) (Failure swings (price))
- one-third retracement → [M-0132](methods/M-0132-classic-percentage-retracements.md) (Classic percentage retracements (1/3, 1/2, 2/3))
- open interest confirmation → [M-0140](methods/M-0140-volume-and-open-interest-confirmation.md) (Volume and open-interest confirmation)
- Order-book depth veto → [M-0103](methods/M-0103-order-book-depth-veto.md)
- P&F → [M-0138](methods/M-0138-point-and-figure-signals.md) (Point-and-figure signals)
- P-1d → [M-0041](methods/M-0041-volume-and-range-burst-daily.md) (Volume-and-range burst, daily)
- P-4h → [M-0040](methods/M-0040-volume-and-range-burst-4-hour.md) (Volume-and-range burst, 4-hour)
- P-veto → [M-0042](methods/M-0042-pulse-as-a-skip-filter-on-s1.md) (Pulse as a skip filter on S1)
- Paper fleet (12 hourly books) → [M-0106](methods/M-0106-paper-fleet.md)
- paper-fleet → [M-0106](methods/M-0106-paper-fleet.md) (Paper fleet (12 hourly books))
- PATTERNPLUS → [M-0105](methods/M-0105-common-veto-filter-clauses.md) (Common veto-filter clauses)
- Phi / Fibonacci levels (Dec 3 pre-registered test) → [M-0030](methods/M-0030-phi-fibonacci-levels.md)
- Phi flag plus 0.618 / 1.618 price levels → [M-0024](methods/M-0024-phi-flag-plus-0-618-1-618-price-levels.md)
- Phi spacing between swings → [M-0023](methods/M-0023-phi-spacing-between-swings.md)
- phi-coherence-fft → [M-0034](methods/M-0034-winter-fft-phi-coherence.md) (Winter FFT phi-coherence)
- PHI-CONF-4h → [M-0024](methods/M-0024-phi-flag-plus-0-618-1-618-price-levels.md) (Phi flag plus 0.618 / 1.618 price levels)
- PHI-CONFLUENCE → [M-0024](methods/M-0024-phi-flag-plus-0-618-1-618-price-levels.md) (Phi flag plus 0.618 / 1.618 price levels)
- phi-crypto-test → [M-0030](methods/M-0030-phi-fibonacci-levels.md) (Phi / Fibonacci levels (Dec 3 pre-registered test))
- phi-damped compression → [M-0029](methods/M-0029-shrinking-swing-compression.md) (Shrinking-swing compression)
- phi-d-winter-golden-ratio-markets → [M-0031](methods/M-0031-d-winter-phi-market-claims.md) (D. Winter phi-market claims (Dec 3 review))
- phi-elliott-wave → [M-0033](methods/M-0033-elliott-wave.md) (Elliott Wave)
- phi-fibonacci-time-cycles → [M-0032](methods/M-0032-fibonacci-time-cycles.md) (Fibonacci time cycles)
- PHI-NEST → [M-0025](methods/M-0025-nested-phi-cycles-on-several-timeframes.md) (Nested phi cycles on several timeframes)
- PHI-NEST-4h → [M-0025](methods/M-0025-nested-phi-cycles-on-several-timeframes.md) (Nested phi cycles on several timeframes)
- PHI-NEST-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- phi-round-numbers-self-fulfilling → [M-0039](methods/M-0039-round-number-levels.md) (Round-number levels)
- PHI-SWING → [M-0023](methods/M-0023-phi-spacing-between-swings.md) (Phi spacing between swings)
- PHI-SWING-4h-S → [M-0023](methods/M-0023-phi-spacing-between-swings.md) (Phi spacing between swings)
- PHI-SWING-4h-ST → [M-0023](methods/M-0023-phi-spacing-between-swings.md) (Phi spacing between swings)
- PHI-SWING-4h-T → [M-0023](methods/M-0023-phi-spacing-between-swings.md) (Phi spacing between swings)
- PHI-TIME → [M-0022](methods/M-0022-turns-at-phi-spaced-times.md) (Turns at phi-spaced times)
- PHI-TIME-1d → [M-0022](methods/M-0022-turns-at-phi-spaced-times.md) (Turns at phi-spaced times)
- PHI-TIME-4h → [M-0022](methods/M-0022-turns-at-phi-spaced-times.md) (Turns at phi-spaced times)
- point and figure → [M-0138](methods/M-0138-point-and-figure-signals.md) (Point-and-figure signals)
- Point-and-figure signals → [M-0138](methods/M-0138-point-and-figure-signals.md)
- Polymarket / Kalshi crypto bets → [M-0081](methods/M-0081-prediction-markets.md) (Prediction markets (crypto forward))
- polymarket lead-lag → [M-0116](methods/M-0116-polymarket-odds-lead-lag.md) (Polymarket odds lead-lag)
- Polymarket odds lead-lag → [M-0116](methods/M-0116-polymarket-odds-lead-lag.md)
- Popular timing, every other Friday 1 AM MST → [M-0004](methods/M-0004-popular-timing-every-other-friday-1-am-mt.md)
- Popular timing, every other Friday 8:00 UTC → [M-0005](methods/M-0005-popular-timing-every-other-friday-8-00-utc.md)
- Prediction markets (crypto forward) → [M-0081](methods/M-0081-prediction-markets.md)
- prediction-markets-crypto-forward → [M-0081](methods/M-0081-prediction-markets.md) (Prediction markets (crypto forward))
- PREREG-CB23-WIDENING → [M-0152](methods/M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md) (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- PREREG-TV → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- price channel → [M-0131](methods/M-0131-trend-channels.md) (Trend channels)
- PTF-S1 → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- PTF-S3A → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- Pulse as a skip filter on S1 → [M-0042](methods/M-0042-pulse-as-a-skip-filter-on-s1.md)
- Pulse Desk demo → [M-0053](methods/M-0053-8no0x8-pulse-desk-demo.md) (8no0x8 Pulse Desk demo)
- pulse sample run → [M-0118](methods/M-0118-backup-pulse-sample-run.md) (Backup pulse sample run (what a pulse looks like on public trades))
- Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md)
- pulse unique-wallets concentration → [M-0052](methods/M-0052-wallet-concentration.md) (Wallet concentration)
- Pulse veto baseline (Dec 3 folder) → [M-0056](methods/M-0056-pulse-veto-baseline.md)
- PULSE-DIVERGE → [M-0045](methods/M-0045-volume-divergence.md) (Volume divergence)
- pulse-hawkes-intensity → [M-0050](methods/M-0050-hawkes-intensity-bursts.md) (Hawkes intensity / bursts)
- pulse-inter-trade-gaps → [M-0047](methods/M-0047-gap-regularity.md) (Gap regularity (clockwork flag))
- pulse-jittered-bot-sim → [M-0055](methods/M-0055-jittered-bot-simulation.md) (Jittered bot simulation)
- pulse-lengthening-gaps-fading → [M-0049](methods/M-0049-lengthening-gaps-fading.md) (Lengthening gaps = fading)
- pulse-majors-clockwork-hawkes → [M-0050](methods/M-0050-hawkes-intensity-bursts.md) (Hawkes intensity / bursts)
- PULSE-QUIETLOUD → [M-0044](methods/M-0044-quiet-then-loud.md) (Quiet then loud)
- PULSE-TAKER → [M-0046](methods/M-0046-coinbase-taker-buy-sell-imbalance.md) (Coinbase taker buy/sell imbalance)
- pulse-taker-flow → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- pulse-unique-wallets → [M-0051](methods/M-0051-unique-wallet-growth.md) (Unique-wallet growth)
- pulse-veto-baseline → [M-0056](methods/M-0056-pulse-veto-baseline.md) (Pulse veto baseline (Dec 3 folder))
- PULSE-VOLSPIKE → [M-0043](methods/M-0043-volume-spike-while-price-holds.md) (Volume spike while price holds)
- pulse_fade → [M-0049](methods/M-0049-lengthening-gaps-fading.md) (Lengthening gaps = fading)
- pulse_veto paper book → [M-0047](methods/M-0047-gap-regularity.md) (Gap regularity (clockwork flag))
- pump-group avoid list → [M-0071](methods/M-0071-pump-group-copying.md) (Pump-group copying)
- Pump-group copying → [M-0071](methods/M-0071-pump-group-copying.md)
- pump-pattern-veto-coinbase → [M-0071](methods/M-0071-pump-group-copying.md) (Pump-group copying)
- QL-1d → [M-0044](methods/M-0044-quiet-then-loud.md) (Quiet then loud)
- QL-4h → [M-0044](methods/M-0044-quiet-then-loud.md) (Quiet then loud)
- Quiet then loud → [M-0044](methods/M-0044-quiet-then-loud.md)
- Quiet-vol 4h breakout → [M-0092](methods/M-0092-quiet-vol-4h-breakout.md)
- quiet-vol-breakout → [M-0092](methods/M-0092-quiet-vol-4h-breakout.md) (Quiet-vol 4h breakout)
- r1 Kalman → [M-0075](methods/M-0075-low-fee-1-minute-scalping.md) (Low-fee 1-minute scalping)
- ragged gaps → [M-0048](methods/M-0048-ragged-gaps-as-human.md) (Ragged gaps as 'human')
- Ragged gaps as 'human' → [M-0048](methods/M-0048-ragged-gaps-as-human.md)
- Random-day plan → [M-0007](methods/M-0007-random-day-plan.md)
- regime breakdown → [M-0121](methods/M-0121-results-by-market-condition.md) (Results by market condition (rising / sideways / falling and calendar eras))
- Results by market condition (rising / sideways / falling and calendar eras) → [M-0121](methods/M-0121-results-by-market-condition.md)
- reversal day → [M-0136](methods/M-0136-reversal-days-and-selling-climaxes.md) (Reversal days and selling climaxes)
- Reversal days and selling climaxes → [M-0136](methods/M-0136-reversal-days-and-selling-climaxes.md)
- RF-HOLD → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- ribbon_H90 → [M-0101](methods/M-0101-hash-ribbons.md) (Hash ribbons (miner stress))
- risk-reversal → [M-0113](methods/M-0113-btc-options-risk-reversal.md) (BTC options risk-reversal)
- role reversal → [M-0127](methods/M-0127-support-and-resistance-with-role-reversal.md) (Support and resistance with role reversal)
- Round 2 Winter phi → [M-0019](methods/M-0019-winter-phi-on-4-hour-bars.md) (Winter phi on 4-hour bars)
- round-2 B1 (whales) → [M-0057](methods/M-0057-kraken-taker-imbalance-on-btc-eth-sol.md) (Kraken taker imbalance on BTC/ETH/SOL)
- round-2 B3 → [M-0058](methods/M-0058-smart-wallet-filter.md) (Smart-wallet filter)
- Round-number levels → [M-0039](methods/M-0039-round-number-levels.md)
- round-number-levels → [M-0039](methods/M-0039-round-number-levels.md) (Round-number levels)
- round_number_osler → [M-0039](methods/M-0039-round-number-levels.md) (Round-number levels)
- rug-deployer-graveyard → [M-0066](methods/M-0066-rug-dev-graveyard.md) (Rug-dev graveyard)
- Rug-dev graveyard → [M-0066](methods/M-0066-rug-dev-graveyard.md)
- rug-dev veto → [M-0066](methods/M-0066-rug-dev-graveyard.md) (Rug-dev graveyard)
- rush-order burst → [M-0054](methods/M-0054-rush-order-burst-veto.md) (Rush-order burst veto)
- Rush-order burst veto → [M-0054](methods/M-0054-rush-order-burst-veto.md)
- rush-order z → [M-0119](methods/M-0119-backup-pulse-scaled-test.md) (Backup pulse scaled test (rush-order veto, forced-flow pause))
- S/R role reversal → [M-0127](methods/M-0127-support-and-resistance-with-role-reversal.md) (Support and resistance with role reversal)
- S1 → [M-0011](methods/M-0011-trend-and-momentum-long-and-short.md) (Trend-and-momentum, long and short)
- S1 short-only → [M-0013](methods/M-0013-s1-short-only.md)
- S1+RF → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- S1, fee cap → [M-0016](methods/M-0016-s1-fee-cap.md)
- S1, skip small targets → [M-0014](methods/M-0014-s1-skip-small-targets.md)
- S1, wider target, longer hold → [M-0015](methods/M-0015-s1-wider-target-longer-hold.md)
- S1-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- S2 → [M-0012](methods/M-0012-cross-section-momentum-weekly.md) (Cross-section momentum, weekly)
- S2+RF → [M-0082](methods/M-0082-four-mood-regime-switching.md) (Four-mood regime switching)
- S2, ranked every other Sunday → [M-0017](methods/M-0017-s2-ranked-every-other-sunday.md)
- S2-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- SA-F-* → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- SA-FM-FULL → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- SA-P-* → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- SA-S1 → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- SA-V1–V6 → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- SA-W-* → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- same-size rhythm → [M-0118](methods/M-0118-backup-pulse-sample-run.md) (Backup pulse sample run (what a pulse looks like on public trades))
- selling climax → [M-0136](methods/M-0136-reversal-days-and-selling-climaxes.md) (Reversal days and selling climaxes)
- semi-log trendline → [M-0141](methods/M-0141-logarithmic-scale-trendlines.md) (Logarithmic-scale trendlines)
- short 9-19 day cycle windows → [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md) (FractalWave-length cycle windows)
- SHORT-ALLOWED → [M-0078](methods/M-0078-shorts-allowed.md) (Shorts allowed (existing rules with shorts))
- Short-only plus skip small targets → [M-0018](methods/M-0018-short-only-plus-skip-small-targets.md)
- short-term-holder cost basis → [M-0114](methods/M-0114-sth-cost-basis.md) (STH cost-basis (Glassnode))
- Shorts allowed (existing rules with shorts) → [M-0078](methods/M-0078-shorts-allowed.md)
- Shrinking-swing compression → [M-0029](methods/M-0029-shrinking-swing-compression.md)
- smart-money copy-following → [M-0065](methods/M-0065-smart-money-copying.md) (Smart-money copying)
- Smart-money copying → [M-0065](methods/M-0065-smart-money-copying.md)
- smart-money copying (filter) → [M-0058](methods/M-0058-smart-wallet-filter.md) (Smart-wallet filter)
- Smart-wallet filter → [M-0058](methods/M-0058-smart-wallet-filter.md)
- smart_money_shadow → [M-0065](methods/M-0065-smart-money-copying.md) (Smart-money copying)
- SOL DEX volume → [M-0102](methods/M-0102-sol-dex-volume.md)
- SOL_H7 → [M-0096](methods/M-0096-fear-greed-extreme-fear.md) (Fear & Greed extreme fear)
- SOL_liq_proxy_24h → [M-0100](methods/M-0100-liquidation-proxy.md) (Liquidation proxy (SOL))
- solana_dexvol_7d → [M-0102](methods/M-0102-sol-dex-volume.md) (SOL DEX volume)
- Speed resistance lines → [M-0134](methods/M-0134-speed-resistance-lines.md)
- speedlines → [M-0134](methods/M-0134-speed-resistance-lines.md) (Speed resistance lines)
- sqrt(phi) steps → [M-0110](methods/M-0110-square-root-of-phi-time-steps.md) (Square-root-of-phi time steps)
- Square-root-of-phi time steps → [M-0110](methods/M-0110-square-root-of-phi-time-steps.md)
- Stablecoin supply growth → [M-0093](methods/M-0093-stablecoin-supply-growth.md)
- stablecoin-supply-btc-filter → [M-0104](methods/M-0104-btc-stablecoin-supply-filter.md) (BTC stablecoin-supply filter)
- STH cost-basis (Glassnode) → [M-0114](methods/M-0114-sth-cost-basis.md)
- subscription break-even → [M-0122](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md) (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- Support and resistance with role reversal → [M-0127](methods/M-0127-support-and-resistance-with-role-reversal.md)
- T-variants → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- taker-flow veto baseline → [M-0146](methods/M-0146-pulse-taker-flow-veto-and-fading-set-v2.md) (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- TFI sample → [M-0118](methods/M-0118-backup-pulse-sample-run.md) (Backup pulse sample run (what a pulse looks like on public trades))
- TFV-F1 → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- TFV-F2 → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- third-touch trendline → [M-0128](methods/M-0128-trendline-bounce-and-break.md) (Trendline bounce and break)
- three-wallet rule → [M-0069](methods/M-0069-3-wallet-rule.md) (3-wallet rule)
- throwaway chain at launch → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- Throwaway funding-chain veto v2 (MELT dev wallets) → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md)
- throwaway-funding-chain-veto → [M-0063](methods/M-0063-funding-source-tracing.md) (Funding-source tracing)
- throwaway-funding-veto → [M-0147](methods/M-0147-throwaway-funding-chain-veto-v2.md) (Throwaway funding-chain veto v2 (MELT dev wallets))
- time-of-day → [M-0084](methods/M-0084-hour-of-day-directional-entry.md) (Hour-of-day directional entry)
- Time-series momentum with volatility targeting (TSMOM) → [M-0145](methods/M-0145-time-series-momentum-with-volatility-targeting.md)
- timing variants → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md) (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed) → [M-0151](methods/M-0151-timing-variants-of-finished-buy-sell-strategies.md)
- timing-etf-flow-timing → [M-0087](methods/M-0087-etf-flow-timing.md) (ETF flow timing)
- timing-time-of-day-sessions (descriptive) → [M-0083](methods/M-0083-hour-of-day-sessions.md) (Hour-of-day / sessions)
- timing_hour21 → [M-0084](methods/M-0084-hour-of-day-directional-entry.md) (Hour-of-day directional entry)
- timing_macro_weekend → [M-0088](methods/M-0088-fomc-cpi-nfp-no-entry-window.md) (FOMC / CPI / NFP no-entry window)
- TK-1d → [M-0046](methods/M-0046-coinbase-taker-buy-sell-imbalance.md) (Coinbase taker buy/sell imbalance)
- TK-4h → [M-0046](methods/M-0046-coinbase-taker-buy-sell-imbalance.md) (Coinbase taker buy/sell imbalance)
- TKS1000 → [M-0046](methods/M-0046-coinbase-taker-buy-sell-imbalance.md) (Coinbase taker buy/sell imbalance)
- Token unlocks → [M-0091](methods/M-0091-token-unlocks.md)
- token-unlock-filter → [M-0091](methods/M-0091-token-unlocks.md) (Token unlocks)
- top-coins-only → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md) (Cross-coin harmonic ranking)
- Trend channels → [M-0131](methods/M-0131-trend-channels.md)
- Trend momentum (lookback family) → [M-0011](methods/M-0011-trend-and-momentum-long-and-short.md) (Trend-and-momentum, long and short)
- Trend-and-momentum, long and short → [M-0011](methods/M-0011-trend-and-momentum-long-and-short.md)
- trend-following with vol targeting → [M-0145](methods/M-0145-time-series-momentum-with-volatility-targeting.md) (Time-series momentum with volatility targeting (TSMOM))
- trend-gated 0.382 retracement → [M-0149](methods/M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md) (FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock))
- trendline bounce → [M-0128](methods/M-0128-trendline-bounce-and-break.md) (Trendline bounce and break)
- Trendline bounce and break → [M-0128](methods/M-0128-trendline-bounce-and-break.md)
- trendline break → [M-0128](methods/M-0128-trendline-bounce-and-break.md) (Trendline bounce and break)
- trendline slope → [M-0130](methods/M-0130-trendline-slope-and-45-degree-lines.md) (Trendline slope and 45-degree lines)
- Trendline slope and 45-degree lines → [M-0130](methods/M-0130-trendline-slope-and-45-degree-lines.md)
- TSMOM → [M-0145](methods/M-0145-time-series-momentum-with-volatility-targeting.md) (Time-series momentum with volatility targeting (TSMOM))
- Turns at phi-spaced times → [M-0022](methods/M-0022-turns-at-phi-spaced-times.md)
- Two buys every two weeks (Sun 5 PM + Fri 1 AM MST) → [M-0006](methods/M-0006-two-buys-every-two-weeks.md)
- two-thirds retracement → [M-0132](methods/M-0132-classic-percentage-retracements.md) (Classic percentage retracements (1/3, 1/2, 2/3))
- U/T arms → [M-0097](methods/M-0097-15-minute-reversal-after-taker-flow.md) (15-minute reversal after taker flow)
- U_SOL → [M-0097](methods/M-0097-15-minute-reversal-after-taker-flow.md) (15-minute reversal after taker flow)
- Unique-wallet growth → [M-0051](methods/M-0051-unique-wallet-growth.md)
- Upbit / Bithumb listings → [M-0090](methods/M-0090-upbit-bithumb-listings.md)
- US-exchange listing announcements → [M-0112](methods/M-0112-us-exchange-listing-announcements.md)
- USDC_BTC → [M-0093](methods/M-0093-stablecoin-supply-growth.md) (Stablecoin supply growth)
- V1 → [M-0013](methods/M-0013-s1-short-only.md) (S1 short-only)
- V2 → [M-0014](methods/M-0014-s1-skip-small-targets.md) (S1, skip small targets)
- V3 → [M-0015](methods/M-0015-s1-wider-target-longer-hold.md) (S1, wider target, longer hold)
- V3-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- V4 → [M-0016](methods/M-0016-s1-fee-cap.md) (S1, fee cap)
- V5 → [M-0017](methods/M-0017-s2-ranked-every-other-sunday.md) (S2, ranked every other Sunday)
- V6 → [M-0018](methods/M-0018-short-only-plus-skip-small-targets.md) (Short-only plus skip small targets)
- venue catalog → [M-0077](methods/M-0077-exchange-and-swap-head-to-head.md) (Exchange and swap head-to-head)
- Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive → [M-0122](methods/M-0122-venue-cost-ranking-fees-spreads-and-subscription.md)
- Volume and open-interest confirmation → [M-0140](methods/M-0140-volume-and-open-interest-confirmation.md)
- volume confirmation → [M-0140](methods/M-0140-volume-and-open-interest-confirmation.md) (Volume and open-interest confirmation)
- Volume divergence → [M-0045](methods/M-0045-volume-divergence.md)
- Volume spike while price holds → [M-0043](methods/M-0043-volume-spike-while-price-holds.md)
- Volume-and-range burst, 4-hour → [M-0040](methods/M-0040-volume-and-range-burst-4-hour.md)
- Volume-and-range burst, daily → [M-0041](methods/M-0041-volume-and-range-burst-daily.md)
- VS-1d → [M-0043](methods/M-0043-volume-spike-while-price-holds.md) (Volume spike while price holds)
- VS-4h → [M-0043](methods/M-0043-volume-spike-while-price-holds.md) (Volume spike while price holds)
- W-1d → [M-0020](methods/M-0020-winter-phi-on-daily-bars.md) (Winter phi on daily bars)
- W-1w → [M-0021](methods/M-0021-winter-phi-on-weekly-bars.md) (Winter phi on weekly bars)
- W-4h → [M-0019](methods/M-0019-winter-phi-on-4-hour-bars.md) (Winter phi on 4-hour bars)
- W-Fri → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Mon → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Sat → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Sun → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Thu → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Tue → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Wed → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- W2-A-DCA-PHASE → [M-0009](methods/M-0009-cycle-phase-dca-filter.md) (Cycle-phase DCA filter)
- W2-B-FIBGAP-13 → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- W2-B-FIBGAP-21 → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- W2-B-FIBGAP-34 → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- W2-B-FIBGAP-55 → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- W2-C-FW-PHI → [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md) (FractalWave-length cycle windows)
- W2-C-FW-STRONG → [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md) (FractalWave-length cycle windows)
- W2-D-RANK-TOP3 → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md) (Cross-coin harmonic ranking)
- W2-D-RANK-TOP5 → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md) (Cross-coin harmonic ranking)
- W2-E-COMP-4h → [M-0029](methods/M-0029-shrinking-swing-compression.md) (Shrinking-swing compression)
- Wallet concentration → [M-0052](methods/M-0052-wallet-concentration.md)
- Wallet lineage → [M-0060](methods/M-0060-wallet-lineage.md)
- Wallet tools comparison → [M-0073](methods/M-0073-wallet-tools-comparison.md)
- wallets with a long record of buying near lows → [M-0060](methods/M-0060-wallet-lineage.md) (Wallet lineage)
- WC-1d-200-AMP-HALF → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PHI-FULL → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PHI-HALF → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PV-HALF → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-STRONG-HALF → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-1d-MULTI-HALF → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- WC-PHI-FULL-SP → [M-0124](methods/M-0124-gross-positive-six-vs-recurring-controls.md) (Gross-positive six vs recurring controls (GROSS-SIX))
- weekend gap → [M-0085](methods/M-0085-cme-weekend-gap.md) (CME weekend gap)
- weekly filter → [M-0139](methods/M-0139-multi-timeframe-and-degrees-of-trend.md) (Multi-timeframe and degrees of trend)
- Weekly recurring buy by weekday (WEEKLY-DOW) → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md)
- WEEKLY-DOW → [M-0123](methods/M-0123-weekly-recurring-buy-by-weekday.md) (Weekly recurring buy by weekday (WEEKLY-DOW))
- Whale Alert → [M-0062](methods/M-0062-whale-alert-posts-on-x.md) (Whale Alert posts on X)
- Whale Alert posts on X → [M-0062](methods/M-0062-whale-alert-posts-on-x.md)
- whale-funding-source-tracing → [M-0063](methods/M-0063-funding-source-tracing.md) (Funding-source tracing)
- whale-mixer-bridge-hops → [M-0064](methods/M-0064-mixer-bridge-hops.md) (Mixer / bridge hops)
- whale-tools-comparison → [M-0073](methods/M-0073-wallet-tools-comparison.md) (Wallet tools comparison)
- what works in a rising or sideways market → [M-0121](methods/M-0121-results-by-market-condition.md) (Results by market condition (rising / sideways / falling and calendar eras))
- Winter cepstrum → [M-0109](methods/M-0109-cepstrum-style-coherence-score.md) (Cepstrum-style coherence score)
- Winter cycle rules (FFT cycle forecast family) → [M-0026](methods/M-0026-winter-cycle-rules.md)
- Winter FFT phi-coherence → [M-0034](methods/M-0034-winter-fft-phi-coherence.md)
- Winter harmonic pilot → [M-0034](methods/M-0034-winter-fft-phi-coherence.md) (Winter FFT phi-coherence)
- Winter harmonic pilot v1-v3 → [M-0120](methods/M-0120-backup-phi-winter-harmonic-pilot.md) (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- Winter phi on 4-hour bars → [M-0019](methods/M-0019-winter-phi-on-4-hour-bars.md)
- Winter phi on daily bars → [M-0020](methods/M-0020-winter-phi-on-daily-bars.md)
- Winter phi on weekly bars → [M-0021](methods/M-0021-winter-phi-on-weekly-bars.md)
- Winter v3 → [M-0031](methods/M-0031-d-winter-phi-market-claims.md) (D. Winter phi-market claims (Dec 3 review))
- WINTER-2 A → [M-0009](methods/M-0009-cycle-phase-dca-filter.md) (Cycle-phase DCA filter)
- WINTER-2 B → [M-0010](methods/M-0010-fibonacci-gap-dca.md) (Fibonacci-gap DCA)
- WINTER-2 C → [M-0027](methods/M-0027-fractalwave-length-cycle-windows.md) (FractalWave-length cycle windows)
- WINTER-2 D → [M-0028](methods/M-0028-cross-coin-harmonic-ranking.md) (Cross-coin harmonic ranking)
- WINTER-2 E → [M-0029](methods/M-0029-shrinking-swing-compression.md) (Shrinking-swing compression)
- WINTER-2 section 3f → [M-0108](methods/M-0108-anchored-fibonacci-day-counts.md) (Anchored Fibonacci day counts (descriptive only))
- WINTER-CYCLE → [M-0026](methods/M-0026-winter-cycle-rules.md) (Winter cycle rules (FFT cycle forecast family))
- X 'Grok + smart wallets' posts → [M-0072](methods/M-0072-x-grok-smart-wallets-posts.md)

