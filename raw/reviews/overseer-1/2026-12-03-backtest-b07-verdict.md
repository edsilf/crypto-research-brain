# Overseer 1 verdict: Crypto Backtester batch 07 (2026-12-03)

**Overall: REJECT.** All 10 testable items FAIL their holdout under the binding Kraken Pro cost and also fail the 0.70% RT floor sensitivity. Nothing here is a usable edge, an entry, or a promotion to paper. I can only block or shrink; this batch does not loosen earlier calendar / no-entry / unlock or process rules.

Reviewer: Crypto Overseer 1. Date: 2026-12-03, America/Denver. Other overseers' verdicts were not read. Backtester files were not modified. Every holdout n / mean / t below was recomputed from the trade-level (or weekly) CSVs in each folder's `exports/`.

Binding pass/fail cost (batch Amendment 1, `test_plan-amendment-20261203-2326-KRAKEN-COST.md`, sha256 `52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e`, verified): PF = max(Kraken Pro taker 0.80%/side × 2 + measured Kraken p90 touch spread + 2× p90 $10k slippage, 70 bps), plus the 2× hurdle. I used the figures in `_shared/cost_model.json` (measured 2026-12-03 22:18:27 America/Denver): BTC **164.95641038761477** bps, ETH **162.59595426304986** bps, SOL/alts **160.0** bps (fees only; spread/slippage not measured, so a lower bound). The claim that Kraken Pro became the primary venue by a the Owner decision at 23:22 America/Denver is still an agent-relayed statement, not independently verified here. The cost is stricter than the 0.70% floor, so it is fine as a hurdle; the FAILs also hold at 70 bps (see sensitivity).

---

## Hashes and timing

Recomputed sha256 values match `PREREG-LOG.md` exactly for every B07 plan and amendment:

| file | sha256 | mtime (America/Denver) |
|---|---|---|
| `test_plan-COMMON.md` | `49aca66bb29d98b852217a8d7d1429d9a2c91ecb7380d25ab07fe70393bb7c7f` | 23:09:16 |
| item 1 `test_plan.md` | `8bfc36cfab2764327e065d3256d741923b3847e0c8e32336aa08b272f1670a9d` | 23:10:01 |
| item 2 `test_plan.md` | `c48367f9ae4f1eeaa6e26c0c67ace709c2c503b18466a4e7385ae582186389ee` | 23:10:01 |
| item 3 `test_plan.md` | `4102b9985eb087a45ee5e58856b3a9943b3379af0187a3e7025ad59f305889f3` | 23:10:01 |
| item 4 `test_plan.md` | `10e1af9dce00b57d561f372ec746d1cbe68701d26ae5c1a32fd2670b66054e38` | 23:10:01 |
| item 6 `test_plan.md` | `1ca0143fac98234a513f8fff8743a8a6efe5620a8f64443474311df76b3bcf39` | 23:10:01 |
| item 9 `test_plan.md` | `584c54421c5410c9b21c43a6f05fda5e5280e8b4273b128ce5dada07787debd0` | 23:10:01 |
| item 10 `test_plan.md` | `af2ed7320a15b8e32144dacd79478cf565fac258e196e828c0508b24e7392ff7` | 23:10:01 |
| item 11 `test_plan.md` | `1e58935d28867b5db7bc3d526384a9fbebe5df1df3b279409f410892562899d8` | 23:10:01 |
| item 12 `test_plan.md` | `bdcf8d8a8e793fcf20762bdc302b3c90b4609ad899b4d1f3191c89b223cff95f` | 23:10:01 |
| item 13 `test_plan.md` | `c2c278b1f7f3f11bacb467cd96882e99abac85dc62a4ebe69b6fe1d4add9faa3` | 23:10:01 |
| item 9 Amendment 1 | `73bcb2edbd31ab0e5a519f7335c8ccceaecf04309126802e0beade7ddfdf1b58` | 23:16:56 |
| batch Amendment 1 (Kraken PF) | `52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e` | 23:23:29 |
| `test_plan-FORWARD-WINDOWS.md` (F1–F4) | `eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495` | 23:23:29 |

All of those plan files are mode 444. Approximate clock labels inside plan files ("~23:15", filename `2335` / `2326`) are wrong, as the Backtester already disclosed; PREREG-LOG times (23:10, 23:16, 23:23) match the file mtimes and are the record.

Timing is consistent with hashing before the corresponding results:

