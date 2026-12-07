---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: RetroChainer
rating: SHRINK (process only: owner gate, visible parse, caps in code). Three seat strategies REJECT as signals. All P&L REJECT.
---

# RetroChainer — GrokTrading: "I Built My Agents a Trading Floor Instead"

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK on batch 05):** the "GrokTrading" material was locatable. This page replaces the earlier "not-located" draft, which had used the author's later Nov 30 NVIDIA article as a stand-in. That November article is **not** a substitute; a short caveat on its recurring "25 of 31" figures is kept at the end, as a separate item. I fetched and read the three posts named by the Overseers myself (x namespace `get_posts_by_ids`; article `plain_text`; Oct 11 photo; Oct 17 video sampled frames + last frame). Only what I verified is stated below. Linked GitHub profile `https://github.com/RetroChainer` returned HTTP 404 (no public repos) on 2026-12-03. (f) 2026-12-03 ~11:08 PM MST: opened the 6–15 Sept 2026 headline-P&L series (optional O3-3). Classification and dated links are in a new section below. Nothing in that series is measured.

## URL, date, and what was read
Primary sources (all by RetroChainer; times converted from UTC to America/Denver):
1. **Article (tweet body is only a t.co link; the title holds the camel-case name):** https://x.com/RetroChainer/status/2094697904971579463, title "GrokTrading: I Built My Agents a Trading Floor Instead", posted **2026-09-01 08:04:32 UTC = 2026-09-01 2:04:32 AM MDT** (UTC-6). 466,706 impressions, 128 likes, 18 reposts, 14 replies, 20 quotes, 389 bookmarks at fetch. Linked article id 2094403723007066112. Full `article.plain_text` read (8,927 characters). The article has no `entities.code` blocks; it links GitHub and Telegram at the end. Article images exist in the API media list; I did not transcribe every article image. The Oct 11 post's attached photo is a one-page figure of the same essay (title, abstract, floor diagram, parse chips, five rules).
2. **https://x.com/RetroChainer/status/2109375565551862237**, posted **2026-10-11 20:08:19 UTC = 2026-10-11 2:08:19 PM MDT**. 2,403 impressions, 44 likes, 4 reposts, 6 replies, 32 bookmarks. Quotes the September article. Long text in `note_tweet.text`. One photo (the figure described above).
3. **https://x.com/RetroChainer/status/2111456543178719663**, posted **2026-10-17 13:57:23 UTC = 2026-10-17 7:57:23 AM MDT**. 1,392 impressions, 46 likes, 3 reposts, 4 replies, 25 bookmarks. Quotes the September article. Long text in `note_tweet.text`. One 15.06-second vertical video; I sampled a six-frame sheet and a full-resolution last frame (not a frame-by-frame read).

A camel-case search `from:RetroChainer GrokTrading` misses these: later posts use the one-word lowercase **"groktrading"** (verified in the Oct 11 and Oct 17 bodies), and the September tweet body is only a link.

## Author
RetroChainer, id 1906731538529820672, account created 2025-03-31, **7,962 followers**, blue-verified flag, bio "AI engineer · AI agents · Automations. VectorX_Media".

## Plain-English summary of what the three posts actually describe
This is a **UI / architecture write-up**, not a backtest. The thesis, pinned in the article: "Not a chat. A trading desk." Chat has "no geography"; a room has seats and a gate you can see.

