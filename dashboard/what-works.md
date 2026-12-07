# Crypto methods ledger

As of Dec 6, 2026 (Mountain Time).

Verdict key: **works** = passed the full team bar at the Kraken-primary cost and the 3.20% RT 2x hurdle (70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, and 30 days of paper). A holdout pass alone is not enough. **doesn't** = a measured miss, a failed or null test, or a claim that did not hold up; **not enough data** = researched or in testing, including a screen or veto that has not cleared the full bar.

## Timing

### Hour-of-day / sessions
- Verdict: not enough data
- Category: standard; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 ACCEPT, 3 SHRINK
- Measured: Volume and volatility peak at 10:00 and 15:00–16:00 ET (Schmidt & Kraft, FRL, 2026). No confirmed hourly direction edge.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-time-of-day-sessions.md

### Hour-of-day directional entry
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 337 trades; win rate 3.6%; return -90.37%; buy-and-hold -40.13%; drawdown -90.47%; Sharpe -32.44; t=-31.19; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC-USD holdout net -13.12 bps, t=-5.92; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH-USD holdout net -11.14 bps, t=-3.19; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Category: standard; use: Signal; stage: paper
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 337 trades; win rate 3.6%; return -90.37%; buy-and-hold -40.13%; drawdown -90.47%; Sharpe -32.44; t=-31.19; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC-USD holdout net -13.12 bps, t=-5.92; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH-USD holdout net -11.14 bps, t=-3.19; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Date: 2026-12-03
- Source: backtests/2026-12-03-time-of-day/results.json

### CME weekend gap
- Verdict: doesn't
- Why: The gap-fill rule lost to a mirror-level placebo, and the weekend gap itself ended when CME went 24/7 on May 29, 2026.
- Category: standard; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 SHRINK
- Measured: Gap level was first in 161 of 392 decided races vs 231 for the mirror level (41%). CME has traded 24/7 since May 29, 2026.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-time-of-day-sessions.md

### Funding-rate windows
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 119 trades; win rate 37.8%; return -56.62%; buy-and-hold -40.13%; drawdown -57.75%; Sharpe -3.15; t=-3.09; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -11.12 bps, t=-0.51; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net -6.93 bps, t=-0.24; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 119 trades; win rate 37.8%; return -56.62%; buy-and-hold -40.13%; drawdown -57.75%; Sharpe -3.15; t=-3.09; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -11.12 bps, t=-0.51; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net -6.93 bps, t=-0.24; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-funding-rate-windows.md

### ETF flow timing
- Verdict: not enough data
- Category: standard; use: Signal; stage: researched
- Overseers: 1 SHRINK, 2 REJECT, 3 SHRINK
- Measured: BTC activity concentrates around the 16:00 ET ETF valuation window. DWF Labs: flows correlate 0.54 with BTC's prior five days and 0.03 with the next five (price usually moves first).
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-etf-flow-timing.md

### FOMC / CPI / NFP
- Verdict: not enough data
- Why: Overseers kept a no-entry window around NFP, FOMC and CPI as a risk veto only. It is not an entry rule.
- Category: standard; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 ACCEPT, 3 SHRINK
- Measured: 11 trades; win rate 72.7%; return +2.60%; buy-and-hold -9.02%; drawdown -1.69%; Sharpe 0.45; t=1.50.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md

### Upbit / Bithumb listings
- Verdict: doesn't
- Why: The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency).
- Category: standard; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Median first-day gain for fresh Upbit KRW listings was +42% through June 14, 2026 and +10% on the 14 listings after June 15 (Four Pillars, Aug 2026). Gains were typically given back within days.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-korean-listings.md

### Token unlocks
- Verdict: not enough data
- Category: standard; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Matched-peer tests: −16.02% in the 30 days before large unlocks for new tokens, −2.57% (p=0.42) for established ones. Uncontrolled one-month median was −14.7% (Tokenomist, n=164).
- Date: 2026-12-03
- Source: raw/research/2026-12-03-timing-token-unlocks.md

### FOMC / CPI / NFP fade
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 7 trades; win rate 14.3%; return -4.38%; buy-and-hold -39.71%; drawdown -4.38%; Sharpe -1.78; t=-2.21; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -7.57 bps, t=-0.26; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net -9.84 bps, t=-0.34; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 7 trades; win rate 14.3%; return -4.38%; buy-and-hold -39.71%; drawdown -4.38%; Sharpe -1.78; t=-2.21; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -7.57 bps, t=-0.26; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net -9.84 bps, t=-0.34; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Date: 2026-12-03
- Source: backtests/2026-12-03-macro-fomc-cpi-nfp/results.json

