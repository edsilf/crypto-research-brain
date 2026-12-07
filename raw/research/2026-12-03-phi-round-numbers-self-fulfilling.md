# Round numbers and self-fulfilling levels (the part of "Fib levels work" that has real evidence)

- Date: 2026-12-03
- Topic: Why some price levels do act as support/resistance, and why that is not about phi
- Status: draft-for-overseer-review
- Evidence strength: **moderate for FX (1996–2000 published levels and order data only)**; **untested / none for crypto** (not reviewed or tested in this batch)

## Plain-English summary
Orders pile up at round numbers (e.g. BTC $100,000, ETH $4,000) and at levels many people watch. Take-profit orders cluster *at* the round number, which can stall a move. Stop-loss orders cluster *just beyond* it, which can speed a move once broken.

This is measured in FX (Osler: 1-minute quotes 1996–1998, and dealer orders Aug 1999–Apr 2000). The effect is about 4.6 percentage points in bounce rate (60.8% vs 56.2%). That is a crowd and order-book effect, not a phi effect. It has **not** been tested on crypto in this batch; do not treat the FX result as a crypto finding. A pre-registered offline spec for an hourly BTC/ETH test is in `batch-04-phi-test/backtest-specs.md` (Spec A), for the Backtester, not run here.

## Evidence
- Osler, FRBNY *Economic Policy Review*, July 2000. https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf. Bounce rate 60.8% at levels published by 6 firms vs 56.2% at arbitrary levels (1-min FX, 1996–1998). 96% of published levels end in 0 or 5. Predictive power lasted at least 5 business days. *Measured.*
- Osler, *Journal of Finance*, Sept 2003. https://doi.org/10.1111/1540-6261.00588. Real stop-loss and take-profit orders cluster at or just beyond round numbers. *Measured.*

## How to test on crypto
1. Bounce rate at round levels ($1k/$5k/$10k for BTC; $100/$500 for ETH) vs random levels on hourly data.
2. Check stop-run speed after a break, using Coinbase/Kraken order-book snapshots if available.

Not run in batch 04.

## Risks
- The effect is small (a few percentage points in Osler).
- Prices often overshoot round numbers by small amounts because of stop clustering. Placing stops exactly beyond round numbers is the worst place to put them.
