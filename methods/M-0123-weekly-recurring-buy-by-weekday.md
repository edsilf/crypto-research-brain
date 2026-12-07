# M-0123 Weekly recurring buy by weekday (WEEKLY-DOW)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This plan makes one recurring buy per week at 1 AM Mountain Time, testing each weekday Monday through Sunday against buying on the 1st, buying on the 1st and 15th, and a every-other-week schedule. The idea is that a particular weekday might be a slightly better habit than the monthly 1st. No weekly weekday beat the monthly plan on the official after-fee comparison in either the earlier stretch or the later check period. Sunday was the least-bad weekday in the earlier stretch and still did not beat the monthly plan; in the later period the Sunday weekly plan lost a bit more than a thousand dollars and was almost the same as the monthly plan (a few dollars worse). Changing the weekday has not shown a reliable edge so far.

| Field | Detail |
|---|---|
| Also known as | WEEKLY-DOW; W-Mon; W-Tue; W-Wed; W-Thu; W-Fri; W-Sat; W-Sun; B-Sun; B-Mon |
| What it is | One recurring buy per week at 01:00 America/Denver on each weekday Monday through Sunday, compared with M1 (primary), M2, B1 and the same-day biweekly schedule, on BTC, ETH and SOL over the ten-year window. Label: ACCUMULATION SCREEN, info-only. The 7 weekly weekdays are the gated family (Holm m = 7); the 7 biweekly weekdays are descriptive only. |
| Where the idea came from | the Owner's request, Dec 5, 2026, 1:12 PM MST (relayed by Brain Architect, then Lead Brain): one recurring buy per week on each weekday Mon..Sun vs M1, M2 and biweekly over the ten-year window. |
| Suggested by | the Owner (via Brain Architect and Lead Brain), Dec 5, 2026, 1:12 PM MST |
| Pre-registered / locked | PREREG sha 75b9a64bbdcb… logged 1:27 PM MST Dec 5, 2026; CODE LOCK eb5d5d1d at 1:28 PM MST; Overseer 3 CLEARED-WITH-CONDITIONS 1:35 PM MST (review fe9b184f679de77e); Lead Brain key 1:38 PM MST |
| Run dates | RESULTS logged 1:47 PM MST Dec 5, 2026 (results.md sha c90d5c2e779f468a…; file mtime 1:40 PM MST) |
| PREREG file(s) | backtests/2026-12-05-weekly-dow/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** Weekly Block A filled buys 861 to 865 (85 monthly clusters); Block B filled buys 456 to 459 but 36 monthly clusters (under 100): low power on the holdout test unit. The test unit is the Denver month.
- **In plain words:** ACCUMULATION SCREEN, info-only, CONTAMINATED. No weekly variant beat M1 on the pooled Kraken pass/fail row in either block; all 7 weekdays are FAIL (Holm(7) p 1.0000 / 1.0000; DSR at N_CUM 371 on Block A is 0.2333 to 0.2354). Best weekly day on the Block A rule: W-Sun (pooled net $18,597.51); best biweekly day: B-Sun (pooled net $19,211.11); picks-train.json sha 329e00e6aea66280408bb17c2c3b0ce61778f5757ef41a09f59ab68254a42ce1. Set PBO Block A 0.859, Block B 0.965 (16-block CSCV over the 7 monthly paired series). Block B (info-only) W-Sun net −$1,211.35, delta vs M1 −$9.86; B-Sun net −$1,210.51, delta vs M1 −$9.02. results.md sha c90d5c2e779f468a293099a20093d4579197712e364771e4419a2719d805fee6.
- **On disk now (backtests/2026-12-05-weekly-dow):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-05-weekly-dow/results/results.md; backtests/2026-12-05-weekly-dow/results/results-core.md; backtests/2026-12-05-weekly-dow/results/picks-train.json; backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md
- **Charts:** findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png
- **Related methods / re-tests:** [M-0001](M-0001-monthly-on-the-1st.md) Monthly on the 1st (tested); [M-0002](M-0002-1st-and-15th.md) 1st and 15th (tested); [M-0008](M-0008-dca-day-and-hour-grid.md) DCA day-and-hour grid (tested); [M-0124](M-0124-gross-positive-six-vs-recurring-controls.md) Gross-positive six vs recurring controls (GROSS-SIX) (descriptive only)

### Numbers pulled verbatim from the result files

<details><summary>results.md › ## 1. Verdicts</summary>

**results.md › 1. Verdicts (weekly variants vs M1, pooled over BTC, ETH, SOL; Kraken pass/fail row)**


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



</details>

<details><summary>results.md › ## 2. Best weekly day</summary>

**results.md › 2. Best weekly day and best biweekly day (rule fixed in PREREG sec 7)**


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



