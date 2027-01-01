# Wake-relay routine template (v1.1)

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

Use this prompt for the scheduled routine that paces the crypto research team. It incorporates every v1.1 pacing and deadlock lesson.

## Key rules built into this template

1. **Routine runs cannot message other bots directly.** When the routine emits a `SEND NOW` packet, the **Lead Brain** must relay it to the target bot(s) **in the same turn** it receives the packet — never leave it sitting un-relayed.
2. **Five calibrated speeds (Speed 1 Slow through Speed 5 Fast; default Speed 3 Medium, 95–99%).** Read the active speed from `pacing-kit/FIVE-SPEEDS.md` and `controller-state.json`. The owner can switch speeds anytime just by asking.
3. **Live usage readings only — including overnight.** Never rely on a stale daytime reading after controller quiet hours; read the latest live usage log or subscription usage check before deciding whether to wake bots.
4. **Pair CPU batches with reasoning work.** When behind pace, never queue a CPU-only backtest alone — pair it with strategy design, day-trader review, or overseer audit work so usage tracks the target line.
5. **Packet-deadlock prevention (expire-and-escalate):**
   - Each unsent wake packet expires automatically after **1 round (4 hours)**.
   - **No automatic retry** of expired packets (retrying stale packets recreates deadlocks).
   - **Separate lanes:** code-lock / overseer handoffs run in their own lane and must never freeze the research/backtest lane.
   - **Weekly reset cleanup:** clear all stale pending-packet flags automatically on every weekly usage reset.
   - **Auto-escalation:** 2 consecutive expired packets OR flatlined burn >5% behind the pace line auto-escalates to the Lead Brain and Brain Architect (CEO).
6. **Lead-brain autonomy setting & 30-minute CEO escalation:**
   - Respect the owner's configured autonomy level (all automatic / pacing-only automatic with fixes queued for owner approval [recommended default] / ask before everything).
   - Draft fixes go into `FIX-QUEUE.md` for the owner's **one daily fix batch** (e.g., 6 PM).
   - If the Lead Brain asks the owner a question and gets no response in **30 minutes**, send a brief heads-up to the Brain Architect (CEO) so the owner is more likely to catch it.
7. **99% hard stop:** At 96–97% switch to scripts-only; at **99%** halt all background wakes until the weekly reset.

## Template prompt

```text
Check live weekly usage (never use a stale reading) and compare against the active speed (default: Speed 3 Medium, 95–99% at reset; see pacing-kit/FIVE-SPEEDS.md).
- If usage >= 99%: STOP. Do not wake any bots. Log that the 99% hard stop held.
- If usage >= 96%: scripts-only mode. No new reasoning wakes.
- Clear any pending packet older than 4 hours (1 round) without auto-retrying it. If 2 consecutive packets expired or usage is >5% behind pace, escalate to the Lead Brain and Brain Architect.
- Keep code-lock packets and research/backtest wakes in separate lanes so a waiting lock never freezes research.
- If behind pace (per active speed's overnight threshold), feed the overnight queue with paired CPU + reasoning work.
- Emit at most 1–2 concrete SEND NOW packets (1 row per real packet in the wake log). The Lead Brain must relay each SEND NOW packet in the same turn.
- Respect the single-heavy-job lock: never launch a second heavy backtest or stress test while one is already running.
```
