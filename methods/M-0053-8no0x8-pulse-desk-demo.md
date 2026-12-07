# M-0053 8no0x8 Pulse Desk demo

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This is a review of a public “Pulse Desk” demo that claimed large profits in a short window, not a rule we coded ourselves. The idea, as advertised, was that a pulse-style dashboard could be followed for quick gains. The demo had no trade hashes, wallets, or code; the dashboard date did not match the post; and the headline compared mid-day profit to a full-day total. The claims audit tagged it as hype. We did not find a verified recipe here.

| Field | Detail |
|---|---|
| Also known as | Pulse Desk demo |
| What it is | Review of a public Pulse Desk demo claiming large short-window profits. |
| Where the idea came from | X post / demo dashboard (also in the claims audit). |
| Suggested by | Linked post the Owner asked the team to check |
| Pre-registered / locked | not applicable (claim review) |
| Run dates | Dec 3–4, 2026 review |
| PREREG file(s) | raw/research/2026-12-03-pulse-8no0x8-demo-review.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a backtest
- **In plain words:** The demo has no trade hashes, wallets or code; the dashboard date does not match the post; and the headline compares mid-day P&L to the day total. Ledger: doesn't. Claims audit: HYPE.
- **Results files listed:** raw/research/2026-12-03-pulse-8no0x8-demo-review.md; references/2026-12-04-linked-articles-audit.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-pulse-8no0x8-demo-review.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Pulse theory 4 — review of the reference demo x.com/8no0x8/status/2128572480688160982 ("GROK STOPPED READING CANDLES. IT STARTED LISTENING TO HEARTBEATS")
batch: 03 (order-flow "pulse" theories)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
status: revised-after-overseer-review
evidence_strength: hype (no verifiable data, code, wallets or transaction hashes; internal date inconsistency; screen-recording profits)
---

# Reference demo: what it claims, what is measured, red flags

## Sources read (x namespace, 2026-12-03 ~9:30 PM MST)
- Post 2128572480688160982, full `note_tweet.text`. Created **2026-12-03 19:30:01 UTC (12:30 PM MST)**; never edited (single edit-history id). Author 8no0x8 "no0x" (id 1501686387774476295): account created 2022-03-09, 2,817 followers, not verified, bio "Content creator / Crypto researcher / AI researchers / Agent builders". Metrics at fetch time: 3,197 impressions, 80 likes, 43 bookmarks, 28 replies, 4 reposts, 0 quotes. https://x.com/8no0x8/status/2128572480688160982
- Attached 26-second video (720x960 copy downloaded; ~8 frames sampled plus zoomed crops).
- Quoted post 2110366846566183383 (2026-10-14), an X Article titled "Every AI trading tutorial on X is selling you the same fantasy." (full text read via `article.plain_text`).
- Thread via `conversation_id`: 55 replies (all pages fetched, 2026-12-03 19:36 UTC → 2026-12-04 03:45 UTC); 26 are by the author himself.

## Exactly what the post claims
Headline: "+$82,738 → +$161,798 in four hours. Zero charts. Zero 'looks bullish.' Just pure rhythm." Each buy = one beat; time between buys = heartbeat.
- Real people "buy messy: different sizes, different wallets, random gaps". Wash bots "buy like a clock: same size, same gap, same 4–6 wallets on loop."
- "Today it scanned 2,846 coins" and sorted them: **ALIVE** (chaotic gaps, hundreds of wallets → buy) 231; **MACHINE** (metronome precision, identical size, tiny wallet cluster → instant kill) 47; **FLATLINE** (gaps stretching → skip/exit) 2,568. (231+47+2,568 = 2,846 ✓.)
- "The prettiest charts were almost always machines." Example: one coin at $14.6M market cap, +212% in an hour, buy every 4.0 s, exactly $1,250, 6 wallets, killed 24 s after it appeared; "That happened 47 times."
- "Desk run": 19:00 +$82,738; 20:00 +$100,544; 21:00 +$110,989; 22:00 +$145,124; 23:00 +$161,798. "Most of the late jump came from one coin. Wallets exploded 1,140 → 3,912. PULSE LOCK. +$24,860 on a single fill."
- 218 trades, 168 green, 50 red (77.1%), biggest red −$412. Five agents: SCOUT (hooks new coins), ANALYST (times gaps), SNIPER (buys only ALIVE), RISK (kills MACHINE, exits FLATLINE), BANKER (locks profit).
- Closing: "Bookmark it and open the first link now." (The only link is the quoted Oct 14 article.)
- In replies the author says: "These are actual live results from today's run" (2026-12-03 20:12 UTC) and, when asked whether he is rich already, "Haha not yet, but Grok's heartbeat strategy is printing nicely."

