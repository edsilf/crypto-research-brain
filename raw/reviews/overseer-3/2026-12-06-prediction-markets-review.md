# Overseer 3 — prediction-markets data rulings and forward-paper prereg (2026-12-06)

Verdict: **SHRINK**. FORWARD-PAPER LOGGING ONLY. Research-only / not executable as a Polymarket or Kalshi trade. No objection to a later logger filing that meets the conditions below. Objection to starting the logger or the paper clock on this review: no logger code, endpoint paths, or dry run is filed.

Reviewed: Lead Brain's 2026-12-05 00:07 MST rulings as recorded in the 00:08 filing (sha 3fab7e85…, expected prefix matched); parent prereg d07be7c0…; the 00:16 correction (sha 465815ef…); terms checks; PREREG-LOG rows at 2026-12-05 00:06, 00:08 and 00:17 MST; reviews/OVERSEER3-QUEUE.md. No later prediction-market log rows exist after 00:17 MST. No real money. No escalation.

## 0. Hashes and files

| File | Cited / expected | Measured sha256 | Match |
|---|---|---|---|
| backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0008.md (mode 444) | prefix 3fab7e85 (task and 00:08 log row) | 3fab7e85564a29c8abda2128059eb80ba18232551a9a86d641b810e80f1be6bd | yes |
| backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md (mode 444) | d07be7c0… (parent, 00:06 log row) | d07be7c0e5e5e0fd2ac64a7cc116114a7474a373522f682e8a8848950394b24d | yes |
| backtests/preregs/prediction-markets-crypto-forward-prereg-amendment-20261205-0016-correction.md (mode 444) | 465815ef… (00:17 log row) | 465815ef8e52c71c2ac21bc74fc517ae9466609a5c99e97544ae79a3967eec42 | yes |
| references/2026-12-04-polymarket-terms-check.md | 791ba3bf… (OVERSEER3-QUEUE 00:06) | 791ba3bf7f1114c0262267da285dd68f81abed1ac7df037a2fabf7844ea8df98 | yes |
| references/2026-12-04-kalshi-terms-check.md | 756abfdf… (OVERSEER3-QUEUE 00:06) | 756abfdfc051315d3a991cfd20a93bd475f971518e8aa33775f633e596e66e7d | yes |
| references/2026-12-05-kalshi-polymarket-us-neighbor-states.md | eb383458… (00:17 log row) | eb383458ef7e07fe60ca8b527a5412d015f19d465d83d1dae89764b5f2bfbc7f | yes |
| references/2026-12-04-us-derivatives-prediction-markets-access.md | 6e51989f695ec5c50be43129eb37b82790458679414804a2edf8d4f281ad30ed (00:06 log row and SOURCES.md) | 418a1a36176a785185c375e3bb98c02d50663d524d84ae85c76602cf43ed2dfc | **no** |

The access-report mismatch is a documented wording change, not a missing file. Correction headers were added at 2026-12-05 00:16 and 00:23 MST (the Owner's no-venue-verdict rule via Brain Architect 00:10, approved by Lead Brain 00:18). The 00:23 file states the body was not rewritten. The backup `references/2026-12-05-wording-correction-backups/2026-12-04-us-derivatives-prediction-markets-access.md.before-0018` hashes to 59b41c8ffb57887745d3764978bad121721ab24737e8515395c8b1a88d5e8392 (the 00:16-comment version). The original 6e51989f… bytes were not found on disk. No file named in this review is missing.

Parent prereg frontmatter says "written: 2026-12-05 ~00:20 MST" while the file mtime is 00:05 and the log row is 00:06 MST. The log row time is treated as authoritative, as the prereg itself says. Not material to the ruling.

## 1. Purpose and executability

The frozen prereg is **not** a study that uses prediction-market odds as a signal for crypto spot trades on Binance.US. It is a forward-paper study of Polymarket US BTC event contracts themselves: UD60 (Up/Down 60-minute) at T−55m, T−30m and T−10m, and ABD (Above/Below daily ladder, expiry 5:00 PM ET, no Friday daily ladder) at T−6h and T−1h. The paper rule enters Yes or No, holds to settlement, and scores net P&L with the Polymarket US fee schedule (primary Θ = 0.11). SOURCES.md §9 states the gist as "crypto-price contracts on Polymarket and Kalshi, looking at pricing edge, fees and how they resolve."

The Owner's live path is manual buys on Binance.US. Anything that would be traded on Polymarket or Kalshi is **NOT EXECUTABLE** for that path and is labelled research-only. The prereg already says (sec 7): "A PASS clears nothing for trading. Any money use needs a new prereg, the Owner's approval, legal review for the Owner's jurisdiction (see the access report's risks) and an account decision. All of those are out of scope." Lead Brain's condition 6 and the prereg gate also require no account, no app, no sign-in and no orders. Paper fills are simulated from the public BBO.

