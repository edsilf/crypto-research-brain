# Methods catalog (index)

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


One line per research method, with a link to its own file under `methods/`. Each method file holds the plain-words result, the numbers pulled from the result files, and a dated Research trail of every related file. Rebuilt 2027-01-01 08:41 MST by `ops/methods_build.py`.

## How to look a method up

- By ID, name or alias: `python3 <brain-root>/ops/methods_lookup.py <words>` (prints the entry and its method file path; add `--status running`, `--id M-0043`, `--csv`).
- By file: `methods/<ID>-<slug>.md`. Spreadsheet: `methods-catalog.csv` (one row per method, with the file list).
- Completeness check (run any time; prints nothing when clean, appends gaps to ALERTS.md): `python3 <brain-root>/ops/catalog_check.py`.
- Adding a method: add its record to `ops/methods_entries.json` (and a line in `ops/methods_config.py`), then `python3 ops/methods_build.py`. Status words: tested, running, queued, forward paper, descriptive only. A set stays `running` until its results.md exists.

## Counts: 314 methods

- descriptive only: 88; descriptive only (on hold): 5; dropped: 47; forward paper: 12; queued: 91; tested: 70; tested (taker data NOT MEASURED): 1

## Recurring buys and buy-and-hold

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0001 | Monthly on the 1st | tested | This has made money over the ten-year window because the market rose, and it did not pass the holdout gate. | `M-0001-monthly-on-the-1st.md` |
| M-0002 | 1st and 15th | tested | This has almost matched M1 so far. | `M-0002-1st-and-15th.md` |
| M-0003 | Lump-sum buy-and-hold | tested | This has produced the largest long-run dollars if the buy was Jan 1, 2017, and the picture flips on the five-year window that starts near the late-2021 top. | `M-0003-lump-sum-buy-and-hold.md` |
| M-0004 | Popular timing, every other Friday 1 AM MT | tested | This has landed in the same tight band as M1 so far, with no meaningful edge over M1 or over random days (Holm p = 1.0 on the holdout). | `M-0004-popular-timing-every-other-friday-1-am-mt.md` |
| M-0005 | Popular timing, every other Friday 8:00 UTC | tested | This has almost matched B1. | `M-0005-popular-timing-every-other-friday-8-00-utc.md` |
| M-0006 | Two buys every two weeks (Sun 5 PM + Fri 1 AM MT) | tested | This has also landed near M1. | `M-0006-two-buys-every-two-weeks.md` |
| M-0007 | Random-day plan | tested | This has landed in the same band as M1, B1, and B2. | `M-0007-random-day-plan.md` |
| M-0008 | DCA day-and-hour grid | tested | The training-stretch picks did not beat the controls after the official correction, and none passed the holdout. | `M-0008-dca-day-and-hour-grid.md` |
| M-0009 | Cycle-phase DCA filter | tested | This hasn't worked. | `M-0009-cycle-phase-dca-filter.md` |
| M-0010 | Fibonacci-gap DCA | tested | This hasn't worked. | `M-0010-fibonacci-gap-dca.md` |
| M-0123 | Weekly recurring buy by weekday (WEEKLY-DOW) | tested | ACCUMULATION SCREEN, info-only, CONTAMINATED. | `M-0123-weekly-recurring-buy-by-weekday.md` |
| M-0165 | BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror | descriptive only | v2 run recorded in PREREG-LOG row 557 (RESULTS-HASHES-v2.sha256 d719bfe69968f6c59bc6bc2c811db51e52287221a2ed5033218ae9b49fdf9c62); results.json sha256 5a9cd92afbf1ba9cf1… | `M-0165-btc-steady-buying-after-a-50-60-and-70-percent-d.md` |
| M-0166 | BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys | descriptive only | [RISK-RULE-NON-COMPLIANT; DESCRIPTIVE; INSUFFICIENT SAMPLE; what-if values are hindsight; no t-stat, Holm, PBO or edge claim] Stage 1 (Kraken series, unshifted start, te… | `M-0166-btc-split-timing-ladder-the-same-1-000-usd-in-1.md` |
| M-0191 | Price-only cycle plan: weekly buys below the 200-week average, exit below the 50-week average once armed (CVDD-lite) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0191-price-only-cycle-plan-weekly-buys-below-the-200.md` |
| M-0193 | Value averaging (buy more when behind a target path), buys only | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0193-value-averaging-buys-only.md` |
| M-0194 | Volatility-adjusted DCA (buy size times 0.5 to 2.0 by volatility) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0194-volatility-adjusted-dca.md` |
| M-0197 | Buy tranches when price is 20% or 30% below its all-time high (BTC, ETH, SOL) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 583; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0197-buy-tranches-when-price-is-20-or-30-below-its-al.md` |
| M-0201 | Combo K4: cycle-phase weekly DCA plus dip boost (BTC) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 585; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0201-combo-k4-cycle-phase-weekly-dca-plus-dip-boost.md` |
| M-0211 | Buy-and-hold plus staking yield for ETH and SOL (descriptive add-on to M-0003 / M-0001) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: not a timing rule (staking yield added to the M-0003 / M-0001 hol… | `M-0211-buy-and-hold-plus-staking-yield-for-eth-and-sol.md` |

## Active trading rules

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0011 | Trend-and-momentum, long and short | tested | This hasn't worked so far after fees. | `M-0011-trend-and-momentum-long-and-short.md` |
| M-0012 | Cross-section momentum, weekly | tested | This hasn't worked so far after fees, though it lost less than S1 because it trades less often. | `M-0012-cross-section-momentum-weekly.md` |
| M-0013 | S1 short-only | tested | This hasn't worked so far after costs. | `M-0013-s1-short-only.md` |
| M-0014 | S1, skip small targets | tested | This hasn't worked so far. | `M-0014-s1-skip-small-targets.md` |
| M-0015 | S1, wider target, longer hold | tested | This hasn't worked so far after fees. | `M-0015-s1-wider-target-longer-hold.md` |
| M-0016 | S1, fee cap | tested | This hasn't worked so far. | `M-0016-s1-fee-cap.md` |
| M-0017 | S2, ranked every other Sunday | tested | This was the least-bad active rule in the finished ten-year book, and it still failed the official gates (Holm p = 1.0). | `M-0017-s2-ranked-every-other-sunday.md` |
| M-0018 | Short-only plus skip small targets | tested | This hasn't worked so far. | `M-0018-short-only-plus-skip-small-targets.md` |
| M-0124 | Gross-positive six vs recurring controls (GROSS-SIX) | descriptive only | DESCRIPTIVE COMPARISON (no gate, no verdict). | `M-0124-gross-positive-six-vs-recurring-controls.md` |
| M-0143 | EMA fast/slow cross, daily (incl. EMA 20/50) | dropped | Not run. | `M-0143-ema-fast-slow-cross-daily.md` |
| M-0144 | Donchian breakout, daily | dropped | Not run. | `M-0144-donchian-breakout-daily.md` |
| M-0145 | Time-series momentum with volatility targeting (TSMOM) | dropped | Not run. | `M-0145-time-series-momentum-with-volatility-targeting.md` |
| M-0162 | V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg) | descriptive only (on hold) | Not run. | `M-0162-v5-timing-and-stacked-filter-variants-long-and-s.md` |
| M-0167 | V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg) | descriptive only (on hold) | Not run. | `M-0167-v5-higher-frequency-rebalance-variants-long-and.md` |
| M-0170 | Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg) | descriptive only (on hold) | Not run. | `M-0170-three-intraday-and-4h-regime-cells-that-were-pos.md` |
| M-0171 | Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg) | descriptive only | Not run. | `M-0171-multi-horizon-agreement-count-slow-as-published.md` |
| M-0172 | 28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN (no stop), BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once under COD… | `M-0172-28-day-look-back-5-day-hold-trend-rule-slow-as-p.md` |
| M-0174 | Close above 200-day average, long/flat (BTC, ETH, SOL) | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A 2017-01-01 to 2024-01-01, PREREG-LOG rows 645 to 649): gate FAIL on all three ce… | `M-0174-close-above-200-day-average-long-flat.md` |
| M-0175 | Golden cross and death cross, 50-day over 200-day average (BTC, ETH) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0175-golden-cross-and-death-cross-50-day-over-200-day.md` |
| M-0176 | Supertrend (ATR trailing band), daily, long/flat | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0176-supertrend-daily-long-flat.md` |
| M-0177 | Keltner channel breakout (20-bar EMA plus or minus 2 ATR), daily or 4h | queued | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0177-keltner-channel-breakout-daily-or-4h.md` |
| M-0178 | RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 578; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0178-rsi-dip-buy-with-and-without-the-200-day-filter.md` |
| M-0179 | Bollinger band reversion: buy a close below the lower band, exit at the middle band | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0179-bollinger-band-reversion-buy-a-close-below-the-l.md` |
| M-0180 | Bollinger band breakout (trade with the band) with a 2 ATR stop, daily or 4h | queued | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0180-bollinger-band-breakout-with-a-2-atr-stop-daily.md` |
| M-0181 | Flush reversion: buy after a large one-day drop (5 to 12 percent) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0181-flush-reversion-buy-after-a-large-one-day-drop.md` |
| M-0182 | VWAP reversion (1h, session VWAP) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0182-vwap-reversion.md` |
| M-0183 | Stochastic oscillator 20/80, daily | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0183-stochastic-oscillator-20-80-daily.md` |
| M-0195 | ATR stop and trailing exit module (2 ATR initial, trail to a 10 or 20-bar low, Chandelier variant) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0195-atr-stop-and-trailing-exit-module.md` |
| M-0198 | Combo K1: 200-day filter + RSI(2) dip entry + ATR trailing stop (BTC, ETH, SOL) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 584; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0198-combo-k1-200-day-filter-rsi-dip-entry-atr-traili.md` |
| M-0203 | M-0011 variant set: slower bars (4h and 1d) on BTC, ETH and SOL | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A, PREREG-LOG rows 645 to 649, results-blockA.json sha256 b783fd7cc6d6): the six V… | `M-0203-m-0011-variant-set-slower-bars-on-btc-eth-and-so.md` |
| M-0218 | Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10) | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; RetroValix v2 Block A, PREREG-LOG rows 654 to 660, add-only notes rows 688 to 690, results-bloc… | `M-0218-ornstein-uhlenbeck-mean-reversion-on-the-eth-btc.md` |
| M-0256 | LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL) | queued | LR3C-FAMILY-v1 prereg filed Dec 14, 2026 (with LR3C-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, Holm m 10; programme trial floor 9,824, r… | `M-0256-lr-mrb-prior-calendar-month-high-breakout-daily.md` |
| M-0257 | LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL) | queued | LR3C-FAMILY-v1 prereg filed Dec 14, 2026 (PREREG FILED, OVERSEER REVIEW PENDING; Holm m 10; programme trial floor 9,824, raise-only). | `M-0257-lr-sqz-bollinger-bandwidth-squeeze-then-a-close.md` |
| M-0258 | LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build) | queued | LR3T-FAMILY-v1 prereg filed Dec 15, 2026 (with LR3T-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, Holm m 10; programme trial floor 9,856 (9… | `M-0258-lr-ich-ichimoku-cloud-long-only-0-5-risk-daily-a.md` |
| M-0259 | LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build) | queued | LR3T-FAMILY-v1 prereg filed Dec 15, 2026 (with LR3T-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, Holm m 10; programme trial floor 9,856 (9… | `M-0259-lr-dmi-wilder-di-di-cross-with-adx-at-least-25-s.md` |
| M-0260 | LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH) | queued | LR3T-FAMILY-v1 prereg filed Dec 15, 2026 (with LR3T-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, Holm m 10; programme trial floor 9,856 (9… | `M-0260-lr-obv-on-balance-volume-trend-filter-3-x-atr-st.md` |
| M-0261 | BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP) | queued | BPR1-FAMILY-v1 prereg filed Dec 17, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain; 8 scored long cells, Holm m 8). | `M-0261-be-r1-slr-r1-leader-rotation-on-btc-and-eth-only.md` |
| M-0262 | BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design) | queued | BPR1-FAMILY-v1 prereg filed Dec 17, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain). | `M-0262-be-dm-m-slr-monthly-btc-eth-dual-momentum-with-a.md` |
| M-0263 | LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP) | queued | BPR1-FAMILY-v1 prereg filed Dec 17, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain). | `M-0263-lad-r1-slr-r1-m20-risk-sizing-ladder-at-1-and-2.md` |
| M-0264 | LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP) | queued | BPR1-FAMILY-v1 prereg filed Dec 17, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain). | `M-0264-lad-t1-slr-t1-risk-sizing-ladder-at-1-and-2-risk.md` |
| M-0265 | W200-SLR: weekly Sunday-close 200-day SMA long/flat with a 2 x daily ATR(14) stop, 0.5% risk sizing and DS-2 (BTC, ETH, SOL; BACKUP, THREE-CRITERIA design) | queued | BPR2-FAMILY-v1 prereg filed Dec 18, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain). | `M-0265-w200-slr-weekly-sunday-close-200-day-sma-long-fl.md` |
| M-0266 | W200-ROT-SLR: weekly Sunday-close 200-day-gated BTC/ETH/SOL top-1 91-day momentum rotation (2-point band) with a 2 x daily ATR(14) stop, 0.5% risk sizing and DS-2 (BACKUP, THREE-CRITERIA design) | queued | BPR2-FAMILY-v1 prereg filed Dec 18, 2026 (backup; PREREG FILED, keys routed to O3 and Lead Brain). | `M-0266-w200-rot-slr-weekly-sunday-close-200-day-gated-b.md` |
| M-0267 | ENS-R1-GARCH-FILTER (V-078): daily BTC/ETH/SOL top-1 20d momentum rotation with causal GARCH(1,1) 3-tier risk throttle, >100% cash brake, and 2x ATR(14) stop (STANDARD) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0267-ens-r1-garch-filter-daily-btc-eth-sol-top-1-20d.md` |
| M-0268 | SLR-R1-BTC-BREADTH (V-007): daily BTC/ETH/SOL top-1 20d momentum rotation gated by >=2 of 3 coins > SMA50 with 2x ATR(14) stop (STANDARD) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0268-slr-r1-btc-breadth-daily-btc-eth-sol-top-1-20d-m.md` |
| M-0269 | SLR-R1-12H-TWAP3 (V-052): daily BTC/ETH/SOL rotation (4-pt band, 14d min spacing) with 3x 4h post-only maker-TWAP entry and 2x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0269-slr-r1-12h-twap3-daily-btc-eth-sol-rotation-with.md` |
| M-0270 | ENS-CX3-T1-CORE (V-073): netted BTC SLR-T1 core + ETH/SOL CX3 55d Donchian breakout ensemble with 2.0x/2.5x ATR(14) stops (3C-PRIORITY) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0270-ens-cx3-t1-core-netted-btc-slr-t1-core-eth-sol-c.md` |
| M-0271 | CX3-PIT-TOP5-BOOK (V-064): quarterly causal PIT Top-5 pooled CX3 55d Donchian breakout book (max 3 slots) with 2.5x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0271-cx3-pit-top5-book-quarterly-causal-pit-top-5-poo.md` |
| M-0272 | CX3-12H-DC110 (V-055): native 12h BTC/ETH/SOL 110-bar Donchian breakout / 40-bar low exit with 2x ATR(28) stop and 48h cooldown (3C-PRIORITY) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0272-cx3-12h-dc110-native-12h-btc-eth-sol-110-bar-don.md` |
| M-0273 | SLR-T1-PYRAMID-1ADD (V-040): daily BTC/ETH/SOL SMA200 trend with causal next-bar-open single pyramid add at +2.5x ATR and 2x ATR(14) stop (STANDARD) | queued | STAGE2-OPTC-7CAND prereg + Erratum 1 keyed (rows 923, 925, 926, 927). | `M-0273-slr-t1-pyramid-1add-daily-btc-eth-sol-sma200-tre.md` |
| M-0274 | VFLOW-MFI14-R1 (N-063): daily BTC/ETH/SOL top-1 20d momentum rotation above SMA50 with MFI(14) >= 55 thrust gate and 2.0x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0274-vflow-mfi14-r1-daily-btc-eth-sol-top-1-20d-momen.md` |
| M-0275 | XSR-MOM-VOLPEN-R1 (N-081): weekly Sunday-close 5-coin (BTC/ETH/SOL/LTC/LINK) vol-spike-penalized 30d momentum rotation with 5% buffer and 2.0x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0275-xsr-mom-volpen-r1-weekly-sunday-close-5-coin-vol.md` |
| M-0276 | ADAPT-CHAND-ONLY-CX3 (N-077): daily BTC/ETH/SOL pure Chandelier flip (22d Low + 3x ATR22 entry, 22d High - 3x ATR22 exit) above SMA200 with hard stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0276-adapt-chand-only-cx3-daily-btc-eth-sol-pure-chan.md` |
| M-0277 | ADAPT-HMA55-CX3 (N-073): daily BTC/ETH/SOL Hull Moving Average HMA(55) 2-bar slope turn above SMA200 with 2.0x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0277-adapt-hma55-cx3-daily-btc-eth-sol-hull-moving-av.md` |
| M-0278 | VFLOW-VPT-CX6 (N-068): daily BTC/ETH/SOL Volume-Price Trend 30d breakout above causal Weekly BMSB with 2.5x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0278-vflow-vpt-cx6-daily-btc-eth-sol-volume-price-tre.md` |
| M-0279 | ADAPT-T3-34-TR28 (N-074): daily BTC/ETH/SOL Tillson T3(34, v=0.7) smooth trend swing with ROC28 > 0 gate and 2.0x ATR(14) stop (3C-PRIORITY) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0279-adapt-t3-34-tr28-daily-btc-eth-sol-tillson-t3-sm.md` |
| M-0280 | REG-3FACTOR-RORO-COMP (N-049): daily BTC/ETH/SOL 3-factor Risk-On/Risk-Off composite (BTC>SMA150, 27-coin PIT breadth_50>50%, BTC RV20<90th pct) with 2.0x ATR(14) stop (STANDARD) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0280-reg-3factor-roro-comp-daily-btc-eth-sol-3-factor.md` |
| M-0281 | DVRP-SEMI-VOL-GARCH (N-095): daily BTC/ETH/SOL downside-semivolatility (18% target, 30d) weekly-rebalanced sleeve above SMA200 with 15% drift band and 2.0x ATR(14) stop (STANDARD) | queued | STAGE2-100NEW-8CAND prereg v1 filed (row 948, mode 444, sha a45eeecf514d). | `M-0281-dvrp-semi-vol-garch-daily-btc-eth-sol-downside-s.md` |
| M-0282 | E3-RORO-T3-VS-CHAND (P-021): Daily BTC/ETH/SOL regime router: 2-bar-confirmed 3-factor RoRo score gives 100% of the book to the N-074 (T3) sleeve at score 3, to the N-077 (Chandelier) sleeve at score 2, else cash (3C-PRIORITY) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0282-e3-roro-t3-vs-chand-daily-btc-eth-sol-regime-rou.md` |
| M-0283 | E5-DD6-10-TWAP-BREADTH (P-049): 1/3-1/3-1/3 rotation book of sleeves V-052, V-007, N-081 over BTC/ETH/SOL/LTC/LINK (maker_mode side-cost adjustment as screened, no 4h tranche timing) wrapped in a book-level drawdown throttle: -6% halves risk, -10% pauses until shadow equity > its SMA20, then HWM reset (STANDARD) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0283-e5-dd6-10-twap-breadth-1-3-1-3-1-3-rotation-book.md` |
| M-0284 | DBRB-EDGE-REBAL-4SLV (P-086): 4-sleeve 25% book of N-063, N-073, V-007, V-064 (BTC/ETH/SOL + PIT Top-5) (3C-PRIORITY) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0284-dbrb-edge-rebal-4slv-4-sleeve-25-book-of-n-063-n.md` |
| M-0285 | E2-VOTE3OF5-CROSS-BATCH (P-015): Cross-batch 3-of-5 consensus vote book (3C-PRIORITY) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0285-e2-vote3of5-cross-batch-cross-batch-3-of-5-conse.md` |
| M-0286 | E1-EW4-QUAD-ORTHO (P-007): 25% equal-weight blend of sleeves N-063, N-077, N-081, V-078 over BTC/ETH/SOL/LTC/LINK with coin-level netting of opposing sleeve targets before fees (3C-PRIORITY) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0286-e1-ew4-quad-ortho-25-equal-weight-blend-of-sleev.md` |
| M-0287 | E1-EW2-MFI-CHAND (P-001): 50/50 equal-weight blend of sleeves N-063 and N-077 over BTC/ETH/SOL with coin-level netting (3C-PRIORITY) | queued | STAGE2-BATCH3-6CAND prereg v1 filed (row 981, mode 444, sha 7fb2dcb755f2). | `M-0287-e1-ew2-mfi-chand-50-50-equal-weight-blend-of-sle.md` |
| M-0288 | X3-AROON25-UP-MFI-R1 (Q-027): N-063 MFI14-R1 rotation over BTC/ETH/SOL gated by Aroon-Up(25) >= 70 and Aroon-Down(25) <= 30 (3C-PRIORITY) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0288-x3-aroon25-up-mfi-r1-n-063-mfi14-r1-rotation-ove.md` |
| M-0289 | X4-COIN-PEAK-DD-SCALE-R1 (Q-038): SLR-R1-M20 rotation over BTC/ETH/SOL with coin 90d peak-DD risk scaling 0.50%/0.35%/0.25% (3C-PRIORITY) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0289-x4-coin-peak-dd-scale-r1-slr-r1-m20-rotation-ove.md` |
| M-0290 | X3-CHOP14-LOW-R1 (Q-028): SLR-R1-M20 rotation over BTC/ETH/SOL gated by Choppiness Index CHOP(14) <= 50 (3C-PRIORITY) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0290-x3-chop14-low-r1-slr-r1-m20-rotation-over-btc-et.md` |
| M-0291 | X2-ATR-TERCILE-STEP-R1 (Q-018): SLR-R1-M20 rotation over BTC/ETH/SOL with ATR(20)/Close 365d tercile risk step 0.50%/0.40%/0.30% (3C-PRIORITY) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0291-x2-atr-tercile-step-r1-slr-r1-m20-rotation-over.md` |
| M-0292 | X5-PARABOLIC-STEP-TRAIL-R1 (Q-048): SLR-R1-M20 rotation over BTC/ETH/SOL with slow daily Parabolic SAR exit trail (STANDARD) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0292-x5-parabolic-step-trail-r1-slr-r1-m20-rotation-o.md` |
| M-0293 | X2-VOLOFVOL-DAMP-MFI-R1 (Q-017): N-063 MFI14-R1 rotation over BTC/ETH/SOL halving risk when 60d vol-of-RV20 exceeds 365d 80th percentile (3C-PRIORITY) | queued | STAGE2-BATCH4-6CAND prereg v1 filed (row 999, mode 444, sha 9b4fe657ea96). | `M-0293-x2-volofvol-damp-mfi-r1-n-063-mfi14-r1-rotation.md` |
| M-0294 | Y3-YZ20-TGT30-VPT-RR25 (R-026): Yang-Zhang 20d vol-targeted VPT trend over BTC/ETH/SOL with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0294-y3-yz20-tgt30-vpt-rr25-yang-zhang-20d-vol-target.md` |
| M-0295 | Y1-VORTEX-CHOP-VPT-RR25 (R-006): Vortex + Choppiness regime-gated VPT trend over BTC/ETH/SOL with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0295-y1-vortex-chop-vpt-rr25-vortex-choppiness-regime.md` |
| M-0296 | Y8-RS-TOP2-VOLADJ-RR20 (R-071): Volatility-adjusted cross-sectional top-2 relative-strength rotation with hard initial ATR stop and fixed 2.0R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0296-y8-rs-top2-voladj-rr20-volatility-adjusted-cross.md` |
| M-0297 | Y2-W-SUPERTREND-MFI-RR20 (R-018): Weekly SuperTrend + daily MFI swing over BTC/ETH/SOL with hard initial ATR stop and fixed 2.0R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0297-y2-w-supertrend-mfi-rr20-weekly-supertrend-daily.md` |
| M-0298 | Y10-SLV-MTH-BAND-8C-RR25 (R-098): 8-coin inverse-volatility portfolio sleeve with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0298-y10-slv-mth-band-8c-rr25-8-coin-inverse-volatili.md` |
| M-0299 | Y7-SQZ-STD5-30-VPT-RR20 (R-068): 5/30d volatility-compression squeeze breakout with VPT confirmation, hard initial ATR stop, and fixed 2.0R take-profit target (3C-PRIORITY) | queued | STAGE2-BATCH5-RR15-6CAND prereg v1 filed (row 1013, mode 444, sha b6fea855a8dc). | `M-0299-y7-sqz-std5-30-vpt-rr20-5-30d-volatility-compres.md` |
| M-0300 | PV-070: weekly top-2 rotation, BTC/ETH/SOL, 20-day momentum, SMA50 gate, 3 ATR hard stop, 5.25 ATR trail | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0300-pv-070-weekly-top-2-rotation-btc-eth-sol-20-day.md` |
| M-0301 | QI-079: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 5-point band, 2 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0301-qi-079-pv-070-chassis-with-btc-sma50-confirmatio.md` |
| M-0302 | QI-050: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 2.75 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0302-qi-050-pv-070-chassis-with-btc-sma50-confirmatio.md` |
| M-0303 | QI-015: PV-064 chassis, breadth and EMA20 slope filters, 2.75 ATR hard stop, 3.75 ATR trail, +5% gain-lock after +15% | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0303-qi-015-pv-064-chassis-breadth-and-ema20-slope-fi.md` |
| M-0304 | QJ-477: daily EMA 10/20/50/100 ribbon alignment, BTC/ETH/SOL, BTC SMA100 and volume filters | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0304-qj-477-daily-ema-10-20-50-100-ribbon-alignment-b.md` |
| M-0305 | QJ-480: daily ribbon alignment, BTC/ETH/SOL/LTC | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0305-qj-480-daily-ribbon-alignment-btc-eth-sol-ltc.md` |
| M-0306 | QJ-353: daily MACD(12,26,9) cross above SMA50 with BTC SMA200 filter, BTC/ETH/SOL/LTC/LINK | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0306-qj-353-daily-macd-cross-above-sma50-with-btc-sma.md` |
| M-0307 | QK-008: QJ-477 ribbon entry with QI-050 stop package | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0307-qk-008-qj-477-ribbon-entry-with-qi-050-stop-pack.md` |
| M-0308 | QK-090: QK-008 with cap of 1 entry per coin per 30 days | queued | Stage 1 Block A in-sample screen, reference only; not past Stage 2. | `M-0308-qk-090-qk-008-with-cap-of-1-entry-per-coin-per-3.md` |
| M-0309 | MLB-TOP2: QI-079 chassis ranked by the average of 20-, 60- and 90-day returns | queued | BPR3-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0309-mlb-top2-qi-079-chassis-ranked-by-the-average-of.md` |
| M-0310 | MLT-RIB: QJ-477 ribbon entry confirmed by at least 2 of 3 positive 20/60/90-day returns, QI-050 stops | queued | BPR3-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0310-mlt-rib-qj-477-ribbon-entry-confirmed-by-at-leas.md` |
| M-0311 | CORE50-QI015: 50% stopped BTC/ETH core (3.0 x ATR(14) hard stop, weekly Sunday-close 200-day exit) plus 50% QI-015 weekly top-2 rotation sleeve with QI-015 stops, fixed sleeves, no cross-sleeve rebalance (BTC, ETH, SOL; BACKUP) | queued | BPR4-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0311-core50-qi015-50-stopped-btc-eth-core-hard-stop-w.md` |
| M-0312 | QI015-FF10: QI-015 weekly top-2 rotation with fixed-fractional sizing of 1.0% of equity to the 2.75 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP, THREE-CRITERIA design) | queued | BPR4-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0312-qi015-ff10-qi-015-weekly-top-2-rotation-with-fix.md` |
| M-0313 | QI079-FF05: QI-079 weekly top-2 rotation with fixed-fractional sizing of 0.5% of equity to the 2.00 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP) | queued | BPR4-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0313-qi079-ff05-qi-079-weekly-top-2-rotation-with-fix.md` |
| M-0314 | QI015-VT40: QI-015 weekly top-2 rotation scaled to a 40% annualized 30-day volatility target, cap 1.00, resized only on a change above 10 percentage points, QI-015 stops kept (BTC, ETH, SOL; BACKUP) | queued | BPR4-FAMILY-v1 draft prepared Dec 31, 2026 (backup); not logged in PREREG-LOG; nothing run. | `M-0314-qi015-vt40-qi-015-weekly-top-2-rotation-scaled-t.md` |

## Golden ratio / D. Winter phi

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0019 | Winter phi on 4-hour bars | tested | This hasn't worked so far. | `M-0019-winter-phi-on-4-hour-bars.md` |
| M-0020 | Winter phi on daily bars | tested | This hasn't worked so far, and the trade count is too small to trust. | `M-0020-winter-phi-on-daily-bars.md` |
| M-0021 | Winter phi on weekly bars | tested | Small gains showed up, far too few trades, and the gates failed. | `M-0021-winter-phi-on-weekly-bars.md` |
| M-0022 | Turns at phi-spaced times | tested | This hasn't worked so far. | `M-0022-turns-at-phi-spaced-times.md` |
| M-0023 | Phi spacing between swings | tested | This hasn't worked so far. | `M-0023-phi-spacing-between-swings.md` |
| M-0024 | Phi flag plus 0.618 / 1.618 price levels | tested | This hasn't worked so far, and the trade count is too small to judge either way. | `M-0024-phi-flag-plus-0-618-1-618-price-levels.md` |
| M-0025 | Nested phi cycles on several timeframes | tested | This hasn't worked so far, and the trade count is too small to judge either way. | `M-0025-nested-phi-cycles-on-several-timeframes.md` |
| M-0026 | Winter cycle rules (FFT cycle forecast family) | tested | CANDIDATE or information-only pass: 0 of 13. | `M-0026-winter-cycle-rules.md` |
| M-0027 | FractalWave-length cycle windows | tested | This hasn't worked, and one variant could not be judged. | `M-0027-fractalwave-length-cycle-windows.md` |
| M-0028 | Cross-coin harmonic ranking | tested | This hasn't worked, and the sign is negative. | `M-0028-cross-coin-harmonic-ranking.md` |
| M-0029 | Shrinking-swing compression | tested | Could not be judged. | `M-0029-shrinking-swing-compression.md` |
| M-0030 | Phi / Fibonacci levels (Dec 3 pre-registered test) | tested | The pre-registered holdout did not pass. | `M-0030-phi-fibonacci-levels.md` |
| M-0031 | D. Winter phi-market claims (Dec 3 review) | tested | Overseers rejected Winter/phi v3 for trading at that stage. | `M-0031-d-winter-phi-market-claims.md` |
| M-0032 | Fibonacci time cycles | descriptive only | Ledger verdict: not enough data. | `M-0032-fibonacci-time-cycles.md` |
| M-0033 | Elliott Wave | descriptive only | Ledger verdict: not enough data. | `M-0033-elliott-wave.md` |
| M-0034 | Winter FFT phi-coherence | descriptive only | No results were computed under the Dec 3 plan. | `M-0034-winter-fft-phi-coherence.md` |
| M-0108 | Anchored Fibonacci day counts (descriptive only) | descriptive only | Not run. | `M-0108-anchored-fibonacci-day-counts.md` |
| M-0109 | Cepstrum-style coherence score | descriptive only | Not run; mentioned in the Winter review as a lower-priority idea only. | `M-0109-cepstrum-style-coherence-score.md` |
| M-0110 | Square-root-of-phi time steps | descriptive only | Not run; mentioned in the Winter review as a lower-priority idea only. | `M-0110-square-root-of-phi-time-steps.md` |
| M-0120 | Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) | tested | No evidence of an edge in any version; underpowered. | `M-0120-backup-phi-winter-harmonic-pilot.md` |
| M-0173 | BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen) | queued | Status: candidate preregs, pending O3+Lead Brain keys, not frozen. | `M-0173-backup-phi-timing-variants-v1-fib-daycount-v2-ph.md` |

## Fibonacci levels

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0035 | 61.8% retracement bounce, 4-hour | tested | This hasn't worked so far. | `M-0035-61-8-retracement-bounce-4-hour.md` |
| M-0036 | 61.8% retracement bounce, daily | tested | This hasn't worked so far. | `M-0036-61-8-retracement-bounce-daily.md` |
| M-0037 | 61.8% retracement bounce, weekly | tested | This was the least-bad Fibonacci variant and still failed the gates, with only 12–20 trades. | `M-0037-61-8-retracement-bounce-weekly.md` |
| M-0038 | Fibonacci Kraken alt swings | tested | A results.md exists in the study folder. | `M-0038-fibonacci-kraken-alt-swings.md` |
| M-0039 | Round-number levels | tested | The pre-registered holdout did not pass. | `M-0039-round-number-levels.md` |
| M-0149 | FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0149-fr-l0382-fibonacci-0-382-retracement-with-trend.md` |
| M-0150 | FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0150-fr-gp-golden-pocket-0-618-0-65-after-a-6-impulse.md` |

## Pulse / volume buying

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0040 | Volume-and-range burst, 4-hour | tested | This hasn't worked so far. | `M-0040-volume-and-range-burst-4-hour.md` |
| M-0041 | Volume-and-range burst, daily | tested | Training profit did not repeat on the holdout and failed the 2× fees gate. | `M-0041-volume-and-range-burst-daily.md` |
| M-0042 | Pulse as a skip filter on S1 | tested | The skip filter did not remove the worse S1 trades. | `M-0042-pulse-as-a-skip-filter-on-s1.md` |
| M-0043 | Volume spike while price holds | tested | Train and holdout both done. | `M-0043-volume-spike-while-price-holds.md` |
| M-0044 | Quiet then loud | tested | Train and holdout both done. | `M-0044-quiet-then-loud.md` |
| M-0045 | Volume divergence | tested | Train and holdout both done, using a candle-volume proxy (not taker-side data). | `M-0045-volume-divergence.md` |
| M-0046 | Coinbase taker buy/sell imbalance | tested (taker data NOT MEASURED) | NOT MEASURED in either block of the pulse-set run (p=1, Holm slot kept, m stays 8): no complete data/taker/MANIFEST.tsv was hashed in PREREG-LOG before the train launch. | `M-0046-coinbase-taker-buy-sell-imbalance.md` |
| M-0047 | Gap regularity (clockwork flag) | forward paper | Ledger: not enough data as a confirmed edge. | `M-0047-gap-regularity.md` |
| M-0048 | Ragged gaps as 'human' | tested | Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork. | `M-0048-ragged-gaps-as-human.md` |
| M-0049 | Lengthening gaps = fading | forward paper | Ledger: not enough data. | `M-0049-lengthening-gaps-fading.md` |
| M-0050 | Hawkes intensity / bursts | descriptive only | Ledger: not enough data. | `M-0050-hawkes-intensity-bursts.md` |
| M-0051 | Unique-wallet growth | tested | The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations. | `M-0051-unique-wallet-growth.md` |
| M-0052 | Wallet concentration | descriptive only | Ledger: not enough data. | `M-0052-wallet-concentration.md` |
| M-0053 | 8no0x8 Pulse Desk demo | descriptive only | The demo has no trade hashes, wallets or code; the dashboard date does not match the post; and the headline compares mid-day P&L to the day total. | `M-0053-8no0x8-pulse-desk-demo.md` |
| M-0054 | Rush-order burst veto | descriptive only | Ledger: not enough data. | `M-0054-rush-order-burst-veto.md` |
| M-0055 | Jittered bot simulation | tested | FAIL against the locked spec-4 bar, pending Overseer review (not self-approved). | `M-0055-jittered-bot-simulation.md` |
| M-0056 | Pulse veto baseline (Dec 3 folder) | descriptive only | The folder has a plan, runner and some fetch logs, but no results.md. | `M-0056-pulse-veto-baseline.md` |
| M-0118 | Backup pulse sample run (what a pulse looks like on public trades) | descriptive only | Method demo only (Overseers: method demo ACCEPTED; any trading use of the numbers REJECTED). | `M-0118-backup-pulse-sample-run.md` |
| M-0119 | Backup pulse scaled test (rush-order veto, forced-flow pause) | queued | Not run. | `M-0119-backup-pulse-scaled-test.md` |
| M-0146 | Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) | tested | 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; RISK-RULE-NON-COMPLIANT SCREEN. | `M-0146-pulse-taker-flow-veto-and-fading-set-v2.md` |
| M-0163 | VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg) | queued | Not run. | `M-0163-vs-1d-timing-and-stacked-filter-variants-long-an.md` |
| M-0164 | P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once under CODE LOCK v1 (PREREG-LOG line 695) with keys… | `M-0164-p-1d-timing-and-stacked-filter-variants-long-and.md` |
| M-0168 | VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg) | descriptive only (on hold) | Not run. | `M-0168-vs-higher-frequency-variants-long-and-short-mirr.md` |
| M-0169 | P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg) | dropped | Not run. | `M-0169-p-higher-frequency-variants-long-and-short-mirro.md` |

## Whale / who's-buying

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0057 | Kraken taker imbalance on BTC/ETH/SOL | forward paper | Not a backtest. | `M-0057-kraken-taker-imbalance-on-btc-eth-sol.md` |
| M-0058 | Smart-wallet filter | forward paper | Not a backtest. | `M-0058-smart-wallet-filter.md` |
| M-0059 | Exchange net flows | forward paper | No backtest. | `M-0059-exchange-net-flows.md` |
| M-0060 | Wallet lineage | forward paper | No backtest (hindsight labels would cheat). | `M-0060-wallet-lineage.md` |
| M-0061 | Hyperliquid top traders | forward paper | No backtest. | `M-0061-hyperliquid-top-traders.md` |
| M-0062 | Whale Alert posts on X | forward paper | No backtest. | `M-0062-whale-alert-posts-on-x.md` |
| M-0063 | Funding-source tracing | descriptive only | Ledger: not enough data. | `M-0063-funding-source-tracing.md` |
| M-0064 | Mixer / bridge hops | descriptive only | Ledger: not enough data. | `M-0064-mixer-bridge-hops.md` |
| M-0065 | Smart-money copying | tested | Every measured follow-the-wallet test in the research lost money out of sample. | `M-0065-smart-money-copying.md` |
| M-0066 | Rug-dev graveyard | tested | The pre-registered holdout did not pass as a trading filter. | `M-0066-rug-dev-graveyard.md` |
| M-0067 | Launch-bundle screen | forward paper | Ledger: not enough data (forward test pending; courtesy veto only). | `M-0067-launch-bundle-screen.md` |
| M-0068 | Labeled-wallet bait and frontrunning | descriptive only | Ledger: not enough data. | `M-0068-labeled-wallet-bait-and-frontrunning.md` |
| M-0069 | 3-wallet rule | descriptive only | Ledger: not enough data. | `M-0069-3-wallet-rule.md` |
| M-0070 | Fresh-wallet alerts | descriptive only | Ledger: not enough data. | `M-0070-fresh-wallet-alerts.md` |
| M-0071 | Pump-group copying | descriptive only | Copying or front-running pump groups and VIP calls was rejected by the overseers. | `M-0071-pump-group-copying.md` |
| M-0072 | X 'Grok + smart wallets' posts | descriptive only | The posts describe a simulated session and do not include trade logs. | `M-0072-x-grok-smart-wallets-posts.md` |
| M-0073 | Wallet tools comparison | descriptive only | Ledger: not enough data. | `M-0073-wallet-tools-comparison.md` |
| M-0074 | Clean creator history | tested | Classification verdict: FAIL ('clean history means something' = lower high-risk rate, all four bars). | `M-0074-clean-creator-history.md` |
| M-0147 | Throwaway funding-chain veto v2 (MELT dev wallets) | tested | CLASSIFICATION SCREEN, DEX tokens, NOT EXECUTABLE BY the Owner, money verdict BLOCKED. | `M-0147-throwaway-funding-chain-veto-v2.md` |

## Fast scalping / low-fee exchanges

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0075 | Low-fee 1-minute scalping | tested | This hasn't worked so far. | `M-0075-low-fee-1-minute-scalping.md` |

## Fees, venues and subscriptions

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0076 | Kraken+ subscription vs fee venues for recurring buys | descriptive only | Kraken+ saved money only against the plain Kraken app, and only above about $500 a month (break-even about $499 monthly or $417 annual). | `M-0076-kraken-subscription-vs-fee-venues-for-recurring.md` |
| M-0077 | Exchange and swap head-to-head | descriptive only | A comparison study, not a trading method. | `M-0077-exchange-and-swap-head-to-head.md` |
| M-0122 | Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive | descriptive only | Cash App Auto Buy (0%), Binance.US Advanced taker (0.067%), Strike recurring (0.21%), Bitstamp USA taker (0.42%) and Schwab (0.75%) are the lowest measured or published… | `M-0122-venue-cost-ranking-fees-spreads-and-subscription.md` |

## Shorting, futures and bets

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0078 | Shorts allowed (existing rules with shorts) | tested | This hasn't worked. | `M-0078-shorts-allowed.md` |
| M-0079 | Funding carry | descriptive only | No results file yet. | `M-0079-funding-carry.md` |
| M-0080 | Hedging a holding | tested | hedge-v2 RUN COMPLETE 2026-12-06 (train 20:07:29-20:07:54 MST, holdout once 20:07:58-20:08:24 MST; review sha prefix 1111a678a4cdde45; lock sha 083478a3 from row 388). | `M-0080-hedging-a-holding.md` |
| M-0081 | Prediction markets (crypto forward) | descriptive only (on hold) | No backtest results file. | `M-0081-prediction-markets.md` |
| M-0148 | Funding-carry train-block fast-check (cross-check, not official) | descriptive only | CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. | `M-0148-funding-carry-train-block-fast-check.md` |
| M-0184 | Funding extreme as a trim signal on a spot holding (BTC, ETH, SOL) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 579; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0184-funding-extreme-as-a-trim-signal-on-a-spot-holdi.md` |
| M-0200 | Combo K3: funding extreme plus trend-down filter for shorts (price-only appendix, NOT EXECUTABLE BY the Owner) | dropped | Not run. | `M-0200-combo-k3-funding-extreme-plus-trend-down-filter.md` |

