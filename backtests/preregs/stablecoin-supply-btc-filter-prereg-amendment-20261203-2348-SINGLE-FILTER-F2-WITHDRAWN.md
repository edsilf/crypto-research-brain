---
id: stablecoin-supply-btc-filter-amendment-20261203-2348-SINGLE-FILTER-F2-WITHDRAWN
file: stablecoin-supply-btc-filter-prereg-amendment-20261203-2348-SINGLE-FILTER-F2-WITHDRAWN.md
amends: backtests/preregs/2026-12-04-stablecoin-supply-btc-filter-prereg.md (sha256 b2cc59e6f44457ee72f942c2e60ace8d7796a0bc318c7b8a994a4a84fc4404e4) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to (g) BTC stablecoin-supply filter: single item-1 filter, F2 withdrawn, current Kraken-primary numbers, record-only

Shared items (cost text, DEX sources, Binance scope, R:R basis, labels, trial counts) are in the COMMON amendment `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` (sha256 c740c51fc8c164f1e6f88ab9d080f61d702b31b3e3b8790c96d154cc355fdd19); this file adds only what is specific to the spec.

## 1. Single item-1 filter; F2 withdrawn (Lead Brain, Overseers 1-3, Overseer 1 C17)
- **(g) is the single permitted item-1 forward filter.** The Backtester's F2 (USDC_BTC, `test_plan-FORWARD-WINDOWS.md` section F2, sha256 eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495) is WITHDRAWN/SHELVED as a money primary: no scoring and no arm. It was selected by highest fit gross t among 9 variants, has no stop, and failed its holdout. The Researcher cannot amend the Backtester's file; the Backtester files the dated note (draft wording in the COMMON amendment). The daily DefiLlama pulls stay because (g) needs them.
- If both stay visible anywhere, they are ONE Holm family with (g) L1 the only primary. Trial log wording: "9 historical variants + F2 (shelved) + L1/L2"; Holm for (g) stays m = 2.
- Selection margins (fit gross t, from `backtests/2026-12-03-b07-stablecoin-supply/fit_selection.json`): USDC_BTC 2.787, USDC_ETH 2.779, USDT_BTC 2.765, total_ETH 2.710, total_BTC 2.612: the winner led by 0.008 to 0.175 t over the other BTC/ETH variants.

## 2. Section 0 tightened (Overseer 2)
Section 0 of the frozen text ("Only hold (or open) a long Bitcoin position when ...") does NOT authorize longs. (g) is a **record-only forward log**: it cannot be used as a live filter, an entry rule, a size-up or a stop change, and K5 (any use to add or enlarge a position is forbidden) stands. It is not a safety veto and has no courtesy status.

## 3. Current numbers replace the stale 70 bps ones (Overseer 1 C11) and the F2 discrepancy
All from `backtests/2026-12-03-b07-stablecoin-supply/results.md` (sha256 prefix a2a7809e..., as read 2026-12-03 23:48 MST; Kraken-primary PF = 164.96 bps round trip, hurdle PF2x = 329.91 bps; the 70 bps rows are the superseded legacy basis, also kept in `results_PF70_superseded.json`):
| item | n | net bps / trade | t | notes |
|---|---|---|---|---|
| USDC_BTC holdout 2024-10-04..2026-12-03, PF (current pass/fail) | 28 | -218.29 | -1.73 | gross -53.33; random-entry p 0.709 |
| USDC_BTC holdout, PF2x | 28 | -383.24 | -3.04 | |
| USDC_BTC holdout, S_FLOOR70 (legacy 70 bps, sensitivity only) | 28 | -123.33 | -0.98 | the figures quoted in the frozen (g) text and by Overseer 2 |
| total_BTC holdout, PF | 33 | -10.93 | -0.09 | within-item Holm p 1.0 |
- **Discrepancy flagged, not resolved by choosing:** the Overseers quote different F2 holdout figures (Overseer 2: n = 28, -123.33 bps, t -0.98; Overseer 1: -218.29 bps, t -1.73). Both are in the same results.md and are the SAME 28 trades (gross -53.33 bps): -123.33 = -53.33 - 70 (legacy 70 bps floor), -218.29 = -53.33 - 164.96 (Kraken-primary pass/fail). The current pass/fail basis is -218.29 / -1.73; the -123.33 / -0.98 figures are sensitivity only and are stale as pass/fail.
- DSR 0.0093, PBO 0.628, n_trials 9; batch Holm (G5) false; final verdict FAIL. The earlier DSR 0.0360 and PBO 0.617 quoted in the frozen text were the superseded PF70 run.
- The frozen (g) text's statement of the total_BTC variant's holdout (n = 33, net +84.03 bps, t 0.68) is the superseded 70 bps figure; the current figure is -10.93 bps, t -0.09.

## 4. Exposure, stop, R:R (Overseer 1 C12, Lead Brain item 3)
Exposure: one long position at a time, spot, 1x. Stop = fill - 2.0 x ATR(14), target = fill + 3.0 x ATR(14); the stop distance in percent of entry is 2 x ATR / fill and is NOT measured here (it will be logged per trade). R:R >= 1.5 is measured gross (planned target distance / planned stop distance, before costs): 3.0/2.0 = 1.5. The trailing-365 DefiLlama history is unvintaged. The first archived pull to cite as point-in-time proof is the one at or after 2026-12-04 13:00 UTC; each pull is archived with fetch time and sha256.

## 5. Label and K2
INSUFFICIENT (unproven) with respect to G1 (about 6 episodes per year, about 16 years to 100). Record-only. K2 (point estimate below, placebo p > 0.5, "retire the filter as unsupported") is rewritten: it means only "stop crediting (g) as evidence"; (g) is not an active veto and nothing else changes. Day-180 and day-365 checkpoints are counts only. No historical result is a holdout.

## Standing rules restated for this spec (apply to every item below)
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
- **Unknown on a safety check is a veto in any operative use** (paper or real). A "not flagged" treatment of unknowns in a test is a measurement convention only and is never read as "safe".
- **No result can retire, shrink or release an active veto.** FAIL, INSUFFICIENT (unproven), BLOCKED or any kill criterion (K1-Kn) ends scoring or marks the spec "not credited"; the tighten-only courtesy veto, where this spec has one, stays in force until the Overseers and Lead Brain say otherwise in a dated amendment. (This rewrites any kill criterion that says "retire", "drop" or "stop using" a veto: the words now mean "stop crediting the spec as evidence".)
- The base processes used to score a veto (no stop, no cap, no daily loss stop, overlapping slots, dummy entries) are a **measurement construct, not a strategy**: they cannot be traded or promoted, and a PASS or FAIL on them says nothing about the 0.5% risk, 2% daily stop, 5-position cap and stop-with-every-buy rules.
- Nothing is self-approved; the Overseers decide.
