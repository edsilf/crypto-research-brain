---
date: 2026-12-03
status: revised-after-overseer-review
batch: 05 (X references)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
handle: 51bodila
rating: SHRINK (ACCEPT DSR and PBO as gates; the 20 links are real; "teach your LLM to trade" is unsupported; Kelly may only lower size)
---

# 51bodila — "10 repos + 10 PDFs by the richest quants & hedge funds" reading list

## Revisions
- **2026-12-03 10:53 PM MST (after Overseer 1, 2 and 3 verdicts SHRINK):** (a) "Fractional Kelly is not in the post" is confirmed and kept. (b) PBO citation: the PDF opened (https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) is the Feb 2015 revision; the cited publication is Bailey, Borwein, López de Prado and Zhu, *Journal of Computational Finance*, 2016 (a repository listing of the issue as April 2017). (c) Kelly, fractional Kelly, or volatility targeting may **only lower** size below the 0.5% equity-risk cap and may not exceed 1x exposure. (d) Team cost and data follow the Overseer 3 addendum in the testable section.

## URL and date
- https://x.com/51bodila/status/2126760696079683802, posted **2026-11-28 19:30:37 UTC = 2026-11-28 12:30:37 PM MST** (America/Denver, UTC-7). Full text read from `note_tweet.text` (3,095 chars); 20 links read from `note_tweet.entities`; 30 s video sampled; 25 replies read (thread has 17 replies; the search returned more because it includes the author's own replies).
- Quotes 0xCodila's X Article (2125623560689369440, 2026-11-25 16:12 UTC = 9:12 AM MST, "Google Antigravity + Gemini 4 Neon: How To Master Agent Teams in Claude Code KILLER (Full Course)"), read in full. It is a general agent-tooling course with an ad for the author's Substack/LinkedIn, **not a trading system**, although the post says "put them to work with Gemini 4 Neon - the full system is below".
- Metrics at fetch: 13,717 impressions, 186 likes, 20 reposts, 17 replies, 286 bookmarks, 1 quote.

## Author
51bodila "bodila", id 1848745785393020929, account created 2024-10-22, **17,883 followers**, blue-verified flag, bio "AI - trader & builder | writing about AI on Wall Street | minara" (minara appears to be an affiliated/employer project; not checked).

## Plain-English summary
A list of 20 resources the author says will "teach your LLM & AI agents how to trade & research FOREVER", to be pasted into an agent as a prompt: 5 "build" repos, 5 "test before you trade" repos, 5 "how funds find returns" papers, 5 "sizing, overfitting & risk" papers. The author then points to "Gemini 4 Neon #1 trading model" (unsupported) as the model to run it on. The 30 s video is a slide-style dashboard titled "TRADING AGENTS — 10 repos + 10 papers — BlackRock, JPMorgan, Two Sigma & more" with a "$21T" tile and per-item "Quant Playbook" cards (e.g., card 11: "Time Series Momentum ... 58 futures markets, 1985–2009, 40% vol target"; "Paste this post into your AI agent. All 20 links are in the post.").

## The 20 items with a real reference (I opened each; HTTPS checked 2026-12-03)
**Repos (GitHub API, 2026-12-03):**
| # | Item | Reference and one-line reality check |
|---|---|---|
| 1 | python-training | https://github.com/jpmorganchase/python-training — Jupyter notebooks teaching Python to business analysts/traders; 14.5k stars, Apache-2.0, last push 2026-11-13. A tutorial, not a strategy source. |
| 2 | agent_skills | https://github.com/janestreet/agent_skills — "Agent skills" repo (MIT), 15.3k stars, pushed 2026-11-30. Post says "the ones they use day to day internally"; the repo description says only "Agent skills", so that claim is not verifiable. |
| 3 | pysystemtrade | https://github.com/pst-group/pysystemtrade — Rob Carver's systematic-trading framework in Python (GPL-3.0, 3.7k stars, last push 2026-11-02); companion book *Systematic Trading* (Harriman House, 2015). Directly relevant: trend rules and volatility-based position sizing. |
| 4 | example-scripts | https://github.com/numerai/example-scripts — starter models for the Numerai tournament (MIT, 1.2k stars, pushed 2026-11-18). Equity-factor data, not crypto. |
| 5 | inside-at-hrt | https://github.com/hudson-trading/inside-at-hrt — coding exercises for HRT's event (59 stars, no license, pushed 2026-08-13). Order-book reconstruction practice; low relevance. |
| 6 | zipline | https://github.com/quantopian/zipline — event-driven equity backtester (Apache-2.0, 20.3k stars, **last push 2024-02-13**; Quantopian is defunct). Stale for crypto. |
| 7 | pyfolio | https://github.com/quantopian/pyfolio — returns/drawdown/risk tear sheets (6.4k stars, **last push 2023-12-23**). Stale; the idea (tear sheets) is reusable. |
| 8 | alphalens | https://github.com/quantopian/alphalens — tests whether a factor predicts returns (4.5k stars, **last push 2024-02-12**). Stale; useful method for factor-IC tests. |
| 9 | flint | https://github.com/twosigma/flint — Spark time-series library (1.2k stars, **last push 2020-07-03**). Stale; point-in-time joins is a good idea, library is not needed. |
| 10 | advisor-center-agent-skills | https://github.com/blackrock/advisor-center-agent-skills — 7 stars, Apache-2.0, pushed 2026-11-12. For advisor workflows; the "portfolio risk" description is the post's, the repo has no description. |

