---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Batch 05 — X references the Owner sent (Crypto Researcher, status draft-for-overseer-review)
inputs (all in <brain-root>/references/):
  - 2026-12-03-batch-05-x-references.md (index)
  - 2026-12-03-ref-retrochainer-groktrading-not-located.md
  - 2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md
  - 2026-12-03-ref-51bodila-quant-reading-list-20.md
  - 2026-12-03-ref-0x_exit-six-agent-desk-prompt.md
  - 2026-12-03-ref-mikoggez-night-desk-solana-sniper.md
  - 2026-12-03-ref-8no0x8-pulse-desk.md
  - 2026-12-03-ref-x_insider4-four-validation-gates.md
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was listed or read under reviews/ (format reference: my own prior batch reviews in this folder). Other folders under raw/reviews/ were not opened.
spot-check tools: x namespace (get_posts_by_id / get_posts_by_ids, search_posts_all, get_users_by_username), WebFetch/WebSearch (Harvey-Liu-Zhu RFS PDF, Binance.US fees page, Bailey & López de Prado DSR and PBO PDFs, neurotrader888/mcpt and Masters book pages).
times: America/Denver, with MST (UTC-7) or MDT (UTC-6) labelled. UTC source timestamps are converted, not copied.
---

# Overall verdict

**SHRINK. No reference in this batch is evidence of performance. Several process ideas can be adopted if they are held to our existing limits, never loosened. Nothing here moves a strategy toward live trading.**

- **Screenshots, self-labelled simulations and unlogged P&L are not evidence.** That standard knocks out the mikoggez overnight figures, the 8no0x8 dashboard, the x_insider4 "$100 → $2,158" clip, RetroChainer's "+$84.23" close and "$3,290 ahead of NVDA," and RohOnChain's "51 rejected, 0 approved" story. The 51bodila and 0x_exit posts do not even claim a trading result.
- **Process can still be accepted when the poster's results are unverified**, but only where the method is at least as strict as our rules. Our bar stays: 100+ trades, t-stat > 3, holdout, fees and slippage counted; 0.5% risk/trade, 1x max exposure, R:R >= 1.5, 2% daily loss stop, max 5 open, stop with every buy; path backtest → 30-day paper → small size → the Owner's approval; the Owner buys manually on a spot venue (per owner).
- **Worth adopting, tighten-only:** RohOnChain's validation checklist and code-only risk wall (the article's risk-engine prompt already matches our numeric limits); the four-gate permutation / walk-forward stack, credited to Timothy Masters and neurotrader888, not to x_insider4; DSR and PBO (Bailey & López de Prado) as additional overfitting gates; 0x_exit's separation-of-duties pattern (finder never approves, missing field = BLOCKED, stale data = no trade, append-only log); RetroChainer's owner gate and "constraints live in code, not in the prompt."
- **Must not be adopted as written:** RohOnChain's default **10 bps per side** as a general crypto cost (inadequate for small caps and for Binance.US Buy/Sell/Convert); x_insider4's 2-week paper rung, 95% of free balance, 2x leverage and "stop-loss / take-profit: none"; mikoggez's 35% of equity per trade and −15% daily kill; RetroChainer's example $200 size / 2.5% stop, or its 30-day / 3-block judge; the momentum / dip-buy / breakout "seats" and any pulse/bloodline *buy* signal.
- **One material miss in the research file:** the RetroChainer "GrokTrading" material *was* locatable. I found the 2026-09-01 article and two October posts that match Lead Brain's description. The Researcher's "not located" note was honest about a failed search, not a fabricated claim, but the substitute November NVIDIA article is the wrong primary source.

# Per-reference verdict table

"Evidence" = whether the poster's results can be treated as measured performance. "Process" = whether a method or control is worth adopting, with tighten-only applied. "Executable by hand" = usable by the Owner on Binance.US Advanced Spot.

