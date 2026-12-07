---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: x_insider4
rating: ACCEPT as process reference; team numbers prevail. P&L REJECT.
---

# x_insider4 — "4 gates kill the lucky strategies" (Fable 5.2 strategy-research desk)

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK, plus the Backup Researcher's image recovery):** (a) Any gate stack we actually run is **credited to Timothy Masters**, *Permutation and Randomization Tests for Trading System Development* (2020, ISBN 9798607808105), **and neurotrader888** (video and `github.com/neurotrader888/mcpt`). There is no repo named "Masters". The Testable version is titled accordingly. Implement from the current (post-erratum) code; Overseer 3 notes a first-edition `IND.CPP` erratum. The previously cited site URL, `timothymasters.info/market-trading`, returned HTTP 404 (Overseer 1). (b) **Looser-than-our-rules settings, not adopted / void:** the 2-week paper rung (ours is 30 days), the EMA worked example's "Position size: 95% of free balance", "Leverage: 2x" and "Stop-loss / take-profit: none", and the 3x leverage in the demo video. (c) Overseer 3 reports that the article's p-value thresholds are the **video's** thresholds, that the video includes a failed walk-forward demo of the author's own Donchian example with **p = 22%**, and that permutation tests as used there ignore volatility clustering and long memory. I did not re-watch the video; those three points are attributed to Overseer 3. (d) Overseer 3's own Coinbase-file price check: at the dashboard clock 07:31 MST (14:31 UTC) the on-screen SOL print 80.72 sat outside that hour's Coinbase range (73.66–75.51) and above the UTC day's high (78.42). I did not re-run the prices. (e) **Backup Researcher:** the article's only "proof" image is a mobile wallet screenshot of +22,701.5 USDT on Tron with the date, sender and transaction hash **blurred**, so it cannot be verified on-chain; a received transfer also does not show how the money was earned. Details: [2026-12-03-backup-x-article-images-and-embeds.md](2026-12-03-backup-x-article-images-and-embeds.md). (f) The gate stack is added **on top of**, never instead of, 100+ trades, t > 3.0, 30-day paper, and the Owner's approval.

## URL and date
- Main item (X Article, found by search `from:x_insider4`): https://x.com/x_insider4/status/2121606236390965643, title "How to Run a 24/7 Strategy Research Desk with Fable 5.2". Posted **2026-11-14 14:08:38 UTC = 2026-11-14 7:08:38 AM MST** (America/Denver, UTC-7). Teaser text: "I let Claude Fable 5.2 run my trading research every night. It plans the tests. A lab runs the math. 4 gates kill the lucky strategies. Full setup, every prompt".
- Companion post: https://x.com/x_insider4/status/2121619798429712672 ("THIS SHOULD BE F**KING ILLEGAL — ONE PROMPT BEFORE BED... $100 TO $2,158 BY MORNING"), **2026-11-14 15:02:32 UTC = 8:02:32 AM MST**, quotes the article, has a 33 s screen-recording video.
- Metrics at fetch (2026-12-03 ~10 PM MST): article 1,559,272 impressions, 468 likes, 38 reposts, 25 quotes, 21 replies, 1,313 bookmarks. Companion post 3,601 impressions, 42 likes, 7 reposts, 6 replies.
- Read via x namespace: `get_posts_by_id` with `article.plain_text` + code blocks (full article, ~13k chars); 15 replies via `conversation_id` search (the whole thread); video frames sampled with ffmpeg.

## Author
x_insider4 "INSIDER", id 1174357660147355651, account created 2019-09-18, **12,371 followers**, blue-verified flag, bio "Founder | BTC since 19' | AI addict |".

## Plain-English summary of the ideas
1. Give the AI a **process**, not a question ("find me a profitable strategy" gets a confident story).
2. **The model judges, a deterministic backtest engine does the arithmetic** (a model that computes its own backtest can hallucinate one).
3. Measure returns **per bar** (`r_t = position_t × ln(close_{t+1}/close_t)`, position ∈ {1, 0, −1}), which gives far more data points than counting trades.
4. Every strategy must pass **four gates in order**:
   - Gate 1: in-sample excellence on a 4-year development window ("excellent, not suspiciously perfect").
   - Gate 2: in-sample permutation test: shuffle price history into random paths with the same start/end/statistics but no real patterns, re-optimize on each, **1,000 permutations, pass if p < 1%** (p = share of shuffled runs that beat the real result).
   - Gate 3: walk-forward: optimize on 4 years, trade the next 30 days, roll forward; "still worth trading".
   - Gate 4: walk-forward permutation: shuffle only the data after the first training window and rerun the whole walk-forward on **200+ permutations; pass if p < 5% (1 year of OOS) or p < 1% (2+ years)**.
