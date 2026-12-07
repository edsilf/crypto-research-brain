# M-0065 Smart-money copying

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **tested**

## CFO's note

This rule copies trades from wallets labelled “smart money.” The idea is that following wallets with a strong past record might capture some of that record. Every measured follow-the-wallet test in our research lost money out of sample. A paper-trading book on decentralized exchanges was blocked with no closed trades at the last snapshot. This hasn't worked so far in the tests we could measure.

| Field | Detail |
|---|---|
| Also known as | smart-money copy-following; smart_money_shadow |
| What it is | Copy labelled 'smart' wallets. |
| Where the idea came from | Follow-the-wallet claims. |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | research + paper prereg smart_money_shadow.md |
| Run dates | research Dec 3; paper fleet snapshot Dec 4, 11:12 PM MST |
| PREREG file(s) | raw/research/2026-12-03-whale-smart-money-copy-following.md; backtests/paper-fleet/preregistration/smart_money_shadow.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** research measured; paper sample empty
- **In plain words:** Every measured follow-the-wallet test in the research lost money out of sample. Ledger: doesn't. Paper-fleet DEX book was blocked with 0 closed trades at $1,000 as of Dec 4, 11:12 PM MST.
- **Results files listed:** raw/research/2026-12-03-whale-smart-money-copy-following.md; dashboard/what-works.md
- **Charts:** not in files

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0065-T1:** changes more than timing — not a pure timing variant: Replay of 3 Solana wallets; 0.25% fee, 1% slippage
- **M-0065-T2:** changes more than timing — not a pure timing variant: Clusters of 450 to 2,000 wallets; pump.fun
- **M-0065-T3:** changes more than timing — not a pure timing variant: Top 50 wallets by copy profit
- **M-0065-T4:** changes more than timing — not a pure timing variant: Creator-history gate
- **M-0065-T5:** changes more than timing — not a pure timing variant: Top 50 profitable leader wallets; gas, tip, 1% curve fee

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-whale-smart-money-copy-following.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Smart-money / whale accumulation tracking — does following labeled wallets work? (measured vs claims, copy-trading decay)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: weak for copyability by a retail-latency follower; moderate that some wallet skill/informativeness persists over short horizons
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all REJECT as an entry signal. O1 and O2 allow a paper-only shadow test as research (no capital, no vendor auto-trade). O3 REJECT with no paper-pipeline entry stated.
---

# Following smart money

## Plain-English summary
Two different questions get blurred. (1) Do some wallets carry real, persistent information? The best measured evidence says yes, at very short horizons on a venue that publishes wallet IDs (Hyperliquid perps, one-second returns) and weakly week-to-week on Polymarket. (2) Can a follower copy them profitably after delay, fees and slippage? The direct tests I found say no or not shown: a pump.fun follower entering at the earliest group signal lost money in all 32 configurations out of sample; a Polymarket live copier lost money and bought above the source price in 13 of 20 trades. Marketing claims (copy scores, simulated PnL, "$150 → $8,640" posts) are not evidence. After overseer review this is rejected as an entry signal. A paper-only shadow test, if run later, is research only (O1/O2); it is specified, not run, in `2026-12-03-whale-backtest-specs.md`.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Zhai, "Public Trader Identity: Adverse Selection and Return Predictability" (Hyperliquid) https://arxiv.org/abs/2608.04373 | created 2026-08-05, latest version 2026-08-23 (arXiv API; single-author preprint, not confirmed peer reviewed) | (a) measured, July 1–27, 2026 |
| Jia & Sun, "Beyond Profit Rankings: Smart Money in Prediction Markets" (Polymarket) https://arxiv.org/abs/2610.34754 | created 2026-10-26 (preprint, not confirmed peer reviewed; Overseer 1 notes a listing for The ACM Web Conference 2027, not re-checked as a published proceeding) | (a) measured + small live test (20 live buys) |
| Gafarov, early-buyer groups https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed) | (a) measured, one 88.3-hour pump.fun window |
| Gafarov, "Retrospective Analysis of Team-Following Trading Profitability in Pumpfun" https://arxiv.org/abs/2611.11436 | created 2026-11-08 (single-author preprint, not confirmed peer reviewed) | (c) hindsight model accounts, authors say "not executable profits"; ten windows April 2024–September 2026, not the 88.3-hour window |
| Qin et al., "The Blockchain Imitation Game" https://arxiv.org/abs/2303.17877 | created 2023-03-31, upd. 2024-02-16 (preprint) | (c) counterfactual simulation of copy/front-run attack |
| Cielo, GMGN, Birdeye product pages (see tools file) | Dec 2026 captures | (b)/(c) vendor claims, simulated PnL |

