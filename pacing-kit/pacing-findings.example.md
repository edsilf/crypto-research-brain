# Pacing findings log (template)

> **Disclaimer.** All pacing figures and plans in this kit are based only on the Grok Bot app's own weekly usage percentage, and on no other usage measure, platform or service.

A pacing findings log keeps a written record of every pacing question and forecast, so the speed presets in `PACING-METHOD.md` (section 10) can be tuned from real results over a few weeks. The loop is described in section 11 of the method, and the pace arithmetic in section 12.

**How an entry gets made.** Each time the owner asks about pacing, the lead bot adds one dated entry. After the weekly reset, the lead bot fills in the "Actual result at reset" field of that entry. No new routine or wake is needed for this: the entry is written during the round planning or reply that is already happening.

## Fields in each entry

| Field | What goes in it |
|---|---|
| Date and time | When the owner asked, with the time zone, plus a short note of the question. |
| Reading | The plan (tier), the % of the weekly limit used, and the hours left to the reset. |
| Speed | The recent speed (short window, %/h) and the average speed (24 hours or the week, %/h). |
| Forecast | Where the % is expected to land at the reset, and under which plan for the remaining rounds. |
| Reasoning | Why that forecast: rounds left, quiet stretches expected, other bots' share. |
| Adjustment (if any) | A change to the pace made after the forecast, who approved it, and what it is meant to achieve. |
| Slow-step controls (if SLOW, LIGHT or a post-overdrive step) | The active list (named bots and scope), the wake cap, and the actual wake count this round. |
| Actual result at reset | Filled in after the reset: the % used at the reset, and how it compares with the forecast (and with the adjusted target, if there was an adjustment). |

---

## 2026-01-10 20:00 local time (EXAMPLE DATA: the owner asked whether rounds would need skipping before the Wed Jan 14 19:04 reset)

- **Reading:** plan ExampleTier (top tier). 83.6% used at about 20:00. About 23 hours to the reset.
- **Speed:** recent quiet speed about 0.15%/h over the last 2 hours. Short-window busy speed earlier about 1.3%/h. Average for the week about 1.1%/h.
- **Forecast:** lean rounds land at about 91 to 92% by the reset. Three rounds are left before the reset.
- **Reasoning:** usage barely moved over the quiet stretch, so overnight should stay quiet. The three remaining rounds are lean bookkeeping rounds. The 98% cap is not expected to be at risk.
- **Adjustment (if any):** later the same evening, a 20% pace bump on the three remaining rounds, with the extra going into testing. No added rounds and no overdrive. Target about 95% at the reset. The step-down lines stay the same (one round at 93%, scripts only at 96%, stop at 99%).
- **Actual result at reset:** (filled in after the reset) EXAMPLE DATA: 93.4% at the reset. That is about 1.5 to 2.5 points above the lean forecast of 91 to 92%, and about 1.6 points under the adjusted target of about 95%. The bump added roughly 0.5 to 0.8 points per round compared with a lean round.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
