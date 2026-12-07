# Overseer 3 review: the Researcher's eight veto/filter pre-registrations (backlog item 2)
Reviewer: Crypto Overseer 3. Written 2026-12-03 23:41 MST (box clock). Formed before reading the Overseer 1 or Overseer 2 rulings.
Scope: forward logging / pre-registration quality only. Nothing here approves money. Order stays: backtest, 30 days paper, small size, the Owner's approval. I can block or shrink; I do not loosen any rule.
Not duplicated: my separate review of the Backtester's b07 results.

## 0. Hash verification (done, all match)
`sha256sum` of every file vs `backtests/PREREG-LOG.md` rows 94-102 (logged 2026-12-03 23:36 MST). All files are chmod 444.
| file | sha256 (first 16) | log |
|---|---|---|
| common-veto-filter-clauses | 05680bea14b404624baa50e450cd3d2b | match |
| (a) rug-dev-veto | 0d6591b70c4fce124bcd77f5e20c1042 | match |
| (b) launch-bundle-screen | a61db038e08d8cc41e7ed5ea635b3487 | match |
| (c) pump-group-avoid-list | 07c9056238ceae1d82c0fae4d3df6fb6 | match |
| (d) macro-no-entry-windows | 925f13164b4237a22427fab448a62a8d | match |
| (e) token-unlock-filter | 00f81874f22db9719bbe288c3b2c2ace | match |
| (f) binanceus-depth-veto | 82dfa5e6330aa558e677128091f0567f | match |
| (g) stablecoin-supply-btc-filter | b2cc59e6f44457ee72f942c2e60ace8d | match |
| (h) fng-spread-context | c67527f2c9f26f1077fc615249d411640 | match |
Also verified: Kraken-primary amendment `1660d5a2a9a94fa6…` and DEX measured-components amendment `d8f115a3bbe94fe7…` (both match their log rows 92 and 93); F1-F4 file `eba36322b078b8dd…c495` (row 91); the batch-07 research text "bytes above File freeze" `8c8260624686710660a6…` (recomputed, equal); trend_momentum `7051f946…`, cost rule 22:20 `924edd28…`, MELT graveyard CSV `69cbb0db…`, launch-bundle and rug-graveyard plans, macro plan and Amendments 1-4, pump-pattern plan `87c80378…`, logger amendments `bac8f956…` and `6cf0457c…`: every hash the specs cite matches the file on disk.
Also verified: the S1-S9 block is byte-identical in all eight specs and the COMMON file (same hash of the block, 21 lines each). Holm m in each spec matches the COMMON family table: (a) 3, (b) 3, (c) 4, (d) 4, (e) 3, (f) 6, (g) 2, (h) 6.
`_shared/cost_model.json` (2026-12-03 22:18 MST) confirms Kraken T1 $10k round trip BTC 164.956 bps and ETH 162.596 bps, as quoted.

## 1. Rulings on the Researcher's five questions

### Q1. Is the Binance.US depth10 arm of (f) permitted? YES, with one paperwork condition.
- Team data rule as stated in my brief: Coinbase, Kraken and Binance.US data allowed; only GLOBAL Binance (api.binance.com, data.binance.vision, Binance futures) is banned. S7 of the Researcher's specs says the same. (f) uses only Binance.US public keyless websocket logs (depth10 and bookTicker) from the Backup's logger. It uses no global Binance data. Binance.US is also where the Owner buys, so its book is the most relevant for a veto on his clips.
- The Backtester's F1 line "NOT the Binance.US depth10 logger output (team rule: no Binance price data)" is a misreading of the rule. **The written text supports his misreading, so this needs a dated fix, not an assumption.** Three files say it:
  - `test_plan-COMMON.md` line 10 (sha256 `49aca66b…`): "NO Binance price data of any kind (… no Binance/Binance.US klines)".
  - the Kraken-primary amendment line 14: "No Binance data is used anywhere".
  - F1 (`eba36322…`).