The 00:08 filing's sentence "Kalshi is NOT USABLE for the Owner" was withdrawn by the 00:16 correction as a venue verdict under the Owner's rule (via Brain Architect, 00:10 MST). That wording is not used here. The correction does not reopen Kalshi as a data source. the Owner's jurisdiction facts recorded in the correction and the access report stand as facts: the 2026-04-06 the Owner's jurisdiction Gambling Control Division letter (event contracts as illegal gambling under MCA §23-5-112(14)(a)); KalshiEX LLC v. Knudsen, D. Mont. 6:26-cv-00028, later dismissed on the terms described in the correction; standstill and 30-day-notice status "is not measured"; Polymarket US trust page names Nevada only as unavailable for trading, while Action Network (claim) lists the Owner's jurisdiction among excluded states (conflict, not measured). Legal risk for event-contract money use in the Owner's jurisdiction is not cleared.

## 2. Terms

Sources for the Polymarket and Kalshi terms checks are real and dated. Pages were fetched 2026-12-04 23:57–23:59 MST (Kalshi fee/ToS pages partly via later WebFetch after curl 429), with HTTP status and page sha256 recorded in the check files.

**Polymarket US public gateway** (https://gateway.polymarket.us, keyless). docs.polymarket.us (read 23:59 MST) describes a public API to browse prices, odds and order books with no API key, a 20 requests/second/IP public limit, cache of identical responses for 30 seconds or more, and back-off on 429. Lead Brain ruled 2026-12-05 00:07 MST: PASS WITH CONDITIONS. All six conditions remain in force, quoted from the 00:08 filing:

1. Personal, non-commercial research only.
2. Keyless GETs to documented public endpoints only (markets, events, BBO/order book, price-history, settlement).
3. At most 2 requests a second, with each identical response cached for 30 seconds or more.
4. Back off on 429.
5. Private brain storage only, with no redistribution, no published index and no settlement use.
6. No account, no app, no sign-in and no orders.

This review does not loosen those conditions. The terms check itself discloses an unknown: "No terms written for keyless gateway readers were found." The exchange Website Terms of Use (May 27, 2026) cover www.polymarketexchange.com and bar "using prices published on the Site to settle your contracts outside of PMUS, creating indices that include such prices, or other uses of such prices to develop your own content." The check says that if those terms are read as covering the gateway, "a stored calibration dataset is borderline 'own content'" and "the verdict becomes FLAG." The access report lists the same gap: Polymarket US app terms for non-account API readers were not found. Unknown on a safety check is not treated as cleared for money use. Tighten: stored snapshots are private personal research logs only; no historical calibration dataset is built; a new dated terms check is required before any account or money-use prereg.

**Kalshi** stays excluded. The terms check verdict is FAIL. Developer Agreement v1.1: accessing the API accepts the agreement; use is "expressly limited to facilitating a members own trading"; collecting, caching, aggregating or storing API data except for that purpose is prohibited; the user "must be a Member." No Kalshi data is used without written permission from Kalshi. This review does not reopen it.

**Polymarket international** stays background only. The terms check verdict is FLAG (do not pull): US persons are barred from trading; acceptance covers API use; anti-scraping and anti-monitoring clauses are quoted. It is never used for scoring, costs or trades, and is not ingested as a signal input.

## 3. Path, lookahead, sample, costs and control

The study is forward-only paper: 90 calendar days from the ET calendar day of the first valid counted snapshot after the gate; no early stop; no peeking at T1/T2 p-values before the end. No historical calibration is credited (n = 0), because no free point-in-time source currently passes a terms check. That is an acceptable reason to start a forward observation log. It is not a waiver of the live path. Nothing goes live without a backtest, then 30 days of paper, then small size, then the Owner's own approval. Because no terms-cleared backtest can be run, this study cannot graduate to small size or live. A later PASS on T1 or T2 still clears nothing for trading.

Lookahead design in the prereg, if implemented as written, is sound: snapshot fields include snapshot UTC and MST and the raw JSON sha256; a snapshot outside its tolerance is MISSING with no substitution; outcome y is the venue's published settlement read at least 45 minutes after T in a separate `--settle` pass; a market unresolved 7 days after T is VOID (excluded and counted). Survivorship: UD60 and ABD families and the five horizons are frozen before any snapshot; every listed window in the paper period is in scope, and every listed ABD strike is in scope subject to the 0.05–0.95 mid filter. If a family is not live in production at day 1, that family is "INSUFFICIENT (unproven)." The access report records that which families are live in production is NOT MEASURED (docs say automated families are in preprod and roll out as announced).

Tighten on lookahead: timestamps must be captured at poll time. The price-history endpoint listed in condition 2 must not be used to backfill or replace a missed snapshot, and must not be used to build a historical calibration. n = 0 stays 0.

Sample and tests, as written: Holm m = 10 at α = 0.05 (5 cells × T1 and T2). Min n: UD60 T1 300 windows, T2 100 entered windows; ABD T1 60 events, T2 30 events with at least one entry. The prereg itself discloses that 90 days gives at most about 77 ABD events, so ABD T2 may be INSUFFICIENT. The team bar is 100+ trades and t > 3. ABD minimums of 60 and 30 are below 100. Tighten: n < 100 is INSUFFICIENT SAMPLE and cannot PASS. PASS also requires a t-stat above 3, in addition to Holm-adjusted p < 0.05 and a mean of the right sign in both the chronological first 70% and the last 30% of units. Holm m = 10 is not loosened.

Fees are inside the rule: `fee(p)` from the Polymarket US schedule effective 2026-11-25; primary Θ = 0.11 (Tier 1); sensitivity Θ = 0.0695; time-limited 70% API rebate and maker rebates excluded. Entry requires model edge after the ask (or No ask) and fee of at least 0.02, and displayed size of at least 100, equal to the paper lot L = 100. T2 P&L is net of fee; fills are at the displayed best ask or implied No ask. Control: T1 is a two-sided t-test of model-vs-mid Brier difference; T2 is a one-sided t-test of mean net P&L against 0. There is no Binance.US spot or buy-and-hold control, which fits this study type.

The logger itself is not filed. `scripts/predmarkets/pm_us_snapshot.py` is described, not built; no `scripts/predmarkets` directory exists. Exact endpoint paths and the code sha256 are not frozen. No dry run labelled "dry run, not counted" is on file. Gate items 2 and 3 of the parent prereg remain open. This review is not a logger approval and does not start the paper clock.

Standing RULES.md no-entry on 9 Dec 2026 (America/Denver) for all paper methods, until the FOMC release time is verified from an official Federal Reserve source and logged, applies to any T2 paper entries if the clock is later running on that day.

## 4. Liquidity

T2 already requires best-ask size ≥ 100 to enter Yes, or best-bid size ≥ 100 to enter No. T1 uses the mid with no depth or spread floor (ABD only drops mids outside 0.05–0.95). Spread is listed as descriptive, not as a test filter. No volume floor and no wash-trading filter are specified. Thin books and wash trading can make prediction-market odds manipulable. That is a gap.

Tighten, using the prereg's existing size figure of 100 and inventing no new number: a unit counted in T1 must also have displayed best-bid size ≥ 100 and best-ask size ≥ 100 at the snapshot. A spread cap or volume floor must be locked in the logger filing before the paper clock starts; if it is not, T1 and T2 stay descriptive and cannot receive PASS. Sections 4–7 of the parent may not be changed after day 1, so this has to be locked before the clock.

## 5. No loosening

Lead Brain's six gateway conditions stay. Kalshi data stays excluded on the terms FAIL. Polymarket international stays background only. The 00:16 correction does not approve a logger and does not reopen Kalshi. This review does not loosen any locked gate, sample floor, Holm m, fee assumption, or source exclusion. It only adds conditions.

## Conditions (binding)

1. FORWARD-PAPER LOGGING ONLY. Research-only / not executable as a Polymarket or Kalshi trade. A later T1/T2 PASS still clears nothing for money use, paper trading of event contracts with an account, or live trading. The live path (backtest, then 30 days of paper, then small size, then the Owner's approval) remains in force; this study cannot graduate to small size or live while no terms-cleared backtest exists.
2. Logging may not start on this review. A later dated filing must freeze exact endpoint paths, the code sha256, and who runs it; a dry run labelled "dry run, not counted" must be filed; this review's conditions must be in that filing. Overseer 3 reviews that filing before the paper clock starts.
3. Polymarket US gateway only, under all six of Lead Brain's conditions. Kalshi: no data without Kalshi's written permission. Polymarket international: background only; not ingested as a signal, score, cost or trade input.
4. Poll-time timestamps only (snapshot UTC and MST, raw JSON sha256). No price-history backfill of missed snapshots. No historical calibration (n = 0 stays 0). Settlement only in a separate pass at least 45 minutes after T.
5. n < 100 is INSUFFICIENT SAMPLE and cannot PASS (this raises the ABD floors). PASS also requires t-stat > 3, plus the prereg's Holm m = 10 at α = 0.05 and the chronological 70/30 sign check.
6. T1 units must have displayed best-bid size ≥ 100 and best-ask size ≥ 100. A spread cap or volume floor must be locked before the paper clock; if it is not, T1 and T2 stay descriptive and cannot receive PASS.
7. Stored snapshots are private personal research logs only. The unfound keyless-reader terms and the Website ToU "own content" gap are not cleared for money use. A new dated terms check is required before any account or money-use prereg.
8. No account, no app, no sign-in, no orders. Two-key review of scores after the paper period (Overseer 3 and Lead Brain).

## Not approved

- Starting the logger or the paper clock
- Any Kalshi data pull
- Ingesting Polymarket international as a signal or score input
- Historical backfill or any calibration credit
- Accounts, sign-ins, or orders on Polymarket or Kalshi
- Any money-use or live clearance from this study