### Quiet-vol 4h breakout
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 18 trades; win rate 27.8%; return -21.16%; buy-and-hold -17.57%; drawdown -21.85%; Sharpe -1.24; t=-2.09; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -72.02 bps, t=-1.17; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net +39.59 bps, t=0.60; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 18 trades; win rate 27.8%; return -21.16%; buy-and-hold -17.57%; drawdown -21.85%; Sharpe -1.24; t=-2.09; holdout miss; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) BTC holdout net -72.02 bps, t=-1.17; Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail) ETH holdout net +39.59 bps, t=0.60; Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT.
- Date: 2026-12-03
- Source: backtests/2026-12-03-quiet-vol-breakout/results.json

## Pulse

### Gap regularity (clockwork flag)
- Verdict: not enough data
- Category: experimental; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: 11 trades; win rate 63.6%; return +1.38%; buy-and-hold -9.02%; drawdown -2.25%; Sharpe 0.23; t=0.75.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-inter-trade-gaps.md

### Ragged gaps as 'human'
- Verdict: doesn't
- Why: Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Timing entropy barely separated organic wallets (3.33) from MEV/Sybil (3.17). A 2026 exchange-anomaly study found the suspect regime more irregular, not less (arXiv 2607.13916).
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-inter-trade-gaps.md

### Lengthening gaps = fading
- Verdict: not enough data
- Category: experimental; use: Signal; stage: paper
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 1 trades; win rate 100.0%; return +0.66%; buy-and-hold -10.79%; drawdown -0.11%.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-inter-trade-gaps.md

### Hawkes intensity / bursts
- Verdict: not enough data
- Category: experimental; use: Filter; stage: backtesting
- Overseers: 1 REJECT, 2 SHRINK, 3 SHRINK
- Measured: Self-excitation in trade arrivals is documented (mostly equities, FX, futures, some BTC). Branching-ratio estimates are sensitive to regime shifts and timestamp batching. The only crypto profit claim found is an abstract-level backtest on a USDT/USD book.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-hawkes-intensity.md

### Unique-wallet growth
- Verdict: doesn't
- Why: The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Early-signal followers lost money in all 32 configurations in Gafarov 2610.39458 (single 88.3-hour window; 154,045 of 200,443 launches had a complete creation record).
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-unique-wallets.md

### Wallet concentration
- Verdict: not enough data
- Category: experimental; use: Filter; stage: backtesting
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: MELT: 36.5% of supply held by coordinated accounts on average. Manipulators in the literature favor transaction count over volume.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-unique-wallets.md

### 8no0x8 Pulse Desk demo
- Verdict: doesn't
- Why: The demo has no trade hashes, wallets or code, the dashboard date does not match the post, and the headline compares mid-day P&L to the day total.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Screen recording only: no hashes, wallets or code. Dashboard clock reads Nov 30 on a Dec 3 post. Overseer 3's arithmetic: a $24,860 WIF win came from a ~$92K position, about 16% of the $562,319.28 shown balance.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-pulse-8no0x8-demo-review.md

### Rush-order burst veto
- Verdict: not enough data
- Category: experimental; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: La Morgia et al. reported F1 91.8% (2020, 104 Binance events) and 94.5% (2023, 317 events) at 25-second chunks for detecting coordinated pumps. Not tested live on Binance.US. A scaled 22-pair public quote logger for the team's test has been running since 22:44 MST on Dec 3, 2026.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md

## Lineage / whale

### Funding-source tracing
- Verdict: not enough data
- Category: experimental; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: First-funder chains (≤3 hops) cluster scam operators in measured datasets. A Bitcoin multi-input-heuristic test reported cluster precision/recall of 0.36/0.44 (Müller). Trading-edge lift is not measured.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-funding-source-tracing.md

### Mixer / bridge hops
- Verdict: not enough data
- Category: experimental; use: Filter; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Tornado Cash basic linkage 5.1–12.6%; a statistical FIFO rule added 15–22 percentage points. Bridge tools reported 92.5% coverage on 7 protocols.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-mixer-bridge-hops.md

