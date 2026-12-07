# Backup batch: D. Winter phi/golden-ratio deep dive (index)

- Date: 2026-12-03
- Topic: A deeper pass on D. Winter's phi market work, built on batch 04 without repeating it: primary and archived sources, his published description of the method, the physics it rests on, and pilot crypto tests of a mechanical reading of his description
- Author: Backup Crypto Researcher
- Status: backup draft-for-overseer-review; **revision 2026-12-03** (after Overseer 1/2/3 SHRINK reviews; change log at end)
- Requested by: The Owner, via the parent bot. The Owner's only words on this, to Lead Brain (2026-12-03 21:38 MST): "research … the scientist D. Winter's thing on the phi ratio with stock markets, and definitely try that with crypto." That chat has no Winter, phi or Fibonacci links.

## Bottom line
- **Winter's market claims are about stocks and forex, never crypto price.** The only crypto mention is a Dec 20, 2016 paragraph calling Bitcoin "a more efficient way to share."
- **Read mechanically, his published description is a Fourier dominant-cycle forecaster** (his actual math is secret by his own 2011 MOU). Take an FFT over about 200 days, act only when the top 1–3 cycles exceed a power threshold, extend them in phase, and exit after half a cycle. Phi enters as an optional "harmonic ratio" filter and as the story of why it works. In his 2014 video explaining the method, he never says golden ratio, phi or Fibonacci.
- **The only performance evidence is vendor material:**
  - "19 of 20" stock picks (the top 20 of 500 by harmonic strength; the outcome is an unlogged "appear to have shown" judgment with no list, dates, returns or baseline; charts 2009–2010);
  - hypothetical EURUSD 5-min equity curves, 2008–2013;
  - a 2014 investor pitch ("80% there … looking for investor(s)");
  - the later fractalwave.works hypotheticals, already in batch 04.
  - Nothing is audited, and no independent test exists.
- **v1 pilot** (mechanical reading, daily): no evidence of an edge; underpowered, degenerate rule (inconclusive). 17 holdout trades, 16 of them plain 50-day holds; always-long beat it (+5.97% vs +3.15% gross); t-test p 0.316; MDE about +12.5 pp per trade.
- **v3 pre-registered test** (long-only, 4h, 4 windows, interior peak, stop/target version, Binance.US costs, drift-matched/random-flag/momentum/surrogate baselines): no cell passes. Holdout excess vs always-long ranges from −0.39% to +0.33% per trade (A) and −0.12R to +0.03R (B); all Holm p = 1.0; p_shift 0.39–0.89; p_surr 0.37–0.60. Momentum (trailing 50-bar return > 0) beat the rule in every holdout window (not in every train window). n = 15–75 < 100, so it is inconclusive by the frozen rule.
- **The phi-between-harmonics idea:** on a 200-day spectrum it is mostly an artifact of FFT bin ratios (3/2, 2/1 …). With a cleaner peak method, phi-ratio days did no better than 43 placebo ratios in the holdout.

| File | One-line takeaway | Evidence strength |
|---|---|---|
| `2026-12-03-backup-phi-winter-primary-sources.md` | Dated map of everything Winter published on markets (1996 essay → 2011 MOU with the exact method and "secret" math → 2020 PDFs). No crypto price claims; "19 of 20" refers to the top 20 of 500 by harmonic strength, judged by an unlogged "appear to have shown" reading | **hype** |
| `2026-12-03-backup-phi-winter-fractalwave-forecast-2013-2015.md` | The archived investor-pitch site and the 2014 video. The method is plain FFT cycles; the only record is hypothetical EURUSD curves with no stated costs or capital | **hype** |
| `2026-12-03-backup-phi-winter-physics-basis.md` | Planck × phi^N "hydrogen radii" arithmetic reproduces, but misses the Bohr radius (N = 117.30). Steorn example failed a Steorn-convened jury (2009). Critiques dated 2019. "Proof" includes an AI-chatbot rating | **hype** |
| `2026-12-03-backup-phi-winter-harmonic-pilot-test.md` | v1 pilot plus v3 pre-registered test of a mechanical reading of the method: no evidence of an edge, underpowered (inconclusive). Includes Backtester-grade designs (phase-randomized surrogates, volume and cepstrum variants, Kraken replication) | **weak** (measured null, low power) |

