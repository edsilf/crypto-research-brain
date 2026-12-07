# AMENDMENT FC-1 to PREREG-FUNDING-CARRY.md — Binance public data as DATA ONLY (the Owner's 00:58 MST rule change)
STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 01:00–01:10 MST (America/Denver) by the Crypto Backtester executor. Re-frozen 2026-12-05 01:27 MST for attribution wording only (card option vs typed words; Lead Brain framing paraphrased). No statistic was computed between freezes. Parent: prereg/PREREG-FUNDING-CARRY.md (sha fbc6676a33dad21f4a69272a067e25c84c4293a4016f1370363a6d664db319d5, logged 00:49 MST). Becomes immutable when chmod 444 and its sha256 is in a PREREG-LOG row "shorts-futures FC AMENDMENT FC-1". The only edit allowed before that lock is filling the MISSING cell in sec 0b (lock_fc_amend.sh refuses while it is MISSING and refuses any other difference from the frozen draft copy). Changes after the lock only by a further dated, hashed amendment. BACKTEST ONLY: no trades, no fund movement, no account, no public posting.

## 0. Decision (authority)
- The Owner, Lead Brain's chat, 2026-12-05 00:58 MST. Card question: "Should the Backtester use global Binance funding-rate history (2019 on) as data only for the funding test, as an exception to the no-Binance-data rule?" The Owner selected the card option "Yes, use it as data only" (00:58 MST).
- The Owner, Lead Brain's chat, 2026-12-05 00:58:22 MST (t312u): "Yeah, go ahead and use Binance for data whenever you need to."
- Both relayed by the parent agent, which checked Lead Brain's transcript. Rule as relayed: Binance data, global and US, is allowed for any research, as data only, with no trading. The terms check and the SOURCES-first rule still apply. Cited here as "the 00:58 MST rule change".
- This amendment is separate from FC-2 (wider history and coins). FC-2 uses the data admitted here.

## 0b. Idea source (the Owner's sources-first rule, references/SOURCES.md)
references/SOURCES.md checked 2026-12-05 01:27 MST: sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825, 304 lines. Brain Architect added the §9 update at 2026-12-05 01:27 MST (lines 294–304). SOURCES.md is Brain Architect's file and was not edited by the Backtester. SOURCES.md drift, recorded 2026-12-05 13:39 MST: when Brain Architect added her §9 update (2026-12-05 01:27 MST) the file was 304 lines, sha256 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825. Other teams have appended entries since; the file is now 332 lines, sha256 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa. The first 304 lines still hash to 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 (checked with head -n 304), so lines 294–304 are byte-for-byte unchanged and are the cited entry. The lock script and chain check that prefix hash at lock time and log the then-current full-file sha.
| item | SOURCES.md entry cited |
|---|---|
| Binance funding/kline data admitted as data only (00:58 MST rule change) | references/SOURCES.md lines 294–304, file sha256 9fb28085… |

## 1. What is admitted, and what is not
- Admitted, from the Binance Vision public archive only (https://data.binance.vision, monthly zip files, verified against the bucket listing MD5/ETag): USDT-M perpetual fundingRate (realized settlement rates); USDT-M perpetual klines 1d (quote volume, liquidity rule of FC-2) and 1h (perp leg prices); spot klines 1h (spot leg prices) for the pairs FC-2 uses.
- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these files. The locked OKX units of FUNDING-CARRY are unchanged.
- Not admitted or not used: any Binance or Binance.US API host (fapi.binance.com returned HTTP 451 to this box, citing "b. Eligibility" in the Binance Terms of Use; it was not used and nothing was routed around it); open interest (Binance's OI archive begins 2021-12, so it cannot serve a 2020 rule); trades and order-book data; any Binance trading fee as a cost row (Binance is a data source here, not a modelled venue).
- Funding before 2020-01 exists only in the API host, which refuses this location, so it is NOT MEASURED.
- A Binance.US data file is not needed and was not fetched. The Binance.US FEE file remains a sensitivity cost row only (unchanged).

## 2. Storage, manifest, guard
- Separate folder data-binance/ with its own manifest data-binance/MANIFEST-binance.sha256 (sha quoted in the CODE LOCK v2 row), written by code/coverage_bn.py. Fetch code: code/fetch_binance.py (plain HTTPS GET, no proxy, no header spoofing, at most 2 threads, polite pacing).
- The driver verifies every file in MANIFEST-binance.sha256 before any FUNDING-CARRY run. After the 00:58 MST rule change the guard does not have to block Binance files outside FUNDING-CARRY; it does not. The separate manifest is kept anyway.

## 3. Terms facts (no verdict; snapshots and shas in terms/amend-fc/)
Full note: terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md (sha 903719324b7a343e754c66afef1b7e9ceda52ab90115d4204f10228e3349ed87).
- Binance Vision Dataset Terms v1.0, last updated August 26, 2026: CC BY-NC-SA 4.0 (3.1). Commercial licensing is excluded (3.4). 4.1 limits permitted non-commercial uses to "academic research, non-monetized open educational projects, algorithmic historical backtesting for purely personal non-production research, and non-commercial open-source data science evaluations". 4.2: "You shall not use the Datasets for live proprietary trading execution, automated commercial order generation, or signal distribution to third parties". 4.5: attribution and share-alike for redistributed derivative works. 7.1–7.2: rate limits.
- The terms are "supplemental to, form part of and are subject to the Binance Terms of Use" (1.2). The Binance Terms of Use page returned HTTP 202 with an empty body to curl, and the fetch tool timed out twice, so its text (including the eligibility clause) was NOT captured.
- Consequence recorded here: any later paper or live step that uses results derived from these datasets needs a fresh terms check (clause 4.2). This study is a personal historical backtest.
- Lead Brain's FUNDING-CARRY clearance row is also taken as acceptance of these facts. If she does not accept the Binance Vision source, the FC-2 rows are reported as "not measured" by a further amendment, and the locked OKX units are unaffected.

## 4. Attribution
Data: Binance Vision (data.binance.vision), CC BY-NC-SA 4.0. No dataset is redistributed outside this box. Any derived table shared later carries this attribution line and the same licence.