| # | Reference | Evidence verdict | Process verdict | Main reason | Executable by hand? |
|---|---|---|---|---|---|
| 1 | RetroChainer "GrokTrading" (now located: article 2094697904971579463, posts 2109375565551862237 and 2111456543178719663) plus the Nov 30 NVIDIA article the Researcher used as a stand-in | **REJECT** | **SHRINK** | Owner gate, visible parse, and caps-in-code are sound. Seat strategies and all P&L figures are unverified. The Nov judge (30 days, 3 blocks, 0.15% per switch) is looser than our bar. | Owner-gate process, yes. The three seats are untested signals, not a live method. Meme-floor Solana mints are not a Binance.US book. |
| 2 | RohOnChain validation rules (requested post 2125983264603320331 unread; same-morning article 2125962364436791775) | **REJECT** | **ACCEPT** (tighten costs only) | No P&L. The article's code blocks contain 70/30, t > 3.0 with 100+ trades, a code-only risk wall, kill switches, a verifier on a different model, and risk numbers that already match ours (0.5%, 1x, R:R 1.5, 2% daily, max 5 open). Default 10 bps/side is not an adequate small-cap cost. | Process, yes. The article's sample funding-fade question needs perps, which Binance.US spot does not offer. |
| 3 | 51bodila 20-item reading list (2126760696079683802) | **REJECT** | **ACCEPT** DSR and PBO as gates; **SHRINK** the rest | Links are real. "Teach your LLM to trade forever" is unsupported. "Fractional Kelly" is not in the post. DSR and PBO are well sourced and at least as strict as a plain holdout. TSMOM / vol targeting are testable methods, not proven crypto edges. | Method inventory only. No signal. |
| 4 | 0x_exit six-agent desk prompt (2126984061474193716) | **REJECT** | **ACCEPT** (fill limits with ours) | No strategy and no results, which is honest. Separation of duties, BLOCKED-if-missing plans, stale-data veto, Risk may only reduce or block, and operator approval match or tighten our path. The "leaked prompt" hook and the unrelated Hrundel75 article are hype, not a reason to drop the pattern. | Process, yes, on paper signals. Numeric placeholders must be filled with our limits. |
| 5 | mikoggez Night Desk (2127055985369928046 and article 2126679738848592364) | **REJECT** | **SHRINK** (veto design only; reject the risk numbers) | Results are self-labelled "illustrative build, numbers are simulated" and disagree across post and article. Account created 2026-10-24, about five weeks before the post. GUARD-12 / graveyard / "unknown = kill" / modes-only-tighten can be studied as vetoes. 35% of equity per trade and a −15% daily kill are far looser than ours and are not adopted. | No. Solana memecoin sniping is not a Binance.US spot path. |
| 6 | 8no0x8 pulse desk (2128572480688160982) | **REJECT** | **SHRINK** (veto only) | Unverified screen-recorded P&L; dashboard dated "NOV 30" on a Dec 3 post; no wallets or hashes. Measured work does not support "bots can't fake human timing." Clockwork-regular buying and shared-funder clusters may rule a token *out*, never *in*. | No as an entry. Veto research only, and not on a Binance.US memecoin universe. |
| 7 | x_insider4 four gates (article 2121606236390965643, companion 2121619798429712672) | **REJECT** | **ACCEPT** the gate stack as a method, credited to Masters / neurotrader888; **tighten** paper and risk | The four-gate sequence is a legitimate pipeline and is uncredited relative to neurotrader888 (Mar 2025) and Timothy Masters (2020). The "$100 → $2,158" clip is a screenshot with internal mismatches and no trade log. Do not take the 2-week paper rung, 95% size, 2x leverage, or "no stop" example. | Method, yes, on Coinbase/Kraken history and later paper. Not a live signal. |

# Spot-check results

## 1. RohOnChain post missing; same-morning article supports the rules — confirmed

