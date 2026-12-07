author: Backup Crypto Researcher, status: backup

# Batch 01 source checks (backup pass)

- **Date:** 2026-12-03 (box time America/Denver, MST)
- **Scope:** the "Needs Backup Researcher" list in `2026-12-03-batch-01-trading-timings.md`. I checked every figure that `2026-12-03-timing-*.md` and the batch-01 index cite from these sources. I did not edit any of the main researcher's files.
- **Saved texts and per-source notes:** `sources/` (all files start `2026-12-03-backup-`; each source has a `-NOTE.md`).
- **Rule followed:** no numbers or quotes are invented. Where I could not get full text I say so and give the error.

## 1. Retrieval summary

| Source | Got full text? | How / why not |
|---|---|---|
| F6 Memon et al., AIJMR | **Yes** (14-page PDF) | curl + browser user-agent on the landing page, found `papers/2026/4/1493.pdf` in its HTML, downloaded it (200, application/pdf, 404,408 bytes), `pdftotext -layout`. |
| F7 Shek, SSRN 7520320 | **No** (abstract only) | See log A. SSRN PDF is behind a Cloudflare challenge on every route I could use. |
| M2 Johansson & Vilhelmsson, SSRN 4478184 | **No** (abstract only) | See log B. Same SSRN block. Not in Lund's portals. |
| Glassnode primary | **Yes** (web article) | curl got 403; Firecrawl `firecrawl_scrape` (stealth proxy) returned the full text. |
| Bitfinex primary | **Yes** (web article) | curl + browser user-agent, 200. |
| Decrypt (secondary, for the E4 figures) | **Yes** | curl + browser user-agent, 200. |
| Tokenomist study | **Partly.** Located and dated, but the body is paywalled | See log C. Glossary text read in full; Part 1 body (the study itself) is subscriber-only; Part 2 (public) read in full. |
| Keyrock composite-event method | **Yes** | curl + browser user-agent, 200. The method is in the article body; there is no separate appendix. |

### Log A: F7 (SSRN 7520320), everything tried, with the result
- curl + Chrome user-agent: `papers.ssrn.com/sol3/papers.cfm?abstract_id=7520320`, `.../Delivery.cfm?abstractid=7520320`, `...&type=2`, `.../Delivery.cfm/7520320.pdf?abstractid=7520320&mirid=1`, `ssrn.com/abstract=7520320`, `www.ssrn.com/abstract=7520320`, `dx.doi.org/10.2139/ssrn.7520320`, `papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=10139696`: all **HTTP 403, "Just a moment..." (Cloudflare challenge)**.
- Firecrawl `firecrawl_scrape` (stealth, pdf parser) on the Delivery URLs: HTTP 200 but it returns the abstract page, not the PDF (same 4,956-character page both times). With `formats: ["file"]` and the enhanced proxy: error `not_a_file ... returned text/html`.
- Firecrawl `firecrawl_interact` (isolated browser, to click "Open PDF in Browser"): landed on "Performing security verification" (Cloudflare Turnstile checkbox). I stopped there and did not try to defeat the challenge.
- r.jina.ai reader proxy: returned the Cloudflare challenge page. archive.ph: connection failed (HTTP 000). scholar.archive.org: "Session Verification" page. base-search.net: bot check. ResearchGate search: 403 "Temporarily Unavailable". Google Scholar: 403 "Sorry...". Semantic Scholar API: 404 (DOI not indexed); Semantic Scholar search: 202 with empty body.
- web.archive.org: `.../web/2026/.../Delivery.cfm?abstractid=7520320` 404; availability API shows no snapshots for the Delivery URL; availability for the abstract page timed out. CDX query returned nothing.
- arXiv API (export.arxiv.org) returned HTTP 500 for all three queries (a paper by this title is unlikely to be on arXiv; I could not confirm). Zenodo search: 0 hits. OpenAlex: record exists (W7214449392), `pdf_url: null`, only a landing page; CORE has a Crossref-sourced record only.
- Crossref `api.crossref.org/works/10.2139/ssrn.7520320`: 200, abstract + metadata (saved).
- Firecrawl search for other copies/author pages: only the SSRN page. X search (`search_posts_all`) for "Conditional Arbitrage Capacity", the SSRN URL and "Helvin Shek": 0 results.

