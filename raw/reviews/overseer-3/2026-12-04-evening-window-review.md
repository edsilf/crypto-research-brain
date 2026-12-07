# Overseer 3: evening window review (stands in for the missed 7 PM batch)

Written Fri 2026-12-04 ~22:00 MST (America/Denver) by Crypto Overseer 3. Local files and free tools only. No Firecrawl. No messages sent. I ran no real-data outcome (I read finished round-2 results files that the Backtester filed; I did not run any strategy on any price file). I can only ACCEPT / SHRINK / REJECT; nothing here loosens a rule.

## Headline
- PART A, low-fee 1-minute scalping prereg: **CHANGES** (7 numbered changes, section A9). Not approved to run yet. No BLOCK: the data, hashes, splits and engine are sound, and the job is backtest-only. The blockers are a guard that one row can open, no team-floor cost gate for anything the Owner could trade, a holdout bar below our checklist, missing risk labels, and data-hygiene disclosures.
- PART B: R1/R2/R3/R5/R6 landed (accepted); R4 note, DCA stop rule and the memory-gate delay are still open. **Round 2 ran, and every variant failed.** It launched ~7 s before Lead Brain's key was logged (my condition 1 breached by the timestamps, caused by the old one-row guard).
- Escalation: none needed.

---------------------------------------------------------------------------------------------------
# PART A: backtests/2026-12-04-lowfee-scalping/

## A0. Hash and file check (done this session)
| item | result |
|---|---|
| PREREG.md ef2d7ec8...5d43 | match; mode 444; PREREG-LOG row 16:30 |
| AMENDMENT-1 c4f4f849...2b22 | match; 444; log 16:41 |
| AMENDMENT-2 2e7e45fd...8c29 | match; 444; log 16:49 |
| prereg/CODE-HASHES.sha256 233c8f1c...0917 | match; log 16:58 (CODE LOCK) |
| every code file in it (10: engine, selftest, dataio, cost_proxies, run_lowfee, finalize_data, fetch_1m, fetch_funding, after_fetch.sh, scale_timing) | 10/10 OK. **But the files are mode 644, not 444** (change 7) |
| selftest-results.json f3b6c66f...1c58 | match; 35/35 pass (read check by check; synthetic only) |
| COSTS.json d4f5ba8e...145e | match; 444; log 21:36 |
| DATA-QUALITY.md 39655a5a...cd21 | match; 444; log 21:36 |
| MANIFEST.sha256 f8d373d4...569f | match; `sha256sum -c`: 272/272 OK (I re-ran all 272, including the 5-hour partial CSVs) |
| DATA-COMPLETE.json e84d679b...1e76c | match. It is at data/DATA-COMPLETE.json, not the folder top level. complete true, 272 files, none missing |
| PREREG-LOG rows | rows 180-187 all match their files; no results-train/holdout/LOCK exists; all dated BEFORE any outcome |
| COSTS.json computed from train data only | **YES.** cost_proxies.py calls cs_halfspread / roll_halfspread / s_range on slice [0, split_index) only. The pair counts prove it (BTC cs_pairs 3,512,108 and Roll pairs 3,653,956, both below split_index 3,653,958). The splits recompute exactly from the formula (BTC/ETH 2023-12-13 11:18Z; SOL 2025-04-15 01:44Z) |
| run_lowfee.py guard | I ran `python3 code/run_lowfee.py train`: REFUSED (no CLEARED row by Overseer 3 or Lead Brain). No results file was created |

## A1. Venue and data rule (ruling 1): ACCEPT as RESEARCH-ONLY, with a harder label
- Data venue is Coinbase (approved). Costs are Hyperliquid-style (not approved, US-restricted). The prereg already says "RESEARCH ONLY, no trading implication for the Owner", and the run label says "research only (HL terms restrict US users)". It does not yet say there is **no path to paper or live without a new prereg on an approved venue** (Coinbase, Kraken, Binance.US). Add that sentence to the run label and to every verdict line (change 6).
- Shorts and perps do not exist on the Owner's approved spot venues. Only the long side of any pass could ever map to a tradable thing. Report P&L by side (change 4).
- The Owner's approval: recorded in decisions.md (16:22) as relayed by Lead Brain's side. I have not seen the Owner's own message. It is backtest-only, so no escalation. Backtest-only needs no further approval.

