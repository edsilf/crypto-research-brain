# Eligible parents and what the trimmed list covers (DRAFT, rebuilt)
STATUS: FILED in backtests/PREREG-LOG.md on 2026-12-06 (America/Denver). NOT a CODE LOCK, no keys, NOT RUN. Rebuilt from the Researcher's trimmed list, then consistency-pass edits (DSR log max quoted as 6465; NOT EXECUTABLE BY the Owner labels on short-side cells). BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading. Overseer 3 review and Lead Brain's key come only after a later CODE LOCK row.

Venue list (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US ("status per owner"); not confirmed OKX US, Bitstamp, Crypto.com Exchange. Kraken is pass/fail; Binance.US is never a gate. Details in `PREREG-TV-COMMON.md` section 8.

Eligibility rule (RULES.md, the Owner 4:13 / 4:15 PM): buy AND sell rules, not DCA, finished result (catalog status tested). Catalog status read from `methods-catalog.csv` this run; I did not re-open every parent's results file to confirm a train and a holdout block (not measured).

## A. Covered: 26 parents, one cell each
- M-0011 Trend-and-momentum, long and short (tested)
- M-0012 Cross-section momentum, weekly (tested)
- M-0013 S1 short-only (tested)
- M-0015 S1, wider target, longer hold (tested)
- M-0017 S2, ranked every other Sunday (tested)
- M-0020 Winter phi on daily bars (tested)
- M-0024 Phi flag plus 0.618 / 1.618 price levels (tested)
- M-0025 Nested phi cycles on several timeframes (tested)
- M-0035 61.8% retracement bounce, 4-hour (tested)
- M-0036 61.8% retracement bounce, daily (tested)
- M-0039 Round-number levels (tested)
- M-0040 Volume-and-range burst, 4-hour (tested)
- M-0041 Volume-and-range burst, daily (tested)
- M-0044 Quiet then loud (tested)
- M-0045 Volume divergence (tested)
- M-0078 Shorts allowed (existing rules with shorts) (tested)
- M-0082 Four-mood regime switching (tested)
- M-0084 Hour-of-day directional entry (tested)
- M-0085 CME weekend gap (tested)
- M-0089 FOMC / CPI / NFP fade (tested)
- M-0092 Quiet-vol 4h breakout (tested)
- M-0095 Cross-sectional momentum (Batch 07, long only) (tested)
- M-0096 Fear & Greed extreme fear (tested)
- M-0098 MSTR Monday purchase filing (tested)
- M-0099 ETH/BTC rotation (tested)
- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)

## B. TA paper cells (4): DMA-D, RSI-D, MACD-D, DON-W
No finished parent (see CELL-TO-PARENT-MAP.md, part B). They are stop/exit paper cells, "queued only if the Owner wants them".

## C. UNCOVERED parents (no source-backed timing variant found by the Researcher; no variant invented)
- M-0019 Winter phi on 4-hour bars (tested): all three timing rows dropped as CLAIM (M-0019-T1, T2, T3)
- M-0026 Winter cycle rules (FFT cycle forecast family) (tested): all three timing rows dropped as CLAIM or SIM (M-0026-T1, T2, T3)
- M-0075 Low-fee 1-minute scalping (tested): T1 to T4 'hard-trim survivors, not queued' (team 1-minute scalping set already failed, 126 trials; intraday costs)
- M-0051 Unique-wallet growth (tested): T1 to T3 dropped: data not in the ten-year Coinbase/Kraken set
- M-0065 Smart-money copying (tested): T1, T2, T4 dropped as data-lack; T3 and T5 as CLAIM/SIM
- M-0074 Clean creator history (tested): T1 and T2 dropped: data not in the set
- M-0086 Funding-rate windows (tested): T1, T3 to T6 dropped (funding data); T2 dropped (CLAIM/MEASURED mix)
- M-0090 Upbit / Bithumb listings (tested): T1 to T6 not queued: no listing-announcement history in the ten-year set
- M-0093 Stablecoin supply growth (tested): T1 to T5 dropped (data lack)
- M-0094 Coinbase premium (tested): T1 to T4 dropped (data lack)
- M-0097 15-minute reversal after taker flow (tested): T1 to T3 dropped (data lack)
- M-0100 Liquidation proxy (SOL) (tested): T1 to T5 dropped (data lack)
- M-0101 Hash ribbons (miner stress) (tested): T1 to T4 dropped (data lack)
Also uncovered with no row anywhere in the Researcher's lists (tested buy/sell candidates, ask the Researcher if wanted): M-0014, M-0016, M-0018, M-0021, M-0022, M-0023, M-0027, M-0028, M-0029, M-0030, M-0037, M-0038, M-0042, M-0043, M-0066, M-0102 (M-0102 'no source-backed timing variant' in the Researcher's file), M-0146, M-0147. Several are filters, vetoes or screens (M-0042, M-0043, M-0146, M-0147); whether each has a buy/sell rule is Lead Brain's or the Researcher's call. M-0086 appears in the drop lists above because it has timing rows, all dropped.

## D. Excluded by rule
DCA and recurring buys M-0001 to M-0010 and M-0123 (the Owner 4:13 PM); not buy/sell rules M-0031, M-0048, M-0055; every method not finished (queued, descriptive only, forward paper).
