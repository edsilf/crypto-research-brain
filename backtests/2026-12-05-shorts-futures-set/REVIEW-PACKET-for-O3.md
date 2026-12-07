# Overseer 3 review packet — shorts-futures set (BACKTEST ONLY, not run)

Prepared 2026-12-05 00:52 MST (America/Denver) by the Crypto Backtester, after the CODE LOCK and Appendix A counts. No strategy outcome (return, P&L, Sharpe, t-stat) has been computed on real prices. The driver refuses until two distinct CLEARED rows (Overseer 3, then Lead Brain) are logged after the CODE LOCK, one pair per study. This packet is for review only; it is not itself a clearance.

Folder: `<brain-root>/backtests/2026-12-05-shorts-futures-set/`

Three studies share funding data, `code/sf_carry.py`, cost rows, the guard and the self-test. Each has its own PREREG, family, Holm m, clearance event and results folder.

## What to review
- prereg/PREREG-SHORT-ALLOWED.md, PREREG-FUNDING-CARRY.md, PREREG-HEDGE.md (chmod 444)
- prereg/CODE-HASHES.sha256 (chmod 444; 40 files) and the locked files it lists
- selftest/selftest-results.json (37/37 PASS; synthetic only)
- APPENDIX-A-counts.json — Block A counts only (no return, P&L or stop outcome)
- data/COVERAGE.md and data/MANIFEST.sha256
- terms/TERMS-US-ACCESS-2026-12-05.md and terms/SNAPSHOTS.tsv (official page snapshots at 2026-12-05 00:02 MST)
- backtests/PREREG-LOG.md rows at 00:49 MST (three PREREG), 00:50 MST (CODE LOCK), 00:51 MST (APPENDIX A)

## Hashes
| file | sha256 |
|---|---|
| prereg/PREREG-SHORT-ALLOWED.md | 45fd6b1c928bc4fc8bd6e351bdb31a930b65e38855b5ecadab39a5ac6ab9fed6 |
| prereg/PREREG-FUNDING-CARRY.md | fbc6676a33dad21f4a69272a067e25c84c4293a4016f1370363a6d664db319d5 |
| prereg/PREREG-HEDGE.md | aea3a93cbea67883abca24b5a5f8206e984edfe86d63d8e7bd7d8d46fd5d251f |
| prereg/CODE-HASHES.sha256 | ec86e12f817ceea44050c7ef720520d6afcf30eb446a4aa8f68427ea95df1888 |
| selftest/selftest-results.json | 6b3f4c053d1f90c7833f956403f0de71a518643e02ff1a6a604e46570e54c7f2 |
| APPENDIX-A-counts.json | f2d3309ae0174530c95e39bdbe887ce6e419531927ca9aa66996b13ff11799d8 |
| data/MANIFEST.sha256 | b6c3b733becfcbae8e87a230756c9c7a6d16b79c502ea8b30c0ad27e064a68d5 |
| data/COVERAGE.md | b314d6b0e5a50a61086aaa8e824ef36a1079470b7272a0944b7fb6a81ef96510 |
| terms/TERMS-US-ACCESS-2026-12-05.md | 7a1591fb7a49176f08d65443d7ab44c24df7a059d33ef0a1d2c2c8ca1b09baed |
| references/SOURCES.md (cited in each PREREG §0b; sha at read 00:29 MST, unchanged at lock) | 79686fbe5fad37a9a22354aa7ac9177d7377d8746a24d25dffea642b3c1ce91f |
| references/2026-12-04-us-derivatives-prediction-markets-access.md | 418a1a36176a785185c375e3bb98c02d50663d524d84ae85c76602cf43ed2dfc |
| data-snapshot-10y/MANIFEST-10y.tsv (read in place, not copied) | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb |

A clearance row for a study must quote the first 8 hex of that study's PREREG sha and a review sha prefix of 8+ hex from the review you file. Lead Brain's key for the same study must carry the same review prefix and must not name Overseer 3.

| study | clearance event | PREREG sha prefix |
|---|---|---|
| SHORT-ALLOWED | short-allowed clearance | 45fd6b1c |
| FUNDING-CARRY | funding-carry clearance | fbc6676a |
| HEDGE | hedge clearance | aea3a93c |

Lead Brain's clearance row is also taken as acceptance of the data-terms facts in terms/TERMS-US-ACCESS-2026-12-05.md (OKX public historical data has no team terms check; Kraken Futures public API not checked; Hyperliquid info API PASS WITH CONDITIONS). If Lead Brain does not accept a source, the rows using it are reported as "not measured" by amendment.

