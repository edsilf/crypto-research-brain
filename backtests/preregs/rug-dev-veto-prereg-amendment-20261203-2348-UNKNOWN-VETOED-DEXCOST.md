---
id: rug-dev-veto-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST
file: rug-dev-veto-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md
amends: backtests/preregs/2026-12-04-rug-dev-veto-prereg.md (sha256 0d6591b70c4fce124bcd77f5e20c1042ad5de14c75b586d242914f828f4d606a) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (a) rug-dev veto: unknown = veto, forward veto only, DEX cost sources, cohort edge, FREEZE status

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Forward veto only; unknown is vetoed (Overseer 1 C2, Overseer 2 fix 1, Overseer 3 fix 1)
- Spec (a) is a forward classification and veto-value test on migrated pump.fun tokens, plus a courtesy tighten-only veto. It is not a buy screen and not a clean-dev all-clear. MELT (migrations 2024-12-09 to 2025-02-28) is contaminated and already failed the earlier bar (precision 88.19% vs base 85.80%, +2.4 pp vs the 5 pp bar).
- **Operative rule:** unknown creator, unknown dev history, or an incomputable flag (RPC error, missing data) = **vetoed (no new entry)**. The frozen sentence "Unknown creator = not flagged, entry allowed, counted" is a MEASUREMENT CONVENTION for the research contrast only; it stays as a descriptive sensitivity labelled "unknown counted as unflagged", is never primary, and is never read as safe.
- Report the flag rate (and the unknown rate) before any lift. A flag known only at migration may be too late to act on (rugs can finish within minutes); the Backtester reports the time from migration to flag availability.

## 2. Costs: DEX unmeasured is null and BLOCKED (C3)
Section 7 of the frozen text is read with the COMMON amendment section 2: where a DEX component is unmeasured the leg is null and the verdict BLOCKED; the 2% per side figure is only a labelled lower bound. Jupiter, Jito and GeckoTerminal are approved by Lead Brain (conditions in the COMMON amendment); the pool-price mid comes from this spec's own on-chain pool reads, not DexScreener. Whether a Jupiter quote exists for a freshly migrated token at P0 and at P0 + 60 minutes within 12 requests per minute is NOT measured.

## 3. Cohort edge and multiplicity (C5)
- Tokens that migrate between this amendment's logged time and 2026-12-05 00:00 UTC are EXCLUDED explicitly; day 1 starts at 2026-12-05 00:00 UTC.
- Multiplicity: the veto-value family is Holm m = 3 (R3, R2, R1) as frozen. The classification gates C1-C4 are evaluated for R3 as primary; for R2 and R1 they are reported as labelled sensitivity and cannot by themselves make a PASS; the C3 permutation p-values of the three variants enter one Holm family of m = 3.
- (a) and (b) share one cohort: the ledger reports one combined trial count of 3 + 3 = 6.

## 4. Kill criteria K1-K5 rewritten
A kill ends scoring and marks the spec "not credited" and is reported to the Overseers and Lead Brain. It never deletes data and never releases the courtesy veto.

## 5. FREEZE items still PENDING (not set here because each needs data that does not yet exist or a measurement not yet made; none is set after looking at an outcome):
- Sampling byte K (needs the Backtester's RPC throughput measurement; to be frozen in a dated amendment BEFORE any dev flag, label or outcome is computed, and the amendment must say so); the tercile cut points of ln(pre-migration transaction count) and the exact pool-reserve reading method (same deadline). Status: PENDING.
- Label: courtesy tighten-only veto; DEX money verdict BLOCKED until components are measured.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
