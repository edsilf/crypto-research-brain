# Block A bad-tick audit: consolidated review of Stage 1 screens

> **DUMMY / UNVETTED EXAMPLE DATA:** The backtest numbers, rankings, and research summaries in this file are included strictly as example output from early template testing. They were **never tested, audited, or vetted in any real meaningful way beyond face value**. Do not treat them as validated strategies or financial advice.


**REPORT ONLY - NOT Stage 2, NOT a lock, NOT a key.**

Batch 111 and anything derived from it: **BLOCK B EXPOSED (DESIGN PROCESS) | DESCRIPTIVE SCREEN ONLY | NOT ELIGIBLE FOR INDEPENDENT BLOCK B VALIDATION.**

- Written: 2026-12-27 19:15 UTC, Crypto Backtester, for Lead Brain (ask-ax3jrq).
- Scope: saved sealed results, saved entry logs, engine code, and named Block A price files filtered to ts < 2024-01-01 00:00 UTC. No strategy was rerun and no corrected performance was computed. Source files and sealed results were not changed. Block B was not read. STAGE2-OPTC-7CAND and the Stage 2 queue were not touched. The raw BTC daily file (PI-001) was not opened; BTC daily bars were rebuilt from the named BTC hourly file.
- Trials: this audit adds +0 trials.

## 1. The price bars

| Coin | Day (UTC) | Open | High | Low | Close | Suspect field | Suspect hourly bar (UTC) | Hourly o / h / l / c |
|---|---|---|---|---|---|---|---|---|
| BTC | 2017-04-15 | 1173.13 | 1190.99 | 0.06 | 1178.85 | low | 2017-04-15 23:00 | 0.06 / 1186.6 / 0.06 / 1178.85 |
| ETH | 2017-06-21 | 350.94 | 352.00 | 0.10 | 325.41 | low | 2017-06-21 19:00 | 315.97 / 318.95 / 0.10 / 298.00 |
| BCH | 2017-12-20 | 3100.00 | 9500.00 | 3100.00 | 3746.84 | high | 2017-12-20 01:00 | 3100 / 9500 / 3100 / 9500 |
| BONK | 2023-12-14 | 0.0000199 | 0.000055 | 0.00001545 | 0.00002361 | high | 2023-12-14 17:00 | 0.0000199 / 0.000055 / 0.00001545 / 0.000016 |

The BTC daily bar is rebuilt from raw/history10y/1h/BTC.parquet and matches the values Lead Brain reported for the stored daily bar. The Coinbase public API, re-fetched on 2026-12-27, still returns the same values (BTC low 0.06, ETH low 0.10, BCH high 9500, BONK high 0.000055), so re-downloading from Coinbase does not repair them.

### Reference checks

| Coin, day | Stored Coinbase | Same-venue other hours of that day | Kraken | Bitstamp | Binance Vision (data only) |
|---|---|---|---|---|---|
| BTC 2017-04-15 low | 0.06 | lowest hourly low of the other hours: 1169.91 | daily low 1170.057; 23:00 hourly low 1170.057 | daily low 1165.00 | not used |
| ETH 2017-06-21 low | 0.10 | lowest hourly low of the other hours: 290.00 | daily low 288.00; 19:00 hourly low 288.00 | no rows returned | not used |
| BCH 2017-12-20 high | 9500 | highest hourly high of the other hours: 4490 | daily high 4000.1 | daily high 4385.00 | not used |
| BONK 2023-12-14 high | 0.000055 | highest hourly high of the other hours: 0.0000271 | not available (API covers only 2025-01-06 onward; no archive file) | no rows returned | 1000BONKUSDT USD-M futures, day high 0.000028888; 17:00 hourly high 0.000019692 |

Conclusions:

