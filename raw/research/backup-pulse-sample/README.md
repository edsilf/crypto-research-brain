---
date: 2026-12-03
topic: Backup pulse sample run — what a "pulse" measurement looks like on public Coinbase/Kraken trades
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: method demo ACCEPTED; any trading use of these numbers REJECTED.
---

# Change log (revision 2026-12-03)
- §1: added the share of prints in a multi-print timestamp (BTC 78.3%, Kraken 71.25%), buy-side inflation 2.55x (sells 2.12x), and 50.4% single-print BTC events. Wording: "same timestamp as the **previous** print". Kraken has 9 duplicate trade_ids (53.03% vs 53.07%, negligible).
- §3: the 0.00038784/0.00058176 BTC sizes are aggregated $10 fills (531/533 two-print, 98/101 three-print), not separate streams. CV 2.28 mostly reflects sub-second clumping (596 of 917 gaps < 0.5 s). BONK/WIF same-size streams span days, so they are weak evidence.
- §4: burst threshold = full-sample mean + 3 sd (**look-ahead**). The BONK/WIF thresholds (1.76 / 2.78 buys per 10 s) count almost any activity, so their t-stats are not evidence.
- §5: next-minute TFI for BONK/WIF re-computed on **adjacent minutes only**: BONK −0.184 (n = 1,307), WIF −0.027 (n = 1,600). The v1 lag paired non-adjacent minutes. Table values below are v1 and kept for audit.
- `results.json` mtime is 22:05:21 MST, after my last write (~21:56). Most likely an Overseer rerun; content is reported identical. Not modified by me. Corrections: `verify_overseer_numbers.py` → `verify_overseer_numbers.json`.
- Venue: The Owner buys on a spot venue (per owner), which this sample does not cover. Coinbase/Kraken are proxies.
- Kraken taker side is array index 3 (0-based; "field 4" counting from 1).

# What this is
A small, read-only pull of public trade prints (no API keys, no account, no trading) and a script that measures
"pulse" features: taker-event grouping, gaps between buys, 10-second rhythm labels, buy bursts, same-size streams,
and 1-minute trade-flow imbalance (TFI). One short sample; **illustrative only, not an out-of-sample test.**

Pulled 2026-12-03 ~9:49–9:51 PM MST (2026-12-04 04:49–04:51 UTC).

## Files
- `fetch_trades.py` — downloader. Coinbase Exchange `GET /products/{id}/trades` (note: Coinbase `side` is the MAKER side, so taker buy = `side=="sell"`); Kraken `GET /0/public/Trades` (array index 3, 0-based = taker side `b`/`s`). Kraken returned `EGeneral:Too many requests` twice before succeeding (retry with backoff).
- `analyze_pulse.py` — definitions are in the docstring and were fixed before looking at results.
- `same_size_rhythm.py` — timing of the most-repeated buy sizes.
- `data/*.csv` — raw prints. `results.json`, `same_size_rhythm.json` — outputs.

## Samples
| Venue/product | Prints | Window (UTC) | Span |
|---|---|---|---|
| Coinbase BTC-USD | 40,000 | 12-04 04:21:26 → 04:49:06 | 27.7 min |
| Coinbase ETH-USD | 20,000 | 12-04 02:57:38 → 04:49:20 | 111.7 min |
| Coinbase WIF-USD | 10,000 | 12-02 11:43:27 → 12-04 04:48:49 | 2,465 min |
| Coinbase BONK-USD | 10,000 | 11-29 22:44:13 → 12-04 04:48:46 | 6,125 min |
| Kraken XBTUSD | 9,786 | 12-04 03:49:46 → 04:50:53 | 61.1 min |

## Results (all from my run)
### 1. One "buy" is often many prints (timestamp batching)
| | share of prints with same timestamp as previous | prints → taker events | mean prints/event | max prints in one event |
|---|---|---|---|---|
| Coinbase BTC-USD | 57.0% | 40,000 → 17,200 | 2.33 | 162 |
| Kraken XBTUSD | 53.1% | 9,786 → 4,593 | 2.13 | 40 |
| Coinbase ETH-USD | 27.2% | 20,000 → 14,552 | 1.37 | 62 |
| Coinbase BONK-USD | 21.4% | 10,000 → 7,860 | 1.27 | 26 |
| Coinbase WIF-USD | 13.1% | 10,000 → 8,690 | 1.15 | 32 |
78.3% of Coinbase BTC prints (Kraken 71.25%) sit in a multi-print timestamp; 50.4% of BTC events are single prints. Counting raw prints as "beats" would overstate BTC activity 2.326x (all prints) and BTC **buy** activity 2.55x (20,948 buy prints / 8,221 buy events) and invent sub-millisecond "gaps" that are really one order sweeping several resting orders. 39.3% of BTC buy-event gaps were under 10 ms even after grouping.

