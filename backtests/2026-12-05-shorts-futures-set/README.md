# shorts-futures set — SHORT-ALLOWED, FUNDING-CARRY, HEDGE

BACKTEST ONLY (the Owner, decisions.md 2026-12-04 23:56 MST, t293u). No real trades, no fund movement, no accounts, no public posting, no paper trading (paper only after a pass and only with the Owner's approval).

Folder: `<brain-root>/backtests/2026-12-05-shorts-futures-set/`

## Studies
| study | PREREG | Holm m | variants | clearance event |
|---|---|---:|---|---|
| SHORT-ALLOWED | prereg/PREREG-SHORT-ALLOWED.md | 20 | SA-S1, SA-V1, SA-V2, SA-V3, SA-V4, SA-V6, SA-S2-LS, SA-V5-LS, SA-W-{4h,1d,1w}, SA-F-{4h,1d,1w}, SA-P-{4h,1d}, SA-FM-FULL\|{BTC,ETH,SOL,BASKET} | short-allowed clearance |
| FUNDING-CARRY | prereg/PREREG-FUNDING-CARRY.md | 12 | FC-SIGN, FC-BE30, FC-BE15 × {BTC,ETH,SOL,MAJORS3} | funding-carry clearance |
| HEDGE | prereg/PREREG-HEDGE.md | 8 | HG-NF, HG-FF × {BTC,ETH,SOL,BASKET} | hedge clearance |

DSR n_trials = 314 (raise-only; re-checked against PREREG-LOG at lock). Split: 2024-01-01 17:00 UTC (train share 40.1%, disclosed). Window: 2022-01-17 00:00 UTC to 2026-12-04 07:00 UTC. POWER_N = 67.

OKX is data-only: funding rates and (FC/HG) swap 1h opens are a public historical proxy. No cost row uses OKX trading fees. Gating costs are Kraken (COST-RULE 2326). Sensitivity: BUS_TT / BUS_TT_2X and KRF.

## Lock and run
Lock procedure: `bash prereg/lock_sf.sh` (refuses if §0b still says MISSING; logs three PREREG rows; re-runs the synthetic self-test; CODE LOCK; Appendix A counts only; confirms the driver refuses).

The driver `code/run_sf.py {SA|FC|HG} train|holdout --review <sha>` refuses until two DISTINCT CLEARED rows after the CODE LOCK (one Overseer 3, one Lead Brain) quote that study's PREREG sha prefix and the same review sha. Lead Brain's clearance also accepts the data-terms facts in terms/TERMS-US-ACCESS-2026-12-05.md.

## Layout
- `code/` engines, pipelines, driver, self-test, coverage, Appendix A counter
- `data/` funding, OKX candles, COVERAGE.md, MANIFEST.sha256 (do not regenerate the manifest)
- `prereg/` the three PREREGs, COPY-SHAS.txt, CODE-HASHES.sha256 (after lock)
- `terms/` official page snapshots (00:02 MST) and TERMS-US-ACCESS-2026-12-05.md
- `selftest/` synthetic self-test outputs
- `REVIEW-PACKET-for-O3.md` after the CODE LOCK and Appendix A

SOURCES.md is Brain Architect's file and is not edited from this folder.

## Locked (2026-12-05 00:49–00:51 MST)
PREREG rows 00:49 MST, CODE LOCK 00:50 MST (40 files, self-test 37/37 PASS), APPENDIX A 00:51 MST. Driver refuses until two distinct CLEARED rows per study after the CODE LOCK.

| file | sha256 |
|---|---|
| prereg/PREREG-SHORT-ALLOWED.md | 45fd6b1c928bc4fc8bd6e351bdb31a930b65e38855b5ecadab39a5ac6ab9fed6 |
| prereg/PREREG-FUNDING-CARRY.md | fbc6676a33dad21f4a69272a067e25c84c4293a4016f1370363a6d664db319d5 |
| prereg/PREREG-HEDGE.md | aea3a93cbea67883abca24b5a5f8206e984edfe86d63d8e7bd7d8d46fd5d251f |
| prereg/CODE-HASHES.sha256 | ec86e12f817ceea44050c7ef720520d6afcf30eb446a4aa8f68427ea95df1888 |
| selftest/selftest-results.json | 6b3f4c053d1f90c7833f956403f0de71a518643e02ff1a6a604e46570e54c7f2 |
| APPENDIX-A-counts.json | f2d3309ae0174530c95e39bdbe887ce6e419531927ca9aa66996b13ff11799d8 |
| data/MANIFEST.sha256 | b6c3b733becfcbae8e87a230756c9c7a6d16b79c502ea8b30c0ad27e064a68d5 |

## FC amendments FC-1 / FC-2 (drafted 2026-12-05 01:00–01:22 MST; NOT LOCKED)
- FC-1 `prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md`: Binance data admitted as data only (the 00:58 MST rule change). Data in `data-binance/` with its own `MANIFEST-binance.sha256`.
- FC-2 `prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md`: FUNDING-CARRY widened (Binance Vision from 2020-01; BitMEX not measured; monthly point-in-time top-25 USDT perps). +9 variants -> FC Holm m 21; DSR n_trials 323 set-wide; N_eff reported.
- Frozen drafts: `prereg/drafts/` + `prereg/AMENDMENT-DRAFT-SHAS.txt` (FC-1 fcce7423…288b, FC-2 64047019…8df9). Terms facts: `terms/amend-fc/`.
- sec 0b of both is MISSING until Brain Architect adds the SOURCES.md entry (proposed text: `prereg/SOURCES-WORDING-FC-AMENDMENTS.md`). Then `bash prereg/lock_fc_amend.sh` (refuses while MISSING or if the body differs from the drafts) -> AMENDMENT rows, self-test, CODE LOCK v2, Appendix FC-W counts, driver refusal check.
- Data chain (detached): `code/pipeline_fcw_prelock.sh` -> logs/pipeline-fcw.log (fetch um-1d + spot list -> universe -> member files -> coverage/MANIFEST -> `APPENDIX-FC-W-counts-prelock.json`, counts only).
- Shared code edited for FC-2 (sf_params, fc_pipeline, run_sf, synth_sf, selftest_sf), so the v1 CODE-HASHES no longer verify and the driver refuses all three studies until CODE LOCK v2. The v1 selftest-results.json (sha 6b3f4c05…) was overwritten by the FC-2 self-test re-run; the v1 run log is logs/selftest-lock.log. FC-2 self-test: 47/47 PASS under the audit hook, 0 real-data opens (logs/audit/RESULT-fcw.txt).