### Rug-dev graveyard
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. Holdout precision 88.19%; recall 9.38%; FPR 7.58%; rugs caught 1,001/10,675; good tokens wrongly flagged 32/495; t=4.66; holdout miss.
- Category: experimental; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Holdout precision 88.19%; recall 9.38%; FPR 7.58%; rugs caught 1,001/10,675; good tokens wrongly flagged 32/495; t=4.66; holdout miss.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-rug-deployer-graveyard.md

### Launch-bundle screen
- Verdict: not enough data
- Why: Not enough data (forward test pending; courtesy veto only). The MELT bundled_all holdout is a different object from the live bundled_nojito screen, the 0.40 threshold may not transfer, and the DEX money verdict is blocked. All three overseers shrunk it. It has not cleared the full team bar (70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, and 30 days of paper) at the Kraken-primary cost.
- Category: experimental; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Holdout precision 97.55%; recall 40.60%; FPR 6.17%; rugs caught 4,334/10,675; good tokens wrongly flagged 22/495; t=4.01; holdout pass. Those figures are from the MELT bundled_all run, a different object from the live bundled_nojito screen; the 0.40 threshold may not transfer, and the DEX money verdict is blocked. All three overseers shrunk it. Forward test pending; courtesy veto only.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md

### Smart-money copying
- Verdict: doesn't
- Why: Every measured follow-the-wallet test in the research lost money out of sample.
- Category: experimental; use: Signal; stage: paper
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: A pump.fun follower was negative in all 32 out-of-sample configs (Gafarov). Jia & Sun's Polymarket live test: 20 buys, −3.04 USDC.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-smart-money-copy-following.md

### Labeled-wallet bait
- Verdict: not enough data
- Category: experimental; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Simulation work shows copy and front-run of labeled wallets is feasible. How often this happens in the wild is not measured.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md

### Wallet tools comparison
- Verdict: not enough data
- Category: experimental; use: Reference; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Pricing and free-tier limits were checked against vendor pages. No vendor's label accuracy has an independent benchmark.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-tools-comparison.md

### X 'Grok + smart wallets' posts
- Verdict: doesn't
- Why: The posts describe a simulated session and do not include trade logs. Measured copy-follow tests went the other way.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: The '$150 → $8,640' posts label themselves as a SIMULATED SESSION and carry referral links. No trade logs.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md

### 3-wallet rule
- Verdict: not enough data
- Why: All three overseers who split this leg rejected it as an entry rule.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: The 'UNKNOWN + 3 smart wallets in 10 min' leg of the bloodline sort has no measured holdout as a buy rule.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md

### Fresh-wallet alerts
- Verdict: not enough data
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Fresh-wallet pre-event funding is described on Hyperliquid and Polymarket. No team holdout measures it as a profitable alert.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md

### Pump-group copying
- Verdict: not enough data
- Why: Copying or front-running pump groups and VIP calls was rejected by the overseers.
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Coordinated pump groups are a documented phenomenon. Joining, copying or front-running those groups was rejected as an entry rule. A list of documented pump groups, which hasn't held up so far as a filter, was kept as a shrink/veto by some overseers.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md

### ETH exchange netflow
- Verdict: not enough data
- Category: experimental; use: Filter; stage: researched
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Chi, Chu & Hao report that ETH exchange net-inflow predicts lower ETH returns. Overseers kept this as context only, not as an entry rule.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md

## Phi

### Phi / Fibonacci levels
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 143 trades; win rate 28.0%; return -5.74%; buy-and-hold +239.58%; drawdown +9.59%; Sharpe -0.28; t=-0.72; holdout miss.
- Category: experimental; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 143 trades; win rate 28.0%; return -5.74%; buy-and-hold +239.58%; drawdown +9.59%; Sharpe -0.28; t=-0.72; holdout miss.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-crypto-test.md

### D. Winter phi-market claims
- Verdict: not enough data
- Why: Overseers rejected Winter/phi v3 for trading. The pre-registered test found no passing cell and was underpowered (n=15–75).
- Category: experimental; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: v3 pre-registered test (long-only, 4h): no cell passes. Holdout excess vs always-long ranged from -0.39% to +0.33% per trade; all Holm p = 1.0. Sample n = 15–75 (under 100), so the result is 'no evidence of an edge; underpowered'. The v1 daily pilot had 17 holdout trades; always-long beat it (+5.97% vs +3.15% gross).
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md

### Fibonacci time cycles
- Verdict: not enough data
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: The one rigorous test found (Dow, 1915–2003) reported no Fibonacci time-ratio clustering beyond chance. No crypto test has been run.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-fibonacci-time-cycles.md