- **BTC 2017-04-15 low 0.06: error.** The bad hourly bar has open 0.06 as well as low 0.06. Kraken, Bitstamp and the other Coinbase hours of that day all put the low near 1165 to 1171.
- **ETH 2017-06-21 low 0.10: error.** Kraken and the other Coinbase hours put the low near 288 to 290. ETH did fall that day (Coinbase close 325.41), but not to 0.10.
- **BCH 2017-12-20 high 9500: not supported by any reference; treat as a suspect print, not proven.** It is the first Coinbase BCH day. The 01:00 hourly bar opened at 3100 and closed at 9500; the hours 02:00 to 18:00 are zero-volume placeholder bars at 3100; trading resumes at 19:00 near 4329. Kraken high 4000.1 and Bitstamp high 4385.00 on the same day, and the other Coinbase hours (maximum 4490), do not show 9500. A venue-specific listing print cannot be fully excluded, so this is classed as suspect rather than confirmed error.
- **BONK 2023-12-14 high 0.000055: not supported by the one independent reference; treat as suspect, not proven.** It is the first Coinbase BONK day; the high is in the first trading hour (17:00), which closed at 0.000016. Binance Vision 1000BONKUSDT futures (a different instrument, perpetual futures, prices divided by 1000) show a day high of 0.000028888 and a 17:00 high of 0.000019692. The next Coinbase day high is 0.00003489. Listing-hour volatility on a single venue cannot be excluded.


## 2. How the bad lows can affect a screen

- **Direct stop exits.** Engines that test the daily low against a stop (for example Batch 107 `simulate_b87_long`: `if float(l_t) <= eff_stop`; combo-v1: `Ll[i, k] <= p["stop"]`; Batches 109 to 112: `L[i, k] <= stop`) exit any open BTC or ETH long whose stop is above 0.06 or 0.10 on those bars, which is every positive stop.
- **Limit entries.** Maker limit buys fill when the low reaches the limit, so a near-zero low can fill resting buy limits on that bar, and a same-bar stop can then close them.
- **Indicators.** True range uses high minus low. On BTC 2017-04-15 the true range is 1190.93 against 26.78 the day before; Wilder ATR(14) rises from 53.37416316777849 to 134.62815151293717. On ETH 2017-06-21 the true range is 351.9 against 40.79; ATR(14) rises from 39.46088923832724 to 61.777968578446725. Because Wilder ATR decays slowly, later ATR-based stops, trailing exits, inverse-ATR weights and ATR-scaled signals stay distorted for weeks. Structural stops based on rolling lows (Batch 107 uses 10-day swing lows for PT-042) also take in the bad low while it is inside their window. See atr-distortion.csv.
- **Highs.** A false high raises true range and ATR, can trigger profit targets or breakout signals that use highs, and can affect short-side stops. BCH and BONK are both first-listing days, so ATR(14) is not yet available on those days; the high still enters later ATR values and any rolling-high window that includes the listing day.

## 3. PT-042 (Batch 107) and CX1-GA40 (combo-v1)

**PT-042** (Batch 107, family CX5, Long, 23 coins, 457 trades, saved stop-loss hit share 0.2319, Kraken Pro $3,886.12, worst drop -5.98%). Its sleeves run in `simulate_b87_long`, which checks the daily low against the effective stop, fills W4-05 maker limits when the low reaches the limit, and uses ATR(14) for stop clamps (1.35 to 3.00 x ATR) and inverse-ATR weights. Batch 107 saved no trade or entry log with dates. **Direct stop exits on the bad bars: unknown. Indicator effects: unknown at strategy level.** The code is exposed to both. PT-092 (CX10) is the long/short twin that ties exactly with PT-042 in the saved results; its exposure is also unknown.

