---
id: token-unlock-filter-amendment-20261203-2348-REJECT-BLOCKED-UNKNOWN
file: token-unlock-filter-prereg-amendment-20261203-2348-REJECT-BLOCKED-UNKNOWN.md
amends: backtests/preregs/2026-12-04-token-unlock-filter-prereg.md (sha256 00f81874f22db9719bbe288c3b2c2ace858969ce4f3547920d7355b0ac5cde71) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (e) token-unlock filter: stays REJECT / DATA-BLOCKED, unknown = no trade, calendar terms check (candidate not approved)

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Status: REJECT / DATA-BLOCKED (not "insufficient"); no calendar is approved
- Per Lead Brain's written ruling (`decisions/2026-12-04-lead-brain-written-approvals.md`, item 6): spec (e) stays REJECT / DATA-BLOCKED. Free sources only, no paid calendar. It unblocks only if Lead Brain approves a specific free calendar after a terms check. **That approval has not been given. No calendar is named or approved by this amendment.**
- Terms check logged: `references/2026-12-04-unlock-calendar-terms-check.md` (sha256 fe9ab59cbcecb52e0bcec068d083a1fbeb0a1aee12cee13f73fa7a8ac6f83aeb). Outcome there: PatternPlus (`pattern.plus/api/v1`) passes the terms check as a CANDIDATE only (free, keyless, CC BY 4.0 with attribution, daily files, no numeric request limit published); Tokenomist (paid, non-commercial), Vestream (needs an account and key), DefiLlama emissions (HTTP 402) fail; UnlockPulse not selected; project docs and on-chain vesting contracts not tested. Coverage of the 19-token universe is NOT measured; no PatternPlus file has been pulled.
- If Lead Brain approves PatternPlus in writing, a further dated amendment will name it and carry these pre-written conditions: `unlocks/{slug}.json` files and `tokens.json` only, one pull per UTC day at or after 05:00 UTC (files rebuild around 04:00 UTC), at least 10 seconds between requests, one retry; archive each pull with fetch time and sha256 (point-in-time record); counted rows only where the `basis` is project documents or on-chain vesting (rows projected from supply steps are logged, not counted; unmapped basis strings are not counted and are listed); use the `amount` field with this spec's own Coinbase close for notional (not PatternPlus `value_usd`); "Data: PatternPlus" linked to https://pattern.plus beside any displayed figure; CC BY 4.0 notice kept; a first-pull coverage gate (fewer than 5 of the 17 non-BTC/ETH universe tokens with an unlocks file closes the spec as "coverage insufficient"); halt and amend if the terms, a request limit or the licence field change. These are inert until the approval exists.

## 2. Operational rule (Lead Brain item 6, Overseers 1-3)
**Unknown unlock status on any universe token other than BTC or ETH = no entry (REJECT for execution).** BTC and ETH have no counted unlock events, so they are known, not unknown. F-UNKNOWN is the only operational rule. F-LARGE and F-YOUNG, which count unknown as unflagged, are a measurement convention only (research contrast); in addition, each variant's results carry a labelled sensitivity column in which unknown is vetoed (Overseer 1 C9); the sensitivity columns are not extra Holm trials (Holm m = 3 unchanged). While the spec is DATA-BLOCKED the unknown state is universal, so every non-BTC/ETH alt entry is rejected by this rule.

## 3. Kill criteria rewritten
K1 (no compliant calendar approved within 30 days of the frozen file's logged time): the spec stays REJECT/DATA-BLOCKED and is reported as such; no substitute source is used. No kill criterion releases the rule in section 2.

## 4. Costs and base process
S1 CEX applies (Kraken-primary rule, COMMON amendment section 1); alts without a measured Kraken book are priced at 160 bps fees only and a PASS is BLOCKED. The base process is a measurement construct, not a strategy.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