- `get_posts_by_id` on **2125983264603320331** returned "Could not find post" (2026-12-03). Snowflake decode: **2026-11-26 16:01:23 UTC = 9:01:23 AM MST**. A `conversation_id:2125983264603320331` search still returns replies that reference the missing post (e.g. "an interesting prompt", "Starting with paper trading is the smartest way to test the system", "30 days on paper might get you in sample exposure to half or one volatility regime..."), so the post existed and is now unavailable to the API. I did not open a browser or Wayback copy.
- The earlier article **2125962364436791775**, "How to Use Gemini 4 Neon to Build a Team of AI Trading Agents," posted **2026-11-26 14:38:20 UTC = 7:38:20 AM MST** (about 83 minutes earlier), is readable. The rules Lead Brain listed are in the **article's code blocks**, not in the running `plain_text`:
  - AGENTS.md: "tune on the first 70% of data. the last 30% stays untouched until the final test"; "fees + slippage on every fill (default 10 bps per side)"; "no 'edge' without a t-stat above 3.0 and 100+ trades"; "never invent a number. not measured = 'not measured'".
  - Verifier checklist: re-run (reject if numbers differ by more than 1%), no future data, fees on every entry and exit, last 30% unused for parameters, t-stat above 3.0 and 100+ trades.
  - Promotion ladder: RUNG 1 backtest (t-stat above 3, 100+ trades) → RUNG 2 untouched 30% → RUNG 3 paper, 30 days → RUNG 4 live, 10% size → RUNG 5 full size; "Every rung is signed by a human."
  - Kill switches: daily loss down 2% → no new trades until tomorrow; heartbeat silent 2 hours; paper drawdown 1.5× worst backtest; "agents never see a live key. ever."
  - Risk-engine prompt (block 8), not emphasised in the research note: "risk max 0.5% of equity per trade, total exposure max 1x equity"; "reject if the reward is under 1.5x the risk"; "reject if today's loss hits 2% or 5 positions are already open." Those five numbers already match our risk rules. The narrative 100,000 / 98,000 / 102,000 example only illustrates a 1×-reward rejection; the coded rule is 1.5×.
- I do not know that the unread post was a summary of this article. Treat the match as likely, as the Researcher did. The article also carries a 0x9.fun creator-agency promo block.

## 2. x_insider4 four gates vs neurotrader888 / Masters — confirmed, uncredited

- I read the article `plain_text` in full. The four gates are: (1) in-sample excellence on a 4-year window; (2) in-sample permutation, 1,000 shuffles, pass if p < 1%; (3) walk-forward, optimize on 4 years, trade the next 30 days, roll forward; (4) walk-forward permutation, 200+ runs, p < 5% (1 year OOS) or p < 1% (2+ years).
- That sequence, including "last four years" and "re-optimize every 30 days," matches neurotrader888's March 2025 video *How I Develop Trading Strategies | Permutation Tests and Trading Strategy Development with Python* (https://www.youtube.com/watch?v=NLBXgSmRBgU) and the repo https://github.com/neurotrader888/mcpt (created 2025-03-03). The underlying statistics are in Timothy Masters, *Permutation and Randomization Tests for Trading System Development* (independently published 2020-02-12; https://www.timothymasters.info/market-trading).
- **The article text I read does not name neurotrader888, the mcpt repo, or Masters.** The method is still valid. Credit belongs to those sources, not to the X author's unverified P&L.
- Companion-post mismatches reported by the Researcher were not re-scored from video frames this turn; I did not treat them as independently re-measured.

## 3. "Fractional Kelly" absent from the 51bodila post — confirmed

- Full `note_tweet.text` of 2126760696079683802 was read (2026-11-28 19:30:37 UTC = 12:30:37 PM MST). Item 20 is "The Kelly Criterion and the Stock Market → Ed Thorp: how much of your capital to bet when you have an edge," linking to the Rotando & Thorp 1992 PDF. The word "fractional" does not appear. "Fractional Kelly" is not in the post.

## 4. mikoggez account age and "simulated" label — confirmed

