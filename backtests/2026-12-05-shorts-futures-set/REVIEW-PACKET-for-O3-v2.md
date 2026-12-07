# Overseer 3 review packet v2 — shorts-futures set, FC amendments FC-1 and FC-2 (BACKTEST ONLY, not run)

Prepared 2026-12-05 13:50 MST (America/Denver) by the Crypto Backtester, after CODE LOCK v2 and Appendix FC-W counts. No strategy outcome (return, P&L, Sharpe, t-stat, or funding-level statistic) has been computed on real prices. The driver refuses until two distinct CLEARED rows (Overseer 3, then Lead Brain) are logged after the CODE LOCK v2 row, one pair per study. FUNDING-CARRY rows must also quote the FC-1 and FC-2 sha prefixes. This packet is for review only; it is not itself a clearance.

Folder: `<brain-root>/backtests/2026-12-05-shorts-futures-set/`

v1 packet: REVIEW-PACKET-for-O3.md (prepared 00:52 MST, after the v1 CODE LOCK). This v2 packet supersedes it for clearance: CLEARED rows count only after the CODE LOCK v2 row.

## Authority (wording as in the locked amendments)
- The Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then."
- The Owner selected the card option "Yes, use it as data only" (00:58 MST).
- The Owner's standing rule, 2026-12-05 12:54 MST (RULES.md lines 169–170): every finished test gets a Rising / Sideways / Falling split before and after fees, a chart and per-trade output; descriptive only. Covered by FC-3.
- The Owner, Lead Brain's chat, 2026-12-05 00:58:22 MST (t312u): "Yeah, go ahead and use Binance for data whenever you need to."
- The change is to the data window and the coin universe, not to the entry rules (Lead Brain's framing). Cited as "the 00:58 MST rule change".

## What to review
- prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md, prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md and prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md (chmod 444); frozen drafts and sha history in prereg/drafts/ and prereg/AMENDMENT-DRAFT-SHAS.txt
- the three locked PREREGs (unchanged)
- prereg/CODE-HASHES.sha256 (v2; chmod 444) and the locked files it lists
- selftest/selftest-results.json (synthetic only)
- APPENDIX-FC-W-counts.json — Block A counts and N_eff only (no return, P&L or funding level); pre-lock disclosure in APPENDIX-FC-W-counts-prelock.json
- data/COVERAGE.md, data/MANIFEST.sha256, data-binance/COVERAGE-BN.md, data-binance/MANIFEST-binance.sha256, data-binance/universe/UNIVERSE-SIZE.md
- terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md and terms/amend-fc/SNAPSHOTS.tsv
- backtests/PREREG-LOG.md: v1 rows at 00:49–00:51 MST, then the FC AMENDMENT FC-1 / FC-2 rows, the CODE LOCK v2 row, and the APPENDIX FC-W row

## Hashes
| file | sha256 |
|---|---|
| prereg/PREREG-SHORT-ALLOWED.md | 45fd6b1c928bc4fc8bd6e351bdb31a930b65e38855b5ecadab39a5ac6ab9fed6 |
| prereg/PREREG-FUNDING-CARRY.md | fbc6676a33dad21f4a69272a067e25c84c4293a4016f1370363a6d664db319d5 |
| prereg/PREREG-HEDGE.md | aea3a93cbea67883abca24b5a5f8206e984edfe86d63d8e7bd7d8d46fd5d251f |
| prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md | dd402a973db8b738f97ea198d6d05d1f9ce944e1359ee7460e8b98cc5c4a2859 |
| prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md | a0360da28df1f091915c3226f5944ed7219c91dab9429722c67af2a8390de286 |
| prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md | cd9ed33adb0caec79416843f97c4bde31ec84b7ab85bf791575b63cf50a60b64 |
| prereg/CODE-HASHES.sha256 (v2) | d0a2d13530a3f7e8add79b74de8aa5101e744087f8ae7d61a8b5ce58ad2b1001 |
| selftest/selftest-results.json | eb077673badd6554c59ae2d19ac26a743c7323a7ec4a8205267d09e87dbacaed |
| APPENDIX-FC-W-counts.json | 64111adfac3157f14d2f8930c553daa5ed3ce2707c1a1a3064c4d18ae15c383c |
| APPENDIX-FC-W-counts-prelock.json | 22913510271e782bb33dfcf8e1851835c3b3c9cc20b780de1ae0937afcb7d0c1 |
| data/MANIFEST.sha256 | b6c3b733becfcbae8e87a230756c9c7a6d16b79c502ea8b30c0ad27e064a68d5 |
| data-binance/MANIFEST-binance.sha256 | fac89034055b3aa3eea7a241cec6873bc66c3a38e59817a67e2a899fd2600d6b |
| data-binance/COVERAGE-BN.md | c4498b2e814d56166f9ec7cbc11ad645db79a3933271ed99f913e249c6dd1003 |
| data-binance/universe/UNIVERSE-SIZE.md | 3ff266778dab1c76c5af8a7497aacbb9a648c3e74e281531f704eab01f8cf50f |
| terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md | 903719324b7a343e754c66afef1b7e9ceda52ab90115d4204f10228e3349ed87 |
| references/SOURCES.md, first 304 lines (Brain Architect §9 update 01:27 MST, lines 294–304; the cited entry) | 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 |
| references/SOURCES.md, full file at lock (332 lines; add-only, other teams appended after 01:27 MST) | 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa |

CODE LOCK v2: 49 files, self-test 52 / 52 PASS, logged 2026-12-05 13:50 MST.

## Clearance
Every study's CLEARED rows must come after the CODE LOCK v2 row quoting the full CODE-HASHES sha d0a2d13530a3f7e8add79b74de8aa5101e744087f8ae7d61a8b5ce58ad2b1001. Rows before it, including any written after the v1 CODE LOCK, do not count.

A clearance row must quote the first 8 hex of that study's PREREG sha and a review sha prefix of 8+ hex from the review you file. Lead Brain's key for the same study must carry the same review prefix and must not name Overseer 3.

| study | clearance event | PREREG prefix | also required on each CLEARED row |
|---|---|---|---|
| SHORT-ALLOWED | short-allowed clearance | 45fd6b1c | (none beyond PREREG + review prefixes) |
| FUNDING-CARRY | funding-carry clearance | fbc6676a | FC-1 prefix dd402a97, FC-2 prefix a0360da2 and FC-3 prefix cd9ed33a |
| HEDGE | hedge clearance | aea3a93c | (none beyond PREREG + review prefixes) |

Lead Brain's FUNDING-CARRY clearance row is also taken as acceptance of the Binance Vision terms facts in terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md. If she does not accept the Binance Vision source, the FC-2 rows are reported as "not measured" by a further amendment, and the locked OKX units are unaffected.

## Sources
Each FC-1 / FC-2 §0b cites references/SOURCES.md lines 294–304, file sha256 9fb28085… (304 lines when Brain Architect wrote the §9 update at 2026-12-05 01:27 MST). The file has grown since (332 lines at lock, sha 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa); its first 304 lines still hash to 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825, so the cited lines are unchanged (the drift is recorded in each §0b). FC-3 cites the Owner's standing rule in RULES.md lines 169–170 instead (a process rule, not an idea). The parent study entry remains at lines 279–283.

## Family, Holm m, DSR, costs
DSR n_trials = 371 (FC-3 sec 3: max(323, largest cumulative figure on PREREG-LOG at lock), read by code/dsr_log_scan.py at lock, raise-only; floor 323 = 314 + 9 BN variants; logs/dsr-scan-v2.txt). The log note says the true cumulative count of the other studies is 359 and that one row's 371 double-counts; the log max is used as instructed. Set-wide, so SHORT-ALLOWED and HEDGE also use it from CODE LOCK v2 (stricter only; their rules are otherwise unchanged). Holm m: SHORT-ALLOWED 20, FUNDING-CARRY 21 (12 locked OKX units + 9 BN), HEDGE 8.

New FUNDING-CARRY units (rules unchanged: FC-SIGN, FC-BE30, FC-BE15): BTC-BN, ETH-BN, TOP25-BN. Window for BN units: 2020-01-02 00:00 UTC .. 2024-01-01 17:00 UTC (Block A, 1460.71 days) .. 2026-12-01 00:00 UTC (Block B, 1064.29 days); train share 57.8%. POWER_N = 67 (locked OKX units), POWER_N_BN = 138.

OKX remains data-only; no cost row uses OKX or Binance trading fees. Gating costs stay Kraken (COST-RULE 2326). A TOP25 coin absent from the locked spread file is charged the fee only and flagged "lower bound".

## Self-test and guard (synthetic only, re-run at lock)
52/52 PASS at the v2 lock. Tests include the locked suite plus W1–W8, K2 and J3 (amendment rows, CLEARED prefixes, keys only after the newest CODE LOCK). The v1 selftest-results.json (sha 6b3f4c05…) was overwritten by a pre-lock re-run; the v1 run log is logs/selftest-lock.log.

After this CODE LOCK v2 row, the real driver still refuses for SA, FC and HG (logs/driver-refuse-v2.log). Refuse-check text present for all three studies: True.

## Block A counts (train window, counts and N_eff only)
A count never changes a rule. Flags on both n and N_eff (cluster): < POWER_N UNDERPOWERED-BY-COUNT; < 1.5 × POWER_N AT-RISK; else OK-BY-COUNT. N_eff is reported, not a gate. Appendix meta: holm_m=21, dsr_n_trials=371, written 2026-12-05 13:50 MST.

### FUNDING-CARRY locked OKX units (POWER_N = 67)
| variant | n | N_eff (cluster) | entry weeks | flag n | flag N_eff |
|---|---:|---:|---:|---|---|
| FC-SIGN|BTC | 21 | 8 | 21 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-SIGN|ETH | 20 | 13 | 19 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-SIGN|SOL | 23 | 14 | 22 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-SIGN|MAJORS3 | 64 | 5 | 48 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|BTC | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|ETH | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|SOL | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|MAJORS3 | 3 | 1 | 3 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|BTC | 0 | 0 | 0 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|ETH | 0 | 0 | 0 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|SOL | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|MAJORS3 | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |

OKX flag n: 12 UNDERPOWERED-BY-COUNT. OKX flag N_eff: 12 UNDERPOWERED-BY-COUNT.

### FUNDING-CARRY BN units (POWER_N_BN = 138)
| variant | n | N_eff (cluster) | entry weeks | flag n | flag N_eff |
|---|---:|---:|---:|---|---|
| FC-SIGN|BTC-BN | 22 | 8 | 20 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-SIGN|ETH-BN | 17 | 7 | 16 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-SIGN|TOP25-BN | 680 | 1 | 160 | OK-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|BTC-BN | 5 | 5 | 5 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|ETH-BN | 4 | 4 | 4 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE30|TOP25-BN | 163 | 2 | 49 | AT-RISK | UNDERPOWERED-BY-COUNT |
| FC-BE15|BTC-BN | 3 | 3 | 3 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|ETH-BN | 2 | 2 | 2 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |
| FC-BE15|TOP25-BN | 115 | 3 | 31 | UNDERPOWERED-BY-COUNT | UNDERPOWERED-BY-COUNT |

BN units: coins not measured (incomplete download) are listed in each variant of APPENDIX-FC-W-counts.json (coins_not_measured_incomplete_download).

BN flag n: 1 AT-RISK, 1 OK-BY-COUNT, 7 UNDERPOWERED-BY-COUNT. BN flag N_eff: 9 UNDERPOWERED-BY-COUNT.

SHORT-ALLOWED and HEDGE Block A counts are unchanged from Appendix A (REVIEW-PACKET-for-O3.md); those studies were not re-counted here.

## Coverage and universe (metadata only; no funding-level statistic)
Binance Vision window 2020-01-02 00:00 UTC .. 2024-01-01 17:00 UTC (A) .. 2026-12-01 00:00 UTC (B). Member coins in the coverage table: 236. Earliest funding 2020-01-01 00:00 UTC; latest 2026-11-30 23:00 UTC. Block A funding coverage: 3 yes, 150 partial, 83 no.

NOT MEASURED (download cap): the members fetch hit its 2-hour cap at 2026-12-05 13:06:32 MST (Lead Brain: lock with what is measured). 13 of 236 member coins have listed monthly files missing and are NOT MEASURED, never filled: XMRUSDT, XPLUSDT, XRPUSDT, XTZUSDT, YFIIUSDT, YFIUSDT, ZBTUSDT, ZECUSDT, ZENUSDT, ZILUSDT, ZROUSDT, ZRXUSDT, 币安人生USDT. A missing file is "not measured"; the locked coverage rule (a gap over 24 h removes the coin's entry eligibility) applies to what exists. XRPUSDT is among them if listed above.

Universe size over time: 82 monthly rebalances; eligible perps min 3, max 392; members min 3, max 25. Distinct members over all months: 236. SURVIVORSHIP: membership point-in-time from the Binance Vision archive, which keeps delisted USDT-M symbols; venue survivorship (Binance listing decisions) remains.

Liquidity rule (fixed in FC-2): monthly top 25 Binance USDT perps by trailing 30-day quote volume on the 1st 00:00 UTC, full 30 daily bars, matching Binance spot pair, stablecoins excluded. Open interest not used (archive starts 2021-12). Survivorship tag: membership is point-in-time from the archive, which keeps delisted symbols; venue listing survivorship remains.

BitMEX (from about 2016) is not measured (API 403; ToS 10.5 and 18; exchange closed 23 Sep 2026). Deribit, pre-2022 OKX archive, and Bitfinex are not used. Binance funding before 2020-01 is not measured (API host HTTP 451).

## Terms facts (no venue verdict)
Full note: terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md (sha 903719324b7a343e754c66afef1b7e9ceda52ab90115d4204f10228e3349ed87). Snapshots 2026-12-05 01:00–01:02 MST.

Binance Vision Dataset Terms v1.0 (26 Aug 2026), CC BY-NC-SA 4.0. 4.1 lists "algorithmic historical backtesting for purely personal non-production research" as a permitted use. 4.2 bars "live proprietary trading execution". data.binance.vision served files (HTTP 200). fapi.binance.com returned HTTP 451 and was not used. The Binance Terms of Use text was not captured (empty 202 response). Any later paper or live step that uses results derived from these data needs a fresh terms check.

## Compute ETA
NOT MEASURED on real data (no outcome run before clearance).

## What is still required before any real-data outcome run
1. Overseer 3 review, then for each study that is cleared, a CLEARED row naming only Overseer 3, after the CODE LOCK v2 row, quoting that study's PREREG sha prefix (table above) and the review sha prefix (8+ hex). FUNDING-CARRY rows must also quote FC-1 dd402a97, FC-2 a0360da2 and FC-3 cd9ed33a.
2. A separate CLEARED row naming only Lead Brain, after the CODE LOCK v2 row, with the same prefixes, also accepting or rejecting the data-terms facts (including Binance Vision for the FC-2 units).
3. Then, and only then: `nice -n 19 python3 code/run_sf.py {SA|FC|HG} train --review <prefix>`, then holdout once, then the report. nice -n 19, at most 2 worker processes. BACKTEST ONLY: no paper, no live, no real money.