**CX1-GA40** (combo-v1, BTC/ETH/SOL rotation, 238 trades, hard stop 2 x ATR(14) below the fill, Kraken Pro $14,249.27, worst drop -56.54%). Saved results record 19 stop-outs in total, without dates, and 124 DS-2 events with dates. None of the DS-2 event dates is 2017-04-15 or 2017-06-21. DS-2 is a daily-close rule, so this does not show whether a stop fired. **Direct stop exits on the bad bars: unknown. Indicator effects through ATR: unknown.** Other combo-v1 cells have DS-2 events dated on anomaly days (CX4-T2M20-IV, CX4-T2M60-IV and CX4-ALL-IV on 2017-04-15, 2017-06-21 and 2017-12-20; CX4-T2M20-EW on 2017-06-21 and 2017-12-20; CX3-DC-ETH and CX3-CH-ETH on 2017-12-20). A DS-2 event is a close-to-close book loss, not a stop, and the saved data do not show whether the bad low or high caused it.

## 4. Counts per batch from saved logs

Only Batches 110, 111 and 112 saved entry logs, and none saved exit reasons per trade except the Batch 112 results column `bad_tick_stop_exits`.

| Batch | Saved evidence | Strategies with evidence on BTC 2017-04-15 or ETH 2017-06-21 | Confirmed direct stop exits | Same-day exits of other or unknown type | Indicator effects |
|---|---|---|---|---|---|
| 107 (PT-042) | none dated | unknown | unknown | unknown | unknown |
| combo-v1 (CX1-GA40) | undated stop_outs 19; dated DS-2 events, none on the two days | unknown | unknown | unknown | unknown |
| 108 | none dated | unknown | unknown | unknown | unknown |
| 109 | none dated | unknown | unknown | unknown | unknown |
| 110 | entry log `prev_exit` (last exit of that coin, any reason) | 31/100 (BTC 21, ETH 17; 38 entry records) | unknown; exit type not saved | 31/100 had some exit on that coin-day followed by a later entry in the same coin | unknown |
| 111 | entry log `prev_stop` (engine sets it only on stop or stop-gap exits) | 99/100 (BTC 84, ETH 98; 353 entry records) | 99/100 strategies have a confirmed stop exit on one of those coin-days, followed by a later entry in the same coin | not separable beyond that | unknown |
| 112 | results column `bad_tick_stop_exits` (trades with reason stop and exit on the bad bar) | 98/100 | 98/100 rows, 167 stop exits in total | unknown | unknown |

Details:

- **Batch 110.** Lead Brain's count of 31/100 is confirmed. In the engine, `prev_exit` is set by stop and trail exits, by next-open exits and by guard closes, so these are same-day exits of unknown type, not confirmed stops. 14 entries were filled on an anomaly coin-day (limit entries), in PW-041, PW-042, PW-044, PW-045, PW-046, PW-047, PW-048, PW-049, PW-050 and PW-095; a near-zero low reaches any buy limit, so these fills may themselves be caused by the bad low. The 31 are a lower bound on affected strategies: an exit on the bad day that was never followed by a later entry in the same coin leaves no trace in this log.
- **Batch 111.** BLOCK B EXPOSED (DESIGN PROCESS) | DESCRIPTIVE SCREEN ONLY | NOT ELIGIBLE FOR INDEPENDENT BLOCK B VALIDATION. Lead Brain's count of 99/100 is confirmed. PX-018 records prev_stop ETH 2017-06-21; PX-084 and PX-081 each record prev_stop BTC 2017-04-15 and ETH 2017-06-21. The one strategy without such a record is PX-074 (DB8, 53 trades, 20 stop exits in total); whether it was stopped on a bad bar and never re-entered that coin is unknown. Because `prev_stop` keeps only the latest stop, a stop on the bad day followed by another stop before the next entry would also be hidden; the count is a lower bound.
- **Batch 112.** 98/100 rows have at least one hard-stop exit on a bad bar, 167 exits in total (distribution: 0 exits on 2 rows, 1 on 41, 2 on 48, 3 on 6, 4 on 3). The two rows with none are PY-043 and PY-045. The entry-log `prev_stop` check gives the same 98 rows; in Batch 112 `prev_stop` is also set by next-open trail exits, so the saved `bad_tick_stop_exits` column is the confirmed stop count. Batch 112 remains provisional.