## Sources
Each PREREG §0b cites references/SOURCES.md sha 79686fbe… (291 lines; read 2026-12-05 00:29 MST, same at lock). The steering message gave Brain Architect's lines 265–270 (23:58 MST) and the Researcher's section around line 207; the file had grown, so the lines at read time are:

- Brain Architect's dated entry "New section — 2026-12-04 23:58 MST: Shorting, futures and bets (the Owner approved 23:55, Lead Brain chat t293u)" at line 279; source line 280; SHORT-ALLOWED line 281, FUNDING-CARRY line 282, HEDGE line 283. PREDICTION-MARKETS (line 284) is the Researcher's and is not studied here.
- Researcher's "## 9. Shorting, futures and bets" at line 219, "Section added 2026-12-04 ~23:58 MST" at line 221; legal-access entry lines 223–228; prediction-markets entry lines 230–235 (not this set). §9 update 00:06 MST at lines 286–287.

## Family, Holm m, costs
DSR n_trials = 314 (raise-only: 264 + 10 prediction-markets forward set logged 00:06 MST + 20 + 12 + 8). Re-checked against PREREG-LOG at lock; no later trial set was logged.

- SHORT-ALLOWED, Holm m = 20: SA-S1, SA-V1, SA-V2, SA-V3, SA-V4, SA-V6, SA-S2-LS, SA-V5-LS, SA-W-4h, SA-W-1d, SA-W-1w, SA-F-4h, SA-F-1d, SA-F-1w, SA-P-4h, SA-P-1d, SA-FM-FULL|{BTC,ETH,SOL,BASKET}. Labels: INFORMATION-ONLY for the lookback/fee-aware eight; SCREEN for the W/F/P and four-mood twelve. Locked signal code reused byte for byte (prereg/COPY-SHAS.txt); only the short leg and costs were added.
- FUNDING-CARRY, Holm m = 12: {FC-SIGN, FC-BE30, FC-BE15} × {BTC, ETH, SOL, MAJORS3}. All SCREEN.
- HEDGE, Holm m = 8: {HG-NF, HG-FF} × {BTC, ETH, SOL, BASKET}. All SCREEN.

OKX is data-only: funding rates and (FC/HG) swap 1h opens are a public historical proxy, not a tradable venue. No cost row uses OKX maker, taker or other trading fees. Gating costs are Kraken (COST-RULE 2326), with the 2x row. Sensitivity: BUS_TT / BUS_TT_2X (Binance.US base taker 0.02% from the logged fee file sha f4f003b1…, plus measured Kraken RT, no floor) and KRF (Kraken Futures Tier-1 taker). Realized OKX settlement rates enter P&L only as a funding cashflow. Window: FW_START 2022-01-17 00:00 UTC, SPLIT 2024-01-01 17:00 UTC (disclosed move; train share 40.1%), END_EXCL 2026-12-04 07:00 UTC.

## Self-test and guard (synthetic only, re-run at lock)
37/37 PASS, wall 84.7 s, 2026-12-05 00:50 MST (selftest/selftest-results.json sha 6b3f4c05…). Tests include copy/builder parity, engine parity with hooks off, carry and margin, coverage rule, short-mirror truncation invariance, S2 bottom-quintile mirror, planted-edge controls, driver smoke, Appendix A counts on synthetic data (test L; this also caught and fixed a SA-FM vs SA-F prefix bug in count_sf.py before the lock), and guard refusals (J1/J2).

After this CODE LOCK row, the real driver still refuses for SA, FC and HG: "two distinct CLEARED keys required after the CODE LOCK row: Lead Brain row found=False, Overseer 3 row found=False. No real-price outcome run is allowed." (logs/driver-refuse.log).

CONTAMINATION DISCLOSURE (also in each PREREG §0): the first run of synthetic driver smoke test K (00:31–00:32 MST) loaded real OKX and Hyperliquid funding for BTC/ETH/SOL through a default loader, with synthetic prices. Printed outputs were two trade counts only: FC-SIGN|BTC Block A n = 20 and FC-BE30|MAJORS3 n = 0. No return, P&L or funding level was printed. Loaders were patched and the real funding folder made unreadable inside the self-test before the lock. Rules were not changed after that run. An audit hook on the later self-test runs recorded zero opens of real data files.

