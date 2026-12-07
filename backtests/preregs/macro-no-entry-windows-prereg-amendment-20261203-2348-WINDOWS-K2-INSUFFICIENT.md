---
id: macro-no-entry-windows-amendment-20261203-2348-WINDOWS-K2-INSUFFICIENT
file: macro-no-entry-windows-prereg-amendment-20261203-2348-WINDOWS-K2-INSUFFICIENT.md
amends: backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md (sha256 925f13164b4237a22427fab448a62a8d357e88baf3a901365186acaaa0efee7f) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (d) macro no-entry windows: both windows kept, primary PENDING, K2 rewritten, INSUFFICIENT label

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Windows: both registered; which is primary is PENDING (do not resolve)
- Holm m = 4 over (D1, W1), (D1, W2), (D2, W1), (D2, W2) stays exactly as frozen; both windows stay registered; no third window is added without an amendment.
- **PENDING decision (Lead Brain / Overseers): which window is primary for the label.** Overseer 3 fixes W1 = [t, t+60m] as PRIMARY for any label, because the registered measurements support it (2026 BTC |return| multiplier 1.76 [1.22, 2.42] over [t, t+60m]; pre-release hour 0.79 [0.58, 1.05], CI includes 1). Overseer 2 names W2 = [t-2h, t+4h] as the operational courtesy window and W1 as research only. Overseer 1 (C10) says the active [t-2h, t+4h] veto plus the weekend rule must not be shrunk by any result. The conflict on the primary label is left open here.
- **What is consistent across all three:** the courtesy no-entry veto (tighten-only) stays active on the stricter window W2 = [t-2h, t+4h]; no result can shrink it.
- Same-ET-day clustered events are excluded from the pooled primary and reported separately because the veto applies to them operationally (Overseer 3).

## 2. K2 rewritten (Lead Brain item 7, Overseer 1 C10)
No result can retire W2 or shrink the active [t-2h, t+4h] veto or the weekend rule. A result that fails any gate means only "not credited" for that window variant; the stricter window stays as the courtesy. W1 and W2 are never dropped after results.

## 3. Label
INSUFFICIENT (unproven) with respect to G1: about 65 events in the historical holdout and about 3.2 years of forward events to reach 100. The historical arm is partly contaminated (macro `results.md` existed before this spec). No result under (d) is a PASS. Directional macro trading remains REJECT.

## 4. Base processes
D1 (dummy 15-minute long) and D2 (trend_momentum on BTC/ETH/SOL) are measurement constructs, not strategies.

## 5. Calendar hygiene (Overseer 1 C13)
`backtests/paper-fleet/macro_calendar.csv` marks the FOMC 14:00 ET row "usual, not re-verified" while macro Amendment 4 says verified. The Backtester should add a dated note before 2026-12-09 citing the primary source on federalreserve.gov; official times only, unverified times are excluded and not guessed (K3).

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
