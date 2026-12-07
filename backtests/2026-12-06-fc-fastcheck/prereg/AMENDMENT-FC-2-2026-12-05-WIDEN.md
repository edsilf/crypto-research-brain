# AMENDMENT FC-2 to PREREG-FUNDING-CARRY.md — wider history and more coins (data, not design)
STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 01:00–01:10 MST (America/Denver) by the Crypto Backtester executor. Re-frozen 2026-12-05 01:27 MST for attribution wording only (card option vs typed words; Lead Brain framing paraphrased). No statistic was computed between freezes. Parent: prereg/PREREG-FUNDING-CARRY.md (sha fbc6676a33dad21f4a69272a067e25c84c4293a4016f1370363a6d664db319d5, logged 00:49 MST); uses the data admitted by AMENDMENT FC-1. Becomes immutable when chmod 444 and its sha256 is in a PREREG-LOG row "shorts-futures FC AMENDMENT FC-2". The only edit allowed before that lock is filling the MISSING cell in sec 0b (lock_fc_amend.sh refuses while it is MISSING and refuses any other difference from the frozen draft copy). BACKTEST ONLY.

## 0. Request (authority)
- The Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request, as relayed, is to widen FUNDING-CARRY with more history and more coins before anything runs, as a dated amendment, then re-lock. The entry rules FC-SIGN, FC-BE30, FC-BE15 and every other locked rule stay as they are: the change is to the data window and the coin universe, not to those entry rules (Lead Brain's framing). SHORT-ALLOWED and HEDGE stay untouched except where shared code changes (then their self-tests re-run).
- Binance data: AMENDMENT FC-1 (the Owner's 00:58 MST rule change).
- What the author has seen: coverage metadata (first/last timestamps, record counts, gaps, file listings) and perp quote volumes (for the liquidity rule). No funding level, sign share, mean, return or strategy statistic of any Binance series was computed or opened before this draft was frozen. The disclosure in PREREG-FUNDING-CARRY sec 0 (two real OKX Block A counts printed at 00:31–00:32 MST) still applies. Appendix A counts for the locked units (logged 00:51 MST) were seen.

## 0b. Idea source (the Owner's sources-first rule, references/SOURCES.md)
references/SOURCES.md checked 2026-12-05 01:27 MST: sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825, 304 lines. The parent entry (Brain Architect, line 279; FUNDING-CARRY item line 282) names the study but lists "Hyperliquid, Kraken Futures, Coinbase" as funding sources. Brain Architect added the §9 update at 2026-12-05 01:27 MST (lines 294–304) for Binance data and the widening. SOURCES.md is Brain Architect's file and was not edited by the Backtester. SOURCES.md drift, recorded 2026-12-05 13:39 MST: when Brain Architect added her §9 update (2026-12-05 01:27 MST) the file was 304 lines, sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825. Other teams have appended entries since; the file is now 332 lines, sha256 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa. The first 304 lines still hash to 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 (checked with head -n 304), so lines 294–304 are byte-for-byte unchanged and are the cited entry. The lock script and chain check that prefix hash at lock time and log the then-current full-file sha.
| item | SOURCES.md entry cited |
|---|---|
| FUNDING-CARRY widened: more history (Binance Vision funding from 2020-01; BitMEX not measured) and point-in-time top-25 coins | references/SOURCES.md lines 294–304, file sha256 9fb28085… |

## 1. History sources (facts in terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md)
- BitMEX (from about 2016): NOT MEASURED. The documented public API returned HTTP 403 to this box. The ToS forbids circumventing geo-blocks (10.5) and "data mining, robots or similar data-gathering or extraction methods" (18), and applies those limits to API data. The exchange ceased operations on 23 September 2026. No BitMEX file was fetched.
- Binance Vision USDT-M funding: from 2020-01-01 00:00 UTC (BTCUSDT, ETHUSDT). Earlier history is in the API host only, which refuses this location: NOT MEASURED.
- Deribit (BTC/ETH perpetual funding from 2019-04-30): not used (about 4 months extra for two coins, inverse contract, terms text not captured). NOT MEASURED.
- OKX archive before 2022: only an isolated 2021-09 month, then a gap of over 3 months, so it fails the coverage rule and is not used.
- Bitfinex: minute status snapshots only (from 2019-08-22), no settlement-level history; terms pages 404. NOT MEASURED.
- Net effect: free, terms-documented, continuous funding history reaches 2020-01, not 2016.

## 2. New units, window, blocks (the locked 12 OKX variants are unchanged)
- Units on Binance Vision data (FC-1): BTC-BN (BTCUSDT), ETH-BN (ETHUSDT), TOP25-BN (point-in-time top 25, sec 3). Variants = the locked rules x these units: FC-SIGN|BTC-BN, FC-SIGN|ETH-BN, FC-SIGN|TOP25-BN, FC-BE30|BTC-BN, FC-BE30|ETH-BN, FC-BE30|TOP25-BN, FC-BE15|BTC-BN, FC-BE15|ETH-BN, FC-BE15|TOP25-BN (9).
- Prices: Binance spot 1h opens (spot leg) and Binance USDT-M perp 1h opens (perp leg). Perps quoted per 1,000 or 1,000,000 units (1000PEPEUSDT, 1MBABYDOGEUSDT, ...) are divided by that multiplier so both legs are per one token. Funding: Binance realized settlement rates, counted for entry < T <= exit; a positive rate means longs pay shorts (as locked).
- Window: FW_START_BN = 2020-01-02 00:00 UTC (1577923200, first UTC midnight after the first Binance settlement). SPLIT = 2024-01-01 17:00 UTC (unchanged team split; disclosure as in the PREREG). END_EXCL_BN = 2026-12-01 00:00 UTC (1796083200): the last complete monthly Binance funding file is 2026-11; no December file existed at fetch time. That is 3.29 days earlier than the locked END_EXCL, disclosed. Block A = 1460.71 days; Block B = 1064.29 days; train share 57.8%.
- POWER_N_BN = ceil(100 x 1460.71 / 1064.29) = 138 (Block A count needed to expect 100 in Block B at equal rate). Locked units keep POWER_N = 67.

## 3. Liquidity rule (TOP25-BN), FIXED HERE
- Rebalance R = 00:00 UTC on the 1st of each month, 2020-02-01 .. 2026-11-01. Membership changes only at R.
- Eligible at R: a Binance USDT-margined perpetual (symbol ends in USDT, no "_" delivery suffix) whose base is not a stablecoin or fiat (USDC, BUSD, TUSD, USDP, DAI, FDUSD, USDE, PYUSD, EUR, GBP, AEUR, USD1, XUSD, RLUSD, BFUSD, FRAX, LUSD, USTC, UST, SUSD, USDS, EURI). All 30 daily perp klines with open time in [R - 30 d, R) must be present. A Binance spot USDT pair must exist (identical symbol first, else the prefix-stripped base with multiplier 1e3 or 1e6), and its 1h archive must have files for the months containing R - 30 d and R - 1 d.
- Rank: sum of perp quote volume (USDT) over [R - 30 d, R), using only days closed before R. Keep the top 25, ties broken by symbol. Fewer than 25 eligible: keep all.
- Open interest is not used (Binance's OI archive starts 2021-12). Today's coin list is not used. The delisted symbols kept in the archive enter when they ranked.
- A coin may OPEN a pair only on decision days in a month where it is a member. A held pair is not closed by leaving the universe; it exits only by the locked rule. Flat days without membership are outside the eligible set (mask -1) for controls.
- Record: data-binance/universe/TOP25-monthly.csv (R, month, rank, perp, spot, mult, vol30), MEMBERS.txt, UNIVERSE-SIZE.md. Label on every TOP25-BN verdict: "SURVIVORSHIP: membership point-in-time from the Binance Vision archive (delisted symbols kept); venue survivorship (Binance listings) remains."

## 4. Entry data guard (all BN units), FIXED HERE
A new entry also needs spot and perp 1h opens present at the fill bar and |perp open / spot open - 1| <= 5% there. This guards against symbol re-use or mismatched instruments (for example a ticker re-assigned after a chain migration). Exits are unchanged. With the guard and membership switched off, the entry rule is byte-for-byte the locked rule (self-test).

## 5. Book, costs, controls, baselines
- Per-coin trade engine: the locked code/fc_engine.py, unchanged (fills, margin exit, censoring, cost rows PF, PF_2X, KRF, BUS, GROSS).
- Costs: unchanged formulas. Kraken measured RT is looked up by base symbol in the locked spread csv. A coin absent from it is charged the fee only and flagged "lower bound" (locked rule); most TOP25 coins are absent. No Binance fee row.
- TOP25-BN daily book: equal weight over the day's active set (members of the month, plus any coin still holding a pair), rebalanced daily. Days with no active coin earn 0. BTC-BN and ETH-BN: single-coin books.
- Controls: the locked kinds random (primary), shift (offsets within 30 days excluded), block7; 1,000 draws each; masks per coin; ineligible days stay ineligible. Seeds SEED0 + 101 x index in the 21-variant FC family list (12 locked variants first, then the 9 above in sec 2 order).
- Baselines: buy-and-hold (equal weight over the unit's coins at the block's first rebalance, Binance spot opens, spot PF RT) and always-in carry (every eligible day held).
- Every BN verdict line also carries "FUNDING PROXY: Binance USDT-M funding, not a US venue's funding" and "DATA: Binance Vision, CC BY-NC-SA 4.0 (data only)".

## 6. Effective sample size (all 21 FC variants; reported, NOT added gates — the gates stay as locked)
- N_eff (cluster), count only: pool the variant's trades across its coins and sort by entry. A trade joins the running cluster when it starts within 7 days of the cluster's latest exit (overlap across coins, or back-to-back pairs on one coin, whose funding periods are adjacent); otherwise it starts a new cluster. N_eff = number of clusters. Appendix counts use rule runs (entry day .. exit day) in place of trades.
- Distinct entry weeks: the cluster count already used by the locked cluster-robust t.
- At run time only (these use funding levels or returns): design effect deff = 1 + (k_bar - 1) x rho_bar. Here rho_bar is the mean pairwise Pearson correlation of daily funding sums across the unit's coins in the block (pairs with >= 60 common days), and k_bar is the mean number of active coins (TOP25-BN) or 1 (single coin). N_eff(deff) = n / deff. Also a Newey-West (Bartlett) t of the daily book return with lag = ceil(mean holding days).
- Power flags on BOTH n and N_eff (cluster) against POWER_N (67 locked units, 138 BN units): < POWER_N UNDERPOWERED-BY-COUNT; < 1.5 x POWER_N AT-RISK; else OK-BY-COUNT. A variant that passes the locked gates with N_eff (cluster) < 100 in a block carries "N_eff < 100: dependent sample" on its verdict line.

## 7. Multiple testing
- FUNDING-CARRY Holm m = 21 (12 locked + 9 new), raised from 12. Primary-control p as locked.
- DSR cumulative count: 314 + 9 = 323, raise-only, re-checked against PREREG-LOG at lock (no new trial set after 00:51 MST at writing). It is a set-wide constant, so SHORT-ALLOWED and HEDGE also use 323 from the CODE LOCK v2 (stricter only; their rules are otherwise unchanged).

## 8. Guard and re-lock
- New CODE LOCK v2 over all code files (shared code changed: sf_params.py, fc_pipeline.py assert, run_sf.py, selftest_sf.py; new fc_wide.py, universe_bn.py, fetch_binance.py, coverage_bn.py, count_fcw.py). The full synthetic self-test, including SHORT-ALLOWED and HEDGE, re-runs first.
- Every study's CLEARED rows must come after the CODE LOCK row quoting the current CODE-HASHES sha, which is the v2 row. Rows before it do not count.
- FUNDING-CARRY additionally: PREREG-LOG must hold the "shorts-futures FC AMENDMENT FC-1" and "FC-2" rows quoting these files' full shas. Each FC CLEARED row must quote the PREREG sha prefix and both amendment sha prefixes (8 hex). data-binance/MANIFEST-binance.sha256 must verify.
- Lock script prereg/lock_fc_amend.sh: refuses while either sec 0b has MISSING; refuses if an amendment differs from its frozen draft (prereg/drafts/) outside sec 0b; then chmod 444, two AMENDMENT rows, self-test, CODE LOCK v2, Appendix FC-W counts (train only), driver refusal check.

## 9. Counts before the lock (disclosure)
At the brief's instruction (counts on train only before the lock), Block A counts and N_eff of all 21 FC variants were computed AFTER this draft was frozen (prereg/drafts/, sha in prereg/AMENDMENT-DRAFT-SHAS.txt). Counts only: no return, P&L, funding level or control. No rule or threshold was set from them. The lock script recomputes them and logs the APPENDIX FC-W row.

## 10. Self-test additions (code/selftest_sf.py, synthetic only)
Binance zip readers (header and no-header files, microsecond timestamps, funding-time jitter); membership-aware rule mask equals the locked rule_mask with permission all-true; membership blocks entries but never forces exits; mismatch guard; universe builder on a synthetic archive (point-in-time ranking, stablecoin exclusion, multiplier mapping, 30-day completeness); TOP25 active-set book; N_eff cluster on planted overlaps; FC-W driver smoke; guard requires the amendment rows, their prefixes and clearance after the newest CODE LOCK.