- COMMON 23:09:16 and item plans 23:10:01 are before the first data file (`data/coinbase_products.json` 23:10:42) and before fetch-script mtimes (23:10:18 onward).
- Item 9 Amendment 1 is 23:16:56; `run.py` is 23:17:25; first `results_PF70_superseded.json` for item 9 is 23:24:17. That is consistent with "logged before any return statistic."
- Batch Amendment 1 is 23:23:29; `b07lib.py` / `b07engine.py` were updated 23:23:52 (after the hash); item 3 and item 6 (not previously evaluated) have run logs at 23:25:30 and 23:30:21. I cannot independently prove the PREREG-LOG *row* was written at 23:23, only that the amendment file predates the recost outputs.
- PF70 superseded files for items 1, 2, 4, 9, 10, 11, 12, 13 were written 23:24:03–23:24:29, after the amendment mtime. The first look at those holdouts is therefore not independently timestamped in the archived files; the amendment discloses it, and I treat those holdouts as viewed twice. Primaries and gross means are identical between PF70 and the Kraken recost (see below), so the second look did not re-select.
- Final `results.json` / `results.md` in every folder share mtime 23:33:21 (batch Holm pass). `PREREG-LOG.md` itself was later appended (mtime 23:36:45).

COMMON cites source spec `raw/research/2026-12-03-batch-07-broad-sweep.md` sha256 `2958bbcc1b7075e827456251579b51f6bd8315f17ceaed09a10b43c5c0c7d32e`. The live file's mtime is 23:15:07 and its current sha256 is `9ac5a11a7de515202e8f2926deff8e9fd3d2c323f4f50ae21d8e591f3dfe13e1`. I judged the backtests against the frozen item plans, not the later live research file. Archive the hashed spec.

---

## Cost application and 0.70% sensitivity

On every row of every `trades_all_variants.csv`, `net_bps_PF = gross_bps - pf_rt_bps` exactly (0 mismatches, max abs diff 0). The `pf_rt_bps` column is 164.95641038761477 for BTC, 162.59595426304986 for ETH, and 160.0 for SOL. Weekly portfolios (items 3 and 10) charge turnover rather than a flat per-trade cost; their reported net excess equals a gross-minus-cost reconstruction, and item 3's S_FLOOR70 row matches scaling that cost by 70/160.

PF70 superseded files vs current results: same primary, same holdout n, same mean gross; only net and t change, and the PF70 net equals gross − 70 (or the corresponding turnover-scaled 70 bps cost for item 10). That supports "re-cost of the same trades, no re-selection."

S_FLOOR70 (0.70% RT, sensitivity only) — recomputed from CSVs, or from the weekly series / published S_FLOOR70 row for items 3 and 10:

| item | primary | n (holdout) | S70 net bps | S70 t |
|---|---|---:|---:|---:|
| 1 | USDC_BTC | 28 trades | −123.329313 | −0.976957 |
| 2 | A_W7 | 17 trades | +150.907900 | +0.633997 |
| 3 | J1K1 | 104 weeks (314 entries) | +8.518745 /wk excess | +0.129731 |
| 3 | J2K2 | 104 weeks (332 entries) | −50.238183 /wk excess | −1.026240 |
| 4 | SOL_H7 | 5 trades | −800.889961 | −2.718389 |
| 6 | U_SOL | 13,724 trades | −69.836142 | −210.925190 |
| 9 | event_24h | 68 trades | −83.159350 | −3.475832 |
| 10 | ETH_20_100 | 161 weeks (28 switches) | −3.813063 /wk excess | −0.159299 |
| 11 | SOL_liq_proxy_24h | 72 trades | −105.368755 | −2.311609 |
| 12 | ribbon_H90 | 8 trades | −507.098236 | −0.585905 |
| 13 | solana_dexvol_7d | 29 trades | −153.321390 | −0.772202 |

**Nothing is positive at 70 bps with t > 3.** Item 2 is the only primary with a positive 70 bps (or Kraken) mean, and its t is 0.63 (n=17). Item 3 J1K1 is a small positive at 70 bps (t=0.13). Item 10's *gross* excess is only +7.682511 bps/week (t=0.326), so no cost cut can produce t > 3. Among other holdout variants I scanned in the trade CSVs, none reach t > 3 at 70 bps either (the least-bad I saw was item 1 `total_ETH` holdout S70 about +198.86 bps, t=1.12, n=33).

Holm over the 11 batch primaries: I recomputed from the `p_one` values in `batch_holm.json` / `results.json`. The smallest raw p is item 2 at 0.4085703056450318; × 11 = 4.49, so every Holm-adjusted p is 1.0, matching the Backtester.

---

## Lookahead and construction

