# DCA Amendment 4: ten-year window (2017-01-01 to 2027-01-01). Hindsight lookback, NOT a gate pass.
Written 2026-12-04 13:31 MST (America/Denver), BEFORE any ten-year DCA simulation or outcome (the ten-year dataset was still being fetched; no ten-year return, net or p-value had been computed). chmod 444; sha256 in backtests/PREREG-LOG.md.
Authority: The Owner, standing rule relayed by Lead Brain 2026-12-04 13:23 MST (agent-relayed); logged in RULES.md ("ten years: Jan 1, 2017 through Jan 1, 2027"), parameters.md (13:22, t240u), decisions.md 13:22 and 13:25 (SOL from its real first trading data; t135u). Only the Owner changes the window.
Builds on, does not edit: dca/PLAN-2026-12-04-1232-DCA.md (sha a393e42a…5b84), AMENDMENT-2026-12-04-1233-DCA-PRIORS.md (6b5813cc…45dd), AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md (50f47971…f48e), AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md (2088eebc…4b15), NOTE-2026-12-04-C3-LABEL.md (04985993…4bcc). The five-year DCA results in dca/ are kept unchanged.
PAPER / BACKTEST ONLY. No Firecrawl, no Binance, no Deribit. Free public sources only.

## Contamination disclosure (read first)
All DCA schedules, the 528-cell grid, and the five-year picks were already run and inspected on 2022-01-01 to 2026-12-04 (dca/results.md, 12:47 MST). The new block B (2024-01-01 onward) lies entirely inside that seen period, and block A (2017-01-01 to 2024-01-01) contains 2022–2023, which was also seen. The grid is re-selected on the new block A; that selection can use what was seen in 2022–2023. The only span not seen before is 2017-01-01 to 2022-01-01. It is reported as a separate line, "pre-2022 unseen" (fresh $1,000), which is the least-contaminated evidence. It is still not clean: SOL does not exist there, and the schedules came from general knowledge. Nothing is retuned.

## Window and split (fixed, does not move)
- Run window: 2017-01-01 00:00 MST to the latest complete America/Denver day; cap 2027-01-01 00:00 MST; INTERIM until the cap.
- 70/30 split = 70% of the full ten-year span [2017-01-01 00:00 MST, 2027-01-01 00:00 MST], rounded to the hour: **2024-01-01 10:00 MST = 2024-01-01 17:00 UTC (unix 1704128400)**. Unlike Amendment 3, the split is FIXED (the Owner's "≈2024-01-01 UTC"), so the holdout start never moves while the window extends.
- Block A = [2017-01-01 00:00 MST, split). Block B (holdout) = [split, end).

## Controls and schedules (unchanged definitions)
- Controls: **M1** (monthly on the 1st, 01:00 America/Denver), **M2** (1st and 15th, 01:00 America/Denver), **C3 (lump-sum B&H)** (one taker buy at the OPEN of the first 1h bar at or after the effective start, one taker sell at the CLOSE of the last 1h bar closing at or before end).
- Named priors: B1, B1u, B2 (Researcher note sha fee9d6b8…0865). Reference: C0 (every other Wednesday 13:00 UTC) and the random-day/hour distribution (N = 1,000, frequency-matched as in Amendment 3).
- Grid: the same 528 series (biweekly/monthly × K 1–3 × weekday or month-day × 00/06/12/18 UTC), with the corrected `buys_monthly` (K buys evenly spaced from this month's slot to the next month's same slot). One pick per (schedule family, K, asset) = highest pf net $ on the NEW block A for that asset; ties broken by earlier weekday or month-day, then earlier hour.

## Assets and starts
- BTC and ETH from the window start (both listed on Coinbase before 2017).
- SOL from its real first trading data on the allowed sources. Coinbase SOL-USD's first hourly bar is 2021-06-17 (Kraken SOLUSD also starts 2021-06-17). SOL traded elsewhere earlier (around 2020) only on venues we do not use (Binance and others), so we have no history for that period and none is made up. SOL effective start = **the first full America/Denver day after the first Coinbase SOL-USD hourly bar** (the date comes from the fetched data and is written to results).
- Basket BTC/ETH/SOL (1/3 each, no rebalance): starts on the SOL effective start, labelled.
- Basket BTC/ETH-only (1/2 each, no rebalance): "basket_btceth", from the window start.
- If an asset's effective start falls after a window's start, that window starts at the asset's effective start for that asset (all schedules and C3 alike), labelled. If it falls at or after the window end, the cell is "not measured".

## Budget, fills and data
- $1,000 per asset per window, deployed evenly over the scheduled buys; undeployed cash earns 0. Costs: Kraken-primary taker MAIN (COST-RULE 2326, 2026-12-03 spread proxy for all years; older fee tiers not modelled). Maker 0.40%/side + the same spread is SENSITIVITY only.
- Data: raw/history10y (Coinbase public candles). A scheduled buy whose 1h bar is missing OR is a flat zero-volume placeholder bar (Coinbase serves these for no-trade hours) is skipped, and its cash stays undeployed. This is stricter than Amendment 3, which only skipped missing bars. Skip counts are reported.

## Windows (fresh $1,000 each)
ten_year (full run); y2022_2027 (2022-01-01 to end, to compare with the five-year results); y2026; dec2025_onward; each calendar year 2017 … 2026; pre2022_unseen (2017-01-01 to 2022-01-01); block_A; block_B (holdout).

## Reporting and tests (as Amendment 3, with C3 as a control)
- Every non-control schedule (B1, B1u, B2, C0, random median, grid picks) is reported as Δ net $ and Δ% vs M1, vs M2 and vs C3 (lump-sum B&H), with a paired monthly block-bootstrap 95% CI (1,000 resamples) and a two-sided paired-sign p (1,000 resamples). Seeds: sha256 of "boot|X|B|asset|window|2026-12-04-dca-amend4" (prefix "sign|" for the sign test). M1, M2 and C3 are also shown as levels, with M1/M2 vs C3 and M2 vs M1.
- Frequency flag († = buy count differs from the control). Frequency-matched random-slot tests: N = 1,000, the same K, and one-sided p = (1 + #random ≥ X) / (1 + N).
- Holm-Bonferroni families on the holdout (block B, fresh $1,000): (1) {B1, B1u, B2} × {BTC, ETH, SOL, basket, basket_btceth} = 15 tests vs a K-matched random slot; (2) the same 15, paired-sign p of Δ vs M1; (3) vs M2; (4) vs C3. (5) The 30 grid picks (2 × 3 × 5 assets) holdout vs random with the same S and K. The same families are also reported on pre2022_unseen as a less-contaminated check. A Holm-adjusted p that is not < 0.05 means the schedule does not beat that baseline.
- Not a gate pass. Outputs: ten-year/dca/ (results.json with a labels field, results.md with one delta table per window plus a holdout table, outputs/, charts/overlay.png, charts/heatmap_block_A_<asset>.png). The daily loop refreshes it through update.py.
