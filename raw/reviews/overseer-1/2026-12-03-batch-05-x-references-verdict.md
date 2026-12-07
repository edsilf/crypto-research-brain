# Overseer 1 verdict: Batch 05, X references

- Date: 2026-12-03 (review finished 22:10 MST, America/Denver, UTC-7)
- Reviewer: Crypto Overseer 1 (independent; no other overseer's verdict was read)
- Input: `<brain-root>/references/2026-12-03-batch-05-x-references.md` and the seven `2026-12-03-ref-*.md` pages in the same folder. The batch-03 8no0x8 demo review was used only as the already-judged source the Researcher pointed to; I did not re-open other overseer folders.
- Researcher files were not modified. Scratch copies of fetched posts live under `/tmp/batch05-verify/` and are not part of the brain.

Standing rules used as the comparison baseline: 0.5% risk per trade, 1x max exposure, R:R >= 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy; backtest → 30 days paper → small size → the Owner's approval; target 100+ trades and t > 3; chronological holdout; fees and slippage on every fill. A guardrail may be ACCEPTed only if it matches or tightens those limits. Unknown on a safety check = REJECT. No numbers were invented.

This verdict stays consistent with batch 02 (the "$150 to $8,640" post was self-labelled SIMULATED and carried a referral code; REJECT) and batch 03 (the 8no0x8 Pulse Desk demo was REJECTED: no wallets or hashes, dashboard dated NOV 30 on a Dec 3 post).

## Overall verdict: SHRINK

No post in this batch shows measured or live-verified performance. That part of the Researcher's headline is correct.

What is accepted is process only: validation rules, permutation gates, separation of duties, a code-only risk wall, and kill switches, and only where they match or tighten our standing limits. All P&L, dashboard and "overnight" figures are rejected as evidence. Any limit that is looser than ours (10 bps per side as a cost default, a 2-week paper period, 35% of equity per trade, a −15% daily loss, a $200 fixed size, a 2.5% stop used as a sizing rule) is rejected.

Nothing from this batch moves into the 30-day paper stage as a trading signal. Process items that are ACCEPTed may be written into the risk wall and the pre-registration template immediately; they do not authorize a trade.

## Per-item verdicts

| # | Item | Evidence class | Researcher label | My verdict | What this means |
|---|---|---|---|---|---|
| 1 | RetroChainer "GrokTrading" | Method / claims. The requested post **was located** (see source checks). No measured P&L. | Not located; nearest Nov 30 article partly useful | **SHRINK** (process only). The three strategy seats are **REJECT** as signals. The Nov 30 "$3,290 ahead of NVDA" / "25 SELL of 31" figures are **REJECT**. | Owner-gate, parse-before-action, and "caps in code not in a prompt" tighten process if they bind to *our* numbers. SIZE $200 and STOP 2.5% / TAKE 5% in the article must not replace 0.5% risk or R:R >= 1.5. Recycled 25/31 figures across assets and toolchains have no evidential weight. |
| 2 | RohOnChain AI desk rules (requested post 2125983264603320331; article 2125962364436791775) | Process (article code blocks). Requested post is a leaked-prompt teaser, not the rule list. No desk P&L. | Useful method (from the article, post unread) | **ACCEPT** the article's process rules that match or tighten ours. **REJECT** 10 bps per side as the base cost. **REJECT** the requested post as a source of those rules. | 70/30 holdout, no lookahead, t > 3.0 with 100+ trades, "not measured" honesty, a Python risk wall with zero AI, 0.5% / 1x / R:R 1.5 / 2% daily / max 5, 30-day paper, human-signed rungs, and "agents never see a live key" are sound and, in the article's `risk/engine.py`, numerically identical to our standing limits. The default "10 bps per side" is below our 0.70% round-trip base (35 bps per side) and further below DEX/memecoin costs. The requested post does not contain these figures. |
| 3 | 51bodila 20-item reading list (2126760696079683802) | Method references (real links). The "teach your LLM to trade FOREVER" claim is unsupported. No P&L. | Partly useful | **SHRINK**. DSR, PBO, TSMOM and vol-targeting are **ACCEPT** as method references. The LLM-trading claim is **REJECT**. Fractional Kelly is not in the post. | Useful as a bibliography, not as a system. Any Kelly or fractional-Kelly size is capped by the 0.5% risk-per-trade rule and may not exceed it. Four of the ten repos are stale; do not depend on them. |
| 4 | 0x_exit six-agent desk prompt (2126984061474193716) | Process / design pattern. No results. "Leaked prompt" framing is hype. | Partly useful | **SHRINK** (process only). Separation of duties, missing-field = BLOCKED, and "Risk may never increase size" are **ACCEPT** if bound to our numeric limits and to the Owner's approval. | The prompt contains no strategy and no P&L, which is to its credit. Agent autonomy may not bypass the Owner's manual approval. The quoted Hrundel75 article is a generic harness guide, not a trading system, and does not contain this prompt. The "LEAKED PROMPT / Ctrl+V / save before they delete it" template matches RohOnChain's teaser posts. |
| 5 | mikoggez Night Desk Solana sniper (2127055985369928046) | Simulated / screenshot (self-declared). Account ~5 weeks old. Post and article figures disagree. | Hype (checklist salvageable) | **REJECT** all performance figures. The 12-check list is **SHRINK** to a veto-only research candidate, consistent with batch 02. The article's 35% per-trade / −15% daily / −5% stop limits are **REJECT**. | The post itself says "(illustrative build, numbers are simulated)". $500 → $32,418.70 / 152 trades (post and video) vs $300 → $41,286.40 / 118 fills (article) is enough to drop the numbers. "CLEAN bloodline → Grok buys" is a buy signal we already refused to accept from batch 02. Do not import this desk's size or daily-loss limits; they loosen ours. |
| 6 | 8no0x8 Pulse Desk (2128572480688160982) | Hype / unverified screen-recording | Hype | **REJECT** (unchanged from batch 03) | No wallets, hashes or exchange statements. Dashboard dated NOV 30 on a Dec 3 post. Measured studies do not support "bots can't fake human timing". Clockwork/identical-size buying may remain a skip-only flag under the batch-03 rule; ALIVE/FLATLINE must not be used to buy, exit or size. |
| 7 | x_insider4 four validation gates (2121606236390965643) | Method (uncredited copy of a known pipeline). Companion-post P&L is simulated/screenshot and disagrees with its own video, per the Researcher. | Useful method (P&L unverified) | **ACCEPT** the four-gate stack as an *added* validation process, credited to Timothy Masters and neurotrader888, not to this author. **REJECT** all P&L claims. **REJECT** the article's 2-week paper period. | In-sample → 1,000-permutation (p < 1%) → walk-forward → walk-forward permutation (p < 5% / 1 year, p < 1% / 2+ years) tightens our tests when used *with* the 70/30 holdout, 100+ independent trades, t > 3, trial-count logging, DSR/PBO, and an exposure-matched or buy-and-hold control. Permutation tests shuffle away serial structure; they are not a substitute for those controls. Per-bar returns must not replace the 100-trade bar. Paper stays 30 days, not 2 weeks. |

## Source checks

### Verified

| Source | Check | Result |
|---|---|---|
| RohOnChain article 2125962364436791775 | Exists; created 2026-11-26 14:38:20 UTC = 7:38:20 AM MST. Title "How to Use Gemini 4 Neon to Build a Team of AI Trading Agents". Account created 2025-09-22, 90,789 followers (Researcher: 90,787). | The 70/30 split, "10 bps per side", "t-stat above 3.0 and 100+ trades", "never invent a number. not measured = 'not measured'", verifier checklist, promotion rungs, and kill switches are in the article's 28 code blocks, not in `article.plain_text`. `risk/engine.py` sets RISK_PER_TRADE = 0.005, MAX_EXPOSURE = 1.0, MAX_DAILY_LOSS = 0.02, MAX_POSITIONS = 5, MIN_REWARD = 1.5. 0x9.fun promo block is in the plain text. Sample `fetch.py` defaults to Binance; we do not copy that. |
| RohOnChain requested post 2125983264603320331 | Live X API and fxtwitter: not found (404). 19 replies in `conversation_id:2125983264603320331` confirm it existed, including the quotes the Researcher listed. Wayback Machine CDX has a capture at the snowflake time, `https://web.archive.org/web/20261126160123/https://twitter.com/RohOnChain/status/2125983264603320331`. | Created 2026-11-26 16:01:23 UTC = 9:01:23 AM MST. Author RohOnChain. It quotes the article above. Full `note_tweet` text is a "SOMEONE LEAKED THE PROMPT … Time needed: 5 minutes … Now it's Ctrl+V. Save it before they delete it." teaser. It does **not** contain 70/30, 10 bps, or t-stat > 3. |
| 51bodila 2126760696079683802 | Exists; created 2026-11-28 19:30:37 UTC = 12:30:37 PM MST. Account created 2024-10-22, 17,885 followers. `note_tweet` 3,137 characters. | All 20 expanded URLs match the Researcher's list. "fractional Kelly" is not in the post; item 20 is Rotando & Thorp 1992, "The Kelly Criterion and the Stock Market". DSR, PBO, TSMOM and vol-targeting links resolve (HTTP 200 on the four I opened, plus the DSR and PBO PDFs read). |
| 0x_exit 2126984061474193716 | Exists; created 2026-11-29 10:18:12 UTC = 3:18:12 AM MST. Account created 2019-03-29, 3,708 followers. | `note_tweet` confirms the six roles and "THE AGENT THAT FINDS THE TRADE IS NEVER ALLOWED TO APPROVE IT." It also says "The full Grok Bot harness is in the article below." The quoted Hrundel75 article (2114632753954099609, 2026-10-26 08:18:31 UTC = 2:18:31 AM MDT; account created 2023-12-19, 6,945 followers) has no trading-desk content in its plain text. I did not re-transcribe the 30 s prompt video; role wording beyond the post text remains the Researcher's video-frame read. |
| mikoggez 2127055985369928046 and article 2126679738848592364 | Both exist. Post 2026-11-29 15:04:00 UTC = 8:04:00 AM MST. Article 2026-11-28 14:08:56 UTC = 7:08:56 AM MST, title includes "$300 → $41,286". Account created 2026-10-24 (36 days before the post; about five weeks), 1,052 followers, 179 posts. | Post `note_tweet` has $500 → $32,418.70, 152 trades, 108/44, and "(illustrative build, numbers are simulated)". Article plain text has $300 → $41,286.40, 118 fills, 81/37, and the same simulated disclaimer. Code blocks list max 35% of equity per trade, max 3 open, stop −5%, daily loss −15%. Post says "3 hops back"; the article's GUARD check is the funder vs the graveyard, not a 3-hop trace. |
| 8no0x8 2128572480688160982 | Exists; created 2026-12-03 19:30:01 UTC = 12:30:01 PM MST. Account created 2022-03-09, 2,818 followers. | `note_tweet` has +$82,738 → +$161,798, 218 trades, 168/50, biggest red −$412, and ALIVE/MACHINE/FLATLINE. Matches the batch-03 read. Current API shows `verified=true`, `verified_type=blue` (Researcher wrote "not verified"). |
| x_insider4 article 2121606236390965643 and companion 2121619798429712672 | Both exist. Article 2026-11-14 14:08:38 UTC = 7:08:38 AM MST, title "How to Run a 24/7 Strategy Research Desk with Fable 5.2". Companion 2026-11-14 15:02:32 UTC = 8:02:32 AM MST. Account created 2019-09-18, 12,372 followers. | Four gates, 1,000 permutations, 4-year / 30-day walk-forward, and the p-thresholds (p < 1%; p < 5% for 1 year of OOS, p < 1% for 2+ years; 200+ walk-forward permutations) and "PAPER 2 weeks in paper mode, every trade logged" are in the article's code blocks. Plain text has the "$22,701.5 USDT" withdrawal claim and the 0.4% / 3.7% illustration. Companion `note_tweet` has "$100 TO $2,158", "31 trades", "Funding earned +$48.20". No "neurotrader", "Masters" or "Timothy" string in the article plain text. I did not re-sample the companion video; the $2,149.50 / 30 trades / +$48.15 mismatches remain the Researcher's frame read. |
| RetroChainer GrokTrading post 2109375565551862237 | Exists (see errors). Created 2026-10-11 20:08:19 UTC = 2:08:19 PM MDT (America/Denver, UTC-6). Account created 2025-03-31, 7,962 followers, blue-verified. | `note_tweet`: "this is groktrading. not a chat, a trading desk. three hired seats… nova trades momentum on BTC and ETH… pico buys the dips on SOL… vega takes breakouts on all three… every order out of the room goes through my hand." Quotes article 2094697904971579463 (2026-09-01 08:04:32 UTC = 2:04:32 AM MDT), title "GrokTrading: I Built My Agents a Trading Floor Instead". Article has the plain-English parse ("Size $200. Stop 2.5%." → SIZE $200, STOP 2.5%, TAKE 5%, MAX 2), the five design rules, "Real orders stay with you", GitHub https://github.com/RetroChainer, and Telegram https://t.me/+llXj1cxFxTA1OWQ6. No measured P&L in the readable text. |
| RetroChainer Nov 30 article 2127352234023260610 | Exists; created 2026-11-30 10:41:11 UTC = 3:41:11 AM MST. Title includes "$3,290 Ahead of Holding NVIDIA". | "$3,290" and "25 of its 31 calls were SELL" are in the article text. Telegram promo `https://t.me/+E8zWZ6F-AathOWFi`. The Nov 14 ETH-desk post 2121664177433448867 uses the same "25 sell calls out of 31" figure and labels its clip "(visualization, the chain is a plan)". |
| Harvey, Liu & Zhu (2016) | PDF opened: https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF | *Review of Financial Studies*, doi:10.1093/rfs/hhv059, advance access 2015-10-09, volume year 2016. Abstract, verbatim: "A new factor needs to clear a much higher hurdle, with a t-statistic greater than 3.0." The body also says a t-statistic of 3.0 may be too low (unpublished failed tests are uncounted; FWER 5% estimates are around 3.9). The Researcher's memory-flagged citation is correct. |
| Bailey & López de Prado, Deflated Sharpe Ratio | https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf (HTTP 200, PDF read) | Title and abstract match: DSR corrects Sharpe ratios for selection bias under multiple testing and non-normality. Header: "Journal of Portfolio Management, Forthcoming, 2014." |
| Bailey, Borwein, López de Prado, Zhu, PBO | https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf (HTTP 200, PDF read) | February 2015 revised version. Abstract, verbatim: "Standard statistical techniques designed to prevent regression overfitting, such as hold out, tend to be unreliable and inaccurate in the context of investment backtests." Proposes PBO via CSCV. The 2015 date is the version on this PDF; I did not re-open a later journal imprint. |
| neurotrader888 / Masters provenance | GitHub API 2026-12-03: https://github.com/neurotrader888/mcpt | Repo description "Monte carlo permutation tests", 441 stars, last push 2025-03-03, files include `insample_donchian_mcpt.py` and `walkforward_donchian_mcpt.py`. YouTube video (2025-03-03) titled "How I Develop Trading Strategies \| Permutation Tests and Trading Strategy Development with Python" lists the same four steps: in-sample excellence, in-sample Monte Carlo permutation test, walk-forward, walk-forward Monte Carlo permutation test, and cites Masters. I did not watch the video; this is from the published notes/transcripts and the repo. The book *Permutation and Randomization Tests for Trading System Development* (Timothy Masters, 2020, ISBN 9798607808105) is confirmed via Google Books / Amazon bibliographic records. |

### Failed or only partly loaded

| Source | Check | Result |
|---|---|---|
| https://www.timothymasters.info/market-trading | Cited by the Researcher as the Masters book page | HTTP 404 from this box (site root also 404). Book existence is verified from bibliographic sources, not from that URL. |
| RohOnChain requested post, live API | `get_posts_by_ids` / fxtwitter | Not found. Recovered only from the Wayback capture above. |
| Embedded images inside X Articles; mikoggez "whole thread" embed; 0x_exit and mikoggez replies beyond the newest 25; x_insider4 and 8no0x8 video frames | Not re-read here | Remain unverifiable from this review, as the Researcher flagged. |
| "Gemini 4 Neon" as a model | Mentioned across several posts | Not independently verified. Irrelevant to the process rules. |

### Unverifiable (and treated as unknown)

- Any wallet address, transaction hash, or exchange statement behind the mikoggez, 8no0x8, or x_insider4 P&L figures. Unknown = no evidentiary weight.
- Whether the 8no0x8 and mikoggez shared "−$412" loss figure is a copied template. Still unverified.
- x_insider4 companion-video mismatches ($2,149.50 / 30 trades / +$48.15 vs post $2,158 / 31 / +$48.20): not re-checked from frames in this review.
- 0x_exit video-frame prompt text beyond the post's role list.
- Coordinated or automated reply templates: the Researcher flagged them as unproven; I did not re-litigate that.

## Errors found in the Researcher's files

1. **The RetroChainer "GrokTrading" post was locatable.** It is https://x.com/RetroChainer/status/2109375565551862237 (2026-10-11 2:08:19 PM MDT). It quotes the Sept 1 article https://x.com/RetroChainer/status/2094697904971579463, titled "GrokTrading: I Built My Agents a Trading Floor Instead", which is the piece Lead Brain described (momentum BTC/ETH, dip-buy SOL, breakouts; plain English turned into rules; caps in code; owner gate). A search for the camel-cased token `GrokTrading` does not reliably match the post's lowercase "groktrading", and the Sept 1 article sits outside the Researcher's Oct 1–Dec 3 window. The Nov 30 NVIDIA article is a later, different post, not a substitute for this one.

2. **The requested RohOnChain post does not contain the five validation rules.** The Researcher correctly reported that the live API could not read it and correctly refused to treat the same-morning article as a confirmed match. Wayback recovers the post: it is a "SOMEONE LEAKED THE PROMPT" teaser that quotes the article. The 70/30, 10 bps, t-stat, risk-wall and kill-switch text lives in the article's code blocks only.

3. **8no0x8 is currently blue-verified** in the X API (`verified=true`, `verified_type=blue`), with 2,818 followers. The Researcher wrote "not verified" and 2,817 followers. This may be a same-day change; it does not affect the REJECT.

4. **Harvey, Liu & Zhu t > 3, flagged as from memory, is correct** on opening the paper (see source checks). The same paper's caveat that 3.0 may be too low was not mentioned; it does not change the adoption of t > 3 as a minimum.

5. **The Masters URL did not load** (HTTP 404). The citation should point at the book (2020, ISBN 9798607808105) as well as, or instead of, that page.

6. Trivial metric drift (impressions/likes off by a few units) is expected and is not an error. The 2-week paper period and the gate p-thresholds, which are missing from x_insider4 `plain_text`, are present in the article's code blocks; the Researcher was right to include them.

## Guardrails recommended for adoption (exact wording)

These may be written into the risk wall and the pre-registration template. They do not loosen any standing limit. Where an X article already uses our numbers, that is confirmation, not a change.

1. **Split.** Tune only on the first 70% of the sample, split by time. The last 30% stays untouched until the final test, which is run once with the rule and parameters frozen.

2. **No lookahead.** Signals may use only data from before the bar they trade.

3. **Costs.** Fees and slippage are charged on every fill. The base assumption remains 0.70% round trip, with 1.30% as the high case. Ten basis points per side may be shown only as a sensitivity and is never the base case.

4. **The bar.** No result is called an edge without a holdout t-statistic above 3.0 and at least 100 independent trades. Per-bar returns do not replace the trade count. (Harvey, Liu & Zhu, *Review of Financial Studies* 2016: "A new factor needs to clear a much higher hurdle, with a t-statistic greater than 3.0.")

5. **Honesty.** Never invent a number. Not measured = "not measured".

6. **Code-only risk wall.** Agents may write only a trade proposal (symbol, side, entry, stop, target). A plain file with zero AI inside decides whether the trade happens and how large it is. Risk may reduce or block a trade; it may never increase its size. Only a human edits this file.

7. **Numeric limits (unchanged, restated).** Maximum loss 0.5% of equity per trade if the stop is hit. All open positions together <= 1x equity. Reward must be at least 1.5x the risk, or the proposal is rejected. A stop is required with every buy. At most 5 open positions. Down 2% on the day: no new trades until tomorrow. Any Kelly, fractional-Kelly, or other sizing formula is capped by the 0.5% risk-per-trade rule and may not exceed it.

8. **Kill switches, in code.** Daily loss down 2% today → no new trades until tomorrow. Heartbeat / desk-watch silent for 2 hours → no new trades. Paper drawdown 1.5x the worst backtest → pause and alert. Agents never see a live key.

9. **Promotion ladder.** Rung 1: backtest accepted by a verifier, t-stat above 3, 100+ trades. Rung 2: untouched 30% looks like the first 70%. Rung 3: 30 days of paper, every order through the risk engine. Rung 4: live at small size. Rung 5: full size only after weeks of clean logs, and only after the Owner's approval. Every rung is signed by a human. Agents can recommend a strategy. They can never promote one. Paper is 30 days, not 2 weeks. No agent may place, size, or send a live order, or change a plan, without the Owner's approval of that action.

10. **Verifier.** A verifier on a different model than the workers re-runs the exact backtest and rejects the claim if the numbers differ by more than 1%, if future data was used, if fees were omitted, if the last 30% was used to pick parameters, or if the t-stat / 100-trade bar is missed.

11. **Four-gate stack (added, not a replacement).** After the 70/30 split is declared, a candidate rule must also pass, in order: (1) in-sample excellence that is not suspiciously perfect; (2) an in-sample permutation test, 1,000 permutations, pass only if p < 1%; (3) walk-forward, re-optimized on a fixed schedule; (4) walk-forward permutation, 200+ permutations, pass only if p < 5% with one year of out-of-sample data or p < 1% with two or more years. Prefer a parameter plateau over a single-point spike. Log the number of trials. Report Deflated Sharpe and Probability of Backtest Overfitting. A permutation test is not a substitute for a buy-and-hold or exposure-matched control; those controls remain required. Credit: Timothy Masters, *Permutation and Randomization Tests for Trading System Development* (2020); neurotrader888, "How I Develop Trading Strategies" (2025) and https://github.com/neurotrader888/mcpt.

12. **Separation of duties.** The agent that finds the trade is never allowed to approve it. A trade plan is BLOCKED if any required field is missing, including expected fees and slippage and evidence against the trade. No evidence means no trade. Conflicting data means no trade. Stale data means no trade. Missing logs mean no trade.

13. **Append-only log.** Write the decision, or the daily call, to an append-only log before the outcome is known. No agent may rewrite that record after the fact.

14. **Unknown = reject.** If a safety check cannot be completed, the result is a block, never a pass.

## What is not adopted

- 10 bps per side, or 0.15% per switch, as a default cost.
- A 2-week paper period.
- mikoggez limits: 35% of equity per trade, −15% daily loss, −5% stop as the sizing rule, "CLEAN → buy".
- RetroChainer SIZE $200 or STOP 2.5% as standing limits.
- Fractional Kelly, or any other sizing rule, that would risk more than 0.5% of equity on a trade.
- Agent autonomy that bypasses the Owner's per-action approval.
- Substituting per-bar sample size for 100 independent trades.
- A 30-day, 3-block "judge gate" as a sufficient edge test.
- Any P&L, dashboard, or simulated session from this batch as evidence of edge.
- Binance as a data source (including the RohOnChain sample fetcher's default).

## Consistency notes

- Batch 03 already rejected the 8no0x8 demo; this file does not reopen that result.
- Batch 02 already treated self-labelled simulated P&L with no trade log as REJECT. The mikoggez and x_insider4 headline numbers are in the same class (mikoggez literally uses "numbers are simulated"). The batch-02 lead post also pushed a referral code; I did not find a referral link in the mikoggez or 0x_exit posts.
- Batch 02 already limited funding-source / graveyard ideas to veto-only research, and only on venues we actually trade or have approved for study. The mikoggez 12-check conjunction stays in that box. It is not a buy signal and is not a pass gate.

# Re-review 2026-12-03

- Re-review finished 23:00 MST (America/Denver, UTC-7).
- Input: revised index `<brain-root>/references/2026-12-03-batch-05-x-references.md` (`status: revised-after-overseer-review`; front matter says revisions at 10:53 PM MST; file mtime 22:55 MST). I did not edit research files, did not read other overseers' verdict files, and did not message agents.
- Index SHA-256 (recomputed 23:00 MST): `99351fdc796ff3d21c0897ddb9682db1433b2389e0834505f1c88b2b64aca4a8`
- Some item pages were written slightly later than the index (ref mtimes 22:54–22:57 MST). The hash above is of the index file as it stood at re-review.

## Overall verdict: SHRINK (unchanged)

The revision applies the fixes from my first verdict and does not loosen any standing limit. All P&L, dashboard and simulated-session figures remain REJECTED. Only process rules that match or tighten our limits are accepted. Nothing in the revised batch authorizes paper or live trading as a signal. 10 bps/side, 2-week paper, 35% position size, −15% daily loss, 95% of free balance, 2x/3x leverage, and "no stop" stay void.

## Fixes confirmed

1. **GrokTrading rewritten.** The new page `2026-12-03-ref-retrochainer-groktrading-trading-floor.md` (stub left at the old filename) treats the Sept 1 article plus the Oct 11 and Oct 17 posts as a UI/process essay with no backtest. Rating is SHRINK (process only); seats and all P&L are REJECT. The Oct 17 "+$84.23" close is classed as unlogged / simulated-screenshot, and the page says the video last-frame footer reads "illustrative session". The Nov 30 NVIDIA article is a caveat only, not a substitute; its "$3,290" / "25 of 31" figures stay unlogged claims and are not adopted.

2. **RohOnChain deleted post recovered; the five rules are in the image, not the teaser.** The cited Wayback snapshot exists: `https://web.archive.org/web/20261126160123/https://x.com/RohOnChain/status/2125983264603320331` returns HTTP 200, `memento-datetime: Thu, 26 Nov 2026 16:01:23 GMT` (9:01:23 AM MST). The twitter.com form of the same timestamp also returns 200. Local capture JSON id, `created_at` and quoted article match. I read the attached prompt image (`2026-12-03-backup-img-rohonchain-2125983264603320331/photo1-orig.jpg`) myself. Visible in that image: 70/30 split; "10 bps fees plus slippage per side"; "no edge without a t-stat above 3.0 and 100+ trades"; a code-only `risk/engine.py` wall at 0.5% risk, 1x exposure, reject reward under 1.5x, 2% daily loss, 5 open positions; kill switches (down 2% today, desk-watch silent 2 hours, paper drawdown 1.5x worst backtest) and a verifier on a different model; ladder of 30 days on paper then live at 10% size. The visible `note_tweet` remains the leaked-prompt teaser and does not list those figures. The post text's "2-day plan" does not match the image ladder, as the revision now says. No P&L in the image.

3. **Costs.** 10 bps/side is labelled a liquid-major Advanced Spot sensitivity only. Binding flat cost, where a flat assumption is used, is the higher of the measured all-in figure and 0.70% round trip CEX (2.0% per side DEX/memecoin). "Never use a lower flat cost." That does not loosen our 0.70% CEX floor.

4. **Four-gate credit.** The x_insider4 page and the index now credit Timothy Masters (2020, ISBN 9798607808105) and neurotrader888 / `mcpt`, not x_insider4. 2-week paper, 95% of free balance, 2x/3x leverage and "no stop" are void. The stack is added on top of 100+ trades, t > 3.0, 30-day paper and the Owner's approval.

5. **Harvey citation is sourced.** The "from memory" flag is gone. The index and RohOnChain page quote the RFS 2016 abstract verbatim ("A new factor needs to clear a much higher hurdle, with a t-statistic greater than 3.0"), with DOI 10.1093/rfs/hhv059, and note the paper's own caveats. **t > 3.0 stays a floor.** That matches the PDF I opened in the first review.

6. **PBO date 2016.** The opened PDF is still correctly described as a February 2015 revision. Journal publication is now given as Bailey, Borwein, López de Prado and Zhu, *Journal of Computational Finance*, 2016. Confirmed independently: DOI 10.21314/jcf.2016.322, published 2016-09-01. The "repository listing of the issue as April 2017" note is extra context, not a conflict.

7. **Kelly cap.** 51bodila (and the shared cost/sizing addendum) now states that Kelly, fractional Kelly, or volatility targeting may only lower size below the 0.5% equity-risk cap and may not exceed 1x exposure. Fractional Kelly is still correctly marked as not in the post.

8. **mikoggez limits table.** The page rates results and risk numbers REJECT. The comparison table voids 35% of equity per trade (and the 1.75% equity risk implied by a −5% stop on that size), 3 × 35% = 105% exposure, a −15% daily kill, 3-night paper, and "CLEAN → buy". Those are looser than 0.5%/trade, 1x, 2% daily, and 30-day paper. Max open of 3 is noted as stricter on count but oversized per seat. Nothing in the table is adopted as a looser standing limit.

9. **8no0x8 drift.** The REJECT from batch 03 is unchanged. The page records the same-evening API read (blue-verified, 2,818 followers vs the first-fetch "not verified" / 2,817) as trivial drift with no verdict change.

10. **Backup findings, as folded in.** (a) x_insider4 "+22,701.5 USDT" proof: Backup note describes a Tron wallet screenshot with date, sender and hash blurred; cannot be verified on-chain; a received transfer does not show how the money was earned. Still REJECT. (b) The $300 → $41,286.40 set is in embed 2125639428379230476; snowflake time is 2026-11-25 17:15:06 UTC = 10:15:06 AM MST, and the Backup transcription includes "(illustrative build, numbers are simulated)". (c) The immortalhowwl embed 2126288856253075521 (snowflake 2026-11-27 12:15:42 UTC = 5:15:42 AM MST) claims $100 → $11,205.60 with no simulation label and is treated as unverified. (d) CoinTalk_Daily-bio cluster: the promo-scan list is 11 unique handles (doggodcrypto, BoomMarkets, TheBlockSea, WallStreetPeak, FrogPow, WhalesChina, CoinWireDaily, CoinTalk_Daily, CoinFlowMarket, MoonPaxi, ChinaDegen). The index correctly says 11 unique handles, not 15. Coordination remains unproven. (e) Reddit r/algotrading 1pgsphr: no exchange, symbol, period, trade count or P&L in the post text; the ~36-minute `pnl_quote` chart is not treated as an edge. Rejected as a result, correctly.

## Remaining or new issues (none loosen a limit)

1. **Editorial garble** on the x_insider4 page, Revisions (a): "The site URL previously cited, `2020, ISBN 9798607808105; the previously cited timothymasters.info/market-trading URL returned HTTP 404`, returned HTTP 404 (Overseer 1)." The ISBN and the 404 URL were mashed into one clause. The book citation and the 404 fact are each correct; the sentence should be split.

2. **Stale evidence-table row** on the same page: the "+22,701.5 USDT" row still says "An image may sit under it; the plain text has no wallet, exchange statement or hash." The Revisions section and the Backup image note already record that the image was recovered and is blurred. The table should be brought into line. The REJECT is unchanged either way.

3. **mikoggez limits table is incomplete, not loose.** It has no explicit rows for R:R >= 1.5 or "a stop with every buy." The voids already listed are enough to keep those source limits out. No row in the table adopts a looser rule. A later completeness pass could add those two comparisons.

4. I did not re-fetch the Nov 25 mikoggez embed or the immortalhowwl post live from the X API in this re-review. Dates were checked from snowflake IDs; simulated-label and "no simulation label" wording were checked against the Backup Researcher's embed note, which quotes the post text.

## Standing line (restated)

No item in revised batch 05 authorizes real money. Process rules already listed in the first verdict remain the ones that may be written into the risk wall and the pre-registration template. Authors' 10 bps/side or 0.15% per switch, 2-week paper, 35% size, −15% daily loss, 95% of free balance, leverage, "no stop", SIZE $200 and STOP 2.5% as standing limits, and every P&L figure in this batch stay rejected.
