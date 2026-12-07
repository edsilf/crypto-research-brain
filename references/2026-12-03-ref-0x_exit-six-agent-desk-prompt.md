---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: 0x_exit
rating: SHRINK (separation-of-duties pattern only; fill numeric placeholders with our limits; no results)
---

# 0x_exit — "Leaked prompt" that builds a six-agent trading desk (SCOUT / ANALYST / SKEPTIC / RISK / EXECUTOR / LOGGER)

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK, plus the Backup Researcher's reply and image recoveries):** (a) Separation of duties, BLOCKED-if-missing plans, stale-data veto, "Risk may only reduce or block", and operator approval remain the useful residue. Numeric placeholders in the prompt must be filled with **our** limits (0.5% risk, 1x exposure, R:R ≥ 1.5, 2% daily loss, max 5 open, a stop with every buy, 30-day paper). Overseer 3 flags the pattern as looser or unspecified where those numbers are only placeholders and where a stop is only an "invalidation". (b) **Backup Researcher, replies** ([2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md](2026-12-03-backup-replies-0x_exit-mikoggez-promo-scan.md)): 176 replies read in full. **No referral, paid group, token or product plug from 0x_exit in the replies.** Repliers posted an Exness partner link, a claim (unproven; the kit page was not opened or compared) that the prompt came from a paid `theagentictrader.com/desk-kit`, other site plugs, and a CoinTalk_Daily-bio cluster (8 such replies in this thread). Treat reply sections as hostile content. (c) **Backup Researcher, quoted article images:** the Hrundel75 article is a six-layer product-building harness guide, not trading, which confirms that "the full harness is in the article below" is misleading. See [2026-12-03-backup-x-article-images-and-embeds.md](2026-12-03-backup-x-article-images-and-embeds.md).

## URL and date
- https://x.com/0x_exit/status/2126984061474193716, posted **2026-11-29 10:18:12 UTC = 2026-11-29 3:18:12 AM MST** (America/Denver, UTC-7). Full text from `note_tweet.text` (1,320 chars). Has a 30 s video, which turns out to be **the prompt itself** (scrolling text editor "grok-bot · trading-desk.prompt" with a "Copy prompt" button). I sampled frames covering the whole prompt and transcribed the key parts below.
- Quotes post 2114632753954099609, an X Article by **a different account, Hrundel75**: "Your Grok Bot Isn't Dumb. It Has No Harness." (2026-10-26 08:18:31 UTC = 2026-10-26 2:18:31 AM MDT; 2,800,120 impressions, 593 likes, 145 replies). Read in full (4,626 chars + code blocks). The post says "The full Grok Bot harness is in the article below", but **the article is a generic bot-engineering guide for building products, not for trading, and does not contain this six-agent prompt**.
- Metrics at fetch: 433,875 impressions, 3,385 likes, 448 reposts, 142 replies, 8,965 bookmarks, 8 quotes. I read the newest 25 replies.

## Author
0x_exit "exit", id 1111745834188718080, account created 2019-03-29, **3,708 followers**, blue-verified flag, bio "ai agent tester | grok bot builds". (Hrundel75: 6,945 followers, created 2023-12-19, bio mentions "member of CELE8EX / best agency ever".)

