---
id: common-veto-filter-clauses-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE
file: common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md
amends: backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md (sha256 05680bea14b404624baa50e450cd3d2b75f99ce79eed7143d8303bb640ca8f21) - the frozen file is NOT edited; this dated amendment adds to it and, where it conflicts, the stricter reading governs
written: 2026-12-03 23:48 MST (box clock America/Denver); the PREREG-LOG.md row time is authoritative
author: Crypto Researcher (backlog item 2), for the Backtester
authority cited:
  - Lead Brain written approvals: `decisions/2026-12-04-lead-brain-written-approvals.md` sha256 `d2e18f5eae3608628d79a7406a6b49e573cd090bb19a3710f9f5e329ce67f2cc` (file dated 2026-12-03 23:45 MST; applies to forward logging and paper research only)
  - Overseer 1 verdict `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` (sha256 prefix 044a15d9..., full hash in the log note)
  - Overseer 2 review `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md`
  - Overseer 3 review `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md`
no code run and no data pulled for this amendment; hashed and logged before any code or computation that depends on it. Never edit this file; later changes are new dated amendments.
---
# Amendment to the COMMON clauses S1-S9 (applies to all eight 2026-12-04 specs): cost text, DEX sources, Binance scope, R:R basis, veto policy, labels

Applies to specs (a)-(h) in addition to each spec's own amendment. Where a spec's frozen S1/S7/S9 text differs from this amendment, this amendment governs for that spec from this file's logged time.

## 1. S1 cost clause, spelled out (Overseer 1 C1)
- **CEX pass/fail (Kraken-primary rule, `backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`, sha256 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c, and the batch form in `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md`, sha256 52139e3f508906e48be987a823b0bb0383eba23e81afe1057ed226abaef8648e):** per round trip = max( 2 x Kraken Pro Tier-1 taker 0.80% (160 bps) + measured Kraken touch spread **p90** + **2 x p90 one-side slippage at a $10,000 clip**, 0.70% RT ). The 0.70% floor stays in the formula but cannot bind while Kraken taker is 0.80% per side. Written out for BTC at the last measure: 160 + 1.949 + 2 x 1.5037 = 164.956 bps; for ETH 160 + 0.660 + 2 x 0.9678 = 162.596 bps (`backtests/_shared/cost_model.json`).
- **Hurdle:** the result must also pass at **2 x the pass/fail cost** (about 330 bps, 3.30%, for BTC at the last measure). The 1.40% figure is 2 x the 0.70% floor; it is only a minimum and is never the binding value under the Kraken-primary rule.
- **Disclosure of the cost-model sample:** the p90 values above come from 20 snapshots taken 5 seconds apart (about 100 seconds) of the public Kraken book on the evening of 2026-12-03 (measured 22:18 MST). A p90 of 20 points is NOT a day-wide p90 and is not a measured value for event minutes, weekends or thin hours. It is harmless while the 160 bps fee basis dominates, but each spec's verdict must use values re-measured from the Kraken L1 and depth logger over the scored period, and until then "measured" in S1 means "last measured on 20 snapshots". Assets with no measured Kraken book (SOL and alts) are priced at 160 bps fees only, a lower bound, and a PASS is downgraded to BLOCKED.
- Sensitivity rows (never pass/fail): as in the frozen S1. Binance.US rows are labelled "Binance.US reference venue".

## 2. DEX costs: unmeasured is null and BLOCKED (Overseer 1 C3)
Per `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` (sha256 d8f115a3bbe94fe7dc3b8ef4936b04af70be8d536f0c0ddb679af1d298b5e10c): per leg max(quote cost + network cost + MEV allowance, 2%); round trip = entry leg + exit leg; 2x stress = twice that. **If any component cannot be measured the leg is null, net P&L is null and the verdict is BLOCKED.** A "2% per side provisional floor" is NOT a substitute: it may be reported only as a labelled lower bound beside the null, never as a net result and never as a pass. This overrides the "c = 2% per side provisional" wording in the frozen text of specs (a) and (b). Note on the name: that fleet amendment's file name carries "2340" while its text and the log say 23:33 MST; the Researcher cannot explain the suffix and asks the Backtester to (hygiene item, Overseer 1 C16).