## Market moods / regime switching

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0082 | Four-mood regime switching | dropped | This hasn't worked so far. | `M-0082-four-mood-regime-switching.md` |
| M-0121 | Results by market condition (rising / sideways / falling and calendar eras) | descriptive only | Fees explain more of the losses than crashes. | `M-0121-results-by-market-condition.md` |
| M-0186 | Hold only while Fear and Greed is 50 or above (BTC, ETH, SOL) | dropped | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A, PREREG-LOG rows 645 to 649): gate FAIL on all three cells. | `M-0186-hold-only-while-fear-and-greed-is-50-or-above.md` |
| M-0187 | Fear and Greed as a momentum gate (two-week momentum in greed, BTC in fear) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0187-fear-and-greed-as-a-momentum-gate.md` |
| M-0199 | Combo K2: momentum ranking plus Fear and Greed gate (BTC, ETH, SOL) | dropped | Not run. | `M-0199-combo-k2-momentum-ranking-plus-fear-and-greed-ga.md` |
| M-0202 | Combo K5: Fear and Greed regime vs a plain 50-day trend (is the index adding anything?) | dropped | Not run. | `M-0202-combo-k5-fear-and-greed-regime-vs-a-plain-50-day.md` |
| M-0216 | HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8) | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; RetroValix v2 Block A, PREREG-LOG rows 654 to 660, add-only notes rows 688 to 690, results-bloc… | `M-0216-hmm-regime-gate-on-btc-eth-sol-long-or-cash.md` |
| M-0225 | Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: superseded by the Lead Researcher's MKT-REGIME M-0241 / M-0242 (s… | `M-0225-trailing-90-day-mood-switch-between-two-fixed-pa.md` |

## Timing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0083 | Hour-of-day / sessions | descriptive only | Ledger: not enough data as an edge. | `M-0083-hour-of-day-sessions.md` |
| M-0084 | Hour-of-day directional entry | tested | The pre-registered holdout did not pass. | `M-0084-hour-of-day-directional-entry.md` |
| M-0085 | CME weekend gap | tested | The gap-fill rule lost to a mirror-level placebo (gap level first in 161 of 392 decided races vs 231 for the mirror, 41%), and the weekend gap itself ended when CME went… | `M-0085-cme-weekend-gap.md` |
| M-0086 | Funding-rate windows | tested | The pre-registered holdout did not pass. | `M-0086-funding-rate-windows.md` |
| M-0087 | ETF flow timing | descriptive only | Ledger: not enough data. | `M-0087-etf-flow-timing.md` |
| M-0088 | FOMC / CPI / NFP no-entry window | forward paper | Overseers kept this as a risk veto only, not an entry rule. | `M-0088-fomc-cpi-nfp-no-entry-window.md` |
| M-0089 | FOMC / CPI / NFP fade | tested | The pre-registered holdout did not pass. | `M-0089-fomc-cpi-nfp-fade.md` |
| M-0090 | Upbit / Bithumb listings | tested | The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency). | `M-0090-upbit-bithumb-listings.md` |
| M-0091 | Token unlocks | descriptive only | Ledger: not enough data. | `M-0091-token-unlocks.md` |
| M-0092 | Quiet-vol 4h breakout | tested | The pre-registered holdout did not pass. | `M-0092-quiet-vol-4h-breakout.md` |
| M-0151 | Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed) | queued | Prereg filed 2026-12-06 18:44 MST; Overseer 3 review d698b119a38a6881 (rows 426 to 434, reviews, not keys). | `M-0151-timing-variants-of-finished-buy-sell-strategies.md` |
| M-0185 | Extreme negative funding, conditioned on the same day's direction (BTC, ETH, SOL) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0185-extreme-negative-funding-conditioned-on-the-same.md` |
| M-0188 | Halving-window hold on BTC (in N months before a halving, out M months after) | dropped | BATCH1 prereg filed Dec 9, 2026 (PREREG-LOG row 582; PREREG FILED, O3 REVIEW PENDING; awaiting Lead Brain key; BTC/ETH/SOL only; DESCRIPTIVE SCREEN; 58 cells across the whol… | `M-0188-halving-window-hold-on-btc.md` |
| M-0189 | Pi Cycle Top (111-day average over twice the 350-day average) as a sell-to-cash signal | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0189-pi-cycle-top-as-a-sell-to-cash-signal.md` |
| M-0190 | Mayer Multiple (price over 200-day average): buy below 1.0, trim above 2.4 | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0190-mayer-multiple-buy-below-1-0-trim-above-2-4.md` |
| M-0192 | Turn-of-month and Monday long (BTC, ETH, SOL) | dropped | Candidate from the Dec 9 round-1 research (NEW: no catalog entry existed). | `M-0192-turn-of-month-and-monday-long.md` |
| M-0224 | Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: fee-dead at Kraken Pro: one round trip a night needs a mean gross… | `M-0224-trend-gated-overnight-hold-us-close-to-us-open-o.md` |

## Dec 3 screens / Other

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0093 | Stablecoin supply growth | tested | Failed the pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. | `M-0093-stablecoin-supply-growth.md` |
| M-0094 | Coinbase premium | tested | CONTEXT ONLY (OKX global is not an allowed venue). | `M-0094-coinbase-premium.md` |
| M-0095 | Cross-sectional momentum (Batch 07, long only) | tested | Both co-primaries failed. | `M-0095-cross-sectional-momentum.md` |
| M-0096 | Fear & Greed extreme fear | tested | FAIL (insufficient sample). | `M-0096-fear-greed-extreme-fear.md` |
| M-0097 | 15-minute reversal after taker flow | tested | FAIL. | `M-0097-15-minute-reversal-after-taker-flow.md` |
| M-0098 | MSTR Monday purchase filing | tested | FAIL (insufficient sample). | `M-0098-mstr-monday-purchase-filing.md` |
| M-0099 | ETH/BTC rotation | tested | FAIL (insufficient sample). | `M-0099-eth-btc-rotation.md` |
| M-0100 | Liquidation proxy (SOL) | dropped | FAIL (insufficient sample) and DISALLOWED as a buy/primary (no stop). | `M-0100-liquidation-proxy.md` |
| M-0101 | Hash ribbons (miner stress) | tested | FAIL (insufficient sample). | `M-0101-hash-ribbons.md` |
| M-0102 | SOL DEX volume | tested | FAIL (insufficient sample). | `M-0102-sol-dex-volume.md` |
| M-0111 | Google Trends attention shock | descriptive only | Not run. | `M-0111-google-trends-attention-shock.md` |
| M-0112 | US-exchange listing announcements | descriptive only | Not run. | `M-0112-us-exchange-listing-announcements.md` |
| M-0113 | BTC options risk-reversal | descriptive only | Not run. | `M-0113-btc-options-risk-reversal.md` |
| M-0114 | STH cost-basis (Glassnode) | descriptive only | Not run. | `M-0114-sth-cost-basis.md` |
| M-0115 | Crowd-euphoria veto | descriptive only | Not run. | `M-0115-crowd-euphoria-veto.md` |
| M-0116 | Polymarket odds lead-lag | descriptive only | Not run. | `M-0116-polymarket-odds-lead-lag.md` |
| M-0117 | Fear & Greed spread multiplier | descriptive only | Not run. | `M-0117-fear-greed-spread-multiplier.md` |
| M-0142 | Four-gate permutation harness (CB-5) | dropped | Built (not a trading rule; no results file). | `M-0142-four-gate-permutation-harness.md` |
| M-0196 | Leader rotation among BTC, ETH and SOL with a 50-day trend gate and 2-point band | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A, PREREG-LOG rows 645 to 649): gate FAIL on all three long cells. | `M-0196-leader-rotation-among-btc-eth-and-sol-with-a-50.md` |
| M-0204 | M-0099 variant set: other moving-average windows for ETH and SOL against BTC | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A, PREREG-LOG rows 645 to 649): gate FAIL on all four cells. | `M-0204-m-0099-variant-set-other-moving-average-windows.md` |
| M-0205 | M-0017 variant set: longer look-backs, restricted to BTC, ETH and SOL | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; BATCH1 Block A, PREREG-LOG rows 645 to 649): the two V17 long cells (L4, L8) gate FAIL by const… | `M-0205-m-0017-variant-set-longer-look-backs-restricted.md` |