## A2. Cost hurdle (ruling 2): the team floor must bind for anything the Owner could trade
**Ruling (tighten only):** two tiers.
1. RESEARCH tier (HL rows): HL_TT_SLIP gate and HL_TT_SLIP_2X robustness stay as the research gate, exactly as registered. They answer "does the X post's idea work at HL fees". A pass here is "RESEARCH-ONLY, HL fee assumption" and nothing else.
2. TRADABLE tier: no result may be labelled a candidate for the Owner, or for any paper step, unless it also passes the team floor on train AND holdout:
   - TEAM_FLOOR: 0.70% RT (0.35% per side) and TEAM_FLOOR_2X: 1.40% RT. This is the CEX floor max(fees + max(spread, impact), 0.70% RT). Binance.US legacy cost (0.02% per leg + measured) is below the floor, so the floor binds.
   - For a Kraken label: KRK_TT (0.80% per side, 1.60% RT) and its 2x (3.20% RT). KRK_TT already exists as a contrast row; make it binding for a Kraken label.
   The HL gate row is 0.111-0.136% RT, six to seven times under the floor. Expect the team-floor tier to fail on every variant; that is the honest answer for the Owner.
3. HL_TT_RANGE (harsh bound: 0.045% + half the median 1m range, 0.149% RT BTC) becomes a SECOND research gate: net > 0 on train and holdout, else the verdict line says "cost-fragile (fails the harsh half-range row)". Your suggestion is accepted.

**Is Corwin-Schultz on 1m Coinbase bars credible?** Not as a measured spread. Findings:
- The BTC Roll estimate 0.0051 vs CS 0.000105 is an artifact, not a real disagreement. Roll's covariance is -2.56e-5, and one bad print explains it: BTC 2017-04-15 23:02 UTC has a bar at $0.06 (the GDAX flash crash) between bars near $1,183 and $900, a 9.89 log-return spike in and out. 9.89^2 / 3.65M pairs = 2.7e-5. With that one bar removed, Roll would be near ETH's (0.0003) and SOL's (0.00008), within about 2x to 3x of CS.
- CS is zero-floored on 39-42% of pairs. The mean of max(S, 0) is biased upward, and 1m bars are discrete and thin. BTC CS half-spread is 1.05 bp, about 100x the real Coinbase BTC touch (one cent on ~$90k). So CS is conservative as a touch spread and is better read as a vol-driven slippage allowance. It is measured on 2017-2023 (illiquid years) and applied to 2023-2026, which is also conservative.
- So CS is an acceptable research cost, and it is NOT what the team floor is. That is why the floor tier is required.

## A3. Holm family and the shuffle skip (ruling 3): complete; skip is unbiased
- m = 126 = 7 signals x 6 exits x 3 coins. The engine loops EXITS (6) x SIGNALS (7) per coin, and `finalize_holm` pads to 126. Complete. Long and short are inside each variant (one test, not two).
- Hidden forks I looked for: cost rows (only HL_TT_SLIP feeds Holm; 2x is a gate, not a second test); coins (all 3 in m); train/holdout (holdout is confirmation of train survivors); report-only slices (no p-values); per-coin m=42 (sensitivity). None adds a test. Amendments 1 and 2 were filed before any outcome (synthetic only), and Amendment 2 raised B to 4,999 so Holm is feasible (0.0002 x 126 = 0.025 < 0.05). One bookkeeping point: add the 126 to the team's cumulative trial count (change 6).
- Shuffle skip does NOT bias the result. p_combined = max(p_random, p_shuffle). When p_random >= 0.05, p_combined >= 0.05 and cannot pass Holm. A skipped cell enters Holm with p_random (a lower bound), which can only shift cells whose true p is above 0.05, and those cannot pass anyway. Every cell that could pass has both controls computed. A single control is never a pass. ACCEPT.
- Other control note: random-entry is not volatility-matched, so pulse variants (c1/c2) are compared with random bars. The test is on mean net, so it is not wrong, but burst bars have wider real spreads than the flat CS allowance. Disclose (change 6).

