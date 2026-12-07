# M-0106 Paper fleet (12 hourly books)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Forward paper / paper fleet** · Status: **forward paper**

## CFO's note

This is a live paper-trading layer: twelve books scored hourly under the same fee rules, meant to confirm methods that already have a test plan. The idea is to see how those rules behave in real time with fake money. At the December 4 snapshot no book had reached 100 closed trades and 30 days, so all were still too small to judge. A few regular-exchange books were slightly ahead or behind after a handful of trades (for example trend-momentum about +2.9% after eight closes, hour-of-day about −2.4% after three), and several decentralized-exchange books were blocked. These are the same families as earlier catalog IDs, not a new edge.

| Field | Detail |
|---|---|
| Also known as | paper-fleet; fleet_loop :12 |
| What it is | Twelve pre-registered paper books scored hourly at :12 under the Kraken/DEX cost rule. Verdicts stay pending until 100 closed trades and 30 days. The 12 books are: Trend momentum (CEX and DEX), Hour-of-day directional entry (CEX), Smart-money copying (DEX), Gap regularity / clockwork (CEX and DEX), Lengthening gaps = fading (CEX and DEX), Round-number levels (CEX), Launch-bundle screen (DEX), Rug-dev graveyard (DEX), FOMC/CPI/NFP timing (CEX). |
| Where the idea came from | Live paper confirmation layer for methods that already have a prereg. |
| Suggested by | Team seed plan / paper fleet |
| Pre-registered / locked | per-method preregs in backtests/paper-fleet/preregistration/; cost-rule and logging amendments hashed in PREREG-LOG |
| Run dates | Hourly since the fleet launch; last snapshot quoted here is Dec 4, 2026, 11:12 PM MST in dashboard/what-works.md |
| PREREG file(s) | backtests/paper-fleet/preregistration/; backtests/paper-fleet/README.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** all books underpowered vs the 100-trade / 30-day bar
- **In plain words:** No book has reached 100 closed trades and 30 days in the files reviewed. Snapshot at 11:12 PM MST Dec 4: CEX trend momentum open 4, closed 8, +2.87%, equity $1,028.65; hour-of-day closed 3, −2.42%, $975.77; round numbers open 2, closed 3, −3.59%, $964.14; pulse_fade CEX open 4, closed 8, +2.87%, $1,028.67; clockwork CEX open 4, closed 7, +2.28%, $1,022.80; macro weekend open 4, closed 7, +2.26%, $1,022.54. Several DEX books were blocked at $1,000 or after a single closed trade. Individual closed-trade examples (including a handful of short P&L figures) are listed in what-works.md. These are the same method families as earlier catalog IDs, not a new edge.
- **On disk now (backtests/paper-fleet):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** dashboard/what-works.md (Paper fleet section); backtests/paper-fleet/results/; paper-fleet.md
- **Charts:** backtests/paper-fleet/equity/ (see README)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0106.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0106.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md` | mentions 2 line(s): L2, L4; e.g. “- Written 2026-12-04T06:24:25Z UTC (2026-12-03 23:24 MST); chmod 444; sha256 logged in backtests/PREREG-LOG.md” |
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` | mentions 3 line(s): L1, L2, L13; e.g. “# DEX cost amendment: measured cost components for the paper fleet's Solana memecoin methods (Lead Brain follow-up” |
| 2026-12-03 | Study file | `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` | mentions 3 line(s): L2, L6, L17; e.g. “- Written 2026-12-04T06:54:00Z UTC (2026-12-03 23:54 MST); chmod 444; sha256 logged in backtests/PREREG-LOG.md” |
| 2026-12-03 | Amendment / addendum | `backtests/paper-fleet/notes/2026-12-03-2353-DEX-AMENDMENT-FILENAME-2340.md` | mentions 1 line(s): L5; e.g. “- Cause: a labelling error by the paper-fleet Backtester. The slug "2340" was chosen as a rough late-evening t” |
| 2026-12-03 | Study file | `backtests/paper-fleet/notes/2026-12-03-2353-FOMC-DEC9-CALENDAR-VERIFICATION.md` | mentions 1 line(s): L4; e.g. “- `backtests/paper-fleet/macro_calendar.csv` row "FOMC statement Dec 2026", 2026-12-09T19:00:00Z / 2026-12-09 ” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/binanceus-depth-veto-prereg-amendment-20261203-2348-DESCRIPTIVE-ONLY.md` | mentions 1 line(s): L22; e.g. “- Every (f) result is labelled **"D10 variant, Binance.US reference venue"**. It cannot pass or fail any Krake” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` | mentions 2 line(s): L42, L62; e.g. “> Kraken-primary amendment line 14 reads from now: "No global Binance data is used anywhere. Binance.US data i” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/macro-no-entry-windows-prereg-amendment-20261203-2348-WINDOWS-K2-INSUFFICIENT.md` | mentions 1 line(s): L34; e.g. “`backtests/paper-fleet/macro_calendar.csv` marks the FOMC 14:00 ET row "usual, not re-verified" while macro Am” |
| 2026-12-03 | Idea / reference note | `references/snapshots/2026-12-03-2351MST-federalreserve-fomccalendars.meta.txt` | mentions 2 line(s): L7, L8; e.g. “user_agent: paper-fleet/1.0 (research, read-only)” |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L47` | paper-fleet trend_momentum/v1 (sha 7051f946fd2e) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L48` | paper-fleet pulse_veto/v1 (sha fe7cdab69013) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L49` | paper-fleet pulse_fade/v1 (sha 3608913ff624) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L50` | paper-fleet timing_macro_weekend/v1 (sha b3a64e3d02f1) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L51` | paper-fleet timing_hour21/v1 (sha b7b0423ce41c) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L52` | paper-fleet round_number_osler/v1 (sha f5d1ded1156e) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L53` | paper-fleet trend_momentum_dex/v1 (sha cdde081996ed) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L54` | paper-fleet pulse_veto_dex/v1 (sha ebd4229aac78) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L55` | paper-fleet pulse_fade_dex/v1 (sha b899336b5691) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L56` | paper-fleet lineage_graveyard/v1 (sha 88f75c7c6e8e) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L57` | paper-fleet smart_money_shadow/v1 (sha 17c63266f6d4) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L58` | paper-fleet launch_bundle_screen/v1 (sha 900f7f251ebe) |
| 2026-12-03 23:24 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L92` | paper-fleet COST AMENDMENT — Kraken Pro primary venue (CEX pass/fail = max(2x0.80% taker + measured Kraken spread/slippage, 0.70%); 2x hurdle) (sha 1660d5a2a9a9) |
| 2026-12-03 23:33 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L93` | paper-fleet DEX COST AMENDMENT — measured components (swap fee, impact, base fee, priority fee, Jito tip, MEV heuristic); DEX pass/fail = max(all-in, 2%/side) + 2x (sha d8f115a3bbe9) |
| 2026-12-03 23:54 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L122` | paper-fleet COST/DATA AMENDMENT — Jupiter api.jup.ag, drop DexScreener, drop GeckoTerminal, MEV BLOCKED, 2% floor binds (sha a23fe94aed42) |
| 2026-12-03 23:54 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L123` | paper-fleet NOTE — DEX amendment filename 2340 vs 23:33 write time (sha ab064c6fd7bf) |
| 2026-12-03 23:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L124` | paper-fleet NOTE — FOMC 2026-12-09 calendar verification (federalreserve.gov) (sha a52056cf75a3) |
| 2026-12-03 23:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L125` | paper-fleet NOTE — labels for historical GeckoTerminal/DexScreener data and DexScreener entry marks (files not edited) (sha 750cf77bc7f2) |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md` | mentions 3 line(s): L1, L4, L10; e.g. “# Amendment 2026-12-04-0809: 2026-12-09 is a no-entry day (America/Denver) for all paper-fleet methods until t” |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | mentions 3 line(s): L17, L44, L53; e.g. “S1. paper-fleet `trend_momentum` v1, CEX segment (rules sha256 00454176cbb1…3749, preregistration/trend_moment” |
| 2026-12-04 | Study file | `backtests/paper-fleet/controls.pre-schema-20261204T064233Z.csv` |  |
| 2026-12-04 | Study file | `backtests/paper-fleet/controls.pre-schema-20261204T181613Z.csv` |  |
| 2026-12-04 | Study file | `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-EQUITY-AND-PER-COIN-LOGGING.md` | mentions 6 line(s): L1, L6, L22, L27, L31, L43; e.g. “# Paper-fleet amendment — equity logging and per-coin reporting (logging / reporting only)” |
| 2026-12-04 | Study file | `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-MEMORY-GATE.md` | mentions 1 line(s): L51; e.g. “- Shadow fills go to `backtests/paper-fleet/shadow/trades.csv` (and `shadow/controls.csv` if a control shadow ” |
| 2026-12-04 | Study file | `backtests/paper-fleet/preregistration/amendments/2026-12-04-1252-GAP-RULE.md` | mentions 2 line(s): L7, L60; e.g. “- Spec-hash effect: none for live paper-fleet books at filing. This file is not added to `config.AMENDMENTS` /” |
| 2026-12-04 | Study file | `backtests/paper-fleet/trades.pre-schema-20261204T064233Z.csv` |  |
| 2026-12-04 | Study file | `backtests/paper-fleet/trades.pre-schema-20261204T181613Z.csv` |  |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md` | mentions 1 line(s): L89; e.g. “**S7. Data allowlist.** Coinbase Exchange, Kraken and Binance.US public endpoints (Binance.US is not global Bi” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 3 line(s): L24, L29, L52; e.g. “Already registered and therefore referenced, not re-specified: the macro plan and its Amendments 1-4 (macro sp” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-fng-spread-context-prereg.md` | mentions 1 line(s): L77; e.g. “**S7. Data allowlist.** Coinbase Exchange, Kraken and Binance.US public endpoints (Binance.US is not global Bi” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md` | mentions 2 line(s): L21, L84; e.g. “/ fleet forward arm / `backtests/paper-fleet/preregistration/launch_bundle_screen.md` / file `900f7f251ebea98e” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md` | mentions 4 line(s): L22, L23, L24, L86; e.g. “/ fleet veto (trend entries vetoed [event - 2 h, event + 4 h] and on UTC weekends) / `backtests/paper-fleet/pr” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-pump-group-avoid-list-prereg.md` | mentions 2 line(s): L19, L83; e.g. “/ base strategy (long entries) / `backtests/paper-fleet/preregistration/trend_momentum.md` (trend_momentum/v1,” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-rug-dev-veto-prereg.md` | mentions 5 line(s): L20, L21, L38, L48, L93; e.g. “/ forward paper veto on trend entries / `backtests/paper-fleet/preregistration/lineage_graveyard.md` (v1, regi” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md` | mentions 1 line(s): L87; e.g. “**S7. Data allowlist.** Coinbase Exchange, Kraken and Binance.US public endpoints (Binance.US is not global Bi” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-token-unlock-filter-prereg.md` | mentions 2 line(s): L17, L79; e.g. “- Base strategy: `backtests/paper-fleet/preregistration/trend_momentum.md` (v1, CEX; file sha256 `7051f946fd2e” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/binanceus-narrowing-background-sources-amendment-20261204-0810.md` | mentions 1 line(s): L28; e.g. “> No global Binance data is used anywhere (no api.binance.com, no data.binance.vision or its S3 mirror, no Bin” |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-1-2026-12-04-PVETO-SIGNAL-LEVEL-BASE.md` | mentions 1 line(s): L8; e.g. “1. Base series = the S1 SIGNAL-LEVEL series. S1 rules exactly as registered (paper-fleet trend_momentum v1, ru” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 3 line(s): L124, L159, L160; e.g. “/ paper fleet / live since 2026-12-03 / tail end /” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-lead-brain-written-approvals.md` | mentions 1 line(s): L5; e.g. “"Kraken sounds like a good idea" then "Yeah, sure, go ahead" to Kraken Pro fees as the paper fleet's main venu” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 2 line(s): L32, L44; e.g. “PREREG-LOG.md mtime is 2026-12-03 23:36:45 MST, after every prereg file. No results folder or script output ex” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 2 line(s): L97, L141; e.g. “paper-fleet/preregistration/amendments/2026-12-04-1252-GAP-RULE.md, PREREG-LOG 12:52, sha e350aa7f..., mode 44” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 1 line(s): L37; e.g. “- Who touches Binance.US data today: the quote logger writes Binance.US quotes, trades and depth10 (stored); d” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 4 line(s): L17, L26, L58, L63; e.g. “/ 4 / Paper-fleet cost/data amendment 2353 (Jupiter host, DexScreener and GeckoTerminal dropped, MEV BLOCKED) ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 4 line(s): L38, L52, L134, L168; e.g. “/ paper fleet / live since 2026-12-03 / tail end /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 1 line(s): L66; e.g. “**R-5. 12-03 spread proxy; 8 coins on the 1.60% fee-only lower bound: ACCEPT with disclosure.** Verified: the ” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-dex-cost-source-terms-check.md` | mentions 1 line(s): L38; e.g. “1. The DEX cost amendment text names the dead Jupiter host `lite-api.jup.ag`. The spec amendments written toda” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jito-terms-check.md` | mentions 1 line(s): L10; e.g. “Lives in `backtests/paper-fleet/fleet/dexcost.py` (`JITO_TIP_FLOOR` at line 9; `jito_tip_floor()` at lines 36–” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 12 line(s): L22, L23, L24, L25, L33, L34 (+6 more); e.g. “/ `backtests/paper-fleet/preregistration/pulse_fade_dex.md` (444) / fill clause ~line 21; cost model ~lines 93” |
| 2026-12-04 08:09 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L129` | paper-fleet AMENDMENT — CEX rules-hash restore (fills text only; no rule-logic change) and late-processed exit label for the 00:16–07:48 MST management outage (sha e18f2ad25daa) |
| 2026-12-04 08:09 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L130` | paper-fleet AMENDMENT — 2026-12-09 no-entry day (America/Denver) for all paper methods until FOMC time is verified; exits still managed (sha 8896b5595ded) |
| 2026-12-04 08:12 | PREREG-LOG row | `backtests/PREREG-LOG.md#L131` | TERMS CHECK: Jito tip-floor Site Terms now read (www.jito.wtf/terms-of-use/); PASS WITH CONDITIONS, not a must-pause (sha efd3ee708a1a) |
| 2026-12-04 11:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L137` | paper-fleet AMENDMENT — equity_after logging, append-only equity snapshots, and per-coin reporting (logging/reporting only; no rule change) (sha a98be3c37eb1) |
| 2026-12-04 11:10 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L138` | paper-fleet PRE-REG — memory gate (similarity, thresholds, shadow books, Sunday honesty check); awaiting Overseer 3 approval; not applied to live books (sha 0db4a6dc5298) |
| 2026-12-04 12:52 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L150` | paper-fleet AMENDMENT — GAP-RULE (R1 paused/gap intervals excluded from scoring; R2 stale-scan definition and sidecar notes) (sha e350aa7f1d88) |
| ~2026-12-04 23:14 | README | `backtests/README.md` | mentions 2 line(s): L12, L43; e.g. “- `paper-fleet/`, `preregs/`, `_shared/`, `_archive/`” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/DATA-SOURCES.md` | mentions 1 line(s): L5; e.g. “- Costs: paper-fleet/data/kraken_touch_spread_2026-12-03.csv (Kraken public Depth snapshots, 2026-12-03 MST) a” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/five-year/DATA-SOURCES.md` | mentions 1 line(s): L4; e.g. “- Costs: paper-fleet/data/kraken_touch_spread_2026-12-03.csv (single 2026 snapshot as proxy for all five years” |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/paper-fleet/archive/` | 37 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/pulse_fade.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/pulse_veto.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/round_number_osler.md` | spec file; mentions 1 line(s): L27; e.g. “"difference_from_spec_A": "paper fleet extension: trades both bounce and break, paper shorts allowed, SOL incl” |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/timing_macro_weekend.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/trend_momentum.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/trend_momentum_dex.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/variants/VARIANT-P-pulse.md` | mentions 2 line(s): L27, L28; e.g. “## P-veto (primary; skip-only on paper-fleet S1 entries)” |
| ~2026-12-04 23:14 | README | `strategies/README.md` | mentions 1 line(s): L11; e.g. “- **paper** — running in paper (see `backtests/paper-fleet/`) after a passing backtest” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md` | mentions 1 line(s): L6; e.g. “- Veto: block new longs from any batch-07/paper-fleet method while D_t < 0.5. Test: mean forward 1h and 24h Kr” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-four-mood/DATA-SOURCES.md` | mentions 1 line(s): L4; e.g. “- Costs: Kraken Pro Tier 1 0.40% maker / 0.80% taker (COST-RULE-2026-12-03-2326, sha 1660d5a2...650c); measure” |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/results.md` | mentions 1 line(s): L14; e.g. “## S1_trend_momentum: trend_momentum v1 (paper-fleet CEX, rules sha 00454176…3749)” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/fleet_loop.pid` |  |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/fleet_loop.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/macro_calendar.csv` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/paper-fleet/preregistration/` | 15 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/launch_bundle_screen.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/lineage_graveyard.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/pulse_fade_dex.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/pulse_veto_dex.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/smart_money_shadow.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/timing_hour21.md` | spec file |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/requirements.txt` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/paper-fleet/rescore/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/run_fleet.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 2 line(s): L9, L16; e.g. “/ B3 / MELT Solana early wallets / smart-money filter / FORWARD-ONLY via the paper fleet's smart_money_shadow ” |
| ~2026-12-04 23:15 | Paper-fleet file | `paper-fleet.md` | listed in the catalog (results_path); spec file; mentions 5 line(s): L1, L5, L6, L7, L8; e.g. “# Paper fleet and money graphs” |
| ~2026-12-04 23:15 | Study file | `raw/seed-plan.md` | mentions 5 line(s): L24, L93, L121, L131, L142; e.g. “/ Crypto Backtester / Lead Brain / Turns specs into measured tests and the paper fleet. Woken at check-ins. Result” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-four-mood/PREREG.md` | mentions 1 line(s): L82; e.g. “Measured Kraken RT = buy + sell mid-to-VWAP cost at 300 USD from the 2026-12-03 ~23:25 MST depth snapshot (pap” |
| ~2026-12-04 23:16 | Study file | `backtests/_shared/spread_log.notes.md` | mentions 1 line(s): L18; e.g. “# GAP_DISCLOSURE 2026-12-04 08:11:26 MST: last data row 2026-12-04 07:16:02 UTC (00:16:02 MST), next data row ” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/paper-fleet/equity/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/paper-fleet/shadow/` | 2 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-jupiter-wording-correction.md` | mentions 1 line(s): L20; e.g. “- Short pointer comments in `references/fees.md`, `references/2026-12-03-venue-alternatives.md`, `references/2” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 1 line(s): L25; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 1 line(s): L25; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 1 line(s): L26; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 1 line(s): L25; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 13:27 | PREREG / plan | `backtests/2026-12-05-weekly-dow/PREREG.md` | mentions 1 line(s): L22; e.g. “- Prices: Coinbase Exchange public USD candles, the M-0008 ten-year data set (lookback-2026/ten-year/data), CO” |
| ~2026-12-05 14:08 | Study folder (grouped) | `backtests/paper-fleet/logs/` | 5 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Study file | `backtests/STATUS-CB5-2026-12-06.md` | mentions 1 line(s): L7; e.g. “/ EMA 20/50 crossover (article's example) and Donchian breakout / NOT DONE as specified, NOT superseded: PRERE” |
| 2026-12-06 | Study file | `backtests/paper-fleet/notes/2026-12-06-1835-DEXSCREENER-API-ALLOWLIST.md` | mentions 1 line(s): L1; e.g. “# Paper-fleet host allowlist: api.dexscreener.com” |
| 2026-12-06 | Study folder (grouped) | `backtests/paper-fleet/venv.pre-test-20261206/` | 2405 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-dexscreener-terms-check.md` | mentions 6 line(s): L3, L5, L13, L79, L127, L130; e.g. “Written: 2026-12-06 17:45 MST (box clock America/Denver). Author: Crypto Backtester. Overdue check: due 17:00 ” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | mentions 1 line(s): L265; e.g. “Definitions the variants are measured against (from `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md`” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 4 line(s): L71, L389, L398, L410; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | mentions 1 line(s): L151; e.g. “**Current tested definition (catalog and team test 1):** long from the open of hour h to the open of h+1 for e” |
| ~2026-12-06 06:20 | Study folder (grouped) | `backtests/paper-fleet/data/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:02 | Study folder (grouped) | `backtests/paper-fleet/venv/` | 2405 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:21 | PREREG / plan | `backtests/2026-12-06-cb5-trend-harness/prereg/PREREG-HX-COMMON.md` | mentions 1 line(s): L27; e.g. “- Pass/fail round trip per coin = max(2 x 0.80% Kraken Pro taker + measured Kraken touch/slippage round trip, ” |
| ~2026-12-06 16:19 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-COMMON.md` | mentions 2 line(s): L10, L30; e.g. “- Binding rules reused: 70/30 (round-2 split file sha256 b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad” |
| ~2026-12-06 16:22 | Study file | `backtests/2026-12-06-cb5-trend-harness/prereg/NOTE-HX-COMMON-2-btc-cost-example.md` | mentions 1 line(s): L5; e.g. “Found while writing CB-23: PREREG-HX-COMMON section 4 states the rule "measured term = max over the 2026-12-03” |
| 2026-12-06 16:38 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L175` | 2026-12-06 16:38 MST: Second Backtester (open decision) |
| ~2026-12-06 17:26 | PREREG / plan | `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-CB23-WIDENING.md` | mentions 1 line(s): L46; e.g. “- Pass/fail (Kraken-primary, COST-RULE sha256 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 2 line(s): L34, L37; e.g. “- 2026-12-04 23:58 MST: Jupiter terms check + catalog addendum (Lead Brain follow-up 23:53 MST): references/2026-1” |
| ~2026-12-06 17:45 | Idea / reference note | `references/snapshots/2026-12-06-dexscreener-terms-check/RATE-LIMITS-EXTRACT.txt` | mentions 1 line(s): L24; e.g. “The endpoint previously used by the paper fleet is GET /tokens/v1/{chainId}/{tokenAddresses}:” |
| ~2026-12-06 17:52 | Study file | `backtests/2026-12-06-cb23-ta-fib/DATA-SOURCE.md` | mentions 1 line(s): L3; e.g. “Coinbase Exchange public candles (UTC), BTC-USD and ETH-USD, 1d and 1h, from `backtests/round2-2026-12/data-sn” |
| ~2026-12-06 18:12 | Study file | `backtests/paper-fleet/controls.csv` |  |
| ~2026-12-06 18:12 | Study file | `backtests/paper-fleet/dex_cost_model.json` |  |
| ~2026-12-06 18:12 | Study folder (grouped) | `backtests/paper-fleet/results/` | 13 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:12 | Study file | `backtests/paper-fleet/runs.csv` |  |
| ~2026-12-06 18:12 | Study folder (grouped) | `backtests/paper-fleet/state/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:12 | Study file | `backtests/paper-fleet/trades.csv` |  |
| ~2026-12-06 18:23 | Study file | `HOME.md` | mentions 2 line(s): L68, L101; e.g. “- `backtests/` — runs, `LEDGER.md`, `PREREG-LOG.md`, `TRIAGE.md`, binding `COST-RULE-*.md`, and `paper-fleet/`” |
| ~2026-12-06 18:23 | Study file | `methods.md` | mentions 1 line(s): L17; e.g. “- paper results: `backtests/paper-fleet/results/` (see [[paper-fleet]])” |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 1 line(s): L29; e.g. “- 2026-12-06 18:30 MST, Lead Technician (SA-12; filed for the Crypto Backtester): references/2026-12-06-dexscr” |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 14 line(s): L11, L13, L15, L16, L17, L18 (+8 more); e.g. “- The same dated correction was also appended (not retro-edited) to: `backtests/_shared/spread_log.csv`, `back” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L85; e.g. “- **Pre-launch memory (2026-12-06 18:31 MST, Lead Technician):** the box has no swap. Backtest jobs have been ” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 10 line(s): L7, L9, L26, L28, L29, L30 (+4 more); e.g. “- `dashboard/data.json` — compiled scoreboard: methods, overseer verdicts, backtests, paper fleet, batch 07, c” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 6 line(s): L322, L462, L466, L467, L471, L574; e.g. “- Source: backtests/paper-fleet/results/trend_momentum.json” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | listed in the catalog (prereg_path); mentions 2 line(s): L3, L17; e.g. “# Paper fleet (PAPER ONLY)” |
| ~2026-12-06 18:38 | Study folder (grouped) | `backtests/paper-fleet/fleet/` | 56 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:38 | Study folder (grouped) | `backtests/paper-fleet/notes/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 4 line(s): L686, L689, L700, L706; e.g. “Appended because this file is add-only. Terms check only: no DexScreener market-data API call, no paper-fleet ” |
| ~2026-12-06 18:42 | Study file | `EXPORT-README.md` | mentions 2 line(s): L39, L52; e.g. “- `paper-fleet.md` — pointer to the paper-trading fleet” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L1202, L1241, L1272; e.g. “Note: the ledger still lists **Trend momentum** as "not enough data" from a Dec 3 paper-fleet sample of 7 trad” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 5 line(s): L82, L103, L104, L130, L655; e.g. “/ M-0039 / Round-number levels / tested / The pre-registered holdout did not pass. 934 trades; win rate 3.0%; ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L173; e.g. “/ M-0106 / Paper fleet (12 hourly books) / forward paper / forward paper only: needs live or forward data; no ” |

Trail size: 144 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×8; Dashboard row ×2; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Idea / reference note ×10; Overseer review / clearance ×7; PREREG / plan ×21; PREREG-LOG row ×15; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Paper-fleet file ×1; README ×3; Research note ×1; Results ×2; SOURCES.md line ×1; Study file ×48; Study folder (grouped) ×13.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