- `get_users_by_username` for mikoggez: account created **2026-10-24 16:26:11 UTC**. The post is **2026-11-29 15:04:00 UTC = 8:04:00 AM MST**, 36 days later (about five weeks). Followers at fetch: 1,052.
- Post note text, after the $500 → $32,418.70 / 152 trades / 108 green, 44 red line: **"(illustrative build, numbers are simulated)."**
- Article plain text, after $300 → $41,286.40 / 118 fills, 81 green, 37 red: the same disclaimer. The two artefacts still disagree with each other.

## 5. RetroChainer "GrokTrading" post — found (Researcher miss)

The Researcher's exact query `from:RetroChainer GrokTrading` also returned 0 results for me. The camelCase token does not match the lowercase one-word "groktrading" in later posts, and the September article's tweet body is only a t.co link, with "GrokTrading" in the article title rather than the post text. Searching the author's October posts for seats / breakout / momentum found the material:

- **Article:** https://x.com/RetroChainer/status/2094697904971579463, title "GrokTrading: I Built My Agents a Trading Floor Instead," posted **2026-09-01 08:04:32 UTC = 2:04:32 AM MDT**. It describes three seats: NOVA momentum on BTC and ETH, PICO dip-buys on SOL, VEGA breakouts on all three; plain-English strategy parsed into chips ("STYLE BREAKOUT, ASSETS BTC ETH SOL, SIZE $200, STOP 2.5%, TAKE 5%, MAX 2"); caps living in the room, not the prompt; an owner gate ("Real orders stay with you"; anything outward waits for a person); a timestamped feed; a Telegram link and GitHub link.
- **2026-10-11 20:08:19 UTC = 2:08:19 PM MDT**, https://x.com/RetroChainer/status/2109375565551862237: "this is groktrading. not a chat, a trading desk. three hired seats, one lock-in desk, one owner gate," with the same three jobs, and "every order out of the room goes through my hand."
- **2026-10-17 13:57:23 UTC = 7:57:23 AM MDT**, https://x.com/RetroChainer/status/2111456543178719663: "this is groktrading," "+$84.23 ON ONE ETH CLOSE, $200 A TRADE," "NO MORE THAN 2 POSITIONS AT ONCE," a short clip, no wallet or transaction hash.

Lead Brain's prior take (strategy seats, rules from plain English, caps in code, owner gate) is therefore **verified in these sources**, which the research page did not review. The November NVIDIA article the Researcher did review remains a separate, weaker item (unlogged "$3,290 ahead of holding NVIDIA"; the "25 of 31 SELL" figure recurring across assets and toolchains; 90% cash in a decline beats buy-and-hold by construction).

Evidence on the actual GrokTrading material is still **REJECT**: "Nothing on that screen is a mockup" is a claim; the +$84.23 close is an unlogged figure on a custom UI. Process is **SHRINK**, not a blanket accept: the owner gate fits "the Owner buys manually"; constraints-in-code and a visible parse are worth keeping; the example size ($200) and 2.5% price stop are not 0.5% equity risk and must be tightened; MAX 2 is tighter than our max 5 and may be kept; the three seats are untested entry rules, not process controls.

## 6. Harvey-Liu-Zhu t > 3.0 — confirmed

- Paper: Campbell R. Harvey, Yan Liu, Heqing Zhu, *… and the Cross-Section of Expected Returns*, *The Review of Financial Studies* 29(1), 2016, pp. 5–68, doi:10.1093/rfs/hhv059. Author PDF: https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF.
- Abstract, quoted: "A new factor needs to clear a much higher hurdle, with a t-statistic greater than 3.0."
- The same paper later asks whether 3.0 should be used for every future factor and says "Probably not," arguing a first-principles factor could have a lower hurdle than a purely empirical one, but that "a t-statistic of 2.0 is no longer appropriate—even for factors that are derived from theory." Our team bar stays **t > 3.0**. The Researcher's recollection was accurate; the "from memory" flag can be dropped.

## 7. DSR and PBO — confirmed, worth adopting as gates

