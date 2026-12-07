# M-0075 Low-fee 1-minute scalping

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fast scalping / low-fee exchanges** · Status: **tested**

## CFO's note

This is a family of very fast 1-minute scalping rules — momentum, fade-the-move, pulse, and a Kalman-style reversal — run in many versions on Bitcoin, Ethereum, and Solana. The idea is that tiny, frequent moves might add up if fees are low enough. All 126 versions failed the research-only checks. On Bitcoin, the best training scores were deeply negative, and a busy example row lost about 40 units while buy-and-hold was ahead by about 41 over the same training comparison. This hasn't worked so far, even in a low-fee research setting.

| Field | Detail |
|---|---|
| Also known as | lowfee-scalping; 126 variants; a MOM; b MR; c PULSE; r1 Kalman |
| What it is | 1-minute scalping family: momentum, mean-reversion, pulse, and Kalman reversal, 42 variants per coin on BTC, ETH and SOL (126 trials). Research only: Hyperliquid fees on Coinbase spot prices, not a path to paper or live without a new prereg on an approved venue. |
| Where the idea came from | Low-fee scalping plus the Kalman reversal idea from the Dan1ro0 claim audit. |
| Suggested by | the Owner (scalping queue) and the claims audit (item 1 Kalman rule) |
| Pre-registered / locked | PREREG in backtests/2026-12-04-lowfee-scalping/; data and costs locked 9:36 PM MST Dec 4, 2026; later two-key clearance (FINDINGS scoreboard still said queued at 9:58 PM; results were filed later that night) |
| Run dates | Train finished 2026-12-04 10:06:58 PM local clock in the file (22:06:58); holdout 22:07:21 (wall 21.5 s) |
| PREREG file(s) | backtests/2026-12-04-lowfee-scalping/PREREG.md; strategies/low-fee-scalping.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** 0 of 42 BTC variants underpowered on the gate row (n<100); ETH/SOL underpowered counts are in results-summary.md (the headline counts printed there are 'underpowered 0' on BTC)
- **In plain words:** This hasn't worked so far. All 126 variants failed the research-only gates. Per coin, 42 variants, 0 with train gates pass, 0 holdout confirm (t>3), 0 RESEARCH-ONLY pass, 0 TEAM_FLOOR pass, 0 Kraken floor pass, 0 TRADABLE-CANDIDATE. Family best train t_gate on BTC (HL_TT_SLIP): MOM −81.84, MR −51.87, PULSE −34.55, Kalman −46.52, all with 0 net>0 variants. Example busiest-style row: BTC c1-x15 train n=43,343, win 0.293, total −39.63 on the gate row. Buy-and-hold train on BTC was +41.28 (not a $1,000 book in these units — see the summary file). C-29 in FINDINGS records the same 126-variant miss.
- **On disk now (backtests/2026-12-04-lowfee-scalping):** results.md: no; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-04-lowfee-scalping/results-summary.md; results-train.md; results-holdout.md
- **Charts:** not in files

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0075-T1:** changes more than timing — not a pure timing variant: Indicator suite (RSI, Bollinger, EMA, MACD, Donchian)
- **M-0075-T2:** changes more than timing — not a pure timing variant: Stochastic cross down then long
- **M-0075-T3:** changes more than timing — not a pure timing variant: Volume breakout
- **M-0075-T4:** changes more than timing — not a pure timing variant: 2,160 configurations

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-04-lowfee-scalping/results-summary.md</summary>

# results-summary (research-only, no path to paper or live without a new prereg on an approved venue)

**RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a new prereg on an approved venue (Coinbase, Kraken, Binance.US)**

Disclosures:
- viewed window (price-path level; Block B/holdout is not unseen)
- survivorship: 3 majors only
- split = 70% of the frozen span (BTC/ETH 2023-12-13 11:18Z, SOL 2025-04-15 01:44Z), not 2024-01-01 17:00Z as in round 2
- costs measured on train (2017-2023 for BTC/ETH) and applied to holdout; zero-latency next-open fills; base-tier fees only
- funding covered share: BTC/ETH train 8.5% holdout 100%, SOL train 50% holdout 100% (primary gate row excludes funding)
- trade-level screen: no 2% daily stop, no 5-position cap, no 0.5% sizing modelled (loss days reported instead)
- pulse bursts (c1/c2) widen real spreads beyond the flat Corwin-Schultz allowance; random-entry control is not volatility-matched
- ETH 2017 is 7.6% zero-volume bars (2019: 2.3%); BTC Roll estimate is dominated by one 2017-04-15 23:02Z bar at $0.06
- SOL venue-noise caution: Coinbase-vs-Kraken SOL closes diverged 22:48-22:57 UTC on 2026-12-04 (corr 0.840 vs 0.969 without 9 bars); a SOL-only pass is information-only
- this family adds 126 trials (m=126) to the team's cumulative trial count

