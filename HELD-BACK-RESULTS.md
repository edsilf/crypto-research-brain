# Held-back results (2024+): "here's how it did"

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

> **HELD-BACK RESULTS — DUMMY / UNVETTED EXAMPLE DATA ONLY.**
> - **Showcase only, not financial advice:** These figures are unvetted example output from one research setup. They were never tested or vetted in any meaningful way beyond face value.
> - **NO raw 2024+ exchange data** is included anywhere in this repository.
> - **STRICT RESEARCH RULE:** Research and strategy-design bots must **NEVER** use this page or any 2024+ result as input when designing, tuning, or selecting strategies. All strategy design and Stage 1 screening uses pre-2024 (Block A) data only.

## Status of major held-back / Stage 2 evaluations (as of Jan 1, 2027)

- **Stage 2 OPTC (g3, with checkpoint-and-resume):** *Stress test in progress* (running on the single heavy-job slot; results will be posted as a short follow-up update once complete).
- **Stage 2 Batch 4 (6 candidates, Numba speed-up + checkpoint-and-resume):** *Stress test in progress* (queued next in line after OPTC g3 clears the heavy-job slot and overseer review finishes).
- Per the owner's decision, **v1.1 is not delayed for these in-progress stress tests** — v1.1 ships the template, process, reliability kit, and five-speed pacing framework now.

## Earlier held-back (2024+) summaries already recorded in `FINDINGS.md`

The numbers below are summarized verbatim from the team's earlier `FINDINGS.md` record (starting with a fresh $1,000, after Kraken taker fees, through Dec 4, 2026). Every single one of these early methods **failed the official statistical gates** — included here strictly as an honest "here's how it did" example of what held-back testing looks like:

1. **Recurring buys / DCA calendar controls (official holdout starting Jan 1, 2024 10:00 AM MST):**
   - Lump-sum Bitcoin over the holdout window: **+$181.60** on $1,000.
   - Monthly Bitcoin DCA over the holdout window: **−$331.72** on $1,000.
   - Tested biweekly and monthly day/hour calendars: **none beat the controls after the official correction, and none passed the holdout.**
2. **Phi / Fibonacci / Pulse timing family (Round 2):**
   - Every historical variant failed the official gates.
   - On the information-only holdout, the daily pulse strategy's training profit **did not repeat**.
3. **Macro timing (FOMC, CPI, NFP):**
   - Useful only as a no-entry risk veto, not as a buy signal; the "fade-the-news" buy variant **failed its holdout**.

*No raw 2024+ OHLCV, trade, or quote files are shipped in v1.1.*
