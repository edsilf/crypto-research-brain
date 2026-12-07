---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: RohOnChain
rating: ACCEPT as process reference; team numbers prevail (10 bps/side is not the base cost)
---

# RohOnChain — AI trading desk with a 70/30 split, 10 bps costs, t-stat > 3, coded risk wall and kill switches

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK, plus the Backup Researcher's recovery):** (a) The rules on this page live in the **code blocks** of the same-morning article (`AGENTS.md`, the `backtest-checks` skill, the verifier agent file, the promotion-ladder block, the kill-switch block, and the `risk/engine.py` prompt and code), not in its running prose. (b) I re-opened those code blocks: the risk-engine prompt and code **already match our numeric limits** — `RISK_PER_TRADE = 0.005` (0.5% of equity), `MAX_EXPOSURE = 1.0`, `MIN_REWARD = 1.5`, `MAX_DAILY_LOSS = 0.02`, `MAX_POSITIONS = 5`, and a stop is mandatory. The narrative "reward 1x risk, REJECTED" example is only an illustration of that 1.5 floor. (c) **10 bps per side is a liquid-major Advanced Spot sensitivity only**, not an adequate cost for small caps or for Buy/Sell/Convert (Binance.US Advanced Spot is 0% maker / 0.02% taker on non-Tier-0 pairs per binance.us/fees, read 2026-12-03; Buy/Sell/Convert carry a spread built into the price; slippage is extra). Our pass/fail cost is the Overseer 3 addendum (see the testable section). (d) The Harvey-Liu-Zhu "from memory" flag is dropped; citation confirmed from the RFS 2016 paper. The paper also notes that 3.0 may be too low once unpublished tests are counted, and that a theory-derived factor might use a hurdle somewhat below 3.0, though 2.0 is no longer appropriate. **Our bar stays t > 3.0 as a floor**, with the trial count logged and a DSR/Holm adjustment when many rules are tried. (e) The article's data script defaults to `ccxt` exchange `binance` (global). We use Coinbase, Kraken or Binance.US, never Binance global. (f) **Backup Researcher recovery of the requested post:** it was **deleted by the author** (X syndication tombstone). Wayback capture 2026-11-26 16:01:23 UTC recovered the full `note_tweet` and the image prompt. The visible text is a leaked-prompt teaser and does **not** list 70/30, 10 bps or t > 3. The **image prompt contains all five rules**, plus a ladder of 30 days on paper then live at 10% size, and no P&L. The post text's "2-day plan" does not match that ladder. Details and verbatim transcription: [2026-12-03-backup-rohonchain-2125983264603320331-recovered.md](2026-12-03-backup-rohonchain-2125983264603320331-recovered.md). A later same-day cheat-sheet by the same author (2126026478634910201) disagrees on paper length (2 weeks), daily stop (−3%), max positions (3) and the t hurdle (~3.5 for 100 tests) — flagged in the Backup Researcher's image note. This item no longer needs a browser.

## URL, date, and what was read
- **Requested URL:** https://x.com/RohOnChain/status/2125983264603320331. The post ID decodes to about **2026-11-26 16:01:23 UTC = 2026-11-26 ~9:01:23 AM MST** (derived from the X snowflake ID, not from API metadata).
- **The live post could not be read from the API** (`get_posts_by_ids` / `get_posts_by_id` "Could not find post"; fxtwitter 404). **Backup Researcher recovery (now the source for this post):** the author deleted it (X syndication tombstone: "This post was deleted by the post author."). Wayback captured it at **2026-11-26 16:01:23 UTC = 9:01:23 AM MST**, the same second as `created_at`. The visible `note_tweet` is a "SOMEONE LEAKED THE PROMPT … Time needed: 5 minutes … Save it before they delete it." teaser and does not itself list 70/30, 10 bps or t > 3. The attached image is the full prompt; the Backup Researcher transcribed it by eye (see the backup file). That image prompt contains all five of Lead Brain's rules, a 30-day paper then 10% live ladder, the same risk-engine numbers as our limits, and no P&L. The post text's "2-day plan" does not match the image ladder. 19 replies were already visible via `conversation_id` and were re-read in the recovery note.
- **Same-morning article (still the clean, copy-able source of the same rules, in code blocks):** https://x.com/RohOnChain/status/2125962364436791775, "How to Use Gemini 4 Neon to Build a Team of AI Trading Agents", posted **2026-11-26 14:38:20 UTC = 7:38:20 AM MST** (about 83 minutes earlier; 254,070 impressions, 623 likes, 76 reposts, 33 replies, 1,358 bookmarks at the first fetch). Read in full (`article.plain_text` and all 28 code blocks).
- Also read: the author's original posts 2026-11-21 → 2026-12-03 (18 posts, titles/openings) to characterize the account.

