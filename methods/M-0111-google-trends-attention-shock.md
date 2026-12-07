# M-0111 Google Trends attention shock

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Dec 3 screens / Other** · Status: **descriptive only**

## CFO's note

This idea would trade the weeks when Google search interest in a coin spikes. The idea is that a sudden attention shock might precede a price move. It hasn't been run. Reviewers did not clear it as a trade, and the usual free data route was blocked (the common Python library was archived, and the official API was only in an early stage), with only a modest number of signal weeks in any case. There are no results to report.

| Field | Detail |
|---|---|
| Also known as | backlog item 5; google-trends |
| What it is | Trade the weeks when search interest in a coin spikes. |
| Where the idea came from | Batch 07 broad sweep, ideas backlog row 5 (updated Dec 3, 2026 11:15 PM MST). |
| Suggested by | Researcher batch 07 |
| Pre-registered / locked | not locked |
| Run dates | not run |
| PREREG file(s) | raw/research/ideas-backlog.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not applicable
- **In plain words:** Not run. Backlog row 5: O1 REJECT, O2 SHRINK to descriptive, O3 REJECT. Data route blocked (pytrends archived 2025-04-17; the official API is alpha-only). About 12-15 signal weeks per 5 years. No pre-registration until a route is proven and archived.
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

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0111.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0111.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 6 line(s): L30, L92, L96, L97, L265, L305; e.g. “/ 5 / Google Trends attention shock / measured (old, conflicting) / partly (retrieval route unverified) / week” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 8 line(s): L48, L85, L161, L167, L171, L172 (+2 more); e.g. “/ 5 / Google Trends attention shock / REJECT / SHRINK to descriptive permutation (route must be proven first) ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 8 line(s): L48, L85, L161, L167, L171, L172 (+2 more); e.g. “/ 5 / Google Trends attention shock / REJECT / SHRINK to descriptive permutation (route must be proven first) ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 5 line(s): L18, L67, L74, L79, L119; e.g. “/ 5 / Google Trends shock / REJECT / retrieval route effectively blocked; ~14 events expected; sources conflic” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 3 line(s): L68, L72, L120; e.g. “- Lookahead and revisions: index history is not versioned. The arXiv paper says components are not published a” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 7 line(s): L103, L117, L124, L125, L187, L231 (+1 more); e.g. “- The alternative.me page (saved) says the index mixes volatility 25%, momentum/volume 25%, social media 15% (” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-fng-alternative-me-terms-check.md` | mentions 1 line(s): L18; e.g. “- The index is described as built from volatility, momentum/volume, social media, dominance and Google Trends,” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 6 line(s): L30, L92, L96, L97, L265, L305; e.g. “/ 5 / Google Trends attention shock / measured (old, conflicting) / partly (retrieval route unverified) / week” |
| ~2026-12-04 23:15 | Research note | `raw/research/batch-07-sweep-data/altme-fng.md` | mentions 1 line(s): L88; e.g. “We pull Google Trends data for various Bitcoin related search queries and crunch those numbers, especially the” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 1 line(s): L10; e.g. “/ 5 / Google Trends attention shock / REJECT / SHRINK to descriptive (route first) / REJECT / Data route block” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-verdict-wording-corrections.md` | mentions 1 line(s): L53; e.g. “- **Research or engineering "do not use" (not a venue/token prefer-or-avoid list):** stale blog/landing-page c” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L660; e.g. “/ M-0111 / Google Trends attention shock / descriptive only / descriptive-only entry: no locked rule set or co” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L178; e.g. “/ M-0111 / Google Trends attention shock / descriptive only / descriptive-only entry: no locked rule set or co” |

Trail size: 13 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Idea / reference note ×2; Overseer review / clearance ×4; Research note ×3; Results ×1; Study file ×3.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