### 2. 10-second rhythm labels (demo-style window; my thresholds: clockwork CV<0.25, ragged CV≥1.0, need ≥4 buys)
| | 10-s windows | clockwork | middle | ragged | <4 buys | silent |
|---|---|---|---|---|---|---|
| Coinbase BTC-USD | 165 | 0 | 13 | 152 | 0 | 0 |
| Coinbase ETH-USD | 670 | 5 | 328 | 321 | 15 | 1 |
| Kraken XBTUSD | 366 | 7 | 123 | 117 | 111 | 8 |
| Coinbase WIF-USD | 14,791 | 6 | 84 | 116 | 2,534 | 12,051 |
| Coinbase BONK-USD | 36,746 | 14 | 76 | 60 | 2,372 | 34,224 |
On CEX majors almost every window is "ragged" — so "ragged = alive/human" would label essentially all BTC trading as human crowd buying. On thinner WIF/BONK books, 81–93% of 10-s windows had zero taker buys, so a 10-second window mostly can't be scored at all.

### 3. Same size, ragged timing (bots don't have to tick)
Coinbase BTC-USD: buy events of exactly **0.00019392 BTC (≈ $10.06 at the sample median price)** = 918 of 8,221 buy events (11.2%) in 27.7 min; another 533 of exactly 0.00038784 (≈ $20.12, exactly 2x). *Revision: 531 of those 533 are two-print events and 98 of 101 0.00058176 events are three-print, so they are aggregated $10 fills, not separate streams.* Gap CV of the 0.00019392 stream = **2.28** (median gap 0.082 s, mean 1.81 s) → "ragged" by any CV rule. An identical size to 8 decimals while price moves is consistent with one automated program or a fixed-quantity setting (inference; the feed has no account IDs, so not proven). BONK: 41,000,000 BONK (≈ $85.69) = 12.9% of buy events, gap CV 1.97. WIF: 687.12 WIF (≈ $92.94) = 4.3%, gap CV 2.02.
**Takeaway:** size repetition flagged these streams; gap regularity did not.

### 4. Buy bursts (10-s windows with buy-event count > mean + 3 sd), forward 60 s, last-trade price, no costs
| | burst episodes (first window of each run) | mean fwd 60 s (bps) | naive t | unconditional mean ± sd (bps) |
|---|---|---|---|---|
| Coinbase BTC-USD | 1 | +21.87 | n/a | +0.31 ± 13.81 |
| Coinbase ETH-USD | 10 | +4.08 | 0.95 | −0.84 ± 11.53 |
| Kraken XBTUSD | 7 | +4.55 | 0.83 | −1.53 ± 12.61 |
| Coinbase WIF-USD | 330 | +3.55 | 2.14 | −0.06 ± 19.26 |
| Coinbase BONK-USD | 662 | −0.65 | −0.81 | −0.00 ± 19.95 |
Mixed sign; only WIF has naive t > 2 and it is in-sample, uses overlapping horizons, last-trade prices (bid-ask bounce), and ignores fees. A +3.55 bps average is far below any retail round-trip cost on Coinbase (venue fee schedule not re-checked in this run). Not evidence of edge. *Revision: the threshold uses the full-sample mean + 3 sd (look-ahead). On BONK (mean 0.111 buys/10 s, threshold 1.76) and WIF (threshold 2.78), 2–3 buys count as a burst, so these t-stats should not be leaned on.*

### 5. 1-minute trade-flow imbalance (TFI)
| | minutes | corr(TFI, same-minute return) | corr(TFI, next-minute return) | permutation p (2,000 shuffles) |
|---|---|---|---|---|
| Coinbase BTC-USD | 27 | +0.284 | −0.165 | 0.419 |
| Coinbase ETH-USD | 111 | +0.281 | +0.046 | 0.625 |
| Kraken XBTUSD | 60 | +0.322 | −0.210 | 0.104 |
| Coinbase WIF-USD | 1,942 | +0.283 | −0.026 (v1; adjacent-only −0.027, n = 1,600) | 0.234 (v1) |
| Coinbase BONK-USD | 2,491 | +0.222 | −0.112 (v1; adjacent-only −0.184, n = 1,307) | 0.000 (v1) |
Same pattern as the literature: buy pressure lines up with price moves **in the same minute** (≈ +0.22 to +0.32 everywhere), but does not predict the **next** minute positively. BONK's significant negative next-minute correlation is consistent with bid-ask bounce on a thin book using last-trade prices (inference), i.e., a measurement artifact, not a tradable reversal.

## Limits
Tiny windows (27 min of BTC), one evening, last-trade prices instead of mid quotes, no fees/slippage, no holdout, no venue latency model. CEX feeds have no wallet/account IDs, so unique-buyer features cannot be computed here.

## Reproduce
```
python3 fetch_trades.py coinbase BTC-USD 40   # pages of 1,000
python3 fetch_trades.py kraken XBTUSD 15
python3 analyze_pulse.py && python3 same_size_rhythm.py
```