Train finished 2026-12-04T22:06:58.436472 (wall 30.7 s). Holdout finished 2026-12-04T22:07:21.681404 (wall 21.5 s).

## BTC-USD

Buy-and-hold train: {"ret": 41.284619415022036, "max_dd_frac": 0.838015349610509, "sharpe": 1.091391892472885}; holdout: {"ret": 0.1162722611597049, "max_dd_frac": 0.6316217379253014, "sharpe": 0.2871899337527104}
Costs per side: {"HL_TT": 0.00045, "HL_MM": 0.00015, "HL_TT_SLIP": 0.0005550799928753294, "HL_TT_SLIP_2X": 0.0011101599857506587, "HL_TT_RANGE": 0.0007456338704499581, "TEAM_FLOOR": 0.0035, "TEAM_FLOOR_2X": 0.007, "KRK_TT": 0.008, "KRK_TT_2X": 0.016, "KRK_MM": 0.004}

Variants 42; underpowered (n<100 on gate row) 0; train gates pass (n, net>0, t_gate>3, Holm<0.05) 0; holdout confirm (t>3) 0; RESEARCH-ONLY pass 0; cost-fragile 0; bad-print sensitive 0; robust to 2x 0; TEAM_FLOOR pass 0; Kraken floor pass 0; TRADABLE-CANDIDATE 0.

By signal family (train, gate row HL_TT_SLIP): positive-net variants / total; best t_gate

| family | variants | net>0 | best t_gate (variant) | train_pass | research pass |
|---|---|---|---|---|---|
| a MOM | 12 | 0 | -81.84 (a2-x15) | 0 | 0 |
| b MR | 12 | 0 | -51.87 (b2-x15) | 0 | 0 |
| c PULSE | 12 | 0 | -34.55 (c1-x15) | 0 | 0 |
| r1 Kalman | 6 | 0 | -46.52 (r1-x15) | 0 | 0 |

### BTC-USD: top 5 variants by train t_gate on HL_TT_SLIP