Per-strategy evidence: entry-log-evidence-by-strategy.csv.

## 5. Earlier Stage 1 screens

stage1-screen-inventory.csv lists 112 Stage 1 screen folders (the 100-variation screen, the 100-new screen, and Batches 3 to 112) plus combo-v1. Every one reads raw/history10y/1d. Nine of the early screens (100-variation, 100-new, Batches 3 to 9) also reference raw/history10y/1h, and several of their rows use 4h, 12h or 1h bars built from hourly data; the bad hourly bars (BTC 2017-04-15 23:00, ETH 2017-06-21 19:00) are in that hourly data. Only Batches 110, 111 and 112 saved entry logs. For every other Stage 1 screen, and for combo-v1, **direct stop exits on the bad bars are unknown and indicator effects are unknown**, because no dated trade log was saved and rerunning was out of scope. Most of these screens report stop-loss hits (for example all 100 Batch 107 and all 100 Batch 108 rows have sl_hit_pct > 0), which shows stops are used but not when they fired.

## 6. Proposed fixed correction method (proposal only; nothing applied)

One method, fixed in advance:

1. **Detect** on the stored daily bars, per coin: flag a bar when low < 0.5 x min(open, close), or high > 2 x max(open, close). Also flag the hourly bar inside that day that carries the extreme. This flags BTC 2017-04-15, ETH 2017-06-21, BCH 2017-12-20 and BONK 2023-12-14.
2. **Verify** each flagged bar against independent free public data, in this order: the Kraken official OHLCVT archive already stored in raw/history/kraken; Bitstamp public OHLC; Binance Vision only when neither has the coin and date, as data only, after the terms check and a SOURCES.md entry. A flag is confirmed as an error only when at least one independent venue disagrees with the stored extreme by more than 50% and agrees with the same-venue neighbouring hours.
3. **Repair in a derived copy only.** Never edit raw/history10y. Build a derived Block A view. For a confirmed bad field, replace it with the extreme of the same-venue hourly bars of that UTC day excluding the flagged hourly bar (BTC low 1169.91, ETH low 290.00), provided that value is within 2% of the independent venue's daily extreme (Kraken BTC 1170.057, ETH 288.00). If no same-venue hourly data exist, use the independent venue's value scaled by the ratio of the two venues' closes on that day. If neither is available, mark the field not measured and leave it.
4. **Suspect bars** (BCH 2017-12-20 high, BONK 2023-12-14 high) are not repaired by default. Report results both with the stored value and with the bar excluded from high-based signals, until an overseer rules.
5. **Record** every changed field with coin, day, old value, new value and reference source in a correction table with hashes. Any corrected rerun is a separate, preregistered task and is not part of this audit.

## 7. Filing

- Folder: backtests/2026-12-27-block-a-bad-ticks-audit/ with code (audit_bad_ticks.py, tests/selftest_audit.py), anomaly-bars.csv, atr-distortion.csv, entry-log-evidence-by-strategy.csv, stage1-screen-inventory.csv, audit-summary.json, DATA-SOURCE.md, SOURCES.md and reference-data/.
- PREREG-LOG row: `backtests/PREREG-LOG.md` row 1137 (2026-12-27 12:16 MST), checked in the live log after the append; hashed file audit-summary.json sha256 4ebfb9f646f59998a731dd53116b98b62713a228ce8f60ded3706f97707cec5c; +0 trials.
- Self-test: tests/selftest_audit.py, 18 passed, 0 failed. ops/date_format_ast_check.py exited 0 and listed 0 findings for this folder.
- Later record: decisions.md entry 2026-12-27 12:15:03 MST (Lead Brain) records an approval to retest affected Stage 1 batches on a corrected copy and cites the draft of this audit for the corrected lows. This audit did not run any retest; any corrected rerun is separate work.
- Five-venue table: this audit reports no strategy performance, so no ranking table is produced. All performance figures quoted above are copied from sealed saved results.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
