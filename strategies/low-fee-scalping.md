# Low-fee scalping (many tiny trades)

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


- **Status:** idea, backtest prereg filed and waiting on O3 clearance plus Lead Brain's key
- **Approved by:** The Owner, 2026-12-04 16:22 MT (t250u/t251u)
- **Source:** @8no0x8 "174 trades/hr on Hyperliquid" post (hype per audit) and the Owner's question whether tiny trades can profit at all
- **Files:** backtests/2026-12-04-lowfee-scalping/

## Idea
Test whether 1–15-minute trades can beat fees when fees are tiny: Hyperliquid base tier is 0.045% taker and 0.015% maker per side (from HL docs, 2026-12-04 16:25), against Kraken spot's 0.80%/0.40%. Data is free Coinbase 1m candles (BTC, ETH, SOL), used as a proxy for HL perps. Funding comes from HL fundingHistory from 2023-05-12. 42 variants per coin (Holm m=126), including the @Dan1ro0 Kalman reversal (R1) and the R2-X bracket.

## Caveat
Hyperliquid's terms restrict US users, so any positive result is research only.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
