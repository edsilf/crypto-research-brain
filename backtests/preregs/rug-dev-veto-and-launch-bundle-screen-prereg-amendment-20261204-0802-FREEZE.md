---
id: rug-dev-and-launch-bundle-amendment-20261204-0802-FREEZE
file: rug-dev-veto-and-launch-bundle-screen-prereg-amendment-20261204-0802-FREEZE.md
amends:
  - backtests/preregs/2026-12-04-rug-dev-veto-prereg.md (sha256 0d6591b70c4fce124bcd77f5e20c1042ad5de14c75b586d242914f828f4d606a)
  - backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md (sha256 a61db038e08d8cc41e7ed5ea635b3487907eddb8aa913ed0ffec7b786974b4dd)
  - rug-dev-veto-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md (sha256 03009912e48e5b491f2ccf14e772b5fa63b079a65d5322cdd52d2b21c9e033f9)
  - launch-bundle-screen-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md (sha256 82718048c0c79f89ec76d2017868edb679228d495c03f8add8bc25363efeac4a)
  Those frozen files are NOT edited; this dated amendment adds to them and, where it conflicts, the stricter reading governs. This is the shared FREEZE file permitted by (a) and (b).
written: 2026-12-04 08:02 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (Lead Brain 8 AM MST check-in, 2026-12-04), for the Backtester
no code run and no calibration or RPC-throughput measurement exists for this amendment; hashed and logged before any outcome, dev flag, label, or return is computed. Never edit this file; later changes are new dated amendments. Values are not set here.
---
# Shared FREEZE amendment for (a) and (b): method fixed; K, tercile cuts, and pool-price procedure pending

The frozen texts require a dated FREEZE amendment for sampling byte K, the tercile cut points of ln(pre-migration transaction count), and the exact pool-price / reserve-reading method, before any outcome is computed. The 2348 amendments left all three PENDING. This file freezes the **method already stated in the specs** and records what is still missing. It does **not** set K, the tercile numbers, the exact reserve-reading procedure, (b)'s baseline Y, or (a)'s K4 minimum processed share.

No outcome, dev flag, HIGH/GOOD/MEDIUM label, or return has been computed for (a) or (b) in this block. Forward day 1 is still 2026-12-05.

## 1. Sampling byte K — method fixed, value pending
- **Method (already frozen, restated):** token j is processed iff the first byte of sha256(mint address as base58 text) is < K, with K an integer in 1–256 inclusive. Unprocessed tokens are counted and logged by UTC day. K is shared by (a) and (b). Once written, K cannot change.
- **When K may be set:** in a later dated FREEZE values amendment, after the Backtester measures RPC throughput, and **before any** dev flag, label, or outcome is computed for either spec.
- **Value now:** not set. RPC throughput is **not measured**. Status: PENDING.

## 2. Tercile cuts of ln(pre-migration transaction count) — method fixed, values pending
- **Method (already frozen, restated):** matched-random veto placebo strata = migration UTC day × tercile of ln(pre-migration transaction count). Cut points are learned from **calibration data only** (days 1–126: 2026-12-05 to 2027-04-09) and then frozen. They are shared by (a) and (b) if the calibration cohorts coincide; if they do not, the values amendment says so and writes each spec's cuts. Days before day 1 are not used. Holdout data are not used to set the cuts.
- **When the values may be set:** in a later dated FREEZE values amendment, hashed and logged after the calibration sample exists and **before the holdout is evaluated** and before any holdout outcome is computed. The exact quantile estimator is not specified in the frozen text and is **not invented here**; it must be written in that values amendment before the cuts are computed.
- **Values now:** not set. Calibration has not started (day 1 is 2026-12-05). Status: PENDING.

## 3. Pool-price method — constraints fixed, exact procedure pending
- **Constraints (already frozen, restated):** price is derived only from on-chain reserves over public keyless RPC; no DexScreener, no GeckoTerminal, no Jupiter mid. Sampled at least every 60 s from P0 to P0 + 60 min. P0 is the first pool-state reading taken >= 60 s after migration time. Exit is the pool price 60 minutes after P0's time (primary). These constraints cannot be relaxed.
- **Exact reserve-reading procedure:** the frozen text assigns this to the Backtester, in the FREEZE amendment, before any outcome is computed. It is **not invented here**. Status: PENDING. A later dated FREEZE values (or method-detail) amendment must document the accounts read, the reserve formula, the RPC endpoint class (public, keyless), the handling of missing samples, and the rule when a 60 s slot has no read, **before any outcome is computed**.
- Jupiter / Jito remain subject to the COMMON and later source amendments. DEX per-leg cost = max(measured all-in, 2% per side). An unmeasured component is null and makes a money verdict BLOCKED. GeckoTerminal is dropped. The 2% floor binds regardless.

## 4. Other FREEZE items still PENDING (named, not set)
- (b) early-state baseline threshold Y (set from calibration so the baseline flagged share equals B40's calibration flagged share).
- (a) K4 declared minimum processed share (the FREEZE amendment was to declare it). Not measured; not set.
- Both stay PENDING and must be written in a later dated amendment before they are used, and before any outcome that depends on them is computed.

## 5. Labels and costs (unchanged)
(a) and (b) remain courtesy tighten-only / unknown = veto as already amended. DEX money verdicts stay BLOCKED while components are unmeasured. CEX pass/fail is not the scoring basis for these DEX-cohort specs; the Kraken-primary CEX floor (about 1.60% RT or more; 2x hurdle at least 3.20% RT) is restated for the family. "1.40%" is the legacy basis and is not used here.

## Standing rules restated
- Veto or filter only. Nothing here creates an entry, enlarges a size, widens a stop or relaxes a limit.
- Unknown on a safety check is a veto in any operative use.
- No result can retire, shrink or release an active veto. The base processes are a measurement construct, not a strategy.
- Nothing is self-approved; the Overseers decide.