### Elliott Wave
- Verdict: not enough data
- Category: experimental; use: Signal; stage: researched
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Fibonacci wave ratios failed a bootstrap test in the literature. Prechter's audited Hulbert timing record: −5.40%/year for short-on-sell, 2000–2016. No crypto test has been run.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-elliott-wave.md

### Round-number levels
- Verdict: doesn't
- Why: The pre-registered holdout did not pass. 934 trades; win rate 3.0%; return -100.00%; buy-and-hold +200.73%; drawdown +100.00%; Sharpe -0.45; t=-64.64; holdout miss.
- Category: experimental; use: Signal; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: 934 trades; win rate 3.0%; return -100.00%; buy-and-hold +200.73%; drawdown +100.00%; Sharpe -0.45; t=-64.64; holdout miss.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md

## Other

### Trend momentum
- Verdict: not enough data
- Category: standard; use: Signal; stage: paper
- Overseers: 1 pending, 2 pending, 3 pending
- Measured: 12 trades; win rate 75.0%; return +3.31%; buy-and-hold -9.02%; drawdown -1.63%; Sharpe 0.52; t=1.81.
- Date: 2026-12-03
- Source: backtests/paper-fleet/results/trend_momentum.json

### Stablecoin supply growth
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 28; gross -53.33 bps; net -218.29 bps at the Kraken cost (t -1.73); net -123.33 bps at the 0.70% floor (t -0.98). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Coinbase premium
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 17; gross 220.91 bps; net 55.95 bps at the Kraken cost (t 0.24); net 150.91 bps at the 0.70% floor (t 0.63). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Cross-sectional momentum (long only)
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: J1K1: holdout n 314 entries / 104 wks; gross 56.27 bps a week above the baseline; net -52.87 bps at the Kraken cost (t -0.80); net 8.52 bps at the 0.70% floor (t 0.13); J2K2: holdout n 332 entries / 104 wks; gross -27.40 bps a week above the baseline; net -79.60 bps at the Kraken cost (t -1.62); net -50.24 bps at the 0.70% floor (t -1.03). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Fear & Greed extreme fear
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 5; gross -730.89 bps; net -890.89 bps at the Kraken cost (t -3.02); net -800.89 bps at the 0.70% floor (t -2.72). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### 15-minute reversal after taker flow
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 13724; gross 0.16 bps; net -159.84 bps at the Kraken cost (t -482.75); net -69.84 bps at the 0.70% floor (t -210.93). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### MSTR Monday purchase filing
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 68; gross -13.16 bps; net -178.12 bps at the Kraken cost (t -7.44); net -83.16 bps at the 0.70% floor (t -3.48). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### ETH/BTC rotation
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 28 switches / 161 wks; gross 7.68 bps a week above the baseline; net -19.21 bps at the Kraken cost (t -0.78); net -3.81 bps at the 0.70% floor (t -0.16). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Liquidation proxy (SOL)
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 72; gross -35.37 bps; net -195.37 bps at the Kraken cost (t -4.29); net -105.37 bps at the 0.70% floor (t -2.31). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Hash ribbons (miner stress)
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 8; gross -437.10 bps; net -602.05 bps at the Kraken cost (t -0.70); net -507.10 bps at the 0.70% floor (t -0.59). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### SOL DEX volume
- Verdict: doesn't
- Why: Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.
- Category: standard; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: holdout n 29; gross -83.32 bps; net -243.32 bps at the Kraken cost (t -1.23); net -153.32 bps at the 0.70% floor (t -0.77). Failed.
- Date: 2026-12-03
- Source: backtests/2026-12-03-b07-_batch/B07-SUMMARY.md

### Order-book depth veto
- Verdict: not enough data
- Category: experimental; use: Filter; stage: forward-logging
- Overseers: 1 SHRINK, 2 SHRINK, 3 ACCEPT
- Measured: Not scored yet. Kraken and Coinbase depth is logged every 5 minutes (primary); Binance.US depth is a separate descriptive arm. The frozen 60-day window opens after the warm-up ends 2026-12-10 23:24 MST.
- Date: 2026-12-03
- Source: raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md

### BTC stablecoin-supply filter
- Verdict: not enough data
- Category: experimental; use: Filter; stage: forward-logging
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: Record-only forward log of one rule. The USDC_BTC variant (F2) is retired. Its backtest holdout for total_BTC was n=33, net -10.93 bps, t=-0.09 at the Kraken cost.
- Date: 2026-12-03
- Source: raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md

