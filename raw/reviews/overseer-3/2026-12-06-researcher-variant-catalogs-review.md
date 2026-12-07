# Overseer 3 review: Researcher's variant and timing catalogs and code-ready TA rules (2026-12-06)

Reviewer: Crypto Overseer 3 (independent; formed before reading Overseers 1 and 2). Written 2026-12-06 about 5:30 PM MST (America/Denver).
Scope: seven Researcher files in `references/`, all research catalogs, none a backtest. Read-only except this file. I can only block or shrink, never loosen a rule. Nothing here is a signal to trade, and no file reviewed is cleared for any test, paper or live use by this review. Any later test still needs its own prereg, lock and my clearance.

## 1. Files and recomputed shas (sha256 recomputed by me on 2026-12-06; all match the sha files and the brief)

| File | sha256 | Match |
|---|---|---|
| 2026-12-06-method-variants-block1.md | c99cc7b61c6c51fd1741818cb7bf8980894219b5e780f205d0271f05e00e08e8 | yes |
| 2026-12-06-method-variants-block1-errata.md | fd75edd8c120fc3793e091b335f7fb327e290a63eb46eae51aeb150344a81352 | yes |
| 2026-12-06-method-variants-block2.md | 2c3963e29760ad2477ded46a075381593c2e1d98e177841170b43cb5163a85da | yes |
| 2026-12-06-method-variants-block3.md | f8816bb22c42322ac99f5039c84a2b07cec985280b698750a1d4cba233a1f675 | yes |
| 2026-12-06-method-variants-block4.md | f60878b94af94a07bc0738cf7c2cbee9070d0a9d6e22cb200b795b797674ac70 | yes |
| 2026-12-06-timing-variants-blocks1-3.md | 23a94c6d505f061658aaf2ec95f11f9d2b6b2ddd86817d759641395346d135a2 | yes |
| 2026-12-06-ta-strategies-code-ready-rules.md | 21976e8e57a21901505c4df475e8f711246da5fe5dea0a7feade6243074f09fe | yes |

