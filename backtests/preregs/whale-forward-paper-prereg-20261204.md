---
id: whale-forward-paper
file: whale-forward-paper-prereg-20261204.md
author: Crypto Researcher (executor), on the Owner's request via Lead Brain, decisions.md 2026-12-04 21:33 MST
written: 2026-12-04 ~21:55 MST (box clock America/Denver; the PREREG-LOG.md row time is authoritative)
status: FROZEN at hash time. FORWARD-ONLY PAPER TRACKING. No backtest of any whale signal exists or is allowed (wallet and exchange labels are applied with hindsight). No trades, no orders, no funds.
evidence_class: forward paper observation; every signal is a claim/idea until it passes section 7; nothing here is measured performance.
---

# 0. Status of the four signals at freeze
| # | signal | status at freeze |
|---|---|---|
| 1 | BTC/ETH exchange net balance change (DefiLlama CEX balances) | ACTIVE, dry-run tested |
| 2 | wallets with a long record of buying near lows (frozen list) | PAUSED 2026-12-04: pending HL terms ruling. Selection script written; NOT run to completion; no frozen wallet list exists. A wallet list can only be frozen by a dated amendment (section 9). |
| 3 | Hyperliquid top-trader positions | PAUSED 2026-12-04: pending HL terms ruling (script flag PAUSED in whale_snapshot.py) |
| 4 | Whale Alert posts on X | ACTIVE, dry-run tested; needs an agent turn per snapshot (the x MCP cannot be called from cron) |
The Hyperliquid terms ruling is references/2026-12-04-hyperliquid-info-api-terms-check.md (PASS WITH CONDITIONS, with a disclosed ambiguity). Signals 2 and 3 are un-paused only by a dated amendment after Lead Brain and Overseer 3 accept that ruling, and their own paper clock then starts at their first real log. This file already contains their definitions so they are frozen before any data exists.

# 1. Snapshot
One snapshot per local day, taken at the 8 AM MST check-in (target 08:00-09:00 America/Denver), by `scripts/whales/whale_snapshot.py` (section 10). Each snapshot logs UTC and MST timestamps and the Kraken public-ticker last-trade price of BTC/USD and ETH/USD at the moment of the call (Coinbase public ticker only if Kraken fails; the source is logged). A missed day is a missing snapshot: no backfill, ever. A source that fails logs "not measured" and writes a FAILURES note; a signal that is not measured on a day cannot fire that day.

