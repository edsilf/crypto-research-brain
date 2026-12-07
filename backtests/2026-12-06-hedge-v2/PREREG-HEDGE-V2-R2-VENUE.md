# PREREG HEDGE v2, REVISION 2 (R2): Binance.US venue wording (replaces R1 sec 7.3 footnote rule and the "data-only footnote" wording elsewhere in R1)
STATUS: PRE-LOCK TEXT, NOT RUN. Written 2026-12-06 17:30-17:35 MST (America/Denver, box clock) by the Crypto Backtester executor. BACKTEST ONLY. NOT EXECUTABLE BY the Owner (research only). No CODE LOCK exists for this study and none is added here. No code has run on real prices.
Cites: R1 = backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md, sha256 817eafc6135dd18a4eca6b3db6cdf67bcc760b988784674af0dfb48aaa1e7937 (prefix 817eafc6135d), filed 17:28 MST. Base prereg prefix 95379f7bbae11314. O3 review prefix 79e41e2f1a2cffc1. R1 is not edited; R2 governs only the items below, everything else in R1 and the base stands.

## 1. Source of this change
Venue update from the Owner, 2026-12-06 5:26 PM MST (relayed by Lead Brain, passed to the Backtester by the parent agent at 5:29 PM): in venue tables Binance.US gets a full fee and net row labelled "status per owner", ranked by fee with the other jurisdiction venues, instead of a data-only footnote. Kraken stays the pass/fail venue; Binance.US is never used for selection or as a gate.

## 2. What replaces what
- R1 sec 7.3 (venue table) is replaced by: the five cheapest venues by taker fee that the Owner can use from the Owner's jurisdiction, ranked by rising fee, Binance.US included. From data-meta/venues.json (sha256 1f7e0dce2e21973dc5c70f8c4353544386bbe598bf55ff3c40ca1e7d27b88206) that ranking is: 1 Binance.US Advanced 0.02%, 2 Kraken Pro 0.80%, 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. The Binance.US row is labelled "status per owner" and carries a full fee row and a full net row (before fees, after fees, what-if values) like every other row.
- Venues in the file that are not confirmed for the Owner's jurisdiction (OKX US 0.35%, Bitstamp USA 0.40%, Crypto.com Exchange 0.50%) are listed after the five as "the Owner's jurisdiction not confirmed", unranked, and are noted as venues the Owner cannot be shown to use.
- The Binance.US row prices the SPOT SLEEVE ONLY (taker 0.02% per side, backtests/_shared/fees/BINANCEUS-FEES.md, plus the coin's measured Kraken spread, no 0.70% floor). Shorts, margin and perps are not available to the Owner on Binance.US, so on every venue row the hedge leg stays on the Kraken margin / PF cost row. This is printed under the table.
- R1 sec 6 item 4 and the R1 header wording "Binance.US data-only" no longer describe the venue table. The BUS cost row of R1 sec 6 item 4 stays a labelled sensitivity row. Binance data used as market data is not part of this study (base: Binance data not used).
- R1 sec 7.3 repricing method, the "not computed: conversion occurred" rule and the fee file are unchanged. Self-test S16 and S20 also check that the Binance.US row is present, ranked by fee, carries the label "status per owner", and is absent from every gate, Holm, DSR, PBO and selection calculation.

## 3. Pass/fail and selection
All gates G1-G8, the control p-values, Holm, DSR and PBO use the Kraken PF row only. No result is selected, ranked, passed or failed on any venue row, including Binance.US. The venue table is descriptive and never rescues a failure.

## 4. What this file does not do
It does not run anything, add a CODE LOCK, touch the shorts-futures folder or the live FC run, or change any gate. NOT EXECUTABLE BY the Owner; research only.