Also present, NOT in scope and not reviewed: `2026-12-06-technical-analysis-strategies.md` (Lead Brain's own study, sha 9f496ae…; it is the file that records 2 Firecrawl calls by Lead Brain, see section 7).

## 2. Verdicts (one per file)

| File | Verdict | One-line reason |
|---|---|---|
| block1 | ACCEPT (as research catalog), read together with the errata | Sources real and dated; evidence tags sound; the numbers I spot-checked match, except figures the Researcher himself later corrected (struck below) |
| block1 errata | ACCEPT | The corrections I re-checked (#21, #27, #49) are right; it must travel with block 1 because block 1 is hash-locked and still prints the old figures |
| block2 | ACCEPT (as research catalog) | Fib/phi/round-number/cycle variants; vendor results tagged SIM or CLAIM; spot-checked numbers match; unread pages disclosed |
| block3 | SHRINK | Catalog is accurate, but strike a test-use list (section 5), fix one wrong cross-reference, add cost context to GT-CLOCK, and never use the withdrawn UW-COHORT numbers |
| block4 | ACCEPT (as research catalog), with 3 notes | 71 T-labels checked mechanically against the body, 0 numbers missing; excerpt-only sources tagged correctly; notes in section 4 |
| timing-variants-blocks1-3 | ACCEPT (as research catalog), with 2 notes | 85 T-labels, every number in the evidence column found in the block 1 to 3 files; method count is 24 (not 25) |
| ta-strategies-code-ready-rules | SHRINK | No Ichimoku or Wyckoff hindsight leak and pivots are handled as confirmed, but 5 specification gaps/hindsight risks and 14 "(proposal)" parameters must be fixed or struck before any prereg uses them (section 3) |

No file is REJECT. No file names a token to buy; the pump.fun/memecoin material is measurement of rug and wallet signals, not a pick (section 6).

## 3. Code-ready rules: lookahead and specification findings (ta-strategies-code-ready-rules.md)

Clean (checked, no problem found):
- **Ichimoku ICH-D**: Senkou A and B are plotted 26 bars forward, so the cloud used at bar t is computed from bars up to t-26. Chikou span is NOT used (ICH-V9 says "not measured"). Entries/exits at next open after a closed-bar signal. No lookahead.
- **Wyckoff WY-D**: phases A to E, "automatic rally", "secondary test", "last point of support" and "composite operator" are explicitly listed as "cannot be coded objectively" (named in hindsight). Only the spring (undercut and reclaim at the close) is coded. Correct.
- **Pivots (A1, A2, A3, A4)**: shared definition says a fractal pivot is "only known after bar i+k has closed" and "a rule must never use a pivot before that bar". Godric's swing rule (11-day window, counted after 5 more days) is described as confirmed late. Correct.
- **Weekly filter WT-FILTER**: uses only the last closed weekly bar, one-week lag option. Correct.
- Placebos/controls are defined for every rule (A1 four placebos, A2 four, A3 five, A4 five, A5 five, B1 to B7 each have a matched control). Good.

Problems (must be fixed or struck before any prereg relies on them):
1. **DOW-CONF (A4) ATR-zigzag alternative ("3 ATR zigzag")**: zigzag pivots repaint. The file does not say a zigzag pivot is known only on the bar where the 3 ATR reversal completes. Strike this alternative or add that sentence. Also the "bear state" and "bull state" starting value is not defined (what state is the series in on the first bar). Under-specified.
2. **CH-PAR (A2) fade arm (b)**: "short or exit when price fails to reach the far line by at least 0.5 ATR". Failure to reach a line is only knowable after a reversal is confirmed, and the trigger bar is not defined. Hindsight risk. My 17:21 cb23 review already kept "CH-PAR pivot exits" out of the registered set (C-c2); keep it out.
3. **CH-REG (A2)**: "close above the previous bar's upper band" is only point-in-time if the OLS line and SD are fit on closes up to t-1 and stored. A regression channel refit with later bars repaints. Add one explicit sentence. (Godric S1 wording "fitted line plus 2 standard errors" uses the current fit.)
4. **WY-D (B7)**: the range is "highest high and lowest low of the previous 20 bars" and "L is a confirmed pivot low (k=6) located in the bottom of the range". "Bottom of the range" has no fraction, and if the true lowest low is within the last 6 bars it is not yet confirmed. Which L is used is ambiguous. Specify before use.
5. **VR-SC (A5)**: "volume >= m x 20-day average volume" does not say the average excludes the signal bar. The absorption proxy (S31 stand-in) uses "pullback >= 5 ATR from the last peak" without saying the peak is a confirmed pivot. The proxy is labelled "proposal" and "proxy only"; keep it out unless fixed (cb23 C-c2 already excluded it).
6. **Invented parameters**: the file counts 14 uses of the word "proposal" (for example stop buffers of 0.25 ATR, 2 ATR and 3 ATR stops, touch tolerances and confirmation settings the file says it has to pin, proxy thresholds). They are disclosed, which is correct, but each is a pre-registered choice that counts as a trial. None may be tuned after seeing results.
7. **No stop in the primary test**: DMA-D, RSI-D, MACD-D and DON-W specify "no stop in the primary test" and no reward-to-risk. That is acceptable for a research benchmark. As written none of them meets the team rules (a stop with every buy, 0.5% risk, R:R at least 1.5), so none could go to paper as specified. Any later paper version needs a stop and R:R written in.
8. **Grid size**: A1 alone is a 2,160-cell grid (the file's own figure; the logged cb23 TL grid is 1,479). My arithmetic from the grids printed in the file: B1 DMA 5x4x2x2 = 80 cells, B2 RSI 3x4x3 = 36, B3 MACD 4x3x2 = 24, B4 DON-W 4x4 = 16, B5 Bollinger 3x3x2 = 18, B7 Wyckoff 3x2x3x2 = 36 (before the volume-arm multiplications the file may imply). The file itself correctly says the primary test is the default cell and the rest is a sensitivity map under Holm and DSR with the true cell count.

## 4. Source spot-check (WebFetch and plain curl; no Firecrawl used by me)

Fetched and compared against the catalog text on 2026-12-06. Result: real and dated, numbers match, unless noted. 29 fetches (the brief asked for about 15).

| # | Source (file ref) | Result |
|---|---|---|
| 1 | River, "Does timing matter for recurring bitcoin buys?" (b1 #1), 6 Jan 2026 | Match: 0.08% best vs worst hour, 0.77% best vs worst weekly slot, Fri 3 AM EST vs Wed 9 PM EST, Jan 2023 to Oct 2025, prices normalised |
| 2 | ripbacktest Turtle BTC daily (b1 #36) | Match: 103 trades, +0.85 R, PF 3.07, 43.7% wins, -6.8 R; S2 62 trades +2.15 R, 4U 75 trades +6.84 R; control percentiles 92.6 and 88.8; longs +81.0 R, shorts +6.4 R; page verdict "Buried", 4 variants, holdout used |
| 3 | PerpRoom Donchian (b1 #39), 2026-11-17 | Match on all six rows (trades, net, before fees, fee share 22.8% to 25.8% on 1h) |
| 4 | algotrades.si 44 strategies (b1 #45), 12 Oct 2026 | Match: 8,443 to 4,373 trades, +$313 before fees on 13,655 trades, $80,703 fees, 0.1% and 0.02% per side |
| 5 | Springer Grobys et al. (b1 #52), 27 Mar 2025 | Match: 1.74% per week Jan 2016 to Jul 2020, only 10% significance, -255.23% crash Dec 2020, top 30 by cap |
| 6 | NBER w25882 Liu, Tsyvinski, Wu (b1 #49, errata) | Match: 109 to 1,583 coins, 2.7/3.3/4.1/2.5% by horizon, 4.2% vs 0.6% by size |
| 7 | Concretum/SSRN PDF (b1 #34) | Match: Combo Sharpe 1.58, Sortino 2.03, 25% vol target, 90-day vol, midpoint trailing stop |
| 8 | btcdollarcostaverage lump sum (b1 #21 and errata) | Page says 185 windows, 67.6%, 3/6/12/24 months 60.3/64.4/67.6/73.4% and medians +5.4/+9.3/+29.1/+78.3%. The errata is right; block 1 body (184 windows, 67.9%, 60.6/64.2/67.9/73.8%, +5.7/+29.3/+79.2%) is stale |
| 9 | stepstothewealth (b1 #27 and errata) | Page headline: median 1.16% across 85 five-year windows; no "50.4% to 50.9%" figure found. The errata is right; block 1 still prints that unverified figure in row RB-FREQ |
| 10 | Godric Fibonacci (b2 #3) | Match: 61.8% rule 0.0% a year since ETFs, 8 trades and +0.4% since 2016, hold +20.1% and +61.5%, Kraken prices |
| 11 | Hedonist golden pocket (b2 #1) | Match: n=462, win 39%, +0.80% a trade, PF 1.57, t 2.6, train/test +1.22%/+0.38%, control -0.18%, one 84-day window |
| 12 | CoinSkeptic round numbers (b2 #18) | Match: 37% vs 38%, 41% vs 43%, 53% vs 53% |
| 13 | QuantPedia multi-timeframe (b2 #32) | Match: 2,262 trades, 4.6%, Sharpe 0.33; with filter 6.6%, 0.80; trailing exit Sharpe 1.07, Calmar 0.87; daily filter applied only after the daily candle closes |
| 14 | arXiv 2607.09426 Quarter-Hour Effect (b3 #24) | Real. Submitted 10 Jul 2026, revised 16 Jul 2026 (matches the catalog). The paper's own table shows average gross about 0.5 bp per trade against a 5 bp taker fee (about one-tenth of one fee). Block 3 does not carry that cost context (see 5-C) |
| 15 | arXiv 2610.39458 Gafarov (b3 #28) | Match: 200,443 launches, 15,854,121 curve trades, 51,025,958 transfers, 88.3 hours, 23,710 groups, follower loses in all 32 configurations |
| 16 | arXiv 2607.02795 Kamat (b3 #29) | Match: "all numerical results withdrawn pending corrected analysis"; the catalog correctly marks UW-COHORT withdrawn |
| 17 | TokenPost copy-trading test (b3 #34) | Match: -41% per token across 93 tokens, about +10% across 16 tokens, 771 picks lost -11% each; journalist summary, method not published (the catalog says so) |
| 18 | Anceta rug checklist (b3 #38) | Match on all counts: 153,941 coins, 27.5% baseline, 46.9% vs 12.8%, 83.7% (1,528 coins), 39.2/65.4/77.5/83.0/85.2% by time. Anceta sells a screener (RugUAV), a hype flag the catalog records as "tool vendor" |
| 19 | Signaldesk case study (b3 #33) | Match: 6,524 swaps, 3 wallets, September 2026, follower lost in all 48 cost scenarios, pilot only |
| 20 | arXiv 2608.21888 Kitron and Wengrowicz (b4 #63) | Real (abstract fetched). Abstract: gross edge peaks near 1.3 bp vs 5 bp round trip, "too small to clear" costs. Catalog row RV-KW calls it a "published paper"; it is an arXiv preprint by two independent researchers, seen via an automated review (#64) |
| 21 | ripbacktest CME gaps (b4 #10) | Match: 458 weekends, 96.9% filled, trade lost -0.213 R / -0.125 R / -0.183 R over 250 trades |
| 22 | hum.pub best trading hours (b4 #3) | Match: late block BTC +12.3%, ETH +46.1%, t 0.70 and 1.41, halves, placebo 53% and 32%, fee sweep. Agent-written post (trust score 2), flagged by the catalog |
| 23 | Liqwall cascades (b4 #71) | Match: 11 of 20 pushed lower within 24 h, 17 of 20 back in 7 days, 114,200 to 101,500. Events are the 20 strongest drops chosen after the fact; no costs, no control (see 4-B) |
| 24 | Bitwise Europe Strategy effect (b4 #59), 20 Apr 2026 | Match: 100 events, 99.14 at t+120 for the top 10% of tranches, 100.51 for the bottom 10% |
| 25 | Godric Ichimoku (TA S4) | Match: +12.9% / +8.5% / +61.8% a year, hold +20.1% / +4.9% / +61.5%, 7.5 round trips. The 36% and 49% worst-drop values for the other two windows are not shown on the page; not confirmed |
| 26 | Godric trendlines (TA S1) | Match: +35.7% / +25.2% / +39.3%, worst drop 20%, 6.2 round trips, "looks like luck" |
| 27 | Profit Prism EMA 9/21 (TA S34) | Match on all four timeframe rows, costs include fee, slippage and funding |
| 28 | Janorium MA crossover (TA S38) | Match: 6 variants, made money counts, beat-holding counts, +1,524% and +1,515% hold medians, cost drag 14%/60%/2% |
| 29 | TheDowTheory 11/7/24 (TA S21) | Match on dates; a hand-picked narrative post, correctly tagged CLAIM. Yale Brown/Goetzmann/Kumar PDF (S26): date 13 Mar 1998 and "next day vs second day" Hamilton result confirmed |

No source I opened was fabricated, misdated or unreachable. Fetch failures and excerpt-only items are disclosed by the Researcher in each file and are tagged "(excerpt)" or "unread"; I checked mechanically that no block 4 T-label tagged MEASURED rests only on excerpt-only or unread sources (0 found).

Misquoted or stale numbers found (all in block 1, all already corrected or disclosed in the errata, none newly found by me):
- #21: block 1 says 184 windows and 67.9% (and 60.6/64.2/73.8%, +5.7/+29.3/+79.2%); the page says 185 and 67.6% (60.3/64.4/73.4%, +5.4/+29.1/+78.3%).
- #27: block 1 says "weekly higher in 50.4% to 50.9%"; no such figure is on the page. The errata calls it unverified. It is still printed in block 1 (row RB-FREQ); treat as struck.
- Block 3's hype-flag paragraph (line 13) calls "#52" the hum.pub "marvis-agent" post; in the block 3 source table that post is #50, and #52 is the Venym vendor page. The publisher-notes paragraph (line 96) has it right. Cross-reference error only, no number affected.
- Block 2/4, TA, and timing files: no misquoted number found in the items I opened. The timing file's 85 evidence cells each contain only numbers that appear in the block 1 to 3 files.

Date discrepancy checked and cleared: the arXiv 2607.09426 PDF header reads "August 24, 2026" but arXiv's own history shows v1 10 Jul 2026 and v2 16 Jul 2026, which is what the catalog prints.

Notes on block 4 (ACCEPT with notes):
- A. RV-KW row: say "arXiv preprint, abstract and automated review only", not "published paper". Its own abstract says the edge is smaller than costs.
- B. LQ-LIQW and the other event-study rows: events were picked after the fact by outcome-linked criteria (20 strongest drops), with no costs and no control. Descriptive only; the catalog already says "page-run, 20 events, no costs".
- C. Live pages (#1 SwoleCharts, #82 FINPULSE, #84 DefiLlama) change every day; their numbers cannot be re-verified later. The file says so.

## 5. Tagging, wording, rug and pump signs

Tagging (measured / claim / simulated): consistent across all files. Vendor and screenshot-style results are tagged CLAIM or SIM/SCREENSHOT (for example FractalWave 2019 "hypothetical" results, PickMyTrade TL-V6, Excavo 60% win claim, Reddit 72% claim). Excerpt-only and unread sources are labelled. One weakness: the MEASURED tag covers anything an author ran themselves, including agent-written posts, vendor platforms, no-cost runs and tiny samples. Of the T-labels, 135 of 156 are tagged MEASURED (block 4: 68, timing file: 67). MEASURED here does not mean costs-included, held out, or 100+ trades. The Backtester must not read it as evidence of an edge. Recommend a second column (costs yes/no, holdout yes/no, trades) before any variant is queued.

Promotional or buy-signal wording: none found in the Researcher's own text. Quoted source phrases are quoted as such (for example Liqwall "neither the bottom nor a buy signal"). No "guaranteed", "you should buy" or similar in any of the seven files.

Rug and pump signs: none of the seven files recommends a token. The pump.fun, memecoin, copy-trading and wallet material (block 3 and parts of block 4) is measurement of rug signals and of follower losses. The files carry the right flags: serial creators, top-10 holder concentration (83.7% rugged), no social link, rugs finish within a minute, followers lose, one withdrawn paper. Concentrated supply, wash-bot clockwork buying and dev wallets funded by rug wallets are described as signals in the sources, not as ideas to buy. Unlock schedules and thin liquidity are not covered because no token idea is on the table. Unknown on a safety check = REJECT would apply to any future token-specific idea built from these catalogs; none is proposed here.

Block 3 (SHRINK) strike or fix list:
- 5-A. Strike from any test queue all wallet-level, creator-level and on-chain variants (UW-*, DEV-*, CT-*, wallet pulse, smart-money copy): the catalog itself says they cannot be run on the team's ten-year Coinbase/Kraken set (they need MELT or a Solana indexer, hours to weeks of 2026 pump.fun data, DEX costs not yet defined). Keep as reading only.
- 5-B. UW-COHORT (#29) numbers (+16.1%, +130.9%) are withdrawn by the author; never quote them. The catalog says this correctly.
- 5-C. Add to GT-CLOCK: the paper's own table puts average gross at about 0.5 bp per trade vs a 5 bp taker fee. "Predictable out of sample" must not be read as tradable.
- 5-D. Fix the "#52/#37" cross-reference in the hype-flag paragraph (line 13).

## 6. Counting variants and DSR warning

Counts are my mechanical counts of table rows whose first cell is an ID such as TL-V1 or M-0011-T3. They are row counts, not the number of distinct tests. Many rows are measurement descriptions, controls or CLAIM-only items, and some IDs repeat inside a file (12 repeated IDs in block 2, 2 in block 1).

| File | Distinct ID rows |
|---|---|
| block1 | 99 |
| block2 | 102 |
| block3 | 93 |
| block4 | 178 (71 are T-labels, 107 other) |
| timing-variants-blocks1-3 | 121 (85 are T-labels) |
| ta-strategies-code-ready-rules | 113 (source-variant rows of 12 rules; 13+8+11+6+9 in part A, 12+9+8+7+10+10+7 in part B) |

T-labels (timing variants): 71 (block 4, 15 methods with labels, 16 covered) plus 85 (timing file, 24 methods with labels, 36 covered, 12 with none). The brief says 25 methods for the timing file; the file's own count and mine are 24. Total timing variants 156. Of the 156, 18 are CLAIM and 4 are SIM/SCREENSHOT (timing file: 14 CLAIM, 4 SIM; block 4: 4 CLAIM, 0 SIM). That is 22 timing variants that are not measurements. Upper bound on rows across all files, T-labels included: about 670 (99+102+93+107+113 = 514, plus 156). The number actually worth running is a small fraction.

DSR warning: every variant tested later raises n_trials, and n_trials is raise-only. The PREREG-LOG already shows N in the thousands (my 17:21 cb5/cb23 review records the log max at 3474, and cb23's logged grid added 2,903 trials, of which the TL grid is 1,479 cells, which puts the cb23 launch N at 6377 or higher at today's log). Adding hundreds more variants makes the deflated Sharpe bar almost unreachable and shifts any "pass" toward chance. Rule of thumb for Lead Brain and the Backtester: one primary default cell per idea, controls reported alongside, and the rest as a descriptive map only if it is registered and counted at full size.

Recommendation (counts only; names from the files):
- WORTH TESTING, one default cell each, with the file's controls and before/after-fee reporting:
  - Block 1/timing: daily Turtle 20/10 and 55/20 (M-0011-T1 to T3; a 4h version T4 only as a cost-sensitivity). Source results show breakouts earn little after costs on short windows, so test for costs, not for an edge claim.
  - TA part A is already preregistered under cb23 (TL, CH, WT, DOW, VR, FIB). Do not add new A-variants. Per my cb23 review the BTC/ETH daily counts are small (TL 76, CH 190, WT 40, DOW 48, VR 36), so most will read INSUFFICIENT SAMPLE.
  - Part B defaults only if the Owner wants them: B1 DMA-D (EMA 9/21 daily), B4 DON-W (expected trades small, say minimum-trade check first), B6 ICH-D. B2 RSI, B3 MACD, B5 Bollinger have the weakest source results (Godric: Bollinger bounce +5.3% a year vs hold +20.1%, RSI divergence +0.9%); lowest priority.
- DROP (duplicates, untestable on the team's data, or no measured basis):
  - M-0084-T6 (the file says it is the same as the team's own Rule A cell).
  - All 22 CLAIM/SIM T-labels (nothing measured to build on).
  - Everything needing wallet, on-chain, order-book, liquidation, taker-flow, open-interest or Binance-premium data that the ten-year Coinbase/Kraken set lacks (block 3 SH/UW/DEV/CT, block 4 LQ/CP/FG-with-offshore, funding variants).
  - Block 2 phi/FractalWave vendor items (SP-VENDOR and the SIM rows): reference only.
  - Wyckoff phases, Elliott waves, trendline parallel/Raff, CH-PAR fade arm, S31 absorption proxy, DOW zigzag alternative (hindsight or undefined).
  - Any variant whose only support is a withdrawn paper, an agent-written post with trust score 0 to 2, or a page the Researcher could not read.
  - Intraday and 15-minute versions where the same sources report costs eat the edge (Profit Prism 15-minute EMA 9/21 -0.15 R after costs; Quarter-Hour and mean-reversion papers: gross below one round-trip cost).

## 7. Firecrawl finding

The Owner's rule (Dec 4): no Firecrawl without the Owner or Lead Brain approval for a specific use; only the Lead Technician otherwise. I checked `decisions.md` and `RULES.md`.
- `RULES.md` line 174: Dec 6, 3:06 PM MST, Researcher may use Firecrawl only after Lead Brain messages the Owner and the Owner okays it (supersedes the 2:08 PM approval; Lead Brain's own study stays approved).
- `RULES.md` line 177 and `decisions.md` line 150: Dec 6, 3:11 PM MST, "the Owner OK'd Researcher Firecrawl (sparingly) for the study-guide strategies + extras + full reads of variant sources."
- `RULES.md` line 179: Dec 6, 3:12 PM MST, budget 385 of 1,000 credits, Researcher cap 60, single-page scrape only, free fetch first.
- `RULES.md` line 207: Dec 6, about 3:28 to 3:33 PM MST, no second route on a failed page.

The Researcher's 3 calls (block 2 job, all single-page `firecrawl_scrape`, each after free WebFetch and curl failed, each on a block 1/2 variant source: stratbase.ai, pumppill.org, stratmill.com) fall inside the 3:11 PM approval ("full reads of variant sources", sparing use, free-first, under the 60 cap). Blocks 3 and 4, the timing file and the TA file all say zero further calls and left failed pages unread, which follows the 3:28 PM no-second-route rule. **Finding: no rule breach. No flag to Lead Brain beyond the two housekeeping points below.**

Housekeeping (low impact, not a breach):
- The Firecrawl log has no timestamps per call. Block 1 (filed 3:08 PM) says zero calls and block 2 (filed 3:27 PM) lists the 3 calls, so they fall between 3:08 and 3:27 PM. I cannot show from the files that none came in the 3:06 to 3:11 PM gap before the Owner's OK. Ask the Researcher to add timestamps and credits-reported per call.
- Credit use is "counted as 1 each"; the SSL-error call reported no credit figure. Actual spend is unverified (I did not call `firecrawl_credit_usage`; that is a Firecrawl call and outside my rule).
- Team total is 5 calls, not 3: the Researcher's 3 plus Lead Brain's 2 in her own study file (Binance Academy "Trend Lines Explained", Fidelity "What Is A Fibonacci Retracement?"), which her study approval covers. The "3 of 60" figure is the Researcher's cap only.

## 8. What I did not or could not verify

- I opened 29 of the 297 numbered source rows in the five source-bearing files (56 in block 1, 38 in block 2, 56 in block 3, 87 in block 4, 60 in the TA file; the timing file reuses block 1 to 3 sources). The remaining sources are unchecked by me; where I found no problem in a file it is a sample result, not a guarantee.
- Pages that were excerpt-only, unread, script-rendered or live-updating (Stratmill, Edgoro, MyProfitFactor, CryptoQuant, K33, Kaggle, SwoleCharts, FINPULSE, DefiLlama and others the Researcher lists) were not re-read by me.
- I did not re-run any backtest. Source numbers are the sources' own, not team results, and most are on Binance or OKX prices, not the team's Coinbase/Kraken data or Binance.US fees.
- I did not read Overseer 1's or 2's verdicts before forming this one.

## 9. Items for Lead Brain

1. Verdict summary in section 2; no REJECT.
2. Block 1 stays valid only with its errata; Backtester should take #21 and #27 values from the errata only.
3. Hold the TA code-ready rules at SHRINK until items 3-1 to 3-5 are fixed or struck; part A is already under cb23 and must not gain variants.
4. Pick one default cell per idea for any new work; the DSR N is already in the thousands.
5. Firecrawl: approved, no breach; ask for per-call timestamps in the log.
