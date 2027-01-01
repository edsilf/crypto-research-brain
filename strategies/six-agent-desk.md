# Six-agent desk

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


- **Status:** idea
- **Plan role:** #6 — process pattern, not a signal
- **Source:** @0x_exit
- **Reference:** `references/2026-12-03-ref-0x_exit-six-agent-desk-prompt.md`
- **URL:** https://x.com/0x_exit/status/2126984061474193716
- **Team rating (batch 05):** SHRINK — separation-of-duties pattern only; fill numeric placeholders with our limits; no results.

## Idea

A six-role desk (SCOUT / ANALYST / SKEPTIC / RISK / EXECUTOR / LOGGER) as a separation-of-duties pattern: the agent that finds a trade never approves it; Risk may only reduce or block. Numeric placeholders in the prompt must be filled with **our** limits in [[safety/risk-limits]] (0.5% risk, 1x exposure, R:R ≥ 1.5, 2% daily loss, max 5 open, a stop with every buy, 30-day paper).

This is not an entry signal. There is no trader bot until a strategy passes testing, and the Owner presses the buttons.

## Next

Keep the process residue; do not treat the prompt as a strategy that produces P&L.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