COMMON lag rules are implemented in the runners I read:

- **Item 1 (USDC/stablecoin supply):** `S` dated D is aligned to open of D+2 (`T - 2 days`). Trailing 365-day quantile/median use a rolling window ending at D. Residual risk: DefiLlama is a single snapshot (fetched 23:11); historical points can be restated. That is not a code lookahead bug; F2 correctly plans to store each future pull with its fetch time.
- **Item 2 (Coinbase premium):** signal at close D, position from open D+1 (`np.r_[False, …[:-1]]`). OKX 1Dutc confirmed bars only (`confirm` flag 1); incomplete last bar dropped. Coinbase daily close is divided by the OKX close on the same 00:00 UTC date. **The OKX substitute is labeled** in the plan, `data_source.md`, `results.md` title ("Coinbase vs OKX BTC-USDT"), and notes ("CryptoQuant's index uses Binance; this is a Coinbase-vs-OKX premium, not identical"). Residual: BTC-USD vs BTC-USDT (stablecoin basis), not a Binance premium.
- **Item 4 (Fear & Greed):** event dated D is used at open D+1. The alternative.me series is timestamped 00:00 UTC of the labeled day. The 23:11 fetch already contained a 2026-12-04 row (with `time_until_update` implying a next update near 00:00 UTC Dec 5); `L.CUT = 2026-12-04 00:00 UTC` drops it, so the last used value is D=Dec 3, entered at the Dec 4 open. For this snapshot that is after publication. I did not independently verify historical publication clocks; the plan should say so.
- **Item 6:** trigger on bar t, enter next bar; last possibly partial Kraken 15m bar dropped; taker-share median uses a `.shift(1)` 96-bar window (prior bars only).
- **Item 9 (MSTR 8-K):** entry = first hourly open at or after `max(Monday 09:00 ET, EDGAR acceptanceDateTime)`, with acceptance treated as UTC. I checked all 91 rows of `exports_event_list.csv`: every Monday, zero `entry < need` violations, entry always equals `ceil(need, 1h)`, and no entry equals the acceptance instant (minimum entry−acceptance ≈ 0.18 hours). No filing-time lookahead in the event list. Amendment 1 (table classifier) is a text-format change only and was hashed before return files exist.
- **Item 11 (liquidation proxy):** 1st percentile and volume median use `.shift(1)` (prior bars only); trigger at bar t close, long at next open, exit +24 bars. Explicitly a price/volume proxy (no liquidation data). **Plan and code: "No stop-loss."** Standing rule: a stop with every buy. This item cannot be accepted for trading use regardless of sample or cost.
- **Item 12 (hash ribbons):** MA30/MA60 of mempool.space daily `avgHashrate`; signal day D (MA30 crosses back above MA60) enters at open D+2, 90-day hold. Gaps are forward-filled (no lookahead). 13 pre-Coinbase signals are correctly left unmeasured.
- **Item 13 (SOL DEX volume):** `C_D` used at open D+2; last in-progress DefiLlama point dropped. Same single-snapshot restatement residual as item 1.
- **Item 3:** Sunday 00:00 UTC rebalance using bars closed before the rank date, as planned. I did not re-derive the whole universe from raw candles; weekly holdout numbers reproduce from the exported week files.
- **Item 10:** Sunday signal from Saturday closes; cost on switches ≈ one RT (holdout switch-week cost-gap mean 162.025538 bps, in the BTC/ETH PF range). Stay-week excess net vs gross can differ slightly because the 50/50 benchmark is also charged turnover; not a lookahead issue.

Primary selection: where the plan says "highest fit gross t," the fit gross-t ranking I recomputed matches the chosen primary (item 1 USDC_BTC 2.787 vs USDC_ETH 2.779; item 2 A_W7; item 4 SOL_H7 is the only non-negative fit gross t; item 6 U_SOL; item 10 ETH_20_100; item 11 SOL). Item 9's primary is pre-declared `event_24h` (no fit selection); `event_72h` has a higher fit gross t (1.567 vs 0.470) and was correctly not promoted. Item 3 co-primaries are pre-committed.

Split: the engine uses calendar 70/30 of the eligible window (`start + 0.7*(end-start)`), with trades assigned by entry time. Item 9's own plan says "Split 70/30 by event date." The implemented split is 23 fit / 68 holdout events (holdout entries 2025-03-17..2026-11-30), which matches a calendar 70/30 from the first event (~2021-03-01) through the last bar, not a 70/30 event-count split (~64/27). This does not change the FAIL (holdout is larger and still deeply negative). Amend the item plan or change the split; do not loosen anything.