- **Three hired seats**, each on its own VM, with a name, a desk and a chart: **NOVA** runs momentum on BTC and ETH; **PICO** buys dips on SOL; **VEGA** takes breakouts across BTC, ETH and SOL. An agent "works only while it is seated" (the article says this is a branch in the code, not decoration). Grok Bot sits at a **lock-in desk** in the middle.
- **Plain words in, chips out, then START unlocks.** The worked sentence in the article is: "Breakout only. Buy strength above the hour high. Size $200. Stop 2.5%." The composer turns it into chips the article lists as STYLE BREAKOUT, ASSETS BTC ETH SOL, SIZE $200, STOP 2.5%, TAKE 5%, **MAX 2**, then prints STRATEGY VALIDATED. The article and both October posts say **MAX 2 was added by the room, not typed**. If the sentence does not parse, START stays dark; there is "no 'let me try my best' path."
- **Constraints live in the room, not in the prompt.** The Oct 17 post: "NO MORE THAN 2 POSITIONS AT ONCE" is "one rule I never typed"; "constraints live in the room, not in the prompt." The article's five design rules: give every process a name and a chair; show the parse before the action; put the constraint in the room, not the prompt; make the owner gate a visible object; let important events take time (the lock-in walk is "deliberately slow").
- **Owner gate.** "Real orders stay with you." Everything the floor produces stops at a visible gate; "anything that reaches outward waits for a person." The stated reason is a shared-machine blast radius (the article cites xAI's own shared-computer warning). The author keeps "the boring job": "every order out of the room goes through my hand" (Oct 11).
- **One feed, one price stream.** Actions are timestamped in the order they happened. The article's example feed lines are "12:28:38 VEGA closed ETH. 12:28:35 VEGA LONG SOL. 12:28:11 NOVA LONG ETH." The Oct 17 post gives a similar three-line feed: "12:28:35. long sol. $200. / 12:28:38. closed eth. +$84.23. / 12:28:40. verified close sealed." When a position closes, the seat "walks" to the lock-in desk and says "LOCKED IN." The article says only a completed, verified close makes that walk, and nothing is sealed twice.
- **Two floors.** Crypto Floor: BTC, ETH, SOL. Meme Floor: DOGE, PEPE, WIF, plus a token scanner that "takes a Solana mint and drops it onto the meme tape." Same seats, same gate, different tape and palette. The article's reason for splitting them: "Mixing a majors book and a memecoin book in one view is how people accidentally size a memecoin like a major."
- **Shared cloud computer.** Seats share files, browser sessions and logins; work continues after the laptop is closed. The article presents this as a handoff, and as the reason a night shift is possible — and also as the reason the gate exists.
- **What is next (article only, unbuilt):** more seats than desks (shift scheduling), handovers between floors, a strategy library that grades saved templates after the fact.

The Sept 1 article contains **no backtest, no trade log, and no performance claim**. It does say "Nothing on that screen is a mockup. Every state you can see is produced by the thing underneath it." That is a claim about the software, not a measured result.

## What the October posts add, and what I verified on screen
- Oct 11 restates the three jobs, the lock-in walk, and the owner gate, and points to "five rules worth stealing at the bottom" (those rules are in the article / the attached figure). The photo is a typographic poster of the essay, not a live P&L tape.
- Oct 17 headlines **"+$84.23 ON ONE ETH CLOSE, $200 A TRADE"**. The same +$84.23 / $200 / 12:28:38 close appears in the post text, in the article's feed example, and on the video's last frame ("EVENT FEED · 12:28:38 VEGA closed ETH +$84.23"). The last frame also shows chips MAX 2 "added by the room — not typed", a session checklist, a "Load a token / Solana mint onto the meme tape" control, and a terminal line `~/floor $ strategy "Breakout only. Buy strength above the hour high. Size $200. Stop 2.5%"`. The footer on that frame reads, as I saw it: "not financial advice - illustrative session · fills and P&L as shown in one demo". No wallet address or transaction hash is visible in the post text or in the frames I sampled.
- Overseer 3 notes a later September series of headline P&L posts with changing principals; I did not re-open those posts and do not repeat their figures here.

## Evidence classification
| Claim | Class | What is shown |
|---|---|---|
| Three seats, visible parse, caps in the room (MAX 2), owner gate, lock-in walk, two floors | **Design write-up** | Described in the article and both October posts; drawn on the Oct 11 figure and on the Oct 17 video UI. Not independently runnable: the linked GitHub profile has no public repos (HTTP 404 on 2026-12-03). |
| "Nothing on that screen is a mockup" | **Claim** | Author's statement about the UI. Not independently verified. |
| "+$84.23" on one ETH close, size $200, MAX 2 | **Simulated / screenshot** (unlogged) | Repeated in text and on a custom UI. The video's last-frame footer calls it an "illustrative session". No wallet, venue statement or hash. |
| Seat strategies (NOVA momentum BTC/ETH, PICO dip-buy SOL, VEGA breakouts) as edges | **Unverified signals** | Named jobs only. No rule definition beyond the one worked "hour-high breakout" sentence, no test, no holdout. |

## Hype / promo flags
- Telegram invite in the article: `https://t.me/+llXj1cxFxTA1OWQ6`. GitHub link `https://github.com/RetroChainer` does not resolve to a public profile or public repos (404). Bio links VectorX_Media.
- Lowercase "groktrading" branding in later posts; all-caps hooks on the October posts ("$200 A MONTH FOR GROK BOT…", "+$84.23 ON ONE ETH CLOSE…").
- Positive and specific: the owner gate, "show the parse", and "constraints in the room" are described clearly, and the September article itself makes no performance claim.

## How it fits our team
- **Worth keeping, tighten-only, bound to our numbers:** a visible owner gate on every outward order (fits "the Owner buys manually"); show the parse before START; concurrency, stops and size caps enforced in code, not in a prompt. MAX 2 open is stricter than our max 5.
- **Must not be adopted as standing limits:** a fixed SIZE $200 (not equity-relative); STOP 2.5% / TAKE 5% as if they replaced 0.5% equity risk and our stop-with-every-buy rule. A 2.5% *price* stop is not 0.5% *equity* risk. The implied R:R of 5%/2.5% = 2.0 meets our 1.5 floor on paper, but only if those percentages are actually used as the stop and target, which is unverified.
- **Not adopted as signals:** the three seat strategies. Meme-floor Solana mints are not a Binance.US spot book.
- **Nov 30 NVIDIA article is out of scope as a substitute.** Its judge (30 days, 3 blocks, 0.15% per switch) is looser than our bar (100+ trades, t > 3.0, and the team cost model). Recurring "25 SELL of 31" figures across assets and toolchains have no evidential weight (see caveat below).

## Testable version for the Backtester (paper only)
This page does **not** propose testing NOVA / PICO / VEGA as live or paper signals. The testable residue is process:
- Any paper or small-size path we run should reject an order unless (1) a human owner has approved that order, (2) the parsed chips (style, assets, size, stop, take, max positions) are printed and match the intended rule, and (3) numeric caps are applied in code using **our** limits (0.5% equity risk, 1x exposure, R:R ≥ 1.5, 2% daily loss, max 5 open, a stop with every buy) rather than $200 / 2.5% / MAX 2.
- **Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. Data: Coinbase, Kraken or Binance.US are acceptable. Binance (global) is not.

## Caveat (separate item, not a substitute): Nov 30 NVIDIA article
https://x.com/RetroChainer/status/2127352234023260610, "How to Build an AI Trading Desk From 4 Free GitHub Repos ($3,290 Ahead of Holding NVIDIA)", posted 2026-11-30 10:41:11 UTC = 3:41:11 AM MST. This was the stand-in in the withdrawn "not-located" draft. The "$3,290 ahead of holding NVIDIA" and "25 of its 31 calls were SELL" figures are unlogged claims; the same "25 of 31" pattern recurs in earlier ETH-desk posts in the author's series. A 30-day / 3-block judge and 0.15% per switch are looser than our bar and are not adopted. The four repos named there (statsforecast, TradingAgents, backtesting.py, duckdb) were verified earlier via the GitHub API; that verification is about the libraries, not about this author's P&L.

## 6–15 September 2026 headline P&L posts (opened 2026-12-03)
Search: `from:RetroChainer`, start 2026-09-06T00:00:00Z, end 2026-09-16T06:00:00Z, two pages of `search_posts_all` (38 posts including self-retweets). Long text from `note_tweet.text`. I did not open the attached videos or images, and I did not page earlier than **2026-09-06 9:48 AM MDT** (the last original on page 2; any posts between 2026-09-05 6:00 PM MDT and that time, still inside the UTC start, were not fetched). Times below are America/Denver, MDT (UTC-6). Self-retweets are omitted.

All of the overnight-desk P&L headlines in this window are **claims**. None is measured or live-verified: the post text has no wallet address, venue statement, or transaction hash offered as proof (some posts mention Robinhood-rail token ids; that is not a trade log). None of the texts I read is self-labelled "simulated" or "illustrative." Most quote the Sept 1 GrokTrading article. Several attach a video I did not open. Several include the link `http://fomo.family/r/RetroChainer`. Starting principals change from post to post. Four of them use the same close time, "by 07:08 in the morning" (or "by 7 AM"). Where I checked, start + "plus $X" equals the close, and the stated percent is a rounding of X / start. That only shows internal arithmetic, not a real result.

| Date (MDT) | URL | Headline in the post text | Class |
|---|---|---|---|
| 2026-09-06 2:15 PM | https://x.com/RetroChainer/status/2096693881119105419 | $50,000 went into groktrading and by 7 AM the wall says $69,680 (plus $19,680, plus 39%) | **Claim** |
| 2026-09-07 3:52 AM | https://x.com/RetroChainer/status/2096899512048501204 | $20,000 became $74,759 (plus $54,759, plus 273%, by 07:08) | **Claim** (fomo.family link) |
| 2026-09-08 4:33 AM | https://x.com/RetroChainer/status/2097272115942633792 | $25,000 became $110,373 (plus $85,373, plus 341%, by 07:08) | **Claim** (fomo.family link) |
| 2026-09-09 12:46 PM | https://x.com/RetroChainer/status/2097758483978281437 | $35,000 became $95,734 by morning (plus $60,734, plus 173%, by 07:08) | **Claim** (fomo.family link) |
| 2026-09-10 6:34 AM | https://x.com/RetroChainer/status/2098027329448525982 | $15,000 became $49,496 (plus $34,496, plus 229%) | **Claim** (fomo.family link) |
| 2026-09-11 1:25 PM | https://x.com/RetroChainer/status/2098493160917774379 | $10,000 became $40,369 (plus $30,369, plus 303%) | **Claim** (fomo.family link) |
| 2026-09-12 8:15 AM | https://x.com/RetroChainer/status/2098777492114768040 | $20,000 into $39,587 in a single run (plus $19,587, plus 97.94%) | **Claim** (fomo.family link) |
| 2026-09-12 12:37 PM | https://x.com/RetroChainer/status/2098843578189693288 | $56,000 became $80,077 (plus $24,077, plus 42.99%) | **Claim** (fomo.family link) |
| 2026-09-13 6:59 AM | https://x.com/RetroChainer/status/2099120755132797442 | Nightshift: bank $9,112, session up $688.57 on 26 trades, 19 green | **Claim** |
| 2026-09-13 1:11 PM | https://x.com/RetroChainer/status/2099214425957802022 | A wallet that had not moved in 385 days; $10,000 closed the session at $30,000 (plus $20,000, plus 200%) | **Claim** |
| 2026-09-14 2:59 AM | https://x.com/RetroChainer/status/2099422731468955801 | A wallet that slept 378 days moved 5.817 ETH; $50,000 to $76,899 (plus $26,899, plus 53.8%) | **Claim** |
| 2026-09-14 10:17 AM | https://x.com/RetroChainer/status/2099533123478253677 | $90,000 turned into $126,396 (plus $36,396, plus 40.44%) | **Claim** (fomo.family link) |
| 2026-09-15 7:08 AM | https://x.com/RetroChainer/status/2099847782613827707 | $65,700 became $98,077 (plus $32,377, plus 49.28% on the wall) | **Claim** (fomo.family link) |
| 2026-09-15 12:02 PM | https://x.com/RetroChainer/status/2099921844555907299 | FlyTrading: $30,000 became $56,798 (plus $26,798, plus 89.33%) | **Claim** (fomo.family link) |

Other originals in the same window were not overnight-desk P&L: an OpenAI/xAI " $1,500 to $3,000 saved" pricing post (2026-09-06 9:48 AM MDT, https://x.com/RetroChainer/status/2096626639970943192, and a similar one on 2026-09-10 1:35 PM, https://x.com/RetroChainer/status/2098133370891055589); a $0 MIT-license GitHub tool post (2026-09-07 11:21 AM, https://x.com/RetroChainer/status/2097012362775523612); a $LAPTOP memecoin write-up (2026-09-08 11:14 AM, https://x.com/RetroChainer/status/2097373029252624384); and a read-only "HOP OUT" depth-walk post that says "no keys, no signer, no transaction path, no buy button" (2026-09-11 7:30 AM, https://x.com/RetroChainer/status/2098403768438010255). Those are also unmeasured claims or product notes, not results.

## Needs Backup Researcher
None blocking. Optional: article-image layout inside the Sept 1 X Article (plain text was read); whether a GitHub account exists under a different name; the attached videos on the September P&L posts (not opened here).
