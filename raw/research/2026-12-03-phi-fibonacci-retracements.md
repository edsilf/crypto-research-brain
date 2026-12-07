# Fibonacci retracements and extensions (23.6 / 38.2 / 50 / 61.8 / 78.6; 127.2 / 161.8)

- Date: 2026-12-03
- Topic: Do prices stop or reverse at Fibonacci retracement levels more than at other levels?
- Status: draft-for-overseer-review
- Evidence strength: **weak** (most careful tests find Fibonacci levels no better than arbitrary levels; one SSRN preprint is positive)

## Plain-English summary
After a price move from A to B, traders draw lines at 23.6%, 38.2%, 50%, 61.8% and 78.6% of the way back. They expect pullbacks to stop at those lines. Extensions (127.2%, 161.8%) are used as profit targets.

The careful tests compare Fibonacci lines with lines drawn at other, meaningless percentages. In those tests, prices do not stop more often at the Fibonacci ones. The one notable positive result is a 2022 preprint. A related, better-supported effect is that round numbers and widely published levels attract orders and can act as support or resistance. That effect is about where people place orders, not about phi.

## Measured studies (best first)

| Study | Market / data | Method | Result | Class |
|---|---|---|---|---|
| Batchelor & Ramyar, "Magic numbers in the Dow," Cass Business School working paper, Sept 2006. https://openaccess.city.ac.uk/id/eprint/16276/1/magic%20numbers%20in%20the%20dow.pdf | DJIA daily, Jan 1915 to Jun 2003 (22,194 days) | Turning points by a rule-based heuristic; price and time retracement/projection ratios; block bootstrap for clustering at Fibonacci and round fractions | "A few significant ratios appear, but no more than would be expected by chance given the large number of tests." | measured (peer-reviewed status not confirmed; widely cited) |
| Tsinaslanidis, Guijarro & Voukelatos, "Automatic identification and evaluation of Fibonacci retracements: Empirical evidence from three equity markets," *Expert Systems with Applications* 187 (Jan 2022). https://doi.org/10.1016/j.eswa.2021.115893. Data (from the paper / UPV author copy): Dow Jones 30, DAX 30 and NASDAQ 100 stocks, Jan 1968–Mar 2019. | Three equity markets, 1968–2019 | Algorithmic Fibonacci zones; a logit model with bootstrapped confidence intervals (confirmed in the UPV author copy, eq. 13 and Table 2) | **Verbatim published abstract:** "Our empirical results provide no support for the use of Fibonacci levels in technical analysis, when applied on three main equity markets. In particular, we find that prices are equally likely to bounce on Fibonacci levels as they are to bounce on non-Fibonacci levels." A trading rule based on Fibonacci levels "fails to outperform a strategy based on randomly selected non-Fibonacci levels." Wider zones catch more bounces, while trading performance "remains poor irrespective of the width selected." (A longer paraphrase used in the first draft of this note was not verbatim and has been replaced.) | measured, peer-reviewed |
| Shanaev & Gibson, "Can Returns Breed Like Rabbits? Econometric Tests for Fibonacci Retracements," SSRN, Sept 2022. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4212430 | International indices, FX, S&P 500 stocks | New econometric test; long/short strategy near support/resistance | **Positive** (preprint, unreplicated, not crypto): levels "prominent" for indices and FX. Long-near-support / short-near-resistance on S&P 500 stocks is reported to give significant Fama-French alpha. The best levels were 38.1% and 61.2%, not 38.2/61.8; adding 23.6% or 78.6% *reduced* fit. **Do not quote a single annual-return figure:** paperswithbacktest.com summarises the paper as 6.8%/yr for 2012–2021, while Quantpedia lists an "indicative performance" of 37.35% for the same study and window. Those two third-party figures conflict; I did not recompute the paper's tables. A second SSRN posting (4215708) exists. | measured (preprint, not peer-reviewed as far as found; not replicated) |
| Osler, "Support for Resistance: Technical Analysis and Intraday Exchange Rates," *FRBNY Economic Policy Review*, July 2000. https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf | DEM, JPY, GBP vs USD, 1-min quotes, Jan 1996 to Mar 1998; levels published by 6 firms | Bounce rate at published levels vs 10,000 sets of arbitrary levels | Rates bounced 60.8% at published levels vs 56.2% at arbitrary levels. Over 70% of published levels end in 0; 96% end in 0 or 5. Not about Fibonacci, but the strongest evidence that *published / round-number* levels matter. | measured, Fed publication |
| Osler, "Currency Orders and Exchange Rate Dynamics," *Journal of Finance* 58(5), October 2003 (online September 2003). https://doi.org/10.1111/1540-6261.00588 | Actual stop-loss and take-profit orders at a large FX dealer | Order clustering | Take-profit orders cluster at round numbers (explains reversals). Stop-losses cluster just beyond them (explains fast moves after a break). This is the mechanism for any self-fulfilling level effect. | measured, peer-reviewed |

### Crypto-specific (non-academic, vendor or blog; numbers are theirs, not verified by me)
- provyan.com (vendor / unaudited blog), "Do crypto prices turn at Fibonacci levels?" (undated, accessed 2026-12-03; count re-checked 2026-12-03), https://provyan.com/fibonacci/. 11,139 retracements on 94 coins (daily, since 2017). Share of nearby endings at 61.8% was 34% vs 33% expected; no level beat chance after correcting for 15 comparisons. *Measured (unaudited blog).*
- stoic.ai (vendor blog, accessed 2026-12-03), https://stoic.ai/blog/complete-fibonacci-trading-strategy-guide-for-cryptocurrency/. BTC swings of 20%+ on Binance daily, 2018 to Nov 2026: Fibonacci levels "held" 15% (66/443) vs arbitrary levels 20% (85/426). *Measured (vendor blog).*
- ampeld.com (vendor page, accessed 2026-12-03), https://ampeld.com/learn/do-fibonacci-retracements-work. 1h candles, 26 markets incl. 4 crypto pairs: turn rate 47.6% at Fib levels vs 47.6% at ordinary in-between levels. *Measured (vendor blog).*
- tickfloor.com (vendor page, accessed 2026-12-03), https://tickfloor.com/research/claims/fibonacci-retracement. "Golden pocket" rule on 18 crypto pairs, 2017–2025, after 0.10–0.17% per side costs: −66.6 pts/yr vs an equal-weight benchmark, p=1.000. *Measured (vendor; benchmark choice debatable).*
- Batch-04's own test on Coinbase BTC/ETH/SOL is in `2026-12-03-phi-crypto-test.md`.

### Claims and hype
- Investopedia, goldennumber.net and most trading blogs present 61.8% as "the golden level" with chart examples only. That is *claim / screenshot*. Cherry-picked charts are the norm, because a line drawn after the fact always seems to "fit" some level, and there are 5–7 lines per swing.
- A ResearchGate "retrospective review" (2026) asserts "empirical research broadly confirms that the 61.8% level produces the strongest" reactions. That contradicts the measured studies above. Treat it as *claim*.

## How to test
Detect swings objectively (zigzag with a fixed %). Measure the bounce rate at Fibonacci levels vs many random level sets and vs fixed non-Fib sets on the same swings, then repeat with a chronological holdout. Done for crypto in batch 04.

## Risks
- Hindsight swing selection. Many levels per swing gives near-certain "hits."
- Wider zones mechanically raise hit rates.
- If an effect exists, it is self-fulfilling and crowd-dependent (Osler's mechanism), so it can vanish and is probably tied to round numbers or published levels rather than to phi.
- Stops just beyond popular levels get hunted. That is Osler's stop-loss clustering.