## Filters and vetoes

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0103 | Order-book depth veto | forward paper | Ledger: not enough data. | `M-0103-order-book-depth-veto.md` |
| M-0104 | BTC stablecoin-supply filter | descriptive only | Ledger: not enough data. | `M-0104-btc-stablecoin-supply-filter.md` |
| M-0105 | Common veto-filter clauses | descriptive only | This is shared legal/cost/allowlist language for other filters, not a method with its own trade results. | `M-0105-common-veto-filter-clauses.md` |

## Forward paper / paper fleet

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0106 | Paper fleet (12 hourly books) | forward paper | No book has reached 100 closed trades and 30 days in the files reviewed. | `M-0106-paper-fleet.md` |

## Claims we checked

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0107 | Linked-articles claims audit (13 items) | descriptive only | None of the 'my bot made thousands' claims held up as a verified bot recipe. | `M-0107-linked-articles-claims-audit.md` |
| M-0206 | DESCRIPTIVE CLAIM TO CHECK: halving window "$1,000 to $896K" on 3 trades | descriptive only | HYPE FLAG, not a headline result. | `M-0206-descriptive-claim-to-check-halving-window-1-000.md` |
| M-0207 | DESCRIPTIVE CLAIM TO CHECK: Fear and Greed X article "324 ways" with a leveraged $2.1M | descriptive only | HYPE FLAG, not a headline result: leverage-compounded, simulated figures; the exact rules are unread. | `M-0207-descriptive-claim-to-check-fear-and-greed-x-arti.md` |
| M-0208 | DESCRIPTIVE CLAIM TO CHECK: Pi Cycle Top "nailed every top to within days" | descriptive only | HYPE FLAG, not a headline result: three observations and no trade test was read (what the exit would have earned after fees, and whether re-entry worked, is not measured… | `M-0208-descriptive-claim-to-check-pi-cycle-top-nailed-e.md` |
| M-0219 | DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11) | descriptive only | DISPLAY ONLY, not queued. | `M-0219-display-only-kalman-filter-state-space-model-and.md` |
| M-0220 | DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15) | descriptive only | DISPLAY ONLY, not queued. | `M-0220-display-only-gradient-boosting-and-lstm-predicti.md` |
| M-0221 | DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13) | descriptive only | DISPLAY ONLY, not queued. | `M-0221-display-only-avellaneda-stoikov-market-making-an.md` |
| M-0222 | DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7) | descriptive only | DISPLAY ONLY, not queued. | `M-0222-display-only-linear-and-logistic-regression-arim.md` |

## Classic chart strategies

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0125 | Dow Theory confirmation (crypto analog) | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0125-dow-theory-confirmation.md` |
| M-0126 | Failure swings (price) | descriptive only | Not run. | `M-0126-failure-swings.md` |
| M-0127 | Support and resistance with role reversal | descriptive only | Not run as a swing-level role-reversal rule. | `M-0127-support-and-resistance-with-role-reversal.md` |
| M-0128 | Trendline bounce and break | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0128-trendline-bounce-and-break.md` |
| M-0129 | Fan principle (third-line break) | descriptive only | Not run. | `M-0129-fan-principle.md` |
| M-0130 | Trendline slope and 45-degree lines | descriptive only | Not run. | `M-0130-trendline-slope-and-45-degree-lines.md` |
| M-0131 | Trend channels | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0131-trend-channels.md` |
| M-0132 | Classic percentage retracements (1/3, 1/2, 2/3) | descriptive only | Not run as a 1/3–1/2–2/3 set. | `M-0132-classic-percentage-retracements.md` |
| M-0133 | Fibonacci retracement zone (38/50/62) | descriptive only | Partly tested in a close form: M-0035, M-0036 and M-0037 ran a 61.8% bounce on 4-hour, daily and weekly bars and have not worked so far (gates failed). | `M-0133-fibonacci-retracement-zone.md` |
| M-0134 | Speed resistance lines | descriptive only | Not run. | `M-0134-speed-resistance-lines.md` |
| M-0135 | Internal trendlines | descriptive only | Not run. | `M-0135-internal-trendlines.md` |
| M-0136 | Reversal days and selling climaxes | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0136-reversal-days-and-selling-climaxes.md` |
| M-0137 | Double tops and double bottoms | descriptive only | Not run. | `M-0137-double-tops-and-double-bottoms.md` |
| M-0138 | Point-and-figure signals | descriptive only | Not run. | `M-0138-point-and-figure-signals.md` |
| M-0139 | Multi-timeframe and degrees of trend | descriptive only | Run, PREREG-LOG rows 567 to 575 (v2 train 2026-12-09 09:27 to 14:18 MST, holdout once 15:18 MST). | `M-0139-multi-timeframe-and-degrees-of-trend.md` |
| M-0140 | Volume and open-interest confirmation | descriptive only | Not run as a confirmation filter. | `M-0140-volume-and-open-interest-confirmation.md` |
| M-0141 | Logarithmic-scale trendlines | descriptive only | Not run. | `M-0141-logarithmic-scale-trendlines.md` |
| M-0152 | CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries) | queued | Queued, not run (prereg only; needs Overseer 3 review, hx_event.py, a cb23w code lock and two keys, and starts only after the CB-23 primaries are filed). | `M-0152-cb-23-widening-extension-the-seven-cb-23-chart-r.md` |

