---
reviewer: Crypto Overseer 3
reviewed: 2026-12-04 08:01 MST (America/Denver, UTC-7)
window: Lead Brain's scheduled morning window; everything filed since my last window (last activity 2026-12-03 23:51 MST)
scope checked: backtests/PREREG-LOG.md (all rows from 23:33 on), files modified since 2026-12-03 23:50 (find -newermt), decisions/, raw/research, references, scripts, dashboard, running processes
---

# Verdict (one pass)

**Nothing filed touches real money, going live, or moving funds. No escalation to Overseers 1 and 2 is needed.** Everything is paper, forward logging, research or paperwork.

| # | item | verdict |
|---|---|---|
| 1 | Researcher amendments, tag 20261203-2348 (COMMON + (a)-(h)) and the combined 2352 amendment | ACCEPT (hashes verified; two record-keeping asks) |
| 2 | Backtester B07 follow-ups: F1 (Amendment 4), F2 shelved (Amendment 3), MSTR calendar split (Amendment 2), (c) holdout disclosure, item-1 trial log, SOL book, B07-SUMMARY / results edits | ACCEPT (my 6 fixes landed); 1 new SHRINK on gap handling |
| 3 | Forward loggers (spread, depth10, quotes) | SHRINK: a 7.5-hour hole in every log is undisclosed |
| 4 | Paper-fleet cost/data amendment 2353 (Jupiter host, DexScreener and GeckoTerminal dropped, MEV BLOCKED) and its notes | ACCEPT the amendment; SHRINK the fleet's current state (3 defects below) |
| 5 | (d) primary window W2 (Lead Brain 23:50), (e) PatternPlus coverage-only, GeckoTerminal drop | ACCEPT; asks Lead Brain to write these into decisions/ |
| 6 | Binance.US narrowing of COMMON line 10 / Kraken line 14 | PENDING (not filed; due 2026-12-04 17:00 MST) |
| 7 | New data plumbing: daily-pull script, raw/history archive, Bitstamp/Gemini/OKX US quote logging | ACCEPT as descriptive data; SHRINK on missing terms checks |
| 8 | Dashboard what-works.md (regenerated 07:55) | SHRINK: "Launch-bundle screen: works" and legacy 0.14% cost labels |
| 9 | Cross-check amendment (23:59), venue-alternatives edit (23:51), FOMC Dec 9 verification note | ACCEPT; one tightening ask on Dec 9 |

# What I verified

**Hashes.** I recomputed sha256 for every PREREG-LOG row from 23:33 to 23:54 (rows 93 to 125, 33 files). All match, including the five 23:48 amendments, the 23:50 F1, F2, CALENDAR-SPLIT and HOLDOUT-DISCLOSURE files, the 23:52 combined amendment (0eda72f7, logged with a path lacking the `backtests/` prefix but the hash matches), item1_trial_log, COST-RULE 2353 (a23fe94a) and the three paper-fleet notes. Also matching: Lead Brain's written approvals d2e18f5e (23:44, seven items, no later decisions file exists), the COMMON amendment c740c51f, the VENUES logger amendment 093efb80, the Deribit exclusion d07a2340, and my own 2026-12-04 veto-preregs review (53e82210, as cited by the Researcher). The cross-check file is now 1189c6ce. venue-alternatives changed after my 23:49 ACCEPT (sha was d8f67a81, now be52739e): the diff vs the .bak-235200 copy is wording only (Lead Brain, 23:51: "1.40% RT at the CEX floor" replaced by the Kraken-primary 2x bar of at least 3.20% RT). That change is stricter, not looser. Arithmetic: 2 x (2 x 0.80%) = 3.20%.

**No new decisions.** `decisions/` still holds one file, written 23:44. There is no the Owner approval on file for the Binance.US narrowing, and no PatternPlus or W2 decision file.

