# M-0056 Pulse veto baseline (Dec 3 folder)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This was an early December 3 baseline for using a pulse flag to veto Kraken trades. The idea is the same as later skip-filters: stand aside when a volume burst appears. The folder has a plan and some logs but no results file. The finished related test is M-0042, which did not help as a filter. This earlier folder itself was not measured.

| Field | Detail |
|---|---|
| Also known as | pulse-veto-baseline |
| What it is | Dec 3 baseline for a pulse veto on Kraken trades. |
| Where the idea came from | Pulse veto design. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | test_plan in the folder |
| Run dates | no results.md in the folder |
| PREREG file(s) | backtests/2026-12-03-pulse-veto-baseline/test_plan.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not measured in this folder
- **In plain words:** The folder has a plan, runner and some fetch logs, but no results.md. Later Round 2 P-veto (M-0042) is the finished related test.
- **On disk now (backtests/2026-12-03-pulse-veto-baseline):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md)
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0056.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0056.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-10-31 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBTUSD_2026-10-31.log` |  |
| 2026-11-09 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBTUSD_2026-11-09.log` |  |
| 2026-11-18 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBTUSD_2026-11-18.log` |  |
| 2026-11-27 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBTUSD_2026-11-27.log` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan-amendment-20261203-2215.md` | mentions 1 line(s): L3; e.g. “1. Window, costs, venue, validation gates, data fix: identical to the veto amendment (`../2026-12-03-pulse-vet” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-pulse-veto-baseline/test_plan-amendment-20261203-2215.md` | mentions 1 line(s): L1; e.g. “# Amendment to test_plan.md (pulse veto baseline) — written 2026-12-03 ~22:15 America/Denver, BEFORE the pulse” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-batch-05-x-references.md` | mentions 1 line(s): L56; e.g. “Others (specs on their pages): Guard-12 **veto only**, offline, on MELT data (mikoggez) — not a buy signal, an” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-8no0x8-pulse-desk.md` | mentions 1 line(s): L39; e.g. “Idea only as a **veto feature** (never an entry), already on the Backtester's pre-registered plan: `backtests/” |
| 2026-12-03 22:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L5` | pulse veto baseline (sha 18b60091769f) |
| 2026-12-03 22:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L16` | 2026-12-03-pulse-veto-baseline amendment (sha a77fce03db6a) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_ETHUSD.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_kraken_trades.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/deviations.md` | mentions 1 line(s): L5; e.g. “- 2026-12-03 22:00 MST (clarifications logged BEFORE any fading-test outcome was computed; the plan left these” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/deviations.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBTUSD.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBT_seq.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBT_v0.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBT_v1.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBT_v2.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_XBT_v3.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/fetch_missing_btc.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/run_veto.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-veto-baseline/test_plan.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L3; e.g. “- pulse-veto-baseline: `START=2026-11-19 END=2026-12-02 bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L8; e.g. “/ 1 / Pulse veto baseline: burst / clockwork gap / Hawkes intensity / concentration on BTC/ETH (batch-03 inter” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-pulse-veto-baseline/data/` | 55 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-taker-flow-funding-veto-review.md` | mentions 2 line(s): L19, L59; e.g. “/ 28 Kraken day files named in MANIFEST.tsv / per line / 28 of 28 match on size and sha256; they sit in backte” |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-pulse-taker-flow/PREREG.md` | mentions 2 line(s): L9, L10; e.g. “/ S1 veto baseline plan / backtests/2026-12-03-pulse-veto-baseline/test_plan.md / 18b60091769ff0d6db2098ee91bf” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1304; e.g. “`2026-12-03-b07-15m-reversal`, `b07-_batch`, `b07-coinbase-premium`, `b07-ethbtc-rotation`, `b07-fear-greed`, ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L606; e.g. “/ M-0056 / Pulse veto baseline (Dec 3 folder) / descriptive only / descriptive-only entry: no locked rule set ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L124; e.g. “/ M-0056 / Pulse veto baseline (Dec 3 folder) / descriptive only / descriptive-only entry: no locked rule set ” |

Trail size: 42 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×2; PREREG-LOG row ×1; PREREG-LOG: amendment ×1; Results ×1; Study file ×30; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
