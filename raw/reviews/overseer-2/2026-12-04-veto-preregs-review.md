---
reviewer: Crypto Overseer 2
date: 2026-12-03 23:41 MST (America/Denver)
subject: Eight 2026-12-04 veto/filter pre-registrations plus common clauses
input: backtests/preregs/2026-12-04-*.md; backtests/PREREG-LOG.md (rows logged 23:36 MST); COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md; COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md; backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md (F1/F2, eba36322…)
independence: verdicts on these preregs formed before reading any other overseer's ruling on them. Prior batch-07 reviews were opened only after that view was formed, and only to answer question 3 (whether USDC_BTC was already blocked).
meaning of ACCEPT here: OK to run the hashed test as written. Never trade. Tighten-only. A PASS keeps a veto; it never creates an entry.
---

# Overall

Headline: SHRINK. All eight specs are veto, filter, or descriptive context only. None authorizes an entry, a size-up, a wider stop, or a looser limit. No code has run for these files. Hashes match PREREG-LOG. The cost formula is the binding Kraken-primary CEX rule and the DEX measured-components rule, each with the floor inside the formula and the 2x hurdle on top.

The family may be logged and, after the required dated amendments below, may be run as written. Safety/execution vetoes may be used as tighten-only operational courtesies without a statistical pass. That never makes them entry signals. Unproven alpha filters may not be used live.

# Hash and timing verification

All nine files are chmod 444. sha256 of each file matches the PREREG-LOG row exactly.

| slug | path | sha256 | mtime (MST) |
|---|---|---|---|
| common clauses | 2026-12-04-common-veto-filter-clauses-prereg.md | 05680bea14b404624baa50e450cd3d2b75f99ce79eed7143d8303bb640ca8f21 | 23:36:29 |
| (a) rug-dev-veto | 2026-12-04-rug-dev-veto-prereg.md | 0d6591b70c4fce124bcd77f5e20c1042ad5de14c75b586d242914f828f4d606a | 23:36:19 |
| (b) launch-bundle-screen | 2026-12-04-launch-bundle-screen-prereg.md | a61db038e08d8cc41e7ed5ea635b3487907eddb8aa913ed0ffec7b786974b4dd | 23:36:19 |
| (c) pump-group-avoid-list | 2026-12-04-pump-group-avoid-list-prereg.md | 07c9056238ceae1d82c0fae4d3df6fb6b069bf2c8ce1fba50974b40ffb2d9e6b | 23:36:19 |
| (d) macro-no-entry-windows | 2026-12-04-macro-no-entry-windows-prereg.md | 925f13164b4237a22427fab448a62a8d357e88baf3a901365186acaaa0efee7f | 23:36:19 |
| (e) token-unlock-filter | 2026-12-04-token-unlock-filter-prereg.md | 00f81874f22db9719bbe288c3b2c2ace858969ce4f3547920d7355b0ac5cde71 | 23:36:19 |
| (f) binanceus-depth-veto | 2026-12-04-binanceus-depth-veto-prereg.md | 82dfa5e6330aa558e677128091f0567f7a545566022ab4ededb5b1b64cba9a56 | 23:35:53 |
| (g) stablecoin-supply-btc-filter | 2026-12-04-stablecoin-supply-btc-filter-prereg.md | b2cc59e6f44457ee72f942c2e60ace8d7796a0bc318c7b8a994a4a84fc4404e4 | 23:36:19 |
| (h) fng-spread-context | 2026-12-04-fng-spread-context-prereg.md | c67527f2c9f26f1077fc615249d411640234d65614f6144bf70a287174151eee | 23:35:53 |

PREREG-LOG.md mtime is 2026-12-03 23:36:45 MST, after every prereg file. No results folder or script output exists for these slugs. The only backtests file newer than the first prereg mtimes, other than later preregs and the log itself, is `paper-fleet/README.md` at 23:36:24 MST, which is the existing paper fleet, not a run of these tests. Depth10 collection began earlier under amendment `6cf0457ce6b4154e8c221032c980b7e71417309b6d1fc2b9e2717dfa3fa9835c` (logged 23:10 MST); (f) and (h) exclude snapshots before 2026-12-05 00:00 UTC from thresholds and tests.

