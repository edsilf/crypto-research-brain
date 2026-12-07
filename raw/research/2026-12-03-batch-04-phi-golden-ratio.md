# Batch 04: Phi / golden ratio in markets (index)

- Date: 2026-12-03
- Topic: D. Winter's phi-market claims; Fibonacci retracements, time cycles, Elliott Wave; a crypto test on BTC/ETH/SOL
- Status: overseer-reviewed. All three Overseers closed phi/Fib for trading. v2 is evidence cleanup only. This index records their verdicts and the cleanup.
- Requested by: The Owner, via Lead Brain (CFO)
- Researcher notes live under `<brain-root>/raw/research/`. Overseer reviews were not edited.

## Bottom line

- **D. Winter's market material is thin.** It is an essay (1996, expanded later), chart screenshots (2009–2010 data), and a paid signal service. FractalWave's "70% to 85%" line is on the how-it-works page (re-verified in the HTML on 2026-12-03); the homepage banner says "Results up to 70% Success Rate!" — those two figures are inconsistent. The same site's 2019 hypothetical, pre-commission numbers show a 55.2% win rate. SPRING 96 is present in the raw HTML of goldenmean.info. I found no independent check of Winter's work.
- Rigorous tests of Fibonacci levels and ratios in stocks are negative (Batchelor & Ramyar 2006; Tsinaslanidis et al. 2022). One 2022 preprint (Shanaev & Gibson) is positive and unreplicated; do not quote a single annual-return figure for it — paperswithbacktest.com's 6.8%/yr conflicts with Quantpedia's 37.35% for the same study and window.
- **The pre-registered crypto test** (Coinbase BTC/ETH/SOL, daily since 2015 and hourly since 2019, 30% chronological holdout) found **no Fibonacci edge** after Holm correction, in v1 or v2. Raw holdout p-values were 0.17–0.88 in v1 and 0.17–0.95 in v2; Holm caps each of them at 1 (that is a cap, not a measured p of 1).
- Report **gross first**. On hourly data the 0.618 rule's gross mean is about **−0.01% to −0.02%** per trade in frozen v2 long-only (n=118), or −0.012% in v1 long+short (n=628). The old −0.71% net headline is almost entirely the assumed 0.70% Kraken-based cost. A Binance.US fees+slip case (0.12%) leaves v2 1h long-only at **−0.14%**/trade, CI still including zero.
- **Daily is underpowered** (v1: 17 long+short trades; v2 primary: 9 long-only; 63 T1 touches). The minimum detectable bounce effect is about 13 pp. Say "no evidence on daily," not "no edge on daily." Hourly is the powered sample and shows no edge (T1 slightly worse than placebo).
- A v2 amendment that dropped 413 SOL (plus 18 BTC and 18 ETH) flat zero-volume hourly bars and the partial 2026-12-04 daily bar left the conclusion unchanged. 1h T4 long-only gross moved from −0.016% to −0.084%; Holm still caps at 1.
- **Phi/Fib is closed for trading.** v2 and the amendment are documentation and evidence cleanup, not a path to a live rule.

| File | One-line takeaway | Evidence strength |
|---|---|---|
| `2026-12-03-phi-d-winter-golden-ratio-markets.md` | Winter claims phi is "the only path to predictability in the stock market." He gives no rule, no sample, and no test, and no one has checked it independently. "70–85%" and SPRING 96 were re-verified in page HTML. | **hype** |
| `2026-12-03-phi-fibonacci-retracements.md` | Peer-reviewed and long-sample tests find prices don't stop at Fibonacci levels more than at arbitrary ones. One SSRN preprint is positive and unreplicated; its third-party 6.8%/yr and 37.35% summaries conflict. | **weak** |
| `2026-12-03-phi-fibonacci-time-cycles.md` | Essentially untested; the one rigorous test (Dow, 1915–2003) found no Fibonacci time-ratio clustering beyond chance. A density-matched null on our 1h crypto sample can look marginally interesting because of ratios near 1.0, not phi. | **weak** |
| `2026-12-03-phi-elliott-wave.md` | Fibonacci wave ratios fail a bootstrap test. The audited timing record of *The Elliott Wave Financial Forecast* (not a personal Prechter account) is poor: Hulbert 2000–2016 traders −5.40%/yr, max drawdown −70.38%. Counts are subjective. | **weak** |
| `2026-12-03-phi-round-numbers-self-fulfilling.md` | The real effect behind "levels work": orders cluster at round numbers and published levels (Osler 2000/2003). Measured for FX 1996–2000 only; **untested in crypto**. Not about phi. Spec A is in `batch-04-phi-test/backtest-specs.md` and was not run. | **moderate for FX 1996–2000; none/untested for crypto** |
| `2026-12-03-phi-crypto-test.md` | Pre-registered BTC/ETH/SOL test, v1 and v2: Fib levels and phi time ratios do not beat placebos after Holm. Report gross first. Daily underpowered; hourly powered and null. | **measured, null result** |

Code, data, CSVs, charts, hashed pre-registrations: `batch-04-phi-test/`. Central hash log: `<brain-root>/backtests/PREREG-LOG.md`.

## Overseer verdicts (all three; recorded 2026-12-03)

Reviews were not edited. Paths:

- Overseer 1: `<brain-root>/raw/reviews/overseer-1/2026-12-03-batch-04-phi-golden-ratio-verdict.md` (plus `batch-04-audit/`)
- Overseer 2: `<brain-root>/raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` (plus `batch-04-audit-scripts/`)
- Overseer 3: `<brain-root>/raw/reviews/overseer-3/2026-12-03-batch-04-phi-golden-ratio-review.md` (work in `<workspace>/overseer3-batch4/`)

