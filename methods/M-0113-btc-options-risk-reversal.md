# M-0113 BTC options risk-reversal

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **descriptive only**

## CFO's note

This would read the gap between call and put implied volatility on Bitcoin options as context — a risk-reversal — rather than as a trade trigger. The idea is that options prices might show whether traders are paying up for upside or downside protection. It hasn't been run as a book; reviewers kept it as a context or forward log only. A cited paper figure was a weak statistical relationship with no costs modelled, and that is not our test. There is no trading result here.

| Field | Detail |
|---|---|
| Also known as | backlog item 8; risk-reversal; Deribit snapshots |
| What it is | Use the call-versus-put implied-volatility gap on BTC options as a context reading. |
| Where the idea came from | Batch 07 broad sweep, ideas backlog row 8. |
| Suggested by | Researcher batch 07 |
| Pre-registered / locked | not locked |
| Run dates | not run |
| PREREG file(s) | raw/research/ideas-backlog.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not applicable
- **In plain words:** Not run. Backlog row 8: O1 SHRINK (read-only collection), O2 SHRINK (forward logging only), O3 SHRINK (context only, never an entry). Paper figures: univariate t = 1.91, R-squared 0.66%, out-of-sample R-squared 0.093%, no costs modelled.
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/ideas-backlog.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/ideas-backlog.md (research note; first 40 lines)</summary>

# Ideas backlog (candidate methods; none validated)
Updated 2026-12-03 11:15 PM MST from the frozen batch 07 revision (`2026-12-03-batch-07-broad-sweep.md`, sha256 `8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90`). Status of every row: untested as a pre-registered backtest. Overseer counts are reconnaissance, not results. Pre-registration (sha256 in `backtests/PREREG-LOG.md`) is the Backtester's step before any code. Costs: pass/fail = max(measured all-in, 0.70% RT) CEX / max(measured, 2% per side) DEX, plus 2x stress. Gate: 100+ independent trades, t>3, holdout, multiple-testing correction — items 1, 2, 4 and 5 cannot meet it.