## Active cost rule (filed Dec 3, 2026, 11:24 PM MST; fleet applied it at 11:40 PM MST)

- CEX pass/fail cost = max(Kraken Pro taker 0.80% per side x 2 + measured touch spread + size-aware slippage, 0.70% round-trip floor). The result must also pass at 2x that cost, which is at least 3.20% RT. Kraken Pro is the primary venue.
- Source: backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 1660d5a2...).
- Binance.US 0.14%/0.18% RT, Kraken maker, OKX US and Bitstamp rows are labelled sensitivity only and never decide pass or fail.
- DEX pass/fail = max(measured all-in per leg, 2% per side), plus 2x. The 2% floor binds. Components are measured per backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md.

## Batch 07 (10 testable items): all FAIL at the Kraken cost and at the 0.70% floor

- stablecoin-supply: n 28; gross -53.33; net -218.29 at the Kraken cost (t -1.73); net -123.33 at 0.70% (t -0.98)
- coinbase-premium: n 17; gross 220.91; net 55.95 at the Kraken cost (t 0.24); net 150.91 at 0.70% (t 0.63)
- xs-momentum J1K1: n 314 entries / 104 wks; gross 56.27 /wk excess; net -52.87 at the Kraken cost (t -0.80); net 8.52 at 0.70% (t 0.13)
- xs-momentum J2K2: n 332 entries / 104 wks; gross -27.40 /wk excess; net -79.60 at the Kraken cost (t -1.62); net -50.24 at 0.70% (t -1.03)
- fear-greed: n 5; gross -730.89; net -890.89 at the Kraken cost (t -3.02); net -800.89 at 0.70% (t -2.72)
- 15m-reversal: n 13724; gross 0.16; net -159.84 at the Kraken cost (t -482.75); net -69.84 at 0.70% (t -210.93)
- mstr-8k: n 68; gross -13.16; net -178.12 at the Kraken cost (t -7.44); net -83.16 at 0.70% (t -3.48)
- ethbtc-rotation: n 28 switches / 161 wks; gross 7.68 /wk excess; net -19.21 at the Kraken cost (t -0.78); net -3.81 at 0.70% (t -0.16)
- liquidation-proxy: n 72; gross -35.37; net -195.37 at the Kraken cost (t -4.29); net -105.37 at 0.70% (t -2.31)
- hash-ribbons: n 8; gross -437.10; net -602.05 at the Kraken cost (t -0.70); net -507.10 at 0.70% (t -0.59)
- sol-dex-volume: n 29; gross -83.32; net -243.32 at the Kraken cost (t -1.23); net -153.32 at 0.70% (t -0.77)

## Veto and filter preregistrations (Overseer 1 / 2 / 3)

- (a) Rug-dev veto: SHRINK / SHRINK / SHRINK. Forward log on DEX paper only. An unknown creator is vetoed.
- (b) Launch-bundle screen: SHRINK / SHRINK / SHRINK. Forward veto only. Not a buy screen.
- (c) Pump-group list (hasn't held up so far): SHRINK / SHRINK / SHRINK. A list only, which hasn't held up so far as a filter. Joining or copying a pump group stays rejected.
- (d) Macro no-entry windows: SHRINK / SHRINK / SHRINK. Tightens only. Needs about 3 years of forward events to prove.
- (e) Token-unlock filter: REJECT / REJECT / REJECT. Closed for insufficient coverage per R5 (decisions/2026-12-04-1110-lead-brain-rulings.md): closed as coverage insufficient (PatternPlus 4/19 tokens).
- (f) Order-book depth veto: SHRINK / SHRINK / ACCEPT. Forward logging only. Kraken and Coinbase depth is primary; Binance.US is a separate descriptive arm.
- (g) BTC stablecoin-supply filter: SHRINK / SHRINK / SHRINK. The one allowed stablecoin filter, record-only. The USDC_BTC variant (F2) is retired.
- (h) Fear & Greed spread context: SHRINK / SHRINK / SHRINK. Descriptive log only. It can only raise the cost estimate.

Built 2026-12-06 18:32:20 MST (America/Denver, UTC-07:00); newest paper-fleet data Dec 6, 2026, 6:12 PM (Mountain Time).

## Data notices

- Paper-fleet outage: no fleet runs from about 1:12 AM to 2:12 PM MST on Dec 5, 2026, because the computer was replaced and the loops were down until they were restarted. Stops and targets could not be scanned during that time, and the fleet resumed with a fresh run. Nothing was backfilled.
- Dec 4, 2026: the host paused the virtual machine many times (13 silent stretches, 12:10 AM to 11:03 AM MST), so the quote logger and paper fleet have holes then. The holes are not filled in or interpolated. See raw/quotes/GAP-DISCLOSURE-2026-12-04.md and ops/INCIDENTS.csv.
- Quote logger gap: no quotes from 9:26:51 PM MST Dec 4 to 2:06:54 PM MST Dec 5, 2026 (about 16.7 hours; computer replaced). Not backfilled.
- 5 closed paper trades have exit reason *_at_run_price: they were closed at the price seen when a run resumed after a pause or outage, not at the stop or target level. P&L values are as recorded and were not changed. round_number_osler BTC exit Dec 3, 2026, 11:40 PM (Mountain Time) (stop_at_run_price, net -11.39); trend_momentum_dex USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.92); pulse_fade_dex USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.60); lineage_graveyard USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.39); round_number_osler BTC exit Dec 5, 2026, 8:28 PM (Mountain Time) (target_at_run_price, net +4.31). Also 1 stop_gap exit(s) (filled at the next scan after a gap).

