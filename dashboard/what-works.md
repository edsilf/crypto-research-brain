# Crypto methods ledger

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


As of Jan 1, 2027 (Mountain Time).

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
- Verdict: doesn't
- Why: 105 trades; win rate 33.3%; return -32.10%; buy-and-hold -6.10%; drawdown -34.93%; Sharpe -0.62; t=-6.32.
- Category: standard; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 ACCEPT, 3 SHRINK
- Measured: 105 trades; win rate 33.3%; return -32.10%; buy-and-hold -6.10%; drawdown -34.93%; Sharpe -0.62; t=-6.32.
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
- Verdict: doesn't
- Why: 132 trades; win rate 31.8%; return -39.49%; buy-and-hold -6.11%; drawdown -41.65%; Sharpe -0.65; t=-7.50.
- Category: experimental; use: Filter; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: 132 trades; win rate 31.8%; return -39.49%; buy-and-hold -6.11%; drawdown -41.65%; Sharpe -0.65; t=-7.50.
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
- Verdict: doesn't
- Why: 133 trades; win rate 25.6%; return -41.13%; buy-and-hold -6.10%; drawdown -43.93%; Sharpe -0.77; t=-8.93.
- Category: experimental; use: Signal; stage: paper
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: 133 trades; win rate 25.6%; return -41.13%; buy-and-hold -6.10%; drawdown -43.93%; Sharpe -0.77; t=-8.93.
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
- Why: The team's pre-registered BTC/ETH/SOL test found no Fibonacci edge versus random placebos in the holdout. The 0.618 hourly rule lost 0.71% per trade after costs (628 trades).
- Category: experimental; use: Signal; stage: backtested
- Overseers: 1 REJECT, 2 REJECT, 3 REJECT
- Measured: Pre-registered Coinbase BTC/ETH/SOL test: all Holm-adjusted holdout p-values = 1.00. Hourly 0.618 rule lost 0.71% per trade after 0.70% costs over 628 holdout trades (win rate 26.8%).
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
- Why: 92 trades; win rate 20.7%; return -52.48%; buy-and-hold -4.82%; drawdown -52.37%; Sharpe -0.91; t=-8.76.
- Category: experimental; use: Signal; stage: paper
- Overseers: 1 SHRINK, 2 SHRINK, 3 SHRINK
- Measured: 92 trades; win rate 20.7%; return -52.48%; buy-and-hold -4.82%; drawdown -52.37%; Sharpe -0.91; t=-8.76.
- Date: 2026-12-03
- Source: raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md

## Other

### Trend momentum
- Verdict: doesn't
- Why: 127 trades; win rate 34.6%; return -35.79%; buy-and-hold -6.11%; drawdown -38.84%; Sharpe -0.58; t=-6.50.
- Category: standard; use: Signal; stage: paper
- Overseers: 1 pending, 2 pending, 3 pending
- Measured: 127 trades; win rate 34.6%; return -35.79%; buy-and-hold -6.11%; drawdown -38.84%; Sharpe -0.58; t=-6.50.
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

Built 2027-01-01 08:41:46 MST (America/Denver, UTC-07:00); newest paper-fleet data Jan 1, 2027, 8:18 AM (Mountain Time).

## Data notices

- Paper-fleet outage: no fleet runs from about 1:12 AM to 2:12 PM MST on Dec 5, 2026, because the computer was replaced and the loops were down until they were restarted. Stops and targets could not be scanned during that time, and the fleet resumed with a fresh run. Nothing was backfilled.
- Dec 4, 2026: the host paused the virtual machine many times (13 silent stretches, 12:10 AM to 11:03 AM MST), so the quote logger and paper fleet have holes then. The holes are not filled in or interpolated. See raw/quotes/GAP-DISCLOSURE-2026-12-04.md and ops/INCIDENTS.csv.
- Quote logger gap: no quotes from 9:26:51 PM MST Dec 4 to 2:06:54 PM MST Dec 5, 2026 (about 16.7 hours; computer replaced). Not backfilled.
- 65 closed paper trades have exit reason *_at_run_price: they were closed at the price seen when a run resumed after a pause or outage, not at the stop or target level. P&L values are as recorded and were not changed. round_number_osler BTC exit Dec 3, 2026, 11:40 PM (Mountain Time) (stop_at_run_price, net -11.39); trend_momentum_dex USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.92); pulse_fade_dex USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.60); lineage_graveyard USELESS exit Dec 4, 2026, 4:18 PM (Mountain Time) (target_at_run_price, net +6.39); round_number_osler BTC exit Dec 5, 2026, 8:28 PM (Mountain Time) (target_at_run_price, net +4.31); round_number_osler SOL exit Dec 6, 2026, 7:12 PM (Mountain Time) (stop_at_run_price, net -12.74); round_number_osler SOL exit Dec 8, 2026, 12:17 AM (Mountain Time) (target_at_run_price, net -1.17); pulse_fade ETH exit Dec 8, 2026, 11:12 AM (Mountain Time) (stop_at_run_price, net -8.36); round_number_osler SOL exit Dec 10, 2026, 6:21 AM (Mountain Time) (stop_at_run_price, net -11.46); pulse_fade WIF exit Dec 12, 2026, 7:39 PM (Mountain Time) (stop_at_run_price, net -8.24); trend_momentum UNI exit Dec 12, 2026, 10:32 PM (Mountain Time) (target_at_run_price, net +3.71); pulse_veto UNI exit Dec 12, 2026, 10:32 PM (Mountain Time) (target_at_run_price, net +3.63); pulse_veto UNI exit Dec 13, 2026, 5:28 AM (Mountain Time) (stop_at_run_price, net -7.60); round_number_osler SOL exit Dec 13, 2026, 3:12 PM (Mountain Time) (target_at_run_price, net -3.83); pulse_veto AAVE exit Dec 15, 2026, 2:12 AM (Mountain Time) (stop_at_run_price, net -7.01); pulse_fade AAVE exit Dec 15, 2026, 2:12 AM (Mountain Time) (stop_at_run_price, net -6.96); timing_macro_weekend AAVE exit Dec 15, 2026, 2:12 AM (Mountain Time) (stop_at_run_price, net -7.52); round_number_osler SOL exit Dec 15, 2026, 7:37 AM (Mountain Time) (stop_at_run_price, net -11.07); pulse_veto LTC exit Dec 15, 2026, 11:23 AM (Mountain Time) (stop_at_run_price, net -7.42); pulse_fade LTC exit Dec 15, 2026, 11:23 AM (Mountain Time) (stop_at_run_price, net -7.36); timing_macro_weekend LTC exit Dec 15, 2026, 11:23 AM (Mountain Time) (stop_at_run_price, net -7.96); round_number_osler ETH exit Dec 15, 2026, 9:34 PM (Mountain Time) (stop_at_run_price, net -7.58); trend_momentum LTC exit Dec 16, 2026, 8:24 AM (Mountain Time) (stop_at_run_price, net -6.85); pulse_veto LTC exit Dec 16, 2026, 8:24 AM (Mountain Time) (stop_at_run_price, net -6.60); timing_macro_weekend LTC exit Dec 16, 2026, 8:24 AM (Mountain Time) (stop_at_run_price, net -7.08); round_number_osler BTC exit Dec 16, 2026, 6:20 PM (Mountain Time) (stop_at_run_price, net -19.72); pulse_veto ADA exit Dec 17, 2026, 7:20 AM (Mountain Time) (stop_at_run_price, net -7.28); timing_hour21 ETH exit Dec 17, 2026, 4:24 PM (Mountain Time) (stop_at_run_price, net -8.30); timing_hour21 SOL exit Dec 17, 2026, 4:24 PM (Mountain Time) (stop_at_run_price, net -9.11); round_number_osler BTC exit Dec 17, 2026, 7:19 PM (Mountain Time) (stop_at_run_price, net -8.59); pulse_fade AAVE exit Dec 18, 2026, 5:20 PM (Mountain Time) (target_at_run_price, net +3.49); trend_momentum PEPE exit Dec 18, 2026, 6:17 PM (Mountain Time) (target_at_run_price, net +4.41); pulse_veto PEPE exit Dec 18, 2026, 6:17 PM (Mountain Time) (target_at_run_price, net +4.18); round_number_osler ETH exit Dec 21, 2026, 6:21 AM (Mountain Time) (target_at_run_price, net -1.90); round_number_osler BTC exit Dec 21, 2026, 11:14 AM (Mountain Time) (stop_at_run_price, net -14.68); round_number_osler SOL exit Dec 21, 2026, 6:12 PM (Mountain Time) (target_at_run_price, net -6.39); pulse_veto WIF exit Dec 22, 2026, 10:12 AM (Mountain Time) (target_at_run_price, net +2.99); round_number_osler ETH exit Dec 25, 2026, 4:26 AM (Mountain Time) (stop_at_run_price, net -6.22); round_number_osler BTC exit Dec 25, 2026, 6:16 AM (Mountain Time) (stop_at_run_price, net -10.81); trend_momentum SUI exit Dec 25, 2026, 8:16 AM (Mountain Time) (stop_at_run_price, net -7.38); pulse_veto SUI exit Dec 25, 2026, 8:16 AM (Mountain Time) (stop_at_run_price, net -7.03); timing_macro_weekend SUI exit Dec 25, 2026, 8:16 AM (Mountain Time) (stop_at_run_price, net -7.83); timing_hour21 BTC exit Dec 27, 2026, 4:12 PM (Mountain Time) (stop_at_run_price, net -10.43); timing_hour21 SOL exit Dec 27, 2026, 4:12 PM (Mountain Time) (stop_at_run_price, net -1.40); round_number_osler BTC exit Dec 27, 2026, 7:12 PM (Mountain Time) (stop_at_run_price, net -8.45); pulse_veto DOT exit Dec 28, 2026, 12:22 AM (Mountain Time) (target_at_run_price, net +4.29); round_number_osler SOL exit Dec 28, 2026, 1:12 PM (Mountain Time) (target_at_run_price, net +0.47); round_number_osler BTC exit Dec 28, 2026, 9:12 PM (Mountain Time) (stop_at_run_price, net -5.51); round_number_osler SOL exit Dec 29, 2026, 11:20 AM (Mountain Time) (stop_at_run_price, net -8.21); round_number_osler BTC exit Dec 29, 2026, 11:20 AM (Mountain Time) (stop_at_run_price, net -5.03); trend_momentum ADA exit Dec 30, 2026, 11:12 AM (Mountain Time) (stop_at_run_price, net -7.59); pulse_veto ADA exit Dec 30, 2026, 11:12 AM (Mountain Time) (stop_at_run_price, net -1.34); pulse_fade ADA exit Dec 30, 2026, 11:12 AM (Mountain Time) (stop_at_run_price, net -5.97); timing_macro_weekend ADA exit Dec 30, 2026, 11:12 AM (Mountain Time) (stop_at_run_price, net -2.08); trend_momentum DOT exit Dec 30, 2026, 12:12 PM (Mountain Time) (stop_at_run_price, net -6.64); pulse_veto DOT exit Dec 30, 2026, 12:12 PM (Mountain Time) (stop_at_run_price, net -5.98); timing_macro_weekend DOT exit Dec 30, 2026, 12:12 PM (Mountain Time) (stop_at_run_price, net -7.02); timing_hour21 BTC exit Dec 30, 2026, 3:12 PM (Mountain Time) (target_at_run_price, net +4.73); timing_hour21 ETH exit Dec 30, 2026, 3:12 PM (Mountain Time) (target_at_run_price, net +1.39); timing_hour21 SOL exit Dec 30, 2026, 3:12 PM (Mountain Time) (target_at_run_price, net +0.54); trend_momentum BTC exit Dec 30, 2026, 6:19 PM (Mountain Time) (target_at_run_price, net +2.82); pulse_veto BTC exit Dec 30, 2026, 6:19 PM (Mountain Time) (target_at_run_price, net +2.68); pulse_fade BTC exit Dec 30, 2026, 6:19 PM (Mountain Time) (target_at_run_price, net +2.57); timing_macro_weekend BTC exit Dec 30, 2026, 6:19 PM (Mountain Time) (target_at_run_price, net +3.00); round_number_osler ETH exit Dec 30, 2026, 6:19 PM (Mountain Time) (stop_at_run_price, net -25.13). Also 4 stop_gap exit(s) (filled at the next scan after a gap).