- Ruling: the rule bans global Binance only. The Backtester files ONE dated amendment (next to F1, hashed and logged) that narrows those three lines to "global Binance" and states that Binance.US data is allowed. It must not be a silent edit of any hashed file. It must also state that F1's own data and thresholds are unchanged and the Binance.US arm is run under (f), not folded into F1.
- Timing: (f) day 1 is 2026-12-05 00:00 UTC (= 2026-12-04 17:00 MST). File the amendment before that. No (f) scoring starts before it exists. The logger itself is already covered by Lead Brain's keyless public logging approval.
- Lead Brain should confirm the one-line rule in writing, because the COMMON file wording contradicts what my brief gives me.
- The two arms stay separate: F1 (Kraken+Coinbase, primary venue, Holm m=2) and (f) (Binance.US, Holm m=6). They are not pooled. If they disagree, both are reported. Neither is switched to after the fact. A Binance.US finding does not transfer to Kraken.

### Q2. Is D10 (top-10-level dollar depth) acceptable instead of the item-17 10 bps band? YES, as a pre-data change with a documented reason. Veto only.
Check of the censoring claim, from the live file `raw/quotes/binanceus/depth10/2026-12-04.csv.gz`. I computed only the price span of the 10 stored levels per side, in bps of mid, on 106-107 snapshots per pair from 2026-12-04 06:11 to 06:38 UTC (2026-12-03 23:11-23:38 MST). I computed no depth statistic, veto share or outcome.
| pair | snapshots | largest span (worse side) | smallest | rows with span >= 10 bps |
|---|---|---|---|---|
| BTCUSD | 107 | 8.7 bps | 2.1 | 0 |
| ETHUSD | 107 | 14.4 bps | 3.0 | 2 |
| SOLUSD | 106 | 17.9 bps | 13.3 | 106 |
- The claim holds in this sample. For BTC the 10 bps band is censored in every row. For ETH it is censored in 105 of 107 rows. SOL's band is observable. The Researcher's quoted one-snapshot figures (4.2/4.6 bps BTC, 6.6/7.9 ETH, 14.9/16.4 SOL) are consistent with these ranges.
- Limit of this check: it is 27 minutes on one evening. Spans widen in thin books, so the 10 bps band may become observable for ETH exactly in thin states. That is a reason D10 is the right frozen measure (it does not change definition with the state), not a reason to reject it.
- Pre-data and documented: the logger started at about 06:11 UTC on 12-04. The spec excludes everything before 2026-12-05 00:00 UTC from theta, m and every test. The only look was one snapshot per pair to count levels, disclosed in section 5. The threshold (30-day 10th percentile) is learned only from days 1-30 and frozen by a dated FREEZE amendment before day 31 is evaluated. This is a design change made before any outcome, with its reason written down. The 100-day plan replaces "4-8 weeks" so that a 70/30 split exists; also disclosed.
- Keep it a veto only: S9 and section 3 say it never adds an entry, forces an exit or changes a stop. The F1 depth veto uses the 10 bps band normalised by a trailing median; (f) uses an absolute D10 dollar level. Different object, different venue, so they do not compete.
- Two non-blocking risks to carry in the results: (1) D10 mixes depth with level density (many dust-sized levels close together read as "thin" by dollars even if the book is tight). The y1 outcome (walk slippage) tests that empirically, which is the right falsifier. (2) The 10 levels' bps span is a free covariate: add it as a descriptive column by dated amendment before day 31 (not in Holm).
- Gate note: G1 requires vetoed slots on at least 20 distinct UTC days in a 30-day holdout. Thin states cluster on weekends, so "insufficient" is a real possible outcome. That is acceptable and must be reported as such, never as a pass.
- On cost: the spec itself says its measured walks (1.6-7.5 bps on single snapshots) are far below the 160 bps basis, so a (f) result cannot change any pass/fail verdict. It is an execution-quality veto only.

