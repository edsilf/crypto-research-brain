# WEEKLY-DOW results (BACKTEST ONLY)

**ACCUMULATION SCREEN (recurring-buy timing comparison). Not a stop-compliant trade signal: no stop, no 0.5% risk sizing, no R:R. It cannot become a trade signal, paper plan or live plan without a new prereg set, a written stop rule or the Owner's own exemption, the 30-day paper step and the Owner's approval.**

Overseer 3 review fe9b184f679de77e (CLEARED-WITH-CONDITIONS, backtest only) and Lead Brain's key; conditions C1-C9 applied in this report layer (report/report_cond.py, filed before the run; no re-lock).

## Labels (C5)

- CONTAMINATED: M-0008 saw Block B and all weekday x hour cells; the author read M-0008's Block B numbers.
- INFO-ONLY HOLDOUT: Block B was already viewed.
- Block A is mixed: 2022-2023 viewed, 2017-2021 not known to be viewed.
- Split moved 2026-12-04 14:16 MST after outcomes existed (M-0008 Amendment 4, inherited).
- Survivorship: BTC, ETH, SOL are today's survivors.
- SOL not measured before 2021-06-17.
- Coinbase prices with Kraken costs (basis mismatch).
- Kraken spreads are one 2026-12-03 snapshot used for every year.
- BUS_TT and BUS_TT_2X rows: SENSITIVITY ONLY.
- Pooled max drawdown and Sharpe: not measured (per coin only).

DSR was computed at N = 371 (--cum-trials = max(359, highest cumulative count on PREREG-LOG at run time)); DSR at 359, 352 and 340 is in the tables and results.json (dsr_cum is at 371; dsr_352 and dsr_340 are stored; the 359 value is recomputed here from the saved series and saved var_sr). The DSR leave-one-out column is **descriptive only, no path into any verdict**.

## C2. Sample: buys and monthly clusters (the test unit is the Denver month)

| variant | block | filled buys | monthly clusters | per-coin filled (BTC/ETH/SOL) | note |
|---|---|---:|---:|---|---|
| W-Mon | A | 865 | 85 | 366/366/133 |  |
| W-Mon | B | 456 | 36 | 152/152/152 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Tue | A | 861 | 85 | 365/364/132 |  |
| W-Tue | B | 459 | 36 | 153/153/153 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Wed | A | 862 | 85 | 365/365/132 |  |
| W-Wed | B | 459 | 36 | 153/153/153 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Thu | A | 862 | 85 | 365/365/132 |  |
| W-Thu | B | 459 | 36 | 153/153/153 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Fri | A | 862 | 85 | 364/365/133 |  |
| W-Fri | B | 456 | 36 | 152/152/152 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Sat | A | 863 | 85 | 365/365/133 |  |
| W-Sat | B | 456 | 36 | 152/152/152 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| W-Sun | A | 865 | 85 | 366/366/133 |  |
| W-Sun | B | 456 | 36 | 152/152/152 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. |
| B-Mon | A | 433 | 85 | 183/183/67 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Mon | B | 228 | 36 | 76/76/76 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Tue | A | 432 | 85 | 183/183/66 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Tue | B | 231 | 36 | 77/77/77 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Wed | A | 432 | 85 | 183/183/66 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Wed | B | 231 | 36 | 77/77/77 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Thu | A | 432 | 85 | 183/183/66 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Thu | B | 231 | 36 | 77/77/77 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Fri | A | 433 | 85 | 183/183/67 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Fri | B | 228 | 36 | 76/76/76 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Sat | A | 433 | 85 | 183/183/67 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Sat | B | 228 | 36 | 76/76/76 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Sun | A | 433 | 85 | 183/183/67 | per-coin rows SOL: INSUFFICIENT SAMPLE (no verdict) |
| B-Sun | B | 228 | 36 | 76/76/76 | 36 monthly clusters (under 100): low power; only a large effect could pass; FAIL here is not evidence of no weekday effect. ; per-coin rows BTC,ETH,SOL: INSUFFICIENT SAMPLE (no verdict) |

Per-coin rows with n under 100 buys carry INSUFFICIENT SAMPLE (no verdict), never FAIL. Block B has about 36 monthly clusters in every row.

## C3. DSR (gate on the as-registered variance over the 7 weekdays) and gate misses

| variant | DSR A at 371 / 359 / 352 / 340 | DSR B at 371 / 359 / 352 / 340 | leave-one-out A / B (descriptive only, no path into any verdict) | statement |
|---|---|---|---|---|
| W-Mon | 0.2336 / 0.2336 / 0.2336 / 0.2336 | 0.4155 / 0.4157 / 0.4157 / 0.4159 | 0.2335 / 0.4149 |  |
| W-Tue | 0.2349 / 0.2349 / 0.2349 / 0.2349 | 0.4153 / 0.4154 / 0.4155 / 0.4157 | 0.2349 / 0.4145 |  |
| W-Wed | 0.2336 / 0.2336 / 0.2336 / 0.2336 | 0.4127 / 0.4128 / 0.4129 / 0.4130 | 0.2335 / 0.4106 |  |
| W-Thu | 0.2338 / 0.2338 / 0.2338 / 0.2338 | 0.3879 / 0.3881 / 0.3881 / 0.3883 | 0.2336 / 0.3931 |  |
| W-Fri | 0.2338 / 0.2338 / 0.2338 / 0.2338 | 0.4033 / 0.4034 / 0.4035 / 0.4036 | 0.2336 / 0.3999 |  |
| W-Sat | 0.2333 / 0.2333 / 0.2333 / 0.2333 | 0.4134 / 0.4135 / 0.4136 / 0.4137 | 0.2333 / 0.4117 |  |
| W-Sun | 0.2354 / 0.2354 / 0.2354 / 0.2354 | 0.3886 / 0.3887 / 0.3888 / 0.3889 | 0.2362 / 0.3928 |  |

A G6 miss is reported as 'failed G6 on the as-registered var_sr over 7 days'; no verdict is re-judged on leave-one-out.

## C6. Weekday versus frequency: any variant that beats M1

versus M1 includes a weekly-versus-monthly frequency effect; G5 and the same-day biweekly comparison are the weekday evidence.

| block | variant | delta vs M1 (pooled net $) | G5 random-weekday p | G5 p x 7 (descriptive, not in a gate) | same-day biweekly: delta $ / t / sign-flip p | note |
|---|---|---:|---:|---:|---|---|
| - | none | no weekly variant beat M1 on the pooled Kraken pf row in either block | | | | |

## C7. Paperwork (report-only; the PREREG-LOG row of 2026-12-05 ~13:4x MST governs)

- The PREREG header says 'Written 13:30-13:55' but the file was hashed and logged at 13:27 MST; the log time governs.
- The CODE LOCK row says 15 files but prereg/CODE-HASHES.sha256 has 16 lines (7 code, selftest-results, MANIFEST, 7 data files); the hashes file governs and 16/16 verify.
- decisions.md now has a dated row (2026-12-05 13:12 MST, logged 13:37) for the Owner's 1:12 PM request.

---

# Core report (locked final_wd.py output; also saved as results-core.md)

# WEEKLY-DOW results (BACKTEST ONLY, SCREEN, info-only)

Label: SCREEN, info-only (recurring-buy timing comparison against M1; not a trading signal)
Contamination: CONTAMINATED: every weekday x hour cell of the M-0008 grid and the 2024-01-01 .. 2026-12-04 holdout were viewed by the ten-year DCA study (lookback-2026/ten-year/dca/results.md, 2026-12-04); Block A is mixed (2022-2023 viewed, 2017-2021 not known to be viewed); the 70/30 split (2024-01-01 17:00 UTC) was fixed by M-0008 Amendment 4 after outcomes existed. No parameter is tuned here: every rule is fixed before any count.
Data note: SOL starts at its first full Denver day after its first Coinbase 1h bar (2021-06-17); earlier SOL is not measured.
Run meta: PREREG sha 75b9a64bbdcbee35d81cf8dc858ee360a0100ac9e01cfb01c0d98ed9ca21d813, CODE-HASHES eb5d5d1dbdf8, review prefix fe9b184f679de77e, DSR at N_CUM 371, Holm m = 7.

## 1. Verdicts (weekly variants vs M1, pooled over BTC, ETH, SOL; Kraken pass/fail row)

