# Pacing method: sharing a weekly usage limit across a team of AI bots

> **v1.1 update:** The earlier three-tier (Light / Normal / Push) preset has been replaced by **five calibrated speeds** — Slow (~25–40%), Medium Slow (~65–80%), Medium (~95–99%, default), Medium Fast (~96–99%), and Fast (~97–99%) — all under the 99% hard stop. See `pacing-kit/FIVE-SPEEDS.md`.


This is a generic, plain-English guide to pacing a team of AI bots against one shared weekly usage limit. It comes with a small speed log and a speed calculator (see `README.md` in this folder).

> **Disclaimer.** All pacing figures and plans in this kit are based only on the Grok Bot app's own weekly usage percentage, and on no other usage measure, platform or service.

**About the numbers.** Every threshold, round count and per-session cost in this guide is an **estimate measured on one setup in Dec 2026**. Each user should recalibrate them on their own setup (see section 9, "How to calibrate"). Treat them as starting defaults, not fixed rules.

**Roles used here**

- **The owner**: the person who pays for the plan and approves changes to pacing.
- **The lead bot**: the bot that plans rounds, reads the speed log and sends pacing suggestions upward.
- **The CEO/architect bot**: the bot that decides pacing between reviews with the owner.
- **The research team**: the bots that do the main work, here called the **testing bot**, the **research bot**, the **reviewing overseer** and the **technician**.
- **Other bots**: any bots outside the research team that share the same weekly limit, plus the owner's own chats.

---

## 1. The weekly window and reset

- The usage limit is one pool that resets once a week, at a fixed weekday and time. In the source setup the reset falls on a Wednesday evening, local time. Use your own plan's reset day and time.
- One window runs from one reset to the next: 168 hours, 7 days.
- Everything on the plan draws from the same pool: the research team, the other bots, scheduled routines and the owner's chats. When the pool is empty, everything stops.
- A plan upgrade or downgrade inside a window can reset the counter. Readings taken before and after such a change are percent of different limits, so they are not compared directly (see section 8).
- **Scripts use no bot usage.** Loops, collectors, loggers, paper-tracking jobs and cron jobs keep running at every pacing level. Only bot turns count toward the limit.

## 2. The stop rule, cap and step-downs (editable defaults)

The aim is to climb evenly from 0% at the reset to the **end-of-week cap** at the next reset, leaving a small margin under the **hard stop**.

| Setting | Default | Meaning |
|---|---|---|
| Hard stop | 99% | All bots stop. The last 1% is kept so the owner, the lead bot and the CEO/architect bot can still talk. |
| End-of-week cap, normal weeks | 98% | Target at the next reset. Leaves 1 point under the hard stop. |
| Drop to 1 round a day, normal weeks | 92% | Step-down when running ahead of the plan line. |
| Scripts only, normal weeks | 95% | Step-down when well ahead of the plan line. |
| End-of-week cap, a switch in the middle of a window | 98% | Same cap when a new pacing plan starts partway through a window. |
| Drop to 1 round a day, switch in the middle of a window | 93% | Looser step-down for a window that has already used part of its budget. |
| Scripts only, switch in the middle of a window | 96% | Looser step-down for the same case. |
| Usage alert to the owner | 90% | One notice at 90%, not at lower marks. |

**Daily and hourly budget for a 98% cap**

- 98 points over 168 hours = **14.0 points a day = 0.58 points an hour**.
- **Day and night split**: daytime (for example 7 AM to 11 PM, 16 hours) gets 0.70 %/h, which is 11.2 points. Overnight (11 PM to 7 AM, 8 hours) gets 0.35 %/h, which is 2.8 points. Daytime is twice overnight.

**Checkpoints (the "plan line")**

| Time after reset | Target % |
|---|---|
| +12 h | 7 |
| +24 h (day 1) | 14 |
| +48 h (day 2) | 28 |
| +72 h (day 3) | 42 |
| +96 h (day 4) | 56 |
| +120 h (day 5) | 70 |
| +144 h (day 6) | 84 |
| +168 h (day 7, reset) | 98 |

- **Surplus = plan line minus actual reading.** A positive surplus is room to spend. A negative surplus (running ahead of the line) is overspend.
- Status bands: green is within 3 points of the line, amber is 3 to 6 points off, red is more than 6 points off in either direction.
- Check the reading at each round and whenever the usage guard records one.
- Only the owner, the lead bot and the CEO/architect bot change a pacing level. An automatic guard may propose a change, but it does not decide.

**Fast lane (overdrive)**

- Overdrive means running every bot at full speed. On the top tier it was measured at about **17 points an hour**, so one hour of it equals about 29 hours of the 0.58 %/h even budget.
- On the top tier it is allowed only when the surplus is at least 6 points, one burst at a time, at most 30 minutes, and it stops when the surplus falls to 2. Never in the last 24 hours before the reset unless usage is below 70%, and always end it at least 2 points under the line.
- On the middle tier, full overdrive would cost about 56 points an hour of that tier's limit, so it is never allowed there. On the entry tier it is never allowed.
- In the source setup's switch to a new pacing plan partway through a window, overdrive was off until the next reset.

**Leftover on reset day**: if the team is 5 or more points under the line at the day-6 checkpoint, a queue of cleared tests may be released as a burst on the last evening and the reset day, still stopping at 97%.

## 3. Round schedules

A **round** is one scheduled block of work: the bots in the round do one block each, write their results, and go idle. There are no wake-ups between rounds.

| Tier | Rounds | Times (local) | Overnight |
|---|---|---|---|
| Ultra (top) | 4 a day, 28 a week | 8 AM, 12 PM, 4 PM, 8 PM | none |
| Super (middle) | 1 a day, 7 a week | 8 AM | none |
| Premium (entry) | about 1 single-bot session a week | the day after the reset, 8 AM | none |

Lessons from the measured paces (estimates):

- **Skipping a round is not a throttle by itself.** In one stretch where scheduled wake-ups were skipped, usage still climbed from owner chats and from bots' own loops and scheduled automations.
- **Restarting the whole team at once is expensive.** Two full-team restarts burned about 15 to 19 points an hour.
- **Long chat histories make each turn cost more.** The same "full team" mode got dearer through the week. This was not isolated by a test.
- **The quietest working pace measured** was about 0.16 %/h with two check-ins a day on the top tier.

## 4. Testing-weighted round mix

The total budget of a round stays the same, but more of it goes to actual testing.

- The **testing bot** and the **research bot** get the bulk of every round.
- The **reviewing overseer** reviews once a day, as one combined batch at the evening (8 PM) round. It is woken right away only for something that would change a pass or a fail.
- The **lead bot** keeps its part short: a short summary, not a full review.
- The **technician** joins only some rounds (for example 8 AM and 4 PM on the top tier, every other day on the middle tier).
- Extra research bots and reserve overseers are paused, and woken only for real-money, go-live or tie-break items.
- No extra rounds and no overdrive come with this mix.