The three Gafarov papers cited in this batch (2610.39458, 2610.41597, 2611.11436) are one author and one research stream, unreplicated for pump.fun follow tests. They do not all share the 88.3-hour window (only 2610.39458 uses that window). No independent replication of 2610.39458 or 2611.11436 was found in this revision. Jia & Sun (Polymarket) and Zhai (Hyperliquid perps) are independent studies at other venues, not replications of the pump.fun follow result.

## What the sources say
- Zhai (Hyperliquid, perpetuals): 17.1 billion Level-4 messages, 14.3 million aggressive orders from 147,113 wallets, 84.3 billion taker notional. Wallets ranked by post-trade price movement "retain that ordering across adjacent ten-day windows, with a rank correlation of 0.52". Adding top wallets' live activity raises out-of-sample R² for one-second returns to 12.31%, "a 13.2% gain (t = 9.2)" that is "1.6 times the largest of 200 activity-matched placebo cohorts". Top-decile markout rises from 1.25 basis points at 0.5 s to 2.11 bp at 10 s; 91.3% of the 231 top-decile wallets trade again in the validation window. Horizon is seconds, so it informs market makers, not delayed followers; venue is perps, not memecoin spot. Overseer 1 notes an appendix remark that a frictionless payoff would not cover the venue fee (sentence cut off in that fetch); I did not re-open that appendix this revision.
- Jia & Sun (Polymarket): 1,541,104 evaluable wallets in 2026 through Oct 17: 68.66% have negative PnL, the top 1% hold 89.2% of total positive profits. Previously profitable wallets had "2.63 times higher odds of remaining profitable in the following week", but the advantage weakens after excluding zero-PnL observations (AUC 0.681 full sample vs 0.577 excluding them; they call robustness limited). Copy test Oct 13–24, 2026: paper account +44.18 pUSD over 283 buys, but excluding the single largest event it is −11.89 pUSD; live: 20 purchases, −3.04 USDC; 13 of 20 executed above source price, mean gap +0.00619 per share; confirmation gaps of 46–188 seconds in ten sampled trades. The authors say the gaps "cannot be attributed solely to execution delay". Their conclusion: "historical profitability does not necessarily translate into persistent trading advantages or profitable copy trading". The live test is only 20 trades, too few for statistical inference (my assessment).
- Gafarov (2610.39458): members "buy earlier than other buyers of the same token and extract more cash than an activity-matched placebo set, while late buyers' net cash flow is negative"; "A follower entering at the earliest group signal loses money out of sample in all 32 configurations and does no better than random entry"; "We also document evaluation errors that turn the same data into apparent profit." Overseer 1, reading the full text, reports mean net return per trade of −7% to −4% under event-level costs and −11% to −8% conservative, with group-bootstrap intervals below zero (I did not re-extract those interval figures this revision; they are consistent with the abstract's all-32-negative result).
- Gafarov (2611.11436): in hindsight-ranked teams, accounts end above 1 SOL in 8 windows (1.10–11.32 SOL), but "free cash exceeds one SOL in only 5"; positions never reaching threshold are 17–94% of equity; online recognition: 9 of 19 teams identifiable only after their last launch; "not executable profits".
- Qin et al.: over 1 Aug 2021–31 Jul 2022 the Ape imitation attack "could have yielded 148.96M USD in profit on Ethereum, and 42.70M USD on BNB Smart Chain" (simulation). Shows copying visible profitable transactions is mechanically easy for fast bots, which means followers of public wallets are copy targets too.

## How we could test it (design, paper only, no trades)
Rejected as an entry signal. If a research-only shadow test is run later (O1/O2), use the pre-registered design in `2026-12-03-whale-backtest-specs.md`: placebo wallets, delay ladder including ≥60 s, vendor fees included, 100+ trades and t > 3 net of costs on a holdout, and the largest-winner-removed check (Jia & Sun). Check vendor API terms first. No vendor auto-buy, snipe, or copy agent. No live capital.



</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0065.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because it copies on-chain DEX wallets; the five the Owner's jurisdiction spot venues do not list those tokens (NOT EXECUTABLE BY the Owner there). No trade log was kept either.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0065.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: smart-money copying exists as a research write-up (`raw/research/2026-12-03-whale-smart-money-copy-following.md`); there is no per-trade log on a Coinbase-labelled coin.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L204; e.g. “- **Sources:** Crypto Briefing, whale BTC shorts highest since Oct 2025 (https://cryptobriefing.com/hyperliqui” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L304; e.g. “- **Sources:** Crypto Briefing 2026-11-07, KuCoin 2026-10-17, Binance Square 2026-10-29, CoinGlass live snapsh” |
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` | mentions 1 line(s): L4; e.g. “- Applies to the six DEX methods (trend_momentum_dex, pulse_veto_dex, pulse_fade_dex, lineage_graveyard, smart” |
| 2026-12-03 | Study file | `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` | mentions 2 line(s): L27, L44; e.g. “- smart_money_shadow (needs a trade tape and 1h bars)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` | mentions 1 line(s): L9; e.g. “builds_on: 2026-12-03-whale-funding-source-tracing.md, 2026-12-03-whale-rug-deployer-graveyard.md, 2026-12-03-” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L26; e.g. “/ 5 / [smart-money copy following](../raw/research/2026-12-03-whale-smart-money-copy-following.md) / Wallet informativeness pe” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L304; e.g. “- **Sources:** Crypto Briefing 2026-11-07, KuCoin 2026-10-17, Binance Square 2026-10-29, CoinGlass live snapsh” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-whale-deep-review.md` | mentions 1 line(s): L127; e.g. “/ Smart-money copy-following / REJECT as entry signal / UNKNOWN leg (3 smart wallets) / **Agree.** REJECT. /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 3 line(s): L12, L35, L48; e.g. “- 2026-12-03-whale-smart-money-copy-following.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 1 line(s): L224; e.g. “- Smart-money copy-following: REJECT in Batch 2; "UNKNOWN + 3 smart wallets" REJECT here. Bai et al. add that ” |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L57` | paper-fleet smart_money_shadow/v1 (sha 17c63266f6d4) |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-2-2026-12-04-1320-O3-FIXES.md` | mentions 1 line(s): L27; e.g. “- B3: status NOT MEASURED (parked). No data path (smart_money_shadow's GeckoTerminal feed is frozen since 2026” |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | mentions 3 line(s): L24, L160, L184; e.g. “/ B3 (MELT / smart_money_shadow) / FORWARD-ONLY, UNDERPOWERED / out of the Holm verdict /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 2 line(s): L52, L113; e.g. “4. **B3 and B1 forward-only.** B3: use `smart_money_shadow` in the paper fleet (it is already collecting, 0 sm” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-prereg-review.md` | mentions 2 line(s): L20, L89; e.g. “- Other hashes in master section 14 re-computed: AUX-MANIFEST a3e36afc…, INVENTORY c862a26f…, COST-RULE 2326 1” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L204; e.g. “- **Sources:** Crypto Briefing, whale BTC shorts highest since Oct 2025 (https://cryptobriefing.com/hyperliqui” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L23; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/smart_money_shadow.md` | listed in the catalog (prereg_path); spec file; mentions 2 line(s): L1, L18; e.g. “# Pre-registration: smart_money_shadow v1 (experimental, segment dex)” |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md` | mentions 3 line(s): L9, L21, L25; e.g. “/ B3 / MELT Solana early wallets / smart-money filter / FORWARD-ONLY via the paper fleet's smart_money_shadow ” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 5 line(s): L16, L94, L279, L293, L295; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L346; e.g. “### M-0065 Smart-money copying” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L10; e.g. “- M-0065 Smart-money copying: Solana wallet copy-trading; copy delay in seconds. Data not confirmed on the box” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L42; e.g. “- M-0065 Smart-money copying (tested): T1, T2, T4 dropped as data-lack; T3 and T5 as CLAIM/SIM” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 3 line(s): L201, L208, L475; e.g. “### Smart-money copying” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L60; e.g. “/ smart_money_shadow / experimental / wallets ranked only from trades this fleet observed earlier; long when >” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L168; e.g. “- **Related pages:** [VARIANT-B-whos-buying-FORWARD-ONLY.md](../backtests/round2-2026-12/variants/VARIANT-B-wh” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L44; e.g. “- M-0065 Smart-money copying (tested): T1, T2, T4 dropped as data-lack; T3 and T5 as CLAIM/SIM” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L489, L1228; e.g. “- **Evidence:** `dashboard/what-works.md` (Smart-money copying; Unique-wallet growth; X 'Grok + smart wallets'” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L103, L615; e.g. “/ M-0065 / Smart-money copying / tested; research measured; paper sample empty / Every measured follow-the-wal” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L44; e.g. “- M-0065 Smart-money copying (tested): T1, T2, T4 dropped as data-lack; T3 and T5 as CLAIM/SIM” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L133; e.g. “/ M-0065 / Smart-money copying / tested / tested on a limited-period token-launch / on-chain cohort (not a con” |

Trail size: 44 items. FINDINGS.md conclusion IDs mentioning this method: C-25.

By type: Amendment / addendum ×2; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×4; Overseer review / clearance ×6; PREREG / plan ×1; PREREG-LOG row ×1; README ×1; Research note ×4; Results ×1; SOURCES.md line ×1; Study file ×21.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
