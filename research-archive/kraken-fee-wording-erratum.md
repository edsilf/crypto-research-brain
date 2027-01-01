# Erratum (doc-only): Kraken Pro fee wording in Batch 119–121 specs

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


- **Filed:** 2026-12-29 15:26:22 MST by Lead Brain. Approved by the Owner 15:25 MT via Brain Architect (ask-vkr2hg, ask-srteku).
- **Affected specs (sealed, not edited):**
  - research/2026-12-28-batch119-qf001-qf100.md (sha 7e518d74873c…)
  - research/2026-12-29-batch120-qg001-qg100.md (sha 30703e2d8172…)
  - research/2026-12-29-batch121-qh001-qh100.md (sha afdad2734730…)
- **Wrong wording:** "Kraken Pro ... Tier 1, 0.65% round trip".
- **Correct wording:** Kraken Pro Tier 1 spot is 0.40% maker / 0.80% taker, per Brain Architect's check of kraken.com/pro/fees on Dec 29, 2026. The engine charges the 0.80% taker fee per side plus slippage, which comes to about 1.63–1.68% round trip: BTC 1.6278%, ETH 1.6312%, SOL 1.6506%, LTC 1.6506%, LINK 1.6758%. Read every "0.65% round trip" in the specs above this way.
- **Money impact:** none. Every backtest already used the engine value, so no result changes and no re-costing is needed. The sealed specs stay byte-identical and their hashes stand. Batch 122 and later specs must use the correct wording.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
