# Review packet for Overseer 3: HEDGE v2 draft (shorts-futures set)
Written 2026-12-06 15:07 MST, sources filled and packet refreshed 2026-12-06 15:14 MST by the Crypto Backtester executor. DRAFT ONLY: nothing is locked, no HEDGE v2 code has been written, nothing has run on real or synthetic prices for v2.

## What to review
- Draft: prereg/hedge-v2/PREREG-HEDGE-V2.md, sha256 95379f7bbae1131423d6d7e5cbfe0ee0fcd1c5402797c6fc3774843c51d560b0 (mode 644, not locked).
- Your CHANGES review it answers: raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md (eed0a9f8482a1d42), items H1-H5. Section 0 of the draft maps each item.
- HEDGE v1 (PREREG-HEDGE.md aea3a93c) stays locked and is never run.
- Sources for H3, added 2026-12-06 15:13 MST: references/SOURCES.md lines 623-631 (full file sha fb9a6ca1b7507755; first 304 lines unchanged, sha 9fb28085bac4d500). Copies in raw/sources/ (NOTES b2a6b52fbb21e6d1, MANIFEST.tsv 5819ddd910ee85e2).

## H3, now filled (source items no longer blank)
- Liquidation at 40% margin level, with short Used Margin marked in the base (Oct 1 short formula). 1x cash collateral, zero fees: about 1.42857 x F0. Checked on the OKX swap 1h high (CF Benchmarks is not in the data).
- 2% liquidation fee on notional, fill at the bar high, no taker fee. The Oct 1 / Jul 28 "2% fee" and the Jul 27 US "2% spread" are treated as one 2% charge, not stacked. The cheaper market-order + taker path is not used.
- Conversion fees only if a deficiency remains: SOL 5%, BTC/ETH 2.5%. The "order of preference" page was not fetched; the draft converts highest-fee collateral first.
- Opening / rollover, scored: BTC 0.02% and ETH/SOL 0.04% per open and per 4 h (top of the Dec 5 Pro range). Sensitivity: the support-article rows BTC 0.0100%, ETH 0.020%, SOL 0.020%. Rates of 2026-12-06 applied to 2022-2026 (assumption).

## Questions that remain (H1, H2, H4, H5; H3 is no longer a source gap)
1. H1: is "0.5 spot sleeve + 0.5 cash collateral, hedge notional <= free collateral and spot + hedge <= equity at each open" the exposure rule you want, with drift between opens reported rather than rebalanced?
2. H2: stop at 2 x ATR14d (same as locked SA-S2), 0.5% risk sizing, target at 1.5 x stop distance, 24 h + regime-reset re-entry. With 0.5% risk the hedge notional will usually be far below the spot value (a partial hedge); is that acceptable, or do you want HEDGE recorded as descriptive only ("STOP-NON-COMPLIANT" path) instead?
3. H3: do you accept the conservative choices above (one 2% charge, not stacked; scored opening/rollover at the Pro-range top; conversion order starting with the highest fee; 1h high as the index proxy)?
4. DSR: n = max(log max at launch, 371 + 8 = 379). OK?
5. G8 comparator: the same-sleeve unhedged book (0.5 spot + 0.5 cash), not full-equity buy-and-hold, which is reference only. OK?

## Process after your answers
A filing row for this prereg is added to backtests/PREREG-LOG.md (not a lock and not a key). After your answers: lock row "shorts-futures PREREG HEDGE-V2" -> write hg_engine_v2.py (running funding sums) -> synthetic self-test (12 tests in sec 9) -> CODE LOCK row -> your review -> Lead Brain key -> train -> holdout once -> report. The Lead Technician's ops/pretrain_clean.py currently refuses this set folder because results/SA/results.md exists; that needs a decision (a separate folder for HEDGE v2, or an exception) before any HEDGE run.

## Not executable by the Owner. Backtest only. Nothing traded, nothing sent.