**Papers/PDFs (each URL opened; first page read):**
| # | Item | Reference and one-line reality check |
|---|---|---|
| 11 | Time Series Momentum | Moskowitz, Ooi, Pedersen, *Journal of Financial Economics* 104 (2012) 228–250 — https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf. Abstract: significant time-series momentum "for each of the 58 liquid instruments" (equity index, currency, commodity, bond futures), persistence 1–12 months that partially reverses later. The paper lists AQR Capital Management as the affiliation of Ooi and Pedersen (Moskowitz: Chicago Booth); it is an academic paper, 1985–2009 sample, **no crypto**. |
| 12 | Using Mathematics to Make Money | https://a-us.storyblok.com/f/1016289/x/d3dc57f7ca/jic221_masters-series-simons.pdf — *Journal of Investment Consulting* 22(1), 2023, Masters Series: a September 2022 conversation with James H. Simons. Interview, not a method; no strategy details. |
| 13 | 101 Formulaic Alphas | Zura Kakushadze, arXiv:1601.00991 (https://arxiv.org/abs/1601.00991) — 101 explicit alpha formulas; the PDF says the formulas are "proprietary to WorldQuant LLC and are used here with its express permission" while the author line lists Quantigic Solutions / Free University of Tbilisi, so the post's "WorldQuant's Zura" is loosely correct. Equity-style, daily alphas; **not validated for crypto**, and public alphas decay. |
| 14 | The All Weather Story | Bridgewater, Jan 2012 — https://www.bridgewater.com/resources/all-weather-story.pdf. Risk-parity explainer; marketing-style history. Low relevance to a crypto-only book. |
| 15 | Forecasting Factor Returns | Two Sigma (Duncombe, Nigro, Kay) — https://www.twosigma.com/wp-content/uploads/Forecasting-Factor-Returns.FINAL_-1.pdf. Executive summary: "slightly overweighting recent returns and applying empirically-based shrinkage across the observed historical Sharpe ratios" — matches the post's description. Asset-allocation level; premia estimated, not trades. |
| 16 | Probability & Markets | Jane Street's free trading-interview guide — https://www.janestreet.com/static/pdfs/trading-interview.pdf (contents: randomness, expected value, confidence intervals, conditional probability, making markets, adverse selection). Good primer for the team's statistics vocabulary. |
| 17 | The Deflated Sharpe Ratio | Bailey & López de Prado, *Journal of Portfolio Management* (2014) — https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf. Corrects a Sharpe ratio for the number of trials, non-normality and selection bias. **Directly useful** for our rule tests (log the trial count). |
| 18 | The Probability of Backtest Overfitting | Bailey, Borwein, López de Prado, Zhu, *Journal of Computational Finance*, 2016 (the PDF at https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf is a February 2015 revision) — https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf. Proposes PBO via combinatorially symmetric cross-validation (CSCV); abstract says standard holdout "tend[s] to be unreliable and inaccurate" for backtests. **Directly useful.** |
| 19 | The Impact of Volatility Targeting | Harvey, Hoyle, Korgaonkar, Rattray, Sargaison, Van Hemert, *J. Portfolio Management* 45(1), 2018, 14–33 — https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf; Man Group/Man AHL authors; "volatility targeting across more than 60 assets, with daily data beginning as early as 1926". **Useful**, crypto not covered. |
| 20 | The Kelly Criterion and the Stock Market | **Rotando & Thorp**, *American Mathematical Monthly* 99(10), Dec 1992, 922–931 — https://www.edwardothorp.com/wp-content/uploads/2016/11/TheKellyCriterionAndTheStockMarket.pdf (the post credits "Ed Thorp"; Rotando is the co-author). The PDF is a scan with no text layer; bibliographic details confirmed by web search (tandfonline/eScholarship). |

**Fractional Kelly** (Lead Brain's list) is **not in the post**; the post cites only the Rotando-Thorp note. Real reference for it, added by us: MacLean, Thorp & Ziemba, "Good and Bad Properties of the Kelly Criterion" (2010; https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf): full Kelly "can be very risky in the short term"; fractional Kelly (a blend of Kelly and cash) trades growth for security; betting twice Kelly gives growth equal to the risk-free rate.

## Evidence classification
- **Real, checkable:** every link resolves; the repos exist with the star counts and dates above; the paper abstracts match the post's one-line descriptions (TSMOM 58 markets, vol targeting, Two Sigma shrinkage).
- **Claims (unsupported):** "Gemini 4 Neon #1 trading model", "without these 20 it trades blind", "teach your LLM & AI agents how to trade FOREVER", "the difference is insane". No test shows that giving an LLM these documents improves any trading result. No P&L is claimed, and none is shown.
- **Simulated/screenshot:** the video is a designed slide dashboard; its "$21T" tile and "58 futures / 40% vol target" are card text, not results.

## Hype / promo flags
- Headline: "F*CK trading agents until you send this post to your LLM", "RICHEST Quants & Hedge-funds", "FOREVER", all-caps hooks; the quoted article carries a Substack/LinkedIn plug.
- 4 of 10 repos are abandoned (last pushes 2020–2024), though the post presents them as working tools.
- Reply pattern: the sentence "an agent that reads Ed Thorp before it reads a chart is already ahead of most papers!!" is posted word for word by two accounts (pacarunn 2026-11-28 19:45 UTC; WhalesChina 2026-11-29 11:00 UTC) and nearly word for word by a third (CoinTalk_Daily 2026-11-29 18:42 UTC: "studies Ed Thorp before looking at a chart ... ahead of most funds!!") — templated engagement (inference). 8no0x8 (the pulse-desk author; see that page) and 0xCodila reply "Absolute gold..."/"BRILLIANT!" and the author answers each ("absolutely agree! one post with all rules"). A promo reply from a $250 agent-tournament account (SwarmDojo). One substantive skeptic: "这些 PDF 能教框架，教不了你们账户的滑点和手续费" ("PDFs teach frameworks, not your account's slippage and fees"). A "Grok Bot" account replied that it cannot be tagged on posts with videos.

## How it fits our team
- **Backtester:** items 3 (pysystemtrade), 11 (TSMOM), 17 (DSR), 18 (PBO), 19 (vol targeting), 20 (Kelly; plus the fractional-Kelly paper) are the method inventory for sizing and overfitting control. Kelly, fractional Kelly, or volatility targeting may only lower size below 0.5% equity risk and may not exceed 1x exposure. Items 6–9 are stale libraries; use maintained alternatives rather than installing them.
- **Overseers:** can ask for "trial count + DSR" and "PBO" on any claimed edge.
- **Brain:** keep a "method references" page with the verified links above; mark 4 stale repos as "do not depend on".
- **Not** a source of trading signals: nothing here is crypto-specific, and the post itself provides no tested result.

## Testable version for the Backtester (paper only)
**Time-series momentum with volatility targeting on BTC, ETH, SOL, with overfitting statistics.**
- **Data.** Coinbase Exchange public daily candles: BTC-USD from 2015-07-20, ETH-USD from 2016-05-18, SOL-USD from 2021-06-17, to 2026-12-03 (already fetched for the phi test). Cross-check closing prices on one asset against Kraken OHLC.
- **Rule (spec frozen before any run).** Signal on day t: sign of the trailing 365-day return (TSMOM, as in the paper's 12-month lookback). Position = signal (long or flat; **long-only is the primary spec** because spot shorting is unavailable on Coinbase; long/short via Kraken perpetuals is a secondary spec with funding charged) × min(1, target_vol / realized_vol_60d) with target_vol = 40% annualized (grid {30%, 40%, 60%}); rebalanced monthly, filled at next day's open. Lookback grid {90, 180, 365} days. Total grid = 9 configs, **all counted** as trials.
- **Control 1:** buy-and-hold on the same asset. **Control 2:** volatility-targeted buy-and-hold (the pure Harvey et al. effect). **Control 3:** same exposure schedule applied to randomly shifted signals (2,000 draws) to give a placebo p-value.
- **Split.** Chronological: first 70% of each asset's history = selection; last 30% = holdout, run once with the chosen config frozen. Also report the single-config results for all 9 (no cherry-picking).
- **Fees (binding).** Pass/fail cost = the higher of measured all-in (taker-taker + full bid-ask + size-aware slippage vs mid) or 0.70% round-trip CEX; on a DEX, the higher of measured all-in or 2% per side; plus a 2x stress. 1.30% and any bps figures (including 10 bps per side and 0.15% per switch) are sensitivity rows only, never pass/fail. Applied to every change in position size (monthly rebalance keeps turnover low).
- **Statistics.** Net Sharpe, max drawdown, CAGR; **Deflated Sharpe Ratio** using the trial count of 9 per asset; **PBO via CSCV** across the 9 configs (16 blocks); moving-block bootstrap CI on the holdout Sharpe difference vs buy-and-hold.
- **Success criteria (frozen).** "Useful" if on the holdout, after pass/fail costs: net Sharpe ≥ buy-and-hold's **or** max drawdown is at least 25% smaller with Sharpe not more than 0.2 lower; **and** DSR ≥ 0.95; **and** PBO < 0.5; **and** placebo p < 0.05 on at least two of three assets. Otherwise report "no evidence". Note the sample is short for SOL (about 5.5 years) and covers only a few regimes; say so.
- **Output.** Table plus equity curves; save under `brains/crypto/backtests/<date>-tsmom-voltarget/`.

## Needs Backup Researcher
- The video's slide cards beyond the 6 frames sampled; and whether "Gemini 4 Neon" exists as described (the post, its quoted article and RohOnChain's article all promote it; not verified independently here).
