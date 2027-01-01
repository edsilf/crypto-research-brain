# Recurring buys (DCA): big three

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


Status: **backtesting** (started 2026-12-04). This is the Owner's standard approach.

- **Assets:** BTC, ETH, SOL, each with $1,000 total spread evenly over the buys.
- **Schedules:** biweekly and monthly, with 1 to 3 buys per interval. Timing is by weekday or day of month, at 4 times of day.
- **Popular-timing schedules under test**, from the Researcher's Dec 4 note (`raw/research/2026-12-04-dca-timing-popularity.md`):
  - Option 1: every other Friday at 1 AM MT.
  - Option 2: every other week, Sunday at 5 PM MT and Friday at 1 AM MT.
  - Control: a random-day schedule.
- **What the market says so far:** across about ten sources, the main advice is that day and time barely matter and consistency matters most. Published best-vs-worst timing edges run under about 1% of cost, and the winning day shifts from period to period.
- **Benchmark:** buy-and-hold of each coin and an even three-way mix.
- **Results:** pending from the Backtester (ETA was about 1:30 to 2:00 PM MT on Dec 4). Results go in `backtests/`.

## Monthly schedules (added 2026-12-04, per the Owner t123u)
Popular monthly conventions from the Researcher's note:
- **Monthly on the 1st:** the most common pick. River's 2023 data found the 1st and 2nd had the best odds of the month's low, though the sample was weak. Avoid the last 3 days of the month.
- **1st and 15th:** offered as a built-in frequency by Coinbase and River, and lines up with paydays. It's more of a cash-flow habit than a proven cheaper day.
- The cheapest day of the month keeps shifting between periods (5th, 11th, 17th, 28th).
Tests: monthly on the 1st, and 1st plus 15th, alongside the biweekly options.

## Controls (the Owner, 2026-12-04 12:37, t124u)
This is a scientific test. The two fixed **controls** are:
- **M1:** monthly on the 1st.
- **M2:** twice a month, on the 1st and the 15th.
Every other schedule (B1, B2, data-picked timings, random-day) is measured against these controls as well as against buy-and-hold.

## Results: five-year interim (2022-01-01 to 2026-12-04, Kraken taker fees, $1,000 per run)
- **Controls on the big-three basket:**
  - M1 (monthly on the 1st): +$47.79.
  - M2 (the 1st and 15th): +$50.06.
- **Lump-sum buy-and-hold basket:** −$375.86. M1 beat it by $424, but that's not significant (p 0.64).
- **Timing schedules vs M1:** B1 +$3.84 (p 0.85), B2 +$3.97 (p 0.84), random −$4.61. Holm p = 1.0 on every test, so timing doesn't matter and nothing beats the controls on the holdout.
- **2026 alone:** M1 −$277.93, buy-and-hold −$458.35.
- **2023:** buy-and-hold +$3,900, M1 +$1,546.
- **Source:** backtests/lookback-2026/dca/results.md

## Third control (the Owner, 2026-12-04 13:03, t132u)
- **C3:** lump-sum buy-and-hold, with the full amount bought on day one and held. Along with M1 and M2, it's one of the three controls every schedule is measured against.

## Dated wording note, 2026-12-06 18:24 MST (Lead Technician, audit SA-14; the lines above are unchanged)
- What the files show about "Avoid the last 3 days of the month" above: it is the Researcher's summary of River's 2023 data, and the same bullet calls that sample weak. No test in this brain isolates the last three days of the month (searched FINDINGS.md, WHAT-WORKS-WHEN.md and backtests/lookback-2026/ten-year/dca/results.md on this date). The team's own day-of-month results are M-0001 (monthly on the 1st), M-0002 (1st and 15th) and M-0008 (day-and-hour grid); see their pages under methods/.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