# 2. Signal definitions (every constant frozen; numbers live in scripts/whales/whale_config_frozen.json)
Direction convention: BULLISH expects the coin's return to be above the baseline over the horizon; BEARISH expects it below.
**S1 exchange net balance change.** Frozen CEX set (DefiLlama api.llama.fi/protocol/{slug}): okx, Bybit, bitfinex, robinhood, bitget, Gate, gemini, htx, bitstamp (global Binance and Deribit are excluded by rule; Coinbase and Kraken have no wallet data on DefiLlama: not measured). BTC uses the 9 CEXs above; ETH uses the 5 with a continuous ETH series over the window: okx, Bybit, bitget, Gate, htx. X = sum over the set of (balance at the most recent 00:00 UTC point minus balance at the previous 00:00 UTC point), in coin units, i.e. the change over the last completed UTC day. If any required CEX lacks either point: not measured.
- BTC: BULLISH (net outflow) if X <= -1608.75 BTC; BEARISH (net inflow) if X >= +1841.57 BTC. ETH: BULLISH if X <= -3874.74 ETH; BEARISH if X >= +4866.15 ETH.
- Thresholds are the P10 and P90 of the 366 daily aggregate deltas ending at the 2026-12-05 00:00Z point (pre-start data, balances only, no returns used; scripts/whales/frozen/signal1_thresholds_20261204.json).
- Caveat frozen with the definition: DefiLlama's labelled custody-wallet balances are partial and include internal reshuffles; a balance change is not an exchange-reported netflow.
**S2 frozen-wallet accumulation (PAUSED).** Selection (run once, pre-start data only, cutoff 2026-12-05 04:00:00 UTC) in scripts/whales/select_signal2_wallets.py: pool = top 60 leaderboard rows by all-time PnL with account value >= $250k, all-time PnL >= $250k and $5M <= all-time volume <= $500M; keep a wallet if its earliest retrievable fill is >= 90 days before the cutoff, it has >= 30 BTC/ETH buy events (perp Open Long or UBTC/UETH spot Buy, grouped by asset and UTC hour) in the 180 days before the cutoff, its share of those events with volume-weighted price <= 1.01 x the previous 72 hourly lows is >= 2x the unconditional share for the same bars, and one-sided binomial p < 0.05/60; freeze the 10 smallest p. A run on 2026-12-04 was stopped at wallet 19 of 60 (0 BTC/ETH buy events among the first 20 wallets) and produced no list. Forward signal: BULLISH on a coin if at least max(2, ceil(0.30 x N)) frozen wallets each have net signed fill notional (buys positive) >= +$100,000 in that coin over the last 24 h; N must be >= 5 or S2 is BLOCKED (no qualifying wallet set from free sources). S2 has no bearish side.
**S3 Hyperliquid top-trader tilt (PAUSED).** Cohort at each snapshot = top 25 leaderboard rows by all-time PnL with account value >= $1M and all-time volume >= $10M. For each coin, tilt = (sum of signed BTC or ETH perp position notional) / (sum of absolute notional) over the cohort, from clearinghouseState. Requires >= 5 cohort holders and >= $20M gross notional, else the signal is off (not "not measured"). BULLISH if tilt >= +0.30; BEARISH if tilt <= -0.30. The +/-0.30 level was set a priori; one dry-run snapshot (BTC tilt -0.99, ETH -0.76) was seen before it was fixed.
**S4 Whale Alert exchange flows.** Read whale_alert (X id 1039833297751302144) through the x MCP: get_users_posts, exclude replies and retweets, 25 posts per call (hard cap), start_time = snapshot time minus 25 h, paged until no next_token (about 6-7 calls per day; limit 1000 reads/day, 30/minute). Window = 24 h before the snapshot. Parse posts of the form "N #BTC|#ETH (U USD) transferred from X to Y". INFLOW = to is an exchange and from is not; OUTFLOW = from is an exchange and to is not; exchange-to-exchange and everything else is ignored. Frozen exchange tags: Coinbase, Kraken, Bitstamp, Bitfinex, Gemini, OKX, Bybit, KuCoin, Huobi, HTX, Bitget, Gate.io, MEXC, Robinhood, Upbit, Bithumb, BinanceUS, Binance.US (global Binance, Deribit and Crypto.com excluded by rule). Net = INFLOW USD minus OUTFLOW USD per coin. BEARISH if net >= +$100M (BTC) or +$50M (ETH); BULLISH if net <= -$100M (BTC) or -$50M (ETH). The post file must provably cover the full 24 h (merge_whale_alert_pages.py records the requested start time and whether paging completed) or S4 is not measured. The thresholds are about 2x the smallest exchange-tagged post seen in the 24 h dry-run sample (about $51M); that sample (2026-12-04 04:46Z to 2026-12-05 04:05Z) was read before the thresholds were fixed; no return data was used.
**Events.** A signal-coin-direction event = a snapshot where the state is ON and the most recent earlier measured snapshot for that signal-coin-direction was not ON (onset). A first-ever snapshot that is ON counts as an onset. Repeated ON days are not new events.

# 4. Horizons, price rule, metric, baseline
- Horizons: +24h, +72h, +7d from the snapshot time t0.
- P0 = the Kraken public-ticker last trade logged at t0. P_h = open of the first Kraken public 60-minute OHLC candle (XBTUSD / ETHUSD) starting at or after t0+h (scored from keyless OHLC within 25 days of t0). The mild ticker-versus-candle-open mismatch is not measured.
- R_h = P_h / P0 - 1. Directional return D = +R_h for BULLISH events, -R_h for BEARISH events.
- Baseline = the unconditional mean same-horizon return R_h-bar over ALL snapshots in the paper period that have a complete horizon (same coin, same period).
- Metric = mean over a signal-coin's events of [D - (+/-)R_h-bar] (directional excess return, same sign convention), per horizon. Hit rate and the median are descriptive only.
- Test: one-sided permutation test, 9,999 shuffles, seed 20261204: event labels are redrawn uniformly among the snapshots with a complete horizon, keeping the number of events (per direction); p = (1 + number of shuffles with statistic >= observed) / (1 + 9,999).

# 5. Multiple testing
One Holm family of m = 24 one-sided tests: 4 signals x 2 coins (BTC, ETH) x 3 horizons, alpha = 0.05. m stays 24 even while S2 and S3 are paused (an unrun test counts as p = 1), so un-pausing never loosens the family. Holm-adjusted p is what is reported; unadjusted p is descriptive.

# 6. Paper period and minimum n
- Start: 2026-12-05 (first real snapshot on or after 2026-12-05 00:00 America/Denver, and only after Lead Brain approves the first real log). Fixed last snapshot: 2027-03-04 (90 days). Scoring on or after 2027-03-12, when every +7d horizon is complete. The end date does not move if the start slips; S2 and S3 (if un-paused later) end on the same date with fewer days.
- Minimum n: 30 onset events per signal-coin (events counted once, on the 7d-complete set) before any verdict. Below 30 at scoring time the label is "INSUFFICIENT (unproven)". A longer period is allowed only by a dated amendment that adds time and changes no definition.
- No outcome statistic (mean excess, hit rate, p) is computed or shown before 2027-03-12; only event counts and data completeness may be shown during the period. Any earlier outcome look is labelled "descriptive, not credited".