## What the video shows (dashboard "GROK BOT // PULSE DESK", footer "pulse desk v1")
- Clock runs **19:06 → 23:00 "UTC · NOV 30"** in 26 seconds (time-lapsed or scripted replay). Panels: P/L today, run curve with the same checkpoints, rhythm sort (ALIVE/MACHINE/FLATLINE), a "monitor wall" of heartbeat traces, fill tape, verdict log, gap histogram, crew, "morgue".
- P/L: +$86,003.60 at 19:06 (balance $498,803.68, +20.85%, **184 trades**: 138 green, 46 red) → +$161,798.07 at 23:00 (balance $574,598.07, +39.20%, 218 trades: 168 green, 50 red). Both back-compute to a start-of-day balance of about $412,800 (my arithmetic). Overseer 1's independent frame at dashboard 19:10 shows 184 trades (138/46, 75.0%) and P/L +$86,057.61, with fill-tape rows timed 18:24–19:02, so the "today" P/L already includes trades from before the 19:00 start of the run curve.
- **Headline vs window.** The post's "+$82,738 → +$161,798 in four hours" compares the 19:00 mid-day checkpoint to the end-of-day total, not a start-from-zero four-hour run. The increment across checkpoints is $161,798.07 − $82,738 = $79,060 (my arithmetic). Trade count is already 184 near 19:06/19:10 and only rises to 218 at 23:00, i.e. 34 trades in the later period (my arithmetic from the frames).
- Rhythm sort: 2,179 scanned (206 alive / 16 machine / 1,957 flatline) at 19:06; 2,846 (231 / 47 / 2,568) at 23:00. Win rate 77.1% = 168/218 at the end.
- The "monitor" shows coins like **BONK (mcap $2.63B)**, **WIF ($2.41B)**, TRUMP, PUMP, CHILLGUY, PONS, STONK, GTA6, JUP, with per-coin "buys/min", "wallets" and a "jitter" % (81% for BONK, 126% for WIF; a value above 100% suggests a coefficient-of-variation-type metric, but it is never defined — inference). Fill tape rows show entry→exit prices and holds of ~13–87 min.
- "Morgue 47/47 — killed/flagged" with rows such as LUMO (gap 2,600 ms, 8 wallets, killed in 8 s), BLIP (1,800 ms, 10 w, 15 s), OINK (4,300 ms, 13 w, 32 s), CHAD2 (3,500 ms, 8 w, 35 s), FLOOF (3,800 ms, 10 w, 21 s).
- The +$24,860 "PULSE LOCK" banner appears on WIF with 3,912 wallets, at about 22:0x on the dashboard clock.

## Measured vs simulated (classification)
| Item | Class | Notes |
|---|---|---|
| P&L ($82.7k→$161.8k), 218 trades, 77.1% win rate | (c) screen recording / screenshot profits | No exchange/wallet statements, no transaction hashes, no addresses. Whether the numbers came from live fills, paper trading or a scripted dashboard is **not disclosed**. The headline compares a mid-day checkpoint (+$82,738 at 19:00) to the day total; 184 trades are already on the tape by ~19:10. |


</details>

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

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0053.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0053.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Overseer review / clearance | `raw/research/2026-12-03-pulse-8no0x8-demo-review.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-05-x-references-verdict.md` | mentions 1 line(s): L10; e.g. “This verdict stays consistent with batch 02 (the "$150 to $8,640" post was self-labelled SIMULATED and carried” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L259; e.g. “/ 4 8no0x8 Pulse Desk demo / REJECT / F, plus H's method facts / Agree. F adds the scheduled-feed pattern, wh” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | listed in the catalog (results_path) |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L148; e.g. “### 8no0x8 Pulse Desk demo” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1222; e.g. “/ Pulse / 8no0x8 Pulse Desk demo / doesn't / The demo has no trade hashes, wallets or code, the dashboard date” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L603; e.g. “/ M-0053 / 8no0x8 Pulse Desk demo / descriptive only / descriptive-only entry: no locked rule set or code that” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L121; e.g. “/ M-0053 / 8no0x8 Pulse Desk demo / descriptive only / descriptive-only entry: no locked rule set or code that” |

Trail size: 8 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×3; Results ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
