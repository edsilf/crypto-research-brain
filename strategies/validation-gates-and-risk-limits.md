# Validation gates and coded risk limits

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


- **Status:** idea
- **Plan role:** #3 — the gate for other strategies
- **Sources:** @RohOnChain and @x_insider4
- **References:**
  - `references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md`
  - `references/2026-12-03-ref-x_insider4-four-validation-gates.md`
- **URLs:**
  - https://x.com/RohOnChain/status/2125962364436791775
  - https://x.com/RohOnChain/status/2125983264603320331 (author-deleted; recovered by the Secondary Researcher — see the RohOnChain page)
  - https://x.com/x_insider4/status/2121606236390965643
  - https://x.com/x_insider4/status/2121619798429712672
- **Team ratings (batch 05):** both ACCEPT as process reference; team numbers prevail. x_insider4 P&L REJECT. 10 bps/side is not the base cost.

## Idea

Use a coded risk wall and a four-gate validation harness (credited on the team pages to Timothy Masters and neurotrader888, reached via the x_insider4 article) on top of our existing path. Fill numeric placeholders with **our** limits in [[safety/risk-limits]] and the binding COST-RULE files. Looser settings from the sources (2-week paper, 95% of free balance, 2x/3x leverage, "no stop") are void.

## What was kept

Process only, where it matches or tightens our limits: a code-only risk wall, missing data = no trade, paper before live (30 days, not 2 weeks), permutation / walk-forward gates, DSR and PBO, and team sizing caps.

## Next

Treat this as the gate for #2, #4, and anything that wants to move past `idea`.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