**c1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0081 | exit shares null
- train HL_TT_SLIP: n=43343 win=0.2930 net/trade=-0.000914 total=-39.6268 maxDD=39.8388 Sharpe=-12.045 t_trade=-34.55 t_day=-31.76 t_gate=-34.55 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=43343 win=0.1949 net/trade=-0.002024 total=-87.7479 maxDD=87.8507 Sharpe=-22.963 t_trade=-76.50 t_day=-60.55 t_gate=-76.50 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=43343 win=0.2516 net/trade=-0.001295 total=-56.1463 maxDD=56.3184 Sharpe=-16.364 t_trade=-48.95 t_day=-43.15 t_gate=-48.95 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=43343 win=0.2930 net/trade=-0.000923 total=-39.9951 maxDD=40.1899 Sharpe=-12.715 t_trade=-36.79 t_day=-33.53 t_gate=-36.79 p_rand=n/a p_shuf=n/a
- train HL_TT: n=43343 win=0.3200 net/trade=-0.000704 total=-30.5172 maxDD=30.7631 Sharpe=-9.438 t_trade=-26.61 t_day=-24.89 t_gate=-26.61 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=43343 win=0.0558 net/trade=-0.006805 total=-294.9282 maxDD=294.9282 Sharpe=-36.252 t_trade=-257.06 t_day=-95.59 t_gate=-257.06 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=43343 win=0.0174 net/trade=-0.013805 total=-598.3506 maxDD=598.3506 Sharpe=-38.213 t_trade=-521.34 t_day=-100.77 t_gate=-521.34 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=43343 win=0.0126 net/trade=-0.015805 total=-685.0428 maxDD=685.0428 Sharpe=-38.361 t_trade=-596.81 t_day=-101.16 t_gate=-596.81 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.2052, p1 trade -0.0139, loss days>=2% 1023, by side {"long": {"n": 19748, "mean_net": -0.0007401398501321461, "total_return": -14.61628176040962}, "short": {"n": 23595, "mean_net": -0.0010599921725431593, "total_return": -25.010515311155842}}
- train funding row: n=43343 win=0.2931 net/trade=-0.000914 total=-39.6256 maxDD=39.8376 Sharpe=-12.045 t_trade=-34.55 t_day=-31.76 t_gate=-34.55 covered share 0.0579
- holdout HL_TT_SLIP: n=10164 win=0.2294 net/trade=-0.001157 total=-11.7587 maxDD=11.8312 Sharpe=-16.661 t_trade=-33.52 t_day=-28.77 t_gate=-33.52
- holdout HL_TT_SLIP_2X: n=10164 win=0.1364 net/trade=-0.002267 total=-23.0428 maxDD=23.0903 Sharpe=-26.452 t_trade=-65.69 t_day=-45.67 t_gate=-65.69
- holdout HL_TT_RANGE: n=10164 win=0.1928 net/trade=-0.001538 total=-15.6324 maxDD=15.6957 Sharpe=-20.715 t_trade=-44.56 t_day=-35.76 t_gate=-44.56
- holdout HL_TT_SLIP_WINS: n=10164 win=0.2294 net/trade=-0.001157 total=-11.7587 maxDD=11.8312 Sharpe=-16.661 t_trade=-33.52 t_day=-28.77 t_gate=-33.52
- holdout HL_TT: n=10164 win=0.2571 net/trade=-0.000947 total=-9.6226 maxDD=9.7007 Sharpe=-14.083 t_trade=-27.43 t_day=-24.31 t_gate=-27.43
- holdout TEAM_FLOOR: n=10164 win=0.0284 net/trade=-0.007047 total=-71.6249 maxDD=71.6474 Sharpe=-37.148 t_trade=-204.15 t_day=-64.14 t_gate=-204.15
- holdout TEAM_FLOOR_2X: n=10164 win=0.0059 net/trade=-0.014047 total=-142.7751 maxDD=142.7897 Sharpe=-38.961 t_trade=-406.86 t_day=-67.27 t_gate=-406.86
- holdout KRK_TT: n=10164 win=0.0043 net/trade=-0.016047 total=-163.1037 maxDD=163.1164 Sharpe=-39.126 t_trade=-464.75 t_day=-67.55 t_gate=-464.75
- holdout risk: worst -0.0470, p1 -0.0101, loss days>=2% 206, by side {"long": {"n": 5010, "mean_net": -0.0010951977523383975, "total_return": -5.486940739215371}, "short": {"n": 5154, "mean_net": -0.0012168812507641748, "total_return": -6.271805966438556}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**r1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0034 | exit shares null
- train HL_TT_SLIP: n=47222 win=0.3357 net/trade=-0.001128 total=-53.2606 maxDD=53.2701 Sharpe=-17.642 t_trade=-43.27 t_day=-46.52 t_gate=-46.52 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=47222 win=0.2087 net/trade=-0.002238 total=-105.6880 maxDD=105.6907 Sharpe=-33.667 t_trade=-85.88 t_day=-88.78 t_gate=-88.78 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=47222 win=0.2854 net/trade=-0.001509 total=-71.2585 maxDD=71.2653 Sharpe=-23.343 t_trade=-57.90 t_day=-61.55 t_gate=-61.55 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=47222 win=0.3357 net/trade=-0.001124 total=-53.0955 maxDD=53.1050 Sharpe=-19.596 t_trade=-47.03 t_day=-51.67 t_gate=-51.67 p_rand=n/a p_shuf=n/a
- train HL_TT: n=47222 win=0.3678 net/trade=-0.000918 total=-43.3358 maxDD=43.3467 Sharpe=-14.427 t_trade=-35.21 t_day=-38.04 t_gate=-38.04 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=47222 win=0.0430 net/trade=-0.007018 total=-331.4089 maxDD=331.4089 Sharpe=-77.977 t_trade=-269.43 t_day=-205.62 t_gate=-269.43 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=47222 win=0.0095 net/trade=-0.014019 total=-661.9847 maxDD=661.9847 Sharpe=-98.913 t_trade=-538.58 t_day=-260.83 t_gate=-538.58 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=47222 win=0.0069 net/trade=-0.016019 total=-756.4349 maxDD=756.4349 Sharpe=-101.412 t_trade=-615.55 t_day=-267.42 t_gate=-615.55 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1454, p1 trade -0.0179, loss days>=2% 1255, by side {"long": {"n": 23784, "mean_net": -0.0009971034935883092, "total_return": -23.715109491504343}, "short": {"n": 23438, "mean_net": -0.0012605809617388605, "total_return": -29.545496581235412}}
- train funding row: n=47222 win=0.3358 net/trade=-0.001128 total=-53.2597 maxDD=53.2691 Sharpe=-17.642 t_trade=-43.27 t_day=-46.52 t_gate=-46.52 covered share 0.0772
- holdout HL_TT_SLIP: n=19565 win=0.2885 net/trade=-0.001085 total=-21.2250 maxDD=21.2537 Sharpe=-27.586 t_trade=-47.38 t_day=-47.63 t_gate=-47.63
- holdout HL_TT_SLIP_2X: n=19565 win=0.1486 net/trade=-0.002195 total=-42.9456 maxDD=42.9457 Sharpe=-51.472 t_trade=-95.88 t_day=-88.87 t_gate=-95.88
- holdout HL_TT_RANGE: n=19565 win=0.2277 net/trade=-0.001466 total=-28.6815 maxDD=28.6999 Sharpe=-36.412 t_trade=-64.03 t_day=-62.87 t_gate=-64.03
- holdout HL_TT_SLIP_WINS: n=19565 win=0.2885 net/trade=-0.001085 total=-21.2193 maxDD=21.2480 Sharpe=-27.696 t_trade=-47.65 t_day=-47.82 t_gate=-47.82
- holdout HL_TT: n=19565 win=0.3287 net/trade=-0.000875 total=-17.1132 maxDD=17.1476 Sharpe=-22.479 t_trade=-38.20 t_day=-38.81 t_gate=-38.81
- holdout TEAM_FLOOR: n=19565 win=0.0152 net/trade=-0.006975 total=-136.4614 maxDD=136.4614 Sharpe=-99.467 t_trade=-304.73 t_day=-171.73 t_gate=-304.73
- holdout TEAM_FLOOR_2X: n=19565 win=0.0018 net/trade=-0.013975 total=-273.4184 maxDD=273.4184 Sharpe=-113.730 t_trade=-610.77 t_day=-196.36 t_gate=-610.77
- holdout KRK_TT: n=19565 win=0.0012 net/trade=-0.015975 total=-312.5489 maxDD=312.5489 Sharpe=-115.168 t_trade=-698.24 t_day=-198.84 t_gate=-698.24
- holdout risk: worst -0.0596, p1 -0.0112, loss days>=2% 476, by side {"long": {"n": 9911, "mean_net": -0.001056703121166224, "total_return": -10.472984633878445}, "short": {"n": 9654, "mean_net": -0.0011137361874359823, "total_return": -10.752009153506974}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}



</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0075.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured as a five-venue table: the study kept summary rows only (no per-trade log). Its own cost rows (Hyperliquid taker/maker, team floor, Kraken taker 0.80% per side and 2x) are in `backtests/2026-12-04-lowfee-scalping/results-summary.md`; it is RESEARCH ONLY on Hyperliquid fees.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested on 1-minute data with its own harness (and Hyperliquid funding); no trailing-window book was built, and 1-minute history for 5 and 10 years was not fetched

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0075.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the low-fee scalping study (126 variants, 1-minute bars) kept summary rows only, no per-trade rows (Dec 5 regime REPORT); `results-summary.md` shows the fee story per variant.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L340; e.g. “- **Sources:** arXiv 2602.07018 **v4**, 2026-09-13 (https://arxiv.org/abs/2602.07018v4 and https://arxiv.org/h” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-01-source-checks.md` | mentions 1 line(s): L24; e.g. “- curl + Chrome user-agent: `papers.ssrn.com/sol3/papers.cfm?abstract_id=7520320`, `.../Delivery.cfm?abstracti” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L340; e.g. “- **Sources:** arXiv 2602.07018 **v4**, 2026-09-13 (https://arxiv.org/abs/2602.07018v4 and https://arxiv.org/h” |
| 2026-12-03 | Research note | `raw/research/sources/2026-12-03-backup-tokenomist-study-what-the-market-does-around-a-token-unlock.md` | mentions 1 line(s): L82; e.g. “Looking past the date for a moment: three days after a big unlock, funding was negative on 32% of coins. **A w” |
| 2026-12-03 | Research note | `raw/research/sources/uphold/location-supported_2026-12-03_webfetch.md` | mentions 1 line(s): L4; e.g. “- Fetched: 2026-12-03 23:40 MST America/Denver via WebFetch (curl at 23:40:51 MST returned HTTP 403 Cloudflare” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-05-x-references-review.md` | mentions 1 line(s): L77; e.g. “- **Article:** https://x.com/RetroChainer/status/2094697904971579463, title "GrokTrading: I Built My Agents a ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L116; e.g. “/ 19 / F&G spread multiplier / SHRINK / Source superseded: arXiv 2602.07018 v4 (retitled "Does Crypto Sentimen” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-phi-winter-review.md` | mentions 1 line(s): L63; e.g. “Good: Holm across a grid, train-only selection, phase-randomized surrogates, a momentum baseline, buy-and-hold” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L259; e.g. “/ 4 8no0x8 Pulse Desk demo / REJECT / F, plus H's method facts / Agree. F adds the scheduled-feed pattern, wh” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-backup-rohonchain-2125983264603320331-recovered.md` | mentions 1 line(s): L124; e.g. “/ api.vxtwitter.com / Cloudflare "Just a moment" challenge (not retried) /” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-batch-05-x-references.md` | mentions 1 line(s): L28; e.g. “/ 1 / RetroChainer "GrokTrading" (article 2094697904971579463, 2026-09-01; posts 2109375565551862237, 2026-10” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-retrochainer-groktrading-trading-floor.md` | mentions 1 line(s): L51; e.g. “/ Seat strategies (NOVA momentum BTC/ETH, PICO dip-buy SOL, VEGA breakouts) as edges / **Unverified signals** ” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-venue-alternatives.md` | mentions 1 line(s): L208; e.g. “/ **Farside** (ETF flows) / Page loads via Firecrawl scrape (full daily table, Jan 2024 onward) but plain curl” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-1-2026-12-04-R1-KALMAN-R2X-M126.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-2-2026-12-04-CONTROL-B-AND-ROWS.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-3-2026-12-04-O3-CHANGES.md` | mentions 2 line(s): L1, L6; e.g. “# AMENDMENT 3 to PREREG.md — Overseer 3 CHANGES (seven changes) on lowfee-scalping” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-evening-window-review.md` | mentions 4 line(s): L6, L11, L74, L135; e.g. “- PART A, low-fee 1-minute scalping prereg: **CHANGES** (7 numbered changes, section A9). Not approved to run ” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-lowfee-scalping-clearance.md` | mentions 1 line(s): L1; e.g. “# Overseer 3: lowfee-scalping clearance addendum (diff check of Amendment 3)” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | mentions 2 line(s): L176, L178; e.g. “## 5. Frozen candidate rules for low-fee scalping prereg” |
| 2026-12-04 16:30 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L183` | lowfee-scalping PREREG (1m scalping family a/b/c x holds+bracket, m=90, R1..R10 reserved) (sha ef2d7ec8954b) |
| 2026-12-04 16:41 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L185` | lowfee-scalping AMENDMENT 1: reserved slots R1 (Kalman z reversal, K=0.10, sigma 60-bar, Z>+-2 turning) + R2-X (stop 0.40% / target 0.75%, cap 15 min); m 90 -> 126 (42 va (sha c4f4f849270c) |
| 2026-12-04 16:49 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L186` | lowfee-scalping AMENDMENT 2: shuffled-timing B 1,999 -> 4,999 (Holm infeasible at m=126 otherwise, found by synthetic self-test); controls only on HL_TT_SLIP and HL_TT_SL (sha 2e7e45fd979e) |
| 2026-12-04 16:58 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L187` | lowfee-scalping CODE LOCK (engine, selftest, run driver, data code) after synthetic self-test 35/35 PASS on amended engine (Amendments 1+2) (sha 233c8f1c658e) |
| 2026-12-04 21:30 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L62` | 2026-12-04 21:30 MST — the Owner approves four extra D. Winter phi designs (backtest only) |
| 2026-12-04 21:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L188` | lowfee-scalping DATA/COST LOCK: COSTS.json (train-only Corwin-Schultz s_cs, range s_rng, Roll descriptive; no strategy) (sha d4f5ba8ee257) |
| 2026-12-04 21:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L189` | lowfee-scalping DATA/COST LOCK: DATA-QUALITY.md (per coin-year rows, gaps, flat/zero-vol bars, Kraken 1m spot-check incl. SOL) (sha 39655a5ab238) |
| 2026-12-04 21:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L190` | lowfee-scalping DATA/COST LOCK: MANIFEST.sha256 (272 files; verified 2026-12-04 21:35 MST, 0 mismatches) (sha f8d373d4a7bc) |
| 2026-12-04 21:46 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L192` | lowfee-scalping clearance: OVERSEER 3 REVIEW (status CHANGES; 7 required changes; not approved to run) (sha ca5ca9e8458b) |
| 2026-12-04 22:00 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L201` | lowfee-scalping AMENDMENT 3: Overseer 3 CHANGES items 1-7 (two-distinct-row guard + run-time MANIFEST/COSTS checks, team-floor and Kraken tradable tier, HL_TT_RANGE secon (sha f36c0894e6fb) |
| 2026-12-04 22:00 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L202` | lowfee-scalping CODE LOCK v2 (engine, guardlib, run driver, selftest, data code; all chmod 444) after synthetic self-test 65/65 PASS on the Amendment-3 engine and guard (sha 4f2ff83ef665) |
| 2026-12-04 22:04 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L203` | lowfee-scalping clearance: OVERSEER 3 REVIEW (status CLEARED, BACKTEST RUN ONLY) (sha 76fc956794ce) |
| 2026-12-04 22:06 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L204` | lowfee-scalping clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY (sha 76fc956794ce) |
| 2026-12-04 22:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L205` | lowfee-scalping REPORTING ADDENDUM + chain script (report_lowfee.py selects, counts and formats numbers from results-*.json only; chain.sh runs train, then holdout once,  (sha 7e0c9512553f) |
| 2026-12-04 22:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L206` | lowfee-scalping RUN LAUNCH: detached chain (setsid nohup code/chain.sh): run_lowfee.py train --review 76fc9567, then ONLY IF train exits 0 run_lowfee.py holdout --review  (sha 5f7d733cf8ba) |
| 2026-12-04 22:19 | PREREG-LOG row | `backtests/PREREG-LOG.md#L211` | lowfee-scalping COMPLETION: chain done 22:07:21 MST (train exit 0 22:06:58, holdout run once exit 0 22:07:21, report exit 0). 126 variants x 3 coins (42 per coin); 0 trai (sha summary 1a65) |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/2026-12-04-lowfee-scalping/fees/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Code lock / hashes | `backtests/2026-12-04-lowfee-scalping/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/2026-12-04-lowfee-scalping/selftest-results-v1-35checks.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-four-mood/DATA-SOURCES.md` | mentions 1 line(s): L4; e.g. “- Costs: Kraken Pro Tier 1 0.40% maker / 0.80% taker (COST-RULE-2026-12-03-2326, sha 1660d5a2...650c); measure” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/DATA-QUALITY.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/DATA-SOURCES.md` | mentions 1 line(s): L1; e.g. “# DATA-SOURCES (lowfee-scalping)” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-lowfee-scalping/PREREG.md` | listed in the catalog (prereg_path); mentions 3 line(s): L1, L7, L12; e.g. “# PREREG: low-fee 1-minute scalping family (long + short) — BACKTEST ONLY” |
| ~2026-12-04 23:15 | README | `backtests/2026-12-04-lowfee-scalping/README.md` | mentions 4 line(s): L1, L3, L4, L7; e.g. “# 2026-12-04-lowfee-scalping — STATUS (BACKTEST ONLY; no strategy has run on real data)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/data-quality.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-04-lowfee-scalping/logs/` | 10 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-lowfee-scalping/prereg/CODE-HASHES-v2.sha256` |  |
| ~2026-12-04 23:15 | Holdout lock | `backtests/2026-12-04-lowfee-scalping/results-holdout.LOCK` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-holdout.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-holdout.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-summary.md` | listed in the catalog (results_path); mentions 9 line(s): L30, L32, L33, L160, L162, L163 (+3 more); e.g. “/ a MOM / 12 / 0 / -81.84 (a2-x15) / 0 / 0 /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-04-lowfee-scalping/results-train.json` |  |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/2026-12-04-lowfee-scalping/results.sha256` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-04-lowfee-scalping/scale-timing-synthetic-v1.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/2026-12-04-lowfee-scalping/selftest-results.json` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-04-pulse-set/PREREG.md` | mentions 2 line(s): L23, L62; e.g. “- The 1m data in 2026-12-04-lowfee-scalping/data/coinbase is NOT used by any primary (read-only, untouched).” |
| ~2026-12-04 23:15 | Strategy note | `strategies/four-mood-regime.md` | mentions 1 line(s): L3; e.g. “- **Status:** idea, queued after low-fee scalping” |
| ~2026-12-04 23:15 | Strategy note | `strategies/low-fee-scalping.md` | listed in the catalog (prereg_path); mentions 2 line(s): L1, L6; e.g. “# Low-fee scalping (many tiny trades)” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-four-mood/PREREG.md` | mentions 3 line(s): L10, L11, L92; e.g. “- CPU: every process runs under `nice -n 19` on at most 2 cores. No file or process of round2-2026-12 or 2026-” |
| ~2026-12-04 23:16 | Study file | `backtests/2026-12-04-lowfee-scalping/COSTS.json` |  |
| ~2026-12-04 23:16 | Code lock / hashes | `backtests/2026-12-04-lowfee-scalping/MANIFEST.sha256` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-lowfee-scalping/code/` | 13 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-lowfee-scalping/data/` | 272 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Results | `backtests/2026-12-04-lowfee-scalping/results-train.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-04-lowfee-scalping/run-logs/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L58; e.g. “- DSR n_trials: 7 (this set, reported) and cumulative 209 = 76 (round-2 cumulative lower bound, which includes” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-winter-cycle/PREREG.md` | mentions 4 line(s): L11, L31, L74, L116; e.g. “- What the author read of outcomes: round-2 headline outcome lines as relayed in chat (W/F/P: no passes; weekl” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/cb-perps-overview.txt` | mentions 1 line(s): L1; e.g. “Just a moment...” |
| ~2026-12-04 23:57 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/cb-perps-spec.txt` | mentions 1 line(s): L1; e.g. “Just a moment...” |
| 2026-12-05 | Overseer review / clearance | `backtests/2026-12-04-four-mood/AMENDMENT-4-2026-12-05-O3-REVIEW.md` | mentions 1 line(s): L49; e.g. “10. **Guard hardening.** New code/fm_guardlib.py, ported from 2026-12-04-lowfee-scalping/code/guardlib.py (sha” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-pulse-set-review.md` | mentions 1 line(s): L38; e.g. “6. **Risk.** From the locked round-2 engine (hash-checked, read-only): risk 0.5% of equity per trade (RISK = 0” |
| ~2026-12-05 00:00 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access-data/pages/gemini-predictions.txt` | mentions 1 line(s): L1; e.g. “Just a moment...” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | mentions 1 line(s): L297; e.g. “- Low-fee scalping (126 variants): summary rows only. The summary still shows the fee story, for example a1-x1” |
| ~2026-12-05 13:06 | Results | `backtests/2026-12-04-winter-cycle/report/results-final_wc-first.md` | mentions 1 line(s): L6; e.g. “- BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib ro” |
| ~2026-12-05 13:07 | Results | `backtests/2026-12-04-winter-cycle/results.md` | mentions 1 line(s): L6; e.g. “BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib roun” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-dexscreener-terms-check.md` | mentions 1 line(s): L32; e.g. “/ dexscreener.com robots.txt, /terms, /terms-of-service, /legal / https://dexscreener.com/robots.txt and the t” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | mentions 1 line(s): L218; e.g. “/ PH-NEST-DW / **Daily + weekly trend agreement, flat on disagreement.** Applied to a momentum basket across 1” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 4 line(s): L16, L94, L344, L358; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 2 line(s): L155, L373; e.g. “/ M-0017-T2 / Monthly rebalance at month end for an equal-weight top-N trend portfolio / Change from parent: r” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-what-if-fee-pages/2026-12-06-1627MST-coinbase-help-fees.txt` | mentions 1 line(s): L2; e.g. “Just a moment... Enable JavaScript and cookies to continue” |
| ~2026-12-06 15:08 | Idea / reference note | `references/repo-rules/INDEX.md` | mentions 1 line(s): L12; e.g. “/ Numba / https://github.com/numba/numba / [numba.md](../references/repo-rules/numba.md) / JIT kernels in the low-fee scalping engine /” |
| ~2026-12-06 15:09 | Idea / reference note | `references/repo-rules/numba.md` | mentions 1 line(s): L3; e.g. “JIT compiler for numeric Python. The team uses it in the low-fee scalping engine kernels.” |
| ~2026-12-06 16:33 | Idea / reference note | `references/2026-12-06-what-if-fee-pages/FETCH-LOG.md` | mentions 1 line(s): L18; e.g. “`2026-12-06-1627MST-coinbase-help-fees.html` / `.txt`: https://help.coinbase.com/en/coinbase/trading-and-fundi” |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L64, L65, L66; e.g. “/ 2026-12-04 22:08 MST / Low-fee scalping screen (BTC-USD) / 2026-12-04-lowfee-scalping / 2017-01-01T00:00:00+” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-OTHER.md` | mentions 2 line(s): L8, L11; e.g. “### M-0075 Low-fee 1-minute scalping” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-S1S2.md` | mentions 1 line(s): L66; e.g. “/ M-0017-T2 / rebalance every other Sunday → rebalance at month end / Each coin runs its own Donchian ensemble” |
| ~2026-12-06 17:29 | Idea / reference note | `references/snapshots/2026-12-06-etf-terms-checks/sosovalue-robots.txt` | mentions 1 line(s): L1; e.g. “Just a moment...” |
| ~2026-12-06 17:29 | Idea / reference note | `references/snapshots/2026-12-06-etf-terms-checks/theblock-terms.txt` | mentions 1 line(s): L1; e.g. “Just a moment...” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L40; e.g. “- M-0075 Low-fee 1-minute scalping (tested): T1 to T4 'hard-trim survivors, not queued' (team 1-minute scalpin” |
| ~2026-12-06 17:45 | Study file | `backtests/2026-12-06-hedge-v2/logs/guard-test-codelock.md` | mentions 1 line(s): L6; e.g. “Valid keys unchanged (still present after the row): shorts-futures FC (live official run), shorts-futures SA, ” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/bgk-yale-first-2-pages.txt` | mentions 1 line(s): L47; e.g. “Hamilton’s forecasts were based upon a momentum strategy. Our finding suggests a plain reason” |
| ~2026-12-06 17:48 | Idea / reference note | `references/2026-12-06-ta-strategies-lead-brain-research-data/bgk.txt` | mentions 1 line(s): L47; e.g. “Hamilton’s forecasts were based upon a momentum strategy. Our finding suggests a plain reason” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L204, L517; e.g. “- **Related pages:** [strategies/low-fee-scalping.md](../strategies/low-fee-scalping.md) · [strategies/kalman-” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L42; e.g. “- M-0075 Low-fee 1-minute scalping (tested): T1 to T4 'hard-trim survivors, not queued' (team 1-minute scalpin” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 11 line(s): L326, L329, L472, L520, L521, L578 (+5 more); e.g. “- **Date reached:** Dec 4, 2026 (the Owner approved the low-fee scalping test at 4:22 PM MST; fees verified from Hyp” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L112, L625; e.g. “/ M-0075 / Low-fee 1-minute scalping / tested; 0 of 42 BTC variants underpowered on the gate row (n<100); ETH/” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L42; e.g. “- M-0075 Low-fee 1-minute scalping (tested): T1 to T4 'hard-trim survivors, not queued' (team 1-minute scalpin” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L143; e.g. “/ M-0075 / Low-fee 1-minute scalping / tested / tested on 1-minute data with its own harness (and Hyperliquid ” |

Trail size: 99 items. FINDINGS.md conclusion IDs mentioning this method: C-05, C-23, C-29.

By type: Amendment / addendum ×3; Code lock / hashes ×4; Decision (Lead Brain / the Owner ruling) ×2; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×21; Overseer review / clearance ×8; PREREG / plan ×7; PREREG-LOG row ×6; PREREG-LOG: CODE LOCK ×2; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×3; README ×1; Research note ×4; Results ×8; SOURCES.md line ×1; Self-test ×2; Strategy note ×2; Study file ×14; Study folder (grouped) ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
