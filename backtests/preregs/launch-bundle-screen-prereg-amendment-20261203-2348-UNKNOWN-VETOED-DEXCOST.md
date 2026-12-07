---
id: launch-bundle-screen-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST
file: launch-bundle-screen-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md
amends: backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md (sha256 a61db038e08d8cc41e7ed5ea635b3487907eddb8aa913ed0ffec7b786974b4dd) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (b) launch-bundle screen: unknown = veto, bundled_nojito is not bundled_all, DEX cost sources, FREEZE status

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Forward veto only; unknown is vetoed (C2)
- Spec (b) is a forward veto and a launch-avoidance screen, not a buy screen. `bundled_nojito >= 0.40` is a DIFFERENT object from the backtested `bundled_all >= 0.40` (the Jito link is not available live); the 0.40 threshold may not transfer. MELT results (holdout n = 12,442, precision 97.55% vs base 85.80%, AUC difference 0.0325) belong to `bundled_all` and are contaminated for this spec.
- **Operative rule:** an unknown or incomputable bundle share (missing pre-migration transactions, RPC error) = **vetoed (no new entry)**. The frozen "Unknown or incomputable: not flagged, entry allowed, counted by UTC day" is a measurement convention only: a labelled descriptive sensitivity, never primary, never read as safe.
- If the flagged share of the cohort exceeds one third, the Backtester labels the flag a launch-avoidance screen in the results (K5 at 60% stays as written).

## 2. Definition fix (C6)
"Pre-migration transactions" means transactions strictly before the migration time, not before P0. Report kept-set absolute return and the GOOD tokens lost, as the frozen text says.

## 3. Costs (C3)
Same as (a): read section 7 with the COMMON amendment section 2 (unmeasured DEX component = null = BLOCKED; 2% only a labelled lower bound; mid from this spec's own pool reads). Approved DEX sources and caps are in the COMMON amendment.

## 4. Cohort edge and multiplicity (C5)
Tokens migrating before 2026-12-05 00:00 UTC are excluded; day 1 = 2026-12-05. Holm m = 3 across B40, B30, B50 as frozen; classification gates are primary for B40 only, sensitivity for B30 and B50; one combined (a)+(b) trial count of 6 in the ledger.

## 5. Kill criteria K1-K5 rewritten
A kill ends scoring and marks "not credited"; it never releases the courtesy veto.

## 6. FREEZE items still PENDING
Sampling byte K (shared with (a), same deadline and wording), tercile cut points, pool-price method. Status: PENDING. Label: courtesy tighten-only veto; DEX money verdict BLOCKED.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
