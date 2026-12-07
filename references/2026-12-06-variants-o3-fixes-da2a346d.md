# Overseer 3 fixes (review da2a346d): errata for the variant catalogs and the TA code-ready rules

Written 2026-12-06, 5:40 PM MST (America/Denver), Crypto Researcher. Research only. No trades, no funds moved, nothing posted, nothing signed in to.

This file applies the SHRINK items and the trial-count limits from Overseer 3's review of the variant catalogs (review id `da2a346daed7846e`; file `raw/reviews/overseer-3/2026-12-06-researcher-variant-catalogs-review.md`, written 2026-12-06 about 5:30 PM MST). The seven reviewed files were **not edited**, so their hashes stay the ones O3 recomputed. Generated method pages were not edited. No fetching and no Firecrawl were used; numbers below are taken from the reviewed files, the block 1 errata, the local abstract page already on the box for block 3 source #24, and the review itself.

Reviewed files (unchanged; sha256 as in the review and re-checked on this box):

| File | Verdict in the review | sha256 |
|---|---|---|
| `2026-12-06-method-variants-block1.md` | ACCEPT, read with its errata | `c99cc7b61c6c51fd1741818cb7bf8980894219b5e780f205d0271f05e00e08e8` |
| `2026-12-06-method-variants-block1-errata.md` | ACCEPT | `fd75edd8c120fc3793e091b335f7fb327e290a63eb46eae51aeb150344a81352` |
| `2026-12-06-method-variants-block2.md` | ACCEPT | `2c3963e29760ad2477ded46a075381593c2e1d98e177841170b43cb5163a85da` |
| `2026-12-06-method-variants-block3.md` | SHRINK | `f8816bb22c42322ac99f5039c84a2b07cec985280b698750a1d4cba233a1f675` |
| `2026-12-06-method-variants-block4.md` | ACCEPT, with notes | `f60878b94af94a07bc0738cf7c2cbee9070d0a9d6e22cb200b795b797674ac70` |
| `2026-12-06-timing-variants-blocks1-3.md` | ACCEPT, with notes | `23a94c6d505f061658aaf2ec95f11f9d2b6b2ddd86817d759641395346d135a2` |
| `2026-12-06-ta-strategies-code-ready-rules.md` | SHRINK | `21976e8e57a21901505c4df475e8f711246da5fe5dea0a7feade6243074f09fe` |

Use this errata together with those files. Where this file and a reviewed file disagree, this file is the correction.

## 1. Block 1: #21 and #27 are STRUCK

Block 1 is hash-locked and still prints the old figures. The block 1 errata already has the full-page values. Backtester and later write-ups should take #21 and #27 **only** from the errata, as O3 required.

| Source | STRUCK (still printed in block 1) | Use instead (block 1 errata, confirmed by O3 against the current pages) |
|---|---|---|
| #21 btcdollarcostaverage.com (lump-sum vs DCA windows) | 184 windows and 67.9% (and the accompanying 60.6 / 64.2 / 73.8% and +5.7 / +29.3 / +79.2% figures in the block 1 body) | **185** twelve-month windows, lump sum ahead in **67.6%**; 3 months 60.3% (median +5.4%, 194 windows), 6 months 64.4% (+9.3%, 191), 12 months 67.6% (+29.1%, 185), 24 months 73.4% (+78.3%, 173). |
| #27 stepstothewealth (row RB-FREQ) | "weekly higher in 50.4% to 50.9% of comparisons" | That figure is **not on the current page**; treat it as unverified and struck. Current page, as the errata prints it: 85 five-year Bitcoin windows; weekly beat monthly-on-the-1st in 21 of 85 (median gap −1.16%, range −4.15% to +0.99%); against monthly-on-the-28th weekly won all 85 (median edge 2.23%). |

## 2. Block 3: hype-flag cross-reference and GT-CLOCK cost context

**Hype-flag paragraph (block 3, line 13).** The sentence that reads "#52 hum.pub post by an account called 'marvis-agent', trust score 0" is wrong on the source number. In the block 3 source table that post is **#50** (`https://hum.pub/analysis/regime-switching-beats-buy-and-hold-in-bitcoin-2020-2026-bac`, hum.pub post by "marvis-agent", trust score 0, 2026-10-27). Source **#52** in that same table is the Venym vendor research page. The publisher-notes paragraph at line 96 already has this right ("#52 is a vendor research page …; #50 is an agent-written post (trust score 0)"). Cross-reference error only; no number in a results row changes.

