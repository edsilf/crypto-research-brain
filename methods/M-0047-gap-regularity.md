# M-0047 Gap regularity (clockwork flag)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **forward paper**

## CFO's note

This flag looks at the gaps between trades and marks very regular, clockwork timing as a possible bot-like pattern. The idea is that mechanical timing might say something different about the flow than irregular, “human” timing. A related measurement found those timing features barely separated ordinary wallets from bots. A small paper-trading book was slightly ahead after a handful of closed trades (about +2.3% after seven closes on the regular-exchange book), which is far too few for a verdict. There is not enough data yet to say this works.

| Field | Detail |
|---|---|
| Also known as | clockwork; pulse-inter-trade-gaps; pulse_veto paper book |
| What it is | Flag regular, clockwork inter-trade gaps as a bot/organic timing feature, researched and also run as paper books. |
| Where the idea came from | Pulse inter-trade gap research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | Dec 3 research / paper preregs pulse_veto.md |
| Run dates | Research Dec 3; paper fleet snapshot Dec 4, 2026, 11:12 PM MST |
| PREREG file(s) | raw/research/2026-12-03-pulse-inter-trade-gaps.md; backtests/paper-fleet/preregistration/pulse_veto.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data as a confirmed edge. Related 'ragged gaps as human' measured timing features barely separated organic wallets from bots. Paper fleet as of Dec 4, 11:12 PM MST: clockwork CEX open 4, closed 7, return +2.28%, equity $1,022.80; DEX book blocked at $1,000. Far too few paper trades for a verdict. Some related Dec 3 folders (pulse-majors-clockwork-hawkes) have no results.md.
- **Results files listed:** dashboard/what-works.md (paper snapshot); raw/research/2026-12-03-pulse-inter-trade-gaps.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0049](M-0049-lengthening-gaps-fading.md) Lengthening gaps = fading (forward paper)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0047.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0047.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` | mentions 1 line(s): L4; e.g. “- Applies to the six DEX methods (trend_momentum_dex, pulse_veto_dex, pulse_fade_dex, lineage_graveyard, smart” |
| 2026-12-03 | Study file | `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` | mentions 2 line(s): L24, L44; e.g. “- pulse_veto_dex (needs 1h bars and a trade tape)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-pulse-deep.md` | mentions 2 line(s): L39, L42; e.g. “/ E / Can bots fake the heartbeat? / Yes. Public volume bots ship randomized intervals/sizes and 100-wallet ro” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-8no0x8-account-pattern.md` | mentions 1 line(s): L17; e.g. “Batch 03 took apart the single post the Owner shared (x.com/8no0x8/status/2128572480688160982, 2026-12-03 19:30:01” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` | mentions 4 line(s): L7, L12, L15, L34; e.g. “overseer_verdict: ACCEPT as risk-raising evidence. "Ragged/ALIVE" can never count in favour of a buy. MACHINE/” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-sample-run.md` | mentions 1 line(s): L26; e.g. “- **10-s rhythm labels:** BTC 152 of 165 windows "ragged", 0 "clockwork". WIF/BONK had zero taker buys in 81–9” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-whale-execution-footprints.md` | mentions 4 line(s): L19, L33, L41, L42; e.g. “the Owner asked what whales "commonly do" when they buy and how that shows up as a pulse. Big buyers rarely hit th” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-coordinated-pump-groups.md` | mentions 1 line(s): L55; e.g. “- Shared sources: Xu & Livshits, La Morgia, Clough & Edwards, Moura. The pulse file owns detection timing, rus” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L36; e.g. “- **Uncovered red flags:** this batch does not test thin liquidity as a rule, token unlocks, clockwork wash-bo” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-03-pulse-theories.md` | mentions 5 line(s): L13, L22, L24, L29, L79; e.g. “/ 1 / Gaps between buys: ragged = human, clockwork = wash/bot, lengthening = fading / Wash trading is real and” |
| 2026-12-03 | Overseer review / clearance | `raw/research/2026-12-03-pulse-8no0x8-demo-review.md` | mentions 1 line(s): L65; e.g. “- Measured work does not support "bots can't fake human jitter": timing entropy barely separates MEV/Sybil bot” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-backtest-specs.md` | mentions 8 line(s): L23, L25, L37, L42, L44, L46 (+2 more); e.g. “## (2) BTC/ETH public-trade baseline — clockwork share and Hawkes branching ratio n” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-inter-trade-gaps.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 6 line(s): L3, L7, L13, L27, L29, L48; e.g. “topic: Pulse theory 1 — gaps between buys (inter-trade times): ragged = human, clockwork = wash/bot, lengtheni” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-backtest-specs.md` | mentions 1 line(s): L75; e.g. “- Clockwork wash-bot buying (regular inter-trade gaps / coordinated size; see also the pulse-theory notes, wit” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-funding-source-tracing.md` | mentions 1 line(s): L63; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md` | mentions 1 line(s): L52; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md` | mentions 1 line(s): L60; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-mixer-bridge-hops.md` | mentions 1 line(s): L46; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-rug-deployer-graveyard.md` | mentions 1 line(s): L57; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 1 line(s): L53; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-tools-comparison.md` | mentions 1 line(s): L52; e.g. “- **Uncovered red flags (not tested here):** thin liquidity as a rule, token unlocks, clockwork wash-bot buyin” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | mentions 5 line(s): L27, L109, L111, L141, L157; e.g. “/ C / Whale execution footprints: TWAP-follow, wallet-identity features, same-size drip as entry / Moderate on” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md` | mentions 3 line(s): L5, L11, L19; e.g. “inputs: 2026-12-03-batch-03-pulse-theories.md, 2026-12-03-pulse-inter-trade-gaps.md, 2026-12-03-pulse-hawkes-i” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-05-x-references-verdict.md` | mentions 1 line(s): L29; e.g. “/ 6 / 8no0x8 Pulse Desk (2128572480688160982) / Hype / unverified screen-recording / Hype / **REJECT** (uncha” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 6 line(s): L38, L43, L46, L101, L111, L115; e.g. “/ C3 / "Clockwork = MACHINE" would also flag legitimate TWAP drips / **ACCEPT** as a qualifier on the batch-03” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L119; e.g. “/ Rug/pump flags / Concentrated supply (MELT 36.5% average; LIBRA 82%, vendor claim), thin liquidity (Solidus ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md` | mentions 6 line(s): L7, L19, L30, L73, L106, L130; e.g. “- 2026-12-03-pulse-inter-trade-gaps.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-05-x-references-review.md` | mentions 1 line(s): L40; e.g. “/ 6 / 8no0x8 pulse desk (2128572480688160982) / **REJECT** / **SHRINK** (veto only) / Unverified screen-recor” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 9 line(s): L38, L131, L175, L188, L217, L220 (+3 more); e.g. “/ H / Coinbase/Kraken sample run / ACCEPT (method facts) / REJECT (any trading use) / I re-ran the code on the” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 1 line(s): L239; e.g. “/ Idea 6, pump groups / `backup-pulse-rush-orders-coordinated-pumps.md` / This review's idea 6 for veto-only u” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 2 line(s): L75, L181; e.g. “/ Rug/pump red flags / Covered in part: dev/linked funding (1, 3), concentrated supply (4), wash trading as a ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 8 line(s): L4, L13, L23, L68, L71, L80 (+2 more); e.g. “batch: 03 — order-flow "pulse" theories (Researcher files: batch-03 index, pulse-inter-trade-gaps, pulse-hawke” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-batch-05-x-references.md` | mentions 1 line(s): L33; e.g. “/ 6 / 8no0x8 pulse desk (2128572480688160982) / [page](../references/2026-12-03-ref-8no0x8-pulse-desk.md) (summary; full re” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-8no0x8-pulse-desk.md` | mentions 2 line(s): L15, L39; e.g. “- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK):** no change to the batch 03 **REJECT*” |
| 2026-12-03 22:09 | PREREG-LOG row | `backtests/PREREG-LOG.md#L23` | 2026-12-03-pulse-majors-clockwork-hawkes (sha e3b54ec28bb2) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L48` | paper-fleet pulse_veto/v1 (sha fe7cdab69013) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L54` | paper-fleet pulse_veto_dex/v1 (sha ebd4229aac78) |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L9; e.g. “- Research basis named by the entry: raw/research/2026-12-03-pulse-inter-trade-gaps.md, -pulse-hawkes-intensit” |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md` | mentions 1 line(s): L32; e.g. “/ pulse_veto@v1 / adf2c58a16d51feb62d13865bc49adddf257afce9297814f178e4b3536adcafb /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L65; e.g. “- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules ha” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 2 line(s): L23, L25; e.g. “/ `backtests/paper-fleet/preregistration/pulse_veto_dex.md` (444) / lines 21, 112, 114 / Same. /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | mentions 1 line(s): L209; e.g. “- Hold: not stated. Filters: wallet count, gap regularity, size dispersion. Venue: new token launches (not sta” |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/pulse_veto.md` | listed in the catalog (prereg_path); mentions 5 line(s): L1, L10, L16, L18, L56; e.g. “# Pre-registration: pulse_veto v1 (experimental, segment cex)” |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-P-pulse.md` | mentions 1 line(s): L8; e.g. “- Round-1 pulse work (2026-12-03-pulse-*) used Kraken TRADE-LEVEL flow (clockwork gaps, Hawkes, concentration)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan.md` | mentions 1 line(s): L16; e.g. “Adversarial / false-positive check (item 8): (a) fire rate (flags per day, share of decision times) of each FA” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/test_plan.md` | mentions 2 line(s): L1, L7; e.g. “# Test plan — BTC/ETH public-trade baseline: clockwork share + clock-aware Hawkes n (Researcher spec 2) — logg” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-veto-baseline/test_plan.md` | mentions 3 line(s): L4, L7, L24; e.g. “Per CFO/the Owner scope: pulse signals are VETO-ONLY flags, never entries. Do burst / clockwork-gap / Hawkes-intensi” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L5; e.g. “- pulse-majors-clockwork-hawkes: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 2 line(s): L8, L10; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/pulse_veto_dex.md` | mentions 5 line(s): L1, L10, L16, L18, L56; e.g. “# Pre-registration: pulse_veto_dex v1 (experimental, segment dex)” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/pulse-8no0x8-heartbeats.md` | mentions 1 line(s): L23; e.g. “Rated **REJECT / HYPE** as a profit claim: the dashboard clock says "Nov 30" on a Dec 3 post, and the numbers ” |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | mentions 1 line(s): L13; e.g. “/ Taker-flow gap / Hawkes burst baseline (veto baseline, fading A/B/C, majors clockwork/Hawkes) / OPEN, never ” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-results-whatif-fc-review.md` | mentions 1 line(s): L33; e.g. “- Holdout flagged event counts and mean 5-minute adverse excursion (MAE5) match the table. S1: ETH HAWKES n 12” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-taker-flow-funding-veto-review.md` | mentions 2 line(s): L8, L48; e.g. “/ 1. pulse-taker-flow v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes, S3 fading m=4) / CLEARED-WITH-CON” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-researcher-variant-catalogs-review.md` | mentions 1 line(s): L110; e.g. “Rug and pump signs: none of the seven files recommends a token. The pump.fun, memecoin, copy-trading and walle” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | mentions 5 line(s): L59, L94, L223, L233, L243; e.g. “/ 27 / `raw/research/2026-12-03-pulse-inter-trade-gaps.md` (team backup copy of the Dec 3 research; primary pa” |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-pulse-taker-flow/PREREG.md` | mentions 4 line(s): L1, L11, L36, L37; e.g. “# PRE-REGISTRATION: PULSE TAKER-FLOW SET v2 (Kraken BTC/ETH taker flow: veto baseline, lengthening-gaps fading” |
| 2026-12-06 15:04 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L306` | pulse-taker-flow PREREG v2 (S1 veto baseline m=12, S2 majors clockwork/Hawkes descriptive, S3 fading m=4; Kraken taker flow BTC/ETH 14-day window; BACKTEST ONLY; veto/fla (sha b4bfa571ab3b) |
| ~2026-12-06 15:05 | Review packet for Overseer 3 | `backtests/2026-12-06-pulse-taker-flow/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L15; e.g. “S1 veto baseline (12 hypotheses = 6 conditions x BTC/ETH, Holm m = 12), S2 clockwork/Hawkes (descriptive), S3 ” |
| ~2026-12-06 16:13 | Self-test | `backtests/2026-12-06-pulse-taker-flow/selftest-output.txt` | mentions 5 line(s): L18, L20, L30, L38, L46; e.g. “planted S1 holdout t/p: [('BUY_BURST', 0.06865832976286176, 0.4892553723138431, 0.38830584707646176, 0.1699150” |
| ~2026-12-06 16:14 | Study file | `backtests/2026-12-06-pulse-taker-flow/LOCK-NOTE-for-O3.md` | mentions 1 line(s): L40; e.g. “S2 majors clockwork/Hawkes and S3 Legs B and C (MELT) still use the unedited Dec 3 runners (run_majors.py 4547” |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L68; e.g. “/ 2026-12-06 16:34 / Pulse taker-flow v2 (14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY) / 2026-12-06-pulse-taker-fl” |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-pulse-taker-flow/results.md` | mentions 10 line(s): L11, L28, L34, L68, L128, L194 (+4 more); e.g. “- Legs NOT run by this runner: S2 majors clockwork/Hawkes, S3 Leg B, S3 Leg C (MELT; 'MELT REUSED, NOT A CLEAN” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 18 line(s): L98, L104, L108, L113, L121, L476 (+12 more); e.g. “### Gap regularity (clockwork flag)” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 2 line(s): L47, L58; e.g. “/ pulse_veto / experimental / trend entries vetoed on clockwork gaps (CV<0.5) or concentration (veto-only puls” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L151; e.g. “- **Source:** no outside link. These came from the Owner asking Lead Brain for more ways to test pulse (Dec 4, 9:29 PM M” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L1216, L1217, L1218, L1304; e.g. “/ Pulse / Gap regularity (clockwork flag) / not enough data / — / raw/research/2026-12-03-pulse-inter-trade-ga” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L94, L597; e.g. “/ M-0048 / Ragged gaps as 'human' / tested / Measured timing features barely separate organic wallets from bot” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L115; e.g. “/ M-0047 / Gap regularity (clockwork flag) / forward paper / forward paper only: needs live or forward data; n” |

Trail size: 79 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×6; Overseer review / clearance ×16; PREREG / plan ×4; PREREG-LOG row ×3; PREREG-LOG: PREREG ×1; README ×1; Research note ×18; Results ×2; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Self-test ×1; Study file ×21.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
