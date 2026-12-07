---
id: fng-spread-context-amendment-20261203-2348-ALTERNATIVE-ME-DESCRIPTIVE
file: fng-spread-context-prereg-amendment-20261203-2348-ALTERNATIVE-ME-DESCRIPTIVE.md
amends: backtests/preregs/2026-12-04-fng-spread-context-prereg.md (sha256 c67527f2c9f26f1077fc615249d411640234d65614f6144bf70a287174151eee) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (h) Fear & Greed spread context: alternative.me approval and attribution, descriptive not credited, fixed variation rule

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Source approved, attribution, terms text, output directory (Lead Brain item 5)
- alternative.me Fear & Greed daily pulls are APPROVED for (h), descriptive only (`decisions/2026-12-04-lead-brain-written-approvals.md`, item 5). Terms check: `references/2026-12-04-fng-alternative-me-terms-check.md` (sha256 8b10508513293e1ceff2ade4069c83850f31443209f4f9fbb1d110b435c9327e), read 2026-12-03 about 23:36-23:41 MST.
- **Terms text, verbatim** (https://alternative.me/crypto/fear-and-greed-index/, section "Fear and Greed Index API"): "You may not use our data to impersonate us or to create a service that could be confused with our offering." "You must properly acknowledge the source of the data and prominently reference it accordingly." "Commercial use is allowed as long as the attribution is given right next to the display of the data. Please contact us in case of questions." "This applies to all of our fear and greed data, not just the API."
- **Attribution to print next to any figure from this series:** "Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)".
- Pulls: `https://api.alternative.me/fng/?limit=0&format=json`, one per UTC day at or after 01:00 UTC starting 2026-12-05, one retry, stored in `raw/research/daily/` (created 2026-12-03 23:48 MST), each with fetch time and sha256. The value dated D-1 is the only one used on day D. If the approval is withdrawn, (h) is BLOCKED.

## 2. Labels
(h) is "descriptive, not credited" and INSUFFICIENT (unproven) with respect to G1; context only, never a gate PASS, no trading meaning. A multiplier can only tighten the measured spread or slippage component via max(1, estimate) and can never change a pass/fail verdict or loosen any cost. Not usable as a live rule.

## 3. Insufficient-variation rule fixed (Overseer 1 C14)
The frozen requirement of at least 20 qualifying days with X_D = 1 AND at least 20 with X_D = 0 cannot be met in a 30-day holdout. Replaced, before any day-1 data is evaluated, by: the holdout model is run for a pair only if min(days with X_D = 1, days with X_D = 0) >= 8 of the 30 holdout days; otherwise the result is "insufficient variation (not measured)". On 2026-12-04 the F&G reading was 6 (Extreme Fear), 13 the day before and 12 a week earlier, so one-sided data is likely.

## 4. Reference distribution (Overseer 3)
HAC with 7 lags on about 30 daily observations is unreliable. The circular-shift placebo p (1,000 shifts, minimum shift 7 days; the frozen "context" placebo) is **co-primary**: the label "supported" requires BOTH the holdout one-sided HAC p below Holm-adjusted 0.05 across m = 6 AND the circular-shift p < 0.05 AND the holdout multiplier CI lower bound > 1. Because both are small-sample-fragile, the holdout result is declared descriptive only (not credited), per Overseer 1 C14's alternative.

## 5. FREEZE items still PENDING (not set here because each needs data that does not yet exist or a measurement not yet made; none is set after looking at an outcome):
Volatility-quintile cut points (from qualifying days 1-30, 2026-12-05 to 2027-01-03), to be written in a dated FREEZE note before any later day is evaluated. Not settable now: the data does not exist. Status: PENDING.

## 6. Citation of the alternative.me approval
Lead Brain's written file above (path and sha256 in this header) is the citation Overseers 1 and 3 asked for.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