| # | Candidate | O1 | O2 | O3 | One-line status |
|---|---|---|---|---|---|
| 1 | Stablecoin supply growth regime | SHRINK (filter/veto) | SHRINK | SHRINK (one frozen BTC-only exploratory filter; other variants blocked) | Claim/indirect. BRL: issuance follows downturns. Benchmark matched random / always-long, not zero. ~95–114 raw trades, ~42–48 independent episodes. Ready as an exploratory filter only, with a stop and DefiLlama archives. |
| 2 | Coinbase premium | SHRINK Rule A; REJECT Variant B | SHRINK Rule A; REJECT Variant B | REJECT as entry (context only) | 51.9% is 2024; 2020–2026 is 60.7%. Vendor: daily sign has no edge. Variant B dropped (vendor's weakest cell, n=20, 30d median −6.3%). Rule A has not fired in 2026 (39–42 entries). Global Binance signal is non-compliant. |
| 3 | Long-only cross-sectional momentum | REJECT for trading | SHRINK (expected to fail the floor) | REJECT | Different object from the paper's long-short perp spread. Universe = Binance.US-liquid names (O1: 54 USD pairs, 40 under $100k/day). Cost = floor × turnover. arXiv 2606.00060 dropped. |
| 4 | Fear & Greed extreme-fear entries | SHRINK (descriptive only) | REJECT as entry | REJECT as entry (context only) | Not a trade rule. 33 fresh entries (28 non-overlap at 30d). Code Meets Capital is SPY/CNN, not crypto. SSRN 4407405 abstract is negative. Cite arXiv 2602.07018 v4, not v2. |
| 5 | Google Trends attention shock | REJECT | SHRINK to descriptive (route first) | REJECT | Data route blocked (pytrends archived 2025-04-17; official API alpha-only). ~12–15 signal weeks per 5 years (order of magnitude). No pre-registration until a route is proven and archived. |
| 6 | 15-min reversal after taker flow | REJECT | REJECT | REJECT (negative control only) | Gross 1.3 bp vs 70 bp floor (~54×). Survivor-set universe. No global Binance; Coinbase 15m has no taker-buy column. |
| 7 | US-exchange listing announcements | REJECT as an entry | REJECT | REJECT as a trade (observation log OK) | Shockwaves is a global-events paper, not listings. Ante uses daily CMC cross-listings (≥31 days history), not 1-minute entry. Rug/pump fields for a log only. |
| 8 | BTC options risk-reversal | SHRINK (read-only collection) | SHRINK (forward logging only) | SHRINK (context only; never an entry) | RR = IVcall − IVput (eq. 2). Univariate t=1.91, R² 0.66%; July-2024 t=0.84; OOS R² 0.093%; no costs modelled. ~15 months to warm-up + 100 days. |
| 9 | Strategy (MSTR) announcements | Event study first | SHRINK | SHRINK | Event study only. Use EDGAR acceptance time. The 2026-12-04 date is UTC, not an anomaly. |
| 10 | ETH/BTC rotation | Cannot reach the gate | REJECT | REJECT | Claim/hype. O2: 48 switches, 24 into ETH. Stop required; no tradable rule here. |
| 11 | Liquidation-style rebound | No stop = not allowed | REJECT as an entry | REJECT | Falling-knife. No stop = not allowed. Compliant venues only (no global Binance). |
| 12 | Hash ribbons | Regime tag at most | REJECT | REJECT as a rule | Single-digit n; 90-day hold had no stop; cited page failed in 2025–26. |
| 13 | Solana DEX volume regime | Marketing sources | REJECT | REJECT | Contemporaneous; no stop on the draft 7-day hold; not a trade rule. |
| 14 | STH cost-basis (Glassnode) | Blocked | NOT TESTABLE | REJECT until data | Login / HTTP 401. |
| 15 | Crowd-euphoria veto | Blocked | NOT TESTABLE | REJECT until data | No free history; Reddit unscrapeable. Veto-only if data appear. |
| 16 | Hyperliquid whale positioning | Forward collection only | REJECT | REJECT | Claim-only; perp not US-tradable; draft 7-day long had no stop. |
| 17 | Order-book depth veto | Safe (veto only) | ACCEPT (veto only) | ACCEPT (veto only) | Only ACCEPT. Forward-log Binance.US book first (clip ≤$10k); freeze the threshold before collecting. |
| 18 | Polymarket odds lead-lag | No evidence | REJECT | REJECT | Placeholders; likely coincident. |
| 19 | F&G spread multiplier | Safe (tighten only) | SHRINK | SHRINK | v4: HAC 11.81 bp, p=.101; v2 effect sizes withdrawn. Multiplier ≥1 only. |

O3 overall: SHRINK for the batch. No top-8 item is ACCEPTED. Nothing authorises money.

Backtester priority (from O3, consistent with O1 B1–B7 and O2): (1) item 17 + item 19 forward logging; (2) item 1 one frozen BTC-only exploratory filter, forward window (historical 70/30 is contaminated); (3) item 9 event study, no entries; (4) item 8 Deribit public snapshots as context, under logger approval; (5) optional descriptive item 2 on a compliant venue pair. Do not test 3, 4, 5, 6 (except a negative control), 7 (except a log), 10–16, 18 as entries.



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0113.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0113.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 3 line(s): L33, L122, L124; e.g. “/ 8 / BTC options risk-reversal / measured (attenuating) / no (forward collection) / months of collection /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 4 line(s): L51, L88, L203, L205; e.g. “/ 8 / BTC options risk-reversal / SHRINK (read-only collection only) / SHRINK (forward logging only) / SHRINK ” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 4 line(s): L51, L88, L203, L205; e.g. “/ 8 / BTC options risk-reversal / SHRINK (read-only collection only) / SHRINK (forward logging only) / SHRINK ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 2 line(s): L21, L96; e.g. “/ 8 / BTC options risk-reversal / SHRINK (forward read-only data collection only; no backtest yet) / numbers v” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L94; e.g. “### 8. BTC options risk-reversal: SHRINK to forward logging only” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L159; e.g. “## 8. BTC options risk-reversal: SHRINK (context only; never an entry rule)” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/batch-07-sweep-data/smu-rr-dissertation.md` | mentions 5 line(s): L15, L21, L29, L75, L81; e.g. “Citation Citation NEO, Meng Hwee. Bitcoin options risk-reversal predictability. (2026). 1-71. AAvvailable at: ” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 3 line(s): L33, L122, L124; e.g. “/ 8 / BTC options risk-reversal / measured (attenuating) / no (forward collection) / months of collection /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/SHA256SUMS.txt` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/b07lib.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_edgar.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_kraken_trades.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_other.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_prices.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.dryrun.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.pid` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md` |  |
| ~2026-12-04 23:15 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py.pre-amendment-4` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md` | mentions 1 line(s): L12; e.g. “## F4. Item 8 options risk-reversal: context logging only; no Deribit; no test registered.” |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-07-sweep-data/smu-rr-dissertation-full.md` | mentions 12 line(s): L15, L21, L29, L75, L81, L187 (+6 more); e.g. “Citation Citation NEO, Meng Hwee. Bitcoin options risk-reversal predictability. (2026). 1-71. AAvvailable at: ” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 1 line(s): L13; e.g. “/ 8 / BTC options risk-reversal / SHRINK (read-only collection) / SHRINK (forward logging only) / SHRINK (cont” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/oi-wiki.txt` | mentions 1 line(s): L185; e.g. “Risk reversal” |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` |  |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L662; e.g. “/ M-0113 / BTC options risk-reversal / descriptive only / descriptive-only entry: no locked rule set or code t” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L180; e.g. “/ M-0113 / BTC options risk-reversal / descriptive only / descriptive-only entry: no locked rule set or code t” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 60 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×5; Holdout lock ×1; Idea / reference note ×1; Overseer review / clearance ×4; PREREG / plan ×2; PREREG-LOG row ×3; PREREG-LOG: amendment ×4; README ×1; Research note ×4; Results ×2; Study file ×32; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