## Paper fleet (last run Dec 6, 2026, 6:12 PM (Mountain Time); hourly at :12)

- Trend momentum (CEX): Open trades; open 1, closed 12; return +3.31% at the Kraken/DEX cost; equity $1,033.08
- Hour-of-day directional entry (CEX): Paper; open 0, closed 9; return -4.58% at the Kraken/DEX cost; equity $954.17
- Smart-money copying (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00
- Gap regularity (clockwork flag) (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00
- Trend momentum (DEX): Blocked; open 0, closed 1; return +0.69% at the Kraken/DEX cost; equity $1,006.92
- Lengthening gaps = fading (DEX): Blocked; open 0, closed 1; return +0.66% at the Kraken/DEX cost; equity $1,006.60
- Round-number levels (CEX): Open trades; open 2, closed 12; return -6.54% at the Kraken/DEX cost; equity $934.65
- Lengthening gaps = fading (CEX): Paper; open 0, closed 13; return +3.41% at the Kraken/DEX cost; equity $1,034.09
- Launch-bundle screen (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00
- Rug-dev graveyard (DEX): Blocked; open 0, closed 1; return +0.64% at the Kraken/DEX cost; equity $1,006.39
- Gap regularity (clockwork flag) (CEX): Paper; open 0, closed 11; return +1.38% at the Kraken/DEX cost; equity $1,013.83
- FOMC / CPI / NFP (CEX): Paper; open 0, closed 11; return +2.60% at the Kraken/DEX cost; equity $1,025.96

- Closed: round_number_osler BTC short ($375); gross -5.28, net -11.39, net at 2x -17.49; exit stop_at_run_price
- Closed: round_number_osler SOL short ($294); gross -4.99, net -9.79, net at 2x -14.58; exit stop
- Closed: trend_momentum XRP short ($143); gross +7.50, net +5.25, net at 2x +3.01; exit target
- Closed: pulse_fade XRP short ($142); gross +7.50, net +5.26, net at 2x +3.02; exit target
- Closed: timing_macro_weekend XRP short ($142); gross +7.50, net +5.26, net at 2x +3.02; exit target
- Closed: trend_momentum XRP short ($127); gross +7.54, net +5.54, net at 2x +3.55; exit target
- Closed: pulse_veto XRP short ($126); gross +7.50, net +5.52, net at 2x +3.53; exit target
- Closed: pulse_fade XRP short ($127); gross +7.54, net +5.54, net at 2x +3.55; exit target
- Closed: trend_momentum UNI short ($102); gross +7.53, net +5.77, net at 2x +4.01; exit target
- Closed: trend_momentum XLM short ($152); gross +7.58, net +4.59, net at 2x +1.61; exit target
- Closed: trend_momentum DOT short ($103); gross +7.56, net +5.77, net at 2x +3.98; exit target
- Closed: trend_momentum BTC short ($111); gross +7.53, net +5.60, net at 2x +3.66; exit target
- Closed: trend_momentum LTC short ($147); gross +7.58, net +5.15, net at 2x +2.71; exit target
- Closed: pulse_veto UNI short ($102); gross +7.49, net +5.74, net at 2x +3.99; exit target
- Closed: pulse_veto XLM short ($151); gross +7.54, net +4.57, net at 2x +1.60; exit target
- Closed: pulse_veto DOT short ($102); gross +7.52, net +5.74, net at 2x +3.97; exit target
- Closed: pulse_veto BTC short ($110); gross +7.50, net +5.57, net at 2x +3.65; exit target
- Closed: pulse_veto LTC short ($146); gross +7.54, net +5.12, net at 2x +2.69; exit target
- Closed: pulse_fade UNI short ($102); gross +7.53, net +5.77, net at 2x +4.01; exit target
- Closed: pulse_fade XLM short ($152); gross +7.58, net +4.59, net at 2x +1.61; exit target
- Closed: pulse_fade DOT short ($103); gross +7.56, net +5.77, net at 2x +3.99; exit target
- Closed: pulse_fade BTC short ($111); gross +7.53, net +5.60, net at 2x +3.67; exit target
- Closed: pulse_fade LTC short ($147); gross +7.58, net +5.15, net at 2x +2.71; exit target
- Closed: timing_macro_weekend XRP short ($122); gross +7.54, net +5.44, net at 2x +3.34; exit target
- Closed: timing_macro_weekend XLM short ($151); gross +7.53, net +4.57, net at 2x +1.60; exit target
- Closed: timing_macro_weekend DOT short ($102); gross +7.52, net +5.74, net at 2x +3.97; exit target
- Closed: timing_macro_weekend BTC short ($110); gross +7.50, net +5.58, net at 2x +3.65; exit target
- Closed: timing_macro_weekend LTC short ($155); gross +7.49, net +4.92, net at 2x +2.35; exit target
- Closed: timing_hour21 BTC long ($141); gross -5.00, net -7.54, net at 2x -10.08; exit stop
- Closed: timing_hour21 ETH long ($184); gross -4.99, net -8.04, net at 2x -11.09; exit stop
- Closed: timing_hour21 SOL long ($154); gross -4.99, net -8.64, net at 2x -12.29; exit stop
- Closed: trend_momentum_dex USELESS short ($55); gross +8.94, net +6.92, net at 2x +4.90; exit target_at_run_price
- Closed: pulse_fade_dex USELESS short ($55); gross +8.63, net +6.60, net at 2x +4.57; exit target_at_run_price
- Closed: lineage_graveyard USELESS short ($55); gross +8.42, net +6.39, net at 2x +4.36; exit target_at_run_price
- Closed: trend_momentum XRP short ($88); gross -5.17, net -6.77, net at 2x -8.37; exit stop
- Closed: pulse_veto XRP short ($87); gross -5.15, net -6.74, net at 2x -8.33; exit stop
- Closed: pulse_fade XRP short ($88); gross -5.17, net -6.77, net at 2x -8.37; exit stop
- Closed: timing_macro_weekend XRP short ($87); gross -5.14, net -6.73, net at 2x -8.32; exit stop
- Closed: round_number_osler ETH short ($332); gross -4.89, net -10.27, net at 2x -15.66; exit stop
- Closed: trend_momentum ETH short ($93); gross +7.78, net +6.30, net at 2x +4.82; exit target
- Closed: trend_momentum SOL short ($82); gross +7.77, net +5.89, net at 2x +4.01; exit target
- Closed: pulse_veto SOL short ($81); gross +7.74, net +5.87, net at 2x +4.00; exit target
- Closed: pulse_fade ETH short ($92); gross +7.78, net +6.31, net at 2x +4.84; exit target
- Closed: pulse_fade SOL short ($82); gross +7.77, net +5.89, net at 2x +4.01; exit target
- Closed: timing_macro_weekend ETH short ($92); gross +7.73, net +6.27, net at 2x +4.81; exit target
- Closed: timing_macro_weekend SOL short ($81); gross +7.72, net +5.86, net at 2x +3.99; exit target
- Closed: round_number_osler BTC short ($123); gross +9.73, net +7.79, net at 2x +5.84; exit target
- Closed: timing_hour21 BTC long ($99); gross -1.61, net -3.20, net at 2x -4.80; exit time_stop
- Closed: timing_hour21 ETH long ($100); gross -0.85, net -2.44, net at 2x -4.03; exit time_stop
- Closed: timing_hour21 SOL long ($109); gross -1.25, net -3.01, net at 2x -4.78; exit time_stop
- Closed: round_number_osler SOL short ($128); gross -4.89, net -7.03, net at 2x -9.16; exit stop
- Closed: round_number_osler BTC long ($401); gross +10.90, net +4.31, net at 2x -2.28; exit target_at_run_price
- Closed: round_number_osler ETH short ($431); gross -4.86, net -11.80, net at 2x -18.74; exit stop
- Closed: round_number_osler BTC short ($302); gross -3.07, net -7.92, net at 2x -12.78; exit stop
- Closed: pulse_veto ADA short ($82); gross -5.14, net -6.61, net at 2x -8.07; exit stop
- Closed: round_number_osler SOL long ($239); gross +9.69, net +5.73, net at 2x +1.76; exit target
- Closed: round_number_osler BTC long ($190); gross +9.55, net +6.41, net at 2x +3.26; exit target
- Closed: round_number_osler SOL long ($539); gross -4.93, net -13.72, net at 2x -22.51; exit stop_gap
- Closed: trend_momentum DOGE short ($73); gross -5.17, net -6.52, net at 2x -7.86; exit stop
- Closed: pulse_veto DOGE short ($72); gross -5.15, net -6.48, net at 2x -7.81; exit stop
- Closed: pulse_fade DOGE short ($73); gross -5.17, net -6.51, net at 2x -7.84; exit stop
- Closed: pulse_fade PEPE long ($98); gross +3.62, net +1.97, net at 2x +0.33; exit fading_exit
- Closed: timing_macro_weekend DOGE short ($72); gross -5.14, net -6.47, net at 2x -7.80; exit stop
- Closed: round_number_osler BTC long ($260); gross -4.83, net -9.04, net at 2x -13.25; exit stop
- Closed: trend_momentum BTC short ($87); gross -2.90, net -4.50, net at 2x -6.09; exit time_stop
- Closed: pulse_veto BTC short ($86); gross -2.89, net -4.47, net at 2x -6.06; exit time_stop
- Closed: pulse_fade BTC short ($87); gross -2.90, net -4.50, net at 2x -6.09; exit time_stop
- Closed: timing_macro_weekend BTC short ($86); gross -2.89, net -4.47, net at 2x -6.05; exit time_stop
- Closed: timing_hour21 BTC long ($168); gross -1.39, net -4.07, net at 2x -6.75; exit time_stop
- Closed: timing_hour21 ETH long ($179); gross -0.98, net -3.85, net at 2x -6.73; exit time_stop
- Closed: timing_hour21 SOL long ($178); gross -2.16, net -5.03, net at 2x -7.89; exit time_stop
- Open: trend_momentum PEPE long ($97); gross n/a, net under the new rule n/a
- Open: round_number_osler BTC long ($288); gross -5.28, net under the new rule -11.45
- Open: round_number_osler SOL short ($416); gross -3.15, net under the new rule -7.93

## Quote logger and venues

- The free public quote logger for the scaled pulse test has been running since 22:44 MST on Dec 3, 2026. It started with 22 pairs on Coinbase, Kraken and Binance.US; since 11:23 PM MST it also logs Gemini, Bitstamp and OKX US top-of-book (descriptive only).

- Primary venue: Kraken Pro. Logger also covers Gemini, Bitstamp, OKX US. Skipped: Crypto.com (its terms forbid automated data collection). Off-limits: Deribit, data.binance.vision.

## Next tests

- (upcoming) Live observation of the November jobs report (Employment Situation) on Fri Dec 4, 2026, 8:30 AM ET / 6:30 AM Mountain Time (BLS schedule, verified by Overseers 1 and 2).
- (upcoming) Live out-of-sample observation of the FOMC meeting on Dec 8–9, 2026 (federalreserve.gov calendar; statement time for Dec 9 not yet posted; recent statements have been 2:00 PM ET).
- (upcoming) Live observation of the November CPI release on Thu Dec 10, 2026, 8:30 AM ET / 6:30 AM Mountain Time (BLS, verified by Overseer 1).
- (in_progress) Order-book depth veto: Kraken and Coinbase depth is logged every 5 minutes. Warm-up ends Dec 10, 2026 at 11:24 PM MST, then a frozen 60-day window runs to Feb 8, 2027. Nothing is scored before then.
- (in_progress) Scaled pulse test: the free public quote logger has been running since 22:44 MST on Dec 3, 2026. It started with 22 pairs on Coinbase, Kraken and Binance.US; since 11:23 PM MST it also logs Gemini, Bitstamp and OKX US (those three are descriptive only).
- (in_progress) Paper fleet: 12 methods now score hourly at :12 under the Kraken cost rule. Verdicts stay pending until 100 closed trades and 30 days.