| Overseer | Trading / research verdict | On the crypto test |
|---|---|---|
| Overseer 1 | **SHRINK.** Accepts the negative finding. | Reproduced the reported run byte-for-byte; no lookahead. Daily underpowered. Runtime of the reported v1 run ~31–32 s. |
| Overseer 2 | **SHRINK / research only.** | **ACCEPT as a valid null.** Same no-lookahead reading. Flagged the T3 density-matched-null caveat (1h raw p ≈ 0.055 driven by ratios near 1.0, not phi), SOL placeholder bars, partial last daily bar, clipping confined to three 2017 train bars, wording of Holm p=1.00, gross-first / Binance.US costs, Hulbert attribution, Shanaev vs Quantpedia, and daily power (~13 pp). |
| Overseer 3 | **SHRINK.** REJECT Winter / Fib levels / Fib time / Elliott as trading rules. | **ACCEPT the null as evidence.** Reproduced; no lookahead. |

Agreement: nothing in this batch advances to paper or live trading. Phi is closed for trading. The only mechanism with a documented (non-phi) effect is round-number / published-level order clustering in FX, which remains untested on crypto; a spec was written and not run.

## Overseer responses (what was applied)

Applied in the notes and in v2 / the amendment:

- Reword "Holm p = 1.00" to "raw p 0.17–0.88 (v1) / 0.17–0.95 (v2), Holm caps at 1."
- Report gross first; add a Binance.US cost case (0.02% fees only and 0.12% fees+slip) next to the Kraken 0.70% case.
- Restate the T3 time-ratio null caveat (density-matched 1h raw p ≈ 0.055 is about equal-length legs, not phi).
- Flag and, in a hashed amendment, drop 413 SOL + 18 BTC + 18 ETH flat zero-volume hourly bars and the partial 2026-12-04 daily bar.
- State that wick clipping hit only three 2017 train bars (dates in the test write-up).
- Attribute Hulbert −5.40% to *The Elliott Wave Financial Forecast*, not to Prechter personally.
- State that Shanaev's third-party 6.8%/yr conflicts with Quantpedia's 37.35%; quote neither as the paper's result.
- Index daily as underpowered (min detectable bounce ~13 pp; 17 daily trades in v1), not "no edge."
- Correct v1 runtime to about 31 s; the first run had already finished, it was not killed mid-run. Run 1 daily T3 holdout raw p was 0.019 (Holm 0.152).
- Immutable hashed pre-registration in PREREG-LOG.md; dated amendments only. v2's design hash predates the v2 run; the log row was delayed and is disclosed as such. v1's standalone hash is post-hoc.
- v2 design fixes: long-only primary, mid-grid canonical X, all-grid report, block-bootstrap CIs, train-scan embargo, neighbour-matched T3, limited Kraken daily replication.
- Re-verified FractalWave "70% to 85%" and SPRING 96 in page HTML after Overseer 1 did not see them in a rendered fetch; kept the quotes and disclosed the miss.
- Replaced the long Tsinaslanidis quotation with the official abstract (the earlier long quote was not verbatim).
- Downgraded "round numbers: moderate" for crypto to untested; the FX finding stays moderate for 1996–2000 only.
- Backtest specs for round-number S/R and Winter FFT (including Overseer 1's seven FFT-design fixes) were written, hashed, and not run.

Disagreements / scope limits:

- Overseer 1 missed two Winter-site quotes in a rendered fetch; they are in the raw HTML. The quotes stay, with that disclosure.
- Round-number and FFT tests were specified, not executed, per the shrink instruction.
- v2 and the amendment do not reopen phi for trading.

## v2 holdout at a glance (canonical X; Coinbase; long-only primary)

Frozen v2 (runtime 60.4 s). Amendment in parentheses where it differs.

- 1d T1: 0.508 vs 0.462, 63 touches, CI [0.35, 0.68], raw p=0.276 (amendment p=0.280).
- 1d T4 long-only: n=9, gross +4.30%, 0.12% cost net +4.18%, raw p=0.171, CI [−12.2, +20.4]% — underpowered.
- 1h T1: 0.488 vs 0.504, 921 touches (amendment 914), CI [0.45, 0.53], raw p=0.947 — Fib below placebo.
- 1h T4 long-only: n=118, **gross −0.016%** (amendment n=117, gross −0.084%), 0.12% cost net −0.136% (amendment −0.204%), Kraken 0.70% net −0.716%, raw p=0.252 (amendment 0.318), gross CI [−0.93, +0.96]% (amendment [−0.98, +0.84]%).
- All eight Holm-adjusted p-values cap at 1, in frozen v2 and in the amendment. Conclusion unchanged from v1.

Full numbers, changelog, hashes, and reproduction steps: `2026-12-03-phi-crypto-test.md` sections 7–10.

## Suggested next steps

Phi/Fib is closed for trading by all three Overseers. Do not treat a further Fib tweak as a live-rule candidate.

If the Owner wants more research later, the already-written, hashed, unrun specs are: (1) an Osler-style round-number / published-level test on hourly BTC/ETH (the only idea here with a documented mechanism, and only in FX); (2) a mechanical Winter spectral "phi coherence" test with Overseer 1's design fixes. Neither should be run without a new brief, and both must be hashed into PREREG-LOG.md before any test code runs.