| variant | filled buys A / B | t A / B | raw sign-flip p A / B | Holm(7) p A / B | random-weekday p A / B | DSR A / B at N_CUM (gate) | DSR leave-one-out var A / B (descriptive) | failed gates A | failed gates B | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| W-Mon | 865 / 456 | -0.73 / -0.12 | 0.4693 / 0.9050 | 1.0000 / 1.0000 | 0.1259 / 0.3147 | 0.2336 / 0.4155 | 0.2335 / 0.4149 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Tue | 861 / 459 | -0.72 / -0.12 | 0.4727 / 0.9024 | 1.0000 / 1.0000 | 0.8851 / 0.3996 | 0.2349 / 0.4153 | 0.2349 / 0.4145 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Wed | 862 / 459 | -0.73 / -0.13 | 0.4706 / 0.9017 | 1.0000 / 1.0000 | 0.5155 / 0.4605 | 0.2336 / 0.4127 | 0.2335 / 0.4106 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Thu | 862 / 459 | -0.73 / -0.19 | 0.4692 / 0.8521 | 1.0000 / 1.0000 | 0.6204 / 0.7143 | 0.2338 / 0.3879 | 0.2336 / 0.3931 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Fri | 862 / 456 | -0.73 / -0.15 | 0.4759 / 0.8809 | 1.0000 / 1.0000 | 0.7862 / 0.5644 | 0.2338 / 0.4033 | 0.2336 / 0.3999 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Sat | 863 / 456 | -0.73 / -0.13 | 0.4616 / 0.8975 | 1.0000 / 1.0000 | 0.8362 / 0.3656 | 0.2333 / 0.4134 | 0.2333 / 0.4117 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |
| W-Sun | 865 / 456 | -0.72 / -0.19 | 0.4781 / 0.8452 | 1.0000 / 1.0000 | 0.1189 / 0.6583 | 0.2354 / 0.3886 | 0.2362 / 0.3928 | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | G2_t>3, G3_delta>0_pf_and_2x, G4_holm7<0.05, G5_random_weekday_p<=0.05, G6_dsr371>=0.95, G7_pbo<=0.5(set) | FAIL |

Set statistics: PBO Block A 0.859, Block B 0.965 (16-block CSCV over the 7 monthly paired series); var of monthly Sharpe across the 7: A 0.000000, B 0.000029. DSR also at 340 and 352 (the counts the team had seen earlier): see results.json (dsr_340, dsr_352) and at N_SET 7 (dsr_set7); the gate uses N_CUM 371.
The edge bar (100+ buys, t > 3 in both blocks, Holm m = 7, random-weekday p <= 0.05, DSR >= 0.95, PBO <= 0.5) is the team bar for a SCREEN candidate; a pass is a SCREEN candidate only, never a finding.

## 2. Best weekly day and best biweekly day (rule fixed in PREREG sec 7)

- Rule: highest pooled Kraken-pass/fail net $ in Block A (train only; ties go to the earlier weekday). **Best weekly day (Block A rule): W-Sun**; **best biweekly day (Block A rule): B-Sun**.
- Their Block B (holdout) rows: W-Sun: net -$1,211.35, delta vs M1 -$9.86; B-Sun: net -$1,210.51, delta vs M1 -$9.02.
- HINDSIGHT (descriptive, in-sample, not a rule): best over the full ten years: weekly W-Sun, biweekly B-Sun; best in Block B: weekly W-Mon, biweekly B-Mon.
- Rankings (pooled net $, Kraken pf): 
  - Block A weekly: W-Sun $18,597.51, W-Mon $18,486.32, W-Wed $18,142.39, W-Thu $18,086.00, W-Fri $17,994.23, W-Sat $17,937.85, W-Tue $17,810.44
  - Block A biweekly: B-Sun $19,211.11, B-Mon $19,129.90, B-Tue $18,829.83, B-Wed $18,378.51, B-Sat $18,084.62, B-Thu $18,003.38, B-Fri $17,940.21
  - Block B weekly: W-Mon -$1,208.03, W-Sat -$1,208.49, W-Tue -$1,208.84, W-Wed -$1,209.51, W-Fri -$1,210.34, W-Sun -$1,211.35, W-Thu -$1,211.92
  - Block B biweekly: B-Mon -$1,205.15, B-Tue -$1,206.32, B-Sat -$1,207.63, B-Sun -$1,210.51, B-Fri -$1,213.56, B-Thu -$1,215.74, B-Wed -$1,215.94
  - ten-year weekly: W-Sun $9,605.85, W-Mon $9,543.76, W-Wed $9,319.53, W-Thu $9,296.00, W-Fri $9,273.12, W-Sat $9,250.14, W-Tue $9,173.86
  - ten-year biweekly: B-Sun $9,931.39, B-Mon $9,880.73, B-Tue $9,688.33, B-Wed $9,468.70, B-Sat $9,341.08, B-Thu $9,282.59, B-Fri $9,266.58

## 3. M-0008 coverage of biweekly weekdays

| M-0008 item | what it covered (from lookback-2026/dca/engine.py and ten-year/dca/run_dca10.py) |
|---|---|
| named biweekly priors | B1 = every 14 days, Friday 01:00 Denver; B1u = Friday 08:00 UTC; B2 = Monday 00:00 UTC plus Friday 01:00 Denver (two buys per 14 days); C0 = Wednesday 13:00 UTC |
| grid | biweekly K = 1..3 on every weekday Mon..Sun at 00/06/12/18 UTC (84 cells) and monthly day-of-month cells; only ONE pick per (family, K, asset) (the highest Block A net) was evaluated on the holdout |
| so, individually evaluated on the holdout at Denver 01:00 | Friday only (B1). Every other biweekly weekday (Mon, Tue, Wed, Thu, Sat, Sun at 01:00 Denver) was NOT evaluated on its own. This study evaluates all 7 on one clock (Denver 01:00, the clock of M1, M2 and B1) |

## 4. Block A (train, fresh $1,000 per coin): books

**Block A (train, fresh $1,000 per coin)** (Kraken pass/fail row, $1,000 per coin per window; pooled = sum of the coin books)

| variant | coins | scheduled | filled | skipped | net $ pooled | return on capital | win rate (buys net > 0) |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | BTC,ETH,SOL | 865 | 865 | 0 | $18,486.32 | 616.21% | 85.8% |
| W-Tue | BTC,ETH,SOL | 862 | 861 | 1 | $17,810.44 | 593.68% | 85.7% |
| W-Wed | BTC,ETH,SOL | 862 | 862 | 0 | $18,142.39 | 604.75% | 85.5% |
| W-Thu | BTC,ETH,SOL | 863 | 862 | 1 | $18,086.00 | 602.87% | 85.2% |
| W-Fri | BTC,ETH,SOL | 863 | 862 | 1 | $17,994.23 | 599.81% | 85.7% |
| W-Sat | BTC,ETH,SOL | 863 | 863 | 0 | $17,937.85 | 597.93% | 86.2% |
| W-Sun | BTC,ETH,SOL | 865 | 865 | 0 | $18,597.51 | 619.92% | 86.4% |
| B-Mon | BTC,ETH,SOL | 433 | 433 | 0 | $19,129.90 | 637.66% | 85.9% |
| B-Tue | BTC,ETH,SOL | 432 | 432 | 0 | $18,829.83 | 627.66% | 85.9% |
| B-Wed | BTC,ETH,SOL | 432 | 432 | 0 | $18,378.51 | 612.62% | 85.9% |
| B-Thu | BTC,ETH,SOL | 433 | 432 | 1 | $18,003.38 | 600.11% | 84.7% |
| B-Fri | BTC,ETH,SOL | 433 | 433 | 0 | $17,940.21 | 598.01% | 85.5% |
| B-Sat | BTC,ETH,SOL | 433 | 433 | 0 | $18,084.62 | 602.82% | 86.4% |
| B-Sun | BTC,ETH,SOL | 433 | 433 | 0 | $19,211.11 | 640.37% | 86.6% |
| M1 | BTC,ETH,SOL | 201 | 201 | 0 | $20,019.87 | 667.33% | 84.6% |
| M2 | BTC,ETH,SOL | 399 | 399 | 0 | $19,315.51 | 643.85% | 85.0% |
| B1 | BTC,ETH,SOL | 433 | 433 | 0 | $17,940.21 | 598.01% | 85.5% |