## Profit-saving (take profits, house money, rebalancing)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0153 | House-money principal skim (take the starting $1,000 out at 2x) | queued | Queued as a one-sale rule on BTC and ETH over the trailing 1, 2.5, 5 and 10 year windows. | `M-0153-house-money-principal-skim.md` |
| M-0154 | Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea) | queued | Uses 33% (the Owner's idea) as the slice size. | `M-0154-doubling-slice-ladder-sell-33-of-the-holding-eac.md` |
| M-0155 | Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33) | queued | Uses a 33% cash share in the 67/33 cell (the Owner's 33/67 idea). | `M-0155-calendar-rebalance-to-a-fixed-coin-cash-mix.md` |
| M-0156 | Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33) | queued | Uses a 33% cash share in the 67/33 cell (the Owner's 33/67 idea). | `M-0156-threshold-band-rebalance-to-a-fixed-coin-cash-mi.md` |
| M-0157 | High-water-mark skim into cash (33% of each new gain) | queued | Uses 33% (the Owner's idea) as the share of each new gain skimmed. | `M-0157-high-water-mark-skim-into-cash.md` |
| M-0158 | Partial take-profit (a third out at +50%), then trail the rest | queued | Uses a 33% slice (a third) for the partial sale. | `M-0158-partial-take-profit-then-trail-the-rest.md` |
| M-0159 | Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a) | queued | Labelled the Owner's 33% idea. | `M-0159-save-33-of-each-win-into-a-never-sold-bag.md` |
| M-0160 | 33% core hold, 67% traded (the Owner's 33% idea, version b) | queued | Labelled the Owner's 33% idea. | `M-0160-33-core-hold-67-traded.md` |
| M-0161 | the Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe | queued | Labelled the Owner's traded-slice sweep, the flip of M-0160 (which holds 33% and trades 67%). | `M-0161-owner-s-traded-slice-sweep-trade-33-3-keep-66-7-sa.md` |

## Long/flat trend

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0209 | Bull-market support band (20-week SMA / 21-week EMA), long/flat or DCA gate (BTC, ETH, SOL) | queued | Cells BMSB-BTC, BMSB-ETH, BMSB-SOL (weekly band state, inside band keeps state; DCA-gate use not filed). | `M-0209-bull-market-support-band-long-flat-or-dca-gate.md` |

## Calendar timing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0210 | Month-of-year seasonality (hold only in pre-declared strong months, e.g. Q4) (BTC, ETH, SOL) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: untestable to a verdict: one season a year gives at most 7 Block… | `M-0210-month-of-year-seasonality.md` |

## On-chain valuation

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0212 | MVRV / NUPL valuation bands, BTC only (Explore21 MVRV data, CC BY 4.0) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: no point-in-time data (Explore21 keeps vintages only from 2026-11… | `M-0212-mvrv-nupl-valuation-bands-btc-only.md` |

## Macro filter

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0213 | Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: held on data terms since Dec 10 (NASDAQCOM copyright notice, FRED… | `M-0213-nasdaq-or-dxy-risk-off-filter-as-a-hold-flat-gat.md` |

## Portfolio weighting

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0214 | Inverse-volatility weighting of the BTC/ETH/SOL basket, monthly rebalance | queued | Cells IVOL-30 and IVOL-90 (inverse 30/90-day volatility weights, gross scaled so no coin risks more than 0.5% at its stop, monthly decisions, 25% rebalance band; equal w… | `M-0214-inverse-volatility-weighting-of-the-btc-eth-sol.md` |
| M-0217 | GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6) | descriptive only | RESULT (Dec 10, 2026, Crypto Backtester; DESCRIPTIVE ONLY, BACKTEST ONLY; RetroValix v2 Block A, PREREG-LOG rows 654 to 660, add-only notes rows 688 to 690, results-bloc… | `M-0217-garch-and-har-rv-volatility-forecasts-to-size-or.md` |

## Accumulation

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0215 | Weekly RSI oversold accumulation (buy extra, or only buy, when weekly RSI(14) is below 30) (BTC, ETH, SOL) | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: accumulation only with no exit, so a stop would make a different… | `M-0215-weekly-rsi-oversold-accumulation-is-below-30.md` |

## Machine learning / tree models

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0223 | Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD | dropped | PROPOSED DROP (pending Lead Brain), Dec 14, 2026, Crypto Researcher [backup] on Lead Brain's 00:50 MST request: no rule exists to attach a stop to; duplicates the display-only G… | `M-0223-decision-tree-gradient-boosting-walk-forward-scr.md` |

## Combos / sizing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0226 | Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0226-combo-cx1-r1-m20-leader-rotation-with-volatility.md` |

## Combos / risk overlay

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0227 | Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0227-combo-cx2-strategy-equity-drawdown-throttle-on-r.md` |

## Combos / trend and breakout

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0228 | Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0228-combo-cx3-55-day-breakout-entries-only-above-the.md` |

## Combos / rotation and sizing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0229 | Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0229-combo-cx4-weekly-top-two-momentum-rotation-with.md` |

## Combos / trend plus reversion

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0230 | Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0230-combo-cx5-ema20-pullback-entries-in-a-confirmed.md` |

## Combos / multi-timeframe trend

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0231 | Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE ONLY, DESCRIPTIVE SCREEN, RISK-RULE-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once u… | `M-0231-combo-cx6-daily-supertrend-gated-by-the-weekly-b.md` |

## Timing / volatility

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0232 | BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL) | queued | 3 long cells (BK-05-BTC, BK-05-ETH, BK-05-SOL SHORT BLOCK A). | `M-0232-bk-05-upside-share-of-variance-monthly-long-cash.md` |

## Momentum / anchoring

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0233 | BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL) | queued | 4 long cells (only BK-03-B-BTC full-length). | `M-0233-bk-03-nearness-to-the-365-day-high.md` |
| M-0237 | BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL) | queued | 4 long cells (BTC and ETH per-coin full-length). | `M-0237-bk-12-distance-from-the-1-week-high-weekly-long.md` |

## Portfolio / rebalancing

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0234 | BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band) | queued | 3 long cells (all SHORT BLOCK A). | `M-0234-bk-16-equal-thirds-btc-eth-sol-rebalancing.md` |

## Trend / moving average

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0235 | BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL) | queued | 6 long cells (BTC and ETH full-length; SOL SHORT BLOCK A). | `M-0235-bk-01-kaufman-adaptive-moving-average-kama-long.md` |

## Momentum / rotation

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0236 | BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL) | queued | 2 long cells (both SHORT BLOCK A). | `M-0236-bk-02-clenow-regression-momentum-weekly.md` |

## Stop-loss variants / risk-rule compliance

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0238 | SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE SCREEN, R:R-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once under CODE LOCK v1 (PRERE… | `M-0238-slr-t1-sma200-long-flat-with-a-2-x-atr-stop-0-5.md` |
| M-0239 | SLR-R1-M20: R1 leader rotation (20-day momentum, 50-day trend gate) with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE SCREEN, R:R-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once under CODE LOCK v1 (PRERE… | `M-0239-slr-r1-m20-r1-leader-rotation-with-a-2-x-atr-sto.md` |
| M-0240 | SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled) | descriptive only | RESULT (Dec 12, 2026, Crypto Backtester; DESCRIPTIVE SCREEN, R:R-NON-COMPLIANT SCREEN, BACKTEST ONLY; Block A 2017-01-01 to 2024-01-01 run once under CODE LOCK v1 (PRERE… | `M-0240-slr-tr-28-day-look-back-5-day-hold-trend-rule-wi.md` |

## Regime switching / market type

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0241 | MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL) | queued | MKT-REGIME prereg filed Dec 13, 2026 (MKT-REGIME-FAMILY-v1 with MKT-REGIME-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, 0 mirror; Holm m 1… | `M-0241-mr-a-weekly-market-type-switch-trend-leg-only-wh.md` |
| M-0242 | MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL) | dropped | MKT-REGIME prereg filed Dec 13, 2026 (MKT-REGIME-FAMILY-v1 with MKT-REGIME-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, 0 mirror; Holm m 1… | `M-0242-mr-b-weekly-market-type-switch-with-a-trend-leg.md` |
| M-0243 | MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL) | queued | MKT-REGIME prereg filed Dec 13, 2026 (MKT-REGIME-FAMILY-v1 with MKT-REGIME-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, 0 mirror; Holm m 1… | `M-0243-mr-c-pooled-weekly-market-type-book-with-two-wee.md` |
| M-0244 | MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL) | queued | MKT-REGIME prereg filed Dec 13, 2026 (MKT-REGIME-FAMILY-v1 with MKT-REGIME-COMMON-v1; PREREG FILED, OVERSEER REVIEW PENDING; 10 long cells in the set, 0 mirror; Holm m 1… | `M-0244-mr-d-btc-s-weekly-market-type-label-as-the-marke.md` |

## Lottery demand / rotation (stop-first, three-criteria)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0245 | BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build) | dropped | 2 long cells (BK-09-A-PF, BK-09-B-PF). | `M-0245-bk-09-max-day-ranking-weekly-rotation-with-stop.md` |

## Momentum + volume (stop-first, three-criteria)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0246 | BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build) | dropped | 3 long cells (BK-15-SOL SHORT BLOCK A). | `M-0246-bk-15-volume-confirmed-slow-momentum-weekly-with.md` |

## Volume-weighted level (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0247 | BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL) | dropped | 3 long cells (BK-10-SOL SHORT BLOCK A). | `M-0247-bk-10-anchored-vwap-from-the-last-confirmed-90-d.md` |

## Higher moments (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0248 | BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL) | dropped | 3 long cells (BK-04-B-ETH and BK-04-B-SOL SHORT BLOCK A). | `M-0248-bk-04-b-60-day-realised-skewness-regime-above-sm.md` |

## Liquidity (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0249 | BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL) | dropped | 3 long cells (BK-06-B-SOL SHORT BLOCK A). | `M-0249-bk-06-b-amihud-illiquidity-regime-above-sma200-d.md` |

## Cross-asset gate (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0250 | BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop | dropped | 2 long cells (BK-07-B-SOL SHORT BLOCK A). | `M-0250-bk-07-b-btc-state-gate-for-eth-and-sol-daily-wit.md` |

## Weekly trend stage (stop-first, three-criteria)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0251 | BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build) | queued | 1 long portfolio cell (WS30-PF). | `M-0251-bk-21-ws30-weinstein-stage-2-breakout-on-weekly.md` |

## Trailing-stop trend (stop-first, three-criteria)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0252 | BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build) | queued | 1 long portfolio cell (PSARW-PF). | `M-0252-bk-22-psar-w-weekly-parabolic-sar-with-the-sar-a.md` |

## Monthly momentum turn (stop-first, three-criteria)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0253 | BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build) | queued | 1 long portfolio cell (COPP-PF, SHORT BLOCK A). | `M-0253-bk-23-copp-m-coppock-curve-on-month-end-closes-w.md` |

## Smoothed-candle trend (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0254 | BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL) | queued | 3 long cells (HAW-SOL SHORT BLOCK A). | `M-0254-bk-24-ha-w-weekly-heikin-ashi-colour-with-2-x-at.md` |

## Trend recency (stop-first)

| ID | Method | Status | In one line | File |
|---|---|---|---|---|
| M-0255 | BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL) | queued | 3 long cells (AROON-SOL SHORT BLOCK A). | `M-0255-bk-25-aroon-d-aroon-cross-above-a-rising-ema50-d.md` |

## Alphabetical index

- -50 -60 -70 percent trigger → `M-0165` (BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror)
- 0.618-0.65 zone → `M-0150` (FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist))
- 1.272 time ratio → `M-0110` (Square-root-of-phi time steps)
- 12-month dual momentum → `M-0262` (BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design))
- 126 variants → `M-0075` (Low-fee 1-minute scalping)
- 15-minute reversal after taker flow → `M-0097`
- 1st and 15th → `M-0002`
- 2026-12-03-funding-rate-windows → `M-0086` (Funding-rate windows)
- 2026-12-04-linked-articles-audit → `M-0107` (Linked-articles claims audit (13 items))
- 2026-12-06-fc-fastcheck → `M-0148` (Funding-carry train-block fast-check (cross-check, not official))
- 2026-12-06-pulse-taker-flow → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- 2026-12-06-throwaway-funding-veto → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- 20W SMA / 21W EMA band → `M-0209` (Bull-market support band (20-week SMA / 21-week EMA), long/flat or DCA gate (BTC, ETH, SOL))
- 27-coin 4h widening → `M-0152` (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- 28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg) → `M-0172`
- 28/5 trend → `M-0172` (28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg))
- 3-box reversal → `M-0138` (Point-and-figure signals)
- 3-wallet rule → `M-0069`
- 33% core hold, 67% traded (the Owner's 33% idea, version b) → `M-0160`
- 33% of profit skim → `M-0159` (Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a))
- 38.2 50 61.8 → `M-0133` (Fibonacci retracement zone (38/50/62))
- 45-degree trendline → `M-0130` (Trendline slope and 45-degree lines)
- 5/25 rule → `M-0156` (Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33))
- 50 percent retracement → `M-0132` (Classic percentage retracements (1/3, 1/2, 2/3))
- 61.8% retracement bounce, 4-hour → `M-0035`
- 61.8% retracement bounce, daily → `M-0036`
- 61.8% retracement bounce, weekly → `M-0037`
- 8no0x8 Pulse Desk demo → `M-0053`
- _harness → `M-0142` (Four-gate permutation harness (CB-5))
- a MOM → `M-0075` (Low-fee 1-minute scalping)
- A_W7 → `M-0094` (Coinbase premium)
- ADAPT-CHAND-ONLY-CX3 (N-077): daily BTC/ETH/SOL pure Chandelier flip (22d Low + 3x ATR22 entry, 22d High - 3x ATR22 exit) above SMA200 with hard stop (3C-PRIORITY) → `M-0276`
- ADAPT-HMA55-CX3 (N-073): daily BTC/ETH/SOL Hull Moving Average HMA(55) 2-bar slope turn above SMA200 with 2.0x ATR(14) stop (3C-PRIORITY) → `M-0277`
- ADAPT-T3-34-TR28 (N-074): daily BTC/ETH/SOL Tillson T3(34, v=0.7) smooth trend swing with ROC28 > 0 gate and 2.0x ATR(14) stop (3C-PRIORITY) → `M-0279`
- ADX DI cross → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- AMIHUD → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- anchored day counts → `M-0108` (Anchored Fibonacci day counts (descriptive only))
- Anchored Fibonacci day counts (descriptive only) → `M-0108`
- ARIMA → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- Aroon → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- AROON-BTC → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- AROON-D → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- AROON-ETH → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- AROON-SOL → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- ATR stop and trailing exit module (2 ATR initial, trail to a 10 or 20-bar low, Chandelier variant) → `M-0195`
- ATR trail → `M-0195` (ATR stop and trailing exit module (2 ATR initial, trail to a 10 or 20-bar low, Chandelier variant))
- Avellaneda-Stoikov → `M-0221` (DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13))
- AVWAP → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- b MR → `M-0075` (Low-fee 1-minute scalping)
- B-Mon → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- B-Sun → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- b07-15m-reversal → `M-0097` (15-minute reversal after taker flow)
- b07-coinbase-premium → `M-0094` (Coinbase premium)
- b07-ethbtc-rotation → `M-0099` (ETH/BTC rotation)
- b07-fear-greed → `M-0096` (Fear & Greed extreme fear)
- b07-hash-ribbons → `M-0101` (Hash ribbons (miner stress))
- b07-liquidation-proxy → `M-0100` (Liquidation proxy (SOL))
- b07-mstr-8k → `M-0098` (MSTR Monday purchase filing)
- b07-sol-dex-volume → `M-0102` (SOL DEX volume)
- b07-stablecoin-supply → `M-0093` (Stablecoin supply growth)
- b07-xs-momentum → `M-0095` (Cross-sectional momentum (Batch 07, long only))
- B1 → `M-0004` (Popular timing, every other Friday 1 AM MT)
- B1 → `M-0209` (Bull-market support band (20-week SMA / 21-week EMA), long/flat or DCA gate (BTC, ETH, SOL))
- B1 UTC twin (2 AM MT) → `M-0005` (Popular timing, every other Friday 8:00 UTC)
- B1-C1 → `M-0188` (Halving-window hold on BTC (in N months before a halving, out M months after))
- B1-D1 → `M-0197` (Buy tranches when price is 20% or 30% below its all-time high (BTC, ETH, SOL))
- B1-F3A → `M-0184` (Funding extreme as a trim signal on a spot holding (BTC, ETH, SOL))
- B1-F3B → `M-0184` (Funding extreme as a trim signal on a spot holding (BTC, ETH, SOL))
- B1-G3 → `M-0186` (Hold only while Fear and Greed is 50 or above (BTC, ETH, SOL))
- B1-K1 → `M-0198` (Combo K1: 200-day filter + RSI(2) dip entry + ATR trailing stop (BTC, ETH, SOL))
- B1-K1B → `M-0198` (Combo K1: 200-day filter + RSI(2) dip entry + ATR trailing stop (BTC, ETH, SOL))
- B1-K4 → `M-0201` (Combo K4: cycle-phase weekly DCA plus dip boost (BTC))
- B1-MR1F → `M-0178` (RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL))
- B1-MR1U → `M-0178` (RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL))
- B1-R1 → `M-0196` (Leader rotation among BTC, ETH and SOL with a 50-day trend gate and 2-point band)
- B1-R1S-M20 → `M-0196` (Leader rotation among BTC, ETH and SOL with a 50-day trend gate and 2-point band)
- B1-T1 → `M-0174` (Close above 200-day average, long/flat (BTC, ETH, SOL))
- B1-V11 → `M-0203` (M-0011 variant set: slower bars (4h and 1d) on BTC, ETH and SOL)
- B1-V17 → `M-0205` (M-0017 variant set: longer look-backs, restricted to BTC, ETH and SOL)
- B1-V99 → `M-0204` (M-0099 variant set: other moving-average windows for ETH and SOL against BTC)
- B1u → `M-0005` (Popular timing, every other Friday 8:00 UTC)
- B2 → `M-0006` (Two buys every two weeks (Sun 5 PM + Fri 1 AM MT))
- B2 → `M-0210` (Month-of-year seasonality (hold only in pre-declared strong months, e.g. Q4) (BTC, ETH, SOL))
- B3 → `M-0211` (Buy-and-hold plus staking yield for ETH and SOL (descriptive add-on to M-0003 / M-0001))
- B4 → `M-0212` (MVRV / NUPL valuation bands, BTC only (Explore21 MVRV data, CC BY 4.0))
- B5 → `M-0213` (Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD)
- B6 → `M-0214` (Inverse-volatility weighting of the BTC/ETH/SOL basket, monthly rebalance)
- B6 → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- B7 → `M-0215` (Weekly RSI oversold accumulation (buy extra, or only buy, when weekly RSI(14) is below 30) (BTC, ETH, SOL))
- backlog item 14 → `M-0114` (STH cost-basis (Glassnode))
- backlog item 15 → `M-0115` (Crowd-euphoria veto)
- backlog item 18 → `M-0116` (Polymarket odds lead-lag)
- backlog item 19 → `M-0117` (Fear & Greed spread multiplier)
- backlog item 5 → `M-0111` (Google Trends attention shock)
- backlog item 7 → `M-0112` (US-exchange listing announcements)
- backlog item 8 → `M-0113` (BTC options risk-reversal)
- backup phi timing → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen) → `M-0173`
- Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) → `M-0120`
- Backup pulse sample run (what a pulse looks like on public trades) → `M-0118`
- Backup pulse scaled test (rush-order veto, forced-flow pause) → `M-0119`
- backup-phi-timing → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- backup-phi-winter-pilot → `M-0120` (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- backup-pulse-sample → `M-0118` (Backup pulse sample run (what a pulse looks like on public trades))
- backup-pulse-scaled → `M-0119` (Backup pulse scaled test (rush-order veto, forced-flow pause))
- BE-DM-M-SLR → `M-0262` (BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design))
- BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design) → `M-0262`
- BE-R1-SLR → `M-0261` (BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP))
- BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP) → `M-0261`
- binanceus-depth-veto → `M-0103` (Order-book depth veto)
- biweekly and monthly day/hour grid → `M-0008` (DCA day-and-hour grid)
- biweekly trading rule → `M-0017` (S2, ranked every other Sunday)
- BK-01 → `M-0235` (BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL))
- BK-01-A → `M-0235` (BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL))
- BK-01-B → `M-0235` (BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL))
- BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL) → `M-0235`
- BK-02 → `M-0236` (BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL))
- BK-02-A-PF → `M-0236` (BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL))
- BK-02-B-PF → `M-0236` (BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL))
- BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL) → `M-0236`
- BK-03 → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- BK-03-A-PF → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- BK-03-B-BTC → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- BK-03-B-ETH → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- BK-03-B-SOL → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL) → `M-0233`
- BK-04-B → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-04-B-BTC → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-04-B-ETH → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-04-B-SOL → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL) → `M-0248`
- BK-05 → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- BK-05-BTC → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- BK-05-ETH → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- BK-05-SOL → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL) → `M-0232`
- BK-06-B → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-06-B-BTC → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-06-B-ETH → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-06-B-SOL → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL) → `M-0249`
- BK-07-B → `M-0250` (BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop)
- BK-07-B-ETH → `M-0250` (BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop)
- BK-07-B-SOL → `M-0250` (BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop)
- BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop → `M-0250`
- BK-09 → `M-0245` (BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-09-A-PF → `M-0245` (BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-09-B-PF → `M-0245` (BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build) → `M-0245`
- BK-10 → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-10-BTC → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-10-ETH → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-10-SOL → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL) → `M-0247`
- BK-12 → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BK-12-A-PF → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BK-12-B-BTC → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BK-12-B-ETH → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BK-12-B-SOL → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL) → `M-0237`
- BK-15 → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-15-BTC → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-15-ETH → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-15-SOL → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build) → `M-0246`
- BK-16 → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- BK-16-1-DRIFT → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- BK-16-2-MONTHLY → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- BK-16-3-BAND10 → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band) → `M-0234`
- BK-21 → `M-0251` (BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build) → `M-0251`
- BK-22 → `M-0252` (BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build) → `M-0252`
- BK-23 → `M-0253` (BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build))
- BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build) → `M-0253`
- BK-24 → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL) → `M-0254`
- BK-25 → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL) → `M-0255`
- bk-3c-v1 → `M-0251` (BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- bk-3c-v1 → `M-0252` (BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- bk-3c-v1 → `M-0253` (BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build))
- bk-3c-v1 → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- bk-3c-v1 → `M-0255` (BK-25 AROON-D: Aroon(25) cross above a rising EMA50, daily, with 2 x ATR stop (BTC, ETH, SOL))
- bk-rc6-v1 → `M-0245` (BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- bk-rc6-v1 → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- bk-rc6-v1 → `M-0247` (BK-10: anchored VWAP from the last confirmed 90-day swing low, daily, with 2 x ATR stop (BTC, ETH, SOL))
- bk-rc6-v1 → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- bk-rc6-v1 → `M-0249` (BK-06-B: Amihud illiquidity regime (30 vs 90 days, 5% band) above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- bk-rc6-v1 → `M-0250` (BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop)
- bk-top6-v1 → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- bk-top6-v1 → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- bk-top6-v1 → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- bk-top6-v1 → `M-0235` (BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL))
- bk-top6-v1 → `M-0236` (BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL))
- bk-top6-v1 → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- BMSB → `M-0209` (Bull-market support band (20-week SMA / 21-week EMA), long/flat or DCA gate (BTC, ETH, SOL))
- Bollinger band breakout (trade with the band) with a 2 ATR stop, daily or 4h → `M-0180`
- Bollinger band reversion: buy a close below the lower band, exit at the middle band → `M-0179`
- Bollinger breakout → `M-0180` (Bollinger band breakout (trade with the band) with a 2 ATR stop, daily or 4h)
- Bollinger reversion → `M-0179` (Bollinger band reversion: buy a close below the lower band, exit at the middle band)
- Bollinger squeeze breakout → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- bpr1-v1 → `M-0261` (BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP))
- bpr1-v1 → `M-0262` (BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design))
- bpr1-v1 → `M-0263` (LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP))
- bpr1-v1 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- BTC ETH confirmation → `M-0125` (Dow Theory confirmation (crypto analog))
- BTC options risk-reversal → `M-0113`
- BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys → `M-0166`
- BTC stablecoin-supply filter → `M-0104`
- BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror → `M-0165`
- BTC-DD-DCA → `M-0165` (BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror)
- btc-drawdown-dca → `M-0165` (BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror)
- BTC-GATE → `M-0250` (BK-07-B: BTC-state gate for ETH and SOL (alt and BTC both above SMA50), daily, with 2 x ATR stop)
- BTC-SPLIT-LADDER → `M-0166` (BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys)
- btc-split-timing-ladder → `M-0166` (BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys)
- BTC/ETH dual momentum → `M-0262` (BE-DM-M-SLR: monthly BTC/ETH dual momentum (365-day return, cash when negative) with a 3 x ATR stop and 0.5% risk sizing (BACKUP, THREE-CRITERIA design))
- BTC/ETH public chain net flows → `M-0059` (Exchange net flows)
- BTC/ETH-only rotation → `M-0261` (BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP))
- Bull-market support band (20-week SMA / 21-week EMA), long/flat or DCA gate (BTC, ETH, SOL) → `M-0209`
- bundled_nojito → `M-0067` (Launch-bundle screen)
- buy the dip DCA → `M-0165` (BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror)
- Buy tranches when price is 20% or 30% below its all-time high (BTC, ETH, SOL) → `M-0197`
- Buy-and-hold plus staking yield for ETH and SOL (descriptive add-on to M-0003 / M-0001) → `M-0211`
- ByStock 0.382 → `M-0149` (FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock))
- c PULSE → `M-0075` (Low-fee 1-minute scalping)
- C-06 family → `M-0107` (Linked-articles claims audit (13 items))
- C0 → `M-0007` (Random-day plan)
- C1 → `M-0188` (Halving-window hold on BTC (in N months before a halving, out M months after))
- C2 → `M-0189` (Pi Cycle Top (111-day average over twice the 350-day average) as a sell-to-cash signal)
- C3 → `M-0003` (Lump-sum buy-and-hold)
- C3 → `M-0190` (Mayer Multiple (price over 200-day average): buy below 1.0, trim above 2.4)
- C4 → `M-0191` (Price-only cycle plan: weekly buys below the 200-week average, exit below the 50-week average once armed (CVDD-lite))
- C5 → `M-0192` (Turn-of-month and Monday long (BTC, ETH, SOL))
- caduceus shape → `M-0029` (Shrinking-swing compression)
- Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33) → `M-0155`
- calendar-month seasonality → `M-0210` (Month-of-year seasonality (hold only in pre-declared strong months, e.g. Q4) (BTC, ETH, SOL))
- candle-proxy pulse → `M-0040` (Volume-and-range burst, 4-hour)
- CB-23 widening → `M-0152` (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries) → `M-0152`
- cb23w → `M-0152` (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- cepstral coherence → `M-0109` (Cepstrum-style coherence score)
- Cepstrum-style coherence score → `M-0109`
- channel breakout → `M-0144` (Donchian breakout, daily)
- channel return line → `M-0131` (Trend channels)
- cheapest way to buy bitcoin → `M-0122` (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- claim: F&G X article $2.1M → `M-0207` (DESCRIPTIVE CLAIM TO CHECK: Fear and Greed X article "324 ways" with a leveraged $2.1M)
- claim: halving window $895,579 → `M-0206` (DESCRIPTIVE CLAIM TO CHECK: halving window "$1,000 to $896K" on 3 trades)
- claim: Pi Cycle nailed every top → `M-0208` (DESCRIPTIVE CLAIM TO CHECK: Pi Cycle Top "nailed every top to within days")
- Classic percentage retracements (1/3, 1/2, 2/3) → `M-0132`
- Clean creator history → `M-0074`
- clean-creator-history → `M-0074` (Clean creator history)
- CLEAN_2 → `M-0074` (Clean creator history)
- CLENOW → `M-0236` (BK-02: Clenow regression momentum (annualised 90-day slope times R-squared), weekly (BTC, ETH, SOL))
- clockwork → `M-0047` (Gap regularity (clockwork flag))
- Close above 200-day average, long/flat (BTC, ETH, SOL) → `M-0174`
- CMB-1 → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- CMB-2 → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- CMB-3 → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- CMB-4 → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- CMB-5 → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- CME weekend gap → `M-0085`
- Coinbase premium → `M-0094`
- Coinbase taker buy/sell imbalance → `M-0046`
- Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL) → `M-0226`
- Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL) → `M-0227`
- Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL) → `M-0228`
- Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL) → `M-0229`
- Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL) → `M-0230`
- Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL) → `M-0231`
- Combo K1: 200-day filter + RSI(2) dip entry + ATR trailing stop (BTC, ETH, SOL) → `M-0198`
- Combo K2: momentum ranking plus Fear and Greed gate (BTC, ETH, SOL) → `M-0199`
- Combo K3: funding extreme plus trend-down filter for shorts (price-only appendix, NOT EXECUTABLE BY the Owner) → `M-0200`
- Combo K4: cycle-phase weekly DCA plus dip boost (BTC) → `M-0201`
- Combo K5: Fear and Greed regime vs a plain 50-day trend (is the index adding anything?) → `M-0202`
- combo-v1 → `M-0226` (Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL))
- combo-v1 → `M-0227` (Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL))
- combo-v1 → `M-0228` (Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL))
- combo-v1 → `M-0229` (Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL))
- combo-v1 → `M-0230` (Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL))
- combo-v1 → `M-0231` (Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL))
- Common veto-filter clauses → `M-0105`
- common-veto-filter-clauses → `M-0105` (Common veto-filter clauses)
- conditional funding reversal → `M-0185` (Extreme negative funding, conditioned on the same day's direction (BTC, ETH, SOL))
- Connors RSI(2) → `M-0178` (RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL))
- COPP-M → `M-0253` (BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build))
- COPP-PF → `M-0253` (BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build))
- Coppock → `M-0253` (BK-23 COPP-M: Coppock curve on month-end closes with 2 x ATR stop, drawdown brake and 28-day cooldown (BTC, ETH one book; three-criteria build))
- core and satellite → `M-0160` (33% core hold, 67% traded (the Owner's 33% idea, version b))
- CORE50-QI015 → `M-0311` (CORE50-QI015: 50% stopped BTC/ETH core (3.0 x ATR(14) hard stop, weekly Sunday-close 200-day exit) plus 50% QI-015 weekly top-2 rotation sleeve with QI-015 stops, fixed sleeves, no cross-sleeve rebalance (BTC, ETH, SOL; BACKUP))
- CORE50-QI015: 50% stopped BTC/ETH core (3.0 x ATR(14) hard stop, weekly Sunday-close 200-day exit) plus 50% QI-015 weekly top-2 rotation sleeve with QI-015 stops, fixed sleeves, no cross-sleeve rebalance (BTC, ETH, SOL; BACKUP) → `M-0311`
- Cross-coin harmonic ranking → `M-0028`
- Cross-section momentum, weekly → `M-0012`
- Cross-sectional momentum (Batch 07, long only) → `M-0095`
- Crowd-euphoria veto → `M-0115`
- CVDD-lite → `M-0191` (Price-only cycle plan: weekly buys below the 200-week average, exit below the 50-week average once armed (CVDD-lite))
- CX-PHI-* → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- CX1 → `M-0226` (Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL))
- CX2 → `M-0227` (Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL))
- CX3 → `M-0228` (Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL))
- CX3-12H-DC110 (V-055): native 12h BTC/ETH/SOL 110-bar Donchian breakout / 40-bar low exit with 2x ATR(28) stop and 48h cooldown (3C-PRIORITY) → `M-0272`
- CX3-PIT-TOP5-BOOK (V-064): quarterly causal PIT Top-5 pooled CX3 55d Donchian breakout book (max 3 slots) with 2.5x ATR(14) stop (3C-PRIORITY) → `M-0271`
- CX4 → `M-0229` (Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL))
- CX5 → `M-0230` (Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL))
- CX6 → `M-0231` (Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL))
- Cycle-phase DCA filter → `M-0009`
- cycle-timed monthly buy → `M-0009` (Cycle-phase DCA filter)
- D1 → `M-0197` (Buy tranches when price is 20% or 30% below its all-time high (BTC, ETH, SOL))
- D2 → `M-0193` (Value averaging (buy more when behind a target path), buys only)
- D4 → `M-0194` (Volatility-adjusted DCA (buy size times 0.5 to 2.0 by volatility))
- D. Winter phi-market claims (Dec 3 review) → `M-0031`
- The Owner's 33% → `M-0154` (Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea))
- The Owner's 33% → `M-0157` (High-water-mark skim into cash (33% of each new gain))
- The Owner's 33% → `M-0159` (Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a))
- The Owner's 33% → `M-0160` (33% core hold, 67% traded (the Owner's 33% idea, version b))
- The Owner's 33% slice → `M-0158` (Partial take-profit (a third out at +50%), then trail the rest)
- The Owner's traded-slice sweep → `M-0161` (the Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe)
- The Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe → `M-0161`
- DBRB-EDGE-REBAL-4SLV (P-086): 4-sleeve 25% book of N-063, N-073, V-007, V-064 (BTC/ETH/SOL + PIT Top-5) (3C-PRIORITY) → `M-0284`
- DCA day-and-hour grid → `M-0008`
- DD-THROTTLE → `M-0227` (Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL))
- death cross → `M-0175` (Golden cross and death cross, 50-day over 200-day average (BTC, ETH))
- Dec 3 phi/fib → `M-0030` (Phi / Fibonacci levels (Dec 3 pre-registered test))
- decision tree → `M-0223` (Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD)
- Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD → `M-0223`
- degrees of trend → `M-0139` (Multi-timeframe and degrees of trend)
- Deribit snapshots → `M-0113` (BTC options risk-reversal)
- DESCRIPTIVE CLAIM TO CHECK: Fear and Greed X article "324 ways" with a leveraged $2.1M → `M-0207`
- DESCRIPTIVE CLAIM TO CHECK: halving window "$1,000 to $896K" on 3 trades → `M-0206`
- DESCRIPTIVE CLAIM TO CHECK: Pi Cycle Top "nailed every top to within days" → `M-0208`
- dip buy below ATH → `M-0197` (Buy tranches when price is 20% or 30% below its all-time high (BTC, ETH, SOL))
- directional movement index → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13) → `M-0221`
- DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15) → `M-0220`
- DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11) → `M-0219`
- DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7) → `M-0222`
- DMI → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- DMI-D-BTC → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- DMI-D-ETH → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- DMI-W-BTC → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- DMI-W-ETH → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- dollar index filter → `M-0213` (Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD)
- Donchian breakout, daily → `M-0144`
- double bottom → `M-0137` (Double tops and double bottoms)
- double top → `M-0137` (Double tops and double bottoms)
- Double tops and double bottoms → `M-0137`
- Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea) → `M-0154`
- Dow Theory confirmation (crypto analog) → `M-0125`
- dow-theory-confirmation → `M-0125` (Dow Theory confirmation (crypto analog))
- drawdown DCA → `M-0165` (BTC steady buying (DCA) after a 50, 60 and 70 percent drawdown, with a short-perp mirror)
- Dujava overnight MAX(10) → `M-0224` (Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH))
- DV-1d → `M-0045` (Volume divergence)
- DV-4h → `M-0045` (Volume divergence)
- DVRP-SEMI-VOL-GARCH (N-095): daily BTC/ETH/SOL downside-semivolatility (18% target, 30d) weekly-rebalanced sleeve above SMA200 with 15% drift band and 2.0x ATR(14) stop (STANDARD) → `M-0281`
- E1-EW2-MFI-CHAND (P-001): 50/50 equal-weight blend of sleeves N-063 and N-077 over BTC/ETH/SOL with coin-level netting (3C-PRIORITY) → `M-0287`
- E1-EW4-QUAD-ORTHO (P-007): 25% equal-weight blend of sleeves N-063, N-077, N-081, V-078 over BTC/ETH/SOL/LTC/LINK with coin-level netting of opposing sleeve targets before fees (3C-PRIORITY) → `M-0286`
- E2-VOTE3OF5-CROSS-BATCH (P-015): Cross-batch 3-of-5 consensus vote book (3C-PRIORITY) → `M-0285`
- E3-RORO-T3-VS-CHAND (P-021): Daily BTC/ETH/SOL regime router: 2-bar-confirmed 3-factor RoRo score gives 100% of the book to the N-074 (T3) sleeve at score 3, to the N-077 (Chandelier) sleeve at score 2, else cash (3C-PRIORITY) → `M-0282`
- E5-DD6-10-TWAP-BREADTH (P-049): 1/3-1/3-1/3 rotation book of sleeves V-052, V-007, N-081 over BTC/ETH/SOL/LTC/LINK (maker_mode side-cost adjustment as screened, no 4h tranche timing) wrapped in a book-level drawdown throttle: -6% halves risk, -10% pauses until shadow equity > its SMA20, then HWM reset (STANDARD) → `M-0283`
- Elliott Wave → `M-0033`
- EMA 20/50 crossover → `M-0143` (EMA fast/slow cross, daily (incl. EMA 20/50))
- EMA fast/slow cross, daily (incl. EMA 20/50) → `M-0143`
- ENS-CX3-T1-CORE (V-073): netted BTC SLR-T1 core + ETH/SOL CX3 55d Donchian breakout ensemble with 2.0x/2.5x ATR(14) stops (3C-PRIORITY) → `M-0270`
- ENS-R1-GARCH-FILTER (V-078): daily BTC/ETH/SOL top-1 20d momentum rotation with causal GARCH(1,1) 3-tier risk throttle, >100% cash brake, and 2x ATR(14) stop (STANDARD) → `M-0267`
- equity-curve throttle → `M-0227` (Combo CX2: strategy-equity drawdown throttle (half at 20/30%, cash at 35/50% drawdown of the parent) on R1-M20 and SMA200 (BTC, ETH, SOL))
- ETF flow timing → `M-0087`
- ETH exchange netflow → `M-0059` (Exchange net flows)
- ETH/BTC rotation → `M-0099`
- ETH/BTC rotation windows → `M-0204` (M-0099 variant set: other moving-average windows for ETH and SOL against BTC)
- ETH/BTC z-score → `M-0218` (Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10))
- ETH_20_100 → `M-0099` (ETH/BTC rotation)
- euphoria veto → `M-0115` (Crowd-euphoria veto)
- event_24h → `M-0098` (MSTR Monday purchase filing)
- every other Wednesday 13:00 UTC → `M-0007` (Random-day plan)
- Exchange and swap head-to-head → `M-0077`
- Exchange net flows → `M-0059`
- Extreme negative funding, conditioned on the same day's direction (BTC, ETH, SOL) → `M-0185`
- F-1d → `M-0036` (61.8% retracement bounce, daily)
- F-1w → `M-0037` (61.8% retracement bounce, weekly)
- F-4h → `M-0035` (61.8% retracement bounce, 4-hour)
- F1 depth logger → `M-0103` (Order-book depth veto)
- F2 → `M-0093` (Stablecoin supply growth)
- F2 filter (later prereg) → `M-0104` (BTC stablecoin-supply filter)
- F3 → `M-0184` (Funding extreme as a trim signal on a spot holding (BTC, ETH, SOL))
- F4 → `M-0185` (Extreme negative funding, conditioned on the same day's direction (BTC, ETH, SOL))
- failure swing → `M-0126` (Failure swings (price))
- Failure swings (price) → `M-0126`
- failure to reach channel → `M-0131` (Trend channels)
- fan lines → `M-0129` (Fan principle (third-line break))
- fan principle → `M-0129` (Fan principle (third-line break))
- Fan principle (third-line break) → `M-0129`
- FC cross-check → `M-0148` (Funding-carry train-block fast-check (cross-check, not official))
- FC widened → `M-0079` (Funding carry)
- FC-BE15 → `M-0079` (Funding carry)
- FC-BE30 → `M-0079` (Funding carry)
- FC-FASTCHECK → `M-0148` (Funding-carry train-block fast-check (cross-check, not official))
- FC-SIGN → `M-0079` (Funding carry)
- Fear & Greed extreme fear → `M-0096`
- Fear & Greed spread multiplier → `M-0117`
- Fear and Greed as a momentum gate (two-week momentum in greed, BTC in fear) → `M-0187`
- Fear and Greed regime hold → `M-0186` (Hold only while Fear and Greed is 50 or above (BTC, ETH, SOL))
- fee ranking → `M-0122` (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- fees-venues-subscriptions → `M-0076` (Kraken+ subscription vs fee venues for recurring buys)
- Fib retracement zone → `M-0133` (Fibonacci retracement zone (38/50/62))
- fib-kraken-alt-swings → `M-0038` (Fibonacci Kraken alt swings)
- Fibonacci day gaps 13/21/34/55 → `M-0010` (Fibonacci-gap DCA)
- Fibonacci Kraken alt swings → `M-0038`
- Fibonacci retracement zone (38/50/62) → `M-0133`
- Fibonacci time cycles → `M-0032`
- Fibonacci-gap DCA → `M-0010`
- first-day pop → `M-0090` (Upbit / Bithumb listings)
- fixed-mix rebalance → `M-0155` (Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33))
- fleet_loop :12 → `M-0106` (Paper fleet (12 hourly books))
- flush reversion → `M-0181` (Flush reversion: buy after a large one-day drop (5 to 12 percent))
- Flush reversion: buy after a large one-day drop (5 to 12 percent) → `M-0181`
- FM-CALM → `M-0082` (Four-mood regime switching)
- FM-CALM-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- FM-FULL → `M-0082` (Four-mood regime switching)
- FM-NERV → `M-0082` (Four-mood regime switching)
- FM-RANGE → `M-0082` (Four-mood regime switching)
- fng spread multiplier → `M-0117` (Fear & Greed spread multiplier)
- fng-spread-context → `M-0096` (Fear & Greed extreme fear)
- FOMC / CPI / NFP fade → `M-0089`
- FOMC / CPI / NFP no-entry window → `M-0088`
- forced-flow z → `M-0119` (Backup pulse scaled test (rush-order veto, forced-flow pause))
- Four-gate permutation harness (CB-5) → `M-0142`
- FOUR-MOOD → `M-0082` (Four-mood regime switching)
- Four-mood regime switching → `M-0082`
- FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) → `M-0150`
- FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) → `M-0149`
- FractalWave forecast pilot → `M-0120` (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- FractalWave-length cycle windows → `M-0027`
- fresh-token AUC unique buyers → `M-0051` (Unique-wallet growth)
- fresh-wallet → `M-0070` (Fresh-wallet alerts)
- Fresh-wallet alerts → `M-0070`
- funded just before launch → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- Funding carry → `M-0079`
- Funding extreme as a trim signal on a spot holding (BTC, ETH, SOL) → `M-0184`
- funding short with trend filter → `M-0200` (Combo K3: funding extreme plus trend-down filter for shorts (price-only appendix, NOT EXECUTABLE BY the Owner))
- FUNDING-CARRY → `M-0079` (Funding carry)
- Funding-carry train-block fast-check (cross-check, not official) → `M-0148`
- Funding-rate windows → `M-0086`
- Funding-source tracing → `M-0063`
- G3 → `M-0186` (Hold only while Fear and Greed is 50 or above (BTC, ETH, SOL))
- G4 → `M-0187` (Fear and Greed as a momentum gate (two-week momentum in greed, BTC in fear))
- Gap regularity (clockwork flag) → `M-0047`
- gap-fill → `M-0085` (CME weekend gap)
- GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6) → `M-0217`
- GARCH pause → `M-0217` (GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6))
- gated inverse-vol rotation → `M-0229` (Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL))
- GBDT → `M-0220` (DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15))
- GECKO → `M-0105` (Common veto-filter clauses)
- golden cross → `M-0175` (Golden cross and death cross, 50-day over 200-day average (BTC, ETH))
- Golden cross and death cross, 50-day over 200-day average (BTC, ETH) → `M-0175`
- golden pocket → `M-0150` (FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist))
- Google Trends attention shock → `M-0111`
- google-trends → `M-0111` (Google Trends attention shock)
- Gould speed resistance → `M-0134` (Speed resistance lines)
- gradient boosting → `M-0223` (Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD)
- grok-smart-wallet-hype-posts → `M-0072` (X 'Grok + smart wallets' posts)
- gross vs net by regime → `M-0121` (Results by market condition (rising / sideways / falling and calendar eras))
- Gross-positive six vs recurring controls (GROSS-SIX) → `M-0124`
- GROSS-SIX → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- GROSS-SIX vs CONTROLS → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- HA-W → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- halving ladder → `M-0166` (BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys)
- halving window → `M-0188` (Halving-window hold on BTC (in N months before a halving, out M months after))
- Halving-window hold on BTC (in N months before a halving, out M months after) → `M-0188`
- HAR-RV vol target → `M-0217` (GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6))
- harvest gains → `M-0157` (High-water-mark skim into cash (33% of each new gain))
- Hash ribbons (miner stress) → `M-0101`
- HAW-BTC → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- HAW-ETH → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- HAW-SOL → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- Hawkes intensity / bursts → `M-0050`
- Hawkes order flow → `M-0221` (DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13))
- head-to-head venues → `M-0077` (Exchange and swap head-to-head)
- heatmap picks → `M-0008` (DCA day-and-hour grid)
- HEDGE → `M-0080` (Hedging a holding)
- Hedging a holding → `M-0080`
- Heikin-Ashi → `M-0254` (BK-24 HA-W: weekly Heikin-Ashi colour (two green in, one red out) with 2 x ATR stop (BTC, ETH, SOL))
- HF-MULTIHORIZON → `M-0171` (Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg))
- HF-P → `M-0169` (P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- HF-REGIME → `M-0170` (Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg))
- HF-TREND28-5 → `M-0172` (28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg))
- HF-TREND28-5 + stop → `M-0240` (SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled))
- HF-V5 → `M-0167` (V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg))
- HF-VS → `M-0168` (VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- HG-FF → `M-0080` (Hedging a holding)
- HG-NF → `M-0080` (Hedging a holding)
- hidden Markov regime gate → `M-0216` (HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8))
- High-water-mark skim into cash (33% of each new gain) → `M-0157`
- HL top traders → `M-0061` (Hyperliquid top traders)
- HL whale → `M-0061` (Hyperliquid top traders)
- HMM bull/bear label → `M-0216` (HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8))
- HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8) → `M-0216`
- Hold only while Fear and Greed is 50 or above (BTC, ETH, SOL) → `M-0186`
- Hour-of-day / sessions → `M-0083`
- Hour-of-day directional entry → `M-0084`
- house money → `M-0153` (House-money principal skim (take the starting $1,000 out at 2x))
- House-money principal skim (take the starting $1,000 out at 2x) → `M-0153`
- hype flag → `M-0206` (DESCRIPTIVE CLAIM TO CHECK: halving window "$1,000 to $896K" on 3 trades)
- hype flag → `M-0207` (DESCRIPTIVE CLAIM TO CHECK: Fear and Greed X article "324 ways" with a leveraged $2.1M)
- hype flag → `M-0208` (DESCRIPTIVE CLAIM TO CHECK: Pi Cycle Top "nailed every top to within days")
- Hyperliquid top traders → `M-0061`
- ICH-D-BTC → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- ICH-D-ETH → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- ICH-W-BTC → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- ICH-W-ETH → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- Ichimoku → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- Ichimoku Kinko Hyo → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- index momentum gate → `M-0187` (Fear and Greed as a momentum gate (two-week momentum in greed, BTC in fear))
- index vs SMA50 test → `M-0202` (Combo K5: Fear and Greed regime vs a plain 50-day trend (is the index adding anything?))
- infinite return → `M-0153` (House-money principal skim (take the starting $1,000 out at 2x))
- internal trendline → `M-0135` (Internal trendlines)
- Internal trendlines → `M-0135`
- inverse-vol basket → `M-0214` (Inverse-volatility weighting of the BTC/ETH/SOL basket, monthly rebalance)
- Inverse-volatility weighting of the BTC/ETH/SOL basket, monthly rebalance → `M-0214`
- J1K1 → `M-0095` (Cross-sectional momentum (Batch 07, long only))
- J2K2 → `M-0095` (Cross-sectional momentum (Batch 07, long only))
- Jittered bot simulation → `M-0055`
- K1 → `M-0198` (Combo K1: 200-day filter + RSI(2) dip entry + ATR trailing stop (BTC, ETH, SOL))
- K2 → `M-0199` (Combo K2: momentum ranking plus Fear and Greed gate (BTC, ETH, SOL))
- K2 windows → `M-0088` (FOMC / CPI / NFP no-entry window)
- K3 → `M-0200` (Combo K3: funding extreme plus trend-down filter for shorts (price-only appendix, NOT EXECUTABLE BY the Owner))
- K4 → `M-0201` (Combo K4: cycle-phase weekly DCA plus dip boost (BTC))
- K5 → `M-0202` (Combo K5: Fear and Greed regime vs a plain 50-day trend (is the index adding anything?))
- Kalman → `M-0219` (DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11))
- KAMA → `M-0235` (BK-01: Kaufman adaptive moving average KAMA(10,2,30) long/flat, with and without a 5-bar slope filter (BTC, ETH, SOL))
- keep a third permanently → `M-0160` (33% core hold, 67% traded (the Owner's 33% idea, version b))
- Keltner → `M-0177` (Keltner channel breakout (20-bar EMA plus or minus 2 ATR), daily or 4h)
- Keltner channel breakout (20-bar EMA plus or minus 2 ATR), daily or 4h → `M-0177`
- key reversal day → `M-0136` (Reversal days and selling climaxes)
- Korean listings → `M-0090` (Upbit / Bithumb listings)
- Kraken taker imbalance on BTC/ETH/SOL → `M-0057`
- Kraken+ study → `M-0076` (Kraken+ subscription vs fee venues for recurring buys)
- Kraken+ subscription vs fee venues for recurring buys → `M-0076`
- Kraken+ vs Coinbase One vs Cash App → `M-0122` (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- labeled-wallet bait → `M-0068` (Labeled-wallet bait and frontrunning)
- Labeled-wallet bait and frontrunning → `M-0068`
- LAD-R1 → `M-0263` (LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP))
- LAD-R1-K10 → `M-0263` (LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP))
- LAD-R1-K20 → `M-0263` (LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP))
- LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP) → `M-0263`
- LAD-T1 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- LAD-T1-BTC-K10 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- LAD-T1-BTC-K20 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- LAD-T1-ETH-K10 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- LAD-T1-ETH-K20 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP) → `M-0264`
- Launch-bundle screen → `M-0067`
- launch-bundle-cluster-screen → `M-0067` (Launch-bundle screen)
- Leader rotation among BTC, ETH and SOL with a 50-day trend gate and 2-point band → `M-0196`
- Lengthening gaps = fading → `M-0049`
- lengthening-gaps fading (taker flow) → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- LightGBM → `M-0223` (Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD)
- lineage_graveyard → `M-0066` (Rug-dev graveyard)
- linear regression → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- Linked-articles claims audit (13 items) → `M-0107`
- Liquidation proxy (SOL) → `M-0100`
- listing-announcements → `M-0112` (US-exchange listing announcements)
- live mid-quote logger → `M-0119` (Backup pulse scaled test (rush-order veto, forced-flow pause))
- log-scale trendline → `M-0141` (Logarithmic-scale trendlines)
- Logarithmic-scale trendlines → `M-0141`
- logistic regression → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- Low-fee 1-minute scalping → `M-0075`
- lowfee-scalping → `M-0075` (Low-fee 1-minute scalping)
- LR-DMI → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build) → `M-0259`
- LR-ICH → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build) → `M-0258`
- LR-MRB → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- LR-MRB-BTC → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- LR-MRB-ETH → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- LR-MRB-SOL → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL) → `M-0256`
- LR-OBV → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH) → `M-0260`
- LR-SQZ → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- LR-SQZ-BTC → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- LR-SQZ-ETH → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- LR-SQZ-SOL → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL) → `M-0257`
- lr3c-v1 → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- lr3c-v1 → `M-0257` (LR-SQZ: Bollinger bandwidth squeeze (180-bar low), then a close above the squeeze range and upper band, stop at the squeeze low or 3 x ATR, chandelier trail, 90-bar time stop (BTC, ETH, SOL))
- lr3t-v1 → `M-0258` (LR-ICH: Ichimoku cloud long-only (Tenkan/Kijun cross with the close above the displaced cloud, exit below Kijun, fixed 2.5 x ATR stop daily or 2 x weekly ATR stop), 0.5% risk, daily and weekly (BTC, ETH; three-criteria build))
- lr3t-v1 → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- lr3t-v1 → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- LSTM → `M-0220` (DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15))
- lump versus split buys → `M-0166` (BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys)
- Lump-sum buy-and-hold → `M-0003`
- M-0011 variant set: slower bars (4h and 1d) on BTC, ETH and SOL → `M-0203`
- M-0011-B1 → `M-0203` (M-0011 variant set: slower bars (4h and 1d) on BTC, ETH and SOL)
- M-0017 variant set: longer look-backs, restricted to BTC, ETH and SOL → `M-0205`
- M-0017-B1 → `M-0205` (M-0017 variant set: longer look-backs, restricted to BTC, ETH and SOL)
- M-0099 variant set: other moving-average windows for ETH and SOL against BTC → `M-0204`
- M-0099-B1 → `M-0204` (M-0099 variant set: other moving-average windows for ETH and SOL against BTC)
- M-xxxx-T1 → `M-0151` (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- M-xxxx-T2 → `M-0151` (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- M1 → `M-0001` (Monthly on the 1st)
- M2 → `M-0002` (1st and 15th)
- MACRO → `M-0105` (Common veto-filter clauses)
- macro no-entry → `M-0088` (FOMC / CPI / NFP no-entry window)
- macro risk-off filter → `M-0213` (Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD)
- macro-fomc-cpi-nfp fade → `M-0089` (FOMC / CPI / NFP fade)
- market making → `M-0221` (DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13))
- market-regimes → `M-0121` (Results by market condition (rising / sideways / falling and calendar eras))
- Masters / neurotrader888 permutation stack → `M-0142` (Four-gate permutation harness (CB-5))
- MAX30 → `M-0245` (BK-09: MAX-day (lottery) ranking, weekly rotation with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- Mayer Multiple → `M-0190` (Mayer Multiple (price over 200-day average): buy below 1.0, trim above 2.4)
- Mayer Multiple (price over 200-day average): buy below 1.0, trim above 2.4 → `M-0190`
- Mayer phase DCA → `M-0201` (Combo K4: cycle-phase weekly DCA plus dip boost (BTC))
- MCPT harness → `M-0142` (Four-gate permutation harness (CB-5))
- MH-F → `M-0171` (Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg))
- MH-S → `M-0171` (Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg))
- Mixer / bridge hops → `M-0064`
- MKT-REGIME BTC master label → `M-0244` (MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL))
- MKT-REGIME reduced exposure → `M-0243` (MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL))
- MKT-REGIME trend plus range → `M-0242` (MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL))
- MKT-REGIME trend-only → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- mkt-regime-v1 → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- ML-TREE → `M-0223` (Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD)
- MLB-TOP2 → `M-0309` (MLB-TOP2: QI-079 chassis ranked by the average of 20-, 60- and 90-day returns)
- MLB-TOP2: QI-079 chassis ranked by the average of 20-, 60- and 90-day returns → `M-0309`
- MLT-RIB → `M-0310` (MLT-RIB: QJ-477 ribbon entry confirmed by at least 2 of 3 positive 20/60/90-day returns, QI-050 stops)
- MLT-RIB: QJ-477 ribbon entry confirmed by at least 2 of 3 positive 20/60/90-day returns, QI-050 stops → `M-0310`
- momentum rank with index gate → `M-0199` (Combo K2: momentum ranking plus Fear and Greed gate (BTC, ETH, SOL))
- Monday long → `M-0192` (Turn-of-month and Monday long (BTC, ETH, SOL))
- Month-of-year seasonality (hold only in pre-declared strong months, e.g. Q4) (BTC, ETH, SOL) → `M-0210`
- Monthly on the 1st → `M-0001`
- monthly range breakout → `M-0256` (LR-MRB: prior-calendar-month high breakout, daily close, 3 x ATR stop ratcheted to the prior-month low, 0.5% risk (BTC, ETH, SOL))
- mood switch → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- most harmonic ranking → `M-0028` (Cross-coin harmonic ranking)
- moving-average cross → `M-0143` (EMA fast/slow cross, daily (incl. EMA 20/50))
- MR-A → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- MR-A-BTC → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- MR-A-ETH → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- MR-A-SOL → `M-0241` (MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL))
- MR-A: weekly market-type switch, trend leg only when Rising (cash when Sideways or Falling), 3 x ATR trailing stop, 0.5% risk (BTC, ETH, SOL) → `M-0241`
- MR-B → `M-0242` (MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL))
- MR-B-BTC → `M-0242` (MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL))
- MR-B-ETH → `M-0242` (MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL))
- MR-B-SOL → `M-0242` (MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL))
- MR-B: weekly market-type switch with a trend leg when Rising and a Bollinger (20, 2.0) dip leg with a 2 x ATR stop when Sideways, cash when Falling (BTC, ETH, SOL) → `M-0242`
- MR-C → `M-0243` (MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL))
- MR-C-BE → `M-0243` (MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL))
- MR-C-BES → `M-0243` (MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL))
- MR-C: pooled weekly market-type book with two-week label confirmation, full size when Rising, half size when Sideways above the 200-day average, cash when Falling (BTC+ETH; BTC+ETH+SOL) → `M-0243`
- MR-D → `M-0244` (MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL))
- MR-D-ETH → `M-0244` (MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL))
- MR-D-SOL → `M-0244` (MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL))
- MR-D: BTC's weekly market-type label as the market type for ETH and SOL, trend leg only when BTC is Rising, 3 x ATR trailing stop, 0.5% risk (ETH, SOL) → `M-0244`
- MR1 → `M-0178` (RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL))
- MR3 → `M-0179` (Bollinger band reversion: buy a close below the lower band, exit at the middle band)
- MR4 → `M-0180` (Bollinger band breakout (trade with the band) with a 2 ATR stop, daily or 4h)
- MR6 → `M-0181` (Flush reversion: buy after a large one-day drop (5 to 12 percent))
- MR7 → `M-0182` (VWAP reversion (1h, session VWAP))
- MR8 → `M-0183` (Stochastic oscillator 20/80, daily)
- MSA → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- MSB → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- MSTR Monday purchase filing → `M-0098`
- multi-horizon agreement → `M-0171` (Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg))
- Multi-horizon agreement count (30/90/365), slow as published and fast scaled down (DRAFT prereg) → `M-0171`
- Multi-timeframe and degrees of trend → `M-0139`
- multi-timeframe trend → `M-0139` (Multi-timeframe and degrees of trend)
- MVRV / NUPL valuation bands, BTC only (Explore21 MVRV data, CC BY 4.0) → `M-0212`
- MVRV bands → `M-0212` (MVRV / NUPL valuation bands, BTC only (Explore21 MVRV data, CC BY 4.0))
- N-day high/low breakout → `M-0144` (Donchian breakout, daily)
- Nasdaq filter → `M-0213` (Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD)
- Nasdaq or DXY risk-off filter as a hold/flat gate (BTC, ETH, SOL) - HELD → `M-0213`
- NEAR365 → `M-0233` (BK-03: nearness to the 365-day high (weekly top-1 and daily per coin) (BTC, ETH, SOL))
- neckline close → `M-0137` (Double tops and double bottoms)
- Nested phi cycles on several timeframes → `M-0025`
- neural net → `M-0220` (DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15))
- nonfailure swing bottom → `M-0126` (Failure swings (price))
- NUPL bands → `M-0212` (MVRV / NUPL valuation bands, BTC only (Explore21 MVRV data, CC BY 4.0))
- OBV → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- OBV(20) trend → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- OBV-D-BTC → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- OBV-D-ETH → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- on-balance volume → `M-0260` (LR-OBV: on-balance-volume trend filter (OBV crosses above its 20-bar average with the close above SMA50, exit below SMA50), 3 x ATR stop, 0.5% risk, daily (BTC, ETH))
- one-third out → `M-0158` (Partial take-profit (a third out at +50%), then trail the rest)
- one-third retracement → `M-0132` (Classic percentage retracements (1/3, 1/2, 2/3))
- one-third traded two-thirds safe → `M-0161` (the Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe)
- open interest confirmation → `M-0140` (Volume and open-interest confirmation)
- Order-book depth veto → `M-0103`
- Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10) → `M-0218`
- OU ratio reversion → `M-0218` (Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10))
- overnight session hold → `M-0224` (Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH))
- P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg) → `M-0169`
- P&F → `M-0138` (Point-and-figure signals)
- P-1d → `M-0041` (Volume-and-range burst, daily)
- P-1d long-short timing draft → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg) → `M-0164`
- P-4h → `M-0040` (Volume-and-range burst, 4-hour)
- P-F-A → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-F-B → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-T-A → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-T-B → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-T-C → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-T-D → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-T-E → `M-0164` (P-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- P-veto → `M-0042` (Pulse as a skip filter on S1)
- Paper fleet (12 hourly books) → `M-0106`
- paper-fleet → `M-0106` (Paper fleet (12 hourly books))
- Parabolic SAR → `M-0252` (BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- Partial take-profit (a third out at +50%), then trail the rest → `M-0158`
- PATTERNPLUS → `M-0105` (Common veto-filter clauses)
- PCA factors → `M-0219` (DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11))
- PH-1 → `M-0169` (P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- PH-2 → `M-0169` (P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- PH-3 → `M-0169` (P higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- Phi / Fibonacci levels (Dec 3 pre-registered test) → `M-0030`
- Phi flag plus 0.618 / 1.618 price levels → `M-0024`
- Phi spacing between swings → `M-0023`
- phi-coherence-fft → `M-0034` (Winter FFT phi-coherence)
- PHI-CONF-4h → `M-0024` (Phi flag plus 0.618 / 1.618 price levels)
- PHI-CONFLUENCE → `M-0024` (Phi flag plus 0.618 / 1.618 price levels)
- phi-crypto-test → `M-0030` (Phi / Fibonacci levels (Dec 3 pre-registered test))
- phi-damped compression → `M-0029` (Shrinking-swing compression)
- phi-d-winter-golden-ratio-markets → `M-0031` (D. Winter phi-market claims (Dec 3 review))
- phi-elliott-wave → `M-0033` (Elliott Wave)
- phi-fibonacci-time-cycles → `M-0032` (Fibonacci time cycles)
- PHI-NEST → `M-0025` (Nested phi cycles on several timeframes)
- PHI-NEST-4h → `M-0025` (Nested phi cycles on several timeframes)
- PHI-NEST-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- phi-round-numbers-self-fulfilling → `M-0039` (Round-number levels)
- PHI-SWING → `M-0023` (Phi spacing between swings)
- PHI-SWING-4h-S → `M-0023` (Phi spacing between swings)
- PHI-SWING-4h-ST → `M-0023` (Phi spacing between swings)
- PHI-SWING-4h-T → `M-0023` (Phi spacing between swings)
- PHI-TIME → `M-0022` (Turns at phi-spaced times)
- PHI-TIME-1d → `M-0022` (Turns at phi-spaced times)
- PHI-TIME-4h → `M-0022` (Turns at phi-spaced times)
- Pi Cycle Top → `M-0189` (Pi Cycle Top (111-day average over twice the 350-day average) as a sell-to-cash signal)
- Pi Cycle Top (111-day average over twice the 350-day average) as a sell-to-cash signal → `M-0189`
- point and figure → `M-0138` (Point-and-figure signals)
- Point-and-figure signals → `M-0138`
- Polymarket / Kalshi crypto bets → `M-0081` (Prediction markets (crypto forward))
- polymarket lead-lag → `M-0116` (Polymarket odds lead-lag)
- Polymarket odds lead-lag → `M-0116`
- Popular timing, every other Friday 1 AM MT → `M-0004`
- Popular timing, every other Friday 8:00 UTC → `M-0005`
- Prediction markets (crypto forward) → `M-0081`
- prediction-markets-crypto-forward → `M-0081` (Prediction markets (crypto forward))
- PREREG-CB23-WIDENING → `M-0152` (CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries))
- PREREG-TV → `M-0151` (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- price channel → `M-0131` (Trend channels)
- Price-only cycle plan: weekly buys below the 200-week average, exit below the 50-week average once armed (CVDD-lite) → `M-0191`
- PS-BAND → `M-0156` (Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33))
- PS-CAL → `M-0155` (Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33))
- PS-CORE33 → `M-0160` (33% core hold, 67% traded (the Owner's 33% idea, version b))
- PS-HOUSE → `M-0153` (House-money principal skim (take the starting $1,000 out at 2x))
- PS-HWM33 → `M-0157` (High-water-mark skim into cash (33% of each new gain))
- PS-PARTIAL-TRAIL → `M-0158` (Partial take-profit (a third out at +50%), then trail the rest)
- PS-SAVE33 → `M-0159` (Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a))
- PS-SLICE-SWEEP → `M-0161` (the Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe)
- PS-SLICE33 → `M-0154` (Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea))
- PSAR-W → `M-0252` (BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- PSARW-PF → `M-0252` (BK-22 PSAR-W: weekly Parabolic SAR with the SAR as trailing stop (restarted at fill) plus 2 x ATR floor, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- PTF-S1 → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- PTF-S3A → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- PULLBACK → `M-0230` (Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL))
- Pulse as a skip filter on S1 → `M-0042`
- Pulse Desk demo → `M-0053` (8no0x8 Pulse Desk demo)
- pulse sample run → `M-0118` (Backup pulse sample run (what a pulse looks like on public trades))
- Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) → `M-0146`
- pulse unique-wallets concentration → `M-0052` (Wallet concentration)
- Pulse veto baseline (Dec 3 folder) → `M-0056`
- PULSE-DIVERGE → `M-0045` (Volume divergence)
- pulse-hawkes-intensity → `M-0050` (Hawkes intensity / bursts)
- pulse-inter-trade-gaps → `M-0047` (Gap regularity (clockwork flag))
- pulse-jittered-bot-sim → `M-0055` (Jittered bot simulation)
- pulse-lengthening-gaps-fading → `M-0049` (Lengthening gaps = fading)
- pulse-majors-clockwork-hawkes → `M-0050` (Hawkes intensity / bursts)
- PULSE-QUIETLOUD → `M-0044` (Quiet then loud)
- PULSE-TAKER → `M-0046` (Coinbase taker buy/sell imbalance)
- pulse-taker-flow → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- pulse-unique-wallets → `M-0051` (Unique-wallet growth)
- pulse-veto-baseline → `M-0056` (Pulse veto baseline (Dec 3 folder))
- PULSE-VOLSPIKE → `M-0043` (Volume spike while price holds)
- pulse_fade → `M-0049` (Lengthening gaps = fading)
- pulse_veto paper book → `M-0047` (Gap regularity (clockwork flag))
- pump-group avoid list → `M-0071` (Pump-group copying)
- Pump-group copying → `M-0071`
- pump-pattern-veto-coinbase → `M-0071` (Pump-group copying)
- PV-070 → `M-0300` (PV-070: weekly top-2 rotation, BTC/ETH/SOL, 20-day momentum, SMA50 gate, 3 ATR hard stop, 5.25 ATR trail)
- PV-070: weekly top-2 rotation, BTC/ETH/SOL, 20-day momentum, SMA50 gate, 3 ATR hard stop, 5.25 ATR trail → `M-0300`
- QI-015 → `M-0303` (QI-015: PV-064 chassis, breadth and EMA20 slope filters, 2.75 ATR hard stop, 3.75 ATR trail, +5% gain-lock after +15%)
- QI-015: PV-064 chassis, breadth and EMA20 slope filters, 2.75 ATR hard stop, 3.75 ATR trail, +5% gain-lock after +15% → `M-0303`
- QI-050 → `M-0302` (QI-050: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 2.75 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR)
- QI-050: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 2.75 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR → `M-0302`
- QI-079 → `M-0301` (QI-079: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 5-point band, 2 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR)
- QI-079: PV-070 chassis with BTC SMA50 confirmation for ETH/SOL, 5-point band, 2 ATR hard stop, 5.25 ATR trail, breakeven after +4 ATR → `M-0301`
- QI015-FF10 → `M-0312` (QI015-FF10: QI-015 weekly top-2 rotation with fixed-fractional sizing of 1.0% of equity to the 2.75 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP, THREE-CRITERIA design))
- QI015-FF10: QI-015 weekly top-2 rotation with fixed-fractional sizing of 1.0% of equity to the 2.75 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP, THREE-CRITERIA design) → `M-0312`
- QI015-VT40 → `M-0314` (QI015-VT40: QI-015 weekly top-2 rotation scaled to a 40% annualized 30-day volatility target, cap 1.00, resized only on a change above 10 percentage points, QI-015 stops kept (BTC, ETH, SOL; BACKUP))
- QI015-VT40: QI-015 weekly top-2 rotation scaled to a 40% annualized 30-day volatility target, cap 1.00, resized only on a change above 10 percentage points, QI-015 stops kept (BTC, ETH, SOL; BACKUP) → `M-0314`
- QI079-FF05 → `M-0313` (QI079-FF05: QI-079 weekly top-2 rotation with fixed-fractional sizing of 0.5% of equity to the 2.00 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP))
- QI079-FF05: QI-079 weekly top-2 rotation with fixed-fractional sizing of 0.5% of equity to the 2.00 ATR hard stop, fee-inclusive, capped at slot size and gross 1.00 (BTC, ETH, SOL; BACKUP) → `M-0313`
- QJ-353 → `M-0306` (QJ-353: daily MACD(12,26,9) cross above SMA50 with BTC SMA200 filter, BTC/ETH/SOL/LTC/LINK)
- QJ-353: daily MACD(12,26,9) cross above SMA50 with BTC SMA200 filter, BTC/ETH/SOL/LTC/LINK → `M-0306`
- QJ-477 → `M-0304` (QJ-477: daily EMA 10/20/50/100 ribbon alignment, BTC/ETH/SOL, BTC SMA100 and volume filters)
- QJ-477: daily EMA 10/20/50/100 ribbon alignment, BTC/ETH/SOL, BTC SMA100 and volume filters → `M-0304`
- QJ-480 → `M-0305` (QJ-480: daily ribbon alignment, BTC/ETH/SOL/LTC)
- QJ-480: daily ribbon alignment, BTC/ETH/SOL/LTC → `M-0305`
- QK-008 → `M-0307` (QK-008: QJ-477 ribbon entry with QI-050 stop package)
- QK-008: QJ-477 ribbon entry with QI-050 stop package → `M-0307`
- QK-090 → `M-0308` (QK-090: QK-008 with cap of 1 entry per coin per 30 days)
- QK-090: QK-008 with cap of 1 entry per coin per 30 days → `M-0308`
- QL-1d → `M-0044` (Quiet then loud)
- QL-4h → `M-0044` (Quiet then loud)
- quantile regression → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- Quiet then loud → `M-0044`
- Quiet-vol 4h breakout → `M-0092`
- quiet-vol-breakout → `M-0092` (Quiet-vol 4h breakout)
- R1 → `M-0196` (Leader rotation among BTC, ETH and SOL with a 50-day trend gate and 2-point band)
- R1 + stop → `M-0239` (SLR-R1-M20: R1 leader rotation (20-day momentum, 50-day trend gate) with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- r1 Kalman → `M-0075` (Low-fee 1-minute scalping)
- R1-M20 + VOL-GARCH → `M-0226` (Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL))
- R15-HMM → `M-0216` (HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8))
- R15-OU → `M-0218` (Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10))
- R15-VOL → `M-0217` (GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6))
- R1W → `M-0237` (BK-12: distance from the 1-week high, weekly long/cash (BTC, ETH, SOL))
- R90+VOL → `M-0246` (BK-15: volume-confirmed slow momentum, weekly, with stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL; three-criteria build))
- ragged gaps → `M-0048` (Ragged gaps as 'human')
- Ragged gaps as 'human' → `M-0048`
- Random-day plan → `M-0007`
- REBAL-THIRDS → `M-0234` (BK-16: equal-thirds BTC, ETH, SOL rebalancing (drift vs monthly vs 10-point band))
- REG-3FACTOR-RORO-COMP (N-049): daily BTC/ETH/SOL 3-factor Risk-On/Risk-Off composite (BTC>SMA150, 27-coin PIT breadth_50>50%, BTC RV20<90th pct) with 2.0x ATR(14) stop (STANDARD) → `M-0280`
- regime breakdown → `M-0121` (Results by market condition (rising / sideways / falling and calendar eras))
- regime-switching timing → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- Results by market condition (rising / sideways / falling and calendar eras) → `M-0121`
- reversal day → `M-0136` (Reversal days and selling climaxes)
- Reversal days and selling climaxes → `M-0136`
- RF-HOLD → `M-0082` (Four-mood regime switching)
- RG-1 → `M-0170` (Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg))
- RG-2 → `M-0170` (Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg))
- RG-3 → `M-0170` (Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg))
- ribbon_H90 → `M-0101` (Hash ribbons (miner stress))
- risk ladder R1 → `M-0263` (LAD-R1: SLR-R1-M20 risk-sizing ladder at 1% and 2% risk per trade (0.5% rung = M-0239 comparator) (BACKUP))
- risk ladder T1 → `M-0264` (LAD-T1: SLR-T1 (200-day long/flat, 2 x ATR stop) risk-sizing ladder at 1% and 2% risk per trade, BTC and ETH (0.5% rung = M-0238 comparator) (BACKUP))
- risk-parity-style weights → `M-0214` (Inverse-volatility weighting of the BTC/ETH/SOL basket, monthly rebalance)
- risk-reversal → `M-0113` (BTC options risk-reversal)
- role reversal → `M-0127` (Support and resistance with role reversal)
- ROT-IV200 → `M-0229` (Combo CX4: weekly top-two momentum rotation with a 200-day cash gate and inverse-volatility weights (BTC, ETH, SOL))
- ROT-VT → `M-0226` (Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL))
- rotation RC → `M-0239` (SLR-R1-M20: R1 leader rotation (20-day momentum, 50-day trend gate) with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- Round 2 Winter phi → `M-0019` (Winter phi on 4-hour bars)
- round-2 B1 (whales) → `M-0057` (Kraken taker imbalance on BTC/ETH/SOL)
- round-2 B3 → `M-0058` (Smart-wallet filter)
- Round-number levels → `M-0039`
- round-number-levels → `M-0039` (Round-number levels)
- round_number_osler → `M-0039` (Round-number levels)
- RS-MOOD → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- RS-ONIGHT → `M-0224` (Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH))
- RS1 → `M-0224` (Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH))
- RS4 → `M-0225` (Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL))
- RSI(2) dip buy (Connors), with and without the 200-day filter (BTC, ETH, SOL) → `M-0178`
- rug-deployer-graveyard → `M-0066` (Rug-dev graveyard)
- Rug-dev graveyard → `M-0066`
- rug-dev veto → `M-0066` (Rug-dev graveyard)
- rush-order burst → `M-0054` (Rush-order burst veto)
- Rush-order burst veto → `M-0054`
- rush-order z → `M-0119` (Backup pulse scaled test (rush-order veto, forced-flow pause))
- RV1 → `M-0216` (HMM regime gate (K=2 and K=3 states) on BTC, ETH, SOL, long or cash (RetroValix model 8))
- RV2 → `M-0217` (GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6))
- RV3 → `M-0218` (Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10))
- RV4 → `M-0219` (DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11))
- RV5 → `M-0220` (DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15))
- RV6 → `M-0221` (DISPLAY ONLY: Avellaneda-Stoikov market making and Hawkes order-flow processes (RetroValix models 12 and 13))
- RV7 → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- S/R role reversal → `M-0127` (Support and resistance with role reversal)
- S1 → `M-0011` (Trend-and-momentum, long and short)
- S1 short-only → `M-0013`
- S1 slower bars → `M-0203` (M-0011 variant set: slower bars (4h and 1d) on BTC, ETH and SOL)
- S1+RF → `M-0082` (Four-mood regime switching)
- S1, fee cap → `M-0016`
- S1, skip small targets → `M-0014`
- S1, wider target, longer hold → `M-0015`
- S1-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- S2 → `M-0012` (Cross-section momentum, weekly)
- S2 look-backs → `M-0205` (M-0017 variant set: longer look-backs, restricted to BTC, ETH and SOL)
- S2+RF → `M-0082` (Four-mood regime switching)
- S2, ranked every other Sunday → `M-0017`
- S2-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- SA-F-* → `M-0078` (Shorts allowed (existing rules with shorts))
- SA-FM-FULL → `M-0078` (Shorts allowed (existing rules with shorts))
- SA-P-* → `M-0078` (Shorts allowed (existing rules with shorts))
- SA-S1 → `M-0078` (Shorts allowed (existing rules with shorts))
- SA-V1–V6 → `M-0078` (Shorts allowed (existing rules with shorts))
- SA-W-* → `M-0078` (Shorts allowed (existing rules with shorts))
- same-size rhythm → `M-0118` (Backup pulse sample run (what a pulse looks like on public trades))
- Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a) → `M-0159`
- save a third of every win → `M-0159` (Save 33% of each win into a never-sold bag (the Owner's 33% idea, version a))
- scale out then trail → `M-0158` (Partial take-profit (a third out at +50%), then trail the rest)
- scikit-learn → `M-0223` (Decision-tree / gradient-boosting walk-forward screen (LightGBM or scikit-learn, BTC/ETH/SOL) - HELD)
- sell a slice when it doubles → `M-0154` (Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea))
- selling climax → `M-0136` (Reversal days and selling climaxes)
- semi-log trendline → `M-0141` (Logarithmic-scale trendlines)
- Shannon's demon with bands → `M-0156` (Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33))
- Shannon's demon, monthly → `M-0155` (Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33))
- short 9-19 day cycle windows → `M-0027` (FractalWave-length cycle windows)
- SHORT-ALLOWED → `M-0078` (Shorts allowed (existing rules with shorts))
- Short-only plus skip small targets → `M-0018`
- short-term-holder cost basis → `M-0114` (STH cost-basis (Glassnode))
- Shorts allowed (existing rules with shorts) → `M-0078`
- Shrinking-swing compression → `M-0029`
- SKEW60 → `M-0248` (BK-04-B: 60-day realised-skewness regime above SMA200, daily, with 2 x ATR stop (BTC, ETH, SOL))
- skim above the high-water mark → `M-0157` (High-water-mark skim into cash (33% of each new gain))
- SLR-R1-12H-TWAP3 (V-052): daily BTC/ETH/SOL rotation (4-pt band, 14d min spacing) with 3x 4h post-only maker-TWAP entry and 2x ATR(14) stop (3C-PRIORITY) → `M-0269`
- SLR-R1-BTC-BREADTH (V-007): daily BTC/ETH/SOL top-1 20d momentum rotation gated by >=2 of 3 coins > SMA50 with 2x ATR(14) stop (STANDARD) → `M-0268`
- SLR-R1-M20 → `M-0239` (SLR-R1-M20: R1 leader rotation (20-day momentum, 50-day trend gate) with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SLR-R1-M20: R1 leader rotation (20-day momentum, 50-day trend gate) with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL) → `M-0239`
- SLR-T1 → `M-0238` (SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SLR-T1-BTC → `M-0238` (SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SLR-T1-ETH → `M-0238` (SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SLR-T1-PYRAMID-1ADD (V-040): daily BTC/ETH/SOL SMA200 trend with causal next-bar-open single pyramid add at +2.5x ATR and 2x ATR(14) stop (STANDARD) → `M-0273`
- SLR-T1-SOL → `M-0238` (SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL) → `M-0238`
- SLR-TR → `M-0240` (SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled))
- SLR-TR-S → `M-0240` (SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled))
- SLR-TR-SW → `M-0240` (SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled))
- SLR-TR: 28-day look-back / 5-day hold trend rule with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC and ETH pooled) → `M-0240`
- SMA200 + stop → `M-0238` (SLR-T1: SMA200 long/flat with a 2 x ATR stop, 0.5% risk sizing and the 2% daily stop (BTC, ETH, SOL))
- SMA200 long/flat → `M-0174` (Close above 200-day average, long/flat (BTC, ETH, SOL))
- smart-money copy-following → `M-0065` (Smart-money copying)
- Smart-money copying → `M-0065`
- smart-money copying (filter) → `M-0058` (Smart-wallet filter)
- Smart-wallet filter → `M-0058`
- smart_money_shadow → `M-0065` (Smart-money copying)
- SOL DEX volume → `M-0102`
- SOL/BTC z-score → `M-0218` (Ornstein-Uhlenbeck mean reversion on the ETH/BTC and SOL/BTC ratios (RetroValix model 10))
- SOL_H7 → `M-0096` (Fear & Greed extreme fear)
- SOL_liq_proxy_24h → `M-0100` (Liquidation proxy (SOL))
- solana_dexvol_7d → `M-0102` (SOL DEX volume)
- Speed resistance lines → `M-0134`
- speedlines → `M-0134` (Speed resistance lines)
- split timing ladder → `M-0166` (BTC split-timing ladder: the same 1,000 USD in 1, 2, 4, 8 ... equally spaced buys)
- sqrt(phi) steps → `M-0110` (Square-root-of-phi time steps)
- Square-root-of-phi time steps → `M-0110`
- ST-WEEKLY → `M-0231` (Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL))
- Stablecoin supply growth → `M-0093`
- stablecoin-supply-btc-filter → `M-0104` (BTC stablecoin-supply filter)
- staking-adjusted hold → `M-0211` (Buy-and-hold plus staking yield for ETH and SOL (descriptive add-on to M-0003 / M-0001))
- state-space → `M-0219` (DISPLAY ONLY: Kalman filter / state-space model and PCA factor model (RetroValix models 9 and 11))
- STH cost-basis (Glassnode) → `M-0114`
- Stochastic oscillator 20/80, daily → `M-0183`
- Stochastic(14,3,3) → `M-0183` (Stochastic oscillator 20/80, daily)
- subscription break-even → `M-0122` (Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive)
- Supertrend → `M-0176` (Supertrend (ATR trailing band), daily, long/flat)
- Supertrend (ATR trailing band), daily, long/flat → `M-0176`
- Supertrend + BMSB gate → `M-0231` (Combo CX6: daily Supertrend (10, 3) gated by the weekly bull-market support band (20-week SMA and 21-week EMA) (BTC, ETH, SOL))
- Support and resistance with role reversal → `M-0127`
- T-variants → `M-0151` (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- T1 → `M-0174` (Close above 200-day average, long/flat (BTC, ETH, SOL))
- T2 → `M-0175` (Golden cross and death cross, 50-day over 200-day average (BTC, ETH))
- T6 → `M-0176` (Supertrend (ATR trailing band), daily, long/flat)
- T7 → `M-0177` (Keltner channel breakout (20-bar EMA plus or minus 2 ATR), daily or 4h)
- take out the principal → `M-0153` (House-money principal skim (take the starting $1,000 out at 2x))
- take-profit ladder → `M-0154` (Doubling-slice ladder: sell 33% of the holding each time the price doubles (the Owner's 33% idea))
- taker-flow veto baseline → `M-0146` (Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH))
- TFI sample → `M-0118` (Backup pulse sample run (what a pulse looks like on public trades))
- TFV-F1 → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- TFV-F2 → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- third-touch trendline → `M-0128` (Trendline bounce and break)
- Three intraday and 4h regime cells that were positive only at about 0.10% (DRAFT prereg) → `M-0170`
- three-wallet rule → `M-0069` (3-wallet rule)
- threshold rebalance → `M-0156` (Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33))
- Threshold-band rebalance to a fixed coin/cash mix (10-point band; 50/50 and 67/33) → `M-0156`
- throwaway chain at launch → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- Throwaway funding-chain veto v2 (MELT dev wallets) → `M-0147`
- throwaway-funding-chain-veto → `M-0063` (Funding-source tracing)
- throwaway-funding-veto → `M-0147` (Throwaway funding-chain veto v2 (MELT dev wallets))
- time-of-day → `M-0084` (Hour-of-day directional entry)
- Time-series momentum with volatility targeting (TSMOM) → `M-0145`
- timing variants → `M-0151` (Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed))
- Timing variants of finished buy/sell strategies (Researcher default cells; prereg filed) → `M-0151`
- timing-etf-flow-timing → `M-0087` (ETF flow timing)
- timing-time-of-day-sessions (descriptive) → `M-0083` (Hour-of-day / sessions)
- timing_hour21 → `M-0084` (Hour-of-day directional entry)
- timing_macro_weekend → `M-0088` (FOMC / CPI / NFP no-entry window)
- TK-1d → `M-0046` (Coinbase taker buy/sell imbalance)
- TK-4h → `M-0046` (Coinbase taker buy/sell imbalance)
- TKS1000 → `M-0046` (Coinbase taker buy/sell imbalance)
- Token unlocks → `M-0091`
- token-unlock-filter → `M-0091` (Token unlocks)
- top-coins-only → `M-0028` (Cross-coin harmonic ranking)
- TR-F → `M-0172` (28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg))
- TR-S → `M-0172` (28-day look-back / 5-day hold trend rule, slow as published and fast scaled down (DRAFT prereg))
- traded-slice → `M-0161` (the Owner's traded-slice sweep (flip of M-0160): trade 33.3%, keep 66.7% safe)
- Trailing-90-day mood switch between two fixed parents: trend when Rising, RSI(2) reversion when Sideways, cash when Falling (BTC, ETH, SOL) → `M-0225`
- Trend channels → `M-0131`
- Trend momentum (lookback family) → `M-0011` (Trend-and-momentum, long and short)
- trend pullback → `M-0230` (Combo CX5: EMA20 pullback entries in a confirmed uptrend (close above SMA200 and SMA50 above SMA200), 10-day time exit or new 20-day high exit (BTC, ETH, SOL))
- Trend-and-momentum, long and short → `M-0011`
- trend-following with vol targeting → `M-0145` (Time-series momentum with volatility targeting (TSMOM))
- trend-gated 0.382 retracement → `M-0149` (FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock))
- Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH) → `M-0224`
- trendline bounce → `M-0128` (Trendline bounce and break)
- Trendline bounce and break → `M-0128`
- trendline break → `M-0128` (Trendline bounce and break)
- trendline slope → `M-0130` (Trendline slope and 45-degree lines)
- Trendline slope and 45-degree lines → `M-0130`
- TSMOM → `M-0145` (Time-series momentum with volatility targeting (TSMOM))
- turn of month → `M-0192` (Turn-of-month and Monday long (BTC, ETH, SOL))
- Turn-of-month and Monday long (BTC, ETH, SOL) → `M-0192`
- Turns at phi-spaced times → `M-0022`
- Turtle System 2 with SMA200 gate → `M-0228` (Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL))
- TURTLE-200 → `M-0228` (Combo CX3: 55-day breakout entries only above the 200-day average, with a 20-day-low or chandelier exit (BTC, ETH, SOL))
- Two buys every two weeks (Sun 5 PM + Fri 1 AM MT) → `M-0006`
- two-coin R1 → `M-0261` (BE-R1-SLR: R1 leader rotation on BTC and ETH only (20-day momentum, 2-point band, 50-day trend gate) with a 2 x ATR stop and 0.5% risk sizing (BACKUP))
- two-thirds retracement → `M-0132` (Classic percentage retracements (1/3, 1/2, 2/3))
- U/T arms → `M-0097` (15-minute reversal after taker flow)
- U_SOL → `M-0097` (15-minute reversal after taker flow)
- Unique-wallet growth → `M-0051`
- Upbit / Bithumb listings → `M-0090`
- UPSIDE-VAR → `M-0232` (BK-05: upside share of variance, monthly long/cash (BTC, ETH, SOL))
- Uptober → `M-0210` (Month-of-year seasonality (hold only in pre-declared strong months, e.g. Q4) (BTC, ETH, SOL))
- US-close to US-open → `M-0224` (Trend-gated overnight hold, US close to US open on the New York clock (BTC, ETH))
- US-exchange listing announcements → `M-0112`
- USDC_BTC → `M-0093` (Stablecoin supply growth)
- V1 → `M-0013` (S1 short-only)
- V1 FIB-DAYCOUNT → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- V2 → `M-0014` (S1, skip small targets)
- V2 PHI-HOLD-CLOCK → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- V3 → `M-0015` (S1, wider target, longer hold)
- V3 PHI-RETRACE-IN-WINDOW → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- V3-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- V4 → `M-0016` (S1, fee cap)
- V4 FIB-LADDER-TREND → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- V5 → `M-0017` (S2, ranked every other Sunday)
- V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg) → `M-0167`
- V5 long-short timing draft → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5 PARENT-LEAD BRIDGE → `M-0173` (BACKUP phi timing variants V1 FIB-DAYCOUNT, V2 PHI-HOLD-CLOCK, V3 PHI-RETRACE-IN-WINDOW, V4 FIB-LADDER-TREND and V5 bridge (candidate preregs, pending O3+Lead Brain keys, not frozen))
- V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg) → `M-0162`
- V5-F-A → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5-F-B → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5-T-A → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5-T-B → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5-T-C → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5-T-D → `M-0162` (V5 timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- V5H-1 → `M-0167` (V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg))
- V5H-2 → `M-0167` (V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg))
- V5H-3 → `M-0167` (V5 higher-frequency rebalance variants, long and short mirror (DRAFT prereg))
- V6 → `M-0018` (Short-only plus skip small targets)
- value averaging → `M-0193` (Value averaging (buy more when behind a target path), buys only)
- Value averaging (buy more when behind a target path), buys only → `M-0193`
- VAR → `M-0222` (DISPLAY ONLY: linear and logistic regression, ARIMA, VAR and quantile regression on returns (RetroValix models 1 to 4 and 7))
- venue catalog → `M-0077` (Exchange and swap head-to-head)
- Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive → `M-0122`
- VFLOW-MFI14-R1 (N-063): daily BTC/ETH/SOL top-1 20d momentum rotation above SMA50 with MFI(14) >= 55 thrust gate and 2.0x ATR(14) stop (3C-PRIORITY) → `M-0274`
- VFLOW-VPT-CX6 (N-068): daily BTC/ETH/SOL Volume-Price Trend 30d breakout above causal Weekly BMSB with 2.5x ATR(14) stop (3C-PRIORITY) → `M-0278`
- vol-adjusted DCA → `M-0194` (Volatility-adjusted DCA (buy size times 0.5 to 2.0 by volatility))
- vol-scaled rotation → `M-0226` (Combo CX1: R1-M20 leader rotation with volatility-target sizing (RV30 or GARCH(1,1), 40% or 60% target) (BTC, ETH, SOL))
- volatility forecast sizing → `M-0217` (GARCH and HAR-RV volatility forecasts to size or to pause an SMA200 trend rule (RetroValix models 5 and 6))
- volatility harvesting → `M-0155` (Calendar rebalance to a fixed coin/cash mix (50/50 and 67/33))
- Volatility-adjusted DCA (buy size times 0.5 to 2.0 by volatility) → `M-0194`
- Volume and open-interest confirmation → `M-0140`
- volume confirmation → `M-0140` (Volume and open-interest confirmation)
- Volume divergence → `M-0045`
- Volume spike while price holds → `M-0043`
- Volume-and-range burst, 4-hour → `M-0040`
- Volume-and-range burst, daily → `M-0041`
- VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg) → `M-0168`
- VS-1d → `M-0043` (Volume spike while price holds)
- VS-1d long-short timing draft → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg) → `M-0163`
- VS-4h → `M-0043` (Volume spike while price holds)
- VS-F-A → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-F-B → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-T-A → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-T-B → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-T-C → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VS-T-D → `M-0163` (VS-1d timing and stacked-filter variants, long and short mirror (DRAFT prereg))
- VSH-1 → `M-0168` (VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- VSH-2 → `M-0168` (VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- VSH-3 → `M-0168` (VS higher-frequency variants (4h and 1h bars), long and short mirror (DRAFT prereg))
- VWAP → `M-0182` (VWAP reversion (1h, session VWAP))
- VWAP reversion (1h, session VWAP) → `M-0182`
- W-1d → `M-0020` (Winter phi on daily bars)
- W-1w → `M-0021` (Winter phi on weekly bars)
- W-4h → `M-0019` (Winter phi on 4-hour bars)
- W-Fri → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Mon → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Sat → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Sun → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Thu → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Tue → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W-Wed → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- W2-A-DCA-PHASE → `M-0009` (Cycle-phase DCA filter)
- W2-B-FIBGAP-13 → `M-0010` (Fibonacci-gap DCA)
- W2-B-FIBGAP-21 → `M-0010` (Fibonacci-gap DCA)
- W2-B-FIBGAP-34 → `M-0010` (Fibonacci-gap DCA)
- W2-B-FIBGAP-55 → `M-0010` (Fibonacci-gap DCA)
- W2-C-FW-PHI → `M-0027` (FractalWave-length cycle windows)
- W2-C-FW-STRONG → `M-0027` (FractalWave-length cycle windows)
- W2-D-RANK-TOP3 → `M-0028` (Cross-coin harmonic ranking)
- W2-D-RANK-TOP5 → `M-0028` (Cross-coin harmonic ranking)
- W2-E-COMP-4h → `M-0029` (Shrinking-swing compression)
- W200-ROT-SLR: weekly Sunday-close 200-day-gated BTC/ETH/SOL top-1 91-day momentum rotation (2-point band) with a 2 x daily ATR(14) stop, 0.5% risk sizing and DS-2 (BACKUP, THREE-CRITERIA design) → `M-0266`
- W200-SLR: weekly Sunday-close 200-day SMA long/flat with a 2 x daily ATR(14) stop, 0.5% risk sizing and DS-2 (BTC, ETH, SOL; BACKUP, THREE-CRITERIA design) → `M-0265`
- Wallet concentration → `M-0052`
- Wallet lineage → `M-0060`
- Wallet tools comparison → `M-0073`
- wallets with a long record of buying near lows → `M-0060` (Wallet lineage)
- WC-1d-200-AMP-HALF → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PHI-FULL → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PHI-HALF → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-PV-HALF → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-1d-200-STRONG-HALF → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-1d-MULTI-HALF → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WC-PHI-FULL-SP → `M-0124` (Gross-positive six vs recurring controls (GROSS-SIX))
- weekend gap → `M-0085` (CME weekend gap)
- weekly filter → `M-0139` (Multi-timeframe and degrees of trend)
- Weekly recurring buy by weekday (WEEKLY-DOW) → `M-0123`
- weekly RSI < 30 DCA → `M-0215` (Weekly RSI oversold accumulation (buy extra, or only buy, when weekly RSI(14) is below 30) (BTC, ETH, SOL))
- Weekly RSI oversold accumulation (buy extra, or only buy, when weekly RSI(14) is below 30) (BTC, ETH, SOL) → `M-0215`
- WEEKLY-DOW → `M-0123` (Weekly recurring buy by weekday (WEEKLY-DOW))
- Weinstein → `M-0251` (BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- Whale Alert → `M-0062` (Whale Alert posts on X)
- Whale Alert posts on X → `M-0062`
- whale-funding-source-tracing → `M-0063` (Funding-source tracing)
- whale-mixer-bridge-hops → `M-0064` (Mixer / bridge hops)
- whale-tools-comparison → `M-0073` (Wallet tools comparison)
- what works in a rising or sideways market → `M-0121` (Results by market condition (rising / sideways / falling and calendar eras))
- Wilder → `M-0259` (LR-DMI: Wilder +DI/-DI cross with ADX at least 25, signal-bar-low stop clamped to 1 to 3 ATR (daily) or 1 to 2 weekly ATR, 0.5% risk, daily and weekly (BTC, ETH; weekly three-criteria build))
- Winter cepstrum → `M-0109` (Cepstrum-style coherence score)
- Winter cycle rules (FFT cycle forecast family) → `M-0026`
- Winter FFT phi-coherence → `M-0034`
- Winter harmonic pilot → `M-0034` (Winter FFT phi-coherence)
- Winter harmonic pilot v1-v3 → `M-0120` (Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))
- Winter phi on 4-hour bars → `M-0019`
- Winter phi on daily bars → `M-0020`
- Winter phi on weekly bars → `M-0021`
- Winter v3 → `M-0031` (D. Winter phi-market claims (Dec 3 review))
- WINTER-2 A → `M-0009` (Cycle-phase DCA filter)
- WINTER-2 B → `M-0010` (Fibonacci-gap DCA)
- WINTER-2 C → `M-0027` (FractalWave-length cycle windows)
- WINTER-2 D → `M-0028` (Cross-coin harmonic ranking)
- WINTER-2 E → `M-0029` (Shrinking-swing compression)
- WINTER-2 section 3f → `M-0108` (Anchored Fibonacci day counts (descriptive only))
- WINTER-CYCLE → `M-0026` (Winter cycle rules (FFT cycle forecast family))
- WS30 → `M-0251` (BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- WS30-PF → `M-0251` (BK-21 WS30: Weinstein Stage 2 breakout on weekly bars with the source's reaction-low stop, drawdown brake and 28-day cooldown (BTC, ETH, SOL one book; three-criteria build))
- X 'Grok + smart wallets' posts → `M-0072`
- X1 → `M-0195` (ATR stop and trailing exit module (2 ATR initial, trail to a 10 or 20-bar low, Chandelier variant))
- X2-ATR-TERCILE-STEP-R1 (Q-018): SLR-R1-M20 rotation over BTC/ETH/SOL with ATR(20)/Close 365d tercile risk step 0.50%/0.40%/0.30% (3C-PRIORITY) → `M-0291`
- X2-VOLOFVOL-DAMP-MFI-R1 (Q-017): N-063 MFI14-R1 rotation over BTC/ETH/SOL halving risk when 60d vol-of-RV20 exceeds 365d 80th percentile (3C-PRIORITY) → `M-0293`
- X3-AROON25-UP-MFI-R1 (Q-027): N-063 MFI14-R1 rotation over BTC/ETH/SOL gated by Aroon-Up(25) >= 70 and Aroon-Down(25) <= 30 (3C-PRIORITY) → `M-0288`
- X3-CHOP14-LOW-R1 (Q-028): SLR-R1-M20 rotation over BTC/ETH/SOL gated by Choppiness Index CHOP(14) <= 50 (3C-PRIORITY) → `M-0290`
- X4-COIN-PEAK-DD-SCALE-R1 (Q-038): SLR-R1-M20 rotation over BTC/ETH/SOL with coin 90d peak-DD risk scaling 0.50%/0.35%/0.25% (3C-PRIORITY) → `M-0289`
- X5-PARABOLIC-STEP-TRAIL-R1 (Q-048): SLR-R1-M20 rotation over BTC/ETH/SOL with slow daily Parabolic SAR exit trail (STANDARD) → `M-0292`
- XGBoost → `M-0220` (DISPLAY ONLY: gradient boosting (GBDT) and LSTM prediction models (RetroValix models 14 and 15))
- XSR-MOM-VOLPEN-R1 (N-081): weekly Sunday-close 5-coin (BTC/ETH/SOL/LTC/LINK) vol-spike-penalized 30d momentum rotation with 5% buffer and 2.0x ATR(14) stop (3C-PRIORITY) → `M-0275`
- Y1-VORTEX-CHOP-VPT-RR25 (R-006): Vortex + Choppiness regime-gated VPT trend over BTC/ETH/SOL with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) → `M-0295`
- Y10-SLV-MTH-BAND-8C-RR25 (R-098): 8-coin inverse-volatility portfolio sleeve with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) → `M-0298`
- Y2-W-SUPERTREND-MFI-RR20 (R-018): Weekly SuperTrend + daily MFI swing over BTC/ETH/SOL with hard initial ATR stop and fixed 2.0R take-profit target (3C-PRIORITY) → `M-0297`
- Y3-YZ20-TGT30-VPT-RR25 (R-026): Yang-Zhang 20d vol-targeted VPT trend over BTC/ETH/SOL with hard initial ATR stop and fixed 2.5R take-profit target (3C-PRIORITY) → `M-0294`
- Y7-SQZ-STD5-30-VPT-RR20 (R-068): 5/30d volatility-compression squeeze breakout with VPT confirmation, hard initial ATR stop, and fixed 2.0R take-profit target (3C-PRIORITY) → `M-0299`
- Y8-RS-TOP2-VOLADJ-RR20 (R-071): Volatility-adjusted cross-sectional top-2 relative-strength rotation with hard initial ATR stop and fixed 2.0R take-profit target (3C-PRIORITY) → `M-0296`

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