## 5. Using the speed log

**The log.** A usage guard appends one reading every 30 minutes to `usage-log.csv`:

```
timestamp_iso,percent,reset_iso,plan
```

**The calculator.** `python3 usage_speeds.py` prints the latest reading, then the burn speed over the last 3 hours, 12 hours, 24 hours and the whole week, and how long 0 to 100% would take at each speed. It only compares readings from the same weekly window (same `reset_iso`).

**Optional log columns and extra outputs (added Dec 2026).** The log can carry three optional columns after `plan`: `round` (the work round a reading belongs to), `event` (a tag such as round-start, round-end, hold or chat) and `tier`. Logs with only the four original columns still work, and the plain `add <percent> <reset_iso> <plan>` call is unchanged. The optional fields are added with flags, for example `usage_speeds.py add 27.0 2026-01-14T19:04-07:00 Ultra --round 8am`. The calculator now also:

- uses a **robust slope** (Theil-Sen: the median of all pairwise slopes between readings) as the speed, and shows the first-to-last endpoint slope next to it for comparison;
- prints, for each window, the **hours and number of readings it really covers**, and flags it **SHORTER THAN LABEL** when it covers less than 90% of its label (for example a "last 24h" window built from 4 hours of readings);
- keeps every reading in the window, so a **drop** in the percentage is listed instead of filtered out;
- prints the time until the **98% cap** as well as until 100%;
- prints a **cost-per-round table**: for each round named in the `round` column, the reading just before the round and the reading just after it, and the points used between them.

**Daily per-seat share.** `brain_share.py daily <brain_pct> <ceo_pct> <other_pct> [note]` appends a dated share row, but only one per local calendar day unless `--force` is given. The older `brain_share.py add ...` call is unchanged. Over a few days the dated rows show whether the brain's share of usage is drifting.

**Compare real speed with the plan**

1. Find the planned speed. For a 98% cap it is 0.58 %/h overall, 0.70 %/h daytime and 0.35 %/h overnight.
2. Read the real speeds. The **3-hour** speed shows what the team is doing right now. The **24-hour** and **week** speeds show the trend.
3. Work out the surplus at the current checkpoint: plan line minus the latest reading.
4. Project the end of the week: latest % + (real speed %/h x hours left until the reset). Compare it with the cap.

**Adjust**

- If the projection is **above the cap**, move down the throttle ladder for your tier (section 6): drop a round, pause non-essential bots, or go to scripts only.
- If the projection is **well below the cap** (5 or more points under the line on the top tier, 8 or more on the lower tiers), add one round or release one queued heavy job. Do not catch up faster than the daytime 0.70 %/h.
- If the real speed and the plan agree, leave the schedule alone.

**Keep the speed check free.** The check should cost no extra usage: no new routine, wake or separate check. The lead bot only glances at the calculator output while planning rounds it is already planning, and folds any pacing suggestion into a message it was already sending. The lead bot suggests; the CEO/architect bot decides the pacing; anything that needs the owner's approval goes to the owner.

**Pace history.** At each weekly reset, the week's overall speed and the time a full 0 to 100% would take are added to a pace history, so later plans use real data.

## 6. The three tier plans (generic default templates)

Tier sizes relative to the plan's base "Plus" tier, from the plan's public list pages at the time of writing:

| Tier | Usage multiple (of Plus) | Ratio to Ultra |
|---|---|---|
| Premium (entry) | 4x | 1 / 12.5 |
| Super (middle) | 15x | 1 / 3.33 |
| Ultra (top) | 50x | 1 |

- Ultra's weekly limit is about 3.3 to 3.5 times Super's. The plans use 3.33 (the list figure); a measured cross-check gave about 3.5.
- Ultra is about 12.5 times Premium (Super about 3.75 times Premium). One list page reportedly gives 12x and 3.5x, which is within 4%.
- **Converting costs between tiers**: a cost of X Ultra points is about X x 3.33 Super points, or about X x 12.5 Premium points.

**Measured cost estimates (in Ultra points, one setup, Dec 2026)**

| Item | Ultra points |
|---|---|
| One lean full research round (testing bot, research bot, reviewing overseer, lead bot summary) | about 2.6 |
| One single-bot session (testing bot alone) | about 0.65 to 0.7 |
| Single-bot session plus the lead bot's short summary | about 0.7 to 0.8 (about 9 to 10 Premium points) |
| Overdrive, all bots | about 17 per hour |
| Other bots and owner chats, baseline | about 0.24 per hour (about 3 per day) |
| The 30-minute usage guard routine | not meaningful (routines about 1% of total usage) |

### 6a. Ultra plan (top tier)

Budget per day, Ultra points: research team rounds **about 10.4** (4 rounds x 2.6), other bots and owner chats **about 3.0**, reserve **0.6**. Total 14.0.

| Level | When | Who runs | Cadence |
|---|---|---|---|
| Rounds (default) | 8 AM, 12 PM, 4 PM, 8 PM | Testing bot and research bot (bulk of each round), reviewing overseer's batch at 8 PM, lead bot's short summary. Technician only at 8 AM and 4 PM. Extra bots only for real-money, go-live or tie-break items | 4 rounds a day, one block each, then idle; no between-round wakes |
| Other bots | any time | CEO/architect bot, other bots, owner chats; public-release work in batches of at most 1.0 point | as needed |
| Reserve | any time | Owner chats with the lead bot and CEO/architect bot after 98% | n/a |
| Fast lane | surplus 6+ only | Testing bot plus research bot; one burst of up to 30 min costs up to about 8 points | on demand, from surplus only |

Throttle ladder if ahead of the line:

- **+3 to +6 points**: drop the 12 PM round; extra bots and the technician off unless needed; no direct wakes between rounds.
- **+6 to +10**: two rounds a day (8 AM and 4 PM); testing bot and reviewing overseer only; research bot only on the lead bot's request.
- **+10 to +15**: one round a day (8 AM); other bots answer the owner only.
- **Above +15, or at 97%**: everything idle except scripts. Resume at the next checkpoint where the line catches up.

If behind the line by 5 or more points: add a round (research bot plus testing bot) or release a queued heavy job; do not catch up faster than 0.70 %/h in the daytime.

Expected result (estimate): 4 x 2.6 + 3.0 = 13.4 a day, about 94% at the end of the week, about 98% if the reserve is used.

**Step-downs by absolute level** (used when switching to this plan partway through a window): before the next reset, 1 round at 93% and scripts only at 96%, cap 98%. Normal weeks: 1 round at 92% and scripts only at 95%.

### 6b. Super plan (middle tier)

Super's limit is about 1/3.33 of Ultra's, so the same percent budget buys about 30% of the work. Budget 14.0 Super points a day = about 4.2 Ultra-equivalent points a day.

Budget per day, Super points: research team **about 8.6** (one full round is about 2.6 Ultra points = about 8.7 Super points), other bots and owner chats **about 4.5**, reserve **0.9**. Total 14.0.