| variant | coin | scheduled | filled | net $ | return | max drawdown | Sharpe (daily x sqrt365) | win rate |
|---|---|---:|---:|---:|---:|---:|---:|---|
| W-Mon | BTC | 366 | 366 | $5,053.65 | 505.36% | -75.16% | 0.756 | 87.4% |
| W-Mon | ETH | 366 | 366 | $11,207.91 | 1120.79% | -80.50% | 0.859 | 85.8% |
| W-Mon | SOL | 133 | 133 | $2,224.77 | 222.48% | -65.06% | 1.094 | 81.2% |
| W-Tue | BTC | 365 | 365 | $5,016.19 | 501.62% | -75.16% | 0.754 | 87.1% |
| W-Tue | ETH | 365 | 364 | $10,550.88 | 1055.09% | -79.58% | 0.850 | 86.3% |
| W-Tue | SOL | 132 | 132 | $2,243.37 | 224.34% | -65.73% | 1.094 | 80.3% |
| W-Wed | BTC | 365 | 365 | $4,990.46 | 499.05% | -75.15% | 0.753 | 87.4% |
| W-Wed | ETH | 365 | 365 | $10,902.09 | 1090.21% | -80.00% | 0.855 | 85.8% |
| W-Wed | SOL | 132 | 132 | $2,249.84 | 224.98% | -65.45% | 1.096 | 79.5% |
| W-Thu | BTC | 365 | 365 | $4,986.36 | 498.64% | -75.14% | 0.753 | 86.8% |
| W-Thu | ETH | 365 | 365 | $10,857.04 | 1085.70% | -79.88% | 0.854 | 85.5% |
| W-Thu | SOL | 133 | 132 | $2,242.61 | 224.26% | -64.64% | 1.101 | 79.5% |
| W-Fri | BTC | 365 | 364 | $4,988.99 | 498.90% | -75.12% | 0.754 | 87.9% |
| W-Fri | ETH | 365 | 365 | $10,760.63 | 1076.06% | -79.66% | 0.853 | 85.5% |
| W-Fri | SOL | 133 | 133 | $2,244.61 | 224.46% | -65.62% | 1.095 | 80.5% |
| W-Sat | BTC | 365 | 365 | $4,992.75 | 499.28% | -75.14% | 0.754 | 87.9% |
| W-Sat | ETH | 365 | 365 | $10,707.45 | 1070.75% | -79.66% | 0.852 | 85.8% |
| W-Sat | SOL | 133 | 133 | $2,237.65 | 223.76% | -65.37% | 1.095 | 82.7% |
| W-Sun | BTC | 366 | 366 | $5,084.59 | 508.46% | -75.17% | 0.757 | 88.3% |
| W-Sun | ETH | 366 | 366 | $11,282.75 | 1128.27% | -80.62% | 0.860 | 86.1% |
| W-Sun | SOL | 133 | 133 | $2,230.17 | 223.02% | -65.31% | 1.094 | 82.0% |
| B-Mon | BTC | 183 | 183 | $5,120.44 | 512.04% | -75.18% | 0.758 | 87.4% |
| B-Mon | ETH | 183 | 183 | $11,797.75 | 1179.77% | -81.37% | 0.867 | 85.8% |
| B-Mon | SOL | 67 | 67 | $2,211.71 | 221.17% | -65.49% | 1.091 | 82.1% |
| B-Tue | BTC | 183 | 183 | $5,040.04 | 504.00% | -75.16% | 0.755 | 86.9% |
| B-Tue | ETH | 183 | 183 | $11,535.28 | 1153.53% | -80.98% | 0.863 | 86.9% |
| B-Tue | SOL | 66 | 66 | $2,254.51 | 225.45% | -66.84% | 1.090 | 80.3% |
| B-Wed | BTC | 183 | 183 | $5,013.98 | 501.40% | -75.14% | 0.754 | 87.4% |
| B-Wed | ETH | 183 | 183 | $11,138.48 | 1113.85% | -80.36% | 0.858 | 86.3% |
| B-Wed | SOL | 66 | 66 | $2,226.04 | 222.60% | -66.05% | 1.089 | 80.3% |
| B-Thu | BTC | 183 | 183 | $4,954.56 | 495.46% | -75.12% | 0.752 | 86.9% |
| B-Thu | ETH | 183 | 183 | $10,821.38 | 1082.14% | -79.80% | 0.854 | 84.7% |
| B-Thu | SOL | 67 | 66 | $2,227.44 | 222.74% | -63.73% | 1.105 | 78.8% |
| B-Fri | BTC | 183 | 183 | $5,006.01 | 500.60% | -75.14% | 0.754 | 86.9% |
| B-Fri | ETH | 183 | 183 | $10,689.48 | 1068.95% | -79.59% | 0.852 | 85.8% |
| B-Fri | SOL | 67 | 67 | $2,244.72 | 224.47% | -65.97% | 1.093 | 80.6% |
| B-Sat | BTC | 183 | 183 | $5,021.26 | 502.13% | -75.14% | 0.755 | 87.4% |
| B-Sat | ETH | 183 | 183 | $10,825.22 | 1082.52% | -79.82% | 0.854 | 86.3% |
| B-Sat | SOL | 67 | 67 | $2,238.14 | 223.81% | -65.85% | 1.093 | 83.6% |
| B-Sun | BTC | 183 | 183 | $5,159.64 | 515.96% | -75.20% | 0.759 | 88.5% |
| B-Sun | ETH | 183 | 183 | $11,833.87 | 1183.39% | -81.48% | 0.867 | 85.8% |
| B-Sun | SOL | 67 | 67 | $2,217.61 | 221.76% | -65.66% | 1.091 | 83.6% |
| M1 | BTC | 85 | 85 | $5,191.67 | 519.17% | -75.20% | 0.760 | 87.1% |
| M1 | ETH | 85 | 85 | $12,622.82 | 1262.28% | -82.42% | 0.877 | 84.7% |
| M1 | SOL | 31 | 31 | $2,205.38 | 220.54% | -64.35% | 1.098 | 77.4% |
| M2 | BTC | 169 | 169 | $5,196.61 | 519.66% | -75.20% | 0.761 | 86.4% |
| M2 | ETH | 169 | 169 | $11,903.90 | 1190.39% | -81.46% | 0.868 | 85.2% |
| M2 | SOL | 61 | 61 | $2,215.01 | 221.50% | -63.80% | 1.101 | 80.3% |
| B1 | BTC | 183 | 183 | $5,006.01 | 500.60% | -75.14% | 0.754 | 86.9% |
| B1 | ETH | 183 | 183 | $10,689.48 | 1068.95% | -79.59% | 0.852 | 85.8% |
| B1 | SOL | 67 | 67 | $2,244.72 | 224.47% | -65.97% | 1.093 | 80.6% |

**Buy-and-hold (C3, lump sum at window start, one Kraken pass/fail round trip)**

| coin | net $ | return | max drawdown | Sharpe |
|---|---:|---:|---:|---:|
| BTC | $42,364.80 | 4236.48% | -83.57% | 1.084 |
| ETH | $267,645.05 | 26764.50% | -93.87% | 1.291 |
| SOL | $1,591.25 | 159.12% | -96.34% | 0.906 |

Pooled C3 net $ (pf): $311,601.09.

Random-weekday control (1000 draws; one buy per Denver week on a random weekday): pooled net $ median $18,148.77, 5th..95th $17,519.61 .. $18,858.39.

**Weekly vs M1, Block A** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M1 | -$1,533.55 | -0.73 | 85 | 0.4693 | [-$5,669.08, $2,520.04] | 0.1259 |
| W-Tue | M1 | -$2,209.43 | -0.72 | 85 | 0.4727 | [-$8,121.34, $3,687.85] | 0.8851 |
| W-Wed | M1 | -$1,877.48 | -0.73 | 85 | 0.4706 | [-$6,819.79, $3,163.78] | 0.5155 |
| W-Thu | M1 | -$1,933.87 | -0.73 | 85 | 0.4692 | [-$7,025.02, $3,238.92] | 0.6204 |
| W-Fri | M1 | -$2,025.64 | -0.73 | 85 | 0.4759 | [-$7,442.66, $3,377.71] | 0.7862 |
| W-Sat | M1 | -$2,082.02 | -0.73 | 85 | 0.4616 | [-$7,667.46, $3,501.48] | 0.8362 |
| W-Sun | M1 | -$1,422.36 | -0.72 | 85 | 0.4781 | [-$5,224.14, $2,472.06] | 0.1189 |

**Weekly vs M2, Block A** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M2 | -$829.19 | -0.77 | 85 | 0.4457 | [-$2,871.38, $1,252.79] | 0.1259 |
| W-Tue | M2 | -$1,505.07 | -0.75 | 85 | 0.4554 | [-$5,334.16, $2,403.22] | 0.8851 |
| W-Wed | M2 | -$1,173.13 | -0.76 | 85 | 0.4568 | [-$4,229.68, $1,839.07] | 0.5155 |
| W-Thu | M2 | -$1,229.51 | -0.76 | 85 | 0.4498 | [-$4,414.54, $1,968.45] | 0.6204 |
| W-Fri | M2 | -$1,321.28 | -0.75 | 85 | 0.4603 | [-$4,755.59, $2,057.04] | 0.7862 |
| W-Sat | M2 | -$1,377.66 | -0.76 | 85 | 0.4610 | [-$4,959.22, $2,164.83] | 0.8362 |
| W-Sun | M2 | -$718.00 | -0.76 | 85 | 0.4551 | [-$2,551.71, $1,116.13] | 0.1189 |