### Log B: M2 (SSRN 4478184)
- Same SSRN 403 Cloudflare challenge on `papers.cfm?abstract_id=4478184` and `Delivery.cfm/4478184.pdf?abstractid=4478184&mirid=1` (curl). Firecrawl stealth/enhanced with the pdf parser returned only the abstract page.
- Wayback: availability API gave a 200 snapshot of the abstract page (2026-09-22 09:29:44 UTC); fetched and saved. No snapshot of the PDF.
- Lund LUP (`lup.lub.lu.se`): the search API works (e.g. `q=Alchemy` 12 hits, `q=bitcoin` 5 hits) but returns no record for this paper. `q=Vilhelmsson` gives 120 publications (paged through; none with Bitcoin/FOMC/Alchemy in the title). The only Bitcoin-related LUP working paper is "What Drives Bitcoin Volatility?" (2018, different paper). `portal.research.lu.se` search "Bitcoin's Price Alchemy": **0 results** (via Firecrawl; curl was 403). Queries with spaces or "+" returned LUP "Invalid query" (HTTP 400).
- OpenAlex: single record (the SSRN DOI), no PDF location. X search: 0 results. No journal-published version found.

### Log C: Tokenomist
- Glossary page: curl 403, Firecrawl OK. `tokenomist.ai/research` and `/sitemap.xml`: curl 403; Firecrawl OK and listed the research articles.
- The glossary's "study" = Part 1, "Tokenomics Insight: When Token Unlocks Actually Move Price", 2026-06-29. Body is gated: `insights.unlocks.app/do-token-unlocks-crash-prices/` shows "This post is for subscribers only"; Firecrawl and the Wayback snapshot (2026-11-26) return only header and promo text. No way to read the peer-set method without a Pro subscription (not attempted: no purchase or signup).
- Firecrawl web search for public excerpts of the Part 1 method: only the glossary page.

## 2. F7: is the up/down-day split knowable at entry time?

