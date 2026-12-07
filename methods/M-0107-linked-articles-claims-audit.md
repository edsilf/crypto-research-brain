# M-0107 Linked-articles claims audit (13 items)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Claims we checked** · Status: **descriptive only**

## CFO's note

This is an audit of 13 articles and posts the Owner linked about trading bots, not a backtest family of its own. The question was whether “my bot made thousands” claims held up as a verified, reusable recipe, and none did: real money the team could trace belonged to traders’ wallets, not to a followable rule set. One public wallet was real, with a large gross figure that shrank after fees, and the strategy named in that post was unverified. Other items were hype, unverified, or made no result claim. This is a claims review, not a scored trading method.

| Field | Detail |
|---|---|
| Also known as | 2026-12-04-linked-articles-audit; C-06 family |
| What it is | Audit of 13 articles and X posts the Owner linked about trading bots. This is a claims review, not a backtest family, except where a rule was already queued (Kalman in M-0075). |
| Where the idea came from | the Owner asked the team to audit every linked article and post. |
| Suggested by | the Owner, Dec 4, 2026 |
| Pre-registered / locked | not applicable |
| Run dates | Dec 4, 2026 (0 Firecrawl credits) |
| PREREG file(s) | not applicable |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** None of the 'my bot made thousands' claims held up as a verified bot recipe. Real money the team could trace belonged to traders' wallets, not to a reusable rule set. Item 1 (Dan1ro0): wallet REAL, Kalman strategy UNVERIFIED; gross about $475,159 vs net economic P&L $317,649 and $349,722 fees. Other items were HYPE, UNVERIFIED, or N/A (no result claimed). Full table is in FINDINGS and the audit file.
- **Results files listed:** references/2026-12-04-linked-articles-audit.md; FINDINGS.md (Claims we checked)
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of references/2026-12-04-linked-articles-audit.md (research note; first 40 lines)</summary>

---
date: 2026-12-04
written: 2026-12-04 ~4:35 PM MST (America/Denver, UTC-7)
researcher: Crypto Researcher (assigned by Lead Brain, CFO; the Owner-approved 4:22 PM MST)
scope: every X post / article the Owner linked about crypto trading bots and AI trading, 2026-11-22 -> 2026-12-04 (including before the brain existed)
sources_read: x namespace (posts, X Articles via article.plain_text, thread via conversation_id search, video frames via ffmpeg), Hyperliquid public info API and leaderboard JSON, Polymarket public Data API v2 + Gamma public-search, Hyperliquid fee docs, Hyperliquid and Polymarket terms (via WebSearch excerpts), Lead Brain's and Brain Architect's chat transcripts, existing brain notes
firecrawl_credits_used: 0
status: draft for Overseer 3 queue (not yet reviewed)
supporting_data: references/2026-12-04-linked-articles-audit-data/
---

# Audit of every trading-bot / AI-trading link the Owner sent

Cost context used throughout: team CEX costs are Kraken-primary at about 1.60% or more round trip; the 2x hurdle is at least 3.20% RT; "1.40%" is the legacy basis. DEX cost is max(measured, 2% per side); if unmeasured the verdict is BLOCKED. Hyperliquid base perp fees (docs fetched 2026-12-04 ~4:30 PM MST, https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees): taker 0.045%, maker 0.015% per side, so 0.09% RT taker-taker and 0.03% RT maker-maker. No source below states its own fee assumption unless noted.

Verdict words: REAL = what was claimed was checked and matches measured data; UNVERIFIED = nothing checkable was offered, or only part checks out; HYPE = checkable signs of inflation, simulation or inconsistency. "Not measured" means I did not or could not measure it.

## 1. Summary verdict table

| # | Item (author, date posted) | Verdict | One-line reason |
|---|---|---|---|
| 1 | Dan1ro0 Kalman, Polymarket BTC 5-min (2026-11-22) | REAL account, headline gross of fees; strategy UNVERIFIED | Polymarket wallet found; "+$475,961" equals gross trade P&L ($475,159 at the post date), but Polymarket's own net economic P&L was $317,649 then, fees paid $349,722, and about 59% of the current net comes from rebates |
| 2 | x_insider4 "$120 -> $2,945, both ways on Hyperliquid" (2026-11-25) | HYPE / UNVERIFIED | no wallet or tx hash; blurred withdrawal screenshot; companion video shows mismatched numbers; unnamed paid "lab" |
| 3 | RetroChainer GrokTrading NVDA desk (2026-11-26; article 2026-09-01) | UNVERIFIED (P&L claims) | NVDA stock desk, not crypto; 30-day figures are screen visualizations; no wallet; process ideas only |
| 4 | RohOnChain AI trading desk rules (2026-11-26, post deleted) | N/A, no result claimed (process reference) | rules (70/30, t>3, 100+ trades, coded risk limits) are checkable text; no P&L offered; the "leaked prompt" framing is hype |
| 5 | 51bodila 20-resource reading list (2026-11-28) | REAL (list), HYPE (framing) | the repos/papers exist (opened 2026-12-03); "Gemini 4 Neon #1 trading model" is unsupported; no trading result claimed |
| 6 | 0x_exit six-agent desk prompt (2026-11-29) | N/A, no result claimed (workflow only) | separation-of-duties prompt; no P&L, no backtest; quoted article is unrelated |
| 7 | mikoggez Night Desk Solana sniper (2026-11-29; article 2026-11-28) | HYPE | self-labelled "illustrative build, numbers are simulated"; three inconsistent figure sets; no token address or hash |
| 8 | 8no0x8 Pulse Desk, "+$82,738 -> +$161,798 in 4 hours" (2026-12-03) | HYPE | dashboard dated "NOV 30" on a Dec 3 post; no wallet or hash; template-style replies |
| 9 | 0xGull "4 insider wallets", "$100 -> $5,327.84 day one" (2026-12-04) | Wallets REAL (measured); bot result UNVERIFIED/HYPE | 4 Hyperliquid wallets exist, are profitable and match the post's size claims; the poster's own bot has no wallet, and his rule contradicts his own earlier article |
| 10 | 0xGull article "How to Connect Grok Bot to All Your Trading Platforms" (2026-11-09) | UNVERIFIED | "$100 -> $12,418.63 in 7 days" needs about +55% average per trade at 8% size (my arithmetic); no wallet; pump.fun |
| 11 | 8no0x8 "174 trades an hour on Hyperliquid" (2026-12-04) | HYPE | dashboard clock "Nov 30"; "174.5 TRADES/HR" is a gauge, footer is 51W/6L = 57 trades; on-screen win rate 64.4% vs 89.5%; wallet truncated, not found; "share the address?" unanswered |
| 12 | 8no0x8 article "Every AI trading tutorial on X is selling you the same fantasy" (2026-10-14), quoted by #11 | REAL (essay) | no performance claims; says an AI agent cannot sit in the trading path; contradicts the post that quotes it |
| 13 | GitHub tools from #10: tradememory-protocol, Vibe-Trading (the Owner approved review 2026-12-04) | REAL software, no performance audited | see raw/research/2026-12-04-github-tools-review.md; tradememory's own README says n=14 trades is too small to conclude anything |
| 14 | tsukiema_ second-brain post (2026-11-22), plusxbt second-brain post (2026-11-24) | OUT OF SCOPE | knowledge-base posts, no trading claim; not audited |