## Paper fleet (last run Jan 1, 2027, 8:18 AM (Mountain Time); hourly at :12)

- Gap regularity (clockwork flag) (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00
- Gap regularity (clockwork flag) (CEX): Open trades; open 1, closed 132; return -39.49% at the Kraken/DEX cost; equity $605.11
- Round-number levels (CEX): Paper; open 0, closed 92; return -52.48% at the Kraken/DEX cost; equity $475.16
- Lengthening gaps = fading (CEX): Open trades; open 1, closed 133; return -41.13% at the Kraken/DEX cost; equity $588.66
- Trend momentum (CEX): Open trades; open 1, closed 127; return -35.79% at the Kraken/DEX cost; equity $642.06
- Trend momentum (DEX): Blocked; open 0, closed 1; return +0.69% at the Kraken/DEX cost; equity $1,006.92
- FOMC / CPI / NFP (CEX): Open trades; open 1, closed 105; return -32.10% at the Kraken/DEX cost; equity $679.02
- Hour-of-day directional entry (CEX): Paper; open 0, closed 72; return -31.82% at the Kraken/DEX cost; equity $681.79
- Rug-dev graveyard (DEX): Blocked; open 0, closed 1; return +0.64% at the Kraken/DEX cost; equity $1,006.39
- Lengthening gaps = fading (DEX): Blocked; open 0, closed 1; return +0.66% at the Kraken/DEX cost; equity $1,006.60
- Smart-money copying (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00
- Launch-bundle screen (DEX): Blocked; open 0, closed 0; return +0.00% at the Kraken/DEX cost; equity $1,000.00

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
- Closed: round_number_osler SOL short ($416); gross -5.90, net -12.74, net at 2x -19.58; exit stop_at_run_price
- Closed: round_number_osler BTC long ($288); gross +10.11, net +5.39, net at 2x +0.68; exit target
- Closed: trend_momentum PEPE long ($97); gross +7.76, net +6.07, net at 2x +4.39; exit target
- Closed: round_number_osler SOL short ($320); gross -4.65, net -9.86, net at 2x -15.06; exit stop
- Closed: pulse_fade DOGE long ($161); gross -1.19, net -3.77, net at 2x -6.36; exit fading_exit
- Closed: pulse_fade XLM long ($157); gross +0.81, net -1.81, net at 2x -4.42; exit fading_exit
- Closed: round_number_osler BTC long ($281); gross -4.63, net -9.09, net at 2x -13.56; exit stop
- Closed: trend_momentum AAVE long ($155); gross -5.17, net -7.72, net at 2x -10.26; exit stop
- Closed: trend_momentum BTC long ($162); gross -5.19, net -7.74, net at 2x -10.29; exit stop
- Closed: pulse_veto AAVE long ($152); gross -5.07, net -7.56, net at 2x -10.05; exit stop
- Closed: pulse_fade BTC long ($163); gross -5.19, net -7.75, net at 2x -10.31; exit stop
- Closed: timing_macro_weekend AAVE long ($154); gross -5.13, net -7.65, net at 2x -10.17; exit stop
- Closed: timing_macro_weekend BTC long ($161); gross -5.13, net -7.66, net at 2x -10.18; exit stop
- Closed: pulse_veto XRP long ($163); gross -5.06, net -7.66, net at 2x -10.25; exit stop
- Closed: pulse_fade XRP long ($168); gross -5.18, net -7.85, net at 2x -10.52; exit stop
- Closed: trend_momentum ETH long ($165); gross -5.17, net -7.80, net at 2x -10.43; exit stop
- Closed: pulse_veto ETH long ($161); gross -5.07, net -7.64, net at 2x -10.22; exit stop
- Closed: pulse_fade ETH long ($165); gross -5.17, net -7.80, net at 2x -10.44; exit stop
- Closed: timing_macro_weekend ETH long ($163); gross -5.13, net -7.74, net at 2x -10.35; exit stop
- Closed: timing_hour21 BTC long ($206); gross +0.93, net -2.38, net at 2x -5.68; exit time_stop
- Closed: timing_hour21 ETH long ($220); gross +0.84, net -2.69, net at 2x -6.22; exit time_stop
- Closed: timing_hour21 SOL long ($196); gross -0.31, net -3.49, net at 2x -6.67; exit time_stop
- Closed: round_number_osler SOL long ($594); gross -4.50, net -14.07, net at 2x -23.64; exit stop
- Closed: pulse_fade LTC long ($181); gross +0.46, net -2.55, net at 2x -5.55; exit fading_exit
- Closed: round_number_osler SOL short ($578); gross +8.20, net -1.17, net at 2x -10.53; exit target_at_run_price
- Closed: round_number_osler SOL short ($251); gross -4.50, net -8.61, net at 2x -12.72; exit stop
- Closed: pulse_fade AAVE long ($182); gross -1.25, net -4.31, net at 2x -7.36; exit fading_exit
- Closed: trend_momentum AAVE long ($196); gross +7.59, net +4.27, net at 2x +0.96; exit target
- Closed: pulse_veto AAVE long ($193); gross +7.41, net +4.16, net at 2x +0.90; exit target
- Closed: timing_macro_weekend AAVE long ($195); gross +7.50, net +4.21, net at 2x +0.91; exit target
- Closed: trend_momentum DOT long ($200); gross -5.07, net -8.35, net at 2x -11.64; exit stop
- Closed: pulse_veto DOT long ($195); gross -4.95, net -8.16, net at 2x -11.36; exit stop
- Closed: pulse_fade DOT long ($197); gross -5.00, net -8.25, net at 2x -11.49; exit stop
- Closed: timing_macro_weekend DOT long ($197); gross -5.01, net -8.25, net at 2x -11.50; exit stop
- Closed: round_number_osler BTC short ($320); gross +8.98, net +3.90, net at 2x -1.17; exit target
- Closed: pulse_fade ETH short ($204); gross -5.04, net -8.36, net at 2x -11.68; exit stop_at_run_price
- Closed: timing_hour21 BTC long ($249); gross +0.17, net -3.82, net at 2x -7.81; exit time_stop
- Closed: timing_hour21 ETH long ($273); gross +0.54, net -3.84, net at 2x -8.21; exit time_stop
- Closed: timing_hour21 SOL long ($246); gross +0.57, net -3.40, net at 2x -7.38; exit time_stop
- Closed: trend_momentum BONK long ($162); gross -5.16, net -8.00, net at 2x -10.85; exit stop
- Closed: pulse_veto BONK long ($159); gross -5.06, net -7.84, net at 2x -10.63; exit stop
- Closed: pulse_fade BONK long ($162); gross -5.16, net -8.01, net at 2x -10.85; exit stop
- Closed: timing_macro_weekend BONK long ($161); gross -5.12, net -7.94, net at 2x -10.75; exit stop
- Closed: trend_momentum LTC long ($182); gross -5.05, net -8.01, net at 2x -10.97; exit stop
- Closed: pulse_veto LTC long ($178); gross -4.93, net -7.82, net at 2x -10.70; exit stop
- Closed: timing_macro_weekend LTC long ($180); gross -4.99, net -7.91, net at 2x -10.83; exit stop
- Closed: round_number_osler SOL short ($897); gross +8.27, net -6.24, net at 2x -20.75; exit target
- Closed: round_number_osler SOL long ($891); gross +8.46, net -6.26, net at 2x -20.98; exit target
- Closed: trend_momentum BCH long ($139); gross +0.35, net -1.97, net at 2x -4.28; exit time_stop
- Closed: pulse_veto BCH long ($136); gross +0.34, net -1.92, net at 2x -4.18; exit time_stop
- Closed: timing_macro_weekend BCH long ($138); gross +0.35, net -1.94, net at 2x -4.23; exit time_stop
- Closed: trend_momentum ADA short ($254); gross -4.99, net -9.19, net at 2x -13.39; exit stop
- Closed: pulse_veto ADA short ($248); gross -4.87, net -8.97, net at 2x -13.07; exit stop
- Closed: pulse_fade ADA short ($250); gross -4.90, net -9.03, net at 2x -13.15; exit stop
- Closed: timing_macro_weekend ADA short ($251); gross -4.93, net -9.08, net at 2x -13.23; exit stop
- Closed: trend_momentum WIF short ($177); gross +7.48, net +4.33, net at 2x +1.18; exit target
- Closed: trend_momentum UNI short ($214); gross -4.98, net -8.54, net at 2x -12.09; exit stop
- Closed: pulse_veto WIF short ($173); gross +7.30, net +4.23, net at 2x +1.17; exit target
- Closed: pulse_fade WIF short ($175); gross +7.38, net +4.28, net at 2x +1.18; exit target
- Closed: pulse_fade UNI short ($210); gross -4.89, net -8.39, net at 2x -11.88; exit stop
- Closed: timing_macro_weekend WIF short ($175); gross +7.39, net +4.28, net at 2x +1.18; exit target
- Closed: timing_macro_weekend UNI short ($212); gross -4.92, net -8.43, net at 2x -11.95; exit stop
- Closed: pulse_veto BONK short ($194); gross -4.86, net -8.36, net at 2x -11.86; exit stop
- Closed: pulse_fade BONK short ($134); gross -3.38, net -5.81, net at 2x -8.24; exit stop
- Closed: trend_momentum LINK short ($221); gross -5.00, net -8.69, net at 2x -12.38; exit stop
- Closed: pulse_veto LINK short ($216); gross -4.88, net -8.48, net at 2x -12.09; exit stop
- Closed: pulse_fade LINK short ($218); gross -4.93, net -8.57, net at 2x -12.21; exit stop
- Closed: timing_macro_weekend LINK short ($218); gross -4.94, net -8.58, net at 2x -12.23; exit stop
- Closed: round_number_osler SOL short ($760); gross +8.10, net -4.13, net at 2x -16.35; exit target
- Closed: round_number_osler BTC short ($371); gross -4.40, net -10.38, net at 2x -16.36; exit stop
- Closed: pulse_fade DOT long ($167); gross -3.12, net -6.03, net at 2x -8.93; exit fading_exit
- Closed: round_number_osler SOL short ($419); gross -4.61, net -11.46, net at 2x -18.31; exit stop_at_run_price
- Closed: trend_momentum DOT long ($171); gross -4.85, net -7.80, net at 2x -10.74; exit stop
- Closed: pulse_veto DOT long ($167); gross -4.74, net -7.61, net at 2x -10.48; exit stop
- Closed: timing_macro_weekend DOT long ($169); gross -4.80, net -7.70, net at 2x -10.61; exit stop
- Closed: timing_hour21 BTC long ($258); gross -0.63, net -4.77, net at 2x -8.91; exit time_stop
- Closed: timing_hour21 ETH long ($259); gross -1.40, net -5.53, net at 2x -9.67; exit time_stop
- Closed: timing_hour21 SOL long ($252); gross -3.00, net -7.10, net at 2x -11.19; exit time_stop
- Closed: round_number_osler BTC long ($484); gross -4.29, net -12.03, net at 2x -19.77; exit stop
- Closed: round_number_osler SOL long ($341); gross -4.27, net -9.75, net at 2x -15.23; exit stop
- Closed: trend_momentum XLM short ($215); gross -4.83, net -8.43, net at 2x -12.03; exit stop
- Closed: pulse_veto XLM short ($199); gross -4.72, net -8.01, net at 2x -11.30; exit stop
- Closed: pulse_fade XLM short ($209); gross -4.70, net -8.21, net at 2x -11.71; exit stop
- Closed: trend_momentum SOL short ($196); gross +7.24, net +4.12, net at 2x +1.01; exit target
- Closed: pulse_veto SOL short ($191); gross +7.07, net +4.03, net at 2x +0.99; exit target
- Closed: pulse_fade SOL short ($191); gross +7.07, net +4.03, net at 2x +0.99; exit target
- Closed: timing_macro_weekend SOL short ($193); gross +7.14, net +4.07, net at 2x +1.00; exit target
- Closed: trend_momentum DOGE short ($192); gross +7.25, net +4.22, net at 2x +1.20; exit target
- Closed: pulse_veto DOGE short ($188); gross +7.08, net +4.12, net at 2x +1.17; exit target
- Closed: pulse_fade DOGE short ($187); gross +7.06, net +4.11, net at 2x +1.16; exit target
- Closed: trend_momentum LTC long ($162); gross +7.16, net +4.40, net at 2x +1.64; exit target
- Closed: pulse_veto LTC long ($158); gross +6.99, net +4.29, net at 2x +1.60; exit target
- Closed: timing_macro_weekend LTC long ($161); gross +7.11, net +4.37, net at 2x +1.63; exit target
- Closed: trend_momentum LINK short ($197); gross -4.80, net -8.05, net at 2x -11.31; exit stop
- Closed: trend_momentum BTC short ($208); gross -4.82, net -8.20, net at 2x -11.58; exit stop
- Closed: pulse_veto LINK short ($192); gross -4.69, net -7.86, net at 2x -11.03; exit stop
- Closed: pulse_fade LINK short ($192); gross -4.68, net -7.86, net at 2x -11.03; exit stop
- Closed: pulse_fade BTC short ($194); gross -4.49, net -7.64, net at 2x -10.80; exit stop
- Closed: trend_momentum LTC long ($136); gross -4.76, net -6.96, net at 2x -9.15; exit stop
- Closed: pulse_veto LTC long ($133); gross -4.66, net -6.80, net at 2x -8.95; exit stop
- Closed: timing_macro_weekend LTC long ($136); gross -4.76, net -6.96, net at 2x -9.15; exit stop
- Closed: timing_hour21 BTC long ($277); gross +0.79, net -3.66, net at 2x -8.11; exit time_stop
- Closed: timing_hour21 ETH long ($271); gross +0.42, net -3.92, net at 2x -8.25; exit time_stop
- Closed: timing_hour21 SOL long ($250); gross +2.92, net -1.15, net at 2x -5.22; exit time_stop
- Closed: pulse_veto ETH short ($195); gross -4.71, net -7.87, net at 2x -11.02; exit stop
- Closed: timing_macro_weekend SUI short ($180); gross -4.53, net -7.52, net at 2x -10.52; exit stop
- Closed: trend_momentum BONK long ($197); gross -4.69, net -8.16, net at 2x -11.62; exit stop
- Closed: pulse_veto BONK long ($192); gross -4.58, net -7.96, net at 2x -11.34; exit stop
- Closed: pulse_fade XRP short ($212); gross -4.34, net -7.78, net at 2x -11.22; exit stop
- Closed: pulse_fade BONK long ($191); gross -4.57, net -7.95, net at 2x -11.32; exit stop
- Closed: timing_macro_weekend DOGE short ($196); gross -4.76, net -7.96, net at 2x -11.15; exit stop
- Closed: trend_momentum AAVE short ($166); gross -4.33, net -7.15, net at 2x -9.96; exit stop
- Closed: pulse_veto AAVE short ($151); gross -3.94, net -6.51, net at 2x -9.07; exit stop
- Closed: pulse_fade AAVE short ($151); gross -3.93, net -6.49, net at 2x -9.04; exit stop
- Closed: trend_momentum AVAX long ($208); gross -4.67, net -8.02, net at 2x -11.37; exit stop
- Closed: pulse_veto AVAX long ($203); gross -4.56, net -7.83, net at 2x -11.09; exit stop
- Closed: trend_momentum UNI short ($175); gross -2.60, net -5.52, net at 2x -8.43; exit time_stop
- Closed: trend_momentum ADA short ($184); gross +1.49, net -1.54, net at 2x -4.56; exit time_stop
- Closed: pulse_veto UNI short ($171); gross -2.54, net -5.39, net at 2x -8.23; exit time_stop
- Closed: pulse_veto ADA short ($191); gross +1.54, net -1.60, net at 2x -4.73; exit time_stop
- Closed: pulse_fade UNI short ($171); gross -2.54, net -5.39, net at 2x -8.23; exit time_stop
- Closed: pulse_fade ADA short ($181); gross +1.46, net -1.51, net at 2x -4.48; exit time_stop
- Closed: timing_macro_weekend UNI short ($173); gross -2.57, net -5.44, net at 2x -8.31; exit time_stop
- Closed: timing_macro_weekend ADA short ($214); gross +1.73, net -1.79, net at 2x -5.31; exit time_stop
- Closed: timing_hour21 BTC long ($478); gross -2.60, net -10.23, net at 2x -17.86; exit time_stop
- Closed: timing_hour21 ETH long ($426); gross -1.64, net -8.49, net at 2x -15.34; exit time_stop
- Closed: round_number_osler SOL long ($353); gross -4.18, net -9.87, net at 2x -15.55; exit stop
- Closed: pulse_fade WIF short ($213); gross -4.50, net -8.24, net at 2x -11.98; exit stop_at_run_price
- Closed: trend_momentum UNI long ($275); gross +8.41, net +3.71, net at 2x -0.99; exit target_at_run_price
- Closed: pulse_veto UNI long ($268); gross +8.22, net +3.63, net at 2x -0.97; exit target_at_run_price
- Closed: pulse_fade UNI long ($178); gross -1.48, net -4.39, net at 2x -7.31; exit fading_exit
- Closed: pulse_fade AAVE long ($154); gross -1.57, net -4.16, net at 2x -6.75; exit fading_exit
- Closed: trend_momentum BTC long ($358); gross -4.59, net -10.31, net at 2x -16.04; exit stop
- Closed: trend_momentum ETH long ($369); gross -4.57, net -10.48, net at 2x -16.39; exit stop
- Closed: trend_momentum XRP long ($185); gross -2.29, net -5.25, net at 2x -8.20; exit stop
- Closed: pulse_veto XRP long ($362); gross -4.48, net -10.28, net at 2x -16.08; exit stop
- Closed: pulse_fade BTC long ($346); gross -4.44, net -9.97, net at 2x -15.50; exit stop
- Closed: pulse_fade DOGE long ($301); gross -4.38, net -9.23, net at 2x -14.08; exit stop
- Closed: pulse_veto DOGE long ($317); gross -4.47, net -9.58, net at 2x -14.69; exit stop
- Closed: pulse_veto UNI long ($179); gross -4.68, net -7.60, net at 2x -10.52; exit stop_at_run_price
- Closed: pulse_veto AAVE long ($31); gross -0.90, net -1.42, net at 2x -1.94; exit stop
- Closed: round_number_osler SOL short ($516); gross +5.16, net -3.24, net at 2x -11.64; exit target
- Closed: round_number_osler SOL short ($513); gross +4.47, net -3.83, net at 2x -12.14; exit target_at_run_price
- Closed: timing_hour21 BTC long ($439); gross -1.64, net -8.66, net at 2x -15.68; exit time_stop
- Closed: timing_hour21 ETH long ($447); gross -1.50, net -8.64, net at 2x -15.78; exit time_stop
- Closed: round_number_osler BTC long ($308); gross -1.10, net -6.02, net at 2x -10.94; exit time_stop
- Closed: trend_momentum AVAX short ($281); gross -4.46, net -9.14, net at 2x -13.82; exit stop
- Closed: trend_momentum SUI short ($286); gross -4.45, net -9.15, net at 2x -13.86; exit stop
- Closed: pulse_veto AVAX short ($274); gross -4.34, net -8.89, net at 2x -13.45; exit stop
- Closed: pulse_veto SUI short ($278); gross -4.33, net -8.91, net at 2x -13.49; exit stop
- Closed: pulse_fade AVAX short ($271); gross -4.30, net -8.81, net at 2x -13.33; exit stop
- Closed: pulse_fade SUI short ($275); gross -4.29, net -8.82, net at 2x -13.36; exit stop
- Closed: timing_macro_weekend AVAX short ($293); gross -4.65, net -9.54, net at 2x -14.42; exit stop
- Closed: timing_macro_weekend SUI short ($298); gross -4.64, net -9.55, net at 2x -14.46; exit stop
- Closed: round_number_osler SOL short ($342); gross -4.09, net -9.69, net at 2x -15.29; exit stop
- Closed: trend_momentum WIF long ($99); gross -1.66, net -3.44, net at 2x -5.22; exit stop
- Closed: pulse_veto WIF long ($97); gross -1.62, net -3.36, net at 2x -5.10; exit stop
- Closed: pulse_fade DOT long ($203); gross -2.87, net -6.34, net at 2x -9.82; exit fading_exit
- Closed: pulse_fade WIF long ($96); gross -1.61, net -3.33, net at 2x -5.05; exit stop
- Closed: timing_macro_weekend WIF long ($104); gross -1.74, net -3.60, net at 2x -5.47; exit stop
- Closed: trend_momentum DOT long ($211); gross -4.43, net -7.90, net at 2x -11.36; exit stop
- Closed: pulse_veto DOT long ($205); gross -4.31, net -7.68, net at 2x -11.05; exit stop
- Closed: timing_macro_weekend DOT long ($220); gross -4.63, net -8.24, net at 2x -11.85; exit stop
- Closed: round_number_osler BTC short ($804); gross -3.55, net -16.58, net at 2x -29.61; exit stop
- Closed: timing_hour21 BTC long ($345); gross -4.36, net -9.89, net at 2x -15.42; exit stop
- Closed: timing_hour21 ETH long ($299); gross -4.35, net -9.10, net at 2x -13.86; exit stop
- Closed: timing_hour21 SOL long ($223); gross -3.39, net -6.97, net at 2x -10.56; exit stop
- Closed: round_number_osler SOL long ($236); gross -3.94, net -7.72, net at 2x -11.50; exit stop
- Closed: round_number_osler BTC short ($426); gross +7.80, net +1.02, net at 2x -5.76; exit target
- Closed: round_number_osler SOL long ($359); gross -1.60, net -7.40, net at 2x -13.20; exit stop_gap
- Closed: pulse_veto AAVE short ($167); gross -4.23, net -7.01, net at 2x -9.80; exit stop_at_run_price
- Closed: pulse_fade AAVE short ($166); gross -4.20, net -6.96, net at 2x -9.72; exit stop_at_run_price
- Closed: timing_macro_weekend AAVE short ($179); gross -4.54, net -7.52, net at 2x -10.51; exit stop_at_run_price
- Closed: trend_momentum AAVE short ($171); gross -4.31, net -7.16, net at 2x -10.01; exit stop
- Closed: trend_momentum BTC short ($201); gross -4.30, net -7.55, net at 2x -10.81; exit stop
- Closed: trend_momentum BCH short ($240); gross -4.31, net -8.30, net at 2x -12.30; exit stop
- Closed: trend_momentum WIF short ($56); gross -1.57, net -2.62, net at 2x -3.68; exit stop
- Closed: pulse_veto BTC short ($195); gross -4.18, net -7.35, net at 2x -10.52; exit stop
- Closed: pulse_veto BCH short ($233); gross -4.20, net -8.08, net at 2x -11.97; exit stop
- Closed: pulse_veto WIF short ($55); gross -1.52, net -2.54, net at 2x -3.56; exit stop
- Closed: pulse_fade BTC short ($194); gross -4.15, net -7.29, net at 2x -10.43; exit stop
- Closed: pulse_fade BCH short ($231); gross -4.16, net -8.02, net at 2x -11.87; exit stop
- Closed: pulse_fade WIF short ($54); gross -1.51, net -2.52, net at 2x -3.53; exit stop
- Closed: timing_macro_weekend BTC short ($209); gross -4.49, net -7.88, net at 2x -11.28; exit stop
- Closed: timing_macro_weekend BCH short ($250); gross -4.50, net -8.66, net at 2x -12.83; exit stop
- Closed: timing_macro_weekend WIF short ($59); gross -1.63, net -2.72, net at 2x -3.82; exit stop
- Closed: round_number_osler SOL long ($425); gross -4.19, net -11.07, net at 2x -17.96; exit stop_at_run_price
- Closed: round_number_osler BTC long ($346); gross -3.87, net -9.38, net at 2x -14.90; exit stop
- Closed: pulse_veto LTC short ($144); gross -5.01, net -7.42, net at 2x -9.84; exit stop_at_run_price
- Closed: pulse_fade LTC short ($143); gross -4.97, net -7.36, net at 2x -9.76; exit stop_at_run_price
- Closed: timing_macro_weekend LTC short ($154); gross -5.37, net -7.96, net at 2x -10.55; exit stop_at_run_price
- Closed: timing_hour21 BTC long ($235); gross -4.12, net -7.86, net at 2x -11.59; exit time_stop
- Closed: timing_hour21 ETH long ($240); gross -2.84, net -6.65, net at 2x -10.47; exit time_stop
- Closed: timing_hour21 SOL long ($238); gross -3.18, net -7.03, net at 2x -10.87; exit time_stop
- Closed: trend_momentum SUI short ($197); gross +6.45, net +3.30, net at 2x +0.15; exit target
- Closed: pulse_veto SUI short ($192); gross +6.28, net +3.21, net at 2x +0.14; exit target
- Closed: pulse_fade SUI short ($190); gross +6.23, net +3.19, net at 2x +0.14; exit target
- Closed: timing_macro_weekend SUI short ($206); gross +6.73, net +3.44, net at 2x +0.15; exit target
- Closed: round_number_osler SOL short ($342); gross -1.79, net -7.36, net at 2x -12.94; exit stop
- Closed: round_number_osler ETH short ($216); gross -4.09, net -7.58, net at 2x -11.07; exit stop_at_run_price
- Closed: round_number_osler BTC short ($192); gross -3.76, net -6.87, net at 2x -9.97; exit stop
- Closed: round_number_osler SOL long ($254); gross -3.69, net -7.82, net at 2x -11.94; exit stop
- Closed: pulse_fade LTC long ($116); gross -4.00, net -5.88, net at 2x -7.76; exit stop
- Closed: pulse_fade PEPE long ($136); gross -1.36, net -3.59, net at 2x -5.83; exit fading_exit
- Closed: trend_momentum XLM short ($228); gross +6.30, net +2.61, net at 2x -1.09; exit target
- Closed: trend_momentum LTC long ($135); gross -4.65, net -6.85, net at 2x -9.05; exit stop_at_run_price
- Closed: pulse_veto XLM short ($220); gross +6.08, net +2.51, net at 2x -1.05; exit target
- Closed: pulse_veto LTC long ($130); gross -4.48, net -6.60, net at 2x -8.72; exit stop_at_run_price
- Closed: pulse_fade XLM short ($218); gross +6.03, net +2.49, net at 2x -1.04; exit target
- Closed: timing_macro_weekend XLM short ($236); gross +6.52, net +2.70, net at 2x -1.13; exit target
- Closed: timing_macro_weekend LTC long ($139); gross -4.80, net -7.08, net at 2x -9.35; exit stop_at_run_price
- Closed: trend_momentum ETH short ($158); gross -4.16, net -6.76, net at 2x -9.36; exit stop
- Closed: pulse_veto ETH short ($152); gross -4.01, net -6.51, net at 2x -9.01; exit stop
- Closed: pulse_fade ETH short ($151); gross -3.99, net -6.48, net at 2x -8.96; exit stop
- Closed: timing_macro_weekend ETH short ($163); gross -4.31, net -6.99, net at 2x -9.68; exit stop
- Closed: timing_hour21 BTC long ($215); gross +1.57, net -1.88, net at 2x -5.33; exit time_stop
- Closed: timing_hour21 ETH long ($205); gross +1.37, net -1.94, net at 2x -5.26; exit time_stop
- Closed: timing_hour21 SOL long ($218); gross +2.19, net -1.36, net at 2x -4.91; exit time_stop
- Closed: pulse_fade AVAX long ($133); gross +1.76, net -0.43, net at 2x -2.63; exit fading_exit
- Closed: round_number_osler BTC short ($656); gross -9.14, net -19.72, net at 2x -30.29; exit stop_at_run_price
- Closed: trend_momentum DOGE short ($167); gross -4.19, net -6.91, net at 2x -9.62; exit stop
- Closed: trend_momentum PEPE long ($142); gross +6.27, net +3.89, net at 2x +1.51; exit target
- Closed: trend_momentum XRP short ($184); gross -3.61, net -6.61, net at 2x -9.61; exit stop
- Closed: pulse_veto PEPE long ($137); gross +6.06, net +3.76, net at 2x +1.45; exit target
- Closed: pulse_veto XRP short ($203); gross -4.00, net -7.31, net at 2x -10.62; exit stop
- Closed: pulse_fade DOGE short ($160); gross -4.00, net -6.60, net at 2x -9.19; exit stop
- Closed: pulse_fade XRP short ($202); gross -3.98, net -7.27, net at 2x -10.56; exit stop
- Closed: timing_macro_weekend DOGE short ($173); gross -4.33, net -7.14, net at 2x -9.95; exit stop
- Closed: timing_macro_weekend PEPE long ($147); gross +6.49, net +4.02, net at 2x +1.56; exit target
- Closed: timing_macro_weekend XRP short ($191); gross -3.77, net -6.89, net at 2x -10.01; exit stop
- Closed: round_number_osler SOL long ($62); gross +0.57, net -0.43, net at 2x -1.44; exit target
- Closed: trend_momentum SOL short ($184); gross -4.16, net -7.20, net at 2x -10.25; exit stop
- Closed: pulse_veto SOL short ($177); gross -4.00, net -6.93, net at 2x -9.86; exit stop
- Closed: pulse_fade SOL short ($176); gross -3.98, net -6.90, net at 2x -9.81; exit stop
- Closed: timing_macro_weekend SOL short ($190); gross -4.30, net -7.45, net at 2x -10.59; exit stop
- Closed: pulse_fade AAVE long ($150); gross -0.01, net -2.52, net at 2x -5.03; exit fading_exit
- Closed: pulse_veto XLM short ($131); gross -2.42, net -4.61, net at 2x -6.79; exit stop
- Closed: pulse_fade XLM short ($108); gross -1.99, net -3.78, net at 2x -5.56; exit stop
- Closed: trend_momentum AVAX long ($139); gross +4.40, net +2.09, net at 2x -0.22; exit target
- Closed: trend_momentum AAVE long ($160); gross +6.11, net +3.38, net at 2x +0.65; exit target
- Closed: pulse_veto AAVE long ($154); gross +5.90, net +3.27, net at 2x +0.63; exit target
- Closed: pulse_fade AVAX long ($170); gross +2.53, net -0.27, net at 2x -3.07; exit fading_exit
- Closed: timing_macro_weekend AVAX long ($143); gross +4.52, net +2.15, net at 2x -0.22; exit target
- Closed: timing_macro_weekend AAVE long ($165); gross +6.32, net +3.50, net at 2x +0.67; exit target
- Closed: trend_momentum ADA long ($197); gross +6.13, net +2.84, net at 2x -0.45; exit target
- Closed: pulse_veto ADA long ($188); gross +5.85, net +2.71, net at 2x -0.42; exit target
- Closed: timing_macro_weekend ADA long ($204); gross +6.34, net +2.94, net at 2x -0.46; exit target
- Closed: trend_momentum BONK long ($147); gross +6.10, net +3.45, net at 2x +0.80; exit target
- Closed: pulse_fade BONK long ($138); gross +5.75, net +3.26, net at 2x +0.77; exit target
- Closed: timing_macro_weekend BONK long ($152); gross +6.31, net +3.57, net at 2x +0.83; exit target
- Closed: pulse_veto ADA long ($187); gross -4.24, net -7.28, net at 2x -10.33; exit stop_at_run_price
- Closed: trend_momentum LINK long ($170); gross +6.07, net +3.20, net at 2x +0.34; exit target
- Closed: trend_momentum ETH long ($197); gross +6.21, net +2.97, net at 2x -0.26; exit target
- Closed: pulse_veto AVAX long ($175); gross +5.91, net +3.01, net at 2x +0.11; exit target
- Closed: pulse_veto LINK long ($165); gross +5.86, net +3.08, net at 2x +0.31; exit target
- Closed: pulse_veto BONK long ($141); gross +5.85, net +3.28, net at 2x +0.72; exit target
- Closed: timing_macro_weekend LINK long ($177); gross +6.28, net +3.30, net at 2x +0.33; exit target
- Closed: timing_macro_weekend ETH long ($204); gross +6.42, net +3.08, net at 2x -0.27; exit target
- Closed: pulse_veto ETH long ($183); gross +5.74, net +2.75, net at 2x -0.23; exit target
- Closed: pulse_veto XRP long ($197); gross +5.96, net +2.74, net at 2x -0.47; exit target
- Closed: pulse_veto UNI long ($165); gross -4.00, net -6.72, net at 2x -9.45; exit stop
- Closed: timing_hour21 BTC long ($236); gross -3.31, net -7.06, net at 2x -10.82; exit time_stop
- Closed: timing_hour21 ETH long ($220); gross -4.82, net -8.30, net at 2x -11.78; exit stop_at_run_price
- Closed: timing_hour21 SOL long ($243); gross -5.21, net -9.11, net at 2x -13.00; exit stop_at_run_price
- Closed: pulse_veto DOGE long ($183); gross -3.96, net -6.93, net at 2x -9.91; exit stop
- Closed: round_number_osler BTC long ($326); gross -3.39, net -8.59, net at 2x -13.79; exit stop_at_run_price
- Closed: trend_momentum BTC long ($185); gross -4.14, net -7.07, net at 2x -9.99; exit stop
- Closed: trend_momentum ETH long ($168); gross -4.14, net -6.81, net at 2x -9.48; exit stop
- Closed: timing_macro_weekend BTC long ($191); gross -4.29, net -7.31, net at 2x -10.33; exit stop
- Closed: timing_macro_weekend ETH long ($174); gross -4.28, net -7.04, net at 2x -9.81; exit stop
- Closed: round_number_osler SOL short ($379); gross +7.03, net +0.96, net at 2x -5.11; exit target
- Closed: pulse_veto XLM long ($155); gross -3.93, net -6.41, net at 2x -8.89; exit stop
- Closed: trend_momentum ADA long ($186); gross -4.11, net -7.16, net at 2x -10.21; exit stop
- Closed: timing_macro_weekend ADA long ($192); gross -4.25, net -7.40, net at 2x -10.56; exit stop
- Closed: pulse_veto AVAX long ($110); gross -2.10, net -3.87, net at 2x -5.65; exit stop
- Closed: round_number_osler BTC short ($206); gross -3.48, net -6.81, net at 2x -10.14; exit stop
- Closed: round_number_osler SOL short ($209); gross -3.47, net -6.87, net at 2x -10.28; exit stop
- Closed: pulse_fade BCH short ($163); gross -3.82, net -6.58, net at 2x -9.35; exit stop
- Closed: trend_momentum AAVE long ($145); gross +6.12, net +3.59, net at 2x +1.06; exit target
- Closed: pulse_veto TRUMP short ($121); gross -3.86, net -6.02, net at 2x -8.18; exit stop
- Closed: pulse_fade TRUMP short ($119); gross -3.83, net -5.96, net at 2x -8.10; exit stop
- Closed: pulse_fade SUI long ($148); gross +0.97, net -1.46, net at 2x -3.89; exit fading_exit
- Closed: timing_macro_weekend AAVE long ($150); gross +6.33, net +3.71, net at 2x +1.09; exit target
- Closed: trend_momentum PEPE long ($117); gross +6.09, net +4.13, net at 2x +2.16; exit target
- Closed: pulse_veto PEPE long ($113); gross +5.89, net +3.99, net at 2x +2.09; exit target
- Closed: pulse_fade AAVE long ($148); gross +6.04, net +3.49, net at 2x +0.94; exit target_at_run_price
- Closed: timing_macro_weekend PEPE long ($121); gross +6.30, net +4.27, net at 2x +2.24; exit target
- Closed: trend_momentum PEPE long ($133); gross +6.68, net +4.41, net at 2x +2.14; exit target_at_run_price
- Closed: pulse_veto PEPE long ($126); gross +6.33, net +4.18, net at 2x +2.03; exit target_at_run_price
- Closed: pulse_fade LTC long ($145); gross +0.58, net -1.81, net at 2x -4.19; exit fading_exit
- Closed: trend_momentum LINK long ($163); gross +6.07, net +3.34, net at 2x +0.61; exit target
- Closed: trend_momentum SUI long ($160); gross +6.08, net +3.44, net at 2x +0.80; exit target
- Closed: trend_momentum DOGE long ($169); gross +6.11, net +3.31, net at 2x +0.51; exit target
- Closed: pulse_veto LINK long ($155); gross +5.78, net +3.18, net at 2x +0.58; exit target
- Closed: pulse_fade AAVE long ($130); gross +0.26, net -1.93, net at 2x -4.11; exit fading_exit
- Closed: timing_macro_weekend LINK long ($169); gross +6.28, net +3.45, net at 2x +0.63; exit target
- Closed: timing_macro_weekend SUI long ($165); gross +6.29, net +3.56, net at 2x +0.82; exit target
- Closed: timing_macro_weekend DOGE long ($174); gross +6.32, net +3.43, net at 2x +0.53; exit target
- Closed: pulse_fade LINK long ($139); gross +0.78, net -1.54, net at 2x -3.85; exit fading_exit
- Closed: pulse_fade ADA long ($150); gross +2.78, net +0.26, net at 2x -2.26; exit fading_exit
- Closed: round_number_osler BTC short ($509); gross -2.53, net -10.72, net at 2x -18.90; exit stop
- Closed: pulse_fade LTC long ($149); gross +2.06, net -0.38, net at 2x -2.82; exit fading_exit
- Closed: pulse_fade ETH long ($133); gross +3.54, net +1.38, net at 2x -0.79; exit fading_exit
- Closed: pulse_fade DOGE long ($158); gross +0.83, net -1.71, net at 2x -4.25; exit fading_exit
- Closed: round_number_osler BTC long ($460); gross -3.37, net -10.71, net at 2x -18.05; exit stop
- Closed: pulse_fade BTC long ($153); gross +0.33, net -2.12, net at 2x -4.58; exit fading_exit
- Closed: pulse_fade XRP long ($165); gross -1.35, net -4.00, net at 2x -6.64; exit fading_exit
- Closed: pulse_fade SOL long ($136); gross +2.63, net +0.41, net at 2x -1.82; exit fading_exit
- Closed: timing_hour21 BTC long ($349); gross -1.28, net -6.85, net at 2x -12.43; exit time_stop
- Closed: timing_hour21 ETH long ($264); gross +0.21, net -4.01, net at 2x -8.24; exit time_stop
- Closed: timing_hour21 SOL long ($178); gross -0.06, net -2.93, net at 2x -5.80; exit time_stop
- Closed: pulse_fade UNI long ($151); gross -0.39, net -2.90, net at 2x -5.42; exit fading_exit
- Closed: pulse_fade LTC long ($173); gross -2.27, net -5.08, net at 2x -7.89; exit fading_exit
- Closed: trend_momentum ADA long ($164); gross -4.16, net -6.83, net at 2x -9.49; exit stop
- Closed: round_number_osler BTC short ($488); gross +6.23, net -1.57, net at 2x -9.37; exit target
- Closed: trend_momentum SOL long ($149); gross +6.21, net +3.74, net at 2x +1.27; exit target
- Closed: pulse_veto SOL long ($140); gross +5.85, net +3.52, net at 2x +1.19; exit target
- Closed: pulse_veto DOGE long ($160); gross +5.84, net +3.17, net at 2x +0.50; exit target
- Closed: round_number_osler SOL long ($171); gross +6.82, net +3.98, net at 2x +1.15; exit target
- Closed: trend_momentum BTC long ($169); gross -4.17, net -6.85, net at 2x -9.53; exit stop
- Closed: trend_momentum DOGE long ($161); gross -4.16, net -6.73, net at 2x -9.30; exit stop
- Closed: pulse_veto BTC long ($159); gross -3.92, net -6.44, net at 2x -8.96; exit stop
- Closed: pulse_veto DOGE long ($107); gross -1.95, net -3.70, net at 2x -5.44; exit stop_gap
- Closed: pulse_fade SOL long ($209); gross -1.94, net -5.33, net at 2x -8.72; exit fading_exit
- Closed: pulse_fade DOGE long ($204); gross -3.71, net -7.01, net at 2x -10.32; exit stop_gap
- Closed: trend_momentum ETH long ($145); gross +1.14, net -1.19, net at 2x -3.52; exit time_stop
- Closed: trend_momentum SOL long ($234); gross -4.12, net -7.86, net at 2x -11.60; exit stop
- Closed: pulse_veto ETH long ($137); gross +1.08, net -1.12, net at 2x -3.32; exit time_stop
- Closed: pulse_veto SOL long ($222); gross -3.91, net -7.46, net at 2x -11.01; exit stop
- Closed: timing_macro_weekend ETH long ($150); gross +1.18, net -1.23, net at 2x -3.63; exit time_stop
- Closed: timing_hour21 BTC long ($340); gross -3.91, net -9.33, net at 2x -14.76; exit stop
- Closed: timing_hour21 ETH long ($273); gross -3.89, net -8.23, net at 2x -12.57; exit stop
- Closed: timing_hour21 SOL long ($163); gross -2.29, net -4.93, net at 2x -7.57; exit stop
- Closed: pulse_veto ADA long ($155); gross -2.72, net -5.26, net at 2x -7.80; exit time_stop
- Closed: pulse_veto AVAX short ($224); gross +5.73, net +2.08, net at 2x -1.58; exit target
- Closed: round_number_osler SOL short ($195); gross +7.78, net +4.69, net at 2x +1.60; exit target
- Closed: round_number_osler ETH short ($297); gross +2.83, net -1.90, net at 2x -6.62; exit target_at_run_price
- Closed: trend_momentum XRP short ($211); gross +6.01, net +2.67, net at 2x -0.67; exit target
- Closed: pulse_veto XRP short ($170); gross +4.82, net +2.14, net at 2x -0.54; exit target
- Closed: pulse_fade XRP short ($190); gross +5.40, net +2.40, net at 2x -0.60; exit target
- Closed: timing_macro_weekend XRP short ($224); gross +6.37, net +2.83, net at 2x -0.71; exit target
- Closed: round_number_osler BTC short ($190); gross +6.63, net +3.65, net at 2x +0.67; exit target
- Closed: round_number_osler BTC long ($669); gross -3.94, net -14.68, net at 2x -25.42; exit stop_at_run_price
- Closed: trend_momentum ADA short ($12); gross +0.33, net +0.14, net at 2x -0.06; exit target
- Closed: pulse_fade ADA short ($11); gross +0.30, net +0.12, net at 2x -0.05; exit target
- Closed: timing_macro_weekend ADA short ($13); gross +0.35, net +0.15, net at 2x -0.06; exit target
- Closed: trend_momentum BTC short ($211); gross +6.04, net +2.71, net at 2x -0.62; exit target
- Closed: pulse_veto BTC short ($200); gross +5.71, net +2.56, net at 2x -0.59; exit target
- Closed: pulse_veto ADA short ($57); gross +1.67, net +0.74, net at 2x -0.20; exit target
- Closed: pulse_fade BTC short ($190); gross +5.42, net +2.43, net at 2x -0.56; exit target
- Closed: timing_macro_weekend BTC short ($224); gross +6.40, net +2.87, net at 2x -0.66; exit target
- Closed: timing_hour21 BTC long ($303); gross +0.82, net -4.04, net at 2x -8.89; exit time_stop
- Closed: timing_hour21 ETH long ($252); gross +0.99, net -3.05, net at 2x -7.09; exit time_stop
- Closed: timing_hour21 SOL long ($200); gross +1.88, net -1.37, net at 2x -4.61; exit time_stop
- Closed: round_number_osler BTC short ($431); gross -3.27, net -10.21, net at 2x -17.15; exit stop
- Closed: round_number_osler SOL short ($644); gross +4.06, net -6.39, net at 2x -16.83; exit target_at_run_price
- Closed: trend_momentum ETH short ($176); gross +6.02, net +3.23, net at 2x +0.43; exit target
- Closed: pulse_veto ETH short ($167); gross +5.70, net +3.05, net at 2x +0.41; exit target
- Closed: pulse_fade ETH short ($158); gross +5.41, net +2.90, net at 2x +0.39; exit target
- Closed: timing_macro_weekend ETH short ($187); gross +6.39, net +3.42, net at 2x +0.46; exit target
- Closed: round_number_osler BTC long ($242); gross -3.19, net -7.03, net at 2x -10.87; exit stop
- Closed: round_number_osler ETH short ($339); gross +6.99, net +1.56, net at 2x -3.87; exit target_gap
- Closed: round_number_osler SOL short ($53); gross +0.90, net +0.05, net at 2x -0.80; exit target_gap
- Closed: round_number_osler BTC short ($249); gross -1.01, net -5.00, net at 2x -8.99; exit stop
- Closed: trend_momentum AAVE short ($194); gross +6.00, net +2.82, net at 2x -0.36; exit target
- Closed: pulse_fade AAVE short ($174); gross +5.39, net +2.53, net at 2x -0.32; exit target
- Closed: timing_macro_weekend AAVE short ($205); gross +6.36, net +2.99, net at 2x -0.38; exit target
- Closed: pulse_veto WIF short ($160); gross +5.80, net +2.99, net at 2x +0.18; exit target_at_run_price
- Closed: trend_momentum XRP short ($226); gross -3.72, net -7.41, net at 2x -11.09; exit stop
- Closed: trend_momentum ADA short ($19); gross +0.49, net +0.18, net at 2x -0.13; exit target
- Closed: trend_momentum SOL short ($205); gross -3.83, net -7.19, net at 2x -10.54; exit stop
- Closed: trend_momentum AVAX short ($178); gross -2.88, net -5.82, net at 2x -8.76; exit stop
- Closed: trend_momentum AAVE short ($198); gross -4.00, net -7.29, net at 2x -10.58; exit stop
- Closed: pulse_veto SOL short ($174); gross -3.82, net -6.66, net at 2x -9.50; exit stop
- Closed: pulse_veto DOGE short ($206); gross -3.85, net -7.25, net at 2x -10.64; exit stop
- Closed: pulse_veto ADA short ($69); gross +1.83, net +0.69, net at 2x -0.44; exit target
- Closed: pulse_veto XRP short ($176); gross -3.06, net -5.93, net at 2x -8.80; exit stop
- Closed: pulse_veto AAVE short ($157); gross -3.18, net -5.79, net at 2x -8.41; exit stop
- Closed: pulse_fade XRP short ($203); gross -3.34, net -6.65, net at 2x -9.96; exit stop
- Closed: pulse_fade ADA short ($17); gross +0.44, net +0.16, net at 2x -0.11; exit target
- Closed: pulse_fade SOL short ($184); gross -3.44, net -6.44, net at 2x -9.45; exit stop
- Closed: pulse_fade AVAX short ($160); gross -2.59, net -5.24, net at 2x -7.88; exit stop
- Closed: pulse_fade AAVE short ($178); gross -3.59, net -6.55, net at 2x -9.50; exit stop
- Closed: timing_macro_weekend XRP short ($240); gross -3.95, net -7.85, net at 2x -11.76; exit stop
- Closed: timing_macro_weekend ADA short ($20); gross +0.52, net +0.19, net at 2x -0.13; exit target
- Closed: timing_macro_weekend SOL short ($217); gross -4.06, net -7.61, net at 2x -11.15; exit stop
- Closed: timing_macro_weekend AVAX short ($189); gross -3.06, net -6.18, net at 2x -9.30; exit stop
- Closed: timing_macro_weekend AAVE short ($210); gross -4.24, net -7.73, net at 2x -11.22; exit stop
- Closed: round_number_osler SOL short ($208); gross +5.29, net +1.97, net at 2x -1.36; exit target
- Closed: round_number_osler ETH short ($233); gross -1.16, net -4.93, net at 2x -8.70; exit stop
- Closed: timing_hour21 BTC long ($257); gross +0.97, net -3.15, net at 2x -7.26; exit time_stop
- Closed: timing_hour21 ETH long ($248); gross +1.27, net -2.75, net at 2x -6.77; exit time_stop
- Closed: timing_hour21 SOL long ($218); gross +0.44, net -3.08, net at 2x -6.61; exit time_stop
- Closed: round_number_osler BTC short ($180); gross -3.15, net -6.06, net at 2x -8.98; exit stop
- Closed: round_number_osler SOL long ($218); gross +6.29, net +2.69, net at 2x -0.92; exit target
- Closed: round_number_osler SOL long ($427); gross +6.21, net -0.81, net at 2x -7.83; exit target
- Closed: round_number_osler BTC long ($191); gross +2.51, net -0.64, net at 2x -3.80; exit target
- Closed: pulse_fade XLM long ($211); gross -2.54, net -6.04, net at 2x -9.55; exit fading_exit
- Closed: trend_momentum XRP long ($219); gross -3.95, net -7.48, net at 2x -11.01; exit stop
- Closed: trend_momentum XLM long ($236); gross -3.94, net -7.79, net at 2x -11.65; exit stop
- Closed: trend_momentum WIF long ($181); gross -3.93, net -7.32, net at 2x -10.72; exit stop
- Closed: trend_momentum AVAX long ($148); gross -2.64, net -5.05, net at 2x -7.46; exit stop
- Closed: pulse_veto XRP long ($207); gross -3.75, net -7.10, net at 2x -10.45; exit stop
- Closed: pulse_veto XLM long ($223); gross -3.74, net -7.39, net at 2x -11.05; exit stop
- Closed: pulse_veto WIF long ($172); gross -3.73, net -6.95, net at 2x -10.17; exit stop
- Closed: pulse_veto AVAX long ($143); gross -2.55, net -4.87, net at 2x -7.19; exit stop
- Closed: pulse_fade XRP long ($196); gross -3.54, net -6.71, net at 2x -9.87; exit stop
- Closed: pulse_fade WIF long ($162); gross -3.53, net -6.57, net at 2x -9.60; exit stop
- Closed: pulse_fade TRUMP long ($135); gross -2.64, net -4.91, net at 2x -7.18; exit stop
- Closed: timing_macro_weekend XRP long ($231); gross -4.18, net -7.92, net at 2x -11.65; exit stop
- Closed: timing_macro_weekend XLM long ($249); gross -4.17, net -8.24, net at 2x -12.32; exit stop
- Closed: timing_macro_weekend WIF long ($191); gross -4.16, net -7.75, net at 2x -11.34; exit stop
- Closed: timing_macro_weekend AVAX long ($159); gross -2.84, net -5.43, net at 2x -8.02; exit stop
- Closed: round_number_osler BTC long ($220); gross -3.10, net -6.60, net at 2x -10.10; exit stop
- Closed: round_number_osler ETH short ($211); gross +6.22, net +2.87, net at 2x -0.48; exit target
- Closed: timing_hour21 BTC long ($239); gross +3.21, net -0.66, net at 2x -4.53; exit time_stop
- Closed: timing_hour21 ETH long ($215); gross +2.03, net -1.43, net at 2x -4.90; exit time_stop
- Closed: timing_hour21 SOL long ($224); gross +3.44, net -0.22, net at 2x -3.89; exit time_stop
- Closed: round_number_osler BTC short ($204); gross -3.09, net -6.38, net at 2x -9.68; exit stop
- Closed: round_number_osler SOL short ($144); gross -3.08, net -5.44, net at 2x -7.81; exit stop
- Closed: round_number_osler BTC long ($604); gross +6.24, net -3.53, net at 2x -13.30; exit target
- Closed: pulse_fade BCH long ($187); gross +0.37, net -2.70, net at 2x -5.77; exit fading_exit
- Closed: pulse_fade SUI long ($177); gross +0.16, net -2.71, net at 2x -5.58; exit fading_exit
- Closed: round_number_osler ETH short ($277); gross -1.76, net -6.22, net at 2x -10.67; exit stop_at_run_price
- Closed: trend_momentum TRUMP long ($155); gross -3.81, net -6.37, net at 2x -8.94; exit stop
- Closed: pulse_veto TRUMP long ($147); gross -3.62, net -6.06, net at 2x -8.50; exit stop
- Closed: pulse_fade TRUMP long ($139); gross -3.42, net -5.73, net at 2x -8.03; exit stop
- Closed: timing_macro_weekend TRUMP long ($164); gross -4.03, net -6.75, net at 2x -9.47; exit stop
- Closed: round_number_osler BTC long ($321); gross -5.68, net -10.81, net at 2x -15.95; exit stop_at_run_price
- Closed: trend_momentum BTC long ($12); gross -0.22, net -0.42, net at 2x -0.62; exit stop
- Closed: pulse_veto BTC long ($10); gross -0.19, net -0.37, net at 2x -0.54; exit stop
- Closed: pulse_fade BTC long ($181); gross -3.38, net -6.37, net at 2x -9.35; exit stop
- Closed: timing_macro_weekend BTC long ($12); gross -0.22, net -0.41, net at 2x -0.60; exit stop
- Closed: trend_momentum AAVE long ($185); gross -3.78, net -6.83, net at 2x -9.89; exit stop
- Closed: trend_momentum SUI long ($196); gross -4.21, net -7.38, net at 2x -10.56; exit stop_at_run_price
- Closed: pulse_veto AAVE long ($176); gross -3.59, net -6.50, net at 2x -9.41; exit stop
- Closed: pulse_veto SUI long ($187); gross -4.01, net -7.03, net at 2x -10.04; exit stop_at_run_price
- Closed: pulse_fade AAVE long ($166); gross -3.40, net -6.15, net at 2x -8.89; exit stop
- Closed: pulse_fade ETH long ($167); gross -3.37, net -6.05, net at 2x -8.72; exit stop
- Closed: pulse_fade SOL long ($19); gross -0.36, net -0.67, net at 2x -0.98; exit stop
- Closed: timing_macro_weekend AAVE long ($196); gross -4.01, net -7.25, net at 2x -10.49; exit stop
- Closed: timing_macro_weekend SUI long ($208); gross -4.47, net -7.83, net at 2x -11.20; exit stop_at_run_price
- Closed: trend_momentum BCH long ($207); gross -3.79, net -7.17, net at 2x -10.56; exit stop
- Closed: pulse_veto BCH long ($198); gross -3.60, net -6.83, net at 2x -10.05; exit stop
- Closed: timing_macro_weekend BCH long ($220); gross -4.02, net -7.61, net at 2x -11.21; exit stop
- Closed: timing_hour21 BTC long ($306); gross +3.06, net -1.87, net at 2x -6.80; exit time_stop
- Closed: timing_hour21 ETH long ($284); gross +3.04, net -1.52, net at 2x -6.09; exit time_stop
- Closed: timing_hour21 SOL long ($145); gross +1.25, net -1.11, net at 2x -3.47; exit time_stop
- Closed: round_number_osler BTC short ($397); gross -2.92, net -9.31, net at 2x -15.70; exit stop
- Closed: round_number_osler SOL long ($183); gross -0.79, net -3.74, net at 2x -6.70; exit stop
- Closed: timing_hour21 BTC long ($386); gross -0.80, net -6.96, net at 2x -13.13; exit time_stop
- Closed: timing_hour21 ETH long ($346); gross -0.16, net -5.72, net at 2x -11.28; exit time_stop
- Closed: trend_momentum PEPE short ($120); gross +2.83, net +0.88, net at 2x -1.08; exit target
- Closed: pulse_veto PEPE short ($114); gross +2.70, net +0.83, net at 2x -1.03; exit target
- Closed: pulse_fade PEPE short ($107); gross +2.53, net +0.78, net at 2x -0.97; exit target
- Closed: round_number_osler SOL short ($571); gross +4.35, net -4.85, net at 2x -14.04; exit target
- Closed: round_number_osler SOL short ($566); gross -2.49, net -11.66, net at 2x -20.83; exit stop
- Closed: trend_momentum SUI short ($220); gross -3.66, net -7.30, net at 2x -10.93; exit stop
- Closed: trend_momentum DOGE short ($13); gross -0.17, net -0.39, net at 2x -0.61; exit stop
- Closed: trend_momentum ADA short ($116); gross -1.90, net -3.86, net at 2x -5.82; exit stop
- Closed: pulse_veto SUI short ($209); gross -3.47, net -6.92, net at 2x -10.37; exit stop
- Closed: pulse_veto DOGE short ($13); gross -0.16, net -0.37, net at 2x -0.57; exit stop
- Closed: pulse_veto ADA short ($111); gross -1.81, net -3.67, net at 2x -5.54; exit stop
- Closed: pulse_fade SUI short ($197); gross -3.27, net -6.51, net at 2x -9.75; exit stop
- Closed: pulse_fade DOGE short ($12); gross -0.15, net -0.35, net at 2x -0.54; exit stop
- Closed: pulse_fade ADA short ($104); gross -1.70, net -3.45, net at 2x -5.20; exit stop
- Closed: pulse_fade UNI long ($145); gross -1.60, net -4.00, net at 2x -6.41; exit fading_exit
- Closed: trend_momentum UNI long ($163); gross -3.59, net -6.26, net at 2x -8.93; exit stop
- Closed: pulse_veto UNI long ($154); gross -3.40, net -5.93, net at 2x -8.46; exit stop
- Closed: pulse_fade LTC long ($236); gross +0.36, net -3.50, net at 2x -7.36; exit fading_exit
- Closed: trend_momentum LTC long ($165); gross -2.24, net -4.93, net at 2x -7.62; exit stop
- Closed: pulse_veto LTC long ($158); gross -2.13, net -4.69, net at 2x -7.25; exit stop
- Closed: timing_hour21 BTC long ($351); gross -4.85, net -10.43, net at 2x -16.02; exit stop_at_run_price
- Closed: timing_hour21 ETH long ($318); gross -3.06, net -8.20, net at 2x -13.34; exit time_stop
- Closed: timing_hour21 SOL long ($47); gross -0.65, net -1.40, net at 2x -2.16; exit stop_at_run_price
- Closed: round_number_osler BTC long ($301); gross -3.66, net -8.45, net at 2x -13.24; exit stop_at_run_price
- Closed: trend_momentum AVAX short ($220); gross +5.50, net +1.98, net at 2x -1.54; exit target
- Closed: pulse_veto AVAX short ($209); gross +5.23, net +1.89, net at 2x -1.45; exit target
- Closed: pulse_fade AVAX short ($196); gross +4.90, net +1.77, net at 2x -1.36; exit target
- Closed: trend_momentum DOT short ($171); gross +5.49, net +2.71, net at 2x -0.07; exit target
- Closed: pulse_fade DOT short ($152); gross +4.90, net +2.42, net at 2x -0.06; exit target
- Closed: pulse_veto DOT short ($159); gross +7.07, net +4.29, net at 2x +1.51; exit target_at_run_price
- Closed: trend_momentum XRP short ($156); gross +3.96, net +1.49, net at 2x -0.97; exit target
- Closed: pulse_veto XRP short ($148); gross +3.76, net +1.42, net at 2x -0.92; exit target
- Closed: pulse_fade XRP short ($141); gross +3.58, net +1.35, net at 2x -0.88; exit target
- Closed: timing_macro_weekend XRP short ($229); gross +5.83, net +2.20, net at 2x -1.43; exit target
- Closed: round_number_osler SOL short ($247); gross +5.54, net +1.59, net at 2x -2.36; exit target
- Closed: round_number_osler BTC short ($297); gross +5.26, net +0.55, net at 2x -4.16; exit target
- Closed: timing_macro_weekend XLM short ($229); gross +5.80, net +2.08, net at 2x -1.64; exit target
- Closed: pulse_veto BTC short ($145); gross -2.48, net -4.81, net at 2x -7.14; exit stop
- Closed: timing_macro_weekend BTC short ($227); gross -3.88, net -7.54, net at 2x -11.20; exit stop
- Closed: pulse_veto XLM short ($44); gross +1.17, net +0.47, net at 2x -0.23; exit target
- Closed: round_number_osler SOL long ($312); gross +5.56, net +0.47, net at 2x -4.62; exit target_at_run_price
- Closed: trend_momentum SOL short ($151); gross -2.85, net -5.31, net at 2x -7.78; exit stop
- Closed: pulse_veto SUI short ($166); gross +5.10, net +2.46, net at 2x -0.18; exit target
- Closed: pulse_fade SOL short ($137); gross -2.57, net -4.80, net at 2x -7.03; exit stop
- Closed: trend_momentum TRUMP short ($176); gross -3.57, net -6.53, net at 2x -9.49; exit stop
- Closed: trend_momentum ETH short ($14); gross -0.24, net -0.47, net at 2x -0.71; exit stop
- Closed: pulse_veto TRUMP short ($167); gross -3.39, net -6.19, net at 2x -9.00; exit stop
- Closed: pulse_veto ETH short ($174); gross -2.94, net -5.76, net at 2x -8.58; exit stop
- Closed: pulse_fade TRUMP short ($158); gross -3.20, net -5.85, net at 2x -8.50; exit stop
- Closed: pulse_fade ETH short ($13); gross -0.22, net -0.43, net at 2x -0.63; exit stop
- Closed: timing_macro_weekend ETH short ($21); gross -0.36, net -0.71, net at 2x -1.06; exit stop
- Closed: timing_hour21 BTC long ($318); gross +0.60, net -4.50, net at 2x -9.60; exit time_stop
- Closed: timing_hour21 ETH long ($298); gross +0.78, net -3.99, net at 2x -8.77; exit time_stop
- Closed: timing_hour21 SOL long ($81); gross +0.33, net -0.98, net at 2x -2.28; exit time_stop
- Closed: timing_macro_weekend XLM short ($217); gross -3.66, net -7.29, net at 2x -10.92; exit stop
- Closed: timing_macro_weekend XRP short ($225); gross -3.88, net -7.53, net at 2x -11.17; exit stop
- Closed: round_number_osler BTC long ($233); gross +3.44, net -0.33, net at 2x -4.09; exit target
- Closed: pulse_veto BONK short ($20); gross -0.51, net -0.87, net at 2x -1.22; exit stop
- Closed: round_number_osler BTC short ($242); gross -1.62, net -5.51, net at 2x -9.39; exit stop_at_run_price
- Closed: trend_momentum UNI long ($23); gross -0.73, net -1.10, net at 2x -1.47; exit stop
- Closed: pulse_veto UNI long ($104); gross -3.34, net -5.04, net at 2x -6.74; exit stop
- Closed: pulse_fade UNI long ($98); gross -3.13, net -4.72, net at 2x -6.32; exit stop
- Closed: timing_macro_weekend UNI long ($118); gross -3.77, net -5.70, net at 2x -7.62; exit stop
- Closed: round_number_osler BTC short ($236); gross +1.97, net -1.80, net at 2x -5.57; exit target
- Closed: pulse_veto LTC short ($150); gross -3.38, net -5.84, net at 2x -8.31; exit stop
- Closed: trend_momentum AAVE long ($140); gross -3.51, net -5.81, net at 2x -8.12; exit stop
- Closed: pulse_veto AAVE long ($133); gross -3.34, net -5.53, net at 2x -7.73; exit stop
- Closed: timing_macro_weekend WIF short ($135); gross -3.07, net -5.56, net at 2x -8.05; exit stop
- Closed: timing_macro_weekend AAVE long ($151); gross -3.79, net -6.29, net at 2x -8.78; exit stop
- Closed: round_number_osler SOL long ($304); gross -3.33, net -8.21, net at 2x -13.10; exit stop_at_run_price
- Closed: round_number_osler BTC long ($234); gross -1.29, net -5.03, net at 2x -8.78; exit stop_at_run_price
- Closed: timing_hour21 BTC long ($327); gross +0.88, net -4.36, net at 2x -9.61; exit time_stop
- Closed: timing_hour21 ETH long ($290); gross +0.47, net -4.21, net at 2x -8.90; exit time_stop
- Closed: timing_hour21 SOL long ($70); gross +0.42, net -0.72, net at 2x -1.86; exit time_stop
- Closed: timing_macro_weekend ADA short ($181); gross +0.74, net -2.27, net at 2x -5.28; exit time_stop
- Closed: round_number_osler BTC long ($527); gross +1.93, net -6.53, net at 2x -15.00; exit target
- Closed: trend_momentum BTC short ($211); gross +1.15, net -2.22, net at 2x -5.59; exit time_stop
- Closed: pulse_fade BTC short ($189); gross +1.03, net -1.99, net at 2x -5.01; exit time_stop
- Closed: round_number_osler BTC long ($521); gross -2.46, net -10.78, net at 2x -19.09; exit stop
- Closed: trend_momentum AVAX short ($177); gross +4.71, net +1.82, net at 2x -1.06; exit target
- Closed: pulse_fade AVAX short ($157); gross +4.17, net +1.61, net at 2x -0.94; exit target
- Closed: trend_momentum AAVE short ($132); gross -3.49, net -5.72, net at 2x -7.95; exit stop
- Closed: pulse_veto AAVE short ($123); gross -3.26, net -5.34, net at 2x -7.42; exit stop
- Closed: pulse_fade AAVE short ($119); gross -3.13, net -5.13, net at 2x -7.13; exit stop
- Closed: timing_macro_weekend AAVE short ($140); gross -3.69, net -6.06, net at 2x -8.42; exit stop
- Closed: pulse_fade BONK long ($71); gross +1.99, net +0.70, net at 2x -0.58; exit fading_exit
- Closed: trend_momentum LINK short ($141); gross -2.95, net -5.29, net at 2x -7.64; exit stop
- Closed: pulse_veto DOGE short ($34); gross -0.63, net -1.18, net at 2x -1.73; exit stop
- Closed: timing_macro_weekend DOGE short ($53); gross -0.98, net -1.84, net at 2x -2.70; exit stop
- Closed: pulse_fade DOT long ($143); gross +0.28, net -2.08, net at 2x -4.43; exit fading_exit
- Closed: pulse_veto SOL long ($124); gross -2.15, net -4.14, net at 2x -6.13; exit stop
- Closed: pulse_fade SOL long ($179); gross -3.11, net -5.98, net at 2x -8.85; exit stop
- Closed: timing_macro_weekend SOL long ($141); gross -2.45, net -4.71, net at 2x -6.97; exit stop
- Closed: trend_momentum ADA long ($197); gross -4.29, net -7.59, net at 2x -10.89; exit stop_at_run_price
- Closed: pulse_veto ADA long ($35); gross -0.76, net -1.34, net at 2x -1.93; exit stop_at_run_price
- Closed: pulse_fade ADA long ($155); gross -3.37, net -5.97, net at 2x -8.57; exit stop_at_run_price
- Closed: timing_macro_weekend ADA long ($54); gross -1.18, net -2.08, net at 2x -2.99; exit stop_at_run_price
- Closed: trend_momentum DOT long ($159); gross -4.02, net -6.64, net at 2x -9.25; exit stop_at_run_price
- Closed: trend_momentum BONK long ($121); gross -3.44, net -5.61, net at 2x -7.78; exit stop
- Closed: pulse_veto DOT long ($143); gross -3.62, net -5.98, net at 2x -8.34; exit stop_at_run_price
- Closed: timing_macro_weekend DOT long ($168); gross -4.26, net -7.02, net at 2x -9.79; exit stop_at_run_price
- Closed: timing_macro_weekend BONK long ($127); gross -3.52, net -5.79, net at 2x -8.06; exit stop
- Closed: pulse_fade TRUMP long ($127); gross +2.23, net +0.04, net at 2x -2.15; exit fading_exit
- Closed: timing_hour21 BTC long ($310); gross +9.86, net +4.73, net at 2x -0.40; exit target_at_run_price
- Closed: timing_hour21 ETH long ($256); gross +5.66, net +1.39, net at 2x -2.89; exit target_at_run_price
- Closed: timing_hour21 SOL long ($113); gross +2.39, net +0.54, net at 2x -1.31; exit target_at_run_price
- Closed: trend_momentum TRUMP long ($142); gross +1.67, net -0.69, net at 2x -3.06; exit time_stop
- Closed: pulse_veto TRUMP long ($135); gross +1.59, net -0.66, net at 2x -2.90; exit time_stop
- Closed: trend_momentum XRP short ($36); gross -0.58, net -1.16, net at 2x -1.75; exit stop
- Closed: trend_momentum BTC long ($183); gross +5.81, net +2.82, net at 2x -0.17; exit target_at_run_price
- Closed: pulse_veto XRP short ($206); gross -3.28, net -6.61, net at 2x -9.94; exit stop
- Closed: pulse_veto BTC long ($174); gross +5.51, net +2.68, net at 2x -0.16; exit target_at_run_price
- Closed: pulse_fade XRP short ($156); gross -2.48, net -5.00, net at 2x -7.53; exit stop
- Closed: pulse_fade BTC long ($167); gross +5.29, net +2.57, net at 2x -0.15; exit target_at_run_price
- Closed: timing_macro_weekend XRP short ($235); gross -3.76, net -7.57, net at 2x -11.38; exit stop
- Closed: timing_macro_weekend BTC long ($195); gross +6.18, net +3.00, net at 2x -0.19; exit target_at_run_price
- Closed: round_number_osler ETH short ($506); gross -16.85, net -25.13, net at 2x -33.41; exit stop_at_run_price
- Closed: pulse_fade ADA long ($29); gross -0.32, net -0.81, net at 2x -1.29; exit fading_exit
- Closed: pulse_fade PEPE long ($138); gross +0.59, net -1.68, net at 2x -3.96; exit fading_exit
- Closed: pulse_fade ETH long ($138); gross -0.26, net -2.48, net at 2x -4.71; exit fading_exit
- Closed: trend_momentum PEPE long ($152); gross -3.32, net -5.76, net at 2x -8.20; exit stop
- Closed: trend_momentum SOL long ($157); gross -3.34, net -5.85, net at 2x -8.36; exit stop
- Closed: pulse_veto PEPE long ($144); gross -3.15, net -5.47, net at 2x -7.78; exit stop
- Closed: pulse_veto SOL long ($148); gross -3.16, net -5.53, net at 2x -7.90; exit stop
- Closed: pulse_veto AVAX long ($57); gross -1.24, net -2.17, net at 2x -3.10; exit stop
- Closed: pulse_fade SOL long ($142); gross -3.03, net -5.30, net at 2x -7.58; exit stop
- Closed: timing_macro_weekend PEPE long ($161); gross -3.54, net -6.13, net at 2x -8.73; exit stop
- Closed: timing_macro_weekend SOL long ($166); gross -3.53, net -6.18, net at 2x -8.84; exit stop
- Closed: trend_momentum ADA long ($33); gross -0.79, net -1.34, net at 2x -1.88; exit stop
- Closed: pulse_veto ADA long ($132); gross -3.15, net -5.35, net at 2x -7.54; exit stop
- Closed: timing_macro_weekend ADA long ($34); gross -0.81, net -1.37, net at 2x -1.93; exit stop
- Closed: trend_momentum BTC long ($169); gross -3.35, net -6.03, net at 2x -8.71; exit stop
- Closed: pulse_fade BTC long ($153); gross -3.04, net -5.47, net at 2x -7.89; exit stop
- Closed: timing_macro_weekend BTC long ($179); gross -3.54, net -6.38, net at 2x -9.21; exit stop
- Closed: trend_momentum ETH long ($152); gross -3.35, net -5.78, net at 2x -8.22; exit stop
- Closed: pulse_veto ETH long ($144); gross -3.16, net -5.47, net at 2x -7.77; exit stop
- Closed: timing_macro_weekend ETH long ($161); gross -3.54, net -6.12, net at 2x -8.69; exit stop
- Closed: timing_hour21 BTC long ($244); gross +0.56, net -3.35, net at 2x -7.25; exit time_stop
- Closed: timing_hour21 ETH long ($234); gross +1.56, net -2.21, net at 2x -5.98; exit time_stop
- Closed: timing_hour21 SOL long ($194); gross +0.65, net -2.49, net at 2x -5.64; exit time_stop
- Closed: round_number_osler SOL short ($485); gross -1.97, net -9.83, net at 2x -17.69; exit stop
- Open: trend_momentum PEPE short ($137); gross n/a, net under the new rule n/a
- Open: pulse_veto PEPE short ($129); gross n/a, net under the new rule n/a
- Open: pulse_fade PEPE short ($126); gross n/a, net under the new rule n/a
- Open: timing_macro_weekend PEPE short ($145); gross n/a, net under the new rule n/a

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

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