**Not resolved. I could not get the F7 full text, so I cannot say whether the split is known at entry or only in hindsight.** What the abstract itself says (SSRN page and Crossref, identical):
- "events on up days revert by +1.88% over the next 24 hours, while events on down days continue by -1.74%"
- "the reversal pattern is conditional on market direction"; the proposed state variable is "whether the market moves with or against arbitrage capital".
- The abstract never says how "up day"/"down day" is defined or what window it covers, so the abstract does not settle look-ahead. The earlier caution (the split may use the day's own close) neither confirmed nor refuted. Keep it as the working assumption: do not use F7's split as an entry rule.
- Abstract also still says both "274 funding-rate extreme events across BTC, ETH, and SOL" and "13 coins" (confirmed on the SSRN page itself, so the inconsistency is the paper's, not a transcription error). The 274-event definition is not in the abstract. It is not comparable to F6's 867 extreme-negative events (BTC only, decile of a 180-day window).
- Not usable for the question: the abstract's "online learning" mention suggests a prediction exercise but I cannot tell if it addresses entry-time knowability.

## 3. Figure-by-figure checks

Legend: **confirmed** = matches the full text; **corrected** = value or wording needs fixing; **not found** = not in the full text I obtained, or full text unavailable. "Abstract-only" means I could verify the figure against the abstract but not the body.

### F6 (full PDF; pages are PDF = printed)
Cited in `timing-funding-rate-windows.md` (F6 bullet, risks), `timing-backtest-specs.md` (Test 3 spec), `batch-01` index.

| Cited figure / claim | Result | Evidence |
|---|---|---|
| Published 2026-08-29; AIJMR vol 4 issue 4 | **confirmed** | Landing page "Published On 2026-08-29", "Volume 4, Issue 4, July-August 2026". |
| Binance BTCUSDT perp funding 2019-09-10 to 2026-08-10, aligned with BTCUSDT spot at 15-min | **confirmed** | p.5 (adds times: 08:00 UTC to 16:00 UTC). |
| "Extreme" = bottom/top decile of the current rate's percentile in the prior 180 days | **confirmed** | p.6 eq. (1): mid-rank percentile from the preceding 180 days only; at or below 0.10 / at or above 0.90. Add: needs at least 300 prior observations (p.5). |
| Horizons 15m, 1h, 4h, 8h, 24h | **confirmed** | p.6. |
| Extreme-negative 24h mean +0.506% | **confirmed** | p.8, Table 2. N=867, median +0.219%, 55.13% positive. |
| Significant under t, Wilcoxon and directional-frequency tests, robust to FDR | **confirmed** | p.8: t p=0.000023, Wilcoxon 0.000103, binomial 0.002781; FDR ~0.000226 / 0.001025 / 0.027814. |
| HAC regression ~+0.491 pp extra 24h return controlling for 4h pre-settlement return | **confirmed** | p.10: +0.491, HAC p=0.00155 (Table 4: 0.0015). |
| Extreme positive funding: no comparable 24h effect | **confirmed** | p.8: +0.094%, 49.77% positive, t p=0.4627. |
| Abstract: "Non-overlapping 24-hour subsamples retain positive and statistically significant mean returns" | **confirmed, with detail the notes lacked** | Sec 3.6 (p.7) and Table 5 (p.11): every-third-settlement, three phases; 24h means +0.516% (N=278, p=0.0114), +0.406% (N=306, p=0.0379), +0.604% (N=283, p=0.0066). Wilcoxon is marginal in phase 1 (p=0.0901). The between-tail difference is NOT robust (Welch p 0.418 / 0.170 / 0.044). |
| Note: "per-horizon numbers other than the 24h mean, event counts ... were not read" | **now answered** | Event counts: 867 extreme-negative, 649 extreme-positive, 5,739 middle, 7,255 analysed (Table 1, p.6). Per-horizon extreme-negative means: 15m -0.014%, 1h +0.019%, 4h +0.054%, 8h +0.133% (none significant after FDR; 8h Wilcoxon p=0.0359 fails FDR) (p.8-9). |
| "No fees or spreads are netted" | **confirmed** | p.12: no transaction costs, entry timing, leverage, liquidations or slippage modelled; paper says it "does not establish a profitable trading strategy". |
| Spec: no look-ahead, uses only rates strictly before t, 180 calendar days | **consistent with F6** | p.6. F6 enters at spot at the settlement timestamp (eq. 2), i.e. zero latency and no spread. Spec should keep its own cost model. |
| Index/notes: "F6 and F7 disagree" | **partly corrected** | F6 says the positive 24h mean after extreme negative funding is robust, but F6 does not split by day direction and has 867 BTC-only events, so it neither confirms nor contradicts F7's split. |
| "Journal with author publication charges; rigor of review not verified" | **not verified further** | AIJMR's site menu lists "Publication Charges" and "Fees & Payment"; I did not check peer-review practice. |

### F7 (abstract only; full text not obtained)
| Cited figure / claim | Result | Evidence |
|---|---|---|
| Written 2026-09-24, posted 2026-09-26, single independent author | **confirmed** | SSRN page ("Posted: 26 Sep 2026", "Date Written: September 24, 2026", "Independent"). |
| 274 events across BTC, ETH, SOL, 2021-2026 | **confirmed (abstract)** | Abstract. Event definition: **not found** (full text unavailable). |
| Up days +1.88%, down days -1.74% over next 24h | **confirmed (abstract)** | Abstract. |
| Gap +3.62 pp, block-bootstrap 95% CI [2.60, 4.67]; +3.59 pp net of funding | **confirmed (abstract)** | Abstract. "Funding only, not trading costs" is the notes' gloss: **not found** in the abstract. |
| Positive in all seven shock windows, sign test p=0.00781; pooled +6.47 pp CI [4.45, 8.86]; 12 year-by-direction cells; 13 coins | **confirmed (abstract)** | Abstract. |
| "BTC, ETH, SOL" vs "13 coins" inconsistent | **confirmed** | Both phrases appear in the abstract. Not reconcilable without the PDF. |
| Look-ahead in up/down split unresolved | **still unresolved** | See section 2. |

### M2 (abstract only; full text not obtained)
| Cited figure / claim | Result | Evidence |
|---|---|---|
| Johansson & Vilhelmsson (Lund), SSRN 4478184; written 2023-06-14, posted 2023-06-15 | **confirmed** | SSRN page via Wayback: Date Written June 14, 2023; Posted 15 Jun 2023; 45 pages. Both authors are at Lund University. |
| Quote "FOMC and CPI announcements have a massive impact on Bitcoin's realized volatility and volume. However, this effect is a recent phenomenon, which started as inflation rose at the beginning of 2021." | **confirmed** | Abstract, verbatim. |
| "the initial FOMC price reaction tends to reverse during the following four hours"; large abnormal returns on FOMC announcement days | **confirmed (abstract)** | Abstract, verbatim. |
| Magnitudes, sample, reversal method | **not found** | Not in the abstract; PDF unavailable. The 4-hour-reversal regression in the notes (specs 2C / Test 4B) remains the researcher's own design, not M2's documented method. |

### Glassnode / Bitfinex / Decrypt (ETF outflow and basis unwind), cited in `timing-etf-flow-timing.md` (summary, E4) and the index
| Cited figure / claim | Result | Evidence |
|---|---|---|
| Glassnode: closed CME shorts since early October ~40% of the coins ETFs shed | **confirmed** | Glassnode, "Selling Without a View". |
| It is an upper bound, not a measurement | **confirmed in both primaries** | Glassnode: "Up to that share of the outflow could be this trade unwinding". Bitfinex: "Not every closed short was part of a basis trade, so 41 percent is an upper estimate". The notes' "up to ~40%" wording is right. Decrypt's sub-head ("roughly 40% ... reflects hedge funds unwinding") is looser than both primaries; do not cite the sub-head. |
| Bitfinex ~41%; leveraged funds' CME shorts smallest since March 2023 | **confirmed** | Bitfinex: 65,900 BTC (6 Oct) to 30,000 BTC (24 Nov) = 35,900 BTC, vs 86,700 BTC that left the ETFs, = about 41%. Add this window; Glassnode's window is only "since early October" / "the same weeks". Measured on different data (CFTC leveraged funds vs Glassnode's series), so the two numbers are not independent confirmations of one measurement. |
| Both: CME open interest at multi-year lows | **confirmed, with differing dates** | Bitfinex: 84,800 BTC, lowest since October 2023. Glassnode: lowest since November 2023. |
| Glassnode: average ETF holder ~25% underwater | **confirmed** | Glassnode, "Selling After the Drop". |
| Bitfinex: $8.1 billion realized losses in one week | **confirmed, wording refined** | Bitfinex: "Realised losses totalled $8.1 billion in the seven days to 1 December". |
| IBIT accounts for the bulk of recent redemptions | **confirmed** | Bitfinex: IBIT $3.59B of $4.18B (86%) over 10 sessions to 1 Dec. |
| "a 10-day streak that hit $314.4 million on Dec 1 (Decrypt's tracker)" | **corrected (clarify)** | Decrypt's sentence is ambiguous. $314.4M is most likely the Dec 1 single-day net outflow, not a streak total: Bitfinex gives IBIT -$398.4M and the other 11 funds +$84.0M on 1 Dec, which nets to -$314.4M (my arithmetic, an inference). The 10-session streak (17 Nov to 1 Dec) totalled $4.18B per Bitfinex. |
| November worst month on record, ~$6.2B pulled vs prior high $4.51B (June) | **confirmed against Decrypt only** | Decrypt. Glassnode confirms "largest monthly outflow since launch" but gives no dollar figure; Bitfinex has no monthly figure. The dollar amounts are not in the primaries I read. |
| BTC ~ $59,900 on Tuesday, down ~25% over the month | **confirmed against Decrypt** | Decrypt. Bitfinex: November closed $59,610, down 23.2% (a different measure). |
| Decrypt date 2026-12-02; "Yahoo reprint 4:16 PM EST" | **partly checked** | Decrypt dated Dec 2, 2026 (confirmed). The Yahoo reprint time was not checked. |
| Primaries dates | **added** | Glassnode published 2026-12-01 16:35 UTC (09:35 Denver) per page metadata; Bitfinex 2 Dec 2026. |
| DWF "about a fifth hedged through CME basis" | **not checked** | Outside this backup list (DWF is not one of the assigned sources). |

### Tokenomist, cited in `timing-token-unlocks.md` (U2, risks) and the index
| Cited figure / claim | Result | Evidence |
|---|---|---|
| One-month pre-event median -14.7% (p<0.001, n=164); two-week -9.1% | **confirmed (glossary summary)** | Glossary page. Study body paywalled, so not checked against Part 1 itself. Glossary calls them "descriptive rather than controlled". |
| Raw one-month median across 236 events -16.26% vs Bitcoin; 72.5% closed lower | **confirmed (glossary)** | Same. Part 2 independently confirms the 236 figure ("read 236 of those dates"). |
| Matched non-unlocking peers: established -2.57% (p=0.42), new -16.02%, overall -4.85%, control -1.07% (p=0.47) | **confirmed (glossary)** | Same. |
| Single market cycle; cannot settle whether a tradeable edge survives costs | **confirmed (glossary FAQ)** | Same. |
| Size relative to a thin float drives the drop, not insider vs community | **confirmed (glossary)** | Same. |
| U2 date "not captured" | **added** | Study (Part 1) published 2026-06-29. The glossary page itself carries no date. |
| Peer-set construction (the open item) | **not found** | Part 1 body is subscriber-only (see log C). Part 2 uses a different design (own-coin baseline), so it does not answer it. |
| "U2 tracks 164-236 events" | **consistent** | 236 tracked events; 164 is the n behind the pre-event medians; the page does not say why 164 < 236 (not found). |

### Keyrock, cited in `timing-token-unlocks.md` (U1, risks)
| Cited figure / claim | Result | Evidence |
|---|---|---|
| "16,000+ unlock events across 40 tokens"; 30 days before/after; ETH-normalised | **confirmed** | Keyrock "Conclusion" and "Normalising with ETH". |
| 90% negative; 2.4x; team -25%; ecosystem +1.18%; $600M/week | **confirmed** | Keyrock "Key takeaways". |
| 14-day stabilisation; volume peaks 28 or 14 days prior; Huge as good as Large; first-day volatility subsides within 14 days; beyond 7 days correlation weakens | **confirmed** | Keyrock, "Size isn't everything" / "Cliff vs Linear divide". |
| Date "~Dec 2024 (inferred)" | **confirmed** | Page schema: published 2024-12-05T12:45:06Z. |
| "does not give ... event counts per bucket" | **corrected** | It gives one: "data from 106 events" for investor unlocks. No other bucket counts, no confidence intervals, no non-unlock baseline (confirmed). |
| Open item: how the 16,000 "composite events" are built and whether they are independent | **answered: they are not independent** | "Composite events" = each vesting schedule split into discrete tranches (cliff plus each linear tranche, e.g. 12 events from one team allocation); 16,000 events over 40 tokens is about 400 per token (my arithmetic). Many are back-to-back monthly tranches whose 30-day pre/post windows overlap; Keyrock itself says "The unlocks preceding the next linear one can affect our analysis" and "this method isn't perfect", and controls only with a prior-month median. So the effective sample is far smaller than 16,000 and the 90% figure counts overlapping windows. Effective n is not reported. No appendix exists. |

## 4. Changes the main researcher may want to make (I did not edit their files)
1. F6: replace "I still have only the abstract" with the counts and non-overlap method above (867/649 events; three every-third-settlement phases; N 278/306/283). Cost-free results only.
2. F6/F7: the notes' "F6 and F7 disagree" should say that F6 does not condition on day direction, so they are not directly comparable.
3. F7 and M2: remain abstract-only; leave on the backup list as "SSRN Cloudflare-blocked".
4. ETF note E4: clarify that $314.4M is likely the Dec 1 single-day net figure; add Bitfinex's window (6 Oct to 24 Nov, 35,900 of 86,700 BTC) and the primaries' own "upper estimate" wording.
5. Unlock note: cite Part 1 (2026-06-29) as the study behind the glossary figures and state the body is paywalled; fix "no event counts per bucket" (106 investor events); Keyrock's "composite events" overlap.