| Level | When | Who runs | Cadence |
|---|---|---|---|
| Round (default) | 8 AM only | Testing bot, research bot, reviewing overseer, lead bot summary. Technician every other day. Extra bots paused, woken only for real-money items | 1 round a day; no between-round wakes |
| Other bots | any time | On request only; public-release work only in one batch day a week | as needed, in batches |
| Reserve | any time | Owner chats with the lead bot and CEO/architect bot after 98% | n/a |
| Fast lane | not offered by default | A single-bot sprint (about 2.3 Super points) only when the surplus is 8 or more points. Full overdrive is never allowed | on demand |

Throttle ladder if ahead of the line: **+3**: skip the technician and non-essential other-bot work. **+6**: round every other day. **+10**: lead bot summary only. **At 97%**: scripts only.

Evidence for this size: on the middle tier, 3 check-ins a day ran about 45 Super points a day (about 3 times the budget) and reached 99% in about 64 hours. A one-round day is about a third of that.

### 6c. Premium plan (entry tier)

No Premium readings exist. Every Premium figure is an Ultra figure divided by the tier ratio, so all of it is an estimate.

**What fits on Premium**

- Weekly budget: 98 Premium points over 168 hours = 14.0 a day = 0.58 an hour, with the same checkpoints.
- One lean full research round is about 2.6 Ultra points = **about 32.5 Premium points**, about 2.3 days of the daily budget. Three full rounds would use the whole week (about 97.5 points).
- So a full round does not fit as a regular event. A **single-bot session** (testing bot alone, about 8 to 9 Premium points, plus the lead bot's short summary, about 1 point) is about **9 to 10 Premium points**.
- The measured other-bot baseline (about 0.24 Ultra points an hour) is about 2.9 Premium points an hour, about 70 Premium points a day. That is about 5 times Premium's daily budget, so other bots and owner chats have to be cut hard.

**Budget per week, Premium points**

| Use | Per week | Per day (average) |
|---|---|---|
| One research single-bot session: testing bot alone, lead bot summary, one 8 AM slot the day after the reset | 9 to 10 | about 1.4 |
| Everything else: other bots and owner chats, as few turns as possible | about 35 to 42 | about 5 to 6 |
| Reserve (including a second single-bot session if the first half of the week runs under the line) | about 46 to 54 | about 7 |
| **Total** | **98** | **14.0** |

The reserve is large on purpose: it absorbs owner chats and lets unused budget go to the research session. It is not spare spending.

**Schedule**

- **Scripts**: always on, every day. They use no bot usage.
- **One single-bot session a week**: the day after the reset, 8 AM. The testing bot runs one block from its backlog, writes one summary file and stops. The lead bot reads the file and sends the owner one short summary. The reviewing overseer reviews only if asked, inside the same session.
- **Optional second single-bot session** (four days after the reset, 8 AM): only if the reading at the day-3 checkpoint (target 42%) is at least 8 points under the line. Otherwise skip.
- **Research bot, extra research bots, technician, overseers**: no scheduled wakes. Woken only when the owner asks, and each wake comes out of the reserve.
- **Other bots**: answer the owner only. Publishing work waits for a batched day, or is not done on this tier.
- **Overdrive and fast lane**: never. The only extra is the optional second session.

**If ahead of the line**

- **+3 to +6 points**: drop the optional second session; other bots answer only the owner, in short replies.
- **+6 to +10**: drop the next scheduled session; the owner is told which chats cost most.
- **+10 or more, or at 97%**: everything idle except scripts until the line catches up at a later checkpoint.

**If behind the line by 8 or more points**: a second single-bot session may be added, one at a time, and only up to the reserve.

### 6d. Tiers at a glance

| Tier | Usage multiple (of Plus) | Research rounds per week | Overdrive allowed? |
|---|---|---|---|
| Premium (entry) | 4x | about 1 single-bot session; 0 full rounds | No |
| Super (middle) | 15x | 7 full rounds (1 a day at 8 AM) | No; only a single-bot sprint, and only when 8 or more points under the line |
| Ultra (top) | 50x | 28 full rounds (4 a day: 8 AM, 12 PM, 4 PM, 8 PM) | Yes, only when 6 or more points under the line, one burst of up to 30 min |

## 7. Honest limits

- No entry-tier readings exist. Its session costs and other-bot baseline are converted from top-tier measurements and could be off by about 20%.
- Long chat histories make each turn cost more, so the real session cost may be higher than estimated.
- Some mid-week readings in the source data were sparse, so a few pace stretches are averages over many hours.

## 8. Plan changes inside a window

- If the plan is upgraded or downgraded inside a weekly window, the counter can reset to about 0%.
- Readings before the change are percent of the old tier's limit; readings after are percent of the new tier's limit.
- The speed calculator only compares readings with the same `reset_iso`. If an upgrade resets the counter but keeps the same reset time, mark the change in the log (for example with the new tier name in `plan`) and start the week window at the change.

## 9. How to calibrate

1. **Log automatically.** Have a usage guard append a reading every 30 minutes to `usage-log.csv` (see `README.md`).
2. **Run one clean week.** Start at a reset with the default plan for your tier and change nothing during the week.
3. **Record each round's cost.** Note the reading before and after each round. The difference, minus any other-bot activity, is that round's cost.
4. **Measure the other-bot baseline.** Look at stretches with no research rounds (overnight, or holds). The speed there is the baseline for other bots, routines and owner chats.
5. **Measure overdrive separately**, if you ever use it, from its start and end readings.
6. **Compare tier sizes** only from published list figures or from a clean measured week on each tier.
7. **Replace the defaults.** Update the round cost (2.6), the single-bot cost (0.7), the other-bot share (3.0 a day) and the tier ratios in section 6 with your own numbers. Keep the old values in a pace history so changes can be traced.
8. **Recheck after changes**: a new bot, longer chats, a new schedule or a plan change can all shift the costs.

## 10. Grok speed calibration presets (starting values, tune from your own log)
These presets describe how fast a team spends its weekly limit, given as the % of the limit used per hour on average across the week. The goal is to go from 0 to about 98% smoothly by the reset. The target is 98%, not 99%, because 99% is the stop line. A week is 168 hours.

**Rounds by preset and tier.** The preset speeds (%/h) are the same on every tier, because they describe how the week's limit fills up, not how much research gets done. What changes by tier is how many rounds fit. One round of work uses roughly the same amount on every tier, but it is a bigger share of a smaller weekly limit, so a lower tier runs fewer rounds for the same preset (section 6).

For Ultra and Super, full rounds a day = (preset speed x 24 hours - other-bot baseline) / cost of one full round, using the section 6 costs: one lean full round is about 2.6 top-tier points (about 8.7 middle-tier points), and the other-bot baseline is about 3 points a day on the top tier and about 4.5 on the middle tier. Where the count is above the tier's scheduled slots (4 a day on Ultra, 1 a day on Super), it is an equivalent number of standard rounds: the scheduled rounds can carry more testing, rather than new time slots being added. On Premium, a full round (about 32.5 entry-tier points) does not fit as a regular event, so the column counts single-bot sessions a week (about 9 to 10 points each), starting from the one-session-a-week plan in section 6c and scaled up by the speed ratio for the faster presets.

| Preset | Average speed | 0 to 98% takes about | When it fits | Ultra: full rounds a day | Super: full rounds a day (estimate) | Premium: single-bot sessions (estimate) |
|---|---|---|---|---|---|---|
| Smooth week | about 0.6%/h | the full week (165h) | Default. Rounds spread evenly, nothing left over at the reset. | 4 a day | 1 a day | about 1 a week, with an optional second if the week runs under the line |
| Steady push | about 0.82%/h | 5 days (120h) | A busy testing stretch, with two quieter days at the end of the week. | about 6 a day over the 5 busy days | about 1.5 to 2 a day over the 5 busy days | about 1 to 2 a week |
| Sprint | about 1.1%/h | 3.7 days (90h) | A short, heavy push. Plan a scripts-only stretch afterward. | about 9 a day over the 3.7 busy days | about 2 to 3 a day over the 3.7 busy days | about 2 a week |
| Coast | under 0.3%/h | (not reached) | Near the cap: scripts and bookkeeping only until the reset. | 0: scripts and bookkeeping only | 0: scripts and bookkeeping only | 0: scripts only |

The Ultra numbers come from one real Ultra week, and its Smooth week row (4 rounds a day) is the Ultra plan in section 6a. The Super and Premium numbers are estimates until a log on that tier exists. On the middle tier, 3 check-ins a day ran about 45 points a day (section 6b), about 3 times that tier's daily budget, so the Super Steady push and Sprint counts are upper estimates. On the entry tier, a single-bot session is about 9 to 10 points and other bots need to be kept small (section 6c), so the Premium counts are the least certain of the three.

**Math check (speed x hours):** 0.6 x 165 = 99, 0.82 x 120 = 98.4, 1.1 x 90 = 99. These are about 98. The exact speeds for 98% would be 0.59%/h over 165h, 0.82%/h over 120h and 1.09%/h over 90h; the rounded speeds land within about 1 point of 98.

How to tune: after each reset, compare the forecasts in your pacing findings log with the actual % used at the reset. Then adjust the speed numbers and your rounds-per-day so the next week ends near 98%. Section 11 describes this loop, and section 12 shows the pace arithmetic.

## 11. The pacing findings loop

The pacing findings log (`pacing-findings.example.md`) is where each pacing question, forecast and result is written down. Over a few weeks it shows how close the forecasts and presets come to what actually happens.

The loop:

1. **Log a finding each time the owner asks about pacing.** The lead bot adds one dated entry with the reading (plan, % used, hours to reset), the speed (recent and average %/h), the forecast, the reasoning, and any adjustment. It is written while the lead bot is already answering or planning rounds, so it costs no extra usage.
2. **Compare it with the actual result at the reset.** After the reset, the lead bot fills in the actual % at the reset and notes the gap: actual minus forecast, and actual minus the adjusted target if there was an adjustment. Where possible it also notes the cost per round.
3. **Adjust the speed and rounds per day.** If forecasts keep landing above the actual, the per-round cost estimate is a bit high; if they keep landing below, it is a bit low. The lead bot suggests updated preset speeds (section 10) and rounds per day for each tier, the CEO/architect bot decides, and changes the owner has reserved stay with the owner.

After a few weeks of entries, the four presets and the per-tier round counts can be replaced with values backed by the log.

## 12. How to calculate your pace

1. **Work out the needed speed** to reach the target by the reset:

   needed speed (%/h) = (target% - current%) / hours to reset

   The target is usually the end-of-week cap of 98%, or a lower aim chosen for the stretch before the reset.

2. **Compare it with the speeds `usage_speeds.py` prints** (last 3 hours, 12 hours, 24 hours and the week). The short windows show the current pace; the 24-hour and week speeds show the trend. If the current speed is below the needed speed, the pace would go up to reach the target; if it is above, the pace would come down.

3. **Scale the rounds per day by the ratio:**

   ratio = needed speed / current speed
   new rounds per day = current rounds per day x ratio

   Round to a sensible schedule, such as a whole number of rounds, or the same rounds made a bit heavier or lighter. The step-down lines in section 2 still apply: once the reading reaches the one-round line or the scripts-only line, a ratio above 1 does not add rounds back.

4. **Worked example: a 20% pace bump (EXAMPLE DATA).** All figures here are made-up example data from a January 2026 window.

   - Reading: 83.6% used, 23 hours to the reset.
   - Lean forecast for the three remaining rounds: about 91 to 92% at the reset.
   - Adjustment: a 20% pace bump on the three remaining rounds, with the extra going into testing. No added rounds.
   - Target set with the bump: about 95%.

   **Needed speed to reach 95%:** (95 - 83.6) / 23 = 11.4 / 23 = **0.50 %/h**.

   **Speed implied by the lean forecast:**
   - low end: (91 - 83.6) / 23 = 7.4 / 23 = **0.32 %/h**
   - midpoint: (91.5 - 83.6) / 23 = 7.9 / 23 = **0.34 %/h**
   - high end: (92 - 83.6) / 23 = 8.4 / 23 = **0.37 %/h**

   **Where a 20% bump on all the remaining usage lands:** the remaining points grow by 20%.
   - low end: 7.4 x 1.20 = 8.9, so 83.6 + 8.9 = **92.5%**
   - midpoint: 7.9 x 1.20 = 9.5, so 83.6 + 9.5 = **93.1%**
   - high end: 8.4 x 1.20 = 10.1, so 83.6 + 10.1 = **93.7%**

   **Where a 20% bump on the rounds only lands:** part of the remaining usage is the other-bot baseline, which the bump does not change. With a quiet baseline of about 0.15%/h, 23 hours of baseline is about 3.5 points, leaving about 4.5 points for the three rounds (midpoint). A 20% bump adds 0.2 x 4.5 = 0.9 points, so 83.6 + 3.5 + 4.5 + 0.9 = **92.4%**.

   **Check against the 95% target:** reaching 95% from the lean midpoint needs a ratio of 0.50 / 0.34 = **1.44**, about a 44% increase in the remaining pace, not 20%. A 20% bump lands around 92.4 to 93.7%, about 1.3 to 2.6 points under the 95% target. So in this example the 20% bump and the 95% target are two different aims. The findings log records which one the week actually followed, and the gap is used in the loop in section 11.

## Closed-Loop Pacing (Lead Brain standing method; the Owner, 2026-12-14 01:41 and 01:43 MT, via Brain Architect; must-ship v1.1)
The Lead Brain steers usage against a target line every round. Speed up when behind, slow down when ahead, and aim to land at about 98% of the weekly limit at reset. The 99% stop stays in force.
- Hours h = hours since the last weekly reset. Reference line (Smooth-59): 99 x h/168. Landing target: 98 x h/168.
- Gap = usage% minus the reference line, read with CheckSubscriptionUsage at every round checkpoint and logged in integrity/pacing-findings.md.
- Speed steps (starting thresholds, to be tuned from calibration-week data):
  - Gap of -5 pts or less: OVERDRIVE. Back-to-back blocks, all three Overseers in parallel, each item runs the moment it is keyed. Logged as a separate catch-up regime. Exit when gap is 0 or more.
  - Gap from -5 to -2: FAST. Parallel reviews plus one extra block per round.
  - Gap from -2 to +2: NORMAL. Standard Smooth-59 rounds.
  - Gap from +2 to +5: SLOW. Batch reviews, fewer wakes, defer non-core work.
  - Gap of +5 or more: LIGHT. Only in-flight core work finishes; no new launches. CFO and CEO stay available.
  - Last 12 hours before reset: steer to the 98% landing target and keep at least 1 pt of headroom below the 99% stop.
- Steps never relax a check: every two-key, tamper, pre-lock dry-run, date and duplicate check stays intact. Speed comes from parallel work, never from skipped checks.
- Living configuration: the thresholds, step actions and target are tuned each week from pacing-findings and EFFICIENCY-LOG. Each change is a dated, add-only entry here, with the evidence and a decisions.md row.
- Efficient use: usage goes mainly to core work (running tests, backtesting, research, cataloging data). Overhead (status chatter, duplicate checks, re-reads, idle wakes) stays lean. Each week EFFICIENCY-LOG records the estimated core-work vs overhead share. The starting goal is 80% or more core, also tuned from the data.

### Slow-step controls: active list and wake cap (must-ship v1.1; owner-approved 2026-12-14)
A speed label alone does not slow a team, because the cost comes from wakes. In the source setup, a LIGHT label still burned about 6 pts/h, because reviews bounced between bots. So every slow step (SLOW, LIGHT, and the step-down after an OVERDRIVE exit) must define two things when it starts:
1. **Active list.** The named bots allowed to run during the step, and the scope of each. Every other bot is not woken. The only exceptions are a lock, a key, or a test that is blocked; that wake is counted and logged.
2. **Wake cap.** A limit on how often bots wake each other per round. Reviews are batched: one consolidated review per item per round, covering every open point on that item, with no back-and-forth. Workers send one combined update per round, not progress notes. The lead bot routes in one batch per round instead of relaying item by item.
- Starting defaults, tuned weekly from the log: SLOW allows up to 3 active bots and about 6 wakes per round. LIGHT allows 1 to 2 active bots and about 3 wakes per round. After an OVERDRIVE exit, the team steps down through SLOW for about 1 hour before NORMAL.
- **Audit:** every round's audit line records the current step, the active list, and the wake count against the cap. Going over the cap marks the round AMBER, and the extra wakes are named.
- Exit: return to NORMAL once the gap is back inside -2 to +2. No step ever drops planned tests, locks, keys or documentation. It only removes overhead, so all planned work still finishes before reset.


## Closed-loop pacing controller — DRAFT v1.1, awaiting the Owner's approval
Status: DRAFT written by Lead Brain (Lead Brain/CFO) at Mon Dec 14, 2026 10:28 MT on the Owner's request (the Owner via Brain Architect, 10:23 MT, Dec 14, 2026). It is not in force. Until the Owner approves, the "Closed-Loop Pacing" steps and the "Slow-step controls" above stay the rules. Research only; nothing here trades or posts. The 99% hard stop and every safety check (two-key, tamper, pre-lock dry-run, date, duplicate, stop-loss, three-criteria) are unchanged and always win.

### In plain English (read this first)
- **The problem today.** The speed labels did not control the burn. NORMAL burned about 3.4 %/h and LIGHT about 6 %/h, because bots kept waking each other for small reviews (each wake costs about 1% of the week). A label is only a name; a wake budget is a real limit.
- **The fix.** Every check does the same four steps: (1) work out the burn that would land exactly at 98% by the reset; (2) nudge that number up when we are behind the line and down when we are ahead, smoothly, by how far off we are; (3) turn the result into a concrete budget: how many bots may run, how many wake-ups per round, and how many items go into one combined review; (4) compare what was actually burned with what was commanded, and cut overhead early if it runs hot.
- **What it never touches.** Tests, backtests, locks, keys, research and documentation are never slowed. Only overhead is: status pings, back-and-forth reviews, repeated summaries, duplicate reads.
- **What today looked like under this controller.** It would have flagged the 3.4 %/h burn about 20 minutes after 02:33, and the 6 %/h burn about 10 minutes after 03:46. At 73% (10:23) it commands about 0.09 %/h, which means no overhead wakes, only lock/key/blocked-test wakes, and it hands out overhead wakes again from about 6:40 PM MT today as the line catches up.
- **Open choices for the Owner:** the starting numbers in 1.2 are set from only three calibration points, so they are starting values, tuned weekly (section 6 below). One real trade-off is explained in 1.3: catching up from far behind is slower and smoother than the Dec 14 OVERDRIVE.

### 0. Terms and constants (all MT; times from the box clock)
- Week: starts Wed Dec 9 19:04 MT, resets Wed Dec 16 19:04 MT (168 h). h = hours since the reset; h_left = 168 − h.
- Line L = 99 × h / 168. Gap g = usage U − L (positive = ahead of the line, i.e. spending too fast).
- Target end 98%. Hard stop 99% (all work stops). Steady band g = 0 to +2, middle +1.
- B = overhead-free baseline burn of everything outside the crypto team and routines: about 0.15 %/h (usage-pace-log.csv non_crypto_usage_pct rose 5.70 to 15.29 from Dec 10 08:13 to Dec 13 20:19, about 0.11 %/h; section 12 of this file uses 0.15). Starting value.
- w = cost per wake, about 1.0% of the week (pacing-findings, CALIBRATION FINDING #3; an estimate, not an isolated measurement).
- Overdrive ceiling = 8.8 %/h (measured 01:41 to 02:33 Dec 14: 55.3% to 62.9% in 0.87 h). The older "about 17 %/h" overdrive figure in section 2 of this file is from an earlier week/setup; this controller uses the newer 8.8.
- Readings must come from the usage tool with one decimal (for example 69.9), not rounded owner-reported integers: a one-point rounding on a 30-minute window is a ±2 %/h error.

### 1. The calculation, every check
**1.1 Base burn.** b0 = (98 − U) / h_left. If followed exactly, usage lands at 98% at the reset.

**1.2 Smooth gap multiplier.** One formula, no labels, continuous at the middle of the band (g = +1):
- Ahead of the line (g ≥ +1): m = 1 − k_ahead × (g − 1), with k_ahead = 0.25.
- Behind the line (g < +1): m = 1 + k_behind × (1 − g), with k_behind = 1.0.
- Clamp: m_min = 0.2, m_max = 6.0. In the last 12 hours before the reset, m_max = 1.0 (steer to the 98% landing, no catch-up bursts).
- Commanded burn c = min(8.8, m × b0). If U ≥ 98, c = 0 (scripts and locks/keys only). At U ≥ 99 everything stops, whatever c says.
- Why these numbers:
  - m = 1 at g = +1, the middle of the Owner's 0 to +2 band. Across the band m runs from 2.0 (g = 0) down to 0.75 (g = +2): gentle.
  - k_ahead = 0.25: m reaches m_min at g = +4.2, so the controller is at "essentially paused" before the old LIGHT line (+5). A smaller k (0.15) was tested on the Dec 14 numbers and took about 3 h longer to return to +2.
  - k_behind = 1.0: m reaches m_max at g = −4, close to the old OVERDRIVE line (−5), so a deep deficit commands about 6 times the base burn, and the command falls away smoothly as the gap closes.
  - m_min = 0.2 and not 0: even a hard pause still needs the Lead Technician's lock/key/test path to stay open.
  - m_max = 6.0 and the 8.8 ceiling: never command more than the team has been measured to burn.
- Labels (OVERDRIVE, FAST, NORMAL, SLOW, LIGHT) become display only. They may be printed next to c for readability but never decide anything.

**1.3 Trade-off the Owner should know.** Replayed from the 01:41 reading (55.3%, gap −5.2), the controller would command about 3.9 %/h at the start, reach gap −2 at about 02:52 and the line at about 04:44, and peak about +0.9 ahead. The real OVERDRIVE reached the line at about 02:20 but then overshot: NORMAL at 3.4 %/h and LIGHT at 6 %/h pushed the gap to +8 by 04:16. The controller is about 2 hours slower to catch up and avoids the overshoot. If the Owner wants a faster catch-up, raise k_behind (1.5 with m_max 8 reaches the line at about 03:44, peak +1.0). Replays assume the commanded burn is delivered exactly.

### 2. From commanded burn to concrete actions
Round length R = 4 h (the Smooth-59 rounds: 8 AM, 12 PM, 4 PM, 8 PM). The budget is a rolling rate, so it is also valid between rounds.
- Wake budget per hour = max(0, c − B) / w. Per round = that × R. Fractions carry forward within the day.
- Active bots n = clamp(ceil(wakes per round / 2), 1, 8). Two wakes per active bot per round matches the old defaults (SLOW 3 bots about 6 wakes; LIGHT 1 to 2 bots about 3 wakes).
- Review slots per round = max(1, floor(wakes per round / 2)). A review costs about 2 wakes (request and verdict). Items per combined review = ceil(open review items / slots). The last column assumes 8 open items, like the Dec 14 queue; change it with the real queue.
- Active-bot order: Lead Technician first (it holds the lock/key/test path), then the bot that owns the item at the front of the READY queue, then Lead Brain (keys), then Overseers, then the researchers and the Backtester.

| Commanded burn c (%/h) | Overhead wakes per hour | Wakes per 4 h round | Active bots | Review slots per round | Items per combined review (8 open) | Plain meaning |
|---|---|---|---|---|---|---|
| 0.15 or less | 0 | 0 | 1 (Lead Technician) | 1 (locks only) | 8 | Hard pause: only lock, key or blocked-test wakes |
| 0.30 | 0.15 | 0.6 | 1 | 1 | 8 | Same, plus one extra wake every other round |
| 0.45 | 0.30 | 1.2 | 1 | 1 | 8 | One round-end batch |
| 0.60 | 0.45 | 1.8 | 1 | 1 | 8 | Line pace (0.59), one batch per round |
| 0.90 | 0.75 | 3.0 | 2 | 1 | 8 | |
| 1.20 | 1.05 | 4.2 | 3 | 2 | 4 | About the old SLOW cap |
| 1.50 | 1.35 | 5.4 | 3 | 2 | 4 | |
| 2.00 | 1.85 | 7.4 | 4 | 3 | 3 | |
| 3.00 | 2.85 | 11.4 | 6 | 5 | 2 | |
| 4.00 | 3.85 | 15.4 | 8 | 7 | 2 | Deep catch-up (about 45% of overdrive) |
| 6.00 | 5.85 | 23.4 | 8 | 11 | 1 | |
| 8.80 | 8.65 | 34.6 | 8 | 17 | 1 | Measured overdrive ceiling; never exceeded |

Rules that go with the table:
- A budget is a ceiling on overhead wakes, not a target to spend. Unspent wakes are not saved beyond the day.
- Wakes for a lock, a key or a blocked test are always allowed. They are counted and logged but not cut.
- The old defaults (LIGHT about 3 wakes per round, about 0.9 %/h; SLOW about 6 wakes, about 1.65 %/h) are above what the controller commands when far ahead. At 73% the commanded burn is about 0.09 %/h, so a "LIGHT cap of 3 wakes" would still be about 10 times too much.
- Every round's audit line logs: c, wake budget, wakes used, active list, and the measured burn (section 4).
- Feasibility check each round: add up the estimated usage of the remaining queued core work (locks, keys, tests, backtests, research, documentation). If it is more than 98 − U minus a 2-point reserve, do not drop work: tell Brain Architect and the Owner with the numbers so they decide.

### 3. How often to check, and how not to flip-flop
**Cadence (CheckSubscriptionUsage reading):**
- Every 10 min when −2 < g < +4 (near or just ahead of the band), and for 1 hour after any OVERDRIVE-style exit (c falling from above 3 to below 1.5) or any move of 2 or more points between two checks.
- Every 30 min when g is between −5 and −2, or between +4 and +6.
- Every 60 min when g is below −5 or above +6 (the 10:23 reading, g = +7.4, is in this zone).
- In the last 12 hours before the reset, never slower than every 30 min; every 10 min if U is within 3 points of the 99% stop.
- Cost caveat: a 10-minute check is 6 checks an hour. If each check costs a bot turn (about 1%), it would burn 6 %/h on its own. So 10-minute checks are allowed only if a script or the existing usage-guard routine can read the percent without a bot turn. That is not verified here. If only bot-turn readings exist, the cadence floor is 30 minutes and the check is counted as overhead.

**Hysteresis (no label flicker, no flip-flop):**
1. Dead band: the applied multiplier changes only if the new m differs from the applied m by 0.10 or more.
2. Slowing down is immediate (one reading) and may move all the way down. Speeding up needs two consecutive readings at least 10 minutes apart that both ask for it, and may raise m by at most 0.5 per check. This is aimed at the Dec 14 02:33 lesson: at 8.8 %/h the gap crosses 5 points in 35 minutes, so the exit from a catch-up must be a ramp, not a switch.
3. After a slow-down, no speed-up for 30 minutes unless g < −2.
4. Look-ahead for slowing only: g_eff = g + 0.5 h × (measured burn − 0.59). Use the larger of g and g_eff when slowing, so the controller starts easing before it reaches the line.

### 4. Burn tracking between checks (measured vs commanded)
Measured burn = (U_now − U_then) / elapsed hours, over the last 20 min or more.
**Overshoot flag if either holds:**
- A: measured burn over 20 min or more is above 1.5 × c + 0.3 %/h (the +0.3 covers the 0.1-point reading step).
- B (fast): a rise of 0.8 point or more within 10 minutes (4.8 %/h or more) while c is under 3.
**Automatic response, in this order, all overhead only:**
1. Cut overhead wakes: halve the round's remaining wake budget and hold relays to the next round-end batch.
2. If the next window still flags: freeze back-and-forth reviews (one combined review per item at round end only) and shrink the active list to the Lead Technician plus whoever holds a lock or key.
3. If it still flags after a further 30 minutes: hard-pause list as at 04:16 and tell Brain Architect once with the numbers.
If the burn is coming from core work (a test or backtest the plan needs), the flag is logged as a CORE OVERRUN, nothing is throttled, and the feasibility check in section 2 is re-run.

**Today's cases (readings from pacing-findings; the Owner's integer readings 67 and 70 are used as written):**
- 02:33 to 03:46, "NORMAL": c at 02:33 was 0.42 %/h (flag level 0.93). Measured 3.4 %/h. Flag A would fire at the 02:53 check (about 64.0%), 53 minutes before the 03:46 step-down. Burn from 02:53 to 03:46 was about 3.0 points; at the flagged-then-cut rate of about 0.4 %/h it would have been about 0.4, so up to about 2.6 points saved (estimate, if the response worked).
- 03:46 to 04:16, "LIGHT": c was 0.10 %/h (flag level 0.45). Measured about 6 %/h (3 points in 30 min; 5.8 using the tool's 69.9). Flag B would fire at the 03:56 check (about 1 point in 10 min), 20 minutes before the hard pause. Up to about 2 of the 3 points were avoidable.
- 04:16 to 06:54, hard pause: c was 0.09 %/h, but the measured burn was 0.9 to 0.95 %/h (70.0 or 69.9 to 72.4 in 2.63 h), about 10 times the command. Flag A would fire at about 04:36 to 04:46 (0.3 points in 20 minutes is near the 0.1-point reading step, so it may need a 30-minute window) and ask whether the burn is core work (CORE OVERRUN) or leaking overhead. The files do not say which; this draft does not guess.

### 5. Core first, and the efficiency line
- **Never throttled (core):** tests, backtests, E11/G10 runs, locks, keys, research, cataloging, documentation, tamper/date/duplicate checks.
- **Throttled (overhead):** status pings, back-and-forth reviews beyond one combined review per item per round, repeated summaries, duplicate reads, idle wakes, relays item by item.
- Per-round efficiency line, appended at the bottom of integrity/pacing-findings.md (never mid-file) and rolled into crypto/efficiency/EFFICIENCY-LOG.md each week. Format only; no real value for today has been recorded yet:
  - EFF <date time MT> | c <x.xx> | wakes core <a> / overhead <b> / allowed <W> | est. points core <p> / overhead <q> | core share <p/(p+q)>% | flags <none/A/B>
- Estimate points by the usage report's per-bot shares when available; otherwise wakes × w. Mark which method was used.
- Goal: 80% or more core, measured weekly in EFFICIENCY-LOG, as already set on Dec 14 01:44. Reported to the Owner weekly in one line.

### 6. Weekly self-tune (after each reset)
After the reset (next: Wed Dec 16 19:04 MT), the Lead Brain refits these from the week's pacing-findings, usage-pace-log.csv and EFFICIENCY-LOG:
1. **Cost per wake w:** least-squares of usage points per round against logged wakes per round; needs 15 or more rounds with 0.1-point readings. Otherwise keep the old value and say why.
2. **Baseline B:** slope of non_crypto_usage_pct on the quiet stretches.
3. **k_ahead, k_behind, m_min, m_max:** replay the week's readings through the controller and pick the values that minimise the time spent outside −2 to +4 and the number of overshoot flags, among k_ahead 0.15 to 0.40 and k_behind 0.5 to 1.5.
4. **Cadence and flag thresholds:** keep the 10-minute cadence only if the flags caught real overshoots; loosen the 1.5× and 0.8-point levels if more than a third of flags were false alarms.
- A parameter moves by no more than 25% in one week. A bigger change, or any change to the 98% target, the 99% stop or the safety checks, needs the Owner's approval.
- Each refit is logged as old value, new value, evidence and reason: a bottom-appended dated entry in integrity/pacing-findings.md, an add-only entry in this file, and a decisions.md entry (what, why, who, approval).
- Dec 14 gives only three calibration points (plus one hard-pause stretch), all from a mixed overdrive week, so every number in sections 1 to 4 is a starting value and not a fit.

### 7. Worked examples (Dec 14, 2026; week h from Dec 9 19:04 MT; parameters of section 1.2; B = 0.15, w = 1.0)
**Calibration point #1: OVERDRIVE start, 01:41 (and the 02:14 reading).**
- Inputs 01:41: U 55.3, h 102.62, h_left 65.38, line 60.47, gap −5.17. Base burn 0.653 %/h. Raw m 7.17, clamped to 6.0. Commanded c = 3.92 %/h. Wake budget 3.77 per hour (15.1 per 4-h round), active bots all 8, review slots 7 (2 items per review).
- Inputs 02:14: U 60.0, h 103.17, line 60.79, gap −0.79. Base burn 0.586. m 2.79. c = 1.64 %/h; wakes 1.49 per hour; 3 bots active.
- What happened: OVERDRIVE ran about 8.8 %/h (14.2 points in 1.62 h), the gap went from −5.2 to −0.8 by 02:14 and +1.9 by 02:33. What the controller would have done: start at 3.9 %/h and ease down smoothly to 1.6 by the 02:14 reading; reach the line about 04:44 instead of between 02:15 and 02:33, with no overshoot.
**Calibration point #2: 03:46, "step down to LIGHT".**
- Inputs: U 67.0, h 104.70, h_left 63.30, line 61.70, gap +5.30. Base burn (98 − 67) / 63.30 = 0.490 %/h. Raw m −0.08, clamped to 0.2. c = 0.10 %/h. Wake budget 0 overhead wakes; active list: Lead Technician only (lock, key, blocked test).
- What happened: the label LIGHT was set, the burn went 6 %/h (70% at 04:16, gap +8.0). Controller: same list as the hard pause, started 30 minutes earlier, plus flag B at 03:56 (see section 4).
**Calibration point #3: 04:16, "LIGHT failed".**
- Inputs: U 70.0 (tool 69.9), h 105.20, h_left 62.80, line 61.99, gap +8.01. Base burn 0.446. m 0.2 (clamped). c = 0.09 %/h. Wake budget 0; Lead Technician only.
- What happened: Brain Architect and Lead Brain imposed the hard pause at 04:16 by hand (the Owner's ruling and Finding #3). Controller: the same pause comes from the formula and the slow-step list is no longer needed as a separate rule. The real hard pause still burned about 0.9 %/h until 06:54 (section 4 flag A).
**10:23 reading (73%).**
- Inputs: U 73.0, h 111.32, h_left 56.68, line 65.60, gap +7.40. Base burn 0.441. Raw m −0.60, clamped to 0.2. c = 0.09 %/h. Wake budget 0, active list Lead Technician, lock/key/blocked-test wakes only. Cadence: every 60 min (g beyond +6), tightening to 30 then 10 min as the gap falls.
- Forecast (if the commanded burn is delivered, with the 0.15 %/h baseline as a floor): overhead wakes re-open at about 6:40 PM MT today (gap about +3.8; c then passes 0.15); the gap reaches +2 at about 00:30 Tue Dec 15; the week lands at about 98.0% at the reset. Even at literally zero burn, the gap cannot reach +2 before about 7:30 PM MT today (7.40 − 2 = 5.4 points at 0.589 points an hour = 9.2 h). The earlier forecast of "gap +2 around 14:00 MT" is therefore too early (it was computed at 04:16 from gap +8.0 assuming zero burn; since then usage rose from 70% to 73%).

## Closed-loop pacing controller: APPROVED for v1.1 (2026-12-14 10:36 MST)
- The Owner approved the "Closed-loop pacing controller" section above (lines 371–498, heading still reads "DRAFT", which is kept as the historical record) at 10:35 MT Dec 14, 2026, relayed by Brain Architect. He chose the default gentle catch-up (k_behind 1.0, m_max 6.0), not the faster option.
- From now on it replaces the label-based Closed-Loop Pacing steps and the Slow-step controls as the live pacing rule. Speed labels are display only. The 99% hard stop and every safety check still win.
- Live adoption: the Crypto team work nudge routine runs the controller check every 30 minutes, 7:00 AM–9:30 PM MT. Thirty minutes is the floor because each check costs a bot turn. The current hard pause holds until the controller's own wake budget allows overhead wakes again, forecast at about 19:30 MT today.

## Permanent 4-Part Packet-Deadlock Fix: APPROVED for v1.1 (2026-12-25 19:22 MST)
- **Authority:** Approved by the Owner (via Brain Architect, `ask-ti5b3p`, Dec 25, 2026) after the Dec 22 4 PM code-lock overflow packet repeated once and silently blocked new overflow packets for 72 hours.
- **1. Auto-expire packets after 1 round (4 hours):** If an overflow or wake packet in a lane is not logged as sent within 4 hours, mark it `EXPIRED` in `pacing-kit/controller-state.json` (with timestamp and incremented `consecutive_expirations`) and release the lock so the next round can issue a fresh packet.
- **2. Separate independent lanes:** Track `lanes.code_lock` (code-lock overflow packets) and `lanes.research_backtest` (regular research/backtest wakes) in independent slots in `controller-state.json` so a stuck code-lock packet can never block fresh research/backtest batches (or vice versa).
- **3. Weekly reset cleanup:** Whenever `week_reset` rolls over, automatically clear all stale pending-packet state, legacy `*_unsent_repeated` flags, and `consecutive_expirations` counters so leftover state never carries into a new week.
- **4. Real escalation:** If any lane's packet expires twice in a row (8 hours) OR measured burn flatlines (`<= 0.05 %/h` across 2+ consecutive checks) while weekly usage is more than 5 points behind the target pace line (`g < -5.0`), auto-escalate to Lead Brain/Brain Architect (`ESCALATE TO LEAD-BRAIN/BRAIN-ARCHITECT`) instead of silently logging "No second packet."

## Pacing tiers: Light, Normal, Push (approved by the Owner 10:09 PM MT, 2026-12-29; added by the executor for Brain Architect, add-only; must-ship v1.1)
These are presets for how hard the team works in a week. They are separate from the plan tiers (Premium, Super, Ultra) in section 6. All numbers are editable parameters, and the **99% hard stop applies to every preset**: at 99% all background work stops.

| Preset | Aim at reset | Pace line | Behavior |
|---|---|---|---|
| Light | about 90–95% | Even climb to about 92% | Fewer rounds, one or two bots at a time. For weeks with classes, travel or other projects. A week under 95% on Light is graded "light by choice". |
| Normal (default) | 95–99% | Even climb to about 97–98% | Closed-loop controller as approved Dec 14. Overnight queue fed when behind the line. |
| Push | 97–99% | Even climb to about 98–99%, never past 99% | More rounds and parallel work when behind. Catch-up allowed, but the 99% stop still ends all background work. |

- **Switching:** the user switches preset just by asking (for example "switch to Light this week"). The Lead Brain records the switch, with the time, in the pacing findings log and decisions.md.
- **Week grading** (same for every preset unless Light was chosen): 95–99% at reset is a good week; under 95% means look for what slowed the team and raise efficiency; if usage reaches 99%, the stop held and the week is reviewed for pacing.
- **Default stop fixed to 99%:** earlier lines in this kit name a 98% "end-of-week cap" or a pause at 98% (for example section 2, and "If U ≥ 98, c = 0" in the controller). The stop in force is the 99% hard stop (moved from 98% to 99% on 2026-12-05; restated 2026-12-16 14:25). Under the Normal preset, 98% is a landing aim inside the 95–99% range, not a stop. The older lines are kept as written.
- Not changed here: the controller scripts in this folder (usage_speeds.py CAP = 98.0, and the check scripts' "if U >= 98: c = 0") still use 98 as a landing or pause level. Changing running controller code is left for a separate, reviewed change.
- Open calibration points, not decided: how the 2x holiday boost (through Jan 4, 2027) counts when calibrating the presets.


## Reset-audit pacing and packet rules (the Owner, 8:17 PM MT Dec 30, 2026, via Brain Architect; add-only; source: audits/2026-12-30-cfo-reset-audit.md section 6)
- **Live usage:** every usage-cap check, including overnight and before a batch, reads live usage (the subscription usage tool or the newest row of integrity/usage-log.csv), never the last controller line after 9:30 PM.
- **Work mix:** every CPU backtest batch is paired with one reasoning-heavy task (synthesis, strategy design, an audit, or v1.1 archive prep).
- **Overnight queue:** before 9:30 PM, if usage is more than 3 points behind the Smooth-59 line, queue one reasoning-heavy overnight task, except in the final 48 hours of a 1x week.
- **Split week Dec 30, 2026 to Jan 6, 2027:** aim for about 68–72% by Jan 4 at 7 PM MT while the 2x boost lasts, then halve daily reasoning volume on Jan 5–6 to land at 95–99% without hitting the 99% stop. Tier stays Normal.
- **Packets:** the routine logs one pending row per new packet, writes no packet when there is no concrete work, and hands packets over in SEND NOW form. Lead Brain relays each new SEND NOW packet in the same turn. This is first delivery, not an automatic retry of an expired packet, so the Dec 29 "No automatic retry of unsent packets" rule still holds.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