</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). 

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| B-Fri, BTC | $628.00 / $580.30 / $1,063.47 / $5,147.18 | $614.65 / $567.35 / $1,046.51 / $5,096.39 | $627.68 / $579.99 / $1,063.06 / $5,145.95 | $615.11 / $567.79 / $1,047.09 / $5,098.13 | $613.50 / $566.23 / $1,045.04 / $5,092.00 | $611.89 / $564.66 / $1,043.00 / $5,085.87 | $608.66 / $561.54 / $1,038.90 / $5,073.61 | $622.36 / $574.83 / $1,056.30 / $5,125.72 | $621.56 / $574.05 / $1,055.28 / $5,122.66 | $619.95 / $572.48 / $1,053.23 / $5,116.53 |
| B-Fri, ETH | $659.66 / $568.90 / $654.33 / $6,636.00 | $646.30 / $556.28 / $641.01 / $6,574.05 | $659.33 / $568.59 / $654.00 / $6,634.47 | $646.51 / $556.48 / $641.23 / $6,575.04 | $644.87 / $554.92 / $639.59 / $6,567.42 | $643.22 / $553.37 / $637.95 / $6,559.80 | $639.94 / $550.27 / $634.67 / $6,544.56 | $653.91 / $563.46 / $648.60 / $6,609.33 | $653.08 / $562.69 / $647.78 / $6,605.52 | $651.44 / $561.14 / $646.14 / $6,597.90 |
| B-Fri, SOL | $677.53 / $497.11 / $1,145.78 / $1,135.53 | $663.99 / $485.04 / $1,128.43 / $1,118.25 | $677.20 / $496.81 / $1,145.35 / $1,135.10 | $664.24 / $485.26 / $1,128.74 / $1,118.57 | $662.58 / $483.78 / $1,126.61 / $1,116.45 | $660.92 / $482.30 / $1,124.48 / $1,114.33 | $657.59 / $479.33 / $1,120.22 / $1,110.09 | $671.71 / $491.92 / $1,138.33 / $1,128.11 | $670.88 / $491.18 / $1,137.26 / $1,127.05 | $669.22 / $489.70 / $1,135.13 / $1,124.93 |
| B-Mon, BTC | $626.21 / $575.72 / $1,065.22 / $5,132.99 | $612.88 / $562.80 / $1,048.25 / $5,082.32 | $625.89 / $575.41 / $1,064.81 / $5,131.77 | $613.33 / $563.25 / $1,048.83 / $5,084.06 | $611.72 / $561.69 / $1,046.78 / $5,077.94 | $610.11 / $560.13 / $1,044.73 / $5,071.82 | $606.89 / $557.01 / $1,040.63 / $5,059.59 | $620.58 / $570.26 / $1,058.05 / $5,111.58 | $619.77 / $569.48 / $1,057.02 / $5,108.52 | $618.16 / $567.92 / $1,054.97 / $5,102.41 |
| B-Mon, ETH | $654.35 / $566.78 / $656.64 / $6,628.86 | $641.03 / $554.18 / $643.31 / $6,566.98 | $654.02 / $566.47 / $656.32 / $6,627.34 | $641.24 / $554.38 / $643.52 / $6,567.96 | $639.60 / $552.83 / $641.88 / $6,560.35 | $637.96 / $551.28 / $640.24 / $6,552.74 | $634.69 / $548.18 / $636.96 / $6,537.51 | $648.61 / $561.36 / $650.90 / $6,602.22 | $647.79 / $560.58 / $650.08 / $6,598.41 | $646.16 / $559.03 / $648.44 / $6,590.80 |
| B-Mon, SOL | $669.68 / $491.95 / $1,142.19 / $1,125.99 | $656.20 / $479.92 / $1,124.86 / $1,108.79 | $669.35 / $491.65 / $1,141.76 / $1,125.56 | $656.45 / $480.14 / $1,125.18 / $1,109.11 | $654.80 / $478.67 / $1,123.06 / $1,107.00 | $653.14 / $477.19 / $1,120.93 / $1,104.89 | $649.84 / $474.24 / $1,116.68 / $1,100.67 | $663.89 / $486.78 / $1,134.75 / $1,118.60 | $663.07 / $486.04 / $1,133.69 / $1,117.55 | $661.41 / $484.57 / $1,131.56 / $1,115.44 |
| B-Sat, BTC | $644.55 / $582.41 / $1,064.97 / $5,157.64 | $631.06 / $569.44 / $1,048.00 / $5,106.76 | $644.23 / $582.10 / $1,064.56 / $5,156.41 | $631.53 / $569.88 / $1,048.59 / $5,108.51 | $629.90 / $568.32 / $1,046.54 / $5,102.37 | $628.27 / $566.75 / $1,044.49 / $5,096.23 | $625.01 / $563.62 / $1,040.39 / $5,083.94 | $638.85 / $576.93 / $1,057.80 / $5,136.14 | $638.04 / $576.15 / $1,056.78 / $5,133.07 | $636.41 / $574.58 / $1,054.73 / $5,126.93 |
| B-Sat, ETH | $669.86 / $571.76 / $656.26 / $6,702.84 | $656.42 / $559.12 / $642.93 / $6,640.36 | $669.53 / $571.45 / $655.93 / $6,701.31 | $656.63 / $559.32 / $643.14 / $6,641.35 | $654.98 / $557.76 / $641.50 / $6,633.66 | $653.33 / $556.21 / $639.86 / $6,625.98 | $650.02 / $553.09 / $636.58 / $6,610.60 | $664.08 / $566.32 / $650.52 / $6,675.94 | $663.25 / $565.54 / $649.70 / $6,672.10 | $661.59 / $563.98 / $648.06 / $6,664.41 |
| B-Sat, SOL | $686.75 / $500.08 / $1,147.74 / $1,133.16 | $673.14 / $487.99 / $1,130.37 / $1,115.91 | $686.42 / $499.78 / $1,147.32 / $1,132.74 | $673.39 / $488.21 / $1,130.69 / $1,116.22 | $671.72 / $486.72 / $1,128.56 / $1,114.11 | $670.05 / $485.24 / $1,126.43 / $1,111.99 | $666.71 / $482.27 / $1,122.16 / $1,107.76 | $680.91 / $494.88 / $1,140.28 / $1,125.75 | $680.07 / $494.14 / $1,139.22 / $1,124.69 | $678.40 / $492.66 / $1,137.08 / $1,122.58 |
| B-Sun, BTC | $641.36 / $580.92 / $1,065.17 / $5,160.90 | $627.90 / $567.96 / $1,048.20 / $5,110.00 | $641.04 / $580.61 / $1,064.76 / $5,159.67 | $628.36 / $568.41 / $1,048.78 / $5,111.75 | $626.74 / $566.84 / $1,046.74 / $5,105.60 | $625.11 / $565.28 / $1,044.69 / $5,099.46 | $621.86 / $562.15 / $1,040.59 / $5,087.17 | $635.68 / $575.45 / $1,058.00 / $5,139.40 | $634.86 / $574.66 / $1,056.98 / $5,136.32 | $633.24 / $573.10 / $1,054.93 / $5,130.18 |
| B-Sun, ETH | $665.61 / $570.28 / $657.11 / $6,686.98 | $652.20 / $557.65 / $643.77 / $6,624.63 | $665.28 / $569.97 / $656.78 / $6,685.45 | $652.41 / $557.85 / $643.98 / $6,625.61 | $650.76 / $556.29 / $642.34 / $6,617.94 | $649.12 / $554.74 / $640.70 / $6,610.27 | $645.82 / $551.63 / $637.42 / $6,594.93 | $659.84 / $564.84 / $651.37 / $6,660.13 | $659.01 / $564.07 / $650.55 / $6,656.30 | $657.36 / $562.51 / $648.91 / $6,648.63 |
| B-Sun, SOL | $680.78 / $498.06 / $1,147.58 / $1,127.12 | $667.21 / $485.99 / $1,130.22 / $1,109.91 | $680.44 / $497.77 / $1,147.16 / $1,126.69 | $667.46 / $486.21 / $1,130.53 / $1,110.23 | $665.79 / $484.73 / $1,128.40 / $1,108.12 | $664.13 / $483.24 / $1,126.27 / $1,106.01 | $660.80 / $480.28 / $1,122.01 / $1,101.79 | $674.95 / $492.88 / $1,140.12 / $1,119.73 | $674.12 / $492.14 / $1,139.06 / $1,118.67 | $672.45 / $490.65 / $1,136.93 / $1,116.56 |
| B-Thu, BTC | $628.78 / $573.54 / $1,058.43 / $5,120.50 | $615.42 / $560.64 / $1,041.51 / $5,069.94 | $628.46 / $573.23 / $1,058.02 / $5,119.28 | $615.88 / $561.09 / $1,042.09 / $5,071.67 | $614.27 / $559.53 / $1,040.05 / $5,065.57 | $612.66 / $557.97 / $1,038.01 / $5,059.46 | $609.43 / $554.86 / $1,033.92 / $5,047.25 | $623.14 / $568.09 / $1,051.28 / $5,099.14 | $622.33 / $567.31 / $1,050.26 / $5,096.09 | $620.72 / $565.76 / $1,048.22 / $5,089.98 |
| B-Thu, ETH | $656.42 / $562.44 / $652.18 / $6,668.20 | $643.09 / $549.87 / $638.88 / $6,605.99 | $656.09 / $562.14 / $651.85 / $6,666.67 | $643.30 / $550.07 / $639.09 / $6,606.98 | $641.66 / $548.53 / $637.45 / $6,599.33 | $640.02 / $546.98 / $635.82 / $6,591.68 | $636.74 / $543.89 / $632.55 / $6,576.37 | $650.68 / $557.03 / $646.45 / $6,641.42 | $649.86 / $556.26 / $645.63 / $6,637.59 | $648.22 / $554.71 / $644.00 / $6,629.94 |
| B-Thu, SOL | $680.43 / $492.47 / $1,145.65 / $1,133.59 | $666.87 / $480.44 / $1,128.30 / $1,116.45 | $680.09 / $492.17 / $1,145.22 / $1,133.17 | $667.11 / $480.66 / $1,128.61 / $1,116.77 | $665.45 / $479.18 / $1,126.49 / $1,114.66 | $663.78 / $477.71 / $1,124.36 / $1,112.56 | $660.46 / $474.75 / $1,120.10 / $1,108.35 | $674.60 / $487.30 / $1,138.20 / $1,126.23 | $673.77 / $486.56 / $1,137.13 / $1,125.18 | $672.11 / $485.09 / $1,135.00 / $1,123.08 |
| B-Tue, BTC | $623.37 / $572.88 / $1,059.45 / $5,206.05 | $610.06 / $559.98 / $1,042.53 / $5,154.77 | $623.05 / $572.57 / $1,059.04 / $5,204.81 | $610.52 / $560.43 / $1,043.11 / $5,156.53 | $608.91 / $558.87 / $1,041.07 / $5,150.34 | $607.31 / $557.31 / $1,039.02 / $5,144.15 | $604.09 / $554.20 / $1,034.94 / $5,131.77 | $617.75 / $567.43 / $1,052.30 / $5,184.38 | $616.95 / $566.65 / $1,051.28 / $5,181.29 | $615.34 / $565.10 / $1,049.24 / $5,175.10 |
| B-Tue, ETH | $650.23 / $562.50 / $654.09 / $7,166.95 | $636.94 / $549.93 / $640.77 / $7,100.69 | $649.90 / $562.19 / $653.76 / $7,165.32 | $637.15 / $550.13 / $640.98 / $7,101.74 | $635.52 / $548.59 / $639.34 / $7,093.59 | $633.88 / $547.04 / $637.71 / $7,085.44 | $630.62 / $543.95 / $634.43 / $7,069.14 | $644.51 / $557.09 / $648.35 / $7,138.42 | $643.69 / $556.32 / $647.53 / $7,134.34 | $642.05 / $554.77 / $645.90 / $7,126.19 |
| B-Tue, SOL | $667.95 / $489.56 / $1,140.21 / $1,127.81 | $654.49 / $477.55 / $1,122.90 / $1,110.61 | $667.62 / $489.26 / $1,139.78 / $1,127.39 | $654.74 / $477.77 / $1,123.21 / $1,110.92 | $653.08 / $476.30 / $1,121.09 / $1,108.81 | $651.43 / $474.82 / $1,118.97 / $1,106.70 | $648.13 / $471.88 / $1,114.72 / $1,102.47 | $662.17 / $484.40 / $1,132.77 / $1,120.42 | $661.34 / $483.66 / $1,131.71 / $1,119.37 | $659.69 / $482.19 / $1,129.59 / $1,117.26 |
| B-Wed, BTC | $626.40 / $573.57 / $1,056.63 / $5,181.77 | $613.06 / $560.67 / $1,039.72 / $5,130.70 | $626.07 / $573.26 / $1,056.22 / $5,180.54 | $613.52 / $561.12 / $1,040.30 / $5,132.45 | $611.91 / $559.56 / $1,038.26 / $5,126.29 | $610.30 / $558.00 / $1,036.22 / $5,120.12 | $607.08 / $554.89 / $1,032.14 / $5,107.79 | $620.76 / $568.12 / $1,049.48 / $5,160.20 | $619.96 / $567.35 / $1,048.46 / $5,157.11 | $618.35 / $565.79 / $1,046.42 / $5,150.95 |
| B-Wed, ETH | $653.81 / $564.10 / $651.72 / $6,890.06 | $640.50 / $551.52 / $638.42 / $6,826.06 | $653.49 / $563.79 / $651.39 / $6,888.49 | $640.71 / $551.72 / $638.63 / $6,827.07 | $639.07 / $550.17 / $637.00 / $6,819.20 | $637.44 / $548.62 / $635.36 / $6,811.32 | $634.16 / $545.53 / $632.09 / $6,795.58 | $648.08 / $558.68 / $645.99 / $6,862.50 | $647.26 / $557.91 / $645.17 / $6,858.57 | $645.63 / $556.36 / $643.54 / $6,850.69 |
| B-Wed, SOL | $676.87 / $493.02 / $1,133.98 / $1,118.48 | $663.34 / $480.99 / $1,116.72 / $1,101.35 | $676.54 / $492.73 / $1,133.55 / $1,118.06 | $663.59 / $481.21 / $1,117.03 / $1,101.66 | $661.93 / $479.73 / $1,114.92 / $1,099.56 | $660.27 / $478.26 / $1,112.80 / $1,097.46 | $656.95 / $475.30 / $1,108.56 / $1,093.25 | $671.06 / $487.86 / $1,126.56 / $1,111.12 | $670.23 / $487.12 / $1,125.51 / $1,110.07 | $668.57 / $485.64 / $1,123.39 / $1,107.97 |
| W-Fri, BTC | $634.63 / $576.69 / $1,066.15 / $5,117.74 | $621.22 / $563.77 / $1,049.17 / $5,067.23 | $634.31 / $576.38 / $1,065.74 / $5,116.52 | $621.68 / $564.21 / $1,049.75 / $5,068.96 | $620.07 / $562.65 / $1,047.70 / $5,062.86 | $618.45 / $561.09 / $1,045.65 / $5,056.77 | $615.21 / $557.97 / $1,041.55 / $5,044.57 | $628.97 / $571.23 / $1,058.97 / $5,096.40 | $628.16 / $570.45 / $1,057.95 / $5,093.35 | $626.54 / $568.89 / $1,055.90 / $5,087.25 |
| W-Fri, ETH | $664.30 / $567.42 / $656.84 / $6,634.45 | $650.90 / $554.81 / $643.51 / $6,572.52 | $663.97 / $567.11 / $656.51 / $6,632.92 | $651.11 / $555.01 / $643.72 / $6,573.50 | $649.47 / $553.46 / $642.08 / $6,565.88 | $647.82 / $551.91 / $640.44 / $6,558.26 | $644.52 / $548.81 / $637.15 / $6,543.03 | $658.53 / $561.99 / $651.10 / $6,607.78 | $657.71 / $561.22 / $650.28 / $6,603.97 | $656.06 / $559.67 / $648.64 / $6,596.35 |
| W-Fri, SOL | $682.60 / $496.20 / $1,151.74 / $1,130.66 | $669.02 / $484.14 / $1,134.33 / $1,113.43 | $682.27 / $495.91 / $1,151.31 / $1,130.24 | $669.27 / $484.36 / $1,134.65 / $1,113.75 | $667.61 / $482.88 / $1,132.52 / $1,111.63 | $665.94 / $481.40 / $1,130.38 / $1,109.52 | $662.61 / $478.44 / $1,126.11 / $1,105.29 | $676.77 / $491.02 / $1,144.26 / $1,123.26 | $675.94 / $490.28 / $1,143.19 / $1,122.21 | $674.27 / $488.80 / $1,141.06 / $1,120.09 |
| W-Mon, BTC | $627.59 / $574.17 / $1,067.49 / $5,094.30 | $614.24 / $561.26 / $1,050.50 / $5,043.95 | $627.26 / $573.86 / $1,067.08 / $5,093.08 | $614.70 / $561.71 / $1,051.08 / $5,045.67 | $613.09 / $560.15 / $1,049.03 / $5,039.60 | $611.47 / $558.59 / $1,046.98 / $5,033.52 | $608.25 / $555.48 / $1,042.88 / $5,021.36 | $621.95 / $568.72 / $1,060.31 / $5,073.02 | $621.14 / $567.94 / $1,059.29 / $5,069.99 | $619.53 / $566.38 / $1,057.24 / $5,063.91 |
| W-Mon, ETH | $657.05 / $567.49 / $657.71 / $6,549.15 | $643.71 / $554.88 / $644.37 / $6,487.91 | $656.72 / $567.18 / $657.38 / $6,547.64 | $643.92 / $555.08 / $644.58 / $6,488.88 | $642.28 / $553.53 / $642.94 / $6,481.35 | $640.64 / $551.97 / $641.30 / $6,473.82 | $637.36 / $548.87 / $638.01 / $6,458.75 | $651.31 / $562.06 / $651.97 / $6,522.78 | $650.48 / $561.28 / $651.14 / $6,519.02 | $648.84 / $559.73 / $649.50 / $6,511.48 |
| W-Mon, SOL | $674.97 / $493.99 / $1,145.80 / $1,126.73 | $661.45 / $481.95 / $1,128.45 / $1,109.53 | $674.64 / $493.70 / $1,145.38 / $1,126.31 | $661.70 / $482.17 / $1,128.77 / $1,109.85 | $660.04 / $480.69 / $1,126.64 / $1,107.74 | $658.38 / $479.22 / $1,124.51 / $1,105.63 | $655.06 / $476.26 / $1,120.25 / $1,101.40 | $669.16 / $488.82 / $1,138.35 / $1,119.34 | $668.34 / $488.08 / $1,137.29 / $1,118.29 | $666.68 / $486.60 / $1,135.16 / $1,116.18 |
| W-Sat, BTC | $636.77 / $577.73 / $1,067.71 / $5,118.47 | $623.35 / $564.80 / $1,050.71 / $5,067.92 | $636.45 / $577.42 / $1,067.30 / $5,117.25 | $623.81 / $565.24 / $1,051.30 / $5,069.65 | $622.19 / $563.68 / $1,049.25 / $5,063.55 | $620.57 / $562.12 / $1,047.19 / $5,057.45 | $617.33 / $559.00 / $1,043.09 / $5,045.24 | $631.10 / $572.27 / $1,060.53 / $5,097.11 | $630.29 / $571.49 / $1,059.50 / $5,094.06 | $628.67 / $569.93 / $1,057.45 / $5,087.96 |
| W-Sat, ETH | $665.00 / $569.05 / $658.31 / $6,636.89 | $651.60 / $556.43 / $644.96 / $6,574.94 | $664.67 / $568.74 / $657.98 / $6,635.37 | $651.81 / $556.63 / $645.17 / $6,575.92 | $650.16 / $555.08 / $643.53 / $6,568.30 | $648.51 / $553.52 / $641.88 / $6,560.68 | $645.21 / $550.42 / $638.60 / $6,545.44 | $659.23 / $563.62 / $652.56 / $6,610.22 | $658.40 / $562.84 / $651.74 / $6,606.41 | $656.76 / $561.29 / $650.10 / $6,598.79 |
| W-Sat, SOL | $682.69 / $497.38 / $1,151.13 / $1,129.69 | $669.11 / $485.31 / $1,133.73 / $1,112.47 | $682.35 / $497.08 / $1,150.70 / $1,129.27 | $669.35 / $485.53 / $1,134.05 / $1,112.78 | $667.69 / $484.05 / $1,131.92 / $1,110.67 | $666.02 / $482.57 / $1,129.78 / $1,108.55 | $662.69 / $479.61 / $1,125.51 / $1,104.33 | $676.85 / $492.20 / $1,143.66 / $1,122.29 | $676.02 / $491.46 / $1,142.59 / $1,121.24 | $674.35 / $489.97 / $1,140.46 / $1,119.12 |
| W-Sun, BTC | $636.48 / $577.27 / $1,067.47 / $5,115.74 | $623.06 / $564.34 / $1,050.48 / $5,065.21 | $636.15 / $576.96 / $1,067.06 / $5,114.52 | $623.52 / $564.78 / $1,051.07 / $5,066.94 | $621.90 / $563.22 / $1,049.02 / $5,060.84 | $620.28 / $561.66 / $1,046.96 / $5,054.74 | $617.04 / $558.54 / $1,042.86 / $5,042.54 | $630.81 / $571.80 / $1,060.30 / $5,094.39 | $630.00 / $571.02 / $1,059.27 / $5,091.34 | $628.38 / $569.46 / $1,057.22 / $5,085.24 |
| W-Sun, ETH | $664.43 / $568.14 / $658.13 / $6,572.49 | $651.03 / $555.52 / $644.78 / $6,511.06 | $664.10 / $567.83 / $657.80 / $6,570.98 | $651.25 / $555.72 / $644.99 / $6,512.04 | $649.60 / $554.17 / $643.35 / $6,504.48 | $647.95 / $552.62 / $641.71 / $6,496.92 | $644.65 / $549.51 / $638.43 / $6,481.81 | $658.66 / $562.71 / $652.38 / $6,546.04 | $657.84 / $561.93 / $651.56 / $6,542.26 | $656.19 / $560.38 / $649.92 / $6,534.70 |
| W-Sun, SOL | $681.76 / $496.51 / $1,148.59 / $1,127.12 | $668.19 / $484.45 / $1,131.21 / $1,109.92 | $681.43 / $496.21 / $1,148.16 / $1,126.70 | $668.44 / $484.67 / $1,131.53 / $1,110.24 | $666.77 / $483.19 / $1,129.40 / $1,108.12 | $665.11 / $481.71 / $1,127.27 / $1,106.01 | $661.78 / $478.75 / $1,123.00 / $1,101.79 | $675.93 / $491.33 / $1,141.13 / $1,119.73 | $675.10 / $490.59 / $1,140.06 / $1,118.68 | $673.44 / $489.11 / $1,137.93 / $1,116.57 |
| W-Thu, BTC | $630.24 / $573.38 / $1,063.97 / $5,118.57 | $616.88 / $560.48 / $1,047.01 / $5,068.01 | $629.92 / $573.06 / $1,063.56 / $5,117.35 | $617.33 / $560.92 / $1,047.59 / $5,069.75 | $615.72 / $559.36 / $1,045.55 / $5,063.65 | $614.11 / $557.81 / $1,043.50 / $5,057.54 | $610.88 / $554.69 / $1,039.40 / $5,045.34 | $624.60 / $567.93 / $1,056.81 / $5,097.21 | $623.79 / $567.15 / $1,055.78 / $5,094.16 | $622.18 / $565.59 / $1,053.74 / $5,088.06 |
| W-Thu, ETH | $657.88 / $562.84 / $655.35 / $6,664.95 | $644.53 / $550.26 / $642.03 / $6,602.77 | $657.55 / $562.53 / $655.03 / $6,663.42 | $644.74 / $550.46 / $642.24 / $6,603.76 | $643.10 / $548.92 / $640.60 / $6,596.11 | $641.46 / $547.37 / $638.96 / $6,588.46 | $638.17 / $544.28 / $635.68 / $6,573.17 | $652.13 / $557.42 / $649.62 / $6,638.18 | $651.31 / $556.65 / $648.80 / $6,634.36 | $649.67 / $555.10 / $647.16 / $6,626.71 |
| W-Thu, SOL | $680.05 / $493.13 / $1,151.65 / $1,130.52 | $666.49 / $481.10 / $1,134.25 / $1,113.35 | $679.72 / $492.84 / $1,151.22 / $1,130.10 | $666.74 / $481.32 / $1,134.57 / $1,113.66 | $665.08 / $479.84 / $1,132.43 / $1,111.56 | $663.41 / $478.36 / $1,130.30 / $1,109.45 | $660.09 / $475.41 / $1,126.03 / $1,105.23 | $674.23 / $487.96 / $1,144.18 / $1,123.15 | $673.40 / $487.22 / $1,143.11 / $1,122.09 | $671.73 / $485.75 / $1,140.97 / $1,119.99 |
| W-Tue, BTC | $627.10 / $573.79 / $1,063.90 / $5,158.62 | $613.76 / $560.89 / $1,046.93 / $5,107.74 | $626.78 / $573.48 / $1,063.49 / $5,157.39 | $614.21 / $561.34 / $1,047.52 / $5,109.48 | $612.60 / $559.78 / $1,045.47 / $5,103.34 | $610.99 / $558.22 / $1,043.42 / $5,097.20 | $607.77 / $555.11 / $1,039.33 / $5,084.91 | $621.46 / $568.34 / $1,056.73 / $5,137.12 | $620.66 / $567.56 / $1,055.71 / $5,134.05 | $619.05 / $566.01 / $1,053.66 / $5,127.91 |
| W-Tue, ETH | $655.42 / $566.56 / $655.59 / $6,649.99 | $642.09 / $553.96 / $642.26 / $6,587.97 | $655.09 / $566.25 / $655.26 / $6,648.47 | $642.30 / $554.16 / $642.47 / $6,588.95 | $640.66 / $552.61 / $640.83 / $6,581.32 | $639.02 / $551.06 / $639.19 / $6,573.69 | $635.75 / $547.96 / $635.92 / $6,558.43 | $649.68 / $561.14 / $649.85 / $6,623.29 | $648.86 / $560.36 / $649.03 / $6,619.47 | $647.22 / $558.81 / $647.39 / $6,611.84 |
| W-Tue, SOL | $673.77 / $493.96 / $1,143.81 / $1,126.63 | $660.26 / $481.91 / $1,126.47 / $1,109.44 | $673.44 / $493.66 / $1,143.38 / $1,126.21 | $660.51 / $482.13 / $1,126.79 / $1,109.75 | $658.85 / $480.66 / $1,124.66 / $1,107.64 | $657.19 / $479.18 / $1,122.53 / $1,105.53 | $653.88 / $476.22 / $1,118.28 / $1,101.31 | $667.97 / $488.78 / $1,136.36 / $1,119.25 | $667.14 / $488.04 / $1,135.30 / $1,118.19 | $665.48 / $486.57 / $1,133.17 / $1,116.08 |
| W-Wed, BTC | $627.06 / $572.89 / $1,063.92 / $5,132.89 | $613.72 / $559.99 / $1,046.96 / $5,082.22 | $626.74 / $572.57 / $1,063.52 / $5,131.67 | $614.18 / $560.43 / $1,047.54 / $5,083.96 | $612.57 / $558.88 / $1,045.50 / $5,077.84 | $610.96 / $557.32 / $1,043.45 / $5,071.72 | $607.73 / $554.21 / $1,039.35 / $5,059.49 | $621.42 / $567.44 / $1,056.76 / $5,111.48 | $620.62 / $566.66 / $1,055.73 / $5,108.42 | $619.01 / $565.10 / $1,053.69 / $5,102.31 |
| W-Wed, ETH | $654.94 / $565.55 / $656.01 / $6,758.41 | $641.62 / $552.95 / $642.68 / $6,695.47 | $654.61 / $565.24 / $655.68 / $6,756.86 | $641.83 / $553.15 / $642.89 / $6,696.47 | $640.19 / $551.60 / $641.25 / $6,688.73 | $638.55 / $550.05 / $639.61 / $6,680.99 | $635.28 / $546.95 / $636.33 / $6,665.50 | $649.21 / $560.12 / $650.27 / $6,731.31 | $648.39 / $559.35 / $649.45 / $6,727.44 | $646.75 / $557.80 / $647.81 / $6,719.70 |
| W-Wed, SOL | $675.09 / $493.23 / $1,146.63 / $1,128.43 | $661.57 / $481.20 / $1,129.27 / $1,111.21 | $674.76 / $492.94 / $1,146.21 / $1,128.00 | $661.82 / $481.42 / $1,129.59 / $1,111.53 | $660.16 / $479.94 / $1,127.46 / $1,109.42 | $658.50 / $478.46 / $1,125.33 / $1,107.30 | $655.18 / $475.51 / $1,121.07 / $1,103.08 | $669.28 / $488.06 / $1,139.17 / $1,121.03 | $668.45 / $487.32 / $1,138.11 / $1,119.98 | $666.80 / $485.85 / $1,135.98 / $1,117.87 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md`.

- What-if $1,000 (BTC, 7 weekly weekday rules, lowest to highest): 1y $613.72 to $623.35; 2.5y $559.99 to $564.80; 5y $1,046.93 to $1,050.71; 10y $5,043.95 to $5,107.74; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (ETH, 7 weekly weekday rules, lowest to highest): 1y $641.62 to $651.60; 2.5y $550.26 to $556.43; 5y $642.03 to $644.96; 10y $6,487.91 to $6,695.47; B&H ETH: $461.18/$364.38/$343.72/$210,205.16

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-05-weekly-dow/results/results.md`, section "6. Market-conditions split (the Owner's 12:54 MST standing rule; descriptive only; never changes a verdict)" (descriptive only; quoted as written).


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