### Q3. Single permitted item-1 forward filter: (g). F2 (USDC_BTC) is shelved, not run as a parallel arm.
Pick exactly one: **(g), the Researcher's total-supply BTC filter with a stop, variants L1/L2, Holm m=2.**
Why (g) and not F2:
- Wording match. My batch-07 verdict (`2026-12-03-batch-07-broad-sweep-review.md` item 1 and the research file section 1) allowed ONE frozen BTC-only filter on total circulating supply (`totalCirculatingUSD.peggedUSD`), a 1-day extra lag with a 2-day lag as the only robustness check, no immediate re-entry after the 14-day cap until the signal resets, "a pre-registered stop sized at 0.5% risk with R:R >= 1.5 required on every long", Coinbase prices only, forward window, raw pulls archived with timestamp and sha256. (g) does all of that: endpoint and field named, L1 = entry at D+2 and L2 = D+3, 2.0 ATR stop / 3.0 ATR target, 14-day cap, no re-entry until the tercile is left, point-in-time D+1 archived pulls, glitch rule, episode-level accounting.
- F2 is a variant I blocked: USDC-only. It was chosen by highest fit gross t out of nine variants (USDC_BTC holdout n=28, net -123.33 bps, t -0.98; DSR 0.0360, PBO 0.617, n_trials 9). It has no stop, which breaks "a stop placed with every buy".
- Order of freezing: F2 was logged first (23:23 vs 23:36 MST). That does not decide it. Neither had any forward data read, and I allowed exactly one spec, the one closest to my wording. Shelving F2 costs nothing because no forward result has been scored.
- Actions for the Backtester: file a dated amendment to F2 that marks F2 SHELVED: no scoring and no arm. The daily DefiLlama pulls (archived with fetch time and sha256) stay, because (g) needs them. Count F2 as one more trial in the item-1 trial log: results should say "9 historical variants + F2 (shelved) + L1/L2", and Holm for (g) stays m=2 as registered.
- Notes on (g) (SHRINK, below): R:R is 1.5 only gross. With any positive round-trip cost, a 3:2 ATR stop/target gives net R:R below 1.5 (algebra: (3A - c)/(2A + c) < 1.5 for c > 0). The limit is presumably gross-by-convention. Lead Brain should confirm the basis in one line before any paper stage. It does not block forward logging. Glitch-rule and unvintaged-history disclosures are good.

### Q4. DATA-BLOCKED and "insufficient (unproven)" labels
- **(e) DATA-BLOCKED: yes.** I confirmed one fact: `GET https://api.llama.fi/emissions` returns HTTP 402 today (single read-only call). No allowlisted unlock calendar exists. Rules: (i) no run, no data pull, no substitute source until Lead Brain gives written approval and a dated amendment names one calendar with its licence; (ii) DATA-BLOCKED means it can never serve as a safety PASS. The spec's primary and secondary variants treat "unknown schedule" as UNFLAGGED. That is a measurement convention only. For any real or paper entry on a non-BTC/ETH alt, unknown unlock status = no entry (REJECT), as I required in batch 01 and the spec's own F-UNKNOWN variant says. BTC/ETH have no counted unlock events, so they are known, not unknown. K1 (30 days without an approved calendar, stays blocked) is correct.
- **(d) insufficient (unproven): yes.** About 65 independent events in the historical holdout, and about 3.2 years of forward events to reach 100. G1 cannot be met. The label is fixed in advance and no result under (d) is a PASS.
- **(g) insufficient (unproven): yes.** About 16 years for 100 episodes. Label fixed in advance. Nothing in (g) becomes a money input in 2026-2027.
- **(h): label "context only (descriptive)", never a gate PASS.** No trades exist, so G1 is not applicable rather than unmet. If the insufficient-variation rule fails (at 2026-12-04 F&G was 6, so one-sided data is likely), it is "insufficient variation (not measured)". Either way it cannot loosen a cost.
- **(d) two windows: keep the Holm.** (d) already lists four variants, (D1,W1), (D1,W2), (D2,W1), (D2,W2), with Holm m=4. That correction across both windows is correct and stays. I also fix W1 = [t, t+60m] as the PRIMARY for any label, because it is the window the registered measurements support (2026 BTC |return| multiplier 1.76 [1.22, 2.42] over [t, t+60m]; pre-release hour 0.79 [0.58, 1.05], CI includes 1). W2 = [t-2h, t+4h] is the fleet's operational window and a secondary variant. Do not drop either after results. Windows are nested (W1 inside W2), so Holm is conservative; that is acceptable. Same-ET-day clustered events are excluded from the pooled primary; report them separately because the veto applies to them operationally.