5. Prefer a **plateau** over a spike: sweep parameters; reject anything that only works at one setting; pick the middle of the plateau.
6. Each idea must name "who loses on the other side of the trade".
7. Promotion ladder: PAPER (2 weeks, every trade logged) → MATCH (paper consistent with walk-forward) → LIVE SMALL → FULL SIZE; daily risk limits and a kill switch; weekly re-run of the walk-forward permutation test.
8. Do not reuse "unseen" data to choose between strategies (100 ideas on the same year = selection bias).

## Provenance check (important)
The four-step structure, "in-sample excellence → in-sample Monte-Carlo permutation → walk-forward → walk-forward Monte-Carlo permutation", with "optimize on the last four years" and "re-optimize every 30 days", matches the March 2025 YouTube video *"How I Develop Trading Strategies | Permutation Tests and Trading Strategy Development with Python"* by neurotrader888 and his repo https://github.com/neurotrader888/mcpt ("Monte carlo permutation tests", 441 stars, last push 2025-03-03; verified by GitHub API 2026-12-03). The underlying statistics come from Timothy Masters, *Permutation and Randomization Tests for Trading System Development* (2020, ISBN 9798607808105). The previously cited site URL, `timothymasters.info/market-trading`, returned HTTP 404. **The article text I read does not credit either.** (I did not watch the video; the match is from its published chapter notes and the repo description.) This does not make the method wrong. It means the author did not originate it and the method's credibility rests on Masters, not on the author's P&L.

## Evidence classification
| Item | Class | Exactly what is shown |
|---|---|---|
| Four-gate method, per-bar returns, plateau rule | **Method (not a result)** | Standard Monte-Carlo permutation testing; no code, no repo, no data of the author's own. |
| "On November 13 I withdrew +22,701.5 USDT in trading profit." | **Claim** (screenshot blurred, unverifiable) | Backup Researcher: the only proof image is a mobile wallet screenshot of +22,701.5 USDT on Tron with the **date, sender and transaction hash blurred**, so it cannot be verified on-chain; a received transfer also does not show how the money was earned. |
| EMA 20/50 BTC 4h worked example: "4 beat it → p = 0.4% → moves on. 37 beat it → p = 3.7% → ... out." | **Illustrative** | Phrased as "Take the EMA 20/50 crossover from earlier"; no data window, no code. Treat as illustration. Note the same "0.4%" later appears as a result (next row). |
| "on 11 Nov 2025 – 11 Nov 2026 this exact strategy lost about 2.6% with a large drawdown" | **Claim** (against own interest) | The only negative result shown; produced by an unnamed "lab". |
| Companion post: "$100 TO $2,158 BY MORNING", "31 trades. 71% win rate. Max drawdown -9.8%. Funding earned +$48.20. Best trade: BTC long, +$408.10", "This one had a 0.4% chance of being luck", "Asia-open momentum had a Sharpe of 6.1. Killed for being too perfect." | **Simulated/screenshot** | The video (Safari, `app.hyperliquid.xyz/trade`, Sat Nov 14 07:31) shows: account value **$2,149.50**, "+$2,049.50", "21.49x", "start $100.00, 21:00 → 07:29", **trades 30**, win rate 71%, max DD −9.8%, funding earned **+$48.15**, fees −$21.68, leverage 3x; a fill table (BTC LONG +$408.10, SOL SHORT +$257.30, ETH LONG +$142.90, BTC SHORT +$311.50, SOL LONG −$22.40, ETH SHORT +$96.80). Notification: "Claude · Morning report ready — 10 ideas → 1 survivor · 1 decision for you". **Mismatches with the post text: $2,149.50 vs $2,158; 30 trades vs 31; +$48.15 vs +$48.20.** No wallet address or transaction hash anywhere. |
| Later posts (Nov 30, Dec 1) with "ALL-TIME PNL ON THIS WALLET: +$121,275 / +$125,113" and new sessions ($300→$5,150, $120→$3,958) | **Claims** (context only, not studied) | Arithmetic is internally consistent (121,275 + 3,838 = 125,113 where 3,838 = 3,958 − 120 = 1,905 + 1,933), but there is still no verifiable record. |

