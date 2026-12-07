# SA-03 / SA-05 block backfill: five-venue fee rows and Rising / Sideways / Falling splits (2026-12-06)

Written 2026-12-06 (about 6:45 PM MST) by the Crypto Backtester for audit items SA-03 (venues) and SA-05 (regimes) in `ops/AUDIT-LEAD-BRAIN-2026-12-06.md`. **DESCRIPTIVE, POST-HOC, REPORT ONLY.** No locked study was re-run (no train, no holdout), no gate, verdict, threshold or prereg changed, nothing trades. Every figure comes from an existing trade log, daily equity file or per-segment summary already on the box.

## What was written
- Per-trade output (RULES per-trade rule): `outputs/per-trade-labeled.csv`, every per-trade row used for the computed splits with its method, cell, before-fee and after-cost return, entry day (UTC), coin and regime label.
- One block file per method under `outputs/blocks/`, copied unchanged into `ops/method_blocks/` (format: `ops/method_blocks/README.md`; the page builder shows each file as written).
- Regimes: 35 computed or quoted (M-0001, M-0002, M-0003, M-0004, M-0005, M-0006, M-0007, M-0011, M-0012, M-0013, M-0014, M-0015, M-0016, M-0017, M-0018, M-0019, M-0020, M-0021, M-0035, M-0036, M-0037, M-0040, M-0041, M-0078, M-0093, M-0094, M-0095, M-0096, M-0097, M-0098, M-0099, M-0100, M-0101, M-0102, M-0120); 19 stated as not measured / not applicable with the reason (M-0008, M-0030, M-0031, M-0038, M-0039, M-0042, M-0048, M-0051, M-0055, M-0065, M-0066, M-0074, M-0075, M-0084, M-0085, M-0086, M-0089, M-0090, M-0092).
- Venues: 11 computed (M-0092, M-0093, M-0094, M-0095, M-0096, M-0097, M-0098, M-0100, M-0101, M-0102, M-0120); 20 stated as not measured / not applicable with the reason (M-0030, M-0031, M-0038, M-0039, M-0048, M-0051, M-0055, M-0065, M-0066, M-0074, M-0075, M-0078, M-0084, M-0085, M-0086, M-0089, M-0090, M-0099, M-0146, M-0147).
- What-if: no new what-if figures. All 71 tested pages already show a what-if table or a stated reason from the what-if master (`backtests/2026-12-06-what-if-1-5-10/results.md`); the stale "queued" text for M-0146 and M-0147 there was corrected in the same session (logged separately).

## Order of work
The audit gives no per-method ranking, so the order was: The Owner-executable first, then largest trade count. Recurring buys (M-0001 to M-0007), the S1/S2 ten-year books (M-0011 to M-0018), the Dec 3 screens (M-0093 to M-0102), round 2 (M-0019 to M-0021, M-0035 to M-0037, M-0040, M-0041), then the shorts-allowed set (M-0078), quiet-vol (M-0092), ETH/BTC rotation (M-0099) and the Backup phi pilot (M-0120); the rest have no trade log and got a stated reason.

## Definitions (no new definitions were made)
- Regime: the team's REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`, Dec 5 12:47 MST), labels taken from the saved `findings/market-regimes/tables/regimes.pkl`: R = close(D-1)/close(D-91) - 1 on Coinbase daily closes; Rising above +15%, Sideways -15% to +15%, Falling below -15%; a trade takes its coin's label on its entry day (weekly multi-coin books use BTC's label). Cells under 30 trades are marked too few to judge. Hindsight-free labels, but descriptive only.
- Recurring buys: each day's change in the ten-year program's account value is given that day's label (the method in `findings/market-regimes/code/analyze.py`). After-cost only (before-fee daily files were not kept).
- Venues: 11 computed (M-0092, M-0093, M-0094, M-0095, M-0096, M-0097, M-0098, M-0100, M-0101, M-0102, M-0120); 20 stated as not measured / not applicable with the reason (M-0030, M-0031, M-0038, M-0039, M-0048, M-0051, M-0055, M-0065, M-0066, M-0074, M-0075, M-0078, M-0084, M-0085, M-0086, M-0089, M-0090, M-0099, M-0146, M-0147).
- **jurisdiction list:** when this backfill started, the what-if / fees.md list and CB-23 NOTE 5 (`backtests/2026-12-06-cb23-ta-fib/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md`) disagreed (NOTE 5 put OKX US in the jurisdiction group and marked Coinbase Advanced not confirmed). Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, added to `references/fees.md` at 18:39 MST) settles it the same way these blocks rank: confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. CB-23 NOTE 5 itself was not edited (it is hashed and logged).

## Limits and labels
- Round-2 splits use the what-if backfill's re-simulation trade log (locked rules, 10-year trailing window to 2026-12-06), not the study's train/holdout; the locked study kept no per-trade rows.
- Dec 3 screens are unsized (one unit per trade): per-trade means only, no $1,000 account. Their rows are split by variant and segment (fit / holdout) instead of pooled as in the Dec 5 report.
- M-0095 venue rows scale each week's PF cost by (2 x venue taker) / 1.60%; that scaling is an assumption stated in the block.
- M-0092 venue rows come from per-segment summary rows (n, mean gross bps), not a per-trade file; mean minus a flat fee is exact when every trade pays it.
- M-0078 regime block quotes the study's own regime-split files; its venue block is not measured (per-trade column basis not confirmed; see the block).
- M-0011, M-0013, M-0015, M-0018, M-0078 short rows and M-0120 short trades are NOT EXECUTABLE BY the Owner.
- Regime labels end 2026-12-03 (the label file); trades after that are Unlabeled.
- Not measured is written wherever the log or data does not exist; no figure was estimated.

## Data sources (all read only, all on the box)
`backtests/lookback-2026/ten-year/dca/outputs/*_ten_year_pf_daily.csv`; `backtests/lookback-2026/ten-year/outputs/*_pf_trades.csv`; `backtests/2026-12-03-b07-*/exports/trades_all_variants.csv`, `weeks_J1K1.csv`, `weeks_J2K2.csv`, `weeks_all_variants.csv`; `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`; `raw/research/backup-phi-winter-pilot/trades_<COIN>-USD.csv`; `backtests/2026-12-03-quiet-vol-breakout/exports/BTC_USD.csv`, `ETH_USD.csv`; `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-*.md`; `findings/market-regimes/tables/regimes.pkl` (Coinbase daily closes, `raw/history10y/1d`). No new download, no Binance, no Firecrawl, no keys.

## Rerun
`cd backtests/2026-12-06-sa-blocks-backfill && nice -n 19 python3 -B code/backfill.py` (about 2 seconds; writes `outputs/blocks/` and `outputs/summary.json`), then copy `outputs/blocks/*.md` to `ops/method_blocks/` and run `python3 ops/methods_build.py`. Hashes: `HASH-LIST.sha256`.
