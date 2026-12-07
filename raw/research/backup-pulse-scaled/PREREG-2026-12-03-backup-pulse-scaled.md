---
date: 2026-12-03
topic: PRE-REGISTRATION — scaled pulse test (rush-order veto, forced-flow/TFI pause, batching + drip descriptives) on Binance.US / Coinbase / Kraken public trades
author: Backup Crypto Researcher
status: FROZEN at sha256 logging time (see backup-pulse-sample/PREREG-HASH-LOG.md). Never edited after freezing; changes go in dated files PREREG-2026-12-03-backup-pulse-scaled-amendment-YYYYMMDD-HHMM.md
written_before_any_scaled_run_code: yes
---

# 0. Scope and permitted uses
- Read-only public market data. No keys, no accounts, no orders, no transfers, no posts.
- Every signal here is evaluated only as a **veto (block new entries) or pause**. No result, positive or negative, may be used as an entry, direction, size-up, or stop replacement. An absent alert never counts as clearance. Any trading use of these numbers is REJECTED in advance.
- This does not replace or modify the Backtester's `backtests/2026-12-03-pulse-veto-baseline/` prereg. It is a separate research-file test.

# 1. Data
- **Venues/pairs (primary):** Binance.US BTCUSD, ETHUSD, SOLUSD (the Owner's venue). Coinbase BTC-USD, ETH-USD, SOL-USD and Kraken XBTUSD, ETHUSD, SOLUSD as proxies.
- **Extension (descriptive only, reported separately):** BONK and WIF where listed (Coinbase BONK-USD, WIF-USD; Binance.US BONKUSD, WIFUSDT).
- **Trades:** public trade prints with exchange timestamp, price, size and taker side. Taker side: Coinbase `side` is the maker side, so taker buy = `side=="sell"`. Kraken index 3 `b`/`s` = taker. Binance.US `isBuyerMaker==true` → taker sell.
- **Mid quotes (required for every return metric):** L1 best bid/ask from public WebSocket/REST (Binance.US `bookTicker`, Coinbase `ticker`/level1, Kraken `ticker`/`book` depth 1), logged live with exchange timestamps where given and receipt timestamps always. Mid = (bid + ask)/2; measured spread = ask − bid. If historical L1 is not freely available, sessions **must be logged live going forward**. Trades-only historical sessions may feed only the Section-4 descriptives (D1, D2), never a return metric.
- **Session:** one UTC calendar day, 13:00–21:00 UTC (6 AM–2 PM MST), per venue-pair, with < 5% of minutes missing trades or quotes. Need **≥ 20 qualifying sessions** per venue, spanning quiet and volatile days. Volatility tercile per session = that day's realized 1-min mid-return volatility vs the calibration sessions' terciles, reported but not used for selection.
- **Cleaning:** drop exact duplicate trade_ids (keep first). Sort by (exchange timestamp, trade_id). No other filtering.

# 2. Definitions (frozen)
- **Taker event:** consecutive prints with identical exchange timestamp and identical taker side, summed (count, size, notional, first/last price).
- **Chunk:** 25-s non-overlapping UTC-aligned chunks (La Morgia best setting). Rolling baseline: the previous 7 h of chunks, excluding the current one.
- **Rush-order z (A):** z = (taker-buy events in chunk − baseline mean) / baseline sd. Baseline sd floor = 1 event.
- **Forced-flow z (D):** per 1-min bar, taker-sell notional share s and taker-event count c. z_s and z_c vs the previous 4 h of bars.
- **Lagged TFI / VPIN (B):** TFI per 1-min bar = (buy − sell taker size)/(buy + sell). VPIN: 50 equal-volume buckets per calibration-day average volume, window 50 buckets, using taker side (no bulk classification). Only values ending at or before the decision time are used.
- **Same-size drip (C/E descriptive):** ≥ 20 taker-buy events of identical size (to the feed's precision) in 10 min, counted on taker events.

# 3. Threshold freezing (no look-ahead)
- Chronological 70/30 split **by day**: first 70% of qualifying sessions per venue = calibration, last 30% = holdout.
- Thresholds are set on calibration only, then written to an amendment file with its own sha256 **before** any holdout metric is computed:
  - Rush-order alert: z ≥ the 99.5th percentile of calibration chunk z (per venue-pair), and at least 5 taker-buy events in the chunk.
  - Forced-flow alert: z_s ≥ calibration 99th pct AND z_c ≥ calibration 99th pct.
  - VPIN pause: VPIN ≥ calibration 95th pct.
- Block durations are fixed now: veto = 30 min after a rush-order alert; pause = 15 min after a forced-flow or VPIN alert. Overlapping alerts merge into one episode (first alert counts).

# 4. Hypotheses, metrics, tests
**Primary (holdout only; Holm-corrected across V1, P1, P2 per venue group):**
- **V1 rush-order veto.** Hypothetical long entry at the alert's chunk end + 1 s (latency), exit at +30 min, on mid quotes. Net return = mid-to-mid return − cost. Cost = max(taker fee both legs + measured spread at entry and exit + slippage, **0.70% round trip CEX**). Slippage = walk of the logged top-of-book for a $1,000 notional; if depth isn't logged, use 0 and the 0.70% floor governs. Also computed at 2x cost. Compared with **matched random entries** (same pair, same UTC hour, same weekday class, 20 per alert) via block permutation (1-h blocks, 10,000 shuffles). **Veto supported** if alert entries have a significantly worse net mean (one-sided, Holm-adjusted p < 0.01, and |t| > 3) **and** worse 30-min max adverse excursion. Also report alerts/pair/month, and the share of alerts followed by a mid move ≤ −1% vs ≥ +1% within 30 min ("losers avoided vs good entries blocked").
- **P1 forced-flow pause** and **P2 VPIN pause.** Reference: a random-time long entry stream at 1 per hour per pair, exit +30 min, same cost rule. Compare the reference with entries during pause windows removed against the same stream with **random pauses of identical count and duration** (1,000 draws). Metrics: max drawdown of the cumulative net path, mean net return, 5th-percentile entry return. **Pause supported** if drawdown reduction beats ≥ 99% of random-pause draws and mean net return isn't worse.
- **Power rule:** with fewer than 100 holdout alert episodes (V1) or 100 paused reference entries (P1/P2) for a venue-pair, the result is reported as **underpowered** and no support is claimed. Pairs may be pooled within a venue only as pre-stated here (BTC+ETH+SOL pooled per venue).

**Descriptive (no tests, no trading use):**
- D1 batching: share of prints sharing a timestamp with the previous print; share in multi-print timestamps; prints per event (all, buys, sells), per venue-session.
- D2 drips: count of same-size drips per session, their gap CV, share of gaps < 0.5 s, and how many 10-s windows a clockwork rule (CV < 0.25, ≥ 4 buys) would flag.
- D3 explain vs predict: same-minute and adjacent-next-minute corr(TFI, mid return), adjacent minutes only.

# 5. Reporting and limits
- Report every pre-specified number, including failures, by venue and by volatility tercile. No pairs, horizons, or thresholds added after seeing holdout data; any change = dated amendment, with results labelled "post-amendment, exploratory".
- Feasibility stop: if 20 qualifying sessions per venue can't be gathered within 30 calendar days of logging start, or free endpoints can't supply the fields above, stop and report the blocker. Do not relax to last-trade prices for return metrics.
- Known limits declared now: no wallet IDs on CEX; Binance.US alt pairs are thin (detector may be degenerate); live logging receipt latency; the cost floor (0.70% RT) dominates any sub-percent effect.