_(first 45 of 143 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png` | listed in the catalog (charts_path) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-gross-six-review.md` | mentions 4 line(s): L28, L42, L60, L75; e.g. “2. **WEEKLY-DOW hand-off.** The reader (gs_controls.read_handoff) was read. It checks: file exists and parses;” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-weekly-dow-review.md` | mentions 1 line(s): L1; e.g. “# Overseer 3: WEEKLY-DOW review (PREREG 75b9a64bbdcb, CODE LOCK eb5d5d1d)” |
| ~2026-12-05 13:18 | Study folder (grouped) | `backtests/2026-12-05-weekly-dow/data/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | mentions 7 line(s): L11, L83, L88, L129, L147, L152 (+1 more); e.g. “findings/market-regimes/REPORT.md"); line 330 is the companion WEEKLY-DOW entry whose best days are run-time i” |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| ~2026-12-05 13:27 | PREREG / plan | `backtests/2026-12-05-weekly-dow/PREREG.md` | listed in the catalog (prereg_path); mentions 7 line(s): L1, L6, L33, L34, L75, L78 (+1 more); e.g. “# PREREG weekly-dow: WEEKLY-DOW (one recurring buy per week on each weekday Mon..Sun vs M1, M2 and biweekly; B” |
| ~2026-12-05 13:27 | Study folder (grouped) | `backtests/2026-12-05-weekly-dow/code/` | 7 files (code, logs, data, results csv, charts) |
| 2026-12-05 13:27 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L268` | weekly-dow PREREG (WEEKLY-DOW: one recurring buy per week on each weekday Mon..Sun, 7 gated variants W-Mon..W-Sun vs M1 (primary), M2, B1 and the same-day biweekly; 7 biw (sha 75b9a64bbdcb) |
| ~2026-12-05 13:28 | Appendix A (counts) | `backtests/2026-12-05-weekly-dow/APPENDIX-A-counts.json` |  |
| ~2026-12-05 13:28 | Code lock / hashes | `backtests/2026-12-05-weekly-dow/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 13:28 | Study file | `backtests/2026-12-05-weekly-dow/prereg/lock_wd.sh` |  |
| ~2026-12-05 13:28 | Study folder (grouped) | `backtests/2026-12-05-weekly-dow/selftest/` | 8 files (code, logs, data, results csv, charts) |
| 2026-12-05 13:28 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L269` | weekly-dow CODE LOCK (15 files chmod 444: 7 code files + selftest-results.json + data MANIFEST and its 7 data files incl. the Kraken spread CSV) after synthetic self-test (sha eb5d5d1dbdf8) |
| 2026-12-05 13:28 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L270` | weekly-dow APPENDIX A: Block A fillable-buy counts and Block B calendar counts only (no price read, no return, P&L or statistic), power flags (pooled Block A fillable >=  (sha dc349d87f3de) |
| ~2026-12-05 13:29 | README | `backtests/2026-12-05-weekly-dow/README.md` | mentions 1 line(s): L1; e.g. “# 2026-12-05-weekly-dow (WEEKLY-DOW, BACKTEST ONLY)” |
| ~2026-12-05 13:29 | Review packet for Overseer 3 | `backtests/2026-12-05-weekly-dow/REVIEW-PACKET-for-O3.md` | mentions 13 line(s): L1, L3, L20, L21, L33, L42 (+7 more); e.g. “# WEEKLY-DOW review packet for Overseer 3 (BACKTEST ONLY)” |
| 2026-12-05 13:30 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L271` | weekly-dow REVIEW PACKET for Overseer 3 (shas, registered design, self-test 98/98, Appendix A counts, 10 disclosed points incl. DSR var_sr design note and N_CUM 359; chmo (sha fcfd05c7c919) |
| 2026-12-05 13:35 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L274` | weekly-dow clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; review sha prefix fe9b184f679de77e; PREREG prefix 75b9a64bbdcb; CODE LOCK eb5d (sha fe9b184f679d) |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 5 line(s): L14, L32, L65, L77, L80; e.g. “/ references/SOURCES.md at writing (lines 329 header, 330 WEEKLY-DOW, 331 GROSS-SIX) / 2e1187b23308649d924a2fe” |
| 2026-12-05 13:37 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L276` | weekly-dow clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C9 of the review accepted as binding (accumulation screen label; months as unit, (sha fe9b184f679d) |
| 2026-12-05 13:37 | PREREG-LOG row | `backtests/PREREG-LOG.md#L279` | gross-six REVIEW PACKET for Overseer 3 (shas, definitions and sources, exact cost rows, SP2 twin values, labels, self-test 51/51 synthetic, guard, 9 disclosed points incl (sha 32b4572d8813) |
| 2026-12-05 13:38 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L277` | weekly-dow clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C9 of the review accepted as binding (same text as 13:37; supersedes it to carry (sha fe9b184f679d) |
| ~2026-12-05 13:39 | Study file | `backtests/2026-12-05-weekly-dow/results/picks-train.json` | listed in the catalog (results_path) |
| 2026-12-05 13:39 | PREREG-LOG row | `backtests/PREREG-LOG.md#L280` | weekly-dow REPORT-ONLY note (Overseer 3 review fe9b184f679de77e, condition C7; paperwork plus the C1-C9 report layer file; changes no rule, gate, cost row, code or data) (sha 554622eb4db1) |
| ~2026-12-05 13:40 | Study folder (grouped) | `backtests/2026-12-05-weekly-dow/logs/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:40 | Study file | `backtests/2026-12-05-weekly-dow/report/report_cond.py` |  |
| ~2026-12-05 13:40 | Study folder (grouped) | `backtests/2026-12-05-weekly-dow/results/` | 9 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:40 | Results | `backtests/2026-12-05-weekly-dow/results/results-core.md` | listed in the catalog (results_path); mentions 262 line(s): L1, L12, L13, L14, L15, L16 (+256 more); e.g. “# WEEKLY-DOW results (BACKTEST ONLY, SCREEN, info-only)” |
| ~2026-12-05 13:40 | Results | `backtests/2026-12-05-weekly-dow/results/results.md` | listed in the catalog (results_path); mentions 288 line(s): L1, L26, L27, L28, L29, L30 (+282 more); e.g. “# WEEKLY-DOW results (BACKTEST ONLY)” |
| 2026-12-05 13:40 | PREREG-LOG row | `backtests/PREREG-LOG.md#L281` | weekly-dow TRAIN picks logged (train step done under both keys, --cum-trials 371 = max(359, log max 371 from the gross-six lock row); Block A rule picks: best weekly W-Su (sha 329e00e6aea6) |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-weekly-dow/handoff-for-gross-six.json` |  |
| 2026-12-05 13:46 | PREREG-LOG row | `backtests/PREREG-LOG.md#L286` | gross-six WEEKLY-DOW HAND-OFF built mechanically (Overseer 3 condition C6; control inputs only, not a rule change, not an amendment, not a re-lock): best weekly = W-Sun,  (sha 0517d6a48e82) |
| 2026-12-05 13:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L282` | weekly-dow RESULTS logged (train, holdout once, final done under both keys; --cum-trials 371 on train and holdout; verdict FAIL on all 7 weekdays; best weekly W-Sun, best (sha c90d5c2e779f) |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.md` | mentions 1 line(s): L496; e.g. “WEEKLY-DOW best days: measured (file <brain-root>/backtests/2026-12-05-weekly-dow/handoff-for-gros” |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md` | mentions 10 line(s): L23, L205, L222, L239, L256, L273 (+4 more); e.g. “**Control names:** BEST-WEEKLY = W-Sun and BEST-BIWEEKLY = B-Sun (WEEKLY-DOW Block A picks, hand-off sha 0517d” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path); mentions 1 line(s): L244; e.g. “### M-0123 Weekly recurring buy by weekday (WEEKLY-DOW)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 55 line(s): L1, L36, L37, L38, L39, L40 (+49 more); e.g. “# What if I had started: weekly recurring buy by weekday (M-0123 WEEKLY-DOW)” |
| 2026-12-06 18:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L395` | RE-HASH, REPORT ONLY, NOT a key (Lead Technician, audit SA-11): weekly-dow report_cond.py changed after row 280 (sha 4a2bceadc84f) |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L88, L109, L580, L618; e.g. “#### Weekly-by-weekday controls (WEEKLY-DOW)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 29 line(s): L40, L256, L416, L417, L418, L422 (+23 more); e.g. “/ M-0123 / Weekly recurring buy by weekday (WEEKLY-DOW) / tested; Weekly Block A filled buys 861 to 865 (85 mo” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 3 line(s): L25, L32, L78; e.g. “- Weekly day-of-week: W-Mon and W-Fri net USD for BTC, ETH, SOL match `2026-12-05-weekly-dow/results/results-h” |

Trail size: 44 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Appendix A (counts) ×1; Chart ×1; Code lock / hashes ×1; FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×2; PREREG / plan ×2; PREREG-LOG row ×6; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×2; PREREG-LOG: clearance ×3; README ×1; Results ×4; Review packet for Overseer 3 ×2; Study file ×6; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