**Weekly vs B1, Block A** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | B1 | $546.11 | 0.72 | 85 | 0.4773 | [-$924.24, $2,002.34] | 0.1259 |
| W-Tue | B1 | -$129.77 | -0.69 | 85 | 0.5022 | [-$502.69, $242.87] | 0.8851 |
| W-Wed | B1 | $202.17 | 0.69 | 85 | 0.4889 | [-$355.35, $773.48] | 0.5155 |
| W-Thu | B1 | $145.79 | 0.68 | 85 | 0.4952 | [-$275.84, $555.61] | 0.6204 |
| W-Fri | B1 | $54.02 | 0.62 | 85 | 0.5382 | [-$117.02, $223.72] | 0.7862 |
| W-Sat | B1 | -$2.36 | -0.06 | 85 | 0.9541 | [-$79.31, $74.55] | 0.8362 |
| W-Sun | B1 | $657.30 | 0.73 | 85 | 0.4642 | [-$1,142.76, $2,405.85] | 0.1189 |

**Weekly vs the same weekday biweekly, Block A** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | B-Mon | -$643.58 | -0.72 | 85 | 0.4808 | [-$2,405.24, $1,092.40] | 0.1259 |
| W-Tue | B-Tue | -$1,019.39 | -0.71 | 85 | 0.4846 | [-$3,778.27, $1,859.09] | 0.8851 |
| W-Wed | B-Wed | -$236.12 | -0.67 | 85 | 0.5041 | [-$913.81, $451.24] | 0.5155 |
| W-Thu | B-Thu | $82.62 | 0.87 | 85 | 0.3947 | [-$101.24, $264.88] | 0.6204 |
| W-Fri | B-Fri | $54.02 | 0.62 | 85 | 0.5315 | [-$113.12, $221.34] | 0.7862 |
| W-Sat | B-Sat | -$146.77 | -0.76 | 85 | 0.4485 | [-$525.22, $229.81] | 0.8362 |
| W-Sun | B-Sun | -$613.59 | -0.72 | 85 | 0.4805 | [-$2,275.57, $1,084.72] | 0.1189 |

**Biweekly vs M1, Block A** (descriptive; Holm(7) adjusted p in results.json)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| B-Mon | M1 | -$889.97 | -0.74 | 85 | 0.4691 | [-$3,257.77, $1,450.37] | 0.0010 |
| B-Tue | M1 | -$1,190.04 | -0.73 | 85 | 0.4699 | [-$4,287.67, $1,947.77] | 0.0639 |
| B-Wed | M1 | -$1,641.36 | -0.74 | 85 | 0.4711 | [-$5,858.79, $2,659.86] | 0.1449 |
| B-Thu | M1 | -$2,016.49 | -0.73 | 85 | 0.4685 | [-$7,431.94, $3,375.82] | 0.7772 |
| B-Fri | M1 | -$2,079.66 | -0.73 | 85 | 0.4709 | [-$7,706.93, $3,448.33] | 0.8352 |
| B-Sat | M1 | -$1,935.25 | -0.73 | 85 | 0.4730 | [-$7,208.04, $3,162.30] | 0.6224 |
| B-Sun | M1 | -$808.76 | -0.73 | 85 | 0.4840 | [-$2,982.89, $1,403.39] | 0.0010 |

**Cost rows: delta vs M1 by cost row, Block A** (Kraken pf is the primary; the others are sensitivity and never rescue a failure)

| variant | delta vs M1, gross | delta vs M1, pf | delta vs M1, pf2x | delta vs M1, maker | delta vs M1, bus | delta vs M1, bus2x |
|---|---:|---:|---:|---:|---:|---:|
| W-Mon | -$1,558.73 | -$1,533.55 | -$1,508.77 | -$1,545.87 | -$1,557.66 | -$1,556.59 |
| W-Tue | -$2,245.74 | -$2,209.43 | -$2,173.70 | -$2,227.20 | -$2,244.21 | -$2,242.68 |
| W-Wed | -$1,908.32 | -$1,877.48 | -$1,847.14 | -$1,892.56 | -$1,907.00 | -$1,905.69 |
| W-Thu | -$1,965.75 | -$1,933.87 | -$1,902.49 | -$1,949.46 | -$1,964.39 | -$1,963.03 |
| W-Fri | -$2,058.95 | -$2,025.64 | -$1,992.86 | -$2,041.93 | -$2,057.53 | -$2,056.11 |
| W-Sat | -$2,116.21 | -$2,082.02 | -$2,048.38 | -$2,098.74 | -$2,114.75 | -$2,113.30 |
| W-Sun | -$1,445.70 | -$1,422.36 | -$1,399.38 | -$1,433.78 | -$1,444.72 | -$1,443.74 |
| B-Mon | -$904.58 | -$889.97 | -$875.59 | -$897.12 | -$903.96 | -$903.34 |
| B-Tue | -$1,209.59 | -$1,190.04 | -$1,170.80 | -$1,199.59 | -$1,208.75 | -$1,207.91 |
| B-Wed | -$1,668.32 | -$1,641.36 | -$1,614.83 | -$1,654.54 | -$1,667.17 | -$1,666.02 |
| B-Thu | -$2,049.87 | -$2,016.49 | -$1,983.66 | -$2,032.81 | -$2,048.43 | -$2,047.00 |
| B-Fri | -$2,113.80 | -$2,079.66 | -$2,046.06 | -$2,096.36 | -$2,112.35 | -$2,110.91 |
| B-Sat | -$1,967.02 | -$1,935.25 | -$1,903.98 | -$1,950.79 | -$1,965.67 | -$1,964.33 |
| B-Sun | -$822.03 | -$808.76 | -$795.71 | -$815.26 | -$821.48 | -$820.93 |

## 4. Block B (holdout, fresh $1,000 per coin): books

**Block B (holdout, fresh $1,000 per coin)** (Kraken pass/fail row, $1,000 per coin per window; pooled = sum of the coin books)

| variant | coins | scheduled | filled | skipped | net $ pooled | return on capital | win rate (buys net > 0) |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | BTC,ETH,SOL | 456 | 456 | 0 | -$1,208.03 | -40.27% | 1.8% |
| W-Tue | BTC,ETH,SOL | 459 | 459 | 0 | -$1,208.84 | -40.29% | 1.5% |
| W-Wed | BTC,ETH,SOL | 459 | 459 | 0 | -$1,209.51 | -40.32% | 2.0% |
| W-Thu | BTC,ETH,SOL | 459 | 459 | 0 | -$1,211.92 | -40.40% | 1.5% |
| W-Fri | BTC,ETH,SOL | 456 | 456 | 0 | -$1,210.34 | -40.34% | 1.8% |
| W-Sat | BTC,ETH,SOL | 456 | 456 | 0 | -$1,208.49 | -40.28% | 1.5% |
| W-Sun | BTC,ETH,SOL | 456 | 456 | 0 | -$1,211.35 | -40.38% | 1.5% |
| B-Mon | BTC,ETH,SOL | 228 | 228 | 0 | -$1,205.15 | -40.17% | 1.8% |
| B-Tue | BTC,ETH,SOL | 231 | 231 | 0 | -$1,206.32 | -40.21% | 1.7% |
| B-Wed | BTC,ETH,SOL | 231 | 231 | 0 | -$1,215.94 | -40.53% | 2.2% |
| B-Thu | BTC,ETH,SOL | 231 | 231 | 0 | -$1,215.74 | -40.52% | 1.3% |
| B-Fri | BTC,ETH,SOL | 228 | 228 | 0 | -$1,213.56 | -40.45% | 1.8% |
| B-Sat | BTC,ETH,SOL | 228 | 228 | 0 | -$1,207.63 | -40.25% | 1.8% |
| B-Sun | BTC,ETH,SOL | 228 | 228 | 0 | -$1,210.51 | -40.35% | 1.8% |
| M1 | BTC,ETH,SOL | 105 | 105 | 0 | -$1,201.49 | -40.05% | 1.0% |
| M2 | BTC,ETH,SOL | 210 | 210 | 0 | -$1,207.97 | -40.27% | 1.0% |
| B1 | BTC,ETH,SOL | 228 | 228 | 0 | -$1,213.56 | -40.45% | 1.8% |

