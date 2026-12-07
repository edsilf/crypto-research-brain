# M-0072 X 'Grok + smart wallets' posts

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This is a review of public X posts describing a “Grok plus smart wallets” session, not a rule we ran. The posts describe a simulated session and do not include trade logs. Measured copy-follow tests in this catalog went the other way and lost money out of sample. We did not find a verified, followable edge in those posts.

| Field | Detail |
|---|---|
| Also known as | grok-smart-wallet-hype-posts |
| What it is | Review of X posts describing a Grok-plus-smart-wallet session. |
| Where the idea came from | Public posts. |
| Suggested by | Dec 3 research |
| Pre-registered / locked | not applicable |
| Run dates | Dec 3 review |
| PREREG file(s) | raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** The posts describe a simulated session and do not include trade logs. Measured copy-follow tests went the other way. Ledger: doesn't.
- **Results files listed:** raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: X posts claiming "AI + smart wallets" turned small stakes into thousands (hype classification)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: hype
papers_2026: n/a
binance_us: no direct execution path (research only); these posts are not evidence for any venue
legal: review required before person-level attribution; account handles are not named here
overseer_verdict: O1/O2/O3 all REJECT as evidence; O2/O3 ACCEPT the hype classification
---

# "Grok + smart-money wallets" profit posts on X — classified as hype

## Plain-English summary
A cluster of near-identical X posts (27 Nov – 4 Dec 2026, UTC dates) claims small stakes became large sums by having an AI agent watch "profitable smart wallets" (often "top 15 on Arkham") and buy when several accumulate the same memecoin. They share a template (all-caps swearing opener, "$X → $Y", a shortened link, "I connected Grok AI to my trading setup"). Re-fetching the posts this revision shows they also share one fomo.family referral link (expanded URL on the Dec 4 post: a fomo.family referral page advertising "10% off fees" with a promo code), and the Dec 4 post — and other template posts in the same fetch — contain the line "HERE'S HOW THE SIMULATED SESSION PROGRESSED". That is direct evidence of a referral funnel and of self-described simulation, not an inference from template similarity alone (correction to the first draft). None shows a verifiable trade log, sample size, fees, slippage or losing trades. This should not be used as evidence for smart-money following. A separate "news-style" item already said its figures "have not been independently confirmed", and its own trade counts do not add up.

## Examples read (public X posts via the x API; dates are API UTC dates; text truncated; handles not named)
| Date (UTC) | America/Denver | Claim in text | Link | Notes from re-fetch |
|---|---|---|---|---|
| 2026-11-27 | 2026-11-27 (UTC-7) | "$200 → $18,640 10am … monitor 25" wallets | https://x.com/i/status/2126344013905076381 | Same fomo.family referral link; "SIMULATED SESSION" present in the fetched payload |
| 2026-11-29 | 2026-11-28 evening / 11-29 | "$200 → $17,920 10am" | https://x.com/i/status/2127002084872470729 | Same referral link; "SIMULATED SESSION" present in the fetched payload |
| 2026-12-01 | 2026-11-30 evening / 12-01 | "$150 → $3,620 10:15am" | https://x.com/i/status/2127753677880320387 | Same referral link |
| 2026-12-04 00:09:39Z | 2026-12-03, 5:09 PM America/Denver | "$150 → $8,640 11am" | https://x.com/i/status/2128642856277409856 | Full text re-read: "HERE'S HOW THE SIMULATED SESSION PROGRESSED" with a stepped balance path; entities include the fomo.family referral URL and "Get 10% off fees using referral code [code omitted]" |
| 2026-11-29 | 2026-11-29 | News-style summary: "$65 into $4,380 overnight, according to its author … have not been independently confirmed … scanned 1,340 new token pairs. 169 passed its filters, and it opened 138 trades" | https://x.com/i/status/2127080733252432250 | Full text also says "The result was 79 wins and 41 losses." 79 + 41 = 120, which is not 138 (18 trades unaccounted). Overseer 1 notes the posting account was created 2026-10-14 with 6 followers (I am not repeating the handle). Already marked unconfirmed in its own text |

A previously listed 2026-11-27 "$74 / exit liquidity" post and other same-template posts in the original search are the same class; they are not re-tabulated here. I am not computing a return rate because no population of trades is given (not measured).

Counter-voice from the same original search (vendor, not hype-proof either): a HoodHunt post, 2026-12-02, "their PnL isn't your PnL" https://x.com/i/status/2128174078158942384 (vendor post promoting its own product; content beyond the sentence not read).

## Evidence class
(c) screenshot / self-described simulated-session profits, plus a referral funnel. No sample, no period, no costs, no trade log.

The first draft said coordination by one operator was "an inference from template similarity, not verified." That line is withdrawn. What the posts themselves show, at the post level and with no attribution to a person, is a shared fomo.family referral link and a self-described "simulated session".

## Why it conflicts with measured evidence
- Gafarov (2610.39458, 2026-10-29, single-author preprint, not confirmed peer reviewed): a follower at the earliest group signal loses money out of sample in all 32 configurations and does no better than random entry.
- Jia & Sun (2610.34754, 2026-10-26, preprint, not confirmed peer reviewed): live copy test lost 3.04 USDC across 20 purchases; paper profit flipped negative excluding one event.
- Gafarov (2611.11436): hindsight team-following results are "not executable profits".


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0072.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0072.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L29; e.g. “/ 8 / [X "Grok + smart wallets" profit posts](../raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md) / Templated ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 1 line(s): L56; e.g. “See 2026-12-03-whale-x-grok-smart-wallet-hype-posts.md. Those posts label themselves a "SIMULATED SESSION" and” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L15; e.g. “- 2026-12-03-whale-x-grok-smart-wallet-hype-posts.md” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/whale-0xgull-insider-wallets.md` | mentions 1 line(s): L24; e.g. “- Read from: `references/2026-12-04-linked-articles-audit.md` (sections 3.10, 4.9) and `raw/research/2026-12-0” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L226, L233; e.g. “### X 'Grok + smart wallets' posts” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L168; e.g. “- **Related pages:** [VARIANT-B-whos-buying-FORWARD-ONLY.md](../backtests/round2-2026-12/variants/VARIANT-B-wh” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L489, L1231; e.g. “- **Evidence:** `dashboard/what-works.md` (Smart-money copying; Unique-wallet growth; X 'Grok + smart wallets'” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L622; e.g. “/ M-0072 / X 'Grok + smart wallets' posts / descriptive only / descriptive-only entry: no locked rule set or c” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L140; e.g. “/ M-0072 / X 'Grok + smart wallets' posts / descriptive only / descriptive-only entry: no locked rule set or c” |

Trail size: 10 items. FINDINGS.md conclusion IDs mentioning this method: C-25.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×1; Research note ×3; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