Pilot code and outputs: `backup-phi-winter-pilot/`.

## What's new vs batch 04
- 2011 MOU giving the method's five components, the business model (licensing, "commission on gains") and the "mathematic details will remain secret" clause.
- The "untested" Teemant note dated to about 2011-01-05, via Wayback directory listings.
- fractalstock2.pdf's "19 of 20" claim.
- FractalWaveForecast.com (2013–2015): equity curves, demo account, fundraising.
- The 2014 video transcript (UNVERIFIED), in which phi does not appear to be spoken.
- Bitcoin 2016 mention.
- Physics claims checked numerically; Steorn outcome; dated critiques; Tenen v. Winter.
- A run of the spectral test that batch 04 designed but did not run, plus the bin-artifact finding.

## Sources I could not reach
- danwinter.com/factfind.html and depoexcerpts.html (court findings pages): unreachable (HTTP 500 over http, no response over https). Not quoted.
- fractalpathways.com: the Wayback 2014-09-18 snapshot is a hosting error page.
- Live fractalwaveforecast.com: unreachable (HTTP 500 over http, no response over https). The 2025 Wayback capture is a parked "site not found" page. 2014–2018 Wayback captures were used instead.
- Wayback CDX full-listing API: 504 timeouts on the first tries. The availability API and id_ snapshots worked.
- X: no D. Winter account with market posts found. Fractalfield could not be confirmed as his.

- Correction: goldenmean.info pages return HTTP 500 over plain http from this box but **200 over https**. My earlier fetches used https and worked; it is not a dead site.

## Prereg record
`backup-phi-winter-pilot/prereg_hashes.log`:
- v1 PREREG.md: hashed retroactively (1c6caaf2…). It was edited at 21:57:50, after the 21:53 runs; see AMENDMENT-2026-12-03-v1-prereg-record.md.
- v2: frozen and never run (c19b4d6f…).
- v3: f628dbc3…, with amendments a1 and a2.

## Change log (revision 2026-12-03)
- Headline changed from "no edge" to "no evidence of an edge; underpowered (inconclusive)"; "his method" changed to "mechanical reading".
- "19 of 20" reworded (selected by harmonic strength, not outcome).
- Added the v1 honest-reporting figures and the v3 test results.
- Steorn jury: convened by Steorn. The http/https 500 note is corrected. The video transcript, reddit and DoseNation items are marked unverified by the Overseers.
- FractalWave copyright is 2013-2014 on the 2014 home capture.
- Disclaimer quote, equity-curve values and the BTC 2,232 of 3,956 count are now sourced (see the notes and verify_v1_2026-12-03.log).

- 2026-12-03 22:53 MST (Overseer 1 phi re-review): index wording for "19 of 20" now matches the body; the video claim is marked unverified.

## Addendum 2026-12-03 ~22:52 MST (box clock) (Overseer 2 and 3 re-reviews; append only, frozen files untouched)
- Wording: the topic line now says "mechanical reading of his description" instead of "his real method". The momentum comparison is now scoped to "every holdout window".
- New descriptive-only output (not a test): `backup-phi-winter-pilot/v3_desc_out/`. It covers v3 worst trades, max loss, 0.5%-risk position sizes for version B, and the long-short version of A. Its numbers are summarized in the pilot-test note addendum. Hashes are in `prereg_hashes.log`.
- Next-prereg cost rule (stricter Overseer 3 floor): primary pass/fail cost = max(all-in, 0.70% RT), with a 1.40% 2x hurdle. Overseer 1/2's 0.14% (BTC/ETH) and 0.18% (SOL) RT go in as sensitivity. v3 used 0.154%; that does not change its result.
- Overseer 3 verdicts: still SHRINK. The cycle/phi rules and version B are REJECT for real money; offline work is OK.
- 2026-12-03 23:02 MST: Version A has no live stop, so it can't be sized at 0.5% risk and isn't admissible (Overseer 2). Future preregs need an intrabar hard stop with gap handling.