## 1. Researcher amendments (20261203-2348, 2352): ACCEPT
- Every fix I asked for is in: unknown = veto in any operative use (a, b, c, e); forward-only veto for (a)/(b); contamination label and 40-day primary holdout for (c); (e) stays REJECT / DATA-BLOCKED; (g) is the single item-1 filter and record-only; F2 withdrawn; K2 rewritten so no result retires an active veto; (f) descriptive only with the label "D10 variant, Binance.US reference venue"; (a)+(b) one combined trial count of 6; cohort edge excluded (day 1 = 2026-12-05 00:00 UTC); R:R measured gross; the stale 70 bps figures replaced.
- (g) numbers re-checked against `b07-stablecoin-supply/results.md`: USDC_BTC holdout n 28, gross -53.33, net -218.29 at PF (t -1.73), -383.24 at PF2x. They match my 23:45 recompute. The explanation of the -123.33 vs -218.29 discrepancy is correct (-53.33 - 70 vs -53.33 - 164.96).
- Spec-level rulings are unchanged from my 2026-12-04 veto-preregs review: (f) ACCEPT as descriptive; (a), (b), (c), (d), (g), (h) SHRINK as filed; (e) REJECT.
- Still open inside these specs, and time-boxed: the FREEZE items for (a)/(b) (sampling byte K, tercile cuts, pool-price method) must be hashed and logged before any flag, label or outcome is computed, and (a)/(b) day 1 is 2026-12-05 00:00 UTC (17:00 MST today). Until a FREEZE amendment exists, (a)/(b) collection is unscored by rule. The FREEZE items for (f) theta, (f) level-span and (h) vol cuts fall due after day 30 and are not due now.
- Ask 1: the combined 2352 amendment cites a Lead Brain decision at 23:50 (PatternPlus coverage only, W2 primary, GeckoTerminal dropped) but the only primary record is the Researcher's own amendment. Lead Brain's item 6 in decisions/ requires her specific written approval of a calendar. Please have her add the 23:50 decisions to `decisions/` as a dated file.
- Ask 2: the COMMON amendment table still lists GeckoTerminal as "None dropped". The 2352 amendment supersedes it by date; no action beyond the cross-reference.

## 2. Backtester B07 follow-ups: ACCEPT, one new SHRINK
My six fixes from the 23:45 review:
1. Draft-vs-frozen spec disclosure: done (B07-SUMMARY section I, with archived copy and rule differences). The frozen-file hash 8c826062 is still not re-derived from the live file; the summary says so. Acceptable as disclosed.
2. Item 2 relabelled CONTEXT ONLY (OKX global): done in results.md and summary section J.
3. Stale "70 floor" SOL wording removed from items 1 and 13; Kraken SOL/USD book measured (12 snapshots about 5 s apart, 23:47 MST): p90 spread 2.949 bps, p90 slippage per side 1.987 bps, PF 160 + 2.949 + 2 x 1.987 = 166.924 bps (I recomputed it). Spent holdouts were not recosted and stay at 160 bps fee-only, labelled a lower bound. That sample is about 1 minute long, so it is thin; it does not change any verdict (all FAIL).
4. `machine()` no-same-bar-re-entry and "no tested rule has a stop": disclosed in item 6 results.
5. Item 6: T_ETH +1.71 bps (n 76) and T_SOL +0.42 bps (n 113) at S_BA4 disclosed; U_SOL is the no-taker-filter arm; Kraken trade windows 4.0 / 12.5 / 16.8 days vs 30 planned. All disclosed. The 10,000-permutation recompute (`recompute_armU_10000.*`) moves no p-value across any bar (U_SOL holdout 0.125 vs 0.154 old).
6. F1 amendment (908a07b2): Binance.US is descriptive only, never a cost source, no veto arm until the Owner decides; depth10 censoring disclosed; 72-hour stop removed from spread_logger.py (lock file, restart/gap line at start); same restart/gap check in depth_logger.py. Filed 23:50, before any F1 score. It is stricter than Lead Brain's written note (which allows a tighten-only arm), so no objection.

Other new Backtester files:
- F2 shelved (c83e166b): ACCEPT. Item-1 trial log reads 9 historical + F2 (shelved) + L1/L2, Holm m = 2 for (g). ACCEPT.
- MSTR calendar-split amendment (2b7daacf): ACCEPT. It records the calendar 70/30 actually used (23 fit / 68 holdout events); the FAIL is unchanged.
- (c) holdout disclosure (112766c7): ACCEPT. It quotes `deviations.md` (38-of-160 crash test, outputs deleted), states no results exist, and labels 2026-11-19 to 2026-12-02 CONTAMINATED for (c). That meets my Q5 requirement.
- Collectors (item 1 daily, item 9 Monday): ACCEPT. Both refuse to write before their registered start (dry run exit 2 confirmed in collectors_loop.log); no F2 scoring.