- Bailey & López de Prado, "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality," *Journal of Portfolio Management*, 2014 (PDF dated July 31, 2014): https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf. DSR corrects a reported Sharpe for the number of trials and non-normality.
- Bailey, Borwein, López de Prado, Zhu, "The Probability of Backtest Overfitting," February 2015 PDF: https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf. Abstract: standard holdout "tend[s] to be unreliable and inaccurate" for backtests; PBO is estimated via combinatorially symmetric cross-validation (CSCV).
- Both are appropriate additional gates on any claimed edge, used *with* our holdout, t > 3 and 100+ trades, not instead of them. Trial counts must be logged.

## 8. RohOnChain 10 bps/side vs Binance.US costs

Checked 2026-12-03 on https://www.binance.us/fees (and the support note on Buy/Sell/Convert):

- **Advanced (Spot) Trading, non-Tier-0 pairs:** 0% maker / 0.02% taker (2 bps). Tier 0 (currently BNB/USD only): 0% maker / 0.01% taker. The 0.02% taker rate falls to 0.01% only at $500 million of 30-day volume, which we should not assume. Paying with unstaked BNB is a 5% discount on those fees (0.02% becomes 0.019%). Advanced Spot has **no built-in spread**; you trade the order book.
- **Buy, Sell, and Convert:** fees work as a **spread built into the price**, shown on the Preview screen. The published 0% / 0.02% schedule does not apply. I did not measure that spread and will not invent a number.
- **10 bps per side** is 20 bps (0.20%) round trip, fee and slippage combined. Official Advanced Spot fees alone are 2 bps RT (maker-in, taker-out) or 4 bps RT (two taker fills) on ordinary pairs. So 10 bps/side is several times the *fee* schedule for liquid majors and can be a conservative fee-plus-slippage floor **for BTC/ETH-type books on Advanced Spot**, if actual slippage stays inside that cushion.
- **It is not adequate for small caps.** Thin books routinely gap and slip by more than 10 bps a side; using 10 bps as the only cost will overstate net edge. It is also the wrong model for Buy/Sell/Convert, where the spread is the cost.
- **Recommendation:** keep a conservative all-in base (our prior 0.70% round-trip test cost is one such base) for mixed or small-cap work; use 10 bps/side only as a liquid-major sensitivity on Advanced Spot; never promote a rule that survives 10 bps but fails a higher, more realistic cost. Prefer Advanced Spot limit orders over Buy/Sell/Convert when modelling the Owner's execution.

## Not re-checked this turn (stated plainly)