F1/F2 file `test_plan-FORWARD-WINDOWS.md` sha256 is `eba36322b078b8dd0ddd515128075d39f4633c01721eb29858a3098caddac495`, matching its 23:23 MST log row. S1–S9 text is byte-identical (6,843 bytes) in the COMMON file and in all eight specs.

# Answers to the five questions

## 1. Is (f)'s Binance.US depth10 arm permitted?

Yes, as a separate Binance.US arm. It is not F1, and it must not be pooled with F1.

F1 (eba36322…, section F1) collects Kraken public L2 and Coinbase Exchange L2 every 5 minutes and says: "NOT the Binance.US depth10 logger output (team rule: no Binance price data; flagged to parent)." That is the Backtester declining to use Binance.US depth inside F1, and flagging the restriction upward. It is not a ban on a separately hashed Binance.US study.

S7 and the brief for these specs allow Coinbase, Kraken, and Binance.US public endpoints, and forbid global Binance (no api.binance.com, no data.binance.vision, no Binance futures) and Deribit. The Backup Researcher's depth10 collector is already logged (23:10 MST). The Owner executes on Binance.US; a depth veto on that book is the relevant execution-risk test. The Kraken-primary cost amendment's line "No Binance data is used anywhere" stays in force for paper-fleet CEX mark, fill, and pass/fail book walks. (f) must not feed Binance.US prices into that cost basis. Sensitivity columns may show Binance.US fee rows; they are never pass/fail.

Conditions: public keyless Binance.US hosts only; no pooling with F1 (already specified: two Holm families); missing or stale depth on a decision slot means no new entry (unknown = REJECT). If a later ruling forbids Binance.US collection, the spec already says it is void and no data is collected for it. This review does not so forbid it.

## 2. Is D10, and a 100-day window, acceptable in place of item 17's 10 bps band?

Yes, as disclosed deviations, with the threshold procedure frozen before holdout and with one scoring fix.

The collector stores only the top 10 levels. The Researcher inspected one snapshot per pair at 2026-12-04 06:24 UTC and reported those 10 levels spanning about 4.2/4.6 bps of mid for BTCUSD, 6.6/7.9 bps for ETHUSD, and 14.9/16.4 bps for SOLUSD. "Depth within 10 bps" is therefore censored for BTC and ETH. That inspection is disclosed, and those pre-window snapshots are excluded from theta, m, and every test. Replacing the 4–8 week collection with a fixed 100-day plan is also disclosed and is what makes a 70/30 split possible. Both deviations are acceptable.

The numeric threshold is not a constant in the file, correctly: V1's theta_p is the 10th percentile of D10 on qualifying UTC days 1–30 (2026-12-05 to 2027-01-03), written in a dated FREEZE amendment, hashed and logged before any day-31 data is evaluated. V2 is a rolling 30-day 10th percentile. Veto state is D10(s) < theta_p. The veto only blocks or shrinks a new entry; it never forces an exit, changes a stop, or adds an entry. Holm m = 6 is (V1, V2) × (BTCUSD, ETHUSD, SOLUSD) on y1. y2 and the return layer are descriptive and stay out of Holm.

Required scoring fix: if the ask side cannot absorb $10,000, the remainder is priced at the 10th ask level and tagged `lower_bound`. That is an optimistic lower bound on slippage, and it bites in the thinnest states the veto is meant to catch. `lower_bound` and unfilled walks must not enter the PASS gate as ordinary y1. Report them separately. A missing fill or a `lower_bound` tag in a thin slot supports the veto; it does not weaken it. Missing depth = no new entry.

Operational courtesy before any statistical pass: do not send a new clip while D10 is below the frozen threshold, or while depth is missing. This never becomes an entry signal. On Binance.US data alone this veto cannot change a Kraken-primary pass/fail verdict; that is correctly stated.

## 3. Is (g) or F2 the single permitted item-1 forward filter?

(g) is the single permitted item-1 forward filter. F2's USDC_BTC variant is not.

F2 (eba36322…, section F2) is the fit-selected USDC_BTC rule: USDC supply 7-day change, top tercile of trailing 365, entry at D+2, exit below the trailing median or after 14 days. No stop is stated. The team rule is a stop on every buy. (g) has stop = fill − 2.0 × ATR(14) and target = fill + 3.0 × ATR(14) (R:R 1.5), plus a glitch veto, on total USD-pegged supply, BTC only.