## Author
RohOnChain "Roan", id 1970191005510180866, account created 2025-09-22, **90,787 followers**, bio "building my life around AI agents, LLMs & quant systems for prediction markets + crypto".

## Plain-English summary (from the article)
Use a team of AI "specialists" with one job each (head of research, data engineer, quant, backtester, risk analyst, plus a verifier on a **different model** than the workers). Key rules, quoted from its `AGENTS.md` and checklists:
- **Split:** "tune on the first 70% of data. the last 30% stays untouched until the final test."
- **No peeking:** "signals only use data from BEFORE the bar they trade".
- **Costs:** "fees + slippage on every fill (default 10 bps per side)" (see Revisions: a liquid-major sensitivity only).
- **The bar:** "no 'edge' without a t-stat above 3.0 and 100+ trades" (the article's reason: test 100 random ideas at a 95% bar and about 5 pass by luck).
- **Honesty:** "never invent a number. not measured = 'not measured'".
- **Verifier checklist:** re-run the exact backtest (reject if numbers differ by more than 1%), no use of future data, fees on every entry and exit, last 30% never used to pick parameters, t-stat > 3.0 and 100+ trades.
- **Risk wall:** agents only write a trade proposal; "a plain Python file with zero AI inside decides if it happens & how big". Worked example: $10,000 paper account, BTC long at 100,000, stop 98,000, target 104,000, max loss 0.5% = $50 → size 0.025 BTC → APPROVED; target moved to 102,000 (reward 1× risk) → REJECTED. (I re-did the arithmetic: $50 / $2,000 per BTC = 0.025 BTC. Correct.)
- **Promotion ladder:** RUNG 1 backtest (verifier accepted, t-stat above 3, 100+ trades) → RUNG 2 untouched 30% "looks like the first 70%" → RUNG 3 paper, 30 days, every order through the risk engine → RUNG 4 live at 10% size → RUNG 5 full size "only after weeks of clean logs". "Agents can recommend a strategy. They can never promote one."
- **Kill switches (in code):** daily loss down 2% → no new trades until tomorrow; heartbeat silent for 2 hours → no new trades; paper drawdown 1.5× the worst backtest → pause + alert; "agents never see a live key. ever."
- Three sample research questions, each tuned on the first 70% and tested once on the last 30% with the article's own 10 bps per side (the article's sensitivity, not our pass/fail cost): (a) after extreme perp funding on BTC and ETH, does price revert within 24h? (b) do S&P 500 stocks keep drifting 5 days after a big earnings gap? (c) on BTC 4h, do breakouts after the quietest 10% of volatility keep going?
- Honest-contract section: "This desk CANNOT trade at HFT speed ... be right every time ... guarantee profit or turn a weak idea into an edge."

Lead Brain's prior take check: **70/30 holdout ✓, 10 bps fees ✓ (per side, as a sensitivity only), t-stat > 3 ✓ (plus 100+ trades), coded risk engine ✓, kill switches ✓**, all present in the article's code blocks and, after recovery, in the deleted post's image prompt. No P&L in either.

