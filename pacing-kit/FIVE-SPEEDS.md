# Five calibrated pacing speeds (v1.1)

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

> **Calibration notice:** These five speeds are **approximate**, calibrated from four weeks of real multi-bot usage history (`usage-log.csv`, 1,137 readings across Dec 8, 2026 – Jan 1, 2027) and batch backtest runs (Batches 118–124). Actual burn varies with your subscription tier, model mix, and how much reasoning vs. pure CPU work runs in each round. Always rely on live usage readings and the **99% hard stop**.
>
> **Holiday / promotional boost note:** Data collected during a 2× usage boost window (e.g., Dec 23, 2026 – Jan 4, 2027) counts at **about half** for normal 1× weeks — divide boost-window work output roughly in half when estimating a standard 1× week.

## The five speeds

All five speeds share one non-negotiable rule: **the 99% weekly hard stop**. Background work halts at 99% so the owner, Lead Brain, and Brain Architect can still talk. Switch speeds anytime just by asking the brain (e.g., *"switch to Speed 2"*, *"use Fast"*, or *"drop to Slow"*).

| # | Speed name | Weekly aim at reset | Rough daily burn | Rounds / day | Bots / wake & lanes | Batch size (smart backtests) | Reasoning vs. CPU mix | Overnight queue | Best used when |
|---|---|---|---|---|---|---|---|---|---|
| **1** | **Slow** *(very slow)* | **~25–40%** | ~3.5–6%/day | 1 round/day (morning) | 1 bot (single lane) | 10–25 ideas | CPU-heavy, minimal reasoning | **OFF** | Travel, busy weeks, or saving almost all quota for other apps |
| **2** | **Medium Slow** *(middle-low)* | **~65–80%** | ~9–11.5%/day | 2 rounds/day (morning + afternoon) | 1–2 bots (separate lanes) | 25–60 ideas | Balanced CPU + light reasoning | OFF unless >10 pts behind | Calm maintenance weeks; keeping generous headroom |
| **3** | **Medium** *(middle — DEFAULT)* | **~95–99%** | ~13.5–14.1%/day | 4 rounds/day (8 AM, 12 PM, 4 PM, 8 PM) | 2 bots/wake (separate lanes) | 60–100 ideas *(100–200 in 2× boost)* | Mixed: **pair every CPU batch with a reasoning review/design step** | **ON** when >3 pts behind pace | Standard research week aiming for the 95–99% "good week" band |
| **4** | **Medium Fast** *(middle-high)* | **~96–99%** | ~16–20%/day while catching up, then throttles down | 4–6 rounds/day | 2–3 bots (separate lanes) | 100–200 ideas + parallel reviews | Reasoning-heavy (design, day-trader reviews, audits, calibration) | **ON** when >1 pt behind pace | Catching up after a slow start or pushing a major research cycle |
| **5** | **Fast** *(very fast)* | **~97–99%** | **~25–35%/day** in active bursts *(up to ~2–3%/hr)*; scripts-only at 96–97%, stop at 99% | Continuous / hourly wakes when behind | 2–3 bots in parallel (separate lanes) | **200–500 smart backtests** + full reasoning reviews & synthesis | Maximum reasoning density (never CPU-only) | **ALWAYS ON** until caught up | Burning surplus late in the week or running a major push safely under 99% |

## Why reasoning vs. CPU mix matters (real calibration lessons)

From four weeks of measured usage:
- **CPU-only backtest scripts barely move the usage meter.** A 500-idea Python backtest script (like Batch 123) uses mostly local CPU time, not model reasoning tokens. If you only run scripts when behind pace, weekly usage flatlines.
- **Reasoning-heavy rounds move usage rapidly.** Pairing 200-idea or 500-idea smart backtest batches with day-trader reviews, overseer checks, rules/coherence audits, and research synthesis drove the fastest measured days:
  - Normal 1× peak day: **28.2%/day** (Dec 14, 2026); full normal week Dec 9–16 averaged **14.1%/day** and ended cleanly at **99.0%**.
  - Quiet normal 1× days: **2.7–6.0%/day** (Dec 11, 13, 17–18, 2026) — the empirical anchor for **Speed 1 (Slow)**.
  - Steady normal 1× week: Dec 16–23 averaged **11.4%/day** (ended at 79.7%) — the empirical anchor for **Speed 2 (Medium Slow)**.
  - 2× holiday-boost week (Dec 23–30): averaged **12.9%/day** (ended at 90.1%, ~25.8%/day of 1×-equivalent work), with a **28.2%/day** burst on Dec 27 during the 200-idea Batch 118 day-trader review + reasoning pass.
- **End-of-week brake:** On any speed, when usage reaches **96–97%**, step down to scripts-only; at **99%**, halt all background work until the weekly reset.
- **Week grading at reset:** 95–99% = good week; under 95% = check what slowed the team and raise efficiency; reaching 99% = verify the hard stop held and review pacing.
