# Amendment 2 to whale-forward-paper-prereg-20261204.md

Written: 2026-12-04 22:33 MST (box clock America/Denver). Author: Crypto Researcher, follow-up to Lead Brain's 21:53 MST ruling (Amendment 1). The frozen prereg and Amendment 1 are not edited.
Frozen prereg: `backtests/preregs/whale-forward-paper-prereg-20261204.md` sha256 `0d8265f4a09b8a48c02701f26fb43c583c8e3e27d02a418b4c46aec8da67af14`.
Amendment 1: `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` sha256 `3b0121b7c7d29de468188d2492e92dad76ccd2d1418296eb0f067a9ebfd46674`.
No real snapshot has been written to `forward/whales/`. No outcomes exist. No trades.

## 1. Signal (2) selection result: BLOCKED

The frozen wallet list was built per the prereg definition, with Amendment 1's cutoff tightening (fills and candles only up to 2026-12-05 00:00:00 UTC). Selection finished 2026-12-05 05:33:04 UTC (2026-12-04 22:33 MST).

- Pool: 60 wallets (1,265 eligible on the live leaderboard by the account-value / PnL / volume screens; top 60 by all-time PnL). All 60 scored without a fetch error.
- Qualifying wallets: 0. No wallet had 30 or more BTC/ETH buy events in the 180-day window (the highest was 23). The n >= 30 rule was the binding screen; the long-record and binomial screens were not reached as a complete pass for anyone.
- Closest (descriptive only, not frozen as a list): 0xfce053a5e461683454bf37ad66d20344c0e3f4c0, 23 events, 8 near-low, p = 0.055, long record true (fails n >= 30 and p < 0.05/60). Eleven of 60 wallets had at least one BTC/ETH buy event; 32 of 60 had a retrievable fill at least 90 days before the cutoff.
- Status: **BLOCKED** (fewer than 5 wallets qualified; the prereg already stated this rule). Signal (2) is not enabled. `whale_config_frozen.json` (chmod 444) is not edited.

Frozen files (chmod 444):

| file | sha256 |
|---|---|
| `scripts/whales/frozen/signal2_wallets_20261204.json` | `44be2012133f50f8134c161fb08ad84df92db84542c03f041f16f4938697a393` |
| `scripts/whales/frozen/signal2_selection_table_20261204.csv` | `58fe3b4c7833145ef6cb4a09aa6ebb7621c60ebc0b091d8e16596adf43f1afd4` |

Leaderboard used for pool ranking: fetched 2026-12-05 04:55:19 UTC, sha256 `66793c2bab212ddfc70dc14aa88f3ee2b27f9abf9f728c4baeb77b0a6279754a`. As disclosed in Amendment 1, no free historical leaderboard exists at 00:00 UTC, so pool membership includes post-00:00 UTC account value, all-time PnL and volume. Fills and candles do not. Base rates (hourly close at or below 1.01 × the prior-72-hour low, 4,320 hours): BTC 0.1898, ETH 0.0919.

## 2. Code state

`scripts/whales/whale_snapshot.py` still has `PAUSED = {'s2', 's3'}`. Signal (2) is not enabled (BLOCKED). Signal (3) stays PAUSED pending Overseer 3's review window, un-pausable only by a later amendment and only if Overseer 3 does not object (Amendment 1). The pause-reason strings were updated so a snapshot logs "BLOCKED — fewer than 5 wallets qualified" for (2) and "pending Overseer 3 review window" for (3). New script sha256: `f90c32c77f55c5f12b314cf226e894371da2e5cf30272615cf09f508b68b0344` (was `f2d0cca2b2c7b4452de7e914513004e643e49f64e88360d6620822607bd36a4b` in the frozen prereg). No definition or threshold changed. Signals (1) and (4) remain active.

## 3. First real log (unchanged from Amendment 1)

Lead Brain approved the first real log for the 8 AM MST check-in on 2026-12-05 with signals (1) and (4) only. This amendment does not write that log.

## 4. What this amendment does not change

Horizons, metric, baseline, Holm family (m=24), paper period, minimum n, cost hurdle, "INSUFFICIENT (unproven)" label, numeric thresholds, and the Hyperliquid ruling in Amendment 1 are unchanged. An unrun or blocked test still counts as p = 1 in the Holm family.