| variant | coin | scheduled | filled | net $ | return | max drawdown | Sharpe (daily x sqrt365) | win rate |
|---|---|---:|---:|---:|---:|---:|---:|---|
| W-Mon | BTC | 152 | 152 | -$332.85 | -33.28% | -52.03% | -0.407 | 3.9% |
| W-Mon | ETH | 152 | 152 | -$409.38 | -40.94% | -58.07% | -0.346 | 0.7% |
| W-Mon | SOL | 152 | 152 | -$465.81 | -46.58% | -60.52% | -0.366 | 0.7% |
| W-Tue | BTC | 153 | 153 | -$331.79 | -33.18% | -52.08% | -0.403 | 4.6% |
| W-Tue | ETH | 153 | 153 | -$410.74 | -41.07% | -58.12% | -0.347 | 0.0% |
| W-Tue | SOL | 153 | 153 | -$466.31 | -46.63% | -60.61% | -0.365 | 0.0% |
| W-Wed | BTC | 153 | 153 | -$331.93 | -33.19% | -52.09% | -0.404 | 4.6% |
| W-Wed | ETH | 153 | 153 | -$411.42 | -41.14% | -58.13% | -0.349 | 0.7% |
| W-Wed | SOL | 153 | 153 | -$466.15 | -46.62% | -60.58% | -0.365 | 0.7% |
| W-Thu | BTC | 153 | 153 | -$332.62 | -33.26% | -51.99% | -0.407 | 3.9% |
| W-Thu | ETH | 153 | 153 | -$413.08 | -41.31% | -58.03% | -0.355 | 0.0% |
| W-Thu | SOL | 153 | 153 | -$466.22 | -46.62% | -60.42% | -0.368 | 0.7% |
| W-Fri | BTC | 152 | 152 | -$331.94 | -33.19% | -52.07% | -0.402 | 3.9% |
| W-Fri | ETH | 152 | 152 | -$411.39 | -41.14% | -58.07% | -0.348 | 0.0% |
| W-Fri | SOL | 152 | 152 | -$467.01 | -46.70% | -60.55% | -0.365 | 1.3% |
| W-Sat | BTC | 152 | 152 | -$331.82 | -33.18% | -51.97% | -0.403 | 3.9% |
| W-Sat | ETH | 152 | 152 | -$410.45 | -41.05% | -57.98% | -0.347 | 0.0% |
| W-Sat | SOL | 152 | 152 | -$466.22 | -46.62% | -60.47% | -0.365 | 0.7% |
| W-Sun | BTC | 152 | 152 | -$332.59 | -33.26% | -51.98% | -0.405 | 3.9% |
| W-Sun | ETH | 152 | 152 | -$411.53 | -41.15% | -57.99% | -0.350 | 0.0% |
| W-Sun | SOL | 152 | 152 | -$467.23 | -46.72% | -60.46% | -0.369 | 0.7% |
| B-Mon | BTC | 76 | 76 | -$329.79 | -32.98% | -52.18% | -0.396 | 3.9% |
| B-Mon | ETH | 76 | 76 | -$409.10 | -40.91% | -58.25% | -0.341 | 0.0% |
| B-Mon | SOL | 76 | 76 | -$466.25 | -46.63% | -60.81% | -0.360 | 1.3% |
| B-Tue | BTC | 77 | 77 | -$331.77 | -33.18% | -51.94% | -0.404 | 5.2% |
| B-Tue | ETH | 77 | 77 | -$409.20 | -40.92% | -57.95% | -0.346 | 0.0% |
| B-Tue | SOL | 77 | 77 | -$465.36 | -46.54% | -60.37% | -0.366 | 0.0% |
| B-Wed | BTC | 77 | 77 | -$334.03 | -33.40% | -52.04% | -0.410 | 5.2% |
| B-Wed | ETH | 77 | 77 | -$412.82 | -41.28% | -58.05% | -0.354 | 1.3% |
| B-Wed | SOL | 77 | 77 | -$469.09 | -46.91% | -60.55% | -0.374 | 0.0% |
| B-Thu | BTC | 77 | 77 | -$333.83 | -33.38% | -51.94% | -0.410 | 3.9% |
| B-Thu | ETH | 77 | 77 | -$413.90 | -41.39% | -57.94% | -0.358 | 0.0% |
| B-Thu | SOL | 77 | 77 | -$468.01 | -46.80% | -60.36% | -0.373 | 0.0% |
| B-Fri | BTC | 76 | 76 | -$330.82 | -33.08% | -52.14% | -0.396 | 3.9% |
| B-Fri | ETH | 76 | 76 | -$412.65 | -41.26% | -58.19% | -0.346 | 0.0% |
| B-Fri | SOL | 76 | 76 | -$470.10 | -47.01% | -60.63% | -0.367 | 1.3% |
| B-Sat | BTC | 76 | 76 | -$329.93 | -32.99% | -51.98% | -0.396 | 3.9% |
| B-Sat | ETH | 76 | 76 | -$410.44 | -41.04% | -58.02% | -0.343 | 0.0% |
| B-Sat | SOL | 76 | 76 | -$467.26 | -46.73% | -60.55% | -0.363 | 1.3% |
| B-Sun | BTC | 76 | 76 | -$330.75 | -33.08% | -52.11% | -0.398 | 3.9% |
| B-Sun | ETH | 76 | 76 | -$411.60 | -41.16% | -58.16% | -0.345 | 0.0% |
| B-Sun | SOL | 76 | 76 | -$468.16 | -46.82% | -60.73% | -0.364 | 1.3% |
| M1 | BTC | 35 | 35 | -$331.72 | -33.17% | -51.45% | -0.417 | 2.9% |
| M1 | ETH | 35 | 35 | -$405.99 | -40.60% | -57.33% | -0.355 | 0.0% |
| M1 | SOL | 35 | 35 | -$463.78 | -46.38% | -59.92% | -0.383 | 0.0% |
| M2 | BTC | 70 | 70 | -$333.26 | -33.33% | -51.77% | -0.412 | 2.9% |
| M2 | ETH | 70 | 70 | -$410.04 | -41.00% | -57.74% | -0.354 | 0.0% |
| M2 | SOL | 70 | 70 | -$464.67 | -46.47% | -60.16% | -0.372 | 0.0% |
| B1 | BTC | 76 | 76 | -$330.82 | -33.08% | -52.14% | -0.396 | 3.9% |
| B1 | ETH | 76 | 76 | -$412.65 | -41.26% | -58.19% | -0.346 | 0.0% |
| B1 | SOL | 76 | 76 | -$470.10 | -47.01% | -60.63% | -0.367 | 1.3% |

**Buy-and-hold (C3, lump sum at window start, one Kraken pass/fail round trip)**

| coin | net $ | return | max drawdown | Sharpe |
|---|---:|---:|---:|---:|
| BTC | $181.60 | 18.16% | -59.31% | 0.355 |
| ETH | -$338.69 | -33.87% | -67.80% | 0.121 |
| SOL | -$376.33 | -37.63% | -77.23% | 0.192 |

Pooled C3 net $ (pf): -$533.42.

Random-weekday control (1000 draws; one buy per Denver week on a random weekday): pooled net $ median -$1,209.82, 5th..95th -$1,215.99 .. -$1,203.65.

**Weekly vs M1, Block B** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M1 | -$6.54 | -0.12 | 36 | 0.9050 | [-$111.08, $94.86] | 0.3147 |
| W-Tue | M1 | -$7.35 | -0.12 | 36 | 0.9024 | [-$124.15, $110.37] | 0.3996 |
| W-Wed | M1 | -$8.01 | -0.13 | 36 | 0.9017 | [-$128.13, $111.29] | 0.4605 |
| W-Thu | M1 | -$10.43 | -0.19 | 36 | 0.8521 | [-$116.58, $90.70] | 0.7143 |
| W-Fri | M1 | -$8.85 | -0.15 | 36 | 0.8809 | [-$120.10, $101.88] | 0.5644 |
| W-Sat | M1 | -$7.00 | -0.13 | 36 | 0.8975 | [-$114.27, $99.85] | 0.3656 |
| W-Sun | M1 | -$9.86 | -0.19 | 36 | 0.8452 | [-$112.18, $89.73] | 0.6583 |

**Weekly vs M2, Block B** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M2 | -$0.06 | -0.00 | 36 | 0.9982 | [-$52.86, $53.25] | 0.3147 |
| W-Tue | M2 | -$0.87 | -0.03 | 36 | 0.9806 | [-$65.12, $65.31] | 0.3996 |
| W-Wed | M2 | -$1.54 | -0.04 | 36 | 0.9651 | [-$68.95, $65.90] | 0.4605 |
| W-Thu | M2 | -$3.95 | -0.15 | 36 | 0.8823 | [-$54.90, $49.92] | 0.7143 |
| W-Fri | M2 | -$2.37 | -0.08 | 36 | 0.9400 | [-$61.34, $56.55] | 0.5644 |
| W-Sat | M2 | -$0.52 | -0.02 | 36 | 0.9853 | [-$55.13, $53.95] | 0.3656 |
| W-Sun | M2 | -$3.38 | -0.14 | 36 | 0.8961 | [-$51.69, $45.44] | 0.6583 |

**Weekly vs B1, Block B** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | B1 | $5.53 | 0.33 | 36 | 0.7471 | [-$26.59, $39.46] | 0.3147 |
| W-Tue | B1 | $4.72 | 0.31 | 36 | 0.7472 | [-$24.02, $33.86] | 0.3996 |
| W-Wed | B1 | $4.06 | 0.26 | 36 | 0.7983 | [-$26.48, $33.43] | 0.4605 |
| W-Thu | B1 | $1.64 | 0.09 | 36 | 0.9272 | [-$32.52, $35.14] | 0.7143 |
| W-Fri | B1 | $3.23 | 0.35 | 36 | 0.7337 | [-$13.75, $22.02] | 0.5644 |
| W-Sat | B1 | $5.07 | 0.39 | 36 | 0.7055 | [-$19.84, $31.62] | 0.3656 |
| W-Sun | B1 | $2.21 | 0.14 | 36 | 0.8919 | [-$28.09, $33.70] | 0.6583 |

