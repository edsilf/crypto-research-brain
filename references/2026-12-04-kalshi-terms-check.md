# Terms check: Kalshi public market-data API (keyless) and kalshi.com data, for the prediction-markets study

Written: 2026-12-05 ~00:05 MST (box clock America/Denver). Author: Crypto Researcher (executor). Paper / research only. Not legal advice; this is a reading of public text.
Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u), item 4 PREDICTION-MARKETS; decisions/2026-12-04-lead-brain-written-approvals.md items 15-16 (a free keyless background source needs a logged terms check first; a FLAG or FAIL means do not use).
Question: may the desk read Kalshi's keyless endpoints (https://external-api.kalshi.com/trade-api/v2 or https://api.elections.kalshi.com/trade-api/v2: /markets, /events, /series/{s}/markets/{t}/candlesticks, /historical/...) or the kalshi.com site data to collect point-in-time crypto-contract prices for research, with no Kalshi account?

## Pages read
| URL | Fetched (MST) | HTTP | sha256 | Note |
|---|---|---|---|---|
| https://kalshi-public-docs.s3.amazonaws.com/Kalshi-Developer-Agreement.pdf (v1.1) | 2026-12-04 23:58:53 | 200 | `9d3e33685c0f0a88d23895685107975b0745283aac96f8bf7d202f5ae4dc1fa6` | Read in full (pdftotext). Saved: 2026-12-04-us-derivatives-prediction-markets-access-data/pages/kalshi-dev-agreement.{html,txt} |
| https://docs.kalshi.com/getting_started/quick_start_market_data | 2026-12-04 23:58:53 | 200 | `d65e6023b45c6a84af06022a4108e8247bc9195752a4218925856c65987a1234` | Docs confirm unauthenticated market-data requests work. |
| https://kalshi.com/docs/kalshi-fee-schedule.pdf | curl 2026-12-04 23:57:01 = 429; read via WebFetch ~00:01 MST | 429 / WebFetch text | curl body `841ae44036d4af8c570ab493f4167024c1754404d7da67a45348898ec9cc2e66` (429 page) | Fee schedule "Last updated and effective: July 7, 2026"; excerpt in 2026-12-04-us-derivatives-prediction-markets-access-data/webfetch-excerpts.md |
| https://kalshi.com/regulatory/terms-of-use | curl 23:57:01 = 429; WebFetch returned only the page title | 429 | `80f1657a50442efd84555df9c7d020850a393b25f6bd16737d0489d8c7a733bb` | Member terms NOT READ (not measured). |
| Secondary: https://kirha.com/guides/kalshi-api-public-market-data (WebFetch ~00:02 MST) | - | 200 | not saved | Third-party summary; states the kalshi.com "Data Terms of Service" say "personal, non-commercial use, no scraping, and no use of the data in machine learning or AI". The Data ToS itself was NOT read (claim). |

## Exact clauses (Developer Agreement v1.1)
- §1: "Accessing or using Kalshi's API shall be considered a binding acceptance of this Agreement."
- §3: "Use of Kalshi APIs is expressly limited to facilitating a members own trading on the Exchange; all other usages are disallowed and may result in account suspension."
- §3.1 prohibits "Collecting, caching, aggregating, or storing data or content accessed via the API except for purposes of facilitating your own trading on Kalshi."
- §3.5 prohibits access "for any other benchmarking or competitive purposes."
- §4.1.1: "You must be a Member of Kalshi's Exchange and comply with Kalsh's Rulebook."

## Verdict: FAIL (do not use)
The keyless endpoints are technically open, but the agreement that binds any API use limits it to a member's own trading and bans storing data for anything else. The desk has no Kalshi account (and may not open one), and a calibration study is storage for research, not own trading. The third-party summary of the site Data ToS (no scraping, no AI use) points the same way.
Consequences: no Kalshi price history is pulled; no Kalshi calibration; Kalshi is excluded from the forward prereg's snapshot set. Kalshi's public PDFs (contract terms, fee schedule, help pages) were read as documents only, for the rules and fee facts in the access report.
Re-open only if Kalshi grants written permission, or if the Owner opens a Kalshi account and approves API use for his own trading (then the §3 purpose test needs a fresh ruling by Lead Brain).
No Kalshi API endpoint was called for this check or for the study.