## Block A counts (train window, counts only)
POWER_N = 67. Flag: count < 67 UNDERPOWERED-BY-COUNT; 67–100 AT-RISK; >= 101 OK-BY-COUNT. A count never changes a rule. Variants under the threshold are reported as "insufficient sample" in a block, never a pass. Appendix A written 2026-12-05 00:51 MST.

### SHORT-ALLOWED (raw signals / weekly picks / intent runs before book limits; short side needs OKX coverage)
| variant | long | short (OKX-covered) | flag |
|---|---:|---:|---|
| SA-S1, SA-V2, SA-V3, SA-V4 | 8026 | 7252 | OK-BY-COUNT |
| SA-V1, SA-V6 | — | 7252 | OK-BY-COUNT |
| SA-S2-LS | 375 picks | 375 | OK-BY-COUNT |
| SA-V5-LS | 375 weekly | 375 weekly | OK-BY-COUNT |
| SA-W-4h | 175 | 205 | OK-BY-COUNT |
| SA-W-1d | 24 | 24 | UNDERPOWERED-BY-COUNT |
| SA-W-1w | 23 | 19 | UNDERPOWERED-BY-COUNT |
| SA-F-4h | 951 | 1028 | OK-BY-COUNT |
| SA-F-1d | 132 | 185 | OK-BY-COUNT |
| SA-F-1w | 6 | 15 | UNDERPOWERED-BY-COUNT |
| SA-P-4h | 1394 | 1440 | OK-BY-COUNT |
| SA-P-1d | 223 | 173 | OK-BY-COUNT |
| SA-FM-FULL\|BTC | 126 | 109 | OK-BY-COUNT |
| SA-FM-FULL\|ETH | 136 | 99 | AT-RISK |
| SA-FM-FULL\|SOL | 112 | 126 | OK-BY-COUNT |
| SA-FM-FULL\|BASKET | 374 | 334 | OK-BY-COUNT |

SA flags: 16 OK-BY-COUNT, 1 AT-RISK, 3 UNDERPOWERED-BY-COUNT.

### FUNDING-CARRY (entries)
| variant | entries | flag |
|---|---:|---|
| FC-SIGN\|BTC / ETH / SOL / MAJORS3 | 21 / 20 / 23 / 64 | all UNDERPOWERED-BY-COUNT |
| FC-BE30\|BTC / ETH / SOL / MAJORS3 | 1 / 1 / 1 / 3 | all UNDERPOWERED-BY-COUNT |
| FC-BE15\|BTC / ETH / SOL / MAJORS3 | 0 / 0 / 1 / 1 | all UNDERPOWERED-BY-COUNT |

FC flags: 12 UNDERPOWERED-BY-COUNT. The PREREG already notes that a carry rule which holds for weeks may have fewer than 100 trades.

### HEDGE (hedge segments)
| variant | segments | flag |
|---|---:|---|
| HG-NF\|BTC / ETH / SOL / BASKET | 130 / 106 / 106 / 342 | all OK-BY-COUNT |
| HG-FF\|BTC / ETH / SOL / BASKET | 23 / 25 / 39 / 87 | UNDERPOWERED, UNDERPOWERED, UNDERPOWERED, AT-RISK |

HG flags: 4 OK-BY-COUNT, 1 AT-RISK, 3 UNDERPOWERED-BY-COUNT.

## Funding coverage (from data/COVERAGE.md; no strategy statistic)
Window 2022-01-17 00:00 UTC .. 2024-01-01 17:00 UTC (A) .. 2026-12-04 07:00 UTC (B). OKX archive vs recent API: exact agreement on overlapping settlements (n = 267 per coin; POL/WIF/TRUMP n = 535). OKX 1h BTC/ETH/SOL SPOT and SWAP candles: 0 missing hours in the window; archive/recent overlap 288 bars, max close rel diff 0.

- OKX (primary): most coins from 2022-01-16 16:00 UTC. Block A "yes" (start by block start + 1 day, no gap > 24 h): BTC, ETH, XRP, ADA, AVAX, LTC, BCH, ATOM, XLM, AAVE, FIL, ETC. Partial A (gaps or late start): SOL/DOGE/DOT/SHIB max gap 88 h; LINK/UNI/NEAR 40 h; POL 496 h; APT from 2022-10-19; SUI from 2023-05-05; PEPE from 2023-05-03; HBAR from 2023-08-16. No Block A: BONK (from 2024-01-08), WIF (2024-04-15), TRUMP (2025-01-19). Short leg allowed only from first record + 1 day (point-in-time).
- Hyperliquid (sensitivity): earliest 2023-05-12 (BTC, ETH, SOL and several others). Late starts include ADA 2023-10-22, DOT 2023-09-12, XLM 2024-11-23 (no Block A), ETC 2024-01-12, HBAR 2024-04-24, TRUMP 2025-01-18. Block A fill for the early coins is about 0.295.
- Kraken Futures (descriptive only): all listed coins from 2025-12-03 09:00 UTC onward (no Block A; Block B fill 0.343). Not used in any statistic.

