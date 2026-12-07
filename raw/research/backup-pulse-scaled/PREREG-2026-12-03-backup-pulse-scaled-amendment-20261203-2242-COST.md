---
date: 2026-12-03
topic: AMENDMENT (cost) to PREREG-2026-12-03-backup-pulse-scaled.md
parent_prereg: raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md
parent_sha256: a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2
author: Backup Crypto Researcher
written: 2026-12-03 22:42 MST (before any scaled-run code, before any quote logging, no data inspected for this test)
status: FROZEN at logging time. The parent prereg is not edited.
---

# What this amendment changes
It replaces the cost wording in parent Section 4 (V1, P1, P2) and any reference to a "team cost rule". All other parent text stands.

# 1. Binding floor (pass/fail)
- **CEX binding floor:** cost per round trip = max(taker fee both legs + measured full spread at entry and exit + size-aware slippage, **0.70% round trip**). This is the only pass/fail cost. It is called the **binding floor** here, not the "team cost rule".
- **2x hurdle:** a result counts as supported only if it also passes at 2x the binding-floor cost.
- **DEX (kept for completeness; no DEX pairs in this test):** max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage, **2% per side**), with the same 2x hurdle.

# 2. Sensitivity rows (reported, never pass/fail)
Computed only for Binance.US pairs, at Binance.US Advanced default fees:
| Row | Pairs | Round-trip fee assumption | Plus | Hurdle |
|---|---|---|---|---|
| S-BTC/ETH | Binance.US BTC and ETH (USD and USDT quotes) | 0.14% RT | measured spread + slippage | also at 2x (0.28% RT + 2x measured spread/slippage) |
| S-SOL | Binance.US SOL (USD and USDT quotes) | 0.18% RT | measured spread + slippage | also at 2x (0.36% RT + 2x measured spread/slippage) |
Results files must hold separate `cost_passfail` (binding floor) and `cost_sensitivity` objects. A sensitivity pass with a binding-floor fail is reported as a FAIL.

# 3. Prices for returns
Every return metric uses mid quotes (and measured spreads) from the live L1 log. **No last-trade fallback for returns**, including for gaps: an entry or exit time with no valid L1 quote in the previous 5 s is dropped and counted in a "dropped_no_quote" tally. Trades-only data stays limited to descriptives D1–D2.