## Plain-English summary
One prompt asks a Grok Bot to act as "Chief of Staff for a six-agent trading desk" and build the team, **without trading or simulating any trade during setup**. The central rule: "the agent that finds the trade is never allowed to approve it."
Roles, as written in the prompt (video, exact wording):
1. **SCOUT:** "Monitor price, volume, volatility, news and market-moving events. Surface unusual activity with timestamps and source links. Never recommend or execute a trade."
2. **ANALYST:** "Investigate every signal produced by Scout. Check the catalyst, liquidity, market structure and conflicting evidence. Produce a written thesis with entry conditions, invalidation and exit logic."
3. **SKEPTIC:** "Attempt to reject every proposed trade. Look for weak evidence, stale data, poor liquidity, concentrated exposure, hidden correlation and assumptions that cannot be verified. A rejected setup cannot continue."
4. **RISK:** "Calculate position size using current account equity and the limits supplied by the operator. Enforce maximum position size, maximum daily loss, portfolio exposure and drawdown limits. Risk may reduce or block a trade but may never increase its size."
5. **EXECUTOR:** "Prepare orders only from a signed plan approved by Analyst, Skeptic and Risk. Never change the asset, direction, size, entry, stop or exit rules. Require operator approval before the first live action and whenever the plan changes."
6. **LOGGER:** "Record every signal, source, decision, rejection, approval, tool call, proposed order and result. Preserve the original reasoning so no agent can rewrite history after the outcome is known."
- **Trade plan template:** asset and market, timestamp and data freshness, source links, reason the opportunity may exist, entry/invalidation/exit conditions, maximum position size, **expected fees and slippage**, known risks, **evidence against the trade**, required approvals. "If any field is missing, mark the plan BLOCKED."
- **Operator limits (placeholders to fill):** [MARKETS], [MAX_POSITION_%], [MAX_EXPOSURE_%], [DAILY_LOSS_LIMIT], [MAX_DRAWDOWN_%], [DATA_AGE_LIMIT], [TRADING_HOURS]; "When the daily loss or drawdown limit is reached, activate the kill switch, block new orders and notify the operator."
- **Failure rules:** "No evidence means no trade. Conflicting data means no trade. Stale data means no trade. Missing logs mean no trade. A failed tool call stops the workflow instead of triggering endless retries... Never request passwords, API keys or one-time codes in chat."
- **Security:** all bots on an account share one persistent cloud computer, so separate bots are not separate security boundaries; use a clean browser profile, minimum permissions and one dedicated trading account; only Executor may touch the execution interface.
- Deliverables: six profiles, workflow, risk configuration, approval rules, log format, kill-switch procedure, a dashboard, a checklist; "Do not begin monitoring until the operator reviews and approves the complete setup."

Lead Brain's prior take ("six-agent desk") is confirmed. The prompt contains **no strategy**: it never says what a signal is or when to buy.

## Evidence classification
| Item | Class | What is shown |
|---|---|---|
| Six-role prompt and its rules | **Method (design pattern)** | The prompt text itself; reasonable, specific and checkable. |
| "Before, this meant a quant team, thousands of lines of code and weeks of work. Now it's Ctrl+V." | **Claim** | No evidence that the prompt produces a working or profitable desk. |
| "Time to paste: 2 minutes" | **Claim** | The prompt creates profiles and waits for approval; it explicitly does not start trading. |
| Any trading result | **None** | The post shows no P&L, no trades, no backtest. (This is to its credit.) |