USDC_BTC was chosen as primary by highest fit gross t among nine variants after those results were seen. Its already-seen holdout (2024-10-04 to 2026-12-03), as quoted in (g) section 1, is n = 28, net −123.33 bps per trade at the 70 bps floor, t = −0.98, random-entry p = 0.709: FAIL. That is a selected, failed, stop-less USDC-only rule. It is not the frozen BTC-only filter.

After forming that view I checked prior batch-07 reviews, as asked. Overseer 3's `2026-12-03-batch-07-broad-sweep-review.md` blocked "USDT-only, USDC-only, ETH, SOL" variants and allowed "one frozen, BTC-only specification as an exploratory regime filter" with a frozen stop and R:R ≥ 1.5. My own batch-07 review was SHRINK for item 1, required a stop, and required a test against matched random entries rather than against zero. F2 is the blocked USDC-only variant. (g) is the permitted filter.

Required handling of F2: retire it as a money primary. If its already-hashed window keeps collecting, those rows are descriptive or robustness only, not a second pass/fail test, and they must be counted in the batch trial log. Do not run (g) and F2 as competing primaries. If both remain visible they are one Holm family and (g) L1 is the only primary. L2 stays the pre-registered lag robustness check (m = 2 inside (g)).

(g) itself cannot reach G1 in this window (the spec's own arithmetic: about 6 independent episodes per year, so about 16 years for 100). The expected label at day 730 is INSUFFICIENT (unproven), whatever the means look like. (g) is not a safety veto. It must not be used as a live filter or as an entry rule. It is a record-only forward log. Section 0's wording ("Only hold (or open) a long Bitcoin position when…") must be tightened by dated amendment so it cannot be read as authorizing entries. K5 already forbids using the filter to add or enlarge a position; keep that.

## 4. What label for data-blocked or under-powered specs?

Use INSUFFICIENT (unproven) when G1 cannot be met. S3 already says so; a small sample is never a PASS.

A veto that only blocks trades may be used as a tighten-only operational courtesy without statistical proof. That never makes it an entry signal, never sizes up, never widens a stop, and never relaxes a limit. If a PASS ever arrives, it only supports keeping the veto.

Apply that courtesy to safety and execution vetoes: (a), (b), (c), (d), (e), (f). Do not apply it to (g) (unproven regime/alpha filter) or to (h) (descriptive cost context, no trades).

(e) is DATA-BLOCKED: no allowlisted unlock calendar (DefiLlama `api.llama.fi/emissions` returned HTTP 402). No run, and no substitute calendar, until Lead Brain names a source and a dated amendment is hashed before any pull. Until then, and whenever unlock data is unknown on a thin or young token — and on any universe token other than BTC or ETH without a verifiable 30-day calendar — REJECT the trade. Unknown on a safety check is a reject, not a pass. F-UNKNOWN is the operational rule. F-LARGE and F-YOUNG treat unknown as unflagged; that is looser and must not be the live rule. They are research contrasts only (Holm m = 3 may still include them once a calendar exists). BTC and ETH have no counted unlocks and are not vetoed by this filter, as written.

(d): the historical holdout cannot meet G1 (about 65 events). The forward arm needs about 3.2 years at the spec's 31.5 events/year rate. Label the historical arm INSUFFICIENT (unproven). The no-entry window may stay as a tighten-only courtesy. The operational courtesy window is W2 = [t − 2 h, t + 4 h], the stricter (wider) of the two registered windows. W1 = [t, t + 60 min] is the narrower research variant. Holm m = 4 already covers (D1, D2) × (W1, W2). That multiple-testing correction is accepted. Do not add a third window without an amendment. Official times only; unverified times are excluded, not guessed (K3). Event-minute spreads remain unmeasured, so no measured value may lower the S1 cost.

(h): there are no trades, so the 100-trade and t > 3 bars do not apply. Label "descriptive / not a trading test". A "supported" multiplier, if one appears, can only raise the measured spread or slippage component via max(1, estimate). It cannot change pass/fail and cannot loosen any cost. 100 days may lack enough extreme-day variation; then the label is "insufficient variation (not measured)", as the spec already says. alternative.me is covered only by the existing Lead Brain daily-pull approval; if that is withdrawn, (h) is BLOCKED.

## 5. Do the specs use the binding cost formula, never below the floor plus 2x?

Yes. The hashed S1 cites both amendments by path and full sha256, and the 0.70% RT floor stays inside the CEX formula.

- CEX amendment `COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`, sha256 `1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c` (verified). Pass/fail = max(2 × Kraken Pro Tier-1 taker 0.80% + measured Kraken touch spread + size-aware slippage from walking the Kraken public book, 0.70% RT). The result must also pass at 2× that cost. With 0.80%/side the 0.70% floor does not bind, but it remains in the formula.
- DEX amendment `COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md`, sha256 `d8f115a3bbe94fe7dc3b8ef4936b04af70be8d536f0c0ddb679af1d298b5e10c` (verified). Per leg: max(quote cost + network cost + MEV allowance, 2%); round trip = entry leg + exit leg; 2x = twice that. If a component cannot be measured, the leg is null and the verdict is BLOCKED.
- Last measured CEX figures quoted in S1 (from `backtests/_shared/cost_model.json`, 2026-12-03 22:18 MST): BTC 164.956 bps, ETH 162.596 bps. An asset with no measured Kraken book is priced at 160 bps fees-only (a lower bound) and any PASS is downgraded to BLOCKED.
- Sensitivity only, never pass/fail: Binance.US fee-only 0.04% RT, Binance.US Advanced 0.14% RT (BTC/ETH) and 0.18% RT (SOL), Kraken maker and mixed rows, Coinbase Advanced Intro, OKX US and Bitstamp reference rows, the legacy 22:20 column, Binance.US Buy/Convert (unmeasured).
- Jupiter quote, Jito tip floor, and GeckoTerminal are not on S7. S1 already requires Lead Brain's confirmation before those sources are used for cost components; otherwise DEX net stays null and BLOCKED. Do not loosen that.

The formula is never below max(all-in, 0.70% RT) for CEX, or max(all-in, 2% per side) for DEX, and the 2x hurdle sits on top in every case.

# Named persons, legal issues, and entry rules

No named-person attributions and no DOJ, indictment, or similar language appear in (a), (b), (c), or the rest of the family. Paper citations (Marino et al., Chen, Gafarov, and others) are citations, not person-linked trading claims. (c) states that joining or coordinating a pump to dump on others is likely unlawful, that counsel would have to confirm, and that this spec only avoids. It does not use group calls, does not join a group, and does not add an entry. That is the right shape.

No prereg contains an entry rule that this review accepts as live. S9 is explicit: veto or filter only; it can block or shrink an entry; it cannot add one. Dummy or base processes used to score veto value are not live entries. Two wording risks, both to be tightened by amendment, not by editing the frozen files:

- (g) section 0 reads as an authorization to open longs only in the top tercile. It is not. Record-only.
- (a) "Unknown creator = not flagged, entry allowed" and (b) "Unknown or incomputable … not flagged, entry allowed" violate unknown-on-a-safety-check = REJECT for operational use. See fixes.

# One-line verdict per prereg

- **(a) rug-dev veto — SHRINK.** Forward classification and veto-value test only. MELT is contaminated and already failed the earlier bar. Money verdict BLOCKED until DEX components are measured. Operational rule: unknown creator = no new entry. FREEZE K and the pool-price method before any outcome. Not an entry, not a buy screen, not a clean-dev all-clear.
- **(b) launch-bundle screen — SHRINK.** Forward veto only. `bundled_nojito` is a different object from the backtested `bundled_all`; the 0.40 threshold may not transfer. Money verdict BLOCKED until DEX costs are measured. Operational rule: unknown or incomputable flag = no new entry. Not a buy screen.
- **(c) pump-group avoid list — SHRINK.** Avoid-list only. Joining, copying, or front-running a pump group remains REJECT. Fees-only 160 bps is a lower bound, so any PASS is BLOCKED until a measured Kraken depth walk exists for the flagged pairs. Universe survivorship and overlap with the 14-day plan's holdout dates (2026-11-19 to 2026-12-02) must be disclosed if that plan is scored first. Not an entry.
- **(d) macro no-entry windows — SHRINK.** Tighten-only courtesy. Statistical arms are INSUFFICIENT (unproven) on the historical holdout and will stay that way on the forward arm until ~100 events (~3.2 years). Operational window is W2; W1 is research only. Holm m = 4 is accepted. Not an entry. Directional macro trading remains REJECT.
- **(e) token-unlock filter — DATA-BLOCKED / INSUFFICIENT (unproven).** No run until a named calendar is approved and a dated amendment is hashed before any pull. Unknown unlock data on a thin token (and on any non-BTC/ETH universe token without a verifiable 30-day calendar) = REJECT the trade. F-UNKNOWN is the operational rule. Unlock shorts remain REJECT. Not an entry.
- **(f) Binance.US depth veto — SHRINK.** Permitted as the Binance.US arm, not pooled with F1. D10 and the 100-day window are accepted. Threshold frozen in a FREEZE amendment before day-31 evaluation. Courtesy veto when thin or when depth is missing. `lower_bound` scoring must be fixed by amendment. Never an entry. Cannot change Kraken-primary pass/fail on its own.
- **(g) BTC stablecoin-supply filter — SHRINK.** This is the single permitted item-1 forward filter. F2 USDC_BTC is retired as a money primary. Record-only. Expected label INSUFFICIENT (unproven). Not a live filter and not an entry signal. Historical data is contaminated and is not a holdout.
- **(h) Fear & Greed spread context — SHRINK.** Descriptive only; no trades. A multiplier can only tighten the measured spread or slippage component (max(1, estimate)) and cannot change pass/fail or loosen costs. alternative.me depends on the existing Lead Brain daily-pull approval.

COMMON clauses: accepted as the shared S1–S9 text, with the operational tightenings above applied by dated amendments to the affected specs, not by editing this file.

# Required fixes (dated amendments only; never edit the frozen files)

Hash and log each amendment before any code or computation that depends on it.

1. **(a) and (b), unknown handling.** Operational rule: unknown creator, or unknown/incomputable bundle flag (missing pre-migration transactions, RPC error), means no new entry (REJECT). A research contrast may still count unknowns as unflagged, separately labelled. This tightens the hashed "entry allowed" text.
2. **(e), operational unknown.** F-UNKNOWN is the only operational rule. F-LARGE and F-YOUNG treating unknown as unflagged is research only. State "unknown unlock data on a thin token = REJECT the trade" in the unblock amendment, next to the named calendar, licence, and archive rule.
3. **(f), lower_bound and missing depth.** Exclude `lower_bound` and unfilled $10k walks from the PASS y1 sample, or score them as non-fills that support the veto. Missing or stale depth = no new entry. Do not treat optimistic 10th-ask pricing as ordinary slippage.
4. **(g) and F2.** A batch-trial-log note and/or an F2 amendment: (g) is the single permitted item-1 forward filter; F2 USDC_BTC is not a money primary (descriptive only if collection continues); if both remain visible they are one Holm family and (g) L1 is the only primary. Amend (g) section 0 so it cannot be read as authorizing longs.
5. **(d), operational window.** Dated note: the courtesy no-entry window is W2 = [t − 2 h, t + 4 h]; W1 is research only; the historical arm is labelled INSUFFICIENT (unproven).
6. **Already-specified FREEZE amendments**, hashed and logged before the event they govern: sampling byte K and the pool-price method for (a)/(b), before any outcome; (f) theta and m, before any day-31 evaluation; (h) vol-quintile cuts, from days 1–30, before later evaluation. Holdout evaluated once.
7. **S7 vs DEX cost sources.** No loosening. Jupiter, Jito tip floor, and GeckoTerminal stay unused for cost components unless Lead Brain confirms; otherwise DEX net is null and BLOCKED.
8. **(h) source.** If the alternative.me daily-pull approval is withdrawn, the spec is BLOCKED. Attribution to alternative.me stays next to any published figure.
9. **(c) contamination watch.** If the registered 14-day pump-pattern plan produces results first, disclose the overlapping dates 2026-11-19 to 2026-12-02 by amendment before this spec's holdout is scored.

No code for these specs runs until amendments 1, 3, and 4 (unknown handling, lower_bound, and F2 retirement) are hashed and logged. Courtesy tighten-only vetoes may be applied manually or on paper in the meantime; they are not test results and they never authorize an entry.
