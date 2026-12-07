# Overseer 3: shorts-futures set v2 review (SHORT-ALLOWED, FUNDING-CARRY, HEDGE; CODE LOCK v2 d0a2d135)

Written Sat 2026-12-05 about 14:00 MST (America/Denver) by Crypto Overseer 3. Local files only. No Firecrawl. No messages sent. No real price was read for an outcome and no result was written: my checks were sha256sum, reading code and text, one transcript look-up of the Owner's message, and a synthetic-only self-test re-run in a scratch copy (data/ and data-binance/ not copied). I formed these verdicts from the locked files before reading any other overseer's view. I can only block or shrink; nothing here loosens a rule.

## Verdicts
| study | PREREG | verdict | key? |
|---|---|---|---|
| SHORT-ALLOWED (SA) | 45fd6b1c | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY (S1-S10 bind) | Overseer 3 key logged |
| FUNDING-CARRY (FC) | fbc6676a (+ FC-1 dd402a97, FC-2 a0360da2, FC-3 cd9ed33a) | CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, effectively DESCRIPTIVE (F1-F12 bind; no FC variant can reach a verdict on today's counts) | Overseer 3 key logged |
| HEDGE (HG) | aea3a93c | CHANGES (gross exposure 2x; no stop on the short hedge leg) | no key; objection row logged |

Every output of all three studies: NOT EXECUTABLE BY the Owner. The Owner trades spot manually on a spot venue (per owner); perps, futures, margin shorts and funding carry are not available to him there. Research only. Nothing from this set can go to paper or live without a new written venue decision by the Owner, a new PREREG, backtest, 30 days paper, small size and the Owner's approval. Not paper, not live, no real money. Each cleared study needs a second, separate CLEARED row from the other reviewer (not naming Overseer 3), after the 13:49 CODE LOCK v2 row, with the same review prefix.

## 1. Lock and hash check (sha256sum run by me)
| item | result |
|---|---|
| REVIEW-PACKET-for-O3-v2.md c0c85661...81ac8 | match (mode 644, a map, not locked) |
| REVIEW-PACKET-for-O3.md (v1) 24a2dd76...5c91 | match |
| PREREG-SHORT-ALLOWED.md 45fd6b1c...fed6 / PREREG-FUNDING-CARRY.md fbc6676a...19d5 / PREREG-HEDGE.md aea3a93c...251f | all match, mode 444, unchanged since the 00:49 rows (log rows 230-232) |
| AMENDMENT FC-1 dd402a97...2859 / FC-2 a0360da2...e286 / FC-3 cd9ed33a...0b64 | all match, mode 444; log rows 287-289 (13:46) quote the full shas |
| FC-1/FC-2 vs frozen drafts (01:27:13 freeze f45daf73 / 57571412) | `diff`: only the sec 0b SOURCES lines changed (sha and "MISSING" -> lines 294-304). Design text frozen at 01:27, before the 13:08 pre-lock counts. FC-3 draft = locked file (cd9ed33a) |
| prereg/CODE-HASHES.sha256 d0a2d135...1001 | match, mode 444; 49 lines; log row 291 "13:49 MST shorts-futures CODE LOCK v2" quotes the full sha |
| 49 locked files | `sha256sum -c` 49/49 OK; all 49 mode 444; `test -w` false on all 49 for user box |
| selftest/selftest-results.json eb077673...caed | match, mode 444, 52/52, in CODE-HASHES |
| APPENDIX-FC-W-counts.json 64111adf...383c | match, mode 444, log row 293 (13:50) |
| APPENDIX-FC-W-counts-prelock.json 22913510...d0c1 | match (pre-lock disclosure, mode 644) |
| data/MANIFEST.sha256 b6c3b733...68d5 | match; all 1,980 listed files re-hash OK |
| data-binance/MANIFEST-binance.sha256 fac89034...0d6b | match; all 59,947 listed files re-hash OK (includes universe/TOP25-monthly.csv, MEMBERS.txt, UNIVERSE-SIZE.md) |
| COVERAGE-BN.md c4498b2e / UNIVERSE-SIZE.md 3ff26677 / TERMS-FC-AMENDMENTS 90371932 | all match |
| references/SOURCES.md | full file 332 lines, sha 2e1187b2...25aa (match); first 304 lines sha 9fb28085...1825 (match) |
| results/ | does not exist: no train or holdout output |
| __pycache__ | PRESENT (not mine): code/__pycache__/sf_params.cpython-313.pyc (13:46:41, from the lock-time DSR scan) and code/r2/__pycache__/stats.cpython-313.pyc (00:18). Not in CODE-HASHES. Python re-validates .pyc against source mtime/size, so no stale-code risk, but see S9/F11 |
| Unlocked non-444 files | README.md (444, not updated), pipeline_fcw_prelock*.sh (755, pre-lock count scripts, not on any scored path), prereg/_bodies.py, _compose.py, lock_*.sh helpers, logs/*. None is imported by run_sf.py |

## 2. Self-test re-run
52 of 52 PASS on a scratch copy (<workspace>/o3-scratch/sf-v2-135428, data folders not copied, PYTHONDONTWRITEBYTECODE=1, backtests/.venv python 3.13), wall 166.2 s. Names and pass flags identical, same order, to the locked selftest-results.json. Log: raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-selftest-rerun.log (sha 7a0d6493...db2e). The locked file was not touched.

## 3. Must-check items

### 3.1 Global Binance (FC-1, FC-2)
FOUND, in the Owner's own words, recorded in decisions and checked against the source message:
- decisions.md, "## 2026-12-05 00:59 MST — Binance data opened team-wide (the Owner)": `The Owner: "Yeah, go ahead and use Binance for data whenever you need to." Earlier no-Binance-data rules lifted; data only; terms check + SOURCES-first still apply.`
- Same words in RULES.md ("Binance data (the Owner, Dec 5, 2026, 12:58 AM MST)", and "Binance data opened (the Owner, 2026-12-05 00:58, Lead Brain chat t312u)").
- Source message: Lead Brain's chat, the Owner, 2026-12-05 00:58:22 MST: "Yeah, go ahead and use Binance for data whenever you need to." (I read it in the transcript; it is the Owner's typed message, not an agent relay.)
- Note: the decisions.md 00:58 entry headed "Binance global funding exception" quotes a longer sentence as "own words"; FC-1 itself says that 00:58 item was a card option the Owner selected ("Yes, use it as data only"), not typed words. I do not rely on it. The 00:58:22 typed message alone covers FC-1/FC-2.
- Scope: DATA ONLY. Never Binance trading, accounts or sign-ups. No Binance fee row exists in the code (gating costs are Kraken). fapi.binance.com returned HTTP 451 and was not used; only data.binance.vision archive files were used. Binance Vision Dataset Terms v1.0 4.1 allow "algorithmic historical backtesting for purely personal non-production research"; 4.2 bars live proprietary trading execution. The Binance Terms of Use text was not captured.
- Result: item 1 passes. The TOP25-BN counts are admissible as data, but see 3.4: they do not give power.

### 3.2 Executability, leverage and risk rules
- All three studies: NOT EXECUTABLE BY the Owner (binding label, S1/F1/H-list).
- SA: books keep gross exposure <= 1.0x equity (lookback Book MAX_EXP 1.0; sa_engine_r2 notional = min(0.5% x E / stop fraction, free equity); four-mood copy caps gross at equity). Lookback and round-2 books: 0.5% risk, max 5 open, 2% daily stop, R:R >= 1.5 check, stop on every short (S1 2 ATR / 3 ATR, W 2/3 ATR, F stop B + 0.806 leg vs target B, S2 2 x ATR stop). NOT MET in SA-FM-FULL |BTC/|ETH/|SOL/|BASKET: they use the four-mood v2 copy (code/fm/fm_params.py K_DAILY = 0.03, notional = full equity x size, not 0.5% risk; CALM/NERVOUS have trailing exits with no fixed target). That is the same breach I flagged in four-mood (fixed there in v3, not in this copy). Gate cannot fix it -> label and cap (S3).
- SA-S2-LS and SA-V5-LS exit on rank with no fixed target: R:R-NON-COMPLIANT SCREEN (S4).
- FC: each pair = long spot N + short perp N with 1x collateral; the book marks return on 2N and equal-weights active coins, so gross notional <= 1x equity. No leverage. But there is no per-trade stop (the forced "margin_exit" at 80% of perp collateral is a liquidation proxy, not a 0.5% risk stop), no R:R target, and TOP25-BN can hold up to 25 pairs at once (> 5 open). -> RISK-RULE-NON-COMPLIANT SCREEN (F5).
- HG: spot is bought with the full $1,000 (1000 x w per coin, hg_engine line 37) and a short perp of EQUAL notional is laid on top as an overlay whose margin "is not taken from the spot capital" (PREREG-HEDGE sec 3; hg_engine docstring). Gross notional while hedged = 2x equity; collateral comes from outside the book. That is leverage over 1x -> CHANGES. The short hedge segment also has no stop (it closes only when the regime leaves the set), and margin funding cost and liquidation are NOT MODELLED.

### 3.3 Funding-carry specifics
- Funding sources on scored paths: OKX realized funding IS the PRIMARY cashflow on scored paths: the 12 locked FC units (fc_pipeline.run_variant funding="okx"), SA's PRIMARY short carry and short-eligibility (sa_pipeline RUNS, CY.short_ok_from(ctx.fund("okx"))), and HG's perp leg (OKX swap prices + OKX funding). It is disclosed in all three PREREGs as "data-only ... a funding and basis proxy" with no OKX fee row. Because none of these tests is tradable by the Owner, I do not block on it; I cap it: any result whose P&L uses OKX funding carries "FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding" and can never count as a pass toward any tradable, paper or live use (S2, F4). Hyperliquid = sensitivity; Kraken Futures = descriptive (2025-12-03 on). The 9 BN units use Binance Vision funding and prices (allowed as data per 3.1).
- Fees and slippage on both legs: spot leg max(2 x 0.80% + measured Kraken RT, 0.70%), so >= 1.60% RT; perp leg max(2 x 0.05% + measured RT, 0.70%), so the 0.70% team floor binds; PF_2X doubles both (spot >= 3.20%). Costs are charged half at entry, half at exit on each leg's notional; funding enters as a cashflow at each settlement. Coins absent from the locked spread CSV pay the fee only and are flagged "lower bound". BUS / KRF / GROSS rows are sensitivity only. No borrow cost applies to FC (perp short, no spot borrow). SA margin shorts: Kraken opening fee + 4 h rollover (today's rates applied to 2022-2026, disclosed). Floors not lower than the team's.
- Liquidation/margin: FC models a forced exit at 80% collateral loss but not exchange liquidation engines or margin funding; HG does not model either. Label (F6, H3).
- NOT MEASURED: Binance funding before 2020-01 (host 451), BitMEX (403; ToS; exchange closed 23 Sep 2026), Deribit, pre-2022 OKX, Bitfinex. 13 of 236 TOP25 member coins NOT MEASURED (download cap hit 13:06:32 MST): XMR, XPL, XRP, XTZ, YFII, YFI, ZBT, ZEC, ZEN, ZIL, ZRO, ZRX, 币安人生 (USDT perps). XRP is among them. Coverage and survivorship labels (F7).

### 3.4 Stats
- Holm m: SA 20, FC 21 (12 OKX + 9 BN), HG 8 (sf_params.M; run_sf asserts FC = 21). Correct families.
- DSR: sf_params.N_TRIALS_CUM = 371, used for every study's gate (run_sf.set_stats). 371 is today's log max (it double-counts; true 359 per the gross-six NOTE row), so the stricter side. It is hard-coded: if the log max is higher on the run date, the report must re-gate at the higher n (S6/F9).
- FC Block A counts (APPENDIX-FC-W 64111adf): OKX units n 0-64, N_eff 0-14 (all UNDERPOWERED); BN units: FC-SIGN|TOP25-BN n = 680 but N_eff(cluster) = 1 (160 entry weeks); FC-BE30|TOP25-BN n = 163, N_eff 2; FC-BE15|TOP25-BN n = 115, N_eff 3; the rest n <= 22. BINDING: inference for FC is clustered on overlap clusters (N_eff). N_eff = 1 is one observation. Any FC variant with N_eff(cluster) < 100 in a block reads "INSUFFICIENT SAMPLE (no verdict)", never pass, even if the code's G1 (n >= 100) and weekly-cluster t > 3 pass. The code gate (sf_stats.gate) does not look at N_eff, so this is enforced in the report (F3). On today's counts that is all 21 FC variants.
- SA Block A raw signal counts (Appendix A f2d3309a): SA-W-1d (24/24), SA-W-1w (23/19), SA-F-1w (6/15) underpowered; SA-FM-FULL|ETH at risk. HG: HG-FF |BTC 23, |ETH 25, |SOL 39 underpowered, |BASKET 87 at risk; HG-NF 106-342. Fewer than 100 scored trades in a block reads "INSUFFICIENT SAMPLE (no verdict)", not FAIL.

### 3.5 Lock discipline
- v2 locked files: 49/49 mode 444 and not writable by mode. Mode 444 does not stop a replace (selftest/ is a writable directory; the owner can chmod), which is how the v1 selftest-results.json (6b3f4c05...c7f2) got overwritten. The real protection is the driver: run_sf.verify_files re-hashes every CODE-HASHES file (selftest-results.json included) and refuses on any mismatch.
- v1 output survives: logs/selftest-lock.log (37/37 PASS, 84.7 s), and 6b3f4c05 is recorded in logs/CODE-HASHES-v1.sha256, logs/lock-shas.txt, the v1 packet and log row 233. Disclosed; accepted.
- SOURCES lock moved to a 304-line prefix hash: I confirmed head -n 304 = 9fb28085...1825 and the full file = 2e1187b2 (332 lines). Lines 305-332 are other teams' entries (D. Winter review sources, venue cost ranking, the Owner's 1:12 PM requests, WINTER-2). No scored path reads SOURCES.md: the only code that opens it is write_review_packet_v2.py. Disclosed in FC-1/FC-2 sec 0b; acceptable; noted.
- The driver checks the data manifests' contents but not the manifest files' own shas against b6c3b733 / fac89034 (it records them in meta). See S9/F11.

### 3.6 Lookahead
- Pre-lock smoke test (00:31-00:32 MST) loaded real OKX funding with synthetic prices and printed two counts (FC-SIGN|BTC n = 20, FC-BE30|MAJORS3 n = 0). APPENDIX-FC-W-counts-prelock (13:08) printed BN counts before the 13:49 lock. Counts are not outcomes, and the FC-1/FC-2 design was frozen at 01:27, before the 13:08 counts (diff above). FC-3 (13:41) changes output and raises DSR only. Not a leak; label (F8).
- Point-in-time TOP25: universe_bn.build ranks at each 1st-of-month 00:00 UTC on trailing 30-day perp quote volume from days R-30d to R-1d only; membership changes only at R; Binance Vision keeps delisted symbols. No future data. Venue listing survivorship remains.
- Holdout: run_sf refuses holdout without train results and writes results-holdout.LOCK (one run per study). Through the guard only.

### 3.7 Sources
Real and dated: SOURCES.md lines 279-283 (Brain Architect, 2026-12-04 23:58 MST, the Owner approved 23:55) for the set, lines 294-304 (Brain Architect §9 update 01:27 MST) for FC-1/FC-2, RULES.md lines 169-170 (the Owner 12:54 MST) for FC-3. Terms snapshots dated 2026-12-05 00:02 and 01:00 MST. No Firecrawl-labelled scrape in this set (rg found none). No profit screenshot is used as evidence.

## 4. Guard (code/run_sf.py guard_text; this set has no is_amendment function)
A row is a key for study X only if: column 2 (event) upper-cased starts with "<X> CLEARANCE" (SHORT-ALLOWED / FUNDING-CARRY / HEDGE) and contains "CLEARED"; the whole row contains neither "NOT CLEARED" nor "UNCLEARED"; the row quotes the PREREG 8-hex prefix and the --review prefix; FC rows also quote dd402a97, a0360da2 and cd9ed33a; it sits after the LAST row whose event contains "SHORTS-FUTURES CODE LOCK" and that quotes the current full CODE-HASHES sha. Overseer key: event contains "OVERSEER 3" and not "LEAD-BRAIN"; the other key: event contains "LEAD-BRAIN" and not "OVERSEER". The two must be different rows. Key-reset wording: any new "shorts-futures CODE LOCK" row quoting the current sha (keys before it stop counting); and any change to a CODE-HASHES file (the driver refuses on the hash mismatch). Words that void a row: "NOT CLEARED", "UNCLEARED".

## 5. Conditions

### SHORT-ALLOWED (binding; report-layer and run-layer; no code change)
- S1 Every SA line: "NOT EXECUTABLE BY the Owner (Binance.US spot only; shorts/margin/perps unavailable). Research only; no paper or live without a new venue decision by the Owner and a new PREREG."
- S2 FUNDING PROXY: the PRIMARY run charges OKX funding on shorts. Print "FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding" on every line; best possible status is SCREEN "CANDIDATE (SCREEN), viewed window, forward confirmation required". The word "confirmed" is not used. Print the MARGIN and NOCARRY rows beside PRIMARY.
- S3 SA-FM-FULL |BTC, |ETH, |SOL, |BASKET: "RISK-RULE-NON-COMPLIANT SCREEN (four-mood v2 copy: 3% kill switch, full-equity sizing not 0.5% risk, trailing exits without fixed target)". They can never pass; they stay in Holm m = 20 and the DSR count.
- S4 SA-S2-LS and SA-V5-LS: "R:R-NON-COMPLIANT SCREEN (rank exit, no fixed target)". They can never pass.
- S5 Fewer than 100 scored trades in a block (expected for SA-W-1d, SA-W-1w, SA-F-1w): "INSUFFICIENT SAMPLE (no verdict)". A short-leg pass needs G2s (short-only cluster t > 3) on >= 100 short trades.
- S6 Holm m = 20. DSR gate at max(371, the largest cumulative count on PREREG-LOG on the run date); if higher than 371, re-gate in the report and a variant passing only at 371 reads FAIL.
- S7 Labels on every verdict line: survivorship ("universe = 2026 coin list, eligibility point-in-time, membership not"), mixed Block A, the 14:16 split move, SOL history note where SOL is used, Block B information-only (can fail, never promote), "Kraken margin rates of 2026-12-05 applied to 2022-2026 (assumption)", "margin liquidation NOT MODELLED".
- S8 FC-3 regime split and per-trade output are descriptive only; they never touch a gate.
- S9 Before train: delete code/__pycache__ and code/r2/__pycache__ and run with PYTHONDONTWRITEBYTECODE=1 (or python -B); the run notes record that data/MANIFEST.sha256 = b6c3b733...68d5 at run time. A different manifest sha voids the run.
- S10 Order: train, then holdout once, then report; nice -n 19, 2 workers; --review = the 16-hex prefix of this file. Do not run on this key alone.

### FUNDING-CARRY (binding; the run is effectively DESCRIPTIVE)
- F1 Binance data only, under the Owner's 00:58:22 MST message; never Binance trading, accounts or fee rows. Any later paper or live step that uses anything derived from Binance Vision data needs a fresh terms check. If the second key rejects the Binance Vision terms, all 9 BN units read "NOT MEASURED" (per the packet), and the 12 OKX units are unaffected.
- F2 Every FC line: "NOT EXECUTABLE BY the Owner (perp short + spot carry unavailable on Binance.US). Research only."
- F3 N_eff binding: every FC variant with N_eff(cluster) < 100 in a block reads "INSUFFICIENT SAMPLE (no verdict)" regardless of n, the code's G1 and the weekly-cluster t. Explicitly: FC-SIGN|TOP25-BN (n 680, N_eff 1) = INSUFFICIENT SAMPLE, never a pass; FC-BE30|TOP25-BN (163, N_eff 2) and FC-BE15|TOP25-BN (115, N_eff 3) the same. Print n, N_eff and entry weeks beside every t. On today's Block A counts this covers all 21 variants.
- F4 OKX units: "FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding"; HL row sensitivity, Kraken Futures row descriptive. OKX-funded results can never count toward any tradable use.
- F5 Every FC variant: "RISK-RULE-NON-COMPLIANT SCREEN (no per-trade stop or 0.5% risk sizing; no R:R target; TOP25 may hold more than 5 pairs)". Gross notional <= 1x confirmed.
- F6 "Exchange liquidation and margin funding NOT MODELLED; forced exit at 80% of perp collateral is a proxy." Report margin_exit counts.
- F7 Coverage labels: "Binance funding before 2020-01 NOT MEASURED; BitMEX NOT MEASURED; 13 of 236 TOP25 member coins NOT MEASURED (incl. XRP), never filled"; "SURVIVORSHIP: membership point-in-time from Binance Vision; venue listing survivorship remains". Coins missing from the spread CSV: "cost LOWER BOUND".
- F8 Label: "Block A entry counts were seen before the lock (counts only; FC-1/FC-2 design frozen 01:27 MST before the 13:08 counts)".
- F9 Holm m = 21. DSR at max(371, log max on the run date) as in S6.
- F10 Costs as locked: spot leg >= 1.60% RT, perp leg >= 0.70% RT, 2x row must also be > 0 for any pass; BUS / KRF / GROSS sensitivity only.
- F11 Same as S9, plus data-binance/MANIFEST-binance.sha256 = fac89034...0d6b at run time.
- F12 S7, S8 and S10 apply to FC. FC rows quote FC-1 dd402a97, FC-2 a0360da2, FC-3 cd9ed33a.

### HEDGE: CHANGES (no key; fix, amend, re-lock, re-review)
- H1 Exposure: total notional (spot + short perp), including the perp collateral, must be <= 1x book equity. The current overlay is 2x gross with collateral outside the book. Fix by sizing so spot + hedge notional fit inside the $1,000 (for example spot 0.5x with the hedge collateral from the same capital), amended before the run; or withdraw the scored HEDGE family. A gross-2x book may appear only as a labelled descriptive row, never scored, never in Holm.
- H2 Stop on every hedge entry: give each short hedge segment a hard stop above F0 (with the 0.5% risk rule and a re-entry rule), or register HEDGE as descriptive only with "STOP-NON-COMPLIANT"; a scored short with no stop is not acceptable.
- H3 With collateral inside the book, model margin use and a liquidation/forced-exit rule (as FC does) or label "liquidation NOT MODELLED"; report max adverse excursion as now.
- H4 Keep: NOT EXECUTABLE BY the Owner; FUNDING PROXY (OKX); Holm m = 8; DSR at max(371, log max); INSUFFICIENT SAMPLE (no verdict) under 100 segments (HG-FF |BTC 23, |ETH 25, |SOL 39; |BASKET 87 at risk).
- H5 After the fix: amendment row, new CODE LOCK row, self-test, then a new Overseer 3 review. Keys from this file do not cover HEDGE.

## 6. Paperwork notes (no action needed for SA/FC keys)
- The 13:49 CODE LOCK v2 row embeds a "| 2026-12-05 13:36 MST | gross-six CODE LOCK ..." fragment (extra pipe characters) in its notes. This guard reads column 2 and the full sha, so it still works (tested); other tools that split on "|" may mis-read that row.
- The CODE LOCK v2 event text says "(FC amendments FC-1, FC-2)"; its notes also quote FC-3. The packet says 13:50; the row says 13:49 (row governs).
- README.md not updated; the v1 selftest json overwrite is disclosed (3.5).
- decisions.md 00:58 entry quotes a card option as "own words" (3.1); I relied only on the Owner's typed 00:58:22 message.

## 7. Stated plainly
- SA: CLEARED-WITH-CONDITIONS (backtest only). FC: CLEARED-WITH-CONDITIONS (backtest only; no variant can reach a verdict on today's counts). HG: CHANGES.
- Binance: The Owner's own words found (00:58:22 MST, decisions.md 00:59 entry and RULES.md); data only.
- Nothing in this set is executable by the Owner. Nothing was traded, no funds moved, nothing posted, no message sent.
