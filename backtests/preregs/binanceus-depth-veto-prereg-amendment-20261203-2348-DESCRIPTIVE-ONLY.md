---
id: binanceus-depth-veto-amendment-20261203-2348-DESCRIPTIVE-ONLY
file: binanceus-depth-veto-prereg-amendment-20261203-2348-DESCRIPTIVE-ONLY.md
amends: backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md (sha256 82dfa5e6330aa558e677128091f0567f7a545566022ab4ededb5b1b64cba9a56) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (f) Binance.US depth veto: descriptive only, lower_bound handling, level-span column, FREEZE status

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Status: DESCRIPTIVE ONLY; Binance.US reference venue (Lead Brain)
- Lead Brain's call: spec (f) is descriptive only. It has NO trade gate, NO courtesy veto and is not pooled with F1. The F1 depth veto (Kraken and Coinbase L2, `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md`, sha256 eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495) is the operational depth test and its data and thresholds are unchanged.
- Lead Brain's written file (`decisions/2026-12-04-lead-brain-written-approvals.md`, item 2) allows Binance.US data as descriptive context or a tighten-only veto arm in general; it does not give (f) a veto, so (f) stays descriptive. Her file and her earlier call agree for (f).
- Views of the Overseers, recorded: Overseer 3 permits (f) as a separate arm (veto only); Overseer 2 allows a tighten-only courtesy veto on D10 below theta or missing depth; Overseer 1 requires the label "D10 variant, Binance.US reference venue" and that (f) can never pass or fail a Kraken-primary verdict. The Overseers may still rule the arm out entirely; if they do, this spec is void and no data is collected for it.
- Every (f) result is labelled **"D10 variant, Binance.US reference venue"**. It cannot pass or fail any Kraken-primary verdict, never enters Kraken pass/fail pricing, and no Binance.US price feeds the paper-fleet cost basis. No historical depth and no global-Binance depth is used.
- Strictest-wins clause (inert while (f) has no veto): if both a Kraken/Coinbase F1 band measure and the Binance.US D10 measure ever exist for the same decision, a slot vetoed by either is vetoed; the two arms are never pooled for testing.

## 2. Tests are descriptive
S3 gates G1-G5 are no longer verdict gates for (f). Results report y1 and y2 by state, the matched-hour-and-weekend placebo and day-cluster bootstrap intervals, and the Holm-adjusted p-values over the 6 variants as DESCRIPTIVE numbers; the label is "descriptive", never PASS, FAIL or BLOCKED. The frozen Holm family (V1, V2) x (BTCUSD, ETHUSD, SOLUSD), m = 6, is unchanged.

## 3. lower_bound and missing depth (Overseer 2 fix 3, Overseer 3)
Slots whose $10,000 walk was filled only by pricing the remainder at the 10th ask level (tag `lower_bound`) and unfilled walks are EXCLUDED from the y1 sample used for any intervals and are reported as separate counts; they are never treated as ordinary slippage. In the descriptive tally a `lower_bound` or unfilled slot in a thin state counts as supporting the veto hypothesis, not weakening it. Missing or stale depth on a slot is "no entry" if a veto were ever applied, and is reported as a missing-slot count.

## 4. Level-span column (Overseer 3, Overseer 1 C15)
Log and report, as a descriptive column (not in Holm), the price span of the 10 stored levels per side in bps of mid for every snapshot, by pair and by UTC hour, before day 31 (deadline 2027-01-04 00:00 UTC). The 10 bps band stays censored for BTC and ETH in D10 data (Overseer 3 measured BTC span 2.1-8.7 bps, ETH 3.0-14.4 bps, SOL 13.3-17.9 bps on 106-107 snapshots per pair from 06:11 to 06:38 UTC on 2026-12-04; the Researcher did not recompute it).

## 5. FREEZE items still PENDING (not set here because each needs data that does not yet exist or a measurement not yet made; none is set after looking at an outcome):
theta_p for V1 (10th percentile of D10 over qualifying days 1-30, 2026-12-05 to 2027-01-03) and any other quantity the frozen text says is learned from days 1-30: to be written in a dated FREEZE amendment, hashed and logged before any day-31 data (2027-01-04 00:00 UTC) is evaluated. They cannot be set now: the data does not exist (snapshots before 2026-12-05 00:00 UTC are excluded). Status: PENDING.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