**Weekly vs the same weekday biweekly, Block B** (paired monthly differences, pooled)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | B-Mon | -$2.88 | -0.13 | 36 | 0.8962 | [-$45.08, $40.44] | 0.3147 |
| W-Tue | B-Tue | -$2.52 | -0.19 | 36 | 0.8471 | [-$27.37, $22.43] | 0.3996 |
| W-Wed | B-Wed | $6.43 | 0.36 | 36 | 0.7178 | [-$28.13, $41.91] | 0.4605 |
| W-Thu | B-Thu | $3.82 | 0.26 | 36 | 0.7876 | [-$24.30, $31.84] | 0.7143 |
| W-Fri | B-Fri | $3.23 | 0.35 | 36 | 0.7281 | [-$13.28, $21.32] | 0.5644 |
| W-Sat | B-Sat | -$0.87 | -0.07 | 36 | 0.9433 | [-$25.29, $22.54] | 0.3656 |
| W-Sun | B-Sun | -$0.84 | -0.05 | 36 | 0.9602 | [-$33.30, $32.08] | 0.6583 |

**Biweekly vs M1, Block B** (descriptive; Holm(7) adjusted p in results.json)

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| B-Mon | M1 | -$3.66 | -0.05 | 36 | 0.9605 | [-$148.22, $136.38] | 0.1069 |
| B-Tue | M1 | -$4.83 | -0.08 | 36 | 0.9334 | [-$116.77, $109.22] | 0.1828 |
| B-Wed | M1 | -$14.45 | -0.26 | 36 | 0.7988 | [-$122.18, $93.98] | 0.9471 |
| B-Thu | M1 | -$14.25 | -0.28 | 36 | 0.7905 | [-$115.38, $86.40] | 0.9381 |
| B-Fri | M1 | -$12.07 | -0.19 | 36 | 0.8512 | [-$132.26, $105.59] | 0.8342 |
| B-Sat | M1 | -$6.14 | -0.09 | 36 | 0.9268 | [-$133.44, $120.32] | 0.2937 |
| B-Sun | M1 | -$9.02 | -0.14 | 36 | 0.8927 | [-$133.95, $115.81] | 0.5854 |

**Cost rows: delta vs M1 by cost row, Block B** (Kraken pf is the primary; the others are sensitivity and never rescue a failure)

| variant | delta vs M1, gross | delta vs M1, pf | delta vs M1, pf2x | delta vs M1, maker | delta vs M1, bus | delta vs M1, bus2x |
|---|---:|---:|---:|---:|---:|---:|
| W-Mon | -$6.65 | -$6.54 | -$6.44 | -$6.59 | -$6.64 | -$6.64 |
| W-Tue | -$7.47 | -$7.35 | -$7.23 | -$7.41 | -$7.46 | -$7.46 |
| W-Wed | -$8.15 | -$8.01 | -$7.88 | -$8.08 | -$8.14 | -$8.13 |
| W-Thu | -$10.60 | -$10.43 | -$10.26 | -$10.51 | -$10.59 | -$10.58 |
| W-Fri | -$8.99 | -$8.85 | -$8.70 | -$8.92 | -$8.98 | -$8.98 |
| W-Sat | -$7.12 | -$7.00 | -$6.89 | -$7.06 | -$7.11 | -$7.11 |
| W-Sun | -$10.02 | -$9.86 | -$9.70 | -$9.94 | -$10.01 | -$10.00 |
| B-Mon | -$3.72 | -$3.66 | -$3.60 | -$3.69 | -$3.72 | -$3.71 |
| B-Tue | -$4.91 | -$4.83 | -$4.75 | -$4.87 | -$4.91 | -$4.90 |
| B-Wed | -$14.68 | -$14.45 | -$14.21 | -$14.56 | -$14.67 | -$14.66 |
| B-Thu | -$14.48 | -$14.25 | -$14.02 | -$14.36 | -$14.47 | -$14.46 |
| B-Fri | -$12.27 | -$12.07 | -$11.88 | -$12.17 | -$12.26 | -$12.25 |
| B-Sat | -$6.24 | -$6.14 | -$6.04 | -$6.18 | -$6.23 | -$6.23 |
| B-Sun | -$9.17 | -$9.02 | -$8.87 | -$9.09 | -$9.16 | -$9.15 |

## 5. Descriptive windows (fresh $1,000 per coin; never gated)

**ten_year (2017-01-01 .. 2026-12-04, includes the holdout)** (Kraken pass/fail row, $1,000 per coin per window; pooled = sum of the coin books)

| variant | coins | scheduled | filled | skipped | net $ pooled | return on capital | win rate (buys net > 0) |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | BTC,ETH,SOL | 1321 | 1321 | 0 | $9,543.76 | 318.13% | 51.8% |
| W-Tue | BTC,ETH,SOL | 1321 | 1320 | 1 | $9,173.86 | 305.80% | 51.4% |
| W-Wed | BTC,ETH,SOL | 1321 | 1321 | 0 | $9,319.53 | 310.65% | 51.6% |
| W-Thu | BTC,ETH,SOL | 1322 | 1321 | 1 | $9,296.00 | 309.87% | 51.2% |
| W-Fri | BTC,ETH,SOL | 1319 | 1318 | 1 | $9,273.12 | 309.10% | 51.7% |
| W-Sat | BTC,ETH,SOL | 1319 | 1319 | 0 | $9,250.14 | 308.34% | 51.7% |
| W-Sun | BTC,ETH,SOL | 1321 | 1321 | 0 | $9,605.85 | 320.20% | 51.9% |
| B-Mon | BTC,ETH,SOL | 661 | 661 | 0 | $9,880.73 | 329.36% | 51.4% |
| B-Tue | BTC,ETH,SOL | 661 | 661 | 0 | $9,688.33 | 322.94% | 51.4% |
| B-Wed | BTC,ETH,SOL | 661 | 661 | 0 | $9,468.70 | 315.62% | 51.7% |
| B-Thu | BTC,ETH,SOL | 661 | 660 | 1 | $9,282.59 | 309.42% | 51.5% |
| B-Fri | BTC,ETH,SOL | 661 | 661 | 0 | $9,266.58 | 308.89% | 52.0% |
| B-Sat | BTC,ETH,SOL | 661 | 661 | 0 | $9,341.08 | 311.37% | 52.2% |
| B-Sun | BTC,ETH,SOL | 661 | 661 | 0 | $9,931.39 | 331.05% | 51.6% |
| M1 | BTC,ETH,SOL | 306 | 306 | 0 | $10,361.21 | 345.37% | 51.6% |
| M2 | BTC,ETH,SOL | 609 | 609 | 0 | $9,999.67 | 333.32% | 51.6% |
| B1 | BTC,ETH,SOL | 661 | 661 | 0 | $9,266.58 | 308.89% | 52.0% |

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M1 | -$817.45 | -0.37 | 120 | 0.7124 | [-$5,212.72, $3,520.39] | 0.1029 |
| W-Tue | M1 | -$1,187.35 | -0.36 | 120 | 0.7154 | [-$7,543.74, $5,023.36] | 0.8941 |
| W-Wed | M1 | -$1,041.68 | -0.37 | 120 | 0.6992 | [-$6,542.33, $4,279.50] | 0.5564 |
| W-Thu | M1 | -$1,065.21 | -0.37 | 120 | 0.7087 | [-$6,730.69, $4,528.15] | 0.6523 |
| W-Fri | M1 | -$1,088.09 | -0.37 | 120 | 0.7242 | [-$6,791.12, $4,638.38] | 0.7592 |
| W-Sat | M1 | -$1,111.07 | -0.37 | 120 | 0.7152 | [-$7,105.59, $4,704.88] | 0.8162 |
| W-Sun | M1 | -$755.36 | -0.36 | 120 | 0.7194 | [-$4,856.25, $3,352.40] | 0.0889 |

**pre2022_unseen (2017-01-01 .. 2022-01-01; SOL only from its listing)** (Kraken pass/fail row, $1,000 per coin per window; pooled = sum of the coin books)