## Hype / promo flags
- "THIS SHOULD BE F**KING ILLEGAL", "$100 TO $2,158 BY MORNING", "Keep a tenth of this pace and $100 makes $205 a night" (extrapolation from a one-night screen).
- The "lab" with an MCP server (data, 1-minute candles + order-book snapshots, templates, paper and live execution on Hyperliquid/Binance/Bybit) is **never named**; the article shows placeholders (`claude mcp add --transport http <lab-name> <lab-mcp-url>`). Two repliers ask "What labs are you guys using?" (2026-11-26) and "Where are the prompts" / "is there someone who has the promt?". An unnamed platform being pitched as a requirement is a possible undisclosed promotion (inference, not verified).
- Reach ratio: 1.56M impressions vs 468 likes (0.03%). Could be algorithmic or boosted distribution; unknown.
- Replies include spam/promo accounts: "🔥FREE ACCESS BUY&SELL SIGNALS- JOIN DISCORD NOW" (TOOLDOORS), a memecoin shill ($CRYM), an "AgentOS" plug. One substantive skeptic (DrakosUnchained, 2026-11-24): "Possible to build, but the claimed results are hype."
- Disclaimer in the article: "Not financial advice. My past results and any backtest don't guarantee future results."
- Model facts in the article (Fable 5.2 benchmarks, prices, "Max scores lower than Xhigh") are the author's table and were not checked here; they are irrelevant to the method.

## How it fits our team
- **Backtester:** the strongest reusable piece in the batch. A standard "gate stack" for every candidate rule from batches 01–04: permutation p-value, walk-forward, walk-forward permutation, plateau check, with the number of trials logged (pair with Deflated Sharpe from the 51bodila page).
- **Overseers:** can use the gate results as an objective checklist item ("which gates did the claim pass, with how many trials?").
- **Brain:** record that permutation-gating is the accepted way to separate skill from selection bias in our rule tests; record the provenance (Masters; neurotrader888) rather than the X author.
- Caveat: permuting bar returns destroys all serial structure, so it tests "better than noise", not "better than a trivial benchmark" (buy-and-hold, random timing with the same exposure). Add that benchmark.

## Testable version for the Backtester (paper only, no trading): four-gate permutation stack, after Masters and neurotrader888
**Credit.** Method: Timothy Masters's permutation and randomization tests; Python reference implementation and four-step walk-through by neurotrader888 (`github.com/neurotrader888/mcpt`). We adopt it as a method from them; x_insider4 is only the source of the prompt wording.
**Question.** Does the four-gate stack (a) behave correctly on known data (positive and negative controls) and (b) reject or pass simple crypto rules on Coinbase/Kraken history?
- **Data.** Coinbase Exchange public candles (no key), the hourly files already built for the phi test (`raw/research/batch-04-phi-test/`): BTC-USD and ETH-USD from 2019-01-01, SOL-USD from 2021-06-01, to 2026-12-04; resample to 4h. Kraken spot trades as a cross-check on one asset. Never Binance (global); Coinbase, Kraken or Binance.US are acceptable.
- **Rules fed to the gates (the harness is the product, not the rules).** R1 EMA fast/slow crossover, long/short flip (article's example; grid fast {10,15,20,25,30} × slow {40,50,60,80,100}). R2 Donchian breakout (lookback grid 12–120 bars; the rule used in the neurotrader888 walk-through). R3 a random-sign rule with the same turnover (negative control). R4 a planted-edge series: synthetic returns with a known small AR(1) drift (positive control).
- **Split.** First 70% of bars = development: Gates 1–2 on the first ~4 years, Gate 3–4 on the remainder of the 70%. **Last 30% = untouched holdout, run once** after the rule and parameter policy are frozen.
- **Gate settings.** Gate 2: 1,000 permutations, p < 1%. Gate 3: re-optimize every 30 days. Gate 4: 200 permutations of the data after the first training window; p < 5% (1 year OOS) or < 1% (2+ years). Statistic: net profit factor and net mean per-bar log return.
- **Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. Costs charged on each position change. EMA flip rules at 4h turn over often, so expect cost to dominate (state it, don't hide it). Data: Coinbase, Kraken or Binance.US are acceptable. Binance (global) is not. Log the trial count in the header; apply DSR and/or Holm when more than a handful of rules are tried. Sizing is capped at 0.5% equity risk per trade and 1x exposure (volatility targeting and Kelly may only lower size).
- **Multiple comparisons.** Count every rule × parameter configuration tried; report Deflated Sharpe for survivors; Holm-correct the family of gate p-values across assets.
- **Success criteria (frozen).** (1) Harness validity: R3 passes all four gates in ≤ 5% of 200 random-rule trials; R4 passes in ≥ 80% (power). (2) A real rule "survives" only if it passes all four gates on at least one asset **and** the one-shot holdout net return is > 0 with the same sign, after pass/fail costs. Anything else is reported as "not an edge", including for the article's own EMA 20/50 example.
- **Output.** Table: rule, asset, trials counted, Gate 1–4 p-values, holdout net return, verdict (credit line: Masters; neurotrader888). Save to `brains/crypto/backtests/<date>-four-gate-harness/`.


## Needs Backup Researcher
**Closed** for article images (see the Backup Researcher's image note). The unnamed "lab" in the article is still not identified and is not blocking.