# 7. What counts as a credited result, cost context, labels
A signal-coin-horizon is credited only if n >= 30 events AND Holm-adjusted p < 0.05 AND mean directional excess >= 3.20% (the 2x hurdle on the Kraken-primary round-trip cost of about 1.60% or more; "1.40%" is the legacy basis and is not used). Costs are not subtracted again; the hurdle is the cost test. Until n >= 30 the label is "INSUFFICIENT (unproven)". Anything credited is still paper and still needs Overseer 3 and Lead Brain rows before it can influence any trade rule. Background-source rule (decisions items 14-16): nothing here is a cost source or a trade input.

# 8. Descriptive-only
Anything outside the frozen definitions is descriptive only and never credited: other thresholds, other windows, other coins, per-CEX values, DefiLlama live partial-day values, Whale Alert dormant-address alerts, stablecoin or other-token transfers, Binance- or Deribit-tagged flows, individual cohort wallets, and every observation made while a signal is paused.

# 9. Amendments and what may change
Only dated amendment files (whale-forward-paper-prereg-amendment-YYYYMMDD-HHMM.md, hashed, chmod 444, PREREG-LOG row). Expected: (a) HL ruling filed (dated amendment); (b) un-pausing S2/S3 after approval; (c) the frozen S2 wallet list with its sha256 and N. No threshold or definition may change after the first real log except by amendment before any outcome (+24h) exists for the affected signal. Logger bug fixes that change no definition are logged in the log folder with before/after hashes.

# 10. Files frozen with this prereg (sha256 at freeze)
| file | sha256 |
|---|---|
| scripts/whales/whale_config_frozen.json (chmod 444) | e50763c332ea923137f3af79f2522c79568f5b1f093d727771376daaf2f7f4ab |
| scripts/whales/frozen/signal1_thresholds_20261204.json (chmod 444) | 06996701cf3d0ba561c5259f421a57e1e34cecc9f6a285565f00be3f78db29ba |
| scripts/whales/whale_snapshot.py (logger; S2/S3 PAUSED) | f2d0cca2b2c7b4452de7e914513004e643e49f64e88360d6620822607bd36a4b |
| scripts/whales/merge_whale_alert_pages.py | 32c2fdf16cf2d68eec499850040744246be1151489075a01614e9d3f5ceac4b1 |
| scripts/whales/select_signal2_wallets.py (PAUSED, not run to completion) | 9185a42e165b60debc8e870335595ed3910d2895563e5a64d7f358f709ecc37d |
| scripts/whales/compute_signal1_thresholds.py | d203c8a8322bbbaa40df2ee3ad1db45b48e7bd07fcf37f36b67d178ccd739422 |
Terms checks (references/, chmod 444): 2026-12-04-whale-defillama-cex-terms-check.md (PASS WITH CONDITIONS, c2bf4f6d...), 2026-12-04-whale-x-whale-alert-terms-check.md (PASS WITH CONDITIONS, 049a175d...), 2026-12-04-whale-kraken-coinbase-ticker-terms-check.md (PASS WITH CONDITIONS, 528b3c60...), 2026-12-04-hyperliquid-info-api-terms-check.md (PASS WITH CONDITIONS with disclosed ambiguity, c7b64c35...; S2 and S3 stay paused).
Ruling and source filed here: HL read-only info API and stats-data leaderboard, ruling = references/2026-12-04-hyperliquid-info-api-terms-check.md sha256 c7b64c353b519ef965047e8be44e61ee22374b2c85ebc42191ead6d90c2a441b. Quoted basis: Terms of Use (https://app.hyperliquid.xyz/terms, last updated June 15, 2026) preamble and 1.1 ("not the exclusive means of accessing Hyperliquid"), 1.6 (US persons barred from the Interface), 3.1.5, 3.1.8; the Terms contain no mention of the API; API docs (hyperliquid.gitbook.io, fetched 2026-12-04) call it a "public API" with a 1200/minute/IP weight limit.

# 11. Not measured / known gaps
S1 coverage of total exchange balances and of Coinbase/Kraken; how often Whale Alert tags exchanges consistently; expected event counts per signal (none measured; at the first-snapshot dry run S1-BTC, S3, S4-BTC were all ON, which suggests thresholds may fire often or rarely; not measured over time); ticker-versus-candle-open price mismatch; Whale Alert's own terms (404).