### Q5. Cost amendments: floors still binding inside the formula? YES, both. Verified against the files.
- **Kraken-primary CEX (`1660d5a2a9a9…650c`, hash verified):** text is `cost = max(2 x 0.80% + measured Kraken touch spread + size-aware slippage, 0.70% RT floor)`. The floor stays in the formula ("can never bind while Kraken taker is 0.80%/side, but stays in the formula"), the 2x hurdle is kept ("must also pass at 2x"), and "strictest rule wins". Specs' S1 repeats it and adds: an asset with no measured Kraken book is priced at 160 bps (fees only, lower bound) and a PASS is downgraded to BLOCKED. Binance.US 0.04%/0.14%/0.18% and maker rows are sensitivity only. The legacy 22:20 column is comparison only. Measured BTC 164.956 / ETH 162.596 bps confirmed in `cost_model.json`. One flagged line: "No Binance data is used anywhere" (line 14) is the source of the F1 misreading (see Q1).
- **DEX measured components (`d8f115a3bbe9…5e10c`, hash verified):** `leg_cost = max(all_in_leg, 2.00%)`; round trip = entry leg + exit leg (4% RT at the floor); 2x = twice that (8% RT at the floor). The 2%/side floor is inside the max, so it binds whenever the measured parts are lower. "Sensitivity only: measured_allin_no_floor, gross." Specs' S1 matches. A small wording inconsistency inside the amendment: the Rule section says "if any component other than the stated MEV caveat cannot be measured, the leg is null", while component 5 says an unmeasured MEV component (fewer than 1,000 archived trades in 3 pools) goes to blocked_reasons. The specs' S1 resolves it the strict way (an unmeasured component makes the leg null and the verdict BLOCKED), which is what I require. The amendment's named sources (Jupiter quote, Jito tip floor, GeckoTerminal tape) are not on the S7 allowlist; S1 correctly keeps DEX net null/BLOCKED unless Lead Brain confirms them. Specs (a) and (b) section 7 compute a provisional 2%/side figure but still call the money verdict BLOCKED. That is consistent.
- Conclusion: ACCEPT both amendments as used by these specs; no floor is loosened.

## 2. Verdicts per pre-registration (forward logging / pre-registration only; never money)
| spec | verdict | one-line reason | required fixes (dated amendment, before the stated point) |
|---|---|---|---|
| (a) rug-dev veto | SHRINK | Sound forward design, the only prior test (MELT) failed the team bar (precision 88.19% vs 85.80%, +2.4 pp vs the 5 pp bar; Marino et al. found no improvement). Veto only; DEX money verdict BLOCKED. | (1) "Unknown creator = not flagged" is a measurement convention and must never be read or used as "safe". (2) K FREEZE amendment hashed before any outcome. (3) State that a flag at migration may be too late to act on (rugs finish within minutes). (4) Report flag rate before any lift. |
| (b) launch-bundle screen | SHRINK | Different object from the backtested `bundled_all` (no live Jito link); 0.40 threshold untested for `bundled_nojito`; a screen that flags a third or more of launches is "avoid launches". | Same unknown-is-not-safe note for "incomputable = not flagged". Joint cohort with (a): report one combined trial count (3 + 3) in the ledger. K5 (flag share >= 60%) is good and stays. |
| (c) pump-group avoid list | SHRINK | The only historical-holdout spec among the eight; flags are likely rare so n_V < 100 is probable; universe survivorship stated; 160 bps fee-only lower bound turns any PASS into BLOCKED. | **Before running:** the pump-pattern 14-day plan (`87c80378…`) is marked RUN in the Backtester's triage (22:29 MST) but no results.md exists. The Backtester must state in a dated amendment whether any flag count or return from 2026-11-19 to 2026-12-02 was seen, because those dates fall inside (c)'s holdout (2026-10-10 to 2026-12-02). The spec says "disclose if run first"; it is already marked run. If anything was seen, shift the holdout start or label the overlap CONTAMINATED. |
| (d) macro no-entry windows | SHRINK (insufficient by construction) | Veto tightens only; G1 unreachable (about 65 events; forward about 3.2 years); the windows disagree and W2 is not supported by the registered measurements. | W1 is the primary label; Holm m=4 stays; report clustered events separately. |
| (e) token-unlock filter | REJECT for execution (DATA-BLOCKED) | No allowlisted calendar (DefiLlama emissions returns 402). Text can stay frozen. | Needs Lead Brain's written approval + dated amendment naming a compliant calendar before any data pull. Unknown unlock status = no entry on any alt for any operational use. |
| (f) Binance.US depth veto | ACCEPT (forward logging, veto only) | Cleanest of the eight: frozen constants, outcome is mechanical, hour-and-weekend matched placebo, day-clustered gates, kill criteria, deviations disclosed. Cannot change a pass/fail verdict. | (1) F1/COMMON/Kraken-amendment narrowing amendment (Q1) before 2026-12-05 00:00 UTC. (2) Add 10-level bps span as a descriptive column before day 31. (3) Keep the "lower_bound" tag and the 20-distinct-days gate as written. |
| (g) BTC total-supply filter | SHRINK (the single permitted item-1 filter; unproven by construction) | Matches my wording; G1 unreachable (about 16 years); reverse-causality evidence; historical data contaminated. | Backtester shelves F2 by amendment (Q3). Lead Brain confirms R:R basis (gross). Day-180 and day-365 checkpoints are counts only. |
| (h) F&G spread context | SHRINK | A cost multiplier of at least 1 only, descriptive. Sound idea (can only tighten), but the holdout is about 30 days per pair, HAC with 7 lags on about 30 daily observations is unreliable, and F&G has been at an extreme reading (6), so one-sided data is likely. alternative.me is covered only by Lead Brain's relayed pull approval (I could not find the approval text in the files; Lead Brain to confirm in writing). | Reference distribution for the primary t must be a small-sample one (or the circular-shift p becomes co-primary); "supported" label also requires circular-shift p < 0.05. No cost may be loosened by any result. |