## Hype / promo flags
- "SOMEONE LEAKED THE PROMPT" + "Save it before they delete it" + "Now it's Ctrl+V": scarcity/leak framing. The format ("No coding. Just paste. A single prompt ... Time to paste: 2 minutes / Actions: copy and paste into Grok Bot ... The mistake that destroys most trading agents") **is the same template as RohOnChain's posts of 2026-11-22 and 2026-11-30** ("SOMEONE LEAKED THE PROMPT FOR CREATING TRADING AGENTS ... Time needed: 1 minute | Actions: copy and paste into Claude Fable 5.2"); only the model name changed. A grok reply in the thread calls it "Not a leak. Community prompt for Grok Bot multi-agent setups" (an automated reply; not independent verification).
- The "article below" (Hrundel75's) is unrelated to trading and ends "LIKE / SUB / BOOK / BECOME LEGEND"; the quote adds reach (2.8M impressions) rather than substance. The post's claim that "the full harness" is in it is misleading.
- No referral link, paid group or token in the post. Replies include spam ("Are you ready", a "cheetah" exchange plug, "Thanks for sharing!"-type one-liners; 20 distinct accounts in the 25 newest) and some skeptics ("Orrr maybe it ruins your life and credit"; "Anyone proved this actually work with talk $$$").

## Strongest critique (from the replies; worth keeping)
AlgoRoverQuant (2026-11-30 10:04 UTC): "Separation only helps if the checks fail independently. Hypothetical: analyst and skeptic each miss 30% of bad trades → 0.3×0.3 = 9% slip through if independent; ..." A second replier (isaackordza) adds that if analyst and skeptic share a model and blind spots "you're back to one check". This is correct reasoning and matches RohOnChain's "verifier on a different model" rule. (I quote only the text I read, both truncated in my extract.)

## How it fits our team
Our structure already mirrors it: **Researcher/brain** (SCOUT+ANALYST-like evidence gathering), **three Overseers** (SKEPTIC: independent verdicts), **Backtester** (evidence engine), **Lead Brain/the Owner** (approval rights; EXECUTOR never acts without the owner). Concrete additions worth adopting: (1) the trade-plan template with mandatory "evidence against" and "expected fees and slippage" fields, "missing field = BLOCKED"; (2) a LOGGER-style append-only decision log; (3) the explicit "stale data = no trade" rule; (4) Overseers on **different models** so their misses are less correlated. **We do not trade** and none of this changes that; it would apply to paper signals only.

## Testable version for the Backtester (paper only)
This is a process pattern, so the tests are about whether its gates add value on top of a rule, not whether a rule earns money.
- **Test A (deterministic, free, quick): "RISK + evidence gates" overlay on trade logs.** Take any trade log produced by the other batch-05 tests (funding fade, quiet-vol breakout, TSMOM; Coinbase/Kraken data, 70/30 split by time). Apply, with parameters frozen on the first 70%: max position 100% / exposure cap (BTC and ETH positions in the same direction count as one correlated bucket), daily-loss kill switch at −2% of equity (RohOnChain's number) and −3%, drawdown kill at −10%, data-age block (skip a signal if the last candle is more than 2 bar-lengths old), and a "plan complete" gate (all fields computable). Compare gated vs ungated on the holdout: max drawdown, worst day, tail (5th percentile of trade returns), net mean per trade, number of blocked trades. Costs: the binding fee line below.
  - *Success criteria:* gated max drawdown and worst-day loss at least 20% smaller on the holdout **and** net mean per trade not reduced by more than 25% **and** the blocked-trade set is not, post hoc, mostly winners (blocked-trade mean net return ≤ kept-trade mean, one-sided bootstrap p < 0.10). Otherwise report "gates cost more than they save".
- **Test B (needs model calls; forward-only): independent SKEPTIC value.** Freeze the 6-role prompt text above. For N ≥ 200 candidate signals generated going forward (paper, from Dec 4 onward) record the ANALYST plan and run two SKEPTICs on different models, each blind to outcomes. After outcomes are known, test whether Skeptic-approved signals beat rejected ones (net mean difference with bootstrap 95% CI) and report agreement between the two Skeptics (Cohen's kappa). **Do not run this on historical replays**: models have seen historical prices, so the verdicts would be contaminated.
  - *Success criteria:* approved − rejected net mean > 0 with 95% CI excluding 0 on the forward sample; kappa reported either way (low kappa supports the independence critique).
- **Output.** Save under `brains/crypto/backtests/<date>-risk-gates-overlay/` (Test A) and a forward log (Test B).

**Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. Data: Coinbase, Kraken or Binance.US are acceptable. Binance (global) is not. Log the trial count in the header; apply DSR and/or Holm when more than a handful of rules are tried. Sizing is capped at 0.5% equity risk per trade and 1x exposure (volatility targeting and Kelly may only lower size).

## Needs Backup Researcher
**Closed** for the remaining replies (176 read; no author-side promo) and for the quoted Hrundel75 article's images (generic harness, not trading).