| variant | coins | scheduled | filled | skipped | net $ pooled | return on capital | win rate (buys net > 0) |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | BTC,ETH,SOL | 550 | 550 | 0 | $34,617.50 | 1153.92% | 90.5% |
| W-Tue | BTC,ETH,SOL | 550 | 549 | 1 | $33,046.88 | 1101.56% | 90.3% |
| W-Wed | BTC,ETH,SOL | 550 | 550 | 0 | $33,773.56 | 1125.79% | 90.7% |
| W-Thu | BTC,ETH,SOL | 551 | 550 | 1 | $33,560.77 | 1118.69% | 90.2% |
| W-Fri | BTC,ETH,SOL | 551 | 550 | 1 | $33,414.60 | 1113.82% | 89.6% |
| W-Sat | BTC,ETH,SOL | 548 | 548 | 0 | $33,458.75 | 1115.29% | 90.0% |
| W-Sun | BTC,ETH,SOL | 550 | 550 | 0 | $34,852.01 | 1161.73% | 89.6% |
| B-Mon | BTC,ETH,SOL | 276 | 276 | 0 | $35,987.87 | 1199.60% | 90.2% |
| B-Tue | BTC,ETH,SOL | 276 | 276 | 0 | $35,375.88 | 1179.20% | 89.9% |
| B-Wed | BTC,ETH,SOL | 276 | 276 | 0 | $34,334.54 | 1144.48% | 90.6% |
| B-Thu | BTC,ETH,SOL | 277 | 276 | 1 | $33,299.97 | 1110.00% | 90.2% |
| B-Fri | BTC,ETH,SOL | 277 | 277 | 0 | $33,255.87 | 1108.53% | 89.9% |
| B-Sat | BTC,ETH,SOL | 274 | 274 | 0 | $33,940.65 | 1131.36% | 90.5% |
| B-Sun | BTC,ETH,SOL | 276 | 276 | 0 | $36,138.02 | 1204.60% | 88.8% |
| M1 | BTC,ETH,SOL | 126 | 126 | 0 | $38,441.47 | 1281.38% | 92.1% |
| M2 | BTC,ETH,SOL | 252 | 252 | 0 | $36,516.25 | 1217.21% | 90.5% |
| B1 | BTC,ETH,SOL | 277 | 277 | 0 | $33,255.87 | 1108.53% | 89.9% |

| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |
|---|---|---:|---:|---:|---:|---|---:|
| W-Mon | M1 | -$3,823.97 | -1.45 | 60 | 0.1554 | [-$9,079.24, $1,123.79] | 0.1329 |
| W-Tue | M1 | -$5,394.59 | -1.45 | 60 | 0.1580 | [-$12,762.35, $1,670.53] | 0.8561 |
| W-Wed | M1 | -$4,667.91 | -1.46 | 60 | 0.1519 | [-$10,878.35, $1,378.42] | 0.5065 |
| W-Thu | M1 | -$4,880.70 | -1.46 | 60 | 0.1475 | [-$11,379.03, $1,514.06] | 0.6893 |
| W-Fri | M1 | -$5,026.87 | -1.46 | 60 | 0.1523 | [-$11,913.85, $1,533.09] | 0.7752 |
| W-Sat | M1 | -$4,982.72 | -1.46 | 60 | 0.1525 | [-$11,645.86, $1,552.46] | 0.7532 |
| W-Sun | M1 | -$3,589.46 | -1.45 | 60 | 0.1531 | [-$8,523.08, $1,177.34] | 0.1329 |

## 6. Market-conditions split (the Owner's 12:54 MST standing rule; descriptive only; never changes a verdict)

**block_A** (descriptive only; buys held to block end; cells with n < 30 are marked too few to judge; labels per REGIME-RULE View 1)

| variant | regime | n | mean gross | mean net (Kraken) | mean BUS-like (gross - 0.10%) | win rate (net) | judge |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | Rising | 391 | 721.98% | 708.56% | 721.88% | 81.1% | ok |
| W-Mon | Sideways | 210 | 852.24% | 836.75% | 852.14% | 88.1% | ok |
| W-Mon | Falling | 251 | 690.40% | 677.54% | 690.30% | 91.2% | ok |
| W-Mon | Unlabeled | 13 | 149.17% | 145.13% | 149.07% | 84.6% | too few to judge |
| W-Tue | Rising | 387 | 721.15% | 707.74% | 721.05% | 81.1% | ok |
| W-Tue | Sideways | 211 | 750.29% | 736.46% | 750.19% | 89.1% | ok |
| W-Tue | Falling | 250 | 678.73% | 666.06% | 678.63% | 90.4% | ok |
| W-Tue | Unlabeled | 13 | 154.93% | 150.79% | 154.83% | 76.9% | too few to judge |
| W-Wed | Rising | 386 | 764.63% | 750.52% | 764.53% | 80.3% | ok |
| W-Wed | Sideways | 217 | 860.74% | 845.12% | 860.64% | 89.9% | ok |
| W-Wed | Falling | 246 | 558.36% | 547.64% | 558.26% | 90.2% | ok |
| W-Wed | Unlabeled | 13 | 151.67% | 147.59% | 151.57% | 76.9% | too few to judge |
| W-Thu | Rising | 396 | 750.90% | 737.01% | 750.80% | 80.1% | ok |
| W-Thu | Sideways | 206 | 744.63% | 730.89% | 744.53% | 89.3% | ok |
| W-Thu | Falling | 248 | 672.96% | 660.39% | 672.86% | 89.9% | ok |
| W-Thu | Unlabeled | 12 | 159.96% | 155.74% | 159.86% | 83.3% | too few to judge |
| W-Fri | Rising | 386 | 743.89% | 730.12% | 743.79% | 79.3% | ok |
| W-Fri | Sideways | 217 | 730.95% | 717.43% | 730.85% | 89.9% | ok |
| W-Fri | Falling | 246 | 684.36% | 671.60% | 684.26% | 92.3% | ok |
| W-Fri | Unlabeled | 13 | 153.78% | 149.66% | 153.68% | 84.6% | too few to judge |
| W-Sat | Rising | 384 | 746.28% | 732.47% | 746.18% | 81.0% | ok |
| W-Sat | Sideways | 224 | 721.56% | 708.19% | 721.46% | 88.4% | ok |
| W-Sat | Falling | 242 | 677.68% | 665.04% | 677.58% | 92.6% | ok |
| W-Sat | Unlabeled | 13 | 152.67% | 148.57% | 152.57% | 84.6% | too few to judge |
| W-Sun | Rising | 390 | 734.13% | 720.51% | 734.03% | 81.3% | ok |
| W-Sun | Sideways | 209 | 748.07% | 734.27% | 747.97% | 87.6% | ok |
| W-Sun | Falling | 253 | 774.19% | 759.98% | 774.09% | 93.3% | ok |
| W-Sun | Unlabeled | 13 | 151.68% | 147.60% | 151.58% | 84.6% | too few to judge |
| M1 | Rising | 88 | 717.80% | 704.45% | 717.70% | 79.5% | ok |
| M1 | Sideways | 59 | 768.22% | 754.08% | 768.12% | 88.1% | ok |
| M1 | Falling | 51 | 1025.33% | 1007.05% | 1025.23% | 90.2% | ok |
| M1 | Unlabeled | 3 | 139.15% | 135.27% | 139.05% | 66.7% | too few to judge |
| M2 | Rising | 176 | 812.04% | 797.16% | 811.94% | 81.2% | ok |
| M2 | Sideways | 108 | 552.46% | 541.83% | 552.36% | 85.2% | ok |
| M2 | Falling | 109 | 961.39% | 944.14% | 961.29% | 91.7% | ok |
| M2 | Unlabeled | 6 | 130.06% | 126.33% | 129.96% | 66.7% | too few to judge |

**block_A biweekly** (descriptive only; buys held to block end; cells with n < 30 are marked too few to judge; labels per REGIME-RULE View 1)