## A4. Risk limits (ruling 4)
- **R:R:** xB stop 1.0R / target 1.5R = 1.5 gross, meets the minimum (1.5 / 1.0 is exact in floating point). xR: 0.75% / 0.40% = 1.875 (BRACKET xR = (1.0, 1.875), R = 0.004), meets it. The 15-minute cap is a time exit INSIDE the bracket; the stop stays on, so the cap does not remove the stop and does not change R:R. The cap means most trades will end by time with neither level hit; the realised R:R will be below the nominal one. Disclose it.
- **Stop with every buy:** the fixed-time exits x1, x3, x5, x15 have NO stop. They break the rule. Require the label "NON-COMPLIANT SCREEN (no stop)" on every x1/x3/x5/x15 variant and on any pass of one. A pass there could never be a paper candidate without a new prereg that adds a protective stop. Also report the worst trade and the 1st percentile trade for each variant (a no-stop trade can lose the full notional on a bad print).
- **0.5% risk, 1x, 5 positions, 2% daily stop:** the engine runs unit notional, one position per variant per coin, no compounding. 1x and the position count are met. For brackets the risk is the stop distance (0.1%-0.4% of notional, below 0.5%). The **2% daily stop and the 5-position cap across variants are not modelled.** The job is a trade-level economics screen, not a risk-compliant book. Say that in the label, and report the number of days where a variant's loss reaches 2% of unit notional.