## Legal-access facts (quotes and official links; no venue verdict)
Full note: terms/TERMS-US-ACCESS-2026-12-05.md (sha 7a1591fb…). Snapshots at 2026-12-05 00:02 MST in terms/SNAPSHOTS.tsv. The Researcher's table is references/2026-12-04-us-derivatives-prediction-markets-access.md (sha 418a1a36…).

- Coinbase Financial Markets (CFM) US perpetual-style futures: "available to residents of the US, Canada, and most countries in the European Economic Area"; CFM is a CFTC-registered FCM and NFA member; contracts expire 20 December 2030; funding hourly. https://help.coinbase.com/en/coinbase/derivatives/us-perpetual-futures-overview (curl 403; text in coinbase-us-perps-overview-WEBFETCH-2026-12-05-0026MST.md). CFM perps launched 2025-07-21; no free funding history covers this set's window.
- Kraken Derivatives US (KDUS): "Kraken Derivatives US is only available to clients in the United States." Provided by NinjaTrader Clearing, LLC d/b/a KDUS, CFTC FCM, NFA ID 0309379. https://support.kraken.com/articles/360023786632-kraken-derivatives-eligibility
- Kraken US perps listed on Bitnomial Exchange. https://support.kraken.com/articles/us-perpetual-futures
- Kraken US spot margin: "Margin trading is available to eligible US retail clients, and to US clients who self-certify as an Eligible Contract Participant (ECP)." Same licensed/regulated page: "Kraken ... does not offer services to residents of: • Maine • New York" (the Owner's jurisdiction is not on that list). https://support.kraken.com/articles/where-is-kraken-licensed-or-regulated
- Hyperliquid app terms (last updated 15 June 2026) §1.6 lists US persons among Restricted Persons. https://app.hyperliquid.xyz/terms Team ruling on read-only info-API data: references/2026-12-04-hyperliquid-info-api-terms-check.md (PASS WITH CONDITIONS, sha c7b64c35…).
- OKX: the terms page served to this US box is the OKX United States version (OKX INC. / OKX US). https://www.okx.com/help/terms-of-service (snapshot sha 34807c18…). No team terms check exists for OKX public historical data. Used here as data only.
- Kalshi (mention only; prediction markets are the Researcher's): CFTC lists KalshiEX LLC as a DCM. https://www.cftc.gov/IndustryOversight/IndustryFilings/TradingOrganizations/42993

## Scoped out
- Short and perp carry before 2022-01-17 (NOT MEASURED).
- FUNDING-CARRY coins other than BTC, ETH, SOL (and their equal-weight MAJORS3).
- Kraken Futures funding as a gating or sensitivity statistic (descriptive side table only; API serves 2025-12-03 onward).
- BitMEX and Bybit (HTTP 403 from this box; no circumvention).
- Deribit (team position); Coinbase INTX (redirected); Binance and Binance.US price or funding (banned; the fee file is a sensitivity cost row only).
- dYdX v4 (coverage probe only).
- Prediction markets / Kalshi trading study (Researcher's; mention only).
- Paper or live trading (only after a test passes, and only with the Owner's approval).

## Compute ETA
NOT MEASURED on real data (no outcome run before clearance). The synthetic self-test wall was 84.7 s (including a driver smoke with 4 control draws). A real train with 1,000 draws per control is not timed.

## What is still required before any real-data outcome run
1. Overseer 3 review, then for each study that is cleared, a CLEARED row naming only Overseer 3, quoting that study's PREREG sha prefix (table above) and the review sha prefix (8+ hex).
2. A separate CLEARED row naming only Lead Brain, after the CODE LOCK, with the same prefixes, also accepting or rejecting the data-terms facts (OKX public historical data; Kraken Futures public API; Hyperliquid already PASS WITH CONDITIONS).
3. Then, and only then: `nice -n 19 python3 code/run_sf.py {SA|FC|HG} train --review <prefix>`, then holdout once, then the report. nice -n 19, at most 2 worker processes. BACKTEST ONLY: no paper, no live, no real money.