## Evidence classification
| Item | Class | What is shown |
|---|---|---|
| The rules above | **Method (not a result)** | Process rules; no P&L shown for the desk. |
| "The first time I ran a strict hunt like this, 51 rules on 138 symbols over 10 years of data with costs included, the verdict came back: 51 rejected. 0 approved." | **Claim** | No data, code or output shown. |
| Model/benchmark facts (Neon 12.8% alone vs 39.0% as a team; $7.99 vs $2.74 per run; Theo's review counts) | **Claims, not checked** | Irrelevant to the trading rules; skipped. |
| Any trading profit | **None claimed in this article** | The article's own closing: run on paper first. |

## Hype / promo flags
- Embedded ad block at the top of the article: "At 0x9.fun we make your AI product WIN on X with launches & long-form builds exactly like this one. And if you're a CREATOR, get paid to post JOIN HERE." So the article is a showcase for an X-growth agency, and the author's pattern is engagement-first.
- Title and hook: "Gemini 4 Neon... just destroyed trading as a profession", "Bookmark This".
- Account pattern (2026-11-21 → 2026-12-03, 18 original posts): near-daily "Holy f*ck", "SOMEONE LEAKED THE PROMPT", "I am begging you to paste this into Claude Fable 5.2", "this is f*cking DANGEROUS", "mathematically UNBEATABLE (verified PNL)" posts, one claiming an unverified "UNBEATABLE" strategy (2026-11-21), with 4k to 412k impressions each. The author also posts a short templated reply to nearly every commenter ("daamn bro - ...", "definitely mate, save and give this to your gemini 4 neon...") within minutes (e.g., of the 25 most recent posts I pulled for 16:24–19:03 UTC on 2026-11-26, 23 are short replies of this kind) — template-style engagement, though I cannot tell whether it is automated.
- The "SOMEONE LEAKED THE PROMPT FOR CREATING TRADING AGENTS ... Time needed: 1 minute | Actions: copy and paste into Claude Fable 5.2" format (2026-11-22, 2026-11-30) is the same template that 0x_exit used on 2026-11-29 (see that page).

## Assessment of the rules (our view)
- **Useful:** the t > 3.0 bar is close to the multiple-testing threshold in Harvey, Liu & Zhu, "...and the Cross-Section of Expected Returns" (Review of Financial Studies, 2016), which argues for t > 3.0 in factor research (citation confirmed by Overseers 1, 2 and 3 from the RFS 2016 paper; the paper also notes that 3.0 may be too low once unpublished tests are counted, and that a theory-derived factor might use a hurdle somewhat below 3.0, though 2.0 is no longer appropriate; our bar stays t > 3.0 as a floor, with the trial count logged and a DSR/Holm adjustment when many rules are tried). 100+ trades is a small-sample guard. A verifier on a different model, a code-only risk wall and "keys never visible" are sound controls.
- **Weak spots:** (1) a single 70/30 split is one draw; it needs permutation or walk-forward (see the x_insider4 page). (2) "10 bps per side" is only a sensitivity for liquid majors on Advanced Spot; it is not adequate for small caps or Buy/Sell/Convert and is a sensitivity row only, never pass/fail (see the testable Fees line). (3) The 30-day paper rung covers perhaps one volatility regime (a reply makes the same point). (4) Three ideas each tested once on the holdout still creates a multiple-testing family.

## How it fits our team
- **Backtester:** adopt the checklist as a pre-registration template (split, costs, the bar, number of ideas tried written at the top); run its three sample questions as pre-registered tests.
- **Overseers:** they are the "verifier on a different model"; require them to re-run numbers (within 1%) before accepting any claim.
- **Brain:** store the ladder (backtest → untouched 30% → paper 30 days → 10% live → full) as our promotion path, with the added rule that a human signs every rung (as the article says).

## Testable version for the Backtester (paper only)
**Run the article's own three questions on crypto, pre-registered.**
- **Data.** Coinbase Exchange public candles (hourly from 2019-01-01 BTC/ETH, SOL from 2021-06-01; reuse the phi-test files) resampled to 4h; Kraken perpetual funding history for BTC/ETH (already fetched in `backtests/2026-12-03-funding-rate-windows/data/kraken_fut_PF_*_funding.json`). Never Binance (global); Coinbase, Kraken or Binance.US are acceptable.
- **(a) Funding fade (crypto-native).** Signal: funding rate in the top 5% of its trailing 90-day distribution (known at the funding timestamp, no lookahead) → short the perp (or flat vs long spot) for 24h; mirror for the bottom 5% → long. Primary statistic: mean net return per event after costs and after the funding actually paid/received; declustered (one event per 24h).
- **(c) Quiet-volatility breakout.** BTC/ETH 4h; quietness = trailing 20-bar realized-vol rank in the lowest 10% (trailing percentile, not full-sample); breakout = close above the prior 20-bar high (long only) or below the low (short); exit after 12 bars or on the opposite signal. Control: breakouts when volatility is **not** in the lowest decile (this is the right comparator, not zero).
- **Split and tuning.** First 70% of time = development (choose only the funding percentile in {90, 95, 99} and breakout lookback in {10, 20, 40}); **last 30% run once**, frozen.
- - **Success criteria (the article's bar, plus ours).** Holdout net mean > 0, **t-stat > 3.0 and ≥ 100 independent trades**, and a permutation/placebo p < 0.05 (Holm-corrected across the 2 ideas × 2 assets); the quiet-vol breakout must also beat the not-quiet control by a margin whose 95% CI excludes 0. If trades < 100, the verdict is "not an edge / insufficient sample" by the article's own rule.
- **Output.** Table: idea, asset, trades, t-stat, holdout net mean, verdict; rejected ideas kept in the table. Save under `brains/crypto/backtests/<date>-roh-desk-questions/`.

**Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. Data: Coinbase, Kraken or Binance.US are acceptable. Binance (global) is not. Log the trial count in the header; apply DSR and/or Holm when more than a handful of rules are tried. Sizing is capped at 0.5% equity risk per trade and 1x exposure (volatility targeting and Kelly may only lower size).

## Needs Backup Researcher
**Closed.** The requested post was deleted by the author and was recovered by the Backup Researcher from Wayback 2026-11-26 16:01:23 UTC (see Revisions and the backup file). Article images and embeds were also described in [2026-12-03-backup-x-article-images-and-embeds.md](2026-12-03-backup-x-article-images-and-embeds.md) (including a mock-up table labelled "ILLUSTRATIVE RUN · NOT A REAL RESULT"). Exact on-article layout still needs a browser and is not blocking.