## A5. Look-ahead, flat bars, splits, funding, SOL (ruling 5)
- **Fills and look-ahead: no look-ahead found.** Features use bars <= i (prior_max_min and win_mean exclude the current bar where the prereg says so). Signal on the close of bar i, fill at the open of bar i+1. A flat signal bar is suppressed. R for xB uses bars through i. A rolling window with any missing bar gives NaN. The synthetic self-test includes "future bars altered leaves past trades unchanged" for all 42 variants.
- **Zero-volume / flat fill bars:** the engine suppresses a flat SIGNAL bar but allows a flat or zero-volume FILL or EXIT bar (a price at which nothing traded). This is mild after 2020 (BTC zero-volume 0.29% of all bars, ETH 1.14%), but ETH 2017 is 7.6% zero-volume and ETH 2019 2.3%, all inside the train block. Require: per variant, the share of trades with a zero-volume fill or exit bar, and a report-only result excluding them (change 5).
- **Bad prints:** 2017 BTC has a bar at $0.06 (min low 0.06; 1m log-return 9.89). 30 BTC, 51 ETH and 25 SOL 1m close moves exceed 5% (most are real crashes, such as 2017-03-10). One time exit that lands on the $0.06 bar is a -100% or +100% trade, and a handful of such trades exist per variant. They are noise, not a bias, but with hundreds of thousands of trades and tiny net means they can shift a t-statistic. Require a mechanical winsorised sensitivity (per-trade net clipped to +/-5%) and a clean-run condition (change 5). DATA-QUALITY.md says "OHLC-inconsistent 0" and does not mention outliers.
- **Splits are mechanical.** t_split = start + floor(0.70 x (cutoff - start)), floored to the minute; I recomputed BTC/ETH and SOL from the formula and they match COSTS.json. The BTC/ETH instants were in the prereg before any strategy touched real data. Two disclosures: (a) the cutoff is the frozen 2026-12-04 23:00Z, so 70% of the frozen span gives 2023-12-13, not the 2024-01-01 17:00 UTC used by round 2 (70% of the Owner's capped span); the difference is disclosed, mechanical and not outcome-driven, but state it. (b) Block B is a viewed window at the price-path level (round 2, lookback and DCA used hourly and daily prices over the same dates). "No prior 1m outcome has been seen by this job" is true; it is not "unseen". Label it "viewed window".
- **Funding set to 0 before 2023-05-12:** disclosed in PREREG section 7; the primary gate row excludes funding and the FUND row reports the covered share. The covered share by my arithmetic: BTC/ETH train 8.5%, holdout 100%; SOL train 50%, holdout 100%. Funding is tiny (median 0.00125% per hour, at most one hour mark per trade) next to 0.11% RT, so it does not move anything. ACCEPT; print the shares in the report.
- **SOL correlation 0.840 vs Kraken:** I recomputed it: 692 overlapping minutes (11.5 hours of one day). The corr is 0.84 because of a few minutes with 2-3% return mismatches (worst three differences 3.0%, 1.95%, 1.91%). Dropping the worst one gives 0.89, the worst three 0.96. BTC is 0.990 and ETH 0.985. So SOL 1m closes carry venue-specific noise on thin prints, which a mean-reversion rule can mistake for an edge it could not capture. The sample is too short to prove anything either way. Require a "SOL venue-noise caution" label, and that a SOL-only pass is information-only.

## A6. Can 100+ trades and t > 3 be reached? (ruling 6)
- 100+ trades is trivial: the synthetic scale test shows up to 1.2M trades for one variant on 5.2M bars, and the real train block is 3.65M bars (BTC). Underpowering is not the risk here.
- t > 3 is a cost question, not a power question. With tens of thousands of trades the standard error is tiny, so a net edge of a fraction of a basis point would pass t > 3. Anything that survives n, t, Holm, both controls and the holdout is therefore economically small, and a small cost error or a bad-print effect could create or hide it. That is why the team-floor tier and the winsorised/clean sensitivities matter. I expect no variant to pass the team floor.
- The registered holdout bar is t_gate > 2 with no Holm. Our checklist says the holdout needs 100+ trades and t > 3. **Require t_gate > 3** on holdout (n >= 100, mean net > 0, t_gate > 3), for any label above "train-only note" (change 3).

## A7. Is the guard sound? (ruling 7): NO
- run_lowfee.py: `cleared(who)` accepts ANY row after the CODE LOCK that contains "lowfee-scalping clearance", "CLEARED" and the name in upper-case anywhere in the row. I confirmed in code: **one row that names both OVERSEER 3 and Lead Brain satisfies both keys** (a clearance row of mine that mentioned the other key by name would have opened both). The match is on the whole row, not a column; it does not tie the row to the PREREG/amendment/code hashes; "UNCLEARED" contains "CLEARED".
- It does not verify MANIFEST.sha256 at run time (only DATA-COMPLETE.json), does not check that the clearance rows come after the last amendment, and lets `train` re-run and overwrite results-train.json.
- This is not theoretical: **round 2 launched on my row alone** (section B6).
- The fix already exists in draft: `backtests/round2-2026-12/drafts/run_round2_v5.py` (two_keys: description column only, one row naming LEAD-BRAIN and not OVERSEER, a separate row naming OVERSEER 3 and not LEAD-BRAIN, each with the review's sha256 prefix, "NOT CLEARED" excluded). Port that logic (change 1). The four-mood prereg section 14 has the same old pattern and needs the same fix before it is cleared.

## A8. Verdict for Part A: CHANGES
Appended to PREREG-LOG as a CHANGES row (the text avoids the words that the old guard matches, so it cannot open the guard).

## A9. Required changes (numbered; one dated Amendment 3, then new code, a new self-test and a new CODE LOCK row)
1. **Guard:** replace guard() with the two-distinct-rows logic of run_round2_v5.py (description column only; one row per key; each with the review sha256 prefix; clearance rows after the last CODE LOCK AND after the last AMENDMENT row); verify MANIFEST.sha256 at run time; refuse to overwrite results-train.json (train runs once); drop "UNCLEARED" matches. Add a self-test: one row naming both keys must REFUSE.
2. **Cost tiers (Amendment 3):** add TEAM_FLOOR (0.70% RT) and TEAM_FLOOR_2X (1.40% RT) rows (KRK_TT and its 2x binding for a Kraken label); define two verdict tiers (RESEARCH-ONLY HL pass vs TRADABLE-CANDIDATE only if the team-floor row and its 2x pass on train and holdout); make HL_TT_RANGE a second research gate ("cost-fragile" if it fails). No threshold on the existing HL gate loosens.
3. **Holdout bar:** t_gate > 3 (with n >= 100 and mean net > 0), not > 2. Say explicitly that the holdout is a viewed window.
4. **Risk labels and reports:** label x1/x3/x5/x15 "NON-COMPLIANT SCREEN (no stop)"; label the whole job "trade-level screen: no 2% daily stop, no 5-position cap, no 0.5% sizing"; report per variant the worst trade, the 1st percentile trade, days with loss >= 2% of unit notional, net by long and short, and the realised share of bracket trades exiting by stop / target / time.
5. **Data hygiene (reports and gates):** (a) a winsorised sensitivity (per-trade net clipped at +/-5%) that must also pass; (b) the share of trades with a zero-volume fill or exit bar and a report-only ex-zero-volume result; (c) state in DATA-QUALITY or the report that the BTC Roll estimate is dominated by one 2017-04-15 bad bar; (d) a SOL venue-noise caution label and "SOL-only pass = information-only".
6. **Labels and disclosures hard-coded in the run label and in every verdict line:** "RESEARCH ONLY: Hyperliquid fees on Coinbase spot prices; no path to paper or live without a new prereg on an approved venue (Coinbase, Kraken, Binance.US)"; "viewed window"; "survivorship: 3 majors"; the split difference (70% of the frozen span: 2023-12-13 / 2025-04-15, versus 2024-01-01 17:00 UTC in round 2); the funding covered shares (8.5% / 100% BTC and ETH, 50% / 100% SOL); costs measured on train (2017-2023) and applied to holdout; zero-latency next-open fills; base-tier fees only; pulse bursts widen real spreads beyond the CS allowance; add the 126 trials to the team's cumulative trial count.
7. **Lock hygiene:** chmod 444 every code file at the new CODE LOCK, re-run the synthetic self-test on the new engine/guard (35 checks plus the new ones), hash and log Amendment 3 and the new CODE LOCK before any clearance row. COSTS.json, DATA-QUALITY.md, MANIFEST.sha256 stay as they are (train-only, verified). I expect to clear on the diff alone if 1-7 are met; Lead Brain's key must be a separate row.

---------------------------------------------------------------------------------------------------
# PART B: everything else under <brain-root> since 13:00 MST (round-2 clearance items from 14:57 excluded, except the launch and results)

Scope: `find -newermt '2026-12-04 13:00'` returned 1,291 files; about 1,100 are data, snapshots, parquet or per-run outputs (ten-year lookback outputs, data snapshots, quotes). I read every dated filing and every PREREG-LOG row since 12:30.

## B1. R1 GAP-RULE amendment: LANDED, ACCEPT
paper-fleet/preregistration/amendments/2026-12-04-1252-GAP-RULE.md, PREREG-LOG 12:52, sha e350aa7f..., mode 444, hash verified. Against my 12:47 list: half-open [start, end) windows with pad_s = 2 (met); all-source vs venue-only types named (met); no entry decided in a gap and no forward-fill (met); exclusion by gap overlap only, never by P&L, with excluded trades and their P&L in a separate table and raw rows never deleted (met); stops hit in a gap labelled "late-processed exit, gap <start>-<end>" and still excluded (met); forward windows extended with `extend_window` (not a single add), worked for B07 F1/F2/F3, paper fleet and the macro loop (met); restart holes under 10 s handled and labelled (met). Residuals: it is not wired into any scorer (stated); the Technician co-sign was "invited", not logged; VM pauses continue (INCIDENTS shows 33-254 s pauses every few minutes through 21:25), so the extension arithmetic will matter.

## B2. R2 stale-scan rule and the '#' sidecars: LANDED, ACCEPT
- Scan rule is in the same amendment (section 2.1: run after a gap > 60 s, chg = 0, identical bid/ask/sizes; source of ranges: INCIDENTS stale_quotes rows plus ops/stale_quote_scan.py; applies to costs and verdicts; spread_log and depth10_log are 5-minute snapshots, so the keepalive test does not apply).
- Sidecars: rows 148/149 (12:54). spread_log.notes.md and depth10_log.notes.md hash OK (444); the two .bak copies hash to the values in the rows (f0c1ca86..., 58cf6915...); `grep -c '^#'` = 0 in both CSVs. Done.
- Note: ops/stale_quote_scan.py (12:53, executable) is not hashed in PREREG-LOG; hash it before it feeds any verdict.

## B3. R3 Coin Metrics cleanup: DONE, ACCEPT (all 3 loose ends closed)
Row 146 (12:52, MANIFEST.md sha f2ae1d4a... OK, 444): batch 1 (28 files) plus batch 2 (raw/coinmetrics-vintages and raw/research/daily/.../coinmetrics-btc-eth.json, left as QUARANTINED-R3 pointers). fetch_history.py now defaults to `--only coinbase,kraken,fng,chart,manifest` (coinmetrics opt-in with a new ruling). daily_pull.py fetch_coinmetrics is commented out in the task list. No pull has happened since.

## B4. R4 DefiLlama as background: ACCEPT, one note still open
The fetch is on (one GET per run) and the ruling is in decisions/2026-12-04-1110-lead-brain-rulings.md. I found no dated note carrying the attribution that R4 requires in outputs. Small; keep it background-only (no verdict use without a prereg I review).

## B5. R5 and dashboard (e) text: SHRINK (small)
dashboard/what-works.md line 457 now reads "closed for insufficient coverage per R5 ... (PatternPlus 4/19 tokens)". Better than before. The denominator is still loose: the coverage measurement says 4 of 17 non-BTC/ETH tokens. State the denominators (19-token universe; BTC and ETH have no unlock file; 4 of 17 covered).

## B6. Round 2: it started and finished. Results exist. Checked against my 14:57 conditions
Timeline (from run-logs and the log): my row 14:57; Lead Brain's row 15:00; `run-logs/train.start` = 14:59:53.6; the launch row (15:00) says "both CLEARED rows present". train finished 18:03:49; chain.sh started holdout 18:04:13 (24 s later, automatic, armed in a logged 16:39 row); holdout finished 21:42:36; final report 21:42:55. Results files: results-train.json, results-train-report.md/json, results-holdout.LOCK/.json, results.json, results.md.
| condition | result |
|---|---|
| 1. Lead Brain's own CLEARED row before launch | **BREACHED by the timestamps.** The train process started at 14:59:53; Lead Brain's row is stamped 15:00 (the log has minute resolution, so it was written at or after 15:00:00). The old guard opened on my row alone, the hole I warned about in 6 and in my review. Consequence: procedural, and about 7 seconds or more; nothing in the results depends on it. Lead Brain's key was logged within the minute, so I think her go was given and logged late; I cannot tell from the files. Fixed in draft by run_round2_v5.py (drafts/, not yet logged; also see A7) |
| 2. Train then holdout once; no re-run; no edit of locked code; no parameter change | MET. All 16 listed code files re-hash OK now; one LOCK, one holdout json; the report code (report_round2_v4.py, sha 7eb9ef6b..., 444) was locked at 15:01-15:02 before any result existed (log row 178); the holdout started automatically 24 s after the train report, so nothing could be tuned in between |
| 3. Verdict lines: label, survivorship tag, BTC/ETH/SOL secondary, cluster count beside t, Block A mixed note; nothing "confirmed"; 2x failure worded "not robust to cost doubling" | MET on every line I read (all 9 variants, both blocks). Block B lines say "Block B fully seen" and are INFORMATION-ONLY. No variant is called confirmed or candidate |
| 4. Disclosures (split history, frozen end 29.5%, placeholders, UTC years, thin 2017-19, errata, UNDERPOWERED-BY-COUNT) | MET (results.md Disclosures section lists all) |
| 5. P-veto RESEARCH-ONLY / mechanics-checked | MET: "SCREEN (RESEARCH-ONLY; mechanics-checked, effect untested; feeds no S1 decision)" |
| 6. Escalation only for paper / live / money | none proposed |
Results in one paragraph: **all 9 variants FAIL on Block A and Block B; nothing passes any gate.** Block A (train): W-4h net -$447 (cluster t -5.5), F-4h -$796, P-4h -$902 (t -6.2), P-1d +$194 but t +1.34 and Holm12 0.088; W-1w +$20 on 17 trades (UNDERPOWERED-BY-COUNT). Block B is similar (W-4h -$421, F-4h -$893, P-4h -$889, P-1d -$137). Two things to read correctly: (1) P-4h shows Holm12 0.024 and p-primary 0.002 in both blocks but a large NEGATIVE net: it beats its vol-matched placebo and still loses money after costs. G2 (t > 3) and G3 fail. Nobody should quote that p-value as a pass. (2) P-veto: FILTER FAIL (vetoed trades did BETTER than kept ones: D +0.00117, t +6.2; the veto removes winners; perm p 1.0). Consistent with the fee story in decisions.md (all eight lookback strategies also lose over ten years).
Open items for round 2: no PREREG-LOG rows exist yet for the results files, and they are mode 644. Hash and log results-train.json, results-train-report.*, results-holdout.json, results.json/md and chmod 444. Log a completion row for the run.

## B7. DCA stop rule or the Owner's exemption: STILL OPEN (no action needed yet)
strategies/recurring-buys-dca.md has no stop and no exemption; RULES.md calls recurring buys the standard approach. A stop with every buy is a standing limit. Backtests are fine. Before any DCA paper or live trade there must be a written stop rule or the Owner's own exemption (I cannot grant an exemption: it loosens a rule). Ten-year results (decisions.md 13:41) say DCA is the only approach positive over both windows and lump-sum beats it.

## B8. Memory gate (my B8 from 12:47): UNCHANGED
fleet/memory_gate.py still has the pending_recheck delayed entry (lines 140, 231). memory/gate_skips.csv now has 23 pending_recheck rows and 0 clear_after_recheck so far. It is shadow-only, so ACCEPT as measurement; REJECT applying it to live paper books until the delay is removed. The approvals file is now chmod 444 (sha 1e807d00 matches R6): closed.

## B9. New filings since 13:00 that need my attention
| item | status | note |
|---|---|---|
| lowfee-scalping | Part A | CHANGES |
| four-mood PREREG (21:41, 444, row 188, sha c1f7654e...) | queued for my review | first look: sound structure (Kraken KRK_PF primary with 2x and 1-bar-delay gates, family m = 25, split 2024-01-01 17:00 UTC, kill switch). Its section 14 uses the same one-row guard pattern as lowfee (fix before clearance). Code is being written now (fm_*.py 21:42-21:43), not locked, not run on real data. I have not cleared it |
| phi-designs, pulse-set folders | data snapshot and Coinbase taker probes only | Coinbase public candles (approved). No prereg logged yet. The Owner approved these backtests at 21:30 and 21:33 (relayed via decisions.md); each needs its own prereg plus both keys |
| whale forward-only tracking | running: select_signal2_wallets.py (21:39) reads the Hyperliquid public API and leaderboard | read-only, no trading. Terms-check snapshots exist (21:39) but no logged ruling on HL API reads (compare R3/R4). Ask Lead Brain to record one. Not a block |
| researcher audit and backlog (16:33, queue entry) | read; candidates R1/R2-X went into the lowfee Amendment 1 | A8 evidence class kept (rated hype, not verified) |
| ALERTS / INCIDENTS | VM pauses continue (33-254 s every 3-6 min through 21:25) | GAP-RULE covers forward windows; historical candles are unaffected |
| paper-fleet trades/runs/equity | append-only data | no rule change seen |

## B10. Escalation: not needed
Everything is backtest, paper or read-only research. No real money, no go-live, no fund movement. The one procedural slip (round-2 launch ordering) is already visible to Lead Brain and caused no outcome. I would escalate only if someone proposes paper or live trading on Hyperliquid (not an approved venue), a DCA paper trade without a stop rule or the Owner's exemption, or any fund movement.