---

## Per-item verdicts

Reproduced Kraken-PF holdout figures (claimed values in parentheses when they are a rounding of the same number):

### 1. Stablecoin supply (USDC_BTC) — REJECT (FAIL, insufficient sample)

n=28, gross=−53.329313 bps, net=−218.285723, t=−1.729157 (claimed 28 / −218.3 / −1.73). Fit n=80, fit gross t=2.787. Holdout cannot pass at 70 bps either. Single-snapshot DefiLlama restatement residual remains.

### 2. Coinbase premium vs OKX (A_W7) — REJECT (FAIL, insufficient sample)

n=17, gross=+220.907900, net=+55.951490, t=+0.235065 (claimed 17 / +56.0 / 0.24). One-sided p=0.4086. Win rate 0.235. At 70 bps: +150.907900, t=0.633997. Even at S_BA4 (4 bps): net +216.91, t=0.91, still far from t > 3 and n=17. **This is clearly insufficient. Nothing in `results.md`, `results.json`, or `B07-SUMMARY.md` claims it as promising** — they label it FAIL / insufficient sample and "Coinbase vs OKX," not a Binance premium. Walk-forward mean net inside fit is large and positive, but G1 (fit permutation) is already false, and the holdout does not confirm.

### 3. Long-only cross-sectional momentum — REJECT (FAIL)

J1K1: 104 weeks, 314 entries, excess gross +56.265680 bps/wk (t=0.858305), excess net −52.870170 (t=−0.802878). J2K2: 104 weeks, 332 entries, excess gross −27.404843 (t=−0.560026), excess net −79.595336 (t=−1.624705). Matches claimed −52.9 / −0.80 and −79.6 / −1.62. n_entries clears 100; the t and net-mean gates fail at PF and at 70 bps. Deviations: random-quintile baseline uses **200** full re-sims, not 10,000; PBO CSCV uses **S=8**, not S=16 in COMMON. Those do not change the FAIL. Item 3 uses 160 bps for every name (lower bound for alts), as the amendment disclosed.

### 4. Fear & Greed extreme-fear (SOL_H7) — REJECT (FAIL, insufficient sample)

n=5, gross=−730.889961, net=−890.889961, t=−3.023868 (claimed 5 / −890.9 / −3.02). Selected because it had the highest (only positive) fit gross t, on just 12 fit trades. Unusable.

### 6. 15-minute reversal (U_SOL) — REJECT (FAIL); net≤0 prediction confirmed at PF

n=13,724, gross=+0.163858 (t=0.494900), net=−159.836142, t=−482.751020 (claimed 13,724 / −159.8 / −482.75). At 70 bps: −69.836142, t=−210.925190. At S_BA4: −3.836142, t=−11.586248. The pre-registered "net PnL ≤ 0 at the cost" is confirmed at PF for all six variants. At 4 bps only the short Arm T ETH/SOL holdouts are slightly positive (T_ETH n=76, +1.707 bps, t=0.486; T_SOL n=113, +0.417 bps, t=0.116); that is a sensitivity row, not a pass, and those Arm T windows were shortened (BTC through 2026-11-06 00:30 UTC, ETH through 11-14 12:00, SOL through 11-18 19:30), as disclosed and allowed by the plan. Random-entry draws for Arm U use **1,000** (engine cuts N_RAND from 10,000 to 1,000 when n > 5,000), not 10,000.

### 9. MSTR Monday purchase 8-K (event_24h) — REJECT (FAIL, insufficient sample)

n=68, gross=−13.159350 (t=−0.550025), net=−178.115761, t=−7.444748 (claimed 68 / −178.1 / −7.44). Still significantly negative at 70 bps (t=−3.475832). Event-time construction checks out (see above). Calendar vs event-count split is a plan conflict, not a reason to loosen.

### 10. ETH/BTC rotation (ETH_20_100) — REJECT (FAIL, insufficient sample)

161 holdout weeks, 28 switches, excess gross +7.682511 bps/wk (t=0.326208), excess net −19.213219 (t=−0.777121). Matches claimed 28 switches / 161 weeks / +7.7 / −19.2 / −0.78. S70 −3.813063, t=−0.159299. n_switches is far below 100.

### 11. Liquidation-style proxy (SOL_liq_proxy_24h) — REJECT (FAIL, insufficient sample, **and no stop**)