**Add to GT-CLOCK (block 3 source #24, arXiv 2607.09426, Kim and Hansen; abstract page dated v1 2026-07-10, v2 2026-07-16).** The block 3 row already says: opening returns predictable out of sample; opening order imbalance predicts returns over 4 to 12 hours; weaker effects at finer clock frequencies; six Binance perpetuals. The block 3 file and the local abstract page already on the box (`<workspace>/crypto-researcher-variants/b3/ax_2607.09426.txt`) do not print a cost figure. Overseer 3 re-read the paper's own table and reported: average gross about **0.5 bp per trade** against a **5 bp taker fee** (about one-tenth of one fee). That context is added here and is not a new measurement by me. "Predictable out of sample" in the GT-CLOCK row must not be read as tradable.

**Also restated from the review, already correct in block 3:** UW-COHORT (#29) numbers (+16.1%, +130.9%) were withdrawn by the author; never quote them. Wallet, creator and on-chain variants (UW-*, DEV-*, CT-*) stay reading-only; they cannot be run on the team's ten-year Coinbase/Kraken set (see section 6).

## 3. Block 4: RV-KW is an arXiv preprint, not a published paper

Row RV-KW (block 4 source #63, `https://arxiv.org/abs/2608.21888`, Kitron and Wengrowicz, 2026-08-22, abstract page, not the full text; #64 is an automated review) is tagged in the catalog as "MEASURED (published paper, via an automated review; PDF not read; gross, costs not applied to a rule)". The publication type is wrong. It is an **arXiv preprint, abstract and automated review only**, not a published paper. The row's own figures already state that gross returns peak near 1.3 bp per trade against a 5 bp round-trip cost and that taker costs are 10 to 20 bp; the abstract, as O3 fetched it, says the edge is too small to clear costs. Those figures are unchanged. Only the "published paper" wording is struck.

## 4. TA code-ready rules (SHRINK items)

The file `2026-12-06-ta-strategies-code-ready-rules.md` is not edited. Part A is already under cb23 and must not gain variants (O3). The text below is the corrected specification to use instead of the named passages.

### 4.1 DOW-CONF (A4, M-0125) ATR-zigzag alternative — fixed, not struck

The default swing detector remains daily **closing-price fractal pivots, k=5**, already defined as known only after bar i+k has closed. This paragraph only replaces the "ATR zigzag threshold 3 ATR as an alternative" in the swing-detection row, which O3 flagged as repainting and as having no start state.

Non-repainting, confirmed-pivot 3 ATR zigzag, with a defined start state:

1. ATR14 is Wilder's ATR, known on a closed bar.
2. Start state: after the ATR warm-up, state = UNSET and there is no current pivot. From the first eligible bar, track the running highest high and the running lowest low.
3. The first pivot is confirmed on the first closed bar t at which either the price has retraced 3 × ATR14(t) from the running highest high (confirming a pivot high at the bar of that highest high) or has retraced 3 × ATR14(t) from the running lowest low (confirming a pivot low at the bar of that lowest low). Whichever happens first is the first confirmed pivot and sets the start state: after a confirmed pivot high, state = DOWN-LEG; after a confirmed pivot low, state = UP-LEG. Until that confirmation, no Dow signal may fire (state remains UNSET).
4. Thereafter, in a DOWN-LEG, a pivot low is confirmed on the first closed bar t where the high has risen 3 × ATR14(t) from the lowest low since the last confirmed pivot high; the pivot's price and time are those of that lowest-low bar, but the pivot is known only when t has closed. State then becomes UP-LEG. The UP-LEG case is the mirror (a pivot high confirmed by a 3 ATR retrace from the highest high since the last confirmed pivot low).
5. A rule must never use a zigzag pivot before its confirmation bar has closed. Recomputing the path with later bars must not move a previously confirmed pivot.

This alternative is a specification fix only. It is not a new cb23 cell. The default DOW-CONF cell stays the fractal k=5 closing-price pivots already in the file.

### 4.2 CH-PAR (A2, M-0131) fade arm — STRUCK

The CH-PAR fade arm (b) in the TA file, "short or exit when price fails to reach the far line by at least 0.5 ATR", is **STRUCK** as hindsight: failure to reach a line is only knowable after a reversal is confirmed, and the trigger bar is not defined. This matches O3's cb23 review, which already kept "CH-PAR pivot exits" out of the registered set (C-c2). Arms (a) (long at the basic line with the trend, stop 0.5 ATR beyond) and (c) (close through the far line = acceleration entry) are not struck by this item.

### 4.3 CH-REG (A2, M-0131) — point-in-time fit

Add this sentence to the CH-REG channel and entry rules: the OLS line and the residual standard deviation used at bar t are computed from closes of bars ≤ t only (and, for the default entry "close above the previous bar's upper band", from closes of bars ≤ t−1 only) and are stored. A regression channel must not be refit with later bars when judging a past signal. (Godric S1 wording "fitted line plus 2 standard errors" uses the then-current fit, not a fit that sees future closes.)

### 4.4 WY-D (B7) — "bottom of the range" defined

The range remains the highest high and the lowest low of the previous 20 bars, excluding today, as the TA file states. L is a confirmed pivot low (k=6, known only after bar i+6 has closed) that **is the lowest low of that range window**. "Located in the bottom of the range" means at that lowest low; the default tolerance is 0 ATR (an exact match). If the lowest low of the window sits inside the last 6 bars, it is not yet a confirmed pivot, and no spring setup is armed until that low is confirmed or it leaves the window. A non-zero tolerance ±k ATR is not stated by a source (S55 says "at the bottom of a 20-bar range" without a fraction); if one is used it must be a pre-registered team default and not treated as coming from a source.

### 4.5 VR-SC (A5, M-0136) — volume average excludes the signal bar

The 20-day average volume in "volume ≥ m × 20-day average volume" is the mean of volume on bars **t−20 through t−1**. The signal bar t is excluded. Placeholder bars (v=0) stay dropped, as the TA file already requires. The S31 absorption proxy remains out of use (labelled "proposal" and "proxy only" in the file; already excluded from cb23 as C-c2); this item does not fix or revive it.

### 4.6 DMA-D, RSI-D, MACD-D and DON-W — stop and R:R/exit for a paper cell

The TA file's research benchmarks that run with no stop stay as research cells. None of those no-stop primaries meets the team rule (a stop with every buy, 0.5% risk, R:R at least 1.5), so none can go to paper as written. One paper cell per idea is given below. Where a source states a stop or an exit, that wording is used. Where none is stated, the cell is labelled as a **team default, not from a source**. The +3 ATR14 take-profit against a 2 ATR14 stop is the team engine convention (R:R 1.5) and is used only where no source states a profit target. Risk per trade is 0.5% of equity at the stop (team convention). Part B defaults are queued only if the Owner wants them (O3); B2 RSI and B3 MACD were named as lowest priority on source results.

| Paper cell | Rule (unchanged) | Stop and R:R/exit |
|---|---|---|
| DMA-D paper cell | B1, daily EMA 9/21 | Stop 2 ATR14 (S34). Exit on the first of: the stop; a close with EMA9 below EMA21, filled at the next open (S34 opposite-cross); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5). Re-entry only after a fresh cross (S34). |
| RSI-D paper cell | B2, daily RSI14 | Stop 2 ATR14 (S36). Exit on the first of: the stop; a close with RSI above 70, filled at the next open (S40); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5). |
| MACD-D paper cell | B3, daily MACD 12/26/9 | No source in the TA file states a stop or a profit target. Stop 2 ATR14 and take-profit 3 ATR14 are team defaults, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or a close with MACD below the signal line, filled at the next open (S2, S41). |
| DON-W paper cell | B4, weekly 20/10 | Stop 2 ATR14 on weekly bars, taken from the Turtle 2N stop (B1#36, TR-TURTLE1) and S20's 2 ATR Donchian stop, applied to weekly bars (no weekly-specific stop is stated in the TA file; the file's 'second report' 3 ATR weekly stop is not used here). Take-profit 3 ATR14 weekly is a team default, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or the 10-week low exit. |

## 5. Timing file method count (correction)

The timing-variants file already prints: "Total: 85 T-labels across 24 methods; 12 methods with no source-backed timing variant." That count is correct (O3's count is also 24 methods with labels, 36 methods covered, 12 with none). The earlier brief that said 25 methods was wrong. Correction: the file covers **24** methods with T-labels, not 25.

## 6. Trial-count trim (O3: one default cell per idea)

Every later test raises n_trials, and n_trials is raise-only. O3's rule is one primary default cell per idea, controls reported alongside, and any further map registered and counted at full size. The reviewed T-label catalogs are not edited; the trim lives here. The Backtester-ready list is also in this file's `.covers` sidecar for the Technician to link.

### 6.1 Counts before the trim

- Block 4 T-labels: 71 (15 methods with labels, 16 covered; M-0102 has no source-backed timing variant).
- Timing-variants file T-labels: 85 (24 methods with labels, 36 covered, 12 with none).
- **Total before trim: 156 T-labels.**

### 6.2 Dropped IDs

**Duplicate (1).** M-0084-T6 is dropped. The block 4 row already says it is the same as the team's own Rule A cell (single hour 21:00 UTC).

**All 22 CLAIM/SIM T-labels** (nothing measured to build on; this is O3's 22, including M-0086-T2 whose tag is mixed MEASURED (#15) / CLAIM (#19)):

| ID | File | Tag |
|---|---|---|
| M-0084-T1 | block 4 | CLAIM (equity curve image; no numbers read) |
| M-0084-T2 | block 4 | CLAIM |
| M-0086-T2 | block 4 | MEASURED (#15); CLAIM (#19) — counted in O3's 22 CLAIM/SIM T-labels |
| M-0092-T4 | block 4 | CLAIM |
| M-0019-T1 | timing file | CLAIM |
| M-0019-T2 | timing file | CLAIM |
| M-0019-T3 | timing file | CLAIM |
| M-0020-T2 | timing file | CLAIM (B2#36 results are SIM/SCREENSHOT) |
| M-0020-T3 | timing file | SIM/SCREENSHOT |
| M-0020-T4 | timing file | CLAIM |
| M-0024-T2 | timing file | CLAIM |
| M-0025-T2 | timing file | SIM/SCREENSHOT |
| M-0026-T1 | timing file | CLAIM |
| M-0026-T2 | timing file | CLAIM |
| M-0026-T3 | timing file | SIM/SCREENSHOT |
| M-0035-T3 | timing file | CLAIM |
| M-0065-T3 | timing file | CLAIM |
| M-0065-T5 | timing file | SIM/SCREENSHOT |
| M-0082-T2 | timing file | CLAIM |
| M-0082-T3 | timing file | CLAIM |
| M-0082-T4 | timing file | CLAIM |
| M-0120-T1 | timing file | CLAIM |

**Data not in the team's ten-year Coinbase/Kraken set (36),** after removing IDs already in the 22 above. Named feeds: funding, open interest, liquidations, taker volume, and on-chain (or hash-rate, or offshore-premium) feeds not in the set. M-0086-T2 also needs funding but is counted only in the 22.

| ID | Timing change (short) | Missing data |
|---|---|---|
| M-0086-T1 | funding-rate windows; hold 8h / 72h / 7d | funding |
| M-0086-T3 | check at 06:00/14:00/22:00 UTC funding candles | funding |
| M-0086-T4 | enter 15 minutes before settlement | funding |
| M-0086-T5 | hold the three hours after each funding time | funding |
| M-0086-T6 | check every 8 hours on the funding cadence | funding |
| M-0078-T1 | fixed 7-day hold after hot funding | funding |
| M-0013-T3 | published 4h short with a funding gate (Other differences) | funding |
| M-0094-T1 | Coinbase premium, 30-day z-score | offshore BTC-USDT price (Coinbase premium; not in the Coinbase/Kraken ten-year set) |
| M-0094-T2 | premium as 24 hourly readings vs 90-day median | offshore BTC-USDT price (Coinbase premium) |
| M-0094-T3 | hold 30 days after a top-band premium | offshore BTC-USDT price (Coinbase premium) |
| M-0094-T4 | 60-month premium window | offshore BTC-USDT price (Coinbase premium) |
| M-0093-T1 | stablecoin supply, fixed 7-day hold | on-chain / DefiLlama stablecoin supply (not in the set) |
| M-0093-T2 | trade on day D+1 from the flow-day close | on-chain / DefiLlama stablecoin supply |
| M-0093-T3 | 90-day supply change, 30/90/180-day horizons | on-chain / DefiLlama stablecoin supply |
| M-0093-T4 | one-day forward horizon | on-chain / DefiLlama stablecoin supply |
| M-0093-T5 | lead of one to eight weeks | on-chain / DefiLlama stablecoin supply |
| M-0097-T1 | 1h or 4h horizon after taker-flow reversal | taker volume |
| M-0097-T2 | 5-minute bars | taker volume |
| M-0097-T3 | 1-second bars | taker volume |
| M-0100-T1 | exit at 15m / 1h / 4h | liquidations / open interest (published LQ rows; T4 is an OI drop) |
| M-0100-T2 | exit at 7 / 30 / 90 days | liquidations / open interest |
| M-0100-T3 | 5-minute bars, 288-bar lookback | liquidations / open interest |
| M-0100-T4 | daily open-interest drop over a UTC day | open interest |
| M-0100-T5 | exit at +24 hours and +7 days | liquidations / open interest |
| M-0101-T1 | hold 180 days | hash-rate feed (mempool.space; not in the ten-year set) |
| M-0101-T2 | hold until the next capitulation | hash-rate feed |
| M-0101-T3 | textbook buy day | hash-rate feed |
| M-0101-T4 | act one day after the hash-rate reading | hash-rate feed |
| M-0051-T1 | first-20-second buyer window | on-chain unique-wallet data |
| M-0051-T2 | window until the curve holds 20 SOL | on-chain unique-wallet data |
| M-0051-T3 | first-30-minute buyer window (figures withdrawn by the author) | on-chain unique-wallet data |
| M-0065-T1 | copy delay 0–60 seconds | on-chain copy-trading / wallet feeds |
| M-0065-T2 | enter 2 minutes after a cluster buy | on-chain copy-trading / wallet feeds |
| M-0065-T4 | enter after $10k market cap; 1-hour exit | on-chain copy-trading / wallet feeds |
| M-0074-T1 | creator lookback of 3 days | on-chain creator-history feeds |
| M-0074-T2 | creator lookback of 1 day | on-chain creator-history feeds |

Dropped ID counts: 1 duplicate + 22 CLAIM/SIM + 36 data-lack = **59 dropped**. No ID is listed in more than one drop list.

### 6.3 Hard-trim survivors (97)

156 − 59 = **97 surviving T-labels**. These remain in the catalogs as research rows. They are not all queued. Two survivor groups are not put on the Backtester-ready list, for reasons already in the catalogs or in O3's drop notes:

- M-0090-T1 through M-0090-T6 (6 labels) — Hard-trim survivors, not queued: Upbit/Bithumb listing announcements are not in the ten-year Coinbase/Kraken set; the block 4 file already says the idea is not hand-executable and that a ten-year history is not available.
- M-0075-T1 through M-0075-T4 (4 labels) — Hard-trim survivors, not queued: the team's own 1-minute scalping set already failed (126 trials), and O3 asked to drop intraday/15-minute versions where the same sources report costs eating the edge.

That leaves 97 − 6 − 4 = **87** T-labels from which one default cell per method is taken.

### 6.4 Backtester-ready list

One T-label default cell per remaining method (26 cells), plus the four TA paper cells from section 4.6 (30 items in total). Controls, before/after-fee reporting, and the team's gates stay as in the parent method. O3's note on M-0011 stands: source results show breakouts earn little after costs on short windows, so M-0011-T1 is a cost test, not an edge claim. M-0011-T2 and M-0011-T3 were named by O3 as worth testing with T1; under the one-cell rule they stay off the queue unless separately registered and counted. Part A of the TA file (already under cb23) must not gain variants.

| Default cell | File | Change from parent / cell |
|---|---|---|
| M-0011-T1 | timing file | 1h bars → daily bars; 48 h time stop → no time stop (Turtle System 1, 20/10). O3's lead cell for this idea. |
| M-0012-T4 | timing file | 1-week formation window → 3-week formation window, weekly rebalance (top-30 study; train/test Sharpe stated). |
| M-0013-T1 | timing file | 1h bars → daily bars, short 20-day breakdown, cover above the 10-day high (no funding gate). |
| M-0015-T1 | timing file | 1h bars → daily bars; 48 h time stop → no time stop (exit on the opposite channel). |
| M-0017-T1 | timing file | rebalance every other Sunday → rebalance every week. |
| M-0020-T1 | timing file | window of 128 daily closes, 10-bar forecast → window of 90 daily closes, 14-day forecast (only MEASURED survivor for this method). |
| M-0024-T1 | timing file | 4h bars, 3×D / 30-bar time stop → 15-minute entry chart, 24 h hold (only MEASURED survivor). Needs 15-minute bars; ten-year 15-minute coverage in `raw/history10y/` is not measured here. |
| M-0025-T1 | timing file | 4h entry → hourly entry with a daily trend filter; exit at the first negative hourly candle (only MEASURED survivor). |
| M-0035-T1 | timing file | expiry 3×D bars, time stop 30 bars → time exit after 15 days (90 4h bars). |
| M-0036-T1 | timing file | time stop 20 bars, expiry 3×D → time exit after 15 days (daily bars). |
| M-0039-T1 | timing file | 1h bars, bounce window 24 hours → daily bars, bounce = close returns to the same side. |
| M-0040-T2 | timing file | max hold 30 bars → hold cap of 8 candles (same 4h timeframe). |
| M-0041-T3 | timing file | exit at 2 ATR / 3 ATR or 20-bar max hold → exit on a close below the 10-bar low (daily). |
| M-0044-T1 | timing file | quiet window of 6 4h or 5 daily bars, ATR stop/target → NR7 on daily bars, hold 10 days. |
| M-0045-T3 | timing file | ATR stop/target, max hold 30 or 20 → daily bars, exit when the close crosses below SMA(50) (fees included in the source). |
| M-0078-T3 | timing file | underlying rule timeframe → daily bars (20-day breakdown, cover above the 10-day high). |
| M-0082-T1 | timing file | label changes after 3 bars agree → minimum holding 168 bars of 15 minutes, 3-bar persistence, one-bar position lag (only MEASURED survivor). Needs 15-minute bars. |
| M-0120-T2 | timing file | 200-day window, exit at t + half cycle (5 to 50 days) → 90-day window with a 14-day projection (only MEASURED survivor). |
| M-0084-T3 | block 4 | hold 21:00–23:00 UTC → hold 21:00–24:00 UTC. |
| M-0085-T2 | block 4 | enter at the Sunday 17:00 Chicago reopen, exit when the gap or the mirror is hit first → enter at the Sunday 18:00 New York reopen, time exit at next Friday 17:00 New York (source trade with costs). |
| M-0089-T2 | block 4 | fade the first 5-minute move over the team's event windows → compare the +5-minute direction with the +1-hour direction (exit at +1 hour). |
| M-0092-T7 | block 4 | next-open entry → close entry (fill timing only, 4h parent unchanged). |
| M-0095-T1 | block 4 | rank on the prior 1 or 2 weeks (J1K1 / J2K2) → rank on the last 3 weeks. |
| M-0096-T2 | block 4 | buy at the next 00:00 UTC, sell 30 days later → buy at the close of the print day, hold 30 days (the source also states 7, 90 and 180 days; this cell uses 30 days only, one default). |
| M-0098-T2 | block 4 | Monday 09:00 ET to Tuesday 09:00 ET → announcement-day return. |
| M-0099-T1 | block 4 | weekly Sunday check → daily check (against the 50-day average). |

| Paper cell | File | Stop and R:R/exit |
|---|---|---|
| DMA-D paper cell | TA rules, B1, daily EMA 9/21 | Stop 2 ATR14 (S34). Exit on the first of: the stop; a close with EMA9 below EMA21, filled at the next open (S34 opposite-cross); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5). Re-entry only after a fresh cross (S34). |
| RSI-D paper cell | TA rules, B2, daily RSI14 | Stop 2 ATR14 (S36). Exit on the first of: the stop; a close with RSI above 70, filled at the next open (S40); or a +3 ATR14 take-profit (team default, not from a source; R:R 1.5). |
| MACD-D paper cell | TA rules, B3, daily MACD 12/26/9 | No source in the TA file states a stop or a profit target. Stop 2 ATR14 and take-profit 3 ATR14 are team defaults, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or a close with MACD below the signal line, filled at the next open (S2, S41). |
| DON-W paper cell | TA rules, B4, weekly 20/10 | Stop 2 ATR14 on weekly bars, taken from the Turtle 2N stop (B1#36, TR-TURTLE1) and S20's 2 ATR Donchian stop, applied to weekly bars (no weekly-specific stop is stated in the TA file; the file's 'second report' 3 ATR weekly stop is not used here). Take-profit 3 ATR14 weekly is a team default, not from a source (R:R 1.5). Exit on the first of: the stop, the 3 ATR target, or the 10-week low exit. |

**Ready-list counts:** 26 T-label default cells + 4 TA paper cells = **30 queued cells**. Hard-trim survivor T-labels: 97. Dropped T-labels: 59 of 156.

The Technician should link this errata (and the ready-list IDs in the `.covers` sidecar) rather than hand-editing generated method pages.