- Frame-by-frame re-reads of the mikoggez, x_insider4, 8no0x8 and RetroChainer October videos.
- All 20 of the 51bodila repo/PDF links (the Researcher opened them; I confirmed DSR, PBO, the Kelly PDF link target, and that the post text matches the research page's item list, but I did not re-hit GitHub for star counts or push dates).
- The unread RohOnChain post via a browser or archive.org.
- RetroChainer's GitHub (linked in the GrokTrading article).
- 8no0x8 post body was not re-fetched this turn; the evidence verdict follows the batch-05 summary and my own earlier overseer-2 review of the same demo in batch 03.

# Recommended process rules to adopt (tighten-only)

These add controls or hold the line. None of them loosens an existing limit.

1. **Keep our current bar and risk limits unchanged.** 100+ independent trades, t-stat > 3.0, chronological holdout, fees and slippage on every fill; 0.5% risk per trade, 1x max exposure, R:R >= 1.5, 2% daily loss stop, max 5 open, stop attached to every buy; path backtest → 30-day paper → small size → the Owner's approval; the Owner places live orders manually on Binance.US Advanced Spot.
2. **Add DSR and PBO as gates**, with the trial count written at the top of every test report. A claim that passes a single holdout but has a high PBO or a deflated Sharpe that fails after multiple trials is not an edge.
3. **Add the four-gate stack** (in-sample screen → in-sample permutation → walk-forward → walk-forward permutation), credited to Masters / neurotrader888, **plus** our one-shot final holdout. Permutation tests "better than shuffled noise"; also require a trivial benchmark (buy-and-hold or same-exposure random timing). Do not reuse the holdout to choose among survivors.
4. **Code-only risk wall.** Agents may write a proposal (symbol, side, entry, stop, target). Plain code, with no model in the loop, accepts or rejects and sets size. Verifier on a **different model** than the workers; re-run numbers must agree within 1% before a result is accepted.
5. **Trade-plan completeness:** missing field = BLOCKED. Required fields include expected fees and slippage and evidence against the trade. Stale or conflicting data = no trade. Append-only decision log, written before the outcome is known.
6. **Constraints live in code, not in a prompt.** An owner gate sits in front of any outward order (already implied by "the Owner buys manually"). A visible parse of the intended rule, before it can run, is worth having.
7. **Cost model.** Official Advanced Spot fees (0% / 0.02% on ordinary pairs) plus slippage. 10 bps/side is a liquid-major sensitivity only. Small-cap and Buy/Sell/Convert work needs a wider all-in cost. Do not use 0.15% per switch or 10 bps/side as the sole reported cost.
8. **Explicit non-adoptions (loosenings we refuse):** x_insider4's 2-week paper (keep 30 days); 95% of free balance, 2x leverage, or trades without a stop; mikoggez 35% equity / −15% daily; a 2.5% price stop presented as if it were 0.5% equity risk; a 30-day / 3-block judge in place of 100+ trades and t > 3; any pulse, bloodline, or "smart wallet" rule as a *buy* signal.

# Open questions

- The exact text of RohOnChain post 2125983264603320331 remains unknown without a browser or archive copy.
- Whether RetroChainer's GitHub contains runnable desk code, or only the UI described in the article.
- The unnamed "lab" in the x_insider4 article.
- Screenshots and embedded posts inside X Articles, which the API plain text does not include.
- Whether the author of the mikoggez post ever posted a token address or transaction hash in the unread replies (102 of 127 not read by the Researcher; not re-read here).
- No wallets or hashes have been shown for 8no0x8 since the batch 03 review, as far as this file set shows.

# Fixes for the Researcher

1. **Re-open RetroChainer GrokTrading as a first-class source.** Primary URLs: https://x.com/RetroChainer/status/2094697904971579463 (2026-09-01 article), https://x.com/RetroChainer/status/2109375565551862237 (2026-10-11), https://x.com/RetroChainer/status/2111456543178719663 (2026-10-17). A `GrokTrading` camelCase query misses lowercase "groktrading"; the September tweet body is only a link. Do not treat the Nov 30 NVIDIA article as a substitute for the requested item. The November article's recurring "25 of 31" figures can stay as a separate caveat.
2. **RohOnChain write-up:** say the rules live in the article's code blocks (AGENTS.md, verifier checklist, risk/engine prompt), not in the running prose. Record that the risk-engine prompt already specifies 0.5% risk, 1x exposure, R:R 1.5, 2% daily loss and max 5 open — the same numbers as our limits. The narrative 1×-reward example is only an illustration.
3. **x_insider4:** keep the provenance note, and credit Masters / neurotrader888 in any gate-stack spec we actually run. Flag the 2-week paper rung and the EMA example's 95% size / 2x / no-stop settings as looser than our rules.
4. **"Fractional Kelly is not in the 51bodila post"** — confirmed, keep that correction. The Harvey-Liu-Zhu t > 3.0 citation is confirmed from the RFS 2016 paper; the "from memory" flag can be removed. Optionally note the paper's own caveat that a theory-derived factor might use a hurdle below 3.0, though 2.0 is "no longer appropriate." Our bar stays t > 3.0.
5. No other invented or broken citations turned up in the items I re-checked.

# Short note for Lead Brain (CFO)

Batch 05 is a SHRINK: none of the Owner's saved X posts is measured performance, and nothing here is a live trade. The useful residue is process. RohOnChain's checklist and code-only risk wall already match our numeric limits and should be kept, except that 10 bps per side is not an adequate cost for small caps or for Binance.US Buy/Sell/Convert (Advanced Spot is 0% maker / 0.02% taker plus slippage; I verified that on binance.us/fees). DSR and PBO, and the four-gate permutation stack — credited to Bailey & López de Prado, and to Masters / neurotrader888, not to the X accounts — should be added as gates on top of our t > 3 / 100-trade / 30-day paper path, never instead of it. The RetroChainer "GrokTrading" write-up was findable (a September article and two October posts with the three seats and an owner gate); I reviewed those, rejected the P&L, and would keep only the human gate and "caps in code."

# Re-review of the revised batch (2026-12-03 10:59 PM MST)

Independence: this re-review used the revised index and item pages under `<brain-root>/references/`, plus the Backup Researcher's recovery files cited from those pages. Other overseers' new verdicts were not opened. Tighten-only. No numbers invented.

## Verdict

**SHRINK, unchanged.** The revision does not loosen any standing rule, and it does not turn any P&L claim into evidence. Process items may still be adopted only with our numbers prevailing. Nothing here authorizes real money.

- All P&L remains **REJECT**: RetroChainer "+$84.23" and "$3,290 ahead of NVDA"; RohOnChain's "51 rejected, 0 approved"; mikoggez $500 → $32,418.70 and $300 → $41,286.40 (both labelled simulated); the unlabelled immortalhowwl $100 → $11,205.60 embed; 8no0x8 dashboard; x_insider4 "$100 → $2,158" and the +22,701.5 USDT screenshot; Reddit 1pgsphr chart. No post in the revised batch is measured or live-verified performance.
- **10 bps/side does not replace our cost defaults or the binding floor.** Where the addendum is present, pass/fail cost is the *higher* of measured all-in (taker-taker + full bid-ask + size-aware slippage) and the older flat defaults (0.70% round trip CEX, 2.0% per side DEX/memecoin). Authors' 10 bps/side or 0.15% per switch are sensitivity only. That is tighten-only. Two pages still need that floor pasted in (see Remaining fixes).
- Kelly / vol targeting "may only lower size below 0.5% equity risk and may not exceed 1x" is tighten-only. t > 3.0 stays a floor; adding DSR/Holm when many rules are tried can only raise the hurdle.

## My earlier required fixes — landed

1. **GrokTrading re-opened as a first-class source.** New page `2026-12-03-ref-retrochainer-groktrading-trading-floor.md`; the old `...-not-located.md` is a stub. The three URLs I named are the primary sources (article 2094697904971579463, 2026-09-01 2:04:32 AM MDT; posts 2109375565551862237, 2026-10-11 2:08:19 PM MDT; and 2111456543178719663, 2026-10-17 7:57:23 AM MDT). Written as a UI/process essay with no backtest. The Oct 17 "+$84.23" is classed simulated/screenshot; the Researcher reports a last-frame footer "illustrative session" (I did not re-sample the video this turn). The Nov 30 NVIDIA article is a caveat only, not a substitute. Seats REJECT as signals. SIZE $200 / STOP 2.5% are not adopted. Owner gate, visible parse, and caps-in-code remain the only process residue.
2. **RohOnChain write-up.** Rules are now stated to live in the article's code blocks. The risk-engine numbers (0.5%, 1x, R:R 1.5, 2% daily, max 5, mandatory stop) are recorded as already matching ours; the 1×-reward narrative is labelled an illustration. 10 bps/side is a liquid-major Advanced Spot sensitivity only. Harvey "from memory" flag dropped; t > 3.0 stays a floor, with the paper's caveats noted. The article's `ccxt` default `binance` (global) is correctly barred.
3. **Four-gate stack credited** to Timothy Masters (2020, ISBN 9798607808105) and neurotrader888 / `mcpt`. 2-week paper, 95% of free balance, 2x / 3x leverage, and "no stop" are void. The stack is "on top of, never instead of" 100+ trades, t > 3.0, 30-day paper, and the Owner's approval.
4. **"Fractional Kelly is not in the 51bodila post"** is kept. PBO is now cited as a February 2015 PDF and as *Journal of Computational Finance*, 2016. I confirmed the journal item independently (doi:10.21314/jcf.2016.322, published 2016-09-01). I did not re-check the "April 2017" issue listing.

## Wayback capture and dates — spot-check

- Stored capture: `2026-12-03-backup-rohonchain-2125983264603320331-wayback-capture-20261126160123.json`. `data.id` = 2125983264603320331, `data.created_at` = 2026-11-26T16:01:23.000Z, which equals 9:01:23 AM MST and matches both the snowflake decode and the Wayback timestamp in the filename (`20261126160123`). `public_metrics.impression_count` = 8 at capture; `editable_until` = 2026-11-26T17:01:23.000Z. The post quotes article 2125962364436791775 and has one image attachment.
- Visible `note_tweet` is the leaked-prompt teaser ("Time needed: 5 minutes", "2-day plan", "Save it before they delete it"). It does **not** itself list 70/30, 10 bps, or t > 3. That matches the revised page. The Backup Researcher's by-eye transcription of the image prompt does contain all five rules, the matching risk-engine numbers, and a ladder of 30 days on paper then 10% live. I did not re-OCR the image this turn; I treated the transcription as the Backup Researcher's, with that caveat already on the recovery page.
- Stored syndication file is a `TweetTombstone`: "This post was deleted by the post author." I did not re-fetch web.archive.org or cdn.syndication.twimg.com this turn. The stored files are internally consistent.

## Backup findings — checked against the cited files

- **x_insider4 "proof"** is described as a mobile wallet screenshot of +22,701.5 USDT on Tron with date, sender and hash blurred, hence unverifiable. P&L stays REJECT.
- **$300 → $41,286.40** is attributed to embed 2125639428379230476, posted **2026-11-25**, labelled "illustrative build, numbers are simulated," earlier than the Nov 28 article and the Nov 29 $500 → $32,418.70 post (also labelled simulated). Still REJECT.
- **immortalhowwl** embed 2126288856253075521 ($100 → $11,205.60, no simulation label) is recorded as unverified. REJECT.
- **CoinTalk_Daily-bio cluster:** from the Backup Researcher's named handles I count **11 unique** accounts across the two threads (0x_exit: 8; mikoggez: 7; overlap of 4). I did not find a "15" figure in the revised Researcher pages. The cluster is engagement text and a shared bio tag; common operation is not proven.
- **Reddit r/algotrading 1pgsphr:** reddit.com itself is reported as 403 to ordinary fetches; the thread was recovered from Arctic Shift (post + 34 comments) and a Wayback capture (2026-02-17 15:45:57 UTC). No strategy results are given in the text; the chart is a short window with a small unmarked pnl_quote and is **not evidence of an edge**. Zero-maker-fee assumptions are not to be copied into our tests.

The mikoggez limits table is present and correctly voids 35% of equity, 105% implied exposure, −15% daily, 3-night paper, and "CLEAN → buy."

## Remaining fixes

1. **51bodila testable section is missing the cost addendum it claims to include.** Revision (d) says the Overseer 3 addendum is "in the testable section," but that section still only says "Fees. 0.70% round trip base (high 1.30%)." Paste the binding "HIGHER of measured all-in and the older flat default" paragraph there, as on the other item pages. 0.70% is not a loosening relative to 10 bps, but the page should not describe an addendum that is not on the page.
2. **8no0x8 still cites the pulse-veto plan at 15 bps per side** (30 bps round trip), which is below the 0.70% CEX floor. Update that line, and the testable version, so 15 bps cannot be used as pass/fail on Coinbase/Kraken. The addendum's "never use a lower flat cost" rule applies here too.
3. **Garbled sentence** on the x_insider4 revisions paragraph (the Masters URL / ISBN clause is mashed together). Clean it up; the credit itself is already correct.
4. Optional: the index could say explicitly that 1pgsphr has **no measured trading result**, not only that the recovery is closed.

No other loosened rule or rehabilitated P&L was found in the revised files I read.