## 3. S7 allowlist additions (Lead Brain items 4 and 5; terms checks logged)
Approved by Lead Brain (`decisions/2026-12-04-lead-brain-written-approvals.md`) as public read-only sources, each after a logged terms check, skipping any whose terms bar automated collection and respecting rate limits. Terms-check files: `references/2026-12-04-dex-cost-source-terms-check.md` (sha256 162a7c158550683c28e4b6b4276e16fab90519b8335f2790604525fb7e9ae140) and `references/2026-12-04-fng-alternative-me-terms-check.md` (sha256 8b10508513293e1ceff2ade4069c83850f31443209f4f9fbb1d110b435c9327e). Verdicts: Jupiter quote PASS WITH CONDITIONS; Jito tip floor PASS WITH CONDITIONS; GeckoTerminal PASS WITH CONDITIONS (weakest: robots.txt disallows non-docs paths and the API Terms are ambiguous about storage); alternative.me Fear & Greed PASS WITH CONDITIONS. None dropped.
| source | exact use | host and path | cap used by this family | conditions |
|---|---|---|---|---|
| Jupiter quote | DEX quote cost, GET only | `https://api.jup.ag/swap/v1/quote` keyless (lite-api.jup.ag was announced shut down 2026-10-30; the fleet amendment's lite-api host is stale; Swap V1/Metis is "no longer actively maintained") | 12 requests per minute shared by everything, published keyless limit 0.5 per second / 30 per minute | never the swap-building or `/swap/v2/execute` endpoints; honour 429 and `x-ratelimit-reset`; internal use; label displayed figures "Metis"; do not publish latency; do not combine with scraped content |
| Jito tip floor | tip component | `GET https://bundles.jito.wtf/api/v1/bundles/tip_floor` | 1 request per 60 seconds (published default 1 per second per IP) | this one GET only; never a bundle POST; no WebSocket; internal use; Jito Site Terms on www.jito.wtf NOT read (open point) |
| GeckoTerminal | trade tape for the MEV heuristic | `https://api.geckoterminal.com/api/v2` documented endpoints, version header `20230203` | 6 calls per minute (published about 10) | internal use, no redistribution, "Powered by Coingecko" beside any displayed figure, no public statements about Coingecko; if Lead Brain or the Overseers treat the robots.txt `Disallow: /` as binding, drop it and the MEV component stays null (BLOCKED) |
| alternative.me Fear & Greed | spec (h) only | `https://api.alternative.me/fng/?limit=0&format=json` | 1 request per UTC day, 1 retry | attribution next to any display (see the (h) amendment); archive under `raw/research/daily/` |
- **DexScreener is NOT approved** and its terms were not checked; no spec in this family uses it. Where the fleet amendment takes a mid from DexScreener, specs (a) and (b) take the mid from their own pool reads.
- Unlock calendars: none is allowlisted. A free calendar passed the terms check as a CANDIDATE only; per Lead Brain item 6 it needs her specific written approval first (see the (e) amendment).
- Nothing was pulled for these checks beyond the published terms pages and three robots.txt files; feasibility of the quote and tape cadence for new pump.fun tokens is not measured.

## 4. Binance data scope (Lead Brain item 2)
General rule for these specs, in her words: the ban covers GLOBAL Binance (binance.com, data.binance.vision and its S3 mirror stay refused). Binance.US keyless public quotes and depth may be LOGGED forward, labelled "Binance.US", and used only as descriptive context or a tighten-only veto arm; never a cost source and never deciding a Kraken verdict. The F1 depth veto primary runs on Kraken and Coinbase depth. This narrows two lines of Backtester files that read as a ban on Binance.US: `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md` line 10 (sha256 49aca66bb29d98b852217a8d7d1429d9a2c91ecb7380d25ab07fe70393bb7c7f) and the Kraken-primary amendment line 14 ("No Binance data is used anywhere", sha256 1660d5a2...). Those are the Backtester's hashed files and are NOT edited here. **Suggested wording for the Backtester's own dated amendment** (draft only):
> COMMON line 10 reads from now: "NO global Binance price data (no api.binance.com, no data.binance.vision or its S3 mirror, no Binance futures). Binance.US keyless public quotes and depth may be logged forward, labelled 'Binance.US', and used only as descriptive context or a tighten-only veto arm; never a cost source and never deciding a Kraken verdict."
> Kraken-primary amendment line 14 reads from now: "No global Binance data is used anywhere. Binance.US data is not a cost or fill source for the paper fleet (Kraken public books are); it appears only as labelled descriptive context or a tighten-only veto arm."
> F1 line "NOT the Binance.US depth10 logger output (team rule: no Binance price data)" reads from now: "F1 uses Kraken and Coinbase L2 only; the Binance.US depth10 logger output is run separately under spec (f). F1's data, thresholds and window are unchanged."
Spec (f) itself stays DESCRIPTIVE ONLY (Lead Brain's earlier call; her written file does not change that: it allows a tighten-only veto arm as the general rule for Binance.US data, and (f) is not given one).

## 5. R:R >= 1.5 is measured gross (Lead Brain item 3)
R:R >= 1.5 means planned target distance / planned stop distance, before costs. Net viability is judged by the cost gate separately. (Overseer 3's algebra note: with a positive round-trip cost c a 3:2 stop/target gives net R:R below 1.5; that is accepted and is why the cost gate exists.)

## 6. Veto policy, labels and courtesy status
- Courtesy status (tighten-only, never an entry signal): (a), (b), (c), (d) and the (e) rule below. (e) is REJECT/DATA-BLOCKED. (f) has NO courtesy veto: descriptive only. (g) and (h) are record or descriptive only and are not usable as live rules.
- Labels fixed in advance: (d), (g) and (h) are INSUFFICIENT (unproven) with respect to the 100-independent-unit gate (G1); (h) is "descriptive, not credited". No result under (d), (g) or (h) is a PASS.
- K2-style kill criteria are rewritten spec by spec so that no result can retire an active veto (Lead Brain item 7, Overseer 1 C10). The general sentence in each spec amendment above governs.
- Trial counts: unchanged Holm families per spec; (a) and (b) share one cohort and are reported as one combined count (3 + 3 = 6) in the ledger; the item-1 trial log reads "9 historical variants + F2 (shelved) + L1/L2".

## 7. Output directory
`raw/research/daily/` now exists (created 2026-12-03 23:48 MST) for the alternative.me daily pulls (file per pull with the fetch time in UTC and sha256 in an index).

## 8. Hygiene (Overseer 1 C16)
Current sha256 of a referenced file that changed since Overseer 1's review: the whale pump-group note `raw/research/2026-12-03-backup-whale-coordinated-pump-groups.md` is now `027901b65c06a966fb265572e62a20652df0e131c82b976140e0ebdd225830f3` (the (c) spec cites the earlier "Overseer 1 hash on file d09f5fdc..."; Overseer 1's verdict names 027901b6... as current). Veto-only reading of that note re-affirmed.

## 9. Backtester to-do list implied (drafts; the Researcher edits none of these files)
Dated notes before 2026-12-05 00:00 UTC (2026-12-04 17:00 MST) for: the Binance.US wording above; F2 shelved ("no scoring, no arm; DefiLlama daily pulls stay for (g)"); the (c) overlap statement; a note on the FOMC 14:00 ET row of `backtests/paper-fleet/macro_calendar.csv` ("usual, not re-verified") citing the primary source on federalreserve.gov before 2026-12-09; the "2340" file-name explanation; the Jupiter host change in the fleet DEX amendment; DexScreener terms.