| variant | regime | n | mean gross | mean net (Kraken) | mean BUS-like (gross - 0.10%) | win rate (net) | judge |
|---|---|---:|---:|---:|---:|---:|---|
| B-Mon | Rising | 197 | 702.51% | 689.41% | 702.41% | 80.2% | ok |
| B-Mon | Sideways | 102 | 773.41% | 759.19% | 773.31% | 90.2% | ok |
| B-Mon | Falling | 127 | 883.38% | 867.40% | 883.28% | 91.3% | ok |
| B-Mon | Unlabeled | 7 | 144.81% | 140.83% | 144.71% | 85.7% | too few to judge |
| B-Tue | Rising | 196 | 696.65% | 683.64% | 696.55% | 81.6% | ok |
| B-Tue | Sideways | 103 | 736.97% | 723.35% | 736.87% | 89.3% | ok |
| B-Tue | Falling | 126 | 877.91% | 862.02% | 877.81% | 90.5% | ok |
| B-Tue | Unlabeled | 7 | 157.14% | 152.97% | 157.04% | 71.4% | too few to judge |
| B-Wed | Rising | 187 | 807.36% | 792.55% | 807.26% | 81.3% | ok |
| B-Wed | Sideways | 114 | 718.05% | 704.75% | 717.95% | 88.6% | ok |
| B-Wed | Falling | 124 | 663.45% | 651.03% | 663.35% | 91.1% | ok |
| B-Wed | Unlabeled | 7 | 144.16% | 140.19% | 144.06% | 71.4% | too few to judge |
| B-Thu | Rising | 198 | 759.22% | 745.20% | 759.12% | 78.8% | ok |
| B-Thu | Sideways | 106 | 708.97% | 695.81% | 708.87% | 89.6% | ok |
| B-Thu | Falling | 122 | 679.85% | 667.17% | 679.75% | 90.2% | ok |
| B-Thu | Unlabeled | 6 | 154.13% | 150.01% | 154.03% | 83.3% | too few to judge |
| B-Fri | Rising | 188 | 758.68% | 744.66% | 758.58% | 79.8% | ok |
| B-Fri | Sideways | 113 | 693.48% | 680.57% | 693.38% | 87.6% | ok |
| B-Fri | Falling | 125 | 687.39% | 674.58% | 687.29% | 92.0% | ok |
| B-Fri | Unlabeled | 7 | 149.90% | 145.84% | 149.80% | 85.7% | too few to judge |
| B-Sat | Rising | 189 | 773.66% | 759.41% | 773.56% | 82.5% | ok |
| B-Sat | Sideways | 115 | 688.47% | 675.64% | 688.37% | 86.1% | ok |
| B-Sat | Falling | 122 | 690.76% | 677.90% | 690.66% | 92.6% | ok |
| B-Sat | Unlabeled | 7 | 151.55% | 147.47% | 151.45% | 85.7% | too few to judge |
| B-Sun | Rising | 196 | 718.51% | 705.15% | 718.41% | 80.1% | ok |
| B-Sun | Sideways | 107 | 758.90% | 744.92% | 758.80% | 90.7% | ok |
| B-Sun | Falling | 123 | 885.22% | 869.21% | 885.12% | 93.5% | ok |
| B-Sun | Unlabeled | 7 | 144.80% | 140.83% | 144.70% | 85.7% | too few to judge |
| B1 | Rising | 188 | 758.68% | 744.66% | 758.58% | 79.8% | ok |
| B1 | Sideways | 113 | 693.48% | 680.57% | 693.38% | 87.6% | ok |
| B1 | Falling | 125 | 687.39% | 674.58% | 687.29% | 92.0% | ok |
| B1 | Unlabeled | 7 | 149.90% | 145.84% | 149.80% | 85.7% | too few to judge |

**block_B** (descriptive only; buys held to block end; cells with n < 30 are marked too few to judge; labels per REGIME-RULE View 1)

| variant | regime | n | mean gross | mean net (Kraken) | mean BUS-like (gross - 0.10%) | win rate (net) | judge |
|---|---|---:|---:|---:|---:|---:|---|
| W-Mon | Rising | 185 | -45.93% | -46.82% | -46.03% | 3.2% | ok |
| W-Mon | Sideways | 122 | -38.41% | -39.42% | -38.51% | 0.0% | ok |
| W-Mon | Falling | 149 | -31.73% | -32.84% | -31.83% | 1.3% | ok |
| W-Tue | Rising | 193 | -45.38% | -46.27% | -45.48% | 3.6% | ok |
| W-Tue | Sideways | 122 | -38.99% | -39.99% | -39.09% | 0.0% | ok |
| W-Tue | Falling | 144 | -31.44% | -32.56% | -31.54% | 0.0% | ok |
| W-Wed | Rising | 190 | -45.24% | -46.14% | -45.34% | 3.7% | ok |
| W-Wed | Sideways | 123 | -39.17% | -40.16% | -39.27% | 0.0% | ok |
| W-Wed | Falling | 146 | -31.78% | -32.89% | -31.88% | 1.4% | ok |
| W-Thu | Rising | 188 | -45.25% | -46.14% | -45.35% | 3.2% | ok |
| W-Thu | Sideways | 127 | -40.16% | -41.14% | -40.26% | 0.0% | ok |
| W-Thu | Falling | 144 | -31.14% | -32.26% | -31.24% | 0.7% | ok |
| W-Fri | Rising | 181 | -45.59% | -46.48% | -45.69% | 3.3% | ok |
| W-Fri | Sideways | 127 | -39.78% | -40.77% | -39.88% | 0.0% | ok |
| W-Fri | Falling | 148 | -31.37% | -32.49% | -31.47% | 1.4% | ok |
| W-Sat | Rising | 178 | -45.27% | -46.16% | -45.37% | 3.4% | ok |
| W-Sat | Sideways | 137 | -39.52% | -40.50% | -39.62% | 0.0% | ok |
| W-Sat | Falling | 141 | -31.55% | -32.66% | -31.65% | 0.7% | ok |
| W-Sun | Rising | 181 | -45.46% | -46.35% | -45.56% | 3.3% | ok |
| W-Sun | Sideways | 133 | -39.08% | -40.07% | -39.18% | 0.0% | ok |
| W-Sun | Falling | 142 | -31.96% | -33.06% | -32.06% | 0.7% | ok |
| M1 | Rising | 43 | -46.77% | -47.64% | -46.87% | 2.3% | ok |
| M1 | Sideways | 28 | -36.49% | -37.53% | -36.59% | 0.0% | too few to judge |
| M1 | Falling | 34 | -31.43% | -32.54% | -31.53% | 0.0% | ok |
| M2 | Rising | 84 | -46.29% | -47.16% | -46.39% | 2.4% | ok |
| M2 | Sideways | 64 | -36.96% | -38.00% | -37.06% | 0.0% | ok |
| M2 | Falling | 62 | -32.17% | -33.28% | -32.27% | 0.0% | ok |

**block_B biweekly** (descriptive only; buys held to block end; cells with n < 30 are marked too few to judge; labels per REGIME-RULE View 1)

| variant | regime | n | mean gross | mean net (Kraken) | mean BUS-like (gross - 0.10%) | win rate (net) | judge |
|---|---|---:|---:|---:|---:|---:|---|
| B-Mon | Rising | 94 | -45.63% | -46.52% | -45.73% | 3.2% | ok |
| B-Mon | Sideways | 59 | -38.17% | -39.18% | -38.27% | 0.0% | ok |
| B-Mon | Falling | 75 | -31.90% | -33.01% | -32.00% | 1.3% | ok |
| B-Tue | Rising | 94 | -45.64% | -46.53% | -45.74% | 4.3% | ok |
| B-Tue | Sideways | 65 | -39.12% | -40.12% | -39.22% | 0.0% | ok |
| B-Tue | Falling | 72 | -30.93% | -32.06% | -31.03% | 0.0% | ok |
| B-Wed | Rising | 97 | -45.87% | -46.75% | -45.97% | 4.1% | ok |
| B-Wed | Sideways | 64 | -39.06% | -40.05% | -39.16% | 0.0% | ok |
| B-Wed | Falling | 70 | -31.24% | -32.36% | -31.34% | 1.4% | ok |
| B-Thu | Rising | 98 | -45.93% | -46.81% | -46.03% | 3.1% | ok |
| B-Thu | Sideways | 65 | -39.65% | -40.63% | -39.75% | 0.0% | ok |
| B-Thu | Falling | 68 | -30.24% | -31.38% | -30.34% | 0.0% | ok |
| B-Fri | Rising | 95 | -46.15% | -47.03% | -46.25% | 3.2% | ok |
| B-Fri | Sideways | 61 | -39.53% | -40.52% | -39.63% | 0.0% | ok |
| B-Fri | Falling | 72 | -30.60% | -31.73% | -30.70% | 1.4% | ok |
| B-Sat | Rising | 91 | -44.87% | -45.77% | -44.97% | 3.3% | ok |
| B-Sat | Sideways | 68 | -40.00% | -40.98% | -40.10% | 0.0% | ok |
| B-Sat | Falling | 69 | -31.16% | -32.28% | -31.26% | 1.4% | ok |
| B-Sun | Rising | 92 | -44.95% | -45.85% | -45.05% | 3.3% | ok |
| B-Sun | Sideways | 67 | -39.41% | -40.40% | -39.51% | 0.0% | ok |
| B-Sun | Falling | 69 | -31.88% | -32.99% | -31.98% | 1.4% | ok |
| B1 | Rising | 95 | -46.15% | -47.03% | -46.25% | 3.2% | ok |
| B1 | Sideways | 61 | -39.53% | -40.52% | -39.63% | 0.0% | ok |
| B1 | Falling | 72 | -30.60% | -31.73% | -30.70% | 1.4% | ok |

Chart: <brain-root>/findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png

Per-buy output files: results/per-buy-block_A.csv and results/per-buy-block_B.csv (variant, block, coin, entry and exit time, gross, net, BUS-like, regime).

## 7. Not measured / limits

- Historical Kraken spreads and fee tiers: not measured (one 2026-12-03 snapshot proxy for all years; Coinbase prices with Kraken costs).
- SOL starts at its first full Denver day after its first Coinbase 1h bar (2021-06-17); earlier SOL is not measured.
- Skipped buys (missing or zero-volume placeholder 1h bar) leave their cash undeployed (M-0008 rule); counts per variant are in the books tables.
- Survivorship: BTC, ETH, SOL only, the 2026 survivors.
- Biweekly phase is fixed by each window's first weekday occurrence; the other 14-day phase is not measured.