Not linked by the Owner but found in the brain (context only): immortalhowwl "$100 -> $11,205.60 in 20.5 h on Hyperliquid" (embedded in #7; unverified, no wallet; its dashboard uses the same "GROK BOT // HYPERLIQUID DESK / HAWKES ORDER FLOW" template family as #11); 8no0x8 memecoin system "+$6,531.40 in 9 days" (2026-12-01, not studied); Reddit r/algotrading "Algo only based on Orderbook Imbalance" (backup note `2026-12-03-backup-reddit-algotrading-1pgsphr.md`); github.com/rgg81/crypto-trade-claude-code (Lead Brain's own find, 2026-11-25).

## 2. What the audit found that matters for scalping



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0107.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0107.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-lowfee-scalping/AMENDMENT-1-2026-12-04-R1-KALMAN-R2X-M126.md` | mentions 1 line(s): L4; e.g. “Source of the candidates: references/2026-12-04-linked-articles-audit.md (sha256 a283d57300e968531ef7fb1b4a810” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/whale-forward-paper-prereg-amendment-20261204-2153.md` | mentions 1 line(s): L38; e.g. “Signal (3), the Hyperliquid top traders, also cites 0xGull's "4 insider wallets" post, as audited in `referen” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L27` | 2026-12-04: Seed plan folded into the wiki pages |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-hyperliquid-info-api-terms-check.md` | mentions 1 line(s): L8; e.g. “Read-only, keyless POSTs/GETs from the box. No wallet, no account, no order, no use of app.hyperliquid.xyz, no” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | listed in the catalog (results_path); mentions 1 line(s): L9; e.g. “supporting_data: references/2026-12-04-linked-articles-audit-data/” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 1 line(s): L93; e.g. “- **Measured account evidence on fee drag** (from [2026-12-04-linked-articles-audit.md](2026-12-04-linked-arti” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/scalping-8no0x8-174-trades.md` | mentions 1 line(s): L17; e.g. “Read from: `references/2026-12-04-linked-articles-audit.md` (sections 1, 3.1, 3.12, 4.11).” |
| ~2026-12-04 23:15 | Idea / reference note | `references/sources/whale-0xgull-insider-wallets.md` | mentions 1 line(s): L24; e.g. “- Read from: `references/2026-12-04-linked-articles-audit.md` (sections 3.10, 4.9) and `raw/research/2026-12-0” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L29; e.g. “- 2026-12-04 16:34 MST: The Owner-approved linked-articles audit (executor job for Lead Brain): references/2026-12-04-li” |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 1 line(s): L10; e.g. “- 2026-12-04 16:35 MST, Crypto Researcher: references/2026-12-04-linked-articles-audit.md (sha256 a283d57300e9” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 4 line(s): L168, L204, L216, L231; e.g. “- **Related pages:** [VARIANT-B-whos-buying-FORWARD-ONLY.md](../backtests/round2-2026-12/variants/VARIANT-B-wh” |
| ~2026-12-06 18:42 | Study file | `EXPORT-README.md` | mentions 1 line(s): L123; e.g. “Linked "bot made thousands" claims in 13 articles and X posts did not hold up as a verified bot recipe (`refer” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | listed in the catalog (results_path); mentions 7 line(s): L329, L337, L827, L1065, L1093, L1162 (+1 more); e.g. “- **Evidence:** `references/2026-12-04-linked-articles-audit.md`; `strategies/low-fee-scalping.md`; `backtests” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L656; e.g. “/ M-0107 / Linked-articles claims audit (13 items) / descriptive only / descriptive-only entry: no locked rule” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L174; e.g. “/ M-0107 / Linked-articles claims audit (13 items) / descriptive only / descriptive-only entry: no locked rule” |

Trail size: 15 items. FINDINGS.md conclusion IDs mentioning this method: C-05, C-06.

By type: Amendment / addendum ×2; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Idea / reference note ×5; Overseer review / clearance ×1; Research note ×1; Results ×1; SOURCES.md line ×1; Study file ×2.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