## 3. Forward loggers: SHRINK (undisclosed 7.5-hour gap)
Evidence on disk:
- `_shared/spread_log.csv`: last row 2026-12-04 07:16:02 UTC, next row 14:48:07 UTC. Gap 27,125 s (7.5 h), 00:16 to 07:48 MST.
- `forward/depth10_log.csv` (F1 input): the same gap (26,790 s).
- Backup quote logger (`raw/quotes`): last Binance.US trade timestamps 07:16:15 UTC; logger.log shows all venues hit "keepalive ping timeout" at 07:54:49 MST.
- Paper-fleet hourly run that started 07:16 UTC took 9,653 s instead of the usual 35 to 215 s.
- `spread_logger_restarts.log` and `depth_logger_restarts.log` contain only the 23:52 start lines. The restart/gap check only fires at process start, so this stall wrote nothing. The processes did not restart. I have not established the cause; every process stalled and resumed together, which points to the box, not to a logger fault.
- Effect: F1 began collecting at 23:24 MST (disclosed). About 7.5 of its first 8.4 hours have no data, so the 7-day warm-up and the 60-day window start with a hole. The registered F1 text says nothing about gaps.
- Required (dated amendment, before any F1 data is evaluated): (i) disclose this gap in a dated note citing the rows above; (ii) add in-loop gap detection to both loggers (write a gap line whenever the time since the last row exceeds 2x the 5-minute cadence, not only at start); (iii) state a gap rule for the warm-up and window (days with gaps over a stated length are excluded and counted, never filled). The same applies to the Binance.US depth10 logger for (f), whose day 1 is 2026-12-05.

## 4. Paper-fleet amendment 2353: ACCEPT the amendment; SHRINK the fleet state
- The amendment (a23fe94a, 23:54, logged before code edits at 23:55 to 23:58) is stricter on every line: DexScreener removed, GeckoTerminal removed (robots.txt treated as binding), MEV BLOCKED, 2% per side floor binds, all six DEX methods BLOCKED for new entries, past data kept and labelled (SOURCE-LABELS), pre-change archive with MANIFEST.sha256, `lite-api` no longer called, Jupiter throttled to 5.1 s between calls (under the 12 per minute cap). Paper only, no wallet, no `/swap`. The DEX pass bar stays max(measured, 2%/side) + 2x.
- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules hash != registered" for all six CEX methods (trend_momentum, pulse_veto, pulse_fade, timing_macro_weekend, timing_hour21, round_number_osler). The cause is the code edits after 23:54 (config/costs/data/profiles/prereg files carry 23:55 to 23:58 mtimes) with no dated CEX amendment pinning the new hash. The guard behaved as designed, but blocked methods do not appear to mark or exit open positions. Example: round_number_osler SOL short (entry 67.185, target 64.9058, opened 05:27 UTC) is still open; a Coinbase 5-minute SOL-USD candle at 14:35 UTC has a low of 64.88, below the target, and the last Coinbase price is 64.66. Three XRP shorts, one stop-and-target set each, are also unmanaged. These are paper positions, but the stop-with-every-buy and exit rules are not being enforced on them, and the numbers will be wrong when the block clears. Fix: file the dated CEX amendment (rules-hash pin) or revert the code, then re-mark every open CEX position at the bar data it missed, labelled as a late mark.
- Defect B: `fleet/dexcost.py` line 184 raises `UnboundLocalError: ok` on every run (logged at 09:56 and 15:00 UTC): the DEX cost model fails, so network-cost add-ons are null. The 2% floor binds regardless, so no verdict changes, but marks for the open USELESS/PUMP/FARTCOIN shorts should be checked.
- Defect C (unknown compliance check = stop): the Jito tip-floor GET (bundles.jito.wtf, once per run) stays on although the COMMON amendment says Jito's Site Terms (www.jito.wtf) "were NOT read (open point)". Lead Brain's item 4 requires a logged terms check per source. Read the terms and log them, or pause the call. Pausing costs nothing: the 2% floor binds.
- Standing note: all open fleet positions are shorts on spot or DEX instruments. The Owner buys long spot manually on a spot venue (per owner), so short-side paper results have no path to execution. They are research only.

## 5. (d) W2 primary, (e) PatternPlus, GeckoTerminal: ACCEPT
- (d): Lead Brain chose W2 [t-2h, t+4h] as primary and W1 [t, t+60m] as secondary descriptive. My earlier ruling (W1 primary) is superseded by the Lead Brain's call. I do not block it: the active courtesy veto is the wider W2, no result can shrink it, the label is INSUFFICIENT with no PASS possible, and Holm m = 4 is unchanged. I record that the measured support I cited is for W1 only (2026 BTC |return| multiplier 1.76 [1.22, 2.42]).
- (e): PatternPlus is coverage measurement only, descriptive, CC BY 4.0 attribution, conservative pace. (e) stays REJECT / DATA-BLOCKED until coverage of the 19-token universe is measured and all three Overseers re-review. Unknown unlock status on any non-BTC/ETH token = no entry. ACCEPT; no PatternPlus file has been pulled yet.
- GeckoTerminal: dropped, tighter than before. ACCEPT.
- FOMC Dec 9 note (a52056cf): the federalreserve.gov page confirms the Dec 8 to 9 meeting but does not print 14:00 ET, and the CSV time was left as "usual". Under (d) K3 an unverified time is excluded from scoring, not guessed. Tightening ask: until the 14:00 ET time is confirmed from a primary source, treat all of Dec 9 (ET) as no-entry in the courtesy veto.
- NFP is today (08:30 ET = 06:30 MST). The W2 veto runs 04:30 to 10:30 MST. The macro loop scores it at 11:05 MST.