n=72, gross=−35.368755 (t=−0.775929), net=−195.368755, t=−4.286053 (claimed 72 / −195.4 / −4.29). S70 −105.368755, t=−2.311609. The plan states "No stop-loss"; the runner exits only after 24 hours. **A buy without a stop is not allowed, regardless of the numbers.** The `run.log` trailing pooled dict (fit n=637 / holdout n=316) is all-asset pooling, not the primary; the primary n=72 is the right headline.

### 12. Hash ribbons (ribbon_H90) — REJECT (FAIL, insufficient sample)

n=8, gross=−437.098236 (t=−0.505027), net=−602.054646, t=−0.695619 (claimed 8 / −602.1 / −0.70). The plan already expected single-digit n. Descriptive only.

### 13. SOL DEX volume (solana_dexvol_7d) — REJECT (FAIL, insufficient sample)

n=29, gross=−83.321390 (t=−0.419648), net=−243.321390, t=−1.225486 (claimed 29 / −243.3 / −1.23). SOL PF=160 is a lower bound; it fails even there and at 70 bps. Ethereum-volume placebo is also negative on the holdout (net −288.77, t=−1.51, n=29).

Items 8, 16, 17, 19 are unmeasured and need forward collection, as stated. They are not passes.

---

## Forward collectors (F1–F4)

`test_plan-FORWARD-WINDOWS.md` (hash above) is record-only, public data, no paper trading, no orders.

**F1 depth logger** (`forward/depth_logger.py`): read-only public REST only — Kraken `GET /0/public/Depth` and Coinbase Exchange `GET /products/<p>/book?level=2`. No API keys, no Authorization header, no private/signed endpoints, no accounts, no funds, no orders. The process is running (pid 578868, started 23:24 America/Denver) and is appending to `forward/depth10_log.csv` (snapshots every 5 minutes; I saw rows through 2026-12-04 06:39:58 UTC / 23:39 America/Denver). That matches the "keyless public quotes only" condition.

**Already-running `_shared/spread_logger.py`** (pid 491434, started 22:10): also public Kraken Depth + Coinbase book only; no auth, no orders. F1 says this test does not start or modify it.

**F2 / F3 (daily item 1 DefiLlama pulls; Monday item 9 EDGAR collection):** pre-registered as public, fetch-time-stamped, record-only. I did **not** find implemented collector scripts or cron entries for those routines under `2026-12-03-b07-_batch/` or a box crontab. I cannot confirm they exist or that they avoid authenticated endpoints until the scripts are in the tree. If they are scheduled elsewhere, they must stay keyless public pulls (DefiLlama, SEC EDGAR with a User-Agent, Coinbase public candles) with no accounts, funds, or orders — the same bar as the depth logger. The existing `fetch_edgar.py` / `fetch_other.py` used for the backtest are public GET only (EDGAR User-Agent is a placeholder contact string).

**F4:** context logging only; no Deribit; no test registered. Fine.

I have no risk objection to continuing the public, keyless, no-order loggers. They do not create a trading authorization.

---

## Corrections for the Backtester

1. Item 11 has no stop. Standing rule: a stop with every buy. Do not present it as a candidate for paper even if a later sample improved; the design is not allowed as a buy rule. (It already FAILs on cost and n.)
2. Several other trading rules in this batch also have only time or signal exits and no stop. None of them passed; if any is ever re-proposed as a buy rule, it needs a pre-registered stop.
3. Item 3: use the pre-registered 10,000 random re-sims, or file an amendment that 200 was a compute cap and that the p-values are coarser. PBO CSCV S=8 vs COMMON S=16 should also be amended or rerun. Neither changes this FAIL.
4. Item 6 Arm U: random-entry draws were 1,000, not 10,000, because n > 5,000. Disclose it in the plan/results, or don't cut N_RAND. Does not change this FAIL.
5. Item 9: the item plan says 70/30 by event date; the engine applied calendar 70/30 of the eligible window (23 / 68 events). Amend the item plan to match COMMON, or split by event count as written. Do not loosen the verdict.
6. Freeze or archive the broad-sweep spec at the sha256 COMMON cites (`2958bbcc…`). The live file has changed.
7. Keep PREREG-LOG times as the record for plan-file clock labels (already disclosed).
8. Point to the F2/F3 collector scripts if they exist; if they do not, implement them as keyless public pulls only, storing each snapshot with its fetch time. Do not add authenticated endpoints.
9. Do not describe item 2's +56 bps / t=0.24 (n=17) as a near-miss or a promising lead. You did not, and it must stay that way.
10. SOL/alts 160 bps remains a lower bound until a Kraken book is measured; any future PASS on those assets is BLOCKED, as the amendment already says.

No paper, no live size, no loosening of prior vetoes.