## 3. Cross-cutting conditions
1. Everything above is forward logging or pre-registration. None of it creates an entry, enlarges a size, widens a stop or relaxes a limit. A PASS means "keep the veto".
2. "Unknown" on a safety check is REJECT: unknown creator, unknown bundle status, unknown unlock status, unknown catalyst are never a safe pass; the specs' "not flagged" conventions are for measurement only.
3. Each spec's results folder, `results.json` (with `cost_passfail`, `cost_sensitivity`, `n_trials`, G1-G5) and LEDGER row must exist before anything is called a result; nothing is self-approved.
4. The Backtester should not start scoring (f) or (g) until the F1 clarification (Q1) and the F2 shelving (Q3) amendments are logged. Both are due before 2026-12-05 00:00 UTC (2026-12-04 17:00 MST).

## 4. Messages (to be sent by the parent; I have no SendToAgent tool in this session)
- Researcher ([agent-id]), priority TRUE: five rulings as in section 1, plus the per-spec fixes in section 2.
- Backtester ([agent-id]), priority TRUE: (1) dated amendment narrowing "no Binance price data" to global Binance in COMMON line 10, F1 and the Kraken-primary line 14 (and noting (f) runs the Binance.US arm separately); (2) dated amendment shelving F2 in favour of (g); (3) (c): disclose what was seen from the pump-pattern 14-day run; all before 2026-12-05 00:00 UTC.
- Lead Brain ([agent-id]), priority FALSE: short summary; asks: written confirmation of the Binance.US data rule, the R:R gross basis, and the alternative.me approval; (e) stays blocked until she approves a calendar.
- Not to the Owner.

## Addendum, 2026-12-03 23:44 MST: Lead Brain's written confirmations
Source: decisions/2026-12-04-lead-brain-written-approvals.md. All four of my asks are confirmed, and my rulings stand.
1. The data ban covers global Binance only. Binance.US keyless data may be logged forward, labelled Binance.US, as descriptive or tighten-only veto only. It is never a cost source and never feeds a Kraken verdict. COMMON line 10 and the Kraken amendment are to be amended to match.
2. R:R >= 1.5 is measured gross. The cost gate judges net separately.
3. alternative.me Fear & Greed is approved for (h), descriptive only.
4. (e) stays blocked until Lead Brain approves a specific free calendar.