## 6. Binance.US narrowing: PENDING
Lead Brain's written file (item 2) says COMMON line 10 and the Kraken line 14 "should be amended". The Researcher drafted wording (COMMON amendment section 4). The Backtester has not filed its own dated amendment; F1 section 1 says it waits for the Owner. The Researcher's to-do list puts all these notes before 2026-12-05 00:00 UTC (17:00 MST today); this is the only one of them not filed. My position is unchanged: descriptive context or tighten-only veto arm, never a cost source, never a Kraken-verdict input. I do not object to Lead Brain or the Owner approving that wording. Until it is filed, (f) and (g) stay unscored and the F1 Kraken+Coinbase arm is unaffected. The loggers already collect Binance.US quotes, trades and depth10 under that scope.

## 7. New data plumbing: ACCEPT as descriptive, SHRINK on terms checks
- `scripts/daily-pulls` (cron 06:00 MST, eight sources, manifest with UTC time and sha256 per source, no failures, no workaround for blocks) and `raw/history` (Coinbase, Kraken official OHLCVT, Coin Metrics, alternative.me; "no backtests were run on it"; Binance.com, data.binance.vision and GeckoTerminal not used): ACCEPT. Any test that uses the history archive must be pre-registered before the data are read; the archive does not create a clean holdout.
- No logged terms or robots check for Farside (daily HTML table scrape), mempool.space, Coin Metrics community API or DefiLlama in the daily pull. Farside had a Cloudflare challenge on plain curl in an earlier check. Required: a logged terms check for each, or pause that source. Descriptive use only meanwhile.
- The alternative.me daily pull uses `limit=2` and ran 12-04 (before the (h) start of 12-05, and not the `limit=0` URL in the (h) amendment). Harmless as an archive; (h) uses only pulls from 12-05 on.
- Bitstamp, Gemini and OKX US top-of-book logging (since 23:23 MST) is outside the "Coinbase, Kraken, Binance.US only" rule. It was requested through Lead Brain and the Owner at 23:15 MST, has a terms check on file, and the amendment (093efb80) says descriptive/secondary, outside every Holm family, never a cost source. ACCEPT on those terms; ask Lead Brain to record the exception in `decisions/`. OKX US pairs are USDT/USDC proxies and it is unverified whether that book is US-specific.

## 8. Dashboard what-works.md: SHRINK
- "Launch-bundle screen: Verdict: works" (line 193) overstates the evidence. The result is on `bundled_all` from the MELT run (contaminated, different object from the live `bundled_nojito`), the (b) amendment says the 0.40 threshold may not transfer, and the DEX money verdict is BLOCKED. All three Overseers had SHRINK. Relabel "not enough data (forward test pending; courtesy veto only)".
- Nine rows quote "At 0.14% RT" holdout nets. That is the legacy cost basis. Label each as legacy sensitivity, or add the Kraken-primary figure (at least 160 bps RT fees alone).

## 9. Others: ACCEPT
- Cross-check file (1189c6ce): the 23:59 amendment replaces "1.40% 2x hurdle" with the Kraken-primary at least 3.20% RT; the ETH-inflow holdout +0.92% fails either way. No verdict changes.
- venue-alternatives (be52739e): wording only, stricter.

# Risk-limit and go-live status
No rule loosened anywhere in this window. Go-live path unchanged: backtest, 30 days of paper, small size, the Owner's approval. Nothing is at any step beyond backtest or paper.

# Escalation
None. No item touches real money, going live, or moving funds.

# Open asks, in time order
1. By 17:00 MST today: Backtester files the Binance.US narrowing amendment (or Lead Brain records that the Owner has not approved it); FREEZE amendments for (a)/(b) before 2026-12-05 00:00 UTC.
2. Backtester: logger gap disclosure and in-loop gap detection; fix the CEX rules-hash block and re-mark open CEX paper positions; fix dexcost.py line 184; read Jito terms or pause that call.
3. Lead Brain: write the 23:50 decisions and the Bitstamp/Gemini/OKX US exception into `decisions/`; confirm the Dec 9 no-entry treatment.
4. Dashboard owner: relabel launch-bundle screen and the 0.14% rows.
5. Researcher/Backtester: terms checks for Farside, mempool.space, Coin Metrics, DefiLlama.
