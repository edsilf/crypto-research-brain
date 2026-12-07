---
id: pump-group-avoid-list-amendment-20261203-2348-CONTAMINATION-AVOIDLIST
file: pump-group-avoid-list-prereg-amendment-20261203-2348-CONTAMINATION-AVOIDLIST.md
amends: backtests/preregs/2026-12-04-pump-group-avoid-list-prereg.md (sha256 07c9056238ceae1d82c0fae4d3df6fb6b069bf2c8ce1fba50974b40ffb2d9e6b) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (c) pump-group avoid list: 14-day-plan overlap disclosure, avoid-list only, unknown = veto

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Contamination disclosure (Overseer 3 fix, Overseer 2 fix 9)
- The Backtester's registered 14-day plan (`backtests/2026-12-03-pump-pattern-veto-coinbase/test_plan.md`, sha256 87c80378fbcc73aa26725636ae1ebb3ad2caebab970d63ff3d3631fbc4d0c1c3, window 2026-11-19 to 2026-12-02) is marked RUN in the Backtester's triage (22:29 MST). As read by the Researcher at 2026-12-03 23:48 MST: the folder holds 162 data files, `run_pump.py`, `run.sh`, `deviations.md` and `triage.md` and NO `results.md`; `deviations.md` states a crash-test on a partial pull (38 of 160 pairs) whose outputs were deleted and not used for any choice. What flag counts or returns the Backtester has seen from that run is NOT known to the Researcher.
- **Overlap:** 2026-11-19 to 2026-12-02 (14 days) lies inside this spec's holdout 2026-10-10 to 2026-12-02 (54 days).
- **Pre-registered handling:** unless the Backtester files a dated statement, before this spec's holdout is scored, that no flag count or return from the overlap days was seen, the 14 overlap days are labelled CONTAMINATED and are EXCLUDED from the primary holdout (primary holdout = 2026-10-10 to 2026-11-18, 40 days; the overlap days are reported separately and cannot carry a PASS).

## 2. Avoid list only; unknown is vetoed
- (c) is an avoid list only. Joining, copying or front-running a pump group remains REJECT. The courtesy status is tighten-only: a pair on the 30-day avoid list gets no new entry. A pair whose volume or catalyst proxies cannot be computed (missing data) is treated as flagged in any operative use ("unknown = veto"); the frozen "mechanical proxies" remain the research contrast.
- NVV > 0 is mechanical when the base mean is negative, so G3 (matched-random placebo) and "mean over K >= mean over E" decide, not NVV alone (Overseer 1 C8).
- The base process (trend_momentum long entries on the 160-pair universe without portfolio cap) is a measurement construct, not a strategy.

## 3. Costs
Fees-only 160 bps is a lower bound for pairs with no measured Kraken book, so any PASS is BLOCKED until a measured Kraken depth walk exists (COMMON amendment section 1).

## 4. Hygiene
Current sha256 of the whale pump-group note: `027901b65c06a966fb265572e62a20652df0e131c82b976140e0ebdd225830f3` (the frozen (c) text cites the earlier d09f5fdc... hash). Veto-only reading re-affirmed.

## 5. Kill criteria K1-K4 rewritten
A kill ends scoring and marks "not credited"; it never releases the avoid list.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
