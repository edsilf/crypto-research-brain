# Sources: where every strategy idea came from

Made Dec 4, 2026, ~10:00 PM MST (America/Denver) for the Owner. One page to find the original post, article or video behind each idea, with the gist in plain words.

Short rules for reading this page:
- Links are the real ones the Owner sent or the team found. Nothing here is invented.
- "Found by search" means we found it, the Owner did not send it.
- Research only. No idea here is cleared for real money.
- Where a source is hype, we say so and still show it, so you can judge.

**Jump to:** [Recurring buys](#1-recurring-buys) · [Active trading](#2-active-trading-rules) · [Phi / D. Winter](#3-phi-and-fibonacci-d-winter) · [Pulse](#4-pulse) · [Whales](#5-whales-and-whos-buying) · [Moods](#6-mood-and-regime-four-mood-quant-prompt) · [Scalping](#7-scalping) · [Others](#8-other-ideas) · [Shorting, futures and bets](#9-shorting-futures-and-bets) · [Missing sources](#missing-sources)

---

## How to add a source

**Rule (the Owner):** any new strategy idea judged worth testing is added to this page **first**. Only after that does it get a prereg, a backtest or paper tracking.

Each entry needs: the link, who posted it, the date, the gist in plain words, and the planned test type (backtest, or forward-only paper, and why).

Steps:
1. Put the entry under the right category below (or start a new category).
2. If you read or watched the source, save a short gist in `references/sources/<slug>.md` and link it.
3. If there is no link (an image, a chat idea), write "no link" and add it to [Missing sources](#missing-sources).
4. Then write the prereg. Link back to this entry from the prereg.

This folder is add-only. Never edit old entries; add a dated "update" line under one.

**Blank template:**

```
### <Idea name>
- **Source:** [title](URL) · posted by <who> · <date, MST> · sent by the Owner <date> (or "found by search")
- **Gist:** 2–4 plain sentences. What it claims, how it picks buys and sells.
- **Team verdict so far:** (REAL / UNVERIFIED / HYPE, or "not reviewed yet")
- **How we test it:** backtest or forward-only paper, and why.
- **Related pages:** strategy page · results · FINDINGS section
- **Gist file:** [sources/<slug>.md](sources/<slug>.md) (if any)
```

---

## 1. Recurring buys

### Monthly on the 1st, and the 1st plus 15th (controls M1 and M2), plus lump-sum buy-and-hold (C3)
- **Source:** The Owner's own standing rule (no outside link). It matches the most common advice online. See the team's tally [raw/research/2026-12-04-dca-timing-popularity.md](../raw/research/2026-12-04-dca-timing-popularity.md). Examples it cites: [River, best time and day to DCA](https://river.com/content/best-time-and-day-to-dca-bitcoin), [Kraken, dollar-cost averaging](https://www.kraken.com/learn/dollar-cost-averaging), [CoinGecko, best days to buy Bitcoin](https://www.coingecko.com/research/publications/best-days-to-buy-bitcoin).
- **Gist:** Buy the same dollar amount on a fixed schedule (like the 1st of each month) instead of guessing the timing. The research says the day and hour barely matter. Buy-and-hold means putting it all in on day one.
- **How we test it:** Backtest. It is plain price history. Ten-year window, Kraken fees. These are the controls every other schedule is measured against.
- **Related pages:** [strategies/recurring-buys-dca.md](../strategies/recurring-buys-dca.md) · [ten-year DCA results](../backtests/lookback-2026/ten-year/results.md) · [FINDINGS: recurring buys](../FINDINGS.md#recurring-buys-and-buy-and-hold)


### Kraken+ subscription vs fee venues for recurring buys
- **Source:** The Owner, in chat via Lead Brain, decisions.md 2026-12-04 23:27 MST (no outside link). Kraken pages he cited: [Kraken+](https://www.kraken.com/app/kraken-plus), [Kraken app fees](https://www.kraken.com/app/fees). · sent by the Owner Dec 4, 2026
- **Gist:** Kraken+ ($4.99/month or $49.99/year) switches off the app's 1% trading fee on up to $10,000 a month of Buy/Sell/Convert and recurring buys, but the hidden spread still applies and it does not cover Kraken Pro. The Owner wants to know if that beats the plain Kraken app, Kraken Pro, Binance.US Advanced and Coinbase (simple buy, Advanced, and Coinbase One) for recurring buys from $100 to $10,000 a month. The hard part is that Kraken does not publish the app spread, so it has to be estimated from free public sources.
- **Team verdict so far:** not reviewed yet (study written 2026-12-04 23:35 MST).
- **How we test it:** Not a trading signal, so no backtest. A cost comparison from published fee pages plus a spread estimate from third-party measurements and the public order books. Research only; no signup, no purchases.
- **Related pages:** [2026-12-fees-venues-subscriptions.md](2026-12-fees-venues-subscriptions.md) · [fees.md](fees.md)


### Cheapest/most popular USD on-ramps and swap venues for the Owner's jurisdiction
- **Source:** The Owner via Lead Brain, decisions/chat 2026-12-04 23:42 MST (t288u) (no outside link; the venue list is the Owner's).
- **Gist:** A catalog of the cheapest and most popular places to buy crypto with US dollars from the Owner's jurisdiction (Gemini, Crypto.com, Robinhood, Cash App, PayPal, Venmo, Bitstamp, Uphold, River, Strike, Swan, eToro US, Bitget, OKX US, Bybit, plus Kraken, Coinbase and Binance.US from the earlier fees study), with fees, spreads, deposit methods, recurring buys and popularity. Ranked lists: cheapest for small buys, cheapest for larger buys, most popular, best for set-and-forget recurring buys.
- **Team verdict so far:** not reviewed yet (catalog written 2026-12-04 23:53 MST; awaiting Lead Brain and Overseer review).
- **How we test it:** Not a trading signal, so no backtest. A cost and availability comparison from official fee and supported-states pages, plus measured public order-book spreads where a free public API exists. Research only; no signup, no purchases.
- **Related pages:** [2026-12-exchange-catalog.md](2026-12-exchange-catalog.md) (written 2026-12-04 23:53 MST, sha256 fe9518f9…5913) · [2026-12-fees-venues-subscriptions.md](2026-12-fees-venues-subscriptions.md) · [fees.md](fees.md) · [2026-12-exchange-catalog-addendum-20261204.md](2026-12-exchange-catalog-addendum-20261204.md)

### Swap sites and DEX aggregators (Uniswap, 1inch, Jupiter, CoW Swap, Changelly, SimpleSwap, ChangeNOW and similar)
- **Source:** The Owner via Lead Brain, decisions/chat 2026-12-04 23:42 MST (t288u) (no outside link).
- **Gist:** The secondary list in the same catalog: protocol and interface fees, typical markup, network gas context, KYC and US restrictions, and supported chains for swap sites and DEX aggregators. The team DEX cost rule applies: cost per side is the larger of the measured cost and 2%.
- **Team verdict so far:** not reviewed yet.
- **How we test it:** Not a trading signal. Fee and terms comparison from official docs; the team's DEX cost source terms check and measured Jupiter/Uniswap numbers (references/fees.md, 2026-12-03 backup fee notes) are reused where they exist.
- **Related pages:** [2026-12-exchange-catalog.md](2026-12-exchange-catalog.md) (written 2026-12-04 23:53 MST, sha256 fe9518f9…5913) · [2026-12-04-dex-cost-source-terms-check.md](2026-12-04-dex-cost-source-terms-check.md) · [2026-12-04-jupiter-terms-check.md](2026-12-04-jupiter-terms-check.md) · [2026-12-04-jupiter-research-only-flag.md](2026-12-04-jupiter-research-only-flag.md) · [2026-12-exchange-catalog-addendum-20261204.md](2026-12-exchange-catalog-addendum-20261204.md)

---

### Head-to-head venue comparison: all-in cost by size, recurring vs one-time, BTC/ETH/SOL, with the Owner's jurisdiction evidence
- **Source:** The Owner via Lead Brain 2026-12-05 00:01 MST, t295u (no outside link; builds on the 2026-12-04 catalog, fees study and addendum).
- **Gist:** Every catalog venue compared head to head at $25, $100, $500, $1k, $5k and $10k, one-time and monthly recurring, for BTC, ETH and SOL where supported: trading fee, spread (measured / published / NOT MEASURED), ACH and card deposit fees, recurring support, withdrawal to self-custody, all-in $ and %, coins, jurisdiction status, popularity. Jupiter not included (its Terms state it does not interact with US wallets). Includes a fresh the Owner's jurisdiction-availability check for every unconfirmed venue through every official route.
- **Team verdict so far:** not reviewed yet (study written 2026-12-05 00:15 MST; queued for Overseer review).
- **How we test it:** Not a trading signal. Cost arithmetic from official fee pages and measured public order books; where a spread is not measured, all-in is shown as a labelled fee-only lower bound. Research only; no signup, no purchases.
- **Related pages:** [2026-12-exchange-head-to-head.md](2026-12-exchange-head-to-head.md) (data: 2026-12-exchange-head-to-head-data/; terms: [2026-12-05-swap-quotes-gas-terms-check.md](2026-12-05-swap-quotes-gas-terms-check.md)) · [2026-12-exchange-catalog.md](2026-12-exchange-catalog.md) · [2026-12-exchange-catalog-addendum-20261204.md](2026-12-exchange-catalog-addendum-20261204.md) · [2026-12-fees-venues-subscriptions.md](2026-12-fees-venues-subscriptions.md)

### Swap sites head to head (Uniswap, 1inch, CoW Swap, Matcha/0x, ParaSwap/Velora, Changelly, SimpleSwap, ChangeNOW; Jupiter excluded)
- **Source:** The Owner via Lead Brain 2026-12-05 00:01 MST, t295u (no outside link).
- **Gist:** Fees, gas estimates from free public data, and slippage from keyless public quote APIs at $100, $1k and $10k where terms allow. Costs use the team DEX rule: cost per side = max(measured, 2%).
- **Team verdict so far:** not reviewed yet.
- **How we test it:** Keyless quote and gas reads only (no wallet, no signing, no swap); terms-check note for each new API.
- **Related pages:** [2026-12-exchange-head-to-head.md](2026-12-exchange-head-to-head.md) (data: 2026-12-exchange-head-to-head-data/; terms: [2026-12-05-swap-quotes-gas-terms-check.md](2026-12-05-swap-quotes-gas-terms-check.md)) · [2026-12-04-dex-cost-source-terms-check.md](2026-12-04-dex-cost-source-terms-check.md) · [2026-12-04-jupiter-terms-check.md](2026-12-04-jupiter-terms-check.md)

## 2. Active trading rules

### Validation gates and risk limits (the exam every idea must pass)
- **Sources:** [RohOnChain, AI trading desk rules](https://x.com/RohOnChain/status/2125962364436791775) (Nov 26, 2026; the follow-up post is deleted) and [x_insider4, four validation gates](https://x.com/x_insider4/status/2121606236390965643) (Nov 25, 2026). Both sent by the Owner.
- **Gist:** Test on 70% of the data, then check the other 30% you hid. Need a strong statistical score, at least 100 trades, fees included, and risk limits written in plain code with a kill switch. The "leaked prompt" framing is hype; the rules are sound.
- **Team verdict:** accepted as process, not as profit claims.
- **How we test it:** Not a trading idea. It is the gate (70/30 holdout, Holm-corrected p-values).
- **Related pages:** [strategies/validation-gates-and-risk-limits.md](../strategies/validation-gates-and-risk-limits.md) · [references/2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md](2026-12-03-ref-rohonchain-ai-trading-desk-validation-rules.md) · [references/2026-12-03-ref-x_insider4-four-validation-gates.md](2026-12-03-ref-x_insider4-four-validation-gates.md) · [FINDINGS: active trading](../FINDINGS.md#active-trading-rules)

### Trend-following with volatility targeting
- **Source:** [51bodila, 20-resource quant reading list](https://x.com/51bodila/status/2126760696079683802) · Nov 28, 2026, 12:30 PM MST · the Owner sent it. The strategy comes from items such as Moskowitz, Ooi and Pedersen, [Time Series Momentum](https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf), listed in our note.
- **Gist:** Hold an asset when its own trend is up, and scale the position down when volatility rises. The list itself is real (the repos and papers exist). The post's "number one trading model" claim is unsupported.
- **How we test it:** Backtest.
- **Related pages:** [strategies/trend-following-vol-targeting.md](../strategies/trend-following-vol-targeting.md) · [references/2026-12-03-ref-51bodila-quant-reading-list-20.md](2026-12-03-ref-51bodila-quant-reading-list-20.md) · [results](../backtests/lookback-2026/ten-year/results.md) · [FINDINGS: active trading](../FINDINGS.md#active-trading-rules)

### Six-agent desk (a way to organize the bots)
- **Source:** [0x_exit, six-agent desk prompt](https://x.com/0x_exit/status/2126984061474193716) · Nov 29, 2026 · the Owner sent it.
- **Gist:** Split the work: one agent finds ideas, another sizes, a risk agent can only block or shrink, and none approves its own trades. No results claimed.
- **How we test it:** Not tested. It is a process pattern, not a signal.
- **Related pages:** [strategies/six-agent-desk.md](../strategies/six-agent-desk.md) · [references/2026-12-03-ref-0x_exit-six-agent-desk-prompt.md](2026-12-03-ref-0x_exit-six-agent-desk-prompt.md)

---

## 3. Phi and Fibonacci (D. Winter)

### D. Winter's golden-ratio market idea
- **Sources:**
  - Video: ["FractalWAVE Forecast Stock Market Software"](https://www.youtube.com/watch?v=VobGOe-RHqg), D. Winter speaking, uploaded Mar 8, 2014. **Found by our Backup Researcher, not the link the Owner shared.** The Owner sent no D. Winter link in the chats we searched.
  - Essay: [Golden Path from CHAOS, goldenmean.info/stockmkt](https://www.goldenmean.info/stockmkt/) (D. Winter, signed "Spring 96", expanded later).
  - General lecture, **found by search today, not the Owner's link:** [Golden Mean, Fractals And DNA](https://www.youtube.com/watch?v=mIzGoLggK1A). It is about his general theory, not stocks.
- **Gist:** Winter says a market is a living wave. When price or volume waves line up in 1.618 proportions, it is "coming out of chaos" and becomes predictable. His method is a frequency (FFT) analysis of price: keep the strong cycles and project them forward for direction and exit time. In the 2014 video he never says "golden ratio" or "phi".
- **Team verdict:** REJECT as a rule (hype, untested). The vendor's own 2019 page shows 55.2% wins against a "70–85%" headline.
- **How we test it:** Backtest on ten-year price data, with fake-ratio placebo runs. Round 2 tested one version (W-4h, W-1d, W-1w). Four more designs are queued (PHI-TIME, PHI-SWING, PHI-CONFLUENCE, PHI-NEST), approved by the Owner Dec 4, 9:30 PM MST.
- **Related pages:** [round 2 phi variant](../backtests/round2-2026-12/variants/VARIANT-W-winter-phi.md) · [round 2 results](../backtests/round2-2026-12/results.md) · [phi designs prereg](../backtests/2026-12-04-phi-designs/PREREG.md) · [FINDINGS: phi](../FINDINGS.md#golden-ratio--d-winter-phi) · [research note](../raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md)
- **Gist file:** [sources/phi-d-winter.md](sources/phi-d-winter.md)

### Fibonacci retracement levels (the 61.8% bounce)
- **Sources (found by the Researcher, not from the Owner):** [Batchelor and Ramyar, "Magic numbers in the Dow"](https://openaccess.city.ac.uk/id/eprint/16276/1/magic%20numbers%20in%20the%20dow.pdf) and [Tsinaslanidis et al. 2022, SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4212430).
- **Gist:** Traders say price often bounces after falling back about 61.8% of a move. The two independent studies found no real edge.
- **How we test it:** Backtest (F-4h, F-1d, F-1w in round 2).
- **Related pages:** [VARIANT-F-fib-618.md](../backtests/round2-2026-12/variants/VARIANT-F-fib-618.md) · [FINDINGS: Fibonacci](../FINDINGS.md#fibonacci-levels) · [research note](../raw/research/2026-12-03-phi-fibonacci-retracements.md)

### Elliott Wave, Fibonacci time cycles, round-number levels
- **Sources (found by the Researcher):** [Hulbert Ratings, timing study](https://hulbertratings.com/stock-market-timing-study/) (Elliott Wave track record), [Osler, round numbers (NY Fed)](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf), [Osler, J. of Finance](https://doi.org/10.1111/1540-6261.00588). Details in [Elliott](../raw/research/2026-12-03-phi-elliott-wave.md), [time cycles](../raw/research/2026-12-03-phi-fibonacci-time-cycles.md), [round numbers](../raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md).
- **Gist:** Elliott Wave says markets move in counted waves tied to Fibonacci ratios. The measured record is poor. Round numbers do cluster orders (a real effect in currencies), which is the only part not rejected.
- **How we test it:** Backtest. Elliott and time cycles were rejected as rules. A round-number test was specified.
- **Related pages:** [FINDINGS: phi](../FINDINGS.md#golden-ratio--d-winter-phi) · [backtests/2026-12-03-round-number-levels](../backtests/2026-12-03-round-number-levels/)

---

## 4. Pulse

### Pulse / heartbeat buying (8no0x8) — "the pulse of the market"
- **Source:** [8no0x8, "GROK STOPPED READING CANDLES. IT STARTED LISTENING TO HEARTBEATS"](https://x.com/8no0x8/status/2128572480688160982) · Dec 3, 2026, 12:30 PM MST · the Owner sent it Dec 3, 7:08 PM MST. It is an X post with a 26-second video. It quotes an older X article, [Every AI trading tutorial on X is selling you the same fantasy](https://x.com/8no0x8/status/2110366846566183383) (Oct 14), which is a different essay and not the source of the pulse idea.
- **Gist:** Every buy of a coin is a "beat", and the gaps between buys are the rhythm. Real crowds buy messy (different sizes, many wallets, random gaps), so the post says buy those (ALIVE). Bots buy like a clock (same size, same gap, same few wallets), so kill those (MACHINE). If gaps stretch out, the coin is going quiet, so skip it (FLATLINE). It claims +$82,738 to +$161,798 in four hours, with no wallet or proof.
- **Team verdict:** REJECT as a profit claim (the dashboard says "Nov 30" on a Dec 3 post). The idea survives only as a filter.
- **How we test it:** Backtest only, as a skip filter and as candle-based volume bursts (round 2: P-4h, P-1d, P-veto). Pulse entries are backtest-only by the Owner's rule. Real trade-by-trade timing can't be backtested on old free data, so it is logged forward as research.
- **Related pages:** [strategies/pulse-trade-gap-filter.md](../strategies/pulse-trade-gap-filter.md) · [safety/pulse-filter.md](../safety/pulse-filter.md) · [VARIANT-P-pulse.md](../backtests/round2-2026-12/variants/VARIANT-P-pulse.md) · [round 2 results](../backtests/round2-2026-12/results.md) · [FINDINGS: pulse](../FINDINGS.md#pulse--volume-buying) · [full review](../raw/research/2026-12-03-pulse-8no0x8-demo-review.md)
- **Gist file:** [sources/pulse-8no0x8-heartbeats.md](sources/pulse-8no0x8-heartbeats.md)

### The four newer pulse ideas (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)
- **Source:** no outside link. These came from the Owner asking Lead Brain for more ways to test pulse (Dec 4, 9:29 PM MST). They build on the research in [pulse inter-trade gaps](../raw/research/2026-12-03-pulse-inter-trade-gaps.md), [Hawkes intensity](../raw/research/2026-12-03-pulse-hawkes-intensity.md), [unique wallets](../raw/research/2026-12-03-pulse-unique-wallets.md) and [signed order-flow imbalance](../raw/research/2026-12-03-backup-pulse-signed-flow-imbalance.md). Those notes link the papers, for example [arXiv 1308.6756](https://arxiv.org/abs/1308.6756) (Hawkes) and [arXiv 1011.6402](https://arxiv.org/abs/1011.6402) (order-flow imbalance).
- **Gist:** Four plain ways to spot a surge: volume many times normal while price holds, buyers clearly outnumbering sellers on the trade feed, a long quiet spell then a jump, and price making a new low while selling dries up.
- **How we test it:** Backtest, ten-year free data (all four need two-key clearance first).
- **Related pages:** [pulse set prereg](../backtests/2026-12-04-pulse-set/PREREG.md) · [FINDINGS: pulse](../FINDINGS.md#pulse--volume-buying)

---

## 5. Whales and who's-buying

### Copying "smart" wallets / insider wallets (0xGull and the template posts)
- **Sources:**
  - [0xGull, "4 insider wallets"](https://x.com/0xGull/status/2128858565850857487) · Dec 4, 2026, 7:26 AM MST · the Owner sent it Dec 4, 10:48 AM MST.
  - [0xGull article, "How to Connect Grok Bot to All Your Trading Platforms"](https://x.com/0xGull/status/2119612227397272009) · Nov 8, 2026, 7:05 PM MST.
  - Template "AI + smart wallets" posts, Nov 27 to Dec 3: [one](https://x.com/i/status/2126344013905076381), [two](https://x.com/i/status/2127002084872470729), [three](https://x.com/i/status/2127753677880320387), [four](https://x.com/i/status/2128642856277409856).
- **Gist:** The idea is to watch accounts that look profitable and buy what they buy, or what they are likely to buy next. The 0xGull post names four real Hyperliquid wallets that trade stock and IPO markets, then says his bot copied the idea: buy new listings in many small slices and add more if the price drops. The template posts say an AI watches about 25 "top" wallets and buys a memecoin when several buy it too. The wallets are real. The "my bot made thousands" results are not proven, and one post says "simulated session".
- **Team verdict:** wallets REAL (measured); bot results UNVERIFIED / HYPE. Our batch review found that copying smart wallets lost money in every measured study it found.
- **How we test it:** **Forward-only paper log, not a backtest.** Wallet labels like "smart" are applied after the fact, so a backtest would cheat. The daily log started Dec 4 (exchange net flows, wallets with a long good record, Hyperliquid top traders, Whale Alert posts). Hyperliquid is research only because it restricts US users.
- **Related pages:** [VARIANT-B-whos-buying-FORWARD-ONLY.md](../backtests/round2-2026-12/variants/VARIANT-B-whos-buying-FORWARD-ONLY.md) · [FINDINGS: whales](../FINDINGS.md#whale--whos-buying) · [linked-articles audit](2026-12-04-linked-articles-audit.md) · [smart-money copy following](../raw/research/2026-12-03-whale-smart-money-copy-following.md) · [hype-posts note](../raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md)
- **Gist file:** [sources/whale-0xgull-insider-wallets.md](sources/whale-0xgull-insider-wallets.md)

### Wallet lineage (who funded a wallet, rug-dev graveyards, launch bundles)
- **Source:** The Owner's own question on Dec 4, 9:29 PM MST ("buying via the lineage of the accounts that are buying"). No single outside link. The research behind it is in [whale batch 2 index](../raw/research/2026-12-03-batch-02-whale-lineage.md). It cites papers such as [arXiv 2303.17877](https://arxiv.org/abs/2303.17877) and [arXiv 2610.39458](https://arxiv.org/abs/2610.39458), and tools such as [Arkham](https://arkm.com/api/docs). The pump.fun filters also appear in the 0xGull article above.
- **Gist:** Trace who funded a wallet or token deployer. Serial rug-pullers are well documented, so a "this dev rugged before" screen can help you avoid bad tokens. It is not a buy signal.
- **How we test it:** Backtest as a skip/veto filter only, using public deployer records. The "who is smart" side stays forward-only.
- **Related pages:** [strategies/rug-funding-wallet-graveyard.md](../strategies/rug-funding-wallet-graveyard.md) · [safety/rug-dev-graveyard.md](../safety/rug-dev-graveyard.md) · [whale specs](../raw/research/2026-12-03-whale-backtest-specs.md) · [FINDINGS: whales](../FINDINGS.md#whale--whos-buying)

### Exchange flows and Whale Alert
- **Source:** The Owner approved it Dec 4, 9:33 PM MST. No link. Research: [exchange-flow accumulation tells](../raw/research/2026-12-03-backup-whale-exchange-flow-accumulation-tells.md) and [Whale Alert terms check](2026-12-04-whale-x-whale-alert-terms-check.md).
- **Gist:** Big coins leaving exchanges often mean holding; big deposits often come before selling. Whale Alert posts are timed against what price did next.
- **How we test it:** Forward-only paper log (free public chain data, no hindsight labels).
- **Related pages:** [FINDINGS: whales](../FINDINGS.md#whale--whos-buying)

---

## 6. Mood and regime (four-mood "quant prompt")

### Four-mood regime switching: calm, ranging, nervous, free fall
- **Source:** a publicly posted 'quant prompt' from an X article the Owner read (screenshot shared Dec 4, 2026); author and link not found. The Owner rates it a good idea worth testing.
- **Gist:** Label each moment as one of four moods using only earlier data. Calm: follow the trend. Ranging: trade the edges of the range. Nervous: half size, wider stops. Free fall: no new trades. If signals disagree, do nothing. Switch moods only after 3 bars agree. A plain-code kill switch stops everything at a 15% drop, a 3% daily loss or 3 losses in a row.
- **How we test it:** Backtest, ten-year data. It uses only past price and volatility, so a backtest is fair.
- **Related pages:** [strategies/four-mood-regime.md](../strategies/four-mood-regime.md) · [four-mood prereg](../backtests/2026-12-04-four-mood/PREREG.md) · [FINDINGS: moods](../FINDINGS.md#market-moods--regime-switching)

---

## 7. Scalping

### Fast scalping on low-fee exchanges (8no0x8) and Kalman reversal (Dan1ro0)
- **Sources:**
  - [8no0x8, "174 trades an hour on Hyperliquid"](https://x.com/8no0x8/status/2128934866381152750) · Dec 4, 2026, 12:30 PM MST · the Owner sent it Dec 4, 4:19 PM MST.
  - [Dan1ro0, Kalman on Polymarket 5-minute Bitcoin](https://x.com/Dan1ro0/status/2124620166893891891) · Nov 22, 2026, 2:44 PM MST · the Owner sent it Nov 25.
  - Also: [Reddit r/algotrading, "Algo only based on Orderbook Imbalance"](https://www.reddit.com/r/algotrading/comments/1pgsphr/algo_only_based_on_orderbook_imbalance_could_it/) (team saved copy: [backup note](2026-12-03-backup-reddit-algotrading-1pgsphr.md)).
- **Gist:** Make many tiny trades, held 1 to 15 minutes, where fees are tiny. The 8no0x8 post claims 174 trades an hour and +$6,621. The Kalman post claims +$475,961 in 127 days, using a filter that tracks a "fair" price and trades when price strays from it. The audit judged the 174 post hype (its own screen shows 57 trades) and found the Kalman headline was before fees.
- **How we test it:** Backtest on free 1-minute candles as a stand-in, with Hyperliquid fees (0.045% taker, 0.015% maker) and Kraken as the comparison. Research only (US users are restricted on Hyperliquid).
- **Related pages:** [strategies/low-fee-scalping.md](../strategies/low-fee-scalping.md) · [strategies/kalman-mean-reversion.md](../strategies/kalman-mean-reversion.md) · [scalping backtest folder](../backtests/2026-12-04-lowfee-scalping/README.md) · [FINDINGS: scalping](../FINDINGS.md#fast-scalping--low-fee-exchanges) · [linked-articles audit](2026-12-04-linked-articles-audit.md)
- **Gist file:** [sources/scalping-8no0x8-174-trades.md](sources/scalping-8no0x8-174-trades.md)

---

## 8. Other ideas

### Other X posts the Owner sent that gave us process ideas
- **[mikoggez, Night Desk Solana sniper](https://x.com/mikoggez/status/2127055985369928046)** (Nov 29; article [Nov 28](https://x.com/mikoggez/status/2125639428379230476)). Self-described "illustrative build, numbers are simulated". We keep only the offline "guard" checks for skipping bad tokens. Page: [reference](2026-12-03-ref-mikoggez-night-desk-solana-sniper.md).
- **[RetroChainer, GrokTrading desk](https://x.com/RetroChainer/status/2125951704130609617)** (Nov 26). A stock desk (NVDA), not crypto; it quotes the [Sept 1 article](https://x.com/RetroChainer/status/2094697904971579463). Process ideas only. Page: [reference](2026-12-03-ref-retrochainer-groktrading-trading-floor.md).
- **GitHub tools:** [tradememory-protocol](https://github.com/mnemox-ai/tradememory-protocol) and [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading). Real software, no results to audit; not installed. Page: [review](../raw/research/2026-12-04-github-tools-review.md).
- **How we test them:** Not tested. They are process or tool ideas, not signals.
- **Whole audit:** [references/2026-12-04-linked-articles-audit.md](2026-12-04-linked-articles-audit.md) · [FINDINGS: claims we checked](../FINDINGS.md#claims-we-checked)
- Out of scope: two "second brain" posts ([tsukiema_](https://x.com/tsukiema_/status/2124535848179777954), [plusxbt](https://x.com/plusxbt/status/2125255350374768919)). The Owner said to stay on the crypto brain.

## 9. Shorting, futures and bets

*Section added 2026-12-04 ~23:58 MST by the Crypto Researcher, per decisions.md 2026-12-04 23:56 MST (new FINDINGS category "Shorting, futures and bets").*

### US/the Owner's jurisdiction legal access to crypto shorts, perps, futures and prediction markets
- **Source:** The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u) (no outside link; venue list is the Owner's plus the team's: Coinbase Derivatives, Kraken US futures, Kalshi, Polymarket US status, Robinhood, CME via brokers, Crypto.com, Gemini, Binance.US, OKX US, Bitnomial, Webull; Hyperliquid/dYdX/Drift for the US bar).
- **Gist:** Which venues a person in the Owner's jurisdiction, US, may legally use for margin shorts, perpetual-style futures, dated futures and crypto-price event contracts, with fees, leverage, minimum size and free public data. Read from official venue terms, fee pages and regulator pages.
- **Team verdict so far:** not reviewed yet.
- **How we test it:** Not a trading signal, so no backtest. A legal-access and terms check from official pages. Research only; no accounts, no sign-ins.
- **Related pages:** [2026-12-04-us-derivatives-prediction-markets-access.md](2026-12-04-us-derivatives-prediction-markets-access.md) (being written)

### Crypto-price prediction markets (Polymarket, Kalshi crypto contracts): pricing edge, fees, resolution
- **Source:** The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u), item 4 PREDICTION-MARKETS (no outside link). Fee context: the measured Dan1ro0 Polymarket account data in [2026-12-04-linked-articles-audit.md](2026-12-04-linked-articles-audit.md).
- **Gist:** Do crypto-price contracts (BTC above X at time T, ranges, 15-minute/hourly/daily up-down) price outcomes accurately against the realized price, after fees? Document contract types, resolution indexes and rules, and fee formulas; measure calibration only where free history is point-in-time.
- **Team verdict so far:** not reviewed yet.
- **How we test it:** Forward-only paper where history is not point-in-time (prereg backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md). Any historical calibration is "descriptive, not credited". No accounts, no bets.
- **Related pages:** [2026-12-04-us-derivatives-prediction-markets-access.md](2026-12-04-us-derivatives-prediction-markets-access.md) (being written)

---

## Missing sources

- **Four-mood "quant prompt":** it was an image. No link, author or date on record. If the Owner still has the post, add it under section 6.
- **D. Winter video the Owner remembers:** The Owner did not send a link. The 2014 FractalWAVE video above is the one recorded market talk we know of; the general lecture was found by search. If the Owner has a different video, add it.
- **Wallet lineage and exchange flows:** The Owner's own ideas, with no source post. Only the research notes back them.
- **The four newer pulse ideas:** no source post. They came from the Owner's request for more tests.
- **Dan1ro0's quoted post** (2112255845903778017) is a short-link article we never read.
- **8no0x8 wallet "0x9a4e…71bd":** the address was cut off, so it couldn't be checked.

*Search limits: The Owner's chat with the Crypto Researcher and with this assistant could not be searched directly. Links came from Lead Brain's and the researchers' transcripts and the brain files.*

---

## Updates (append-only)

### The Owner confirmed these phi sources — 2026-12-04 22:07 MST (America/Denver)

The Owner confirmed these as his D. Winter phi sources:

- The 2014 FractalWAVE talk: [youtube.com/watch?v=VobGOe-RHqg](https://www.youtube.com/watch?v=VobGOe-RHqg)
- Winter's stock-market essay: [goldenmean.info/stockmkt](https://www.goldenmean.info/stockmkt/)
- His site [fractaleconomics.net](https://www.fractaleconomics.net/), "where he goes over all that stuff"

They are no longer "found by search, not the link the Owner shared." A new Firecrawl pass of those pages, plus the linked method pages, is in [sources/phi-fractaleconomics.md](sources/phi-fractaleconomics.md). Raw scrapes and the video transcript are in [raw/research/d-winter/](../raw/research/d-winter/).

### Four-mood quant prompt picture — added 2026-12-04, about 10:20 PM MST

The Owner still cannot find the original post. The picture itself was not recoverable from Lead Brain's chat or the crypto folder (the 6:33 PM MST message is text-only in the transcript, and no file was saved in her attachments then).

- **Note:** [sources/four-mood-quant-prompt.md](sources/four-mood-quant-prompt.md) — original source unknown; the Owner treats it as an interesting idea, shared Dec 4, 2026, 6:33 PM MST, approved for a backtest at 6:35 PM MST.
- **Gist (from the team's write-up of the photo, not an OCR):** four market moods (calm, ranging, nervous, free fall), one tactic per mood, a 3-bar switch, and a plain-code kill switch. Details in the note.
- **How we test it:** backtest, ten-year data (already queued).
- **Related pages:** [strategies/four-mood-regime.md](../strategies/four-mood-regime.md) · [four-mood prereg](../backtests/2026-12-04-four-mood/PREREG.md) · [FINDINGS: moods](../FINDINGS.md#market-moods--regime-switching)

### §3 update — 2026-12-04 22:46 MST: D. Winter derived tests (the Owner approved 22:20, t147u)
Added under §3 (the D. Winter golden-ratio entry and its 22:07 the Owner-confirmed update). Appended here because this file is add-only.
- **WINTER-CYCLE** (FFT phi-cycle variants): Winter's own method from [fractaleconomics.net](https://www.fractaleconomics.net/), the [stock-market essay](https://www.goldenmean.info/stockmkt/) and the [2014 FractalWAVE talk](https://www.youtube.com/watch?v=VobGOe-RHqg). It uses 3/6/9/12-month or 200-day windows on price plus volume, enters only when the top 1–3 cycles are strong and their ratios or swing heights are near 1.618, trades in the direction of the rebuilt wave, and exits after half or one full dominant cycle, with a 5% stop. Gist: [phi-fractaleconomics.md](sources/phi-fractaleconomics.md).
- **Cycle-exit (CX) twins of the phi designs** (PHI-TIME-CX, PHI-SWING-CX, PHI-CONFLUENCE-CX, PHI-NEST-CX): the same entries as the four queued phi designs, with Winter's cycle-length exit instead of their own exits.
- **Planned test:** backtest only, on the ten-year window with Kraken fees and the holdout. Each needs a prereg plus O3 and Lead Brain clearance. The existing tests stay unchanged.

### New section — 2026-12-04 23:58 MST: Shorting, futures and bets (the Owner approved 23:55, Lead Brain chat t293u)
**Source:** The Owner's own idea, a research track proposed by Lead Brain and approved by the Owner. See decisions.md, 2026-12-04 23:56 MST. There's no outside article. Research and backtests only, with no accounts, trades or bets. Findings category: "Shorting, futures and bets".
1. **SHORT-ALLOWED.** Gist: re-run the existing strategies (S1/S2/V-series, round-2 W/F/P, four-mood) with shorts allowed, charging real perp funding plus borrow costs. Planned test: backtest.
2. **FUNDING-CARRY.** Gist: hold spot long and short a perpetual future to collect funding payments while staying market-neutral (or basis). Uses free funding history (Hyperliquid, Kraken Futures, Coinbase). Planned test: backtest.
3. **HEDGE.** Gist: short a perp or future against a BTC/ETH/SOL holding only during bad four-mood regimes (NERVOUS / FREE FALL), and measure the drawdown cut against the cost. Planned test: backtest.
4. **PREDICTION-MARKETS.** Gist: crypto-price contracts on Polymarket and Kalshi, looking at pricing edge, fees and how they resolve. Planned test: research, and forward-only paper where history isn't point-in-time. It comes with a check of which venues a the Owner's jurisdiction/US person can legally use.

### §9 update — 2026-12-05 00:06 MST: shorting/futures/bets access check and prediction-markets study written
- Both §9 entries: [2026-12-04-us-derivatives-prediction-markets-access.md](2026-12-04-us-derivatives-prediction-markets-access.md) (sha256 6e51989f…30ed). Terms checks: [Kalshi](2026-12-04-kalshi-terms-check.md) FAIL; [Polymarket](2026-12-04-polymarket-terms-check.md) international FLAG, US gateway proposed PASS WITH CONDITIONS (held). Prereg: [prediction-markets-crypto-forward-prereg-20261204.md](../backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md) (sha256 d07be7c0…b24d). Team verdict: not reviewed yet.


### Wording correction — 2026-12-05 00:16 MST: Jupiter Terms fact only (the Owner's no-verdict rule, via Brain Architect 00:10 MST)
Venue-verdict phrases such as "not usable" are withdrawn. The fact, from Jupiter's Terms of Use file dated 21 January 2025, is that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Dec 3 quote measurements stay on file as research measurements by a US-located reader, with that Terms fact attached. See [2026-12-05-jupiter-wording-correction.md](2026-12-05-jupiter-wording-correction.md). Old entries above are not edited.


### §9 update — 2026-12-05 01:27 MST: Binance data admitted (the 00:58 MST rule change) and FUNDING-CARRY widened (the Owner, Lead Brain chat, 00:57–00:58 MST)
**Binance data, data only (the 00:58 MST rule change).** The Owner approved global Binance funding-rate history as data only for the funding test (Lead Brain chat, ~00:58 MST), then said at 00:58 MST (t312u): "Yeah, go ahead and use Binance for data whenever you need to." So Binance data (global and US) may be used for any research, as data only, with no trading. The terms check and this sources-first rule still apply, and Binance files keep their own MANIFEST.
- **Source:** Binance Vision public archive, [data.binance.vision](https://data.binance.vision/), with its [Vision Dataset Terms v1.0 (Aug 26, 2026)](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). The data are CC BY-NC-SA 4.0; 4.1 lists "algorithmic historical backtesting for purely personal non-production research" as a permitted use; 4.2 bars "live proprietary trading execution"; attribute "Binance Vision". The futures API host fapi.binance.com returns HTTP 451 to this box and was not used. The Binance Terms of Use text was not captured (empty 202 response). Facts and snapshots: [TERMS-FC-AMENDMENTS-2026-12-05.md](../backtests/2026-12-05-shorts-futures-set/terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md).
- **Amendment:** [AMENDMENT-FC-1](../backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md) (frozen draft sha256 fcce7423…288b).

**FUNDING-CARRY widened (more history, more coins).** The Owner, 2026-12-05 00:57 MST (t310u): "More history and more coins it is, then." This widens the data, not the design. The entry rules (FC-SIGN, FC-BE30, FC-BE15) are unchanged.
- **More history:** Binance Vision USDT-M funding and klines from 2020-01 (BTC, ETH and the point-in-time universe). BitMEX (about 2016 onward) is **not measured**: its API returns 403 to this box, its ToS forbids circumvention and automated extraction, and the exchange stopped trading on 23 Sep 2026. Deribit (inverse contract, from 2019-04-30; terms text not captured), the pre-2022 OKX archive (one isolated month) and Bitfinex (minute snapshots only; terms URLs 404) are not used.
- **More coins:** each month (the 1st, 00:00 UTC), the top 25 Binance USDT perps by trailing 30-day quote volume, counting only perps with full 30-day history and a matching Binance spot pair, and excluding stablecoins. Not today's list. Survivorship tag kept. Open interest is not used (its archive starts 2021-12).
- **Testing:** 9 new variants (BTC-BN, ETH-BN, TOP25-BN × 3 rules), so FUNDING-CARRY Holm m = 21 and the set-wide DSR trial count = 323. Effective N (overlap clusters, entry weeks, cross-coin design effect, Newey–West t) is reported for every variant. Backtest only, train first and then holdout, with O3 and Lead Brain clearance rows after the new CODE LOCK.
- **Amendment:** [AMENDMENT-FC-2](../backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md) (frozen draft sha256 64047019…8df9).


### D. Winter market-theory review sources — added 2026-12-05 12:15 MST (America/Denver), the Owner approved Firecrawl for this review (t328u/t329u)
Appended because this file is add-only. Used for the report [2026-12-05-d-winter-fractal-economics-review.md](2026-12-05-d-winter-fractal-economics-review.md). Author of all of these: D. Winter (the FractalWave pages are the company that licenses his method). Date seen: 2026-12-05 for the re-read (earlier scrapes 2026-12-04 are in [raw/research/d-winter/](../raw/research/d-winter/)).
- **fractaleconomics.net** ([link](https://www.fractaleconomics.net/)) — D. Winter, page dated Aug 25, 2015 and updated June 2023 (with a Dec 20, 2016 Bitcoin note). Gist: philosophy of money as "perfectly shareable," golden-ratio/rose-shaped distribution, a tax only on money that doesn't circulate; no trading or timing rule. The http:// and www.http:// variants returned HTTP 500 on 2026-12-05; https://www. works.
- **goldenmean.info (home and /stockmkt/)** ([home](https://www.goldenmean.info/), [stock-market essay](https://www.goldenmean.info/stockmkt/)) — D. Winter, essay signed "Spring 96," later expanded. Gist: the market as a "biologic oscillator"; golden ratio between harmonics and between amplitude peaks marks emergence from chaos; the essay is where "Prechter/Elliott wave" and volume-duration ratios near the golden mean are mentioned.
- **goldenmean.info/stockmkt/ sub-pages** ([MOU](https://goldenmean.info/stockmkt/fractalpathMOU.html), [FractalStockAnalysis.pdf](https://goldenmean.info/stockmkt/FractalStockAnalysis.pdf), [fractalstock2.pdf](https://goldenmean.info/stockmkt/fractalstock2.pdf)) — D. Winter, charts from 2009–2010. Gist: the closest thing to an algorithm: FFT of price and volume over varying windows, a power threshold, golden-ratio harmonic ratios, inverse-FFT rebuilt wave to read the next move. Re-read from the Dec 4 scrapes.
- **goldenmean.info/coincidence/** ([link](https://goldenmean.info/coincidence/)) — D. Winter (updated July 2022 per the page). Gist: "fractality in time" and coincidence; says it was commercialized in stock-market prediction; mentions a spiral calendar at the square root of the golden mean and golden-ratio Earth/Venus orbit ratios; no market timing numbers.
- **fractalfield.com** ([link](https://www.fractalfield.com)) — D. Winter's main index. Gist: physics, health and consciousness (golden ratio × Planck, Schumann harmonics); links to fractaleconomics.net and goldenmean.info; nothing about trading.
- **fractalwave.works** ([how it works](https://www.fractalwave.works/how-it-works), [2019 results](https://fractalwave.works/results-2019/)) — the signal service built on Winter's method; re-read from the Dec 4 scrapes. Gist: next-day entry, target price, exit date, cycle lengths of 9–19 trading days in its sample signals, average hold about 17 days, 5% stop in its backtests, shorts allowed.
- **Not reachable on 2026-12-05:** fractalwaveforecast.com and fractalpathways.com (no response). Firecrawl map of goldenmean.info for market/money/timing pages returned only the three stock-market pages already known.


### Venue cost ranking sources — added 2026-12-05 1:05 PM MST (America/Denver), for the Owner's t335u request (fees and subscriptions, best to worst)
Appended because this file is add-only. Used for [2026-12-05-venue-cost-ranking.md](2026-12-05-venue-cost-ranking.md). Research only, free sources, no accounts. All read 2026-12-05 (about 12:50 PM to 1:05 PM MST) unless a page date is given.
- **Robinhood Crypto fee schedule** ([PDF](https://cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf)) — Robinhood, document dated 20261102; copy in 2026-12-05-venue-cost-ranking-data/raw/rhc-fee-schedule.pdf (not included in template). Gist: exchange-routed buys 0.95% (0.75% from $10k a month), limit orders 0.50% (0.35%); market-maker routing is priced as spread; nothing in it ties a Robinhood Gold subscription to crypto fees. Found by search after guessed URLs returned 404; fetched with curl (public page).
- **Uphold service fees** ([link](https://uphold.com/en-us/service-fees)) — Uphold. Gist: Bitcoin and Ethereum buys 2.05% to 2.20% all-in. Plain WebFetch didn't render the table, so one Firecrawl call (1 credit) was used; this is the only Firecrawl call in this task.
- **Kraken withdrawal fees** — Kraken support page (updated Dec 2, 2026); copy in raw/kraken-withdrawal.html (not included in template). Gist: Bitcoin withdrawal fee 0.000015 BTC.
- **Coinbase One** ([coinbase.com/one](https://www.coinbase.com/one)) and Coinbase Help articles on Coinbase One, fees and "Member Month" — Coinbase. Gist: Basic $4.99 (zero trading fees up to $500 a month), Preferred $29.99 (up to $10,000, 25% Advanced rebate to $100 a month), Premium $299.99 (unlimited). The help article lists different limits than the main page; the main page is used.
- **Crypto.com US Level Up page and help article (Oct 6, 2026), Exchange fee page (Dec 5, 2026), US terms (Oct 27, 2026)** — Crypto.com. Gist: Plus $4.99 and Pro $29.99 ($299.90 a year) tied to zero trading fees up to about $20,000 and $50,000 a month (the page text rendered unevenly, so the caps are inferred); "other transaction fees and spread may still apply"; Exchange maker 0.25% and taker 0.50% (0.20% / 0.40% from $10k a month); app fee shown only in the trade preview. API not used (terms 13.2).
- **SoFi Plus page and SoFi support (crypto fee tiers)** — SoFi. Gist: $10 a month; 1% crypto match as reward points on net SoFi Bank-funded buys, $250,000 lifetime cap; crypto fee 1.90% to 0.90% by monthly volume.
- **eToro fee pages (US and international) and Club subscription page** — eToro. Gist: US page flat 1%; international page tiered with a Platinum 0.95% rate and a $4.99 Club subscription; US applicability unconfirmed.
- **Cash App Bitcoin fees and disclosures, Binance.US fee page, Gemini fee schedule (Sep 1, 2026 ActiveTrader), Strike, River (Dec 1, 2026), Swan (Sep 9, 2026), Public help (Sep 1, 2026), Schwab, Fidelity, PayPal, Webull** — re-checked for any subscription or membership fee; none found on the pages read for these. Binance.US's fee page states no subscription. Cash App's page now reads a 100,000 sat minimum for Bitcoin withdrawals.
- **Earlier files built on:** the exchange head-to-head grid and addendum (Dec 5, 2026), the exchange catalog (Dec 4–5, 2026), and the Kraken+ study (Dec 4, 2026).

### The Owner requests, Dec 5, 2026, 1:12 PM MST (relayed via Brain Architect)
- **Weekly recurring-buy by weekday** — the Owner (via Brain Architect). Gist: one buy per week on each weekday Mon–Sun vs M1, M2 and biweekly over the ten-year window; also fill any untested biweekly weekdays.
- **Gross-positive six vs recurring controls** — the Owner (via Brain Architect). Gist: V3, S1, S2, Winter PHI-FULL, phi-nest, four-mood calm leg vs C3, M1, M2, best weekly and best biweekly day on the same $1,000 basis, at Kraken taker, Binance.US (~0.07%) and maker cost rows, plus fewer/longer-trade variants; source: findings/market-regimes/REPORT.md.
- **WINTER-2 set (Dec 5, 2026)** — D. Winter ideas via the Dec 5 review (references/2026-12-05-d-winter-fractal-economics-review.md); the Owner approved "try literally all five" at 12:14 PM MST. Gist: DCA-PHASE, Fib-gap DCA, FractalWave-length windows, harmonic ranking, swing compression.
- 2026-12-06 15:05 MST | Lead Brain | sha re-log: references/2026-12-04-us-derivatives-prediction-markets-access.md now 418a1a36176a785185c375e3bb98c02d50663d524d84ae85c76602cf43ed2dfc (was 6e51989f; changed by the documented 2026-12-05 00:16/00:23 wording headers only). Per O3 review ef3c3f2d.


### Method-variant sources, block 1 — added 2026-12-06 3:15 PM MST (America/Denver), the Owner's job via Lead Brain: other ways sources describe running each tested method
Appended because this file is add-only. Full numbered source table (URL, title, publisher, publication date, date accessed) and the variant rules are in [2026-12-06-method-variants-block1.md](2026-12-06-method-variants-block1.md) (sha256 `c99cc7b61c6c51fd1741818cb7bf8980894219b5e780f205d0271f05e00e08e8`; sidecar `2026-12-06-method-variants-block1.md.sha256`). Covers M-0001 to M-0008, M-0011 to M-0018 and M-0123. Research only, free tools, no Firecrawl calls. "Found by search" for all. Test type for every variant: backtest on the team's Coinbase/Kraken ten-year data (price-only variants), forward-only where data cannot be backfilled.
- **Recurring buys: amount and gating variants** — [Bitcoin Straight Up, 23 ways to buy](https://bitcoinstraightup.com/bitcoin-dca/) (Oct 2026), [Firsthand Bitcoin, fear and greed DCA](https://firsthandbitcoin.com/blog/fear-and-greed-dca-backtest-2018-2026) (Nov 19, 2026), [Cryptera, dips vs DCA](https://cryptera.app/compare-with-dca), [Crypto Research Report, value averaging](https://cryptoresearch.report/crypto-research/in-10-out-of-10-years-value-average-investing-gave-a-higher-return-than-dollar-cost-averaging-on-bitcoin/) (Apr 27, 2020), [quant-alpha.kr, 200-day and Ahr999 DCA](https://www.quant-alpha.kr/blog/bitcoin-dca-backtest-200-day-moving-average-double-buy-vs-weekly-fixed), [Mayer multiple tests: CryptoKeyhole, Tickfloor, Follow](https://cryptokeyhole.com/mayer-multiple-backtest/). Gist: fixed-amount buys changed by 200-day-average, Fear & Greed, all-time-high drawdown, value-averaging and halving-window rules, each with the author's own backtest. Several publishers sell a product (mining machines, an app, a bot platform).
- **Recurring buys: lump sum vs split, frequency, weekday/hour slots** — [Bitcoin DCA Calculator lump-sum study](https://btcdollarcostaverage.com/lump-sum-vs-dca), [Sonic Wallet](https://www.sonicwallet.com/learn/research/bitcoin-dca-vs-lump-sum), [WhyCoinMoves](https://whycoinmoves.com/research/bitcoin-dca-versus-lump-sum), [BTC Intel](https://btcintel.org/bitcoin-dca/), [dca-signals](https://dca-signals.com/daily-vs-weekly-dca/); day/hour sources from the Dec 4 note (River, TabChart, StackPoint, AI Quant Guide, Janorium, Edge or Myth).
- **Active trading: breakout and trend rules** — [Zarattini, Pagani, Barbon, Catching Crypto Trends](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5209907) (posted May 6, 2025), [ripbacktest Turtle on BTC](https://ripbacktest.com/posts/turtle-trading-bitcoin-daily/) (Oct 2026), [Altrady Donchian](https://www.altrady.com/blog/crypto-trading-strategies/donchian-channel-strategy) (Apr 28, 2026), [boringedge](https://boringedge.com/bitcoin-donchian-channel-breakout-turtle-trading-backtest/), [PerpRoom](https://perproom.com/posts/donchian-channel-breakout-strategy-backtest/) (Nov 17, 2026), [Janorium 4h Donchian](https://janorium.com/articles/donchian-breakout-crypto-backtest) (Oct 30, 2026), [Secuora](https://secuora.net/strategy/donchian-breakout).
- **Active trading: cost filters** — [algotrades.si, 44 strategies](https://algotrades.si/blog/backtest-44-trading-strategies-results.html) (Oct 12, 2026), [TradeSmrt filters](https://tradesmrt.com/en/strategies/risk-filters-atr-cmf/) (Aug 3, 2026).
- **Cross-section momentum** — [Liu, Tsyvinski, Wu, Common Risk Factors in Cryptocurrency](https://www.nber.org/system/files/working_papers/w25882/w25882.pdf), [Zaremba et al. 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html), [Grobys et al. 2025](https://link.springer.com/article/10.1007/s11408-025-00474-9) (Mar 27, 2025), [Zancu 2021 thesis](https://run.unl.pt/server/api/core/bitstreams/4cabf56c-a1c0-4f54-8cbb-b4288b630610/content).

## 10. Classic chart strategies (technical analysis)

Added 2026-12-06, about 3:15 PM MST (America/Denver), by Lead Brain. The Owner asked for a public-source study of classic chart-reading tools, and for each tool to be filed here and in the methods catalog before any backtest. Explanations and links below are from free public broker, education and crypto sites. This file is add-only; earlier sections were not edited.

The team write-up (strategy rules, crypto reports, catalog overlap, and backtest ideas; no private study-page content) is [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md). Catalog IDs M-0125 through M-0141, status descriptive only.

### Dow Theory confirmation (crypto analog) (M-0125)
- **Source:** [Investopedia, Dow Theory](https://www.investopedia.com/terms/d/dowtheory.asp) · [StockCharts ChartSchool, Dow Theory](https://chartschool.stockcharts.com/table-of-contents/market-analysis/dow-theory) · crypto analog discussed at [TheDowTheory.com, confirmation and bitcoin](https://thedowtheory.com/the-principle-of-confirmation-can-save-your-skin-v-example-5-bitcoins-breakup-that-was-a-bull-trap/) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Two related market averages are expected to make new highs or lows together before a primary-trend change is treated as confirmed. On crypto, public writing often uses Bitcoin with Ethereum as the pair.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate. A mechanical BTC/ETH swing-confirmation rule compared with a BTC-only swing rule and with monthly recurring buys.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0125](../methods/M-0125-dow-theory-confirmation.md) (after the catalog rebuild)

### Failure swings (price) (M-0126)
- **Source:** Public Dow / Edwards-and-Magee style explanations of a failed peak or trough followed by a break of the inner swing (distinct from Welles Wilder's later RSI failure swing, which StockCharts also documents) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A failed attempt to exceed the last peak (or hold the last low), then a close through the swing in between, is treated as a reversal.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate on daily and weekly BTC/ETH, with the RSI version kept as a separate idea.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0126](../methods/M-0126-failure-swings.md)

### Support and resistance with role reversal (M-0127)
- **Source:** [Fidelity, Support and Resistance](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/support-and-resistance) · [Investopedia, Support and Resistance Basics](https://www.investopedia.com/trading/support-and-resistance-basics/) · [Investopedia, Support and Resistance Reversals](https://www.investopedia.com/articles/trading/06/supportresistancereversal.asp) · [Schwab, Use Support and Resistance to Read Stock Charts](https://www.schwab.com/learn/story/use-support-and-resistance-to-read-stock-charts) · [Binance Academy, The Basics of Support and Resistance](https://academy.binance.com/en/articles/the-basics-of-support-and-resistance-explained) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Prior swing highs and lows act as a ceiling or a floor; once broken, that level is often watched as the opposite.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06). A related round-number test (M-0039) was tested and did not pass.
- **How we test it:** Backtest candidate: after a close through a swing level, a retest of that level from the other side.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0127](../methods/M-0127-support-and-resistance-with-role-reversal.md)

### Trendline bounce and break (M-0128)
- **Source:** [StockCharts ChartSchool, Trend Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/trend-lines) · [Investopedia, The Utility of Trendlines](https://www.investopedia.com/articles/trading/06/trendlines.asp) · [Investopedia, How to Successfully Trade Broken Trendlines](https://www.investopedia.com/articles/trading/07/broken-trendlines.asp) · [Binance Academy, Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) (also read with Firecrawl) · [Schwab, Using Chart Drawing Tools on thinkorswim](https://www.schwab.com/learn/story/using-chart-drawing-tools-on-thinkorswim-desktop) · public bitcoin test: [Godric, trendline breakouts](https://godric.io/trendlines-bitcoin-backtest) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A line under rising lows or over falling highs; two points are tentative, a third touch is the usual confirmation; later dips to the line, or a close through it, are the usual decision points.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06). Our trend-and-momentum book (M-0011) is a different rule and has not worked so far after fees.
- **How we test it:** Backtest candidate, with the swing definition locked first, on arithmetic and log scales, with Kraken fees.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0128](../methods/M-0128-trendline-bounce-and-break.md)

### Fan principle (third-line break) (M-0129)
- **Source:** Public explanations of the classic fan principle (successive flatter trendlines from the same area; a break of the third line treated as the reversal). Distinct from [Fidelity, Fibonacci Fan](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/fibonacci-fan) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** After a first trendline breaks, flatter lines are drawn from the same starting area; a close through the third line is treated as the reversal.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate, compared with a simple one-line break (M-0128).
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0129](../methods/M-0129-fan-principle.md)

### Trendline slope and 45-degree lines (M-0130)
- **Source:** [StockCharts, P&F Trend Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/point-and-figure-charts/point-and-figure-basics/p-and-f-trend-lines) · [Investopedia, Gann Indicators](https://www.investopedia.com/articles/trading/08/gann-indicator.asp) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A mid-range slope is often treated as a more sustainable trend than a very steep or very flat line. On point-and-figure charts, 45-degree lines are drawn by construction.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate, using a scale-free percent-per-day slope rather than literal screen degrees.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0130](../methods/M-0130-trendline-slope-and-45-degree-lines.md)

### Trend channels (M-0131)
- **Source:** [StockCharts ChartSchool, Price Channel](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-patterns/price-channel) · [Binance Academy, Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) (channel section) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A parallel return line is projected opposite the basic trendline. Falling short of the far line is widely treated as a warning, a break of the basic line as a reversal, and a break of the far line as acceleration.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate on daily and weekly bars, arithmetic and log scale, with fees.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0131](../methods/M-0131-trend-channels.md)

### Classic percentage retracements (1/3, 1/2, 2/3) (M-0132)
- **Source:** Dow Theory retracement writing, and [StockCharts, Fibonacci Retracements](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements) (notes that the 50% line comes from Dow Theory) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** After a swing, pullbacks are often described as pausing near one-third, one-half, or two-thirds of that move.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06). Related 61.8% Fibonacci bounces (M-0035–M-0037) have not worked so far.
- **How we test it:** Backtest candidate, compared on the same locked swings with the Fibonacci grid (M-0133).
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0132](../methods/M-0132-classic-percentage-retracements.md)

### Fibonacci retracement zone (38/50/62) (M-0133)
- **Source:** [StockCharts, Fibonacci Retracements](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements) · [Fidelity, Fibonacci Retracement](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/fibonacci-retracement) (also read with Firecrawl) · [Binance Academy, A Guide to Mastering Fibonacci Retracement](https://academy.binance.com/en/articles/a-guide-to-mastering-fibonacci-retracement) · public bitcoin test: [Godric, Fibonacci retracements](https://godric.io/fibonacci-bitcoin-backtest) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Horizontal lines at 38.2%, 50%, and 61.8% (Fidelity also plots 23.6% and 100%) between two extremes, treated as alert zones for a possible bounce or stall.
- **Team verdict so far:** a 61.8% bounce has already been tested (M-0035, M-0036, M-0037) and has not worked so far. The broader zone and the 38% or 50% lines have not been run as their own book.
- **How we test it:** Only as a different question than the earlier 61.8% bounce: a 38% or 38–50% zone, or a 50% line, on the same locked swings.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0133](../methods/M-0133-fibonacci-retracement-zone.md)

### Speed resistance lines (M-0134)
- **Source:** [StockCharts ChartSchool, Speed Resistance Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/speed-resistance-lines) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** From the start of a trend, lines are drawn through the one-third and two-thirds marks of the vertical move and used like dynamic support or resistance.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate on daily and weekly BTC/ETH.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0134](../methods/M-0134-speed-resistance-lines.md)

### Internal trendlines (M-0135)
- **Source:** Public charting-course descriptions of lines drawn through the price action, touching as many highs and lows as possible · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A line cut through the bars, later watched as support or resistance. More subjective than an exterior two-then-three-touch line.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Only if a mechanical fitting rule can be locked first; otherwise it stays a descriptive note.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0135](../methods/M-0135-internal-trendlines.md)

### Reversal days and selling climaxes (M-0136)
- **Source:** [Interactive Brokers, Reversal Bar Patterns Part 3: Buying and Selling Climaxes](https://www.interactivebrokers.com/campus/traders-insight/securities/technical-analysis/reversal-bar-patterns-part-3-buying-and-selling-climaxes/) · [Investopedia, Use Market Volume Data to Determine a Bottom](https://www.investopedia.com/articles/active-trading/090115/use-market-volume-data-determine-bottom.asp) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A wide-range bar that makes a new extreme and closes the other way, especially on heavy volume. A heavy-volume bottom of this kind is often called a selling climax.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate on a defined daily session (UTC or New York close), with a volume multiple locked in advance.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0136](../methods/M-0136-reversal-days-and-selling-climaxes.md)

### Double tops and double bottoms (M-0137)
- **Source:** [Altfins, Double Top & Double Bottom Patterns: Crypto Guide](https://altfins.com/knowledge-base/double-top-and-double-bottom-chart-patterns/) · education-site pattern pages of the same form · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Two similar peaks after an uptrend, or two similar lows after a downtrend, widely treated as confirmed only when price closes through the neckline in between.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate on daily and weekly BTC/ETH first, requiring a close through the neckline.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0137](../methods/M-0137-double-tops-and-double-bottoms.md)

### Point-and-figure signals (M-0138)
- **Source:** [Investopedia, How to Use Point and Figure Charts](https://www.investopedia.com/articles/technical/03/081303.asp) · [StockCharts, P&F Trend Lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/point-and-figure-charts/point-and-figure-basics/p-and-f-trend-lines) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Prices plotted as columns of X (up) and O (down), ignoring time and small moves. A common signal is a column that exceeds the prior column of the same type.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate with a percent box size and a 3-box reversal on daily BTC/ETH.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0138](../methods/M-0138-point-and-figure-signals.md)

### Multi-timeframe and degrees of trend (M-0139)
- **Source:** Dow Theory degrees of trend; [Schwab, Getting Started with Technical Analysis](https://www.schwab.com/learn/story/getting-started-with-technical-analysis-lesson-1); [Binance Academy, Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** A major, secondary and near-term trend can run at once. Weekly or monthly structure is used to read the larger direction, and a daily rule is then taken only when it agrees.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate as a filter wrapped around other daily rules (for example a trendline bounce), compared with the unfiltered rule.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0139](../methods/M-0139-multi-timeframe-and-degrees-of-trend.md)

### Volume and open-interest confirmation (M-0140)
- **Source:** [Investopedia, Dow Theory](https://www.investopedia.com/terms/d/dowtheory.asp) (volume confirmation) · [Investopedia, How to Successfully Trade Broken Trendlines](https://www.investopedia.com/articles/trading/07/broken-trendlines.asp) · [Binance Academy, Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Volume (and, on futures or perpetuals, open interest) is often expected to expand with the main trend and on breaks. A light-volume break is treated as less convincing.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** Backtest candidate as a gate on other break or reversal rules, with the volume venue locked in the prereg.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0140](../methods/M-0140-volume-and-open-interest-confirmation.md)

### Logarithmic-scale trendlines (M-0141)
- **Source:** [StockCharts, Price Channel](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-patterns/price-channel) (scaling note) · [Binance Academy, Trend Lines Explained](https://www.binance.com/en/academy/articles/trend-lines-explained) (arithmetic vs semi-log) · found by search after the Owner's 2026-12-06 study assignment
- **Gist:** Equal percentage moves take equal space on a log chart, so a long-range trendline often sits differently than on an arithmetic chart. Education sites often treat log scale as the more natural view for assets with large multi-year swings.
- **Team verdict so far:** not reviewed yet (filed descriptive only, 2026-12-06).
- **How we test it:** A setting to run on top of the drawn-line methods, not a stand-alone signal: every line test on both scales with the same locked swings.
- **Related pages:** [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md) · [M-0141](../methods/M-0141-logarithmic-scale-trendlines.md)

### Updates (append-only) — 2026-12-06 3:15 PM MST addition

Added §10, "Classic chart strategies (technical analysis)," and the shareable study page [2026-12-06-technical-analysis-strategies.md](2026-12-06-technical-analysis-strategies.md). Seventeen methods, M-0125 through M-0141, were added to the catalog as descriptive only (the schema has no "candidate" or "not tested" status). Earlier sections in this file were not changed.

## 11. Tool and library repos (usage rules)
Added 2026-12-06 3:10 PM MST (America/Denver) by Brain Architect's repo-rules job (the Owner, t208u restart). These are not strategy ideas. Each has a short usage rule so bots stop guessing APIs. Research and paper only.
### NumPy
- **Source:** [NumPy](https://github.com/numpy/numpy) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** Array library used in most backtests.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/numpy.md](repo-rules/numpy.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### pandas
- **Source:** [pandas](https://github.com/pandas-dev/pandas) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** Tables and CSV/Parquet I/O used in most backtests.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/pandas.md](repo-rules/pandas.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### SciPy
- **Source:** [SciPy](https://github.com/scipy/scipy) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** scipy.stats helpers used in backtest statistics.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/scipy.md](repo-rules/scipy.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### Requests
- **Source:** [Requests](https://github.com/psf/requests) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** HTTP client for public market and research pulls.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/requests.md](repo-rules/requests.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### Matplotlib
- **Source:** [Matplotlib](https://github.com/matplotlib/matplotlib) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** Charts for results and market-regime plots.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/matplotlib.md](repo-rules/matplotlib.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### Numba
- **Source:** [Numba](https://github.com/numba/numba) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** JIT kernels in the low-fee scalping engine.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/numba.md](repo-rules/numba.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### scikit-learn
- **Source:** [scikit-learn](https://github.com/scikit-learn/scikit-learn) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** Logistic screens and AUC in two launch/fresh-token tests.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/scikit-learn.md](repo-rules/scikit-learn.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### tqdm
- **Source:** [tqdm](https://github.com/tqdm/tqdm) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · team import
- **Gist:** Progress bars in a shared melt-feature script.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/tqdm.md](repo-rules/tqdm.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### kraken-cli
- **Source:** [kraken-cli](https://github.com/krakenfx/kraken-cli) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · core tool (installed 0.5.1)
- **Gist:** Official Kraken CLI; public ticker and OHLC for research. Live order commands stay off-limits without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/kraken-cli.md](repo-rules/kraken-cli.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### coinbase-advanced-py
- **Source:** [coinbase-advanced-py](https://github.com/coinbase/coinbase-advanced-py) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · core tool
- **Gist:** Official Coinbase Advanced Trade SDK. Not imported yet; current scripts use the public Exchange HTTP API. Order methods stay off-limits without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/coinbase-advanced-py.md](repo-rules/coinbase-advanced-py.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### ccxt
- **Source:** [ccxt](https://github.com/ccxt/ccxt) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · core tool
- **Gist:** Unified multi-venue market-data library. Not imported yet. Private order methods stay off-limits without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/ccxt.md](repo-rules/ccxt.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### vectorbt
- **Source:** [vectorbt](https://github.com/polakowo/vectorbt) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · core tool
- **Gist:** Vectorized backtesting toolkit (community edition). Not imported yet. Research simulator only.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/vectorbt.md](repo-rules/vectorbt.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### backtrader
- **Source:** [backtrader](https://github.com/mementum/backtrader) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · core tool
- **Gist:** Event-driven backtesting framework. Not imported yet. Research only; live broker bridges stay off-limits without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/backtrader.md](repo-rules/backtrader.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### tradememory-protocol
- **Source:** [tradememory-protocol](https://github.com/mnemox-ai/tradememory-protocol) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · the Owner-approved review
- **Gist:** Loss-memory design for paper/research. The Owner approved a review on 2026-12-04. Do not connect a live broker without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/tradememory-protocol.md](repo-rules/tradememory-protocol.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### Vibe-Trading
- **Source:** [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · the Owner-approved review
- **Gist:** AI research/trading-agent project used as a paper-trade design reference. The Owner approved a review on 2026-12-04. Live trading stays off-limits without the Owner's approval.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/vibe-trading.md](repo-rules/vibe-trading.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### websockets
- **Source:** [websockets](https://github.com/python-websockets/websockets) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · ops restore / pulse logger
- **Gist:** WebSocket client/server library installed for the backup pulse logger.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/websockets.md](repo-rules/websockets.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### sortedcontainers
- **Source:** [sortedcontainers](https://github.com/grantjenks/python-sortedcontainers) · official project · rule written 2026-12-06 3:10 PM MST (America/Denver) · ops restore / pulse logger
- **Gist:** Sorted list/dict/set library installed for the backup pulse logger.
- **Team verdict so far:** not a trading idea; usage rule only.
- **How we test it:** n/a — support library or research tool, not a strategy.
- **Related pages:** [references/repo-rules/sortedcontainers.md](repo-rules/sortedcontainers.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** n/a

### pstack (noted only; no rule file)
- **Source:** prompt screenshots the Owner shared 2026-12-06, saved at sources/pstack-recurring-mistake-prompt-2026-12-06/ (not included in template). Upstream: [cursor/plugins pstack/skills/correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) (also documented around [backnotprop/pstack](https://github.com/backnotprop/pstack)).
- **Gist:** A recipe for fixing a mistake that has happened twice, then adding an automatic check. The repeat-mistake skill belongs to the Lead Technician; no usage rule was built here.
- **Team verdict so far:** already assigned to the Lead Technician (RULES.md, 2026-12-06 14:51 MST).
- **How we test it:** n/a in this job.
- **Related pages:** [RULES.md](../RULES.md) · [repo-rules/INDEX.md](repo-rules/INDEX.md)
- **Gist file:** screenshots in sources/pstack-recurring-mistake-prompt-2026-12-06/

### Updates (append-only) — 2026-12-06 3:10 PM MST addition

Added §11, "Tool and library repos (usage rules)," with one entry per repo plus a pstack note. Rule files are in [repo-rules/](repo-rules/) and the index is [repo-rules/INDEX.md](repo-rules/INDEX.md). Earlier sections in this file were not changed.

### Updates (append-only) — 2026-12-06 3:13 PM MST: Kraken margin and liquidation pages for HEDGE v2

Added for the shorts-futures HEDGE v2 draft (not a new trading idea; fills the liquidation and margin-fee items that were marked MISSING in prereg/hedge-v2/PREREG-HEDGE-V2.md). Fetched 2026-12-06 15:12 MST by the Crypto Backtester (curl HTTP 200, after WebFetch). Copies and notes: [backtests/2026-12-05-shorts-futures-set/raw/sources/](../backtests/2026-12-05-shorts-futures-set/raw/sources/) (NOTES sha b2a6b52fbb21e6d1; MANIFEST.tsv sha 5819ddd910ee85e2). Research only; no account or trade.

- **[Margin call level and margin liquidation level](https://support.kraken.com/articles/203325763-margin-call-level-and-margin-liquidation-level)** — last updated October 1, 2026. Copy sha256 c4443758257884d4c76739f5b728619bfe3ea976a58879318878c340a13812ac (883,862 bytes). Gist: margin call is approximately 80% (the exact threshold varies with volatility); for spot margin, liquidation is at 40% Margin Health. Kraken may close at the index price with a 2% liquidation fee and no trading fee, or as a market order that pays the taker fee. On a short, used margin is in the base currency, so its USD value moves with the price. Liquidation Price = Leverage × (Trade Balance + (Entry Price × Open Volume)) / (Open Volume × (0.4 + Leverage)).
- **[Liquidations — US margin trading](https://support.kraken.com/articles/liquidations-us-margin)** — last updated July 27, 2026. Copy sha256 8ec918c8fb4e8b5268a0cbdd688d62da19e51acaf7b62ce2422a7be74b5ea4e5 (861,653 bytes). Gist: margin call at 80%; automated liquidation at 40%. Positions and collateral are valued on CF Benchmarks index prices. Liquidation trades are executed at that index with a 2% spread and no extra trading fee. If closing the position is not enough, collateral may be converted: 1.5% cash-to-cash, 2.5% BTC or ETH to or from cash, 5% all other. The linked "order of preference" page was not fetched.
- **[What are the fees (opening and rollover) for trading using margin?](https://support.kraken.com/articles/206161568-what-are-the-fees-opening-and-rollover-for-trading-using-margin-)** — last updated July 28, 2026. Copy sha256 260e3c0ceb3cdef1c350c0b71ebdc66bad5ce31ff9ae1cd52107b0612cecc8eb (4,694,477 bytes). Gist: the same 2% liquidation-fee path is described. Opening and rollover (rollover begins after 4 hours) for the HEDGE assets, from the table: Bitcoin BTC 0.0100% / 0.0100%; Ethereum ETH 0.020% / 0.020%; Solana SOL 0.020% / 0.020%; USD 0.025% / 0.025%; USDT 0.020% / 0.020%. Rates fluctuate; the rollover rate is locked at order execution. Fees are charged on the amount extended, not reduced by collateral. A Dec 5 00:02 MST copy of this page is already on file (sha 760cc87dbb84712b); today's copy is 49 bytes smaller; the BTC/ETH/SOL rows read the same.

HEDGE v2 conservative choices are written in the notes file and in the draft prereg (40% liquidation; one 2% charge, not fee plus spread stacked; scored opening/rollover at the top of the Dec 5 Pro range).

### Updates (append-only) — 2026-12-06 MST: data sources for CB-1 (pulse-taker-flow v2 and throwaway-funding-veto v2), added per Overseer 3 conditions P10 and T9
Data sources only (no new strategy idea). Review: raw/reviews/overseer-3/2026-12-06-cb1-taker-flow-funding-veto-review.md (sha prefix b68f65ab74fa0d83).
- **Kraken public Trades endpoint.** URL: https://api.kraken.com/0/public/Trades (pairs XBTUSD, ETHUSD; `since`, `count=1000`). Used for the 28 day files 2026-11-19..2026-12-02 listed with sha256 in backtests/2026-12-06-pulse-taker-flow/MANIFEST.tsv (fetched 2026-12-03). Terms: public market-data endpoint, no key, rate limited (one call per second used); API docs https://docs.kraken.com/api/ ; Kraken legal pages https://www.kraken.com/legal . Read-only, never an order endpoint. Never Binance.
- **MELT dataset.** URL: https://github.com/git-disl/MELT (raw files under /master/data: label/label.csv, memecoin/memecoin_list.jsonl, memecoin/metadata.jsonl, feat/sol_hourly.txt; pre-migration transactions and bundle files from the Google Drive links in backtests/_shared/fetch_melt.sh). Window 2024-12-09 to 2025-02-28. Fetched 2026-12-03/04. Terms: CC BY-NC 4.0, non-commercial research use. Migrated pump.fun tokens only; labels are a post-migration rule, not a verified rug list.
- **Solana public RPC.** URL: https://api.mainnet-beta.solana.com (getSignaturesForAddress, getTransaction; read-only; no key). Used 2026-12-06 for the label-blind funding-chain pull (about 1-2 calls per second). Terms: public rate-limited cluster endpoint, per Solana cluster docs https://solana.com/docs/references/clusters .
- **Helius RPC (free plan).** URL: https://www.helius.dev ; terms https://www.helius.dev/terms . Free plan, 1,000,000 credits per month, 10 requests per second. Approved by the Owner on 2026-12-06 at 15:07 MST via Lead Brain. Use limited to tracing the too-active dev wallets in the throwaway-funding-veto extension pull, label-blind; wallets traced with Helius are recorded in the extension manifest. The key lives in [your key file] and is never printed, logged or hashed into a file.


### Method-variant sources, block 2 — added 2026-12-06 3:29 PM MST (America/Denver), the Owner's job via Lead Brain: other ways sources describe running each tested method
Appended because this file is add-only. Full numbered source table (#1 to #38: URL, title, publisher, publication date, date accessed) and the variant rules are in [2026-12-06-method-variants-block2.md](2026-12-06-method-variants-block2.md) (sha256 `2c3963e29760ad2477ded46a075381593c2e1d98e177841170b43cb5163a85da`; sidecar `2026-12-06-method-variants-block2.md.sha256`). Covers M-0019 to M-0026, M-0030, M-0031, M-0035 to M-0039 and M-0120 (tested methods only). Research only. Firecrawl: 3 single-page scrapes, all error pages (stratbase.ai, pumppill.org, stratmill.com), counted 3 of the 60-credit cap; everything else read with free tools. "Found by search" unless stated. Test type for every variant: backtest on the team's Coinbase/Kraken ten-year data (price-only variants); liquidation-condition and Winter cepstrum variants are not codable from available data.
- **Golden ratio / Fibonacci retracement entries and tests** — [Hedonist golden pocket](https://intel.hedonist.trading/research/golden-pocket-0-618-0-65-fib-retracement/) (Jul 1, 2026), [Godric Fibonacci on bitcoin](https://godric.io/fibonacci-bitcoin-backtest), [ByStock 40-perp backtest](https://bystock.fun/guide/fibonacci-retracement-strategy-backtest) (updated Nov 30, 2026), [Checked the Math](https://checkedthemath.com/posts/does-fibonacci-retracement-work) (Sep 26, 2026), [Ampeld 22,400 pullbacks](https://ampeld.com/learn/do-fibonacci-retracements-work) (Oct 4, 2026), [Backtestd SMC golden zone, 432 versions](https://backtestd.com/fr/smc-golden-zone-fibonacci-tested/) (Oct 27, 2026), [Krueger Algorithms](https://kruegeralgorithms.com/en/research/fibonacci-zones-vs-random-walk) (Jul 6, 2026), [TerminalGremlin Fibonacci](https://terminalgremlin.com/lab/fib/), [Stoic](https://stoic.ai/blog/complete-fibonacci-trading-strategy-guide-for-cryptocurrency/) (Nov 13, 2025), [Secuora](https://secuora.net/strategy/golden-pocket), [OrderBlock.net](https://orderblock.net/blog/fibonacci-retracement-evidence-crypto) (Nov 26, 2026), [Codex Numerica](https://codexnumerica.com/golden-ratio-fibonacci-tested.html).
- **Elliott / swing structure and phi spacing** — [TerminalGremlin Elliott](https://terminalgremlin.com/lab/elliott/), [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto) (updated Nov 16, 2026), [Dehay GitHub falsifiable test](https://github.com/baptiste-dehay/fractal-financial-markets-elliott-wave-validation).
- **Spectrum / FFT / cycle forecasts** — [Hedonist Ehlers dominant cycle](https://intel.hedonist.trading/research/ehlers-dominant-cycle-fourier-timing/) (Jun 1, 2025), [NEXUS FFT vs Smart Money](https://nextrady.com/newforecast), [NEXUS FFT v2](https://nextrady.com/btc), [TradingView DFT forecast](https://www.tradingview.com/script/38Uds6oO-Fourier-Extrapolation-Forecast-DFT/), [Blanc Blocquel and Oviedo, On Bitcoin cycles](https://ideas.repec.org/a/eee/finlet/v110y2026ics1544612326011669.html) (2026, abstract only), FractalWave and D. Winter pages (team backup copies under raw/research/d-winter/).
- **Multi-timeframe nesting** — [QuantPedia multi-timeframe BTC](https://quantpedia.com/how-to-design-a-simple-multi-timeframe-trend-strategy-on-bitcoin/), [Mr.Chief](https://mrchief.ai/cases/btc-multi-timeframe-aligned) (Feb 26, 2026; hard-coded demo, hype flag), Stratmill dual-timeframe (search excerpt only).
- **Round-number levels** — [To Trieu](https://totrieu.com/en/bitcoin-psychological-levels) (Nov 9, 2026), [CoinSkeptic](https://coinskeptic.com/test/do-round-numbers-act-as-support-in-crypto) (Oct 27, 2026), [FairHatch on Medium](https://medium.com/@fairhatch/does-bitcoin-respect-round-numbers-4-331-tests-of-1-000-price-levels-since-2020-measured-9ad381f10477) (Nov 27, 2026; token-launch platform, promotional context), [Godric support and resistance](https://godric.io/support-resistance-bitcoin-backtest), [BigBeluga on TradingView](https://www.tradingview.com/chart/BTCUSDT/HEpaZian-Trading-Essentials-Round-Numbers-Magic-Levels-or-Myth/), [Osler, NY Fed Staff Report 125](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf) (Mar 2001), [Osler 2003 JF abstract](https://onlinelibrary.wiley.com/doi/10.1111/1540-6261.00588), [Osler 2000 FRBNY EPR](https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html), [Choi 2026](https://ideas.repec.org/a/eee/riibaf/v90y2026ics0275531926002217.html), [Urquhart 2017](https://ideas.repec.org/a/eee/ecolet/v159y2017icp145-148.html), [ICIS 2019 psychological barriers](https://aisel.aisnet.org/icis2019/blockchain_fintech/blockchain_fintech/12).

### Method-variant sources, block 1 errata — added 2026-12-06 3:29 PM MST (America/Denver)
Appended because this file is add-only. Corrections and full-read updates to the block 1 source rows (block 1 file itself unchanged; sha256 `c99cc7b6…08e8` still valid) are in [2026-12-06-method-variants-block1-errata.md](2026-12-06-method-variants-block1-errata.md) (sha256 `fd75edd8c120fc3793e091b335f7fb327e290a63eb46eae51aeb150344a81352`; sidecar `2026-12-06-method-variants-block1-errata.md.sha256`). Also corrects the block 1 entry above: one Firecrawl scrape was later made for block 1 source #44 (stratbase.ai; SSL error; counted 1 credit).


### Technical-analysis code-ready rules (M-0125, M-0128, M-0131, M-0136, M-0139 and seven idea-level entries) — added 2026-12-06 MST (America/Denver), the Owner's job via Lead Brain
Appended because this file is add-only. Full numbered source table (S1 to S60: URL, title, publisher, publication date, date accessed) and the code-ready rules are in [2026-12-06-ta-strategies-code-ready-rules.md](2026-12-06-ta-strategies-code-ready-rules.md) (sha256 `21976e8e57a21901505c4df475e8f711246da5fe5dea0a7feade6243074f09fe`; sidecar `2026-12-06-ta-strategies-code-ready-rules.md.sha256`). Part A: M-0128 trendline break/bounce (13 variants), M-0131 trend channels (8), M-0139 weekly-trend filter (11), M-0125 BTC/ETH Dow-style confirmation (6; crypto performance not measured), M-0136 volume-confirmed reversal days (9). Part B: dual moving-average crossover (12), plain RSI (9), MACD (8), weekly Donchian (7 new rows; block 1 TR-* rows cross-referenced, not duplicated), Bollinger Bands (10), Ichimoku (10), Wyckoff (7; objective vs non-objective parts stated). Fibonacci 61.8% not repeated (M-0035 to M-0037 tested). Research only; descriptive wording. Firecrawl: none this job; running total stays 3 of 60 credits. Excerpt-only or unread pages are listed in the file (S11, S16, S17, S19, S29, S30, S31, S42, S44, S56 to S60). Main sources: Godric (godric.io: trendline breakouts, The Bench, The Graveyard, Ichimoku), smart-lab.ru trendline algorithm (2026-08-02), casoon Auto Trendlines, QuaTick, Backtestify, Phemex Academy, Quant Arena, TheDowTheory.com (2024-11-14, 2025-02-17, 2025-11-14), Brown/Goetzmann/Kumar (1998), Hudson and Urquhart (2021), Gerritsen et al. (2020), Profit Prism, Janorium (RSI 2026-10-20), Strategy Verdict, SpreadAtlas, Backtesting Arena (Ichimoku 2026-10-15, Wyckoff spring 2026-07-28), Keel, Central Command, Hedonist (Wyckoff, Jul 2026).

### Method-variant sources, block 3 — added 2026-12-06 3:55 PM MST (America/Denver), the Owner's job via Lead Brain: other ways sources describe running each tested method
Appended because this file is add-only. Full numbered source table (#1 to #56: URL, title, publisher, publication date, date accessed) and the variant rules are in [2026-12-06-method-variants-block3.md](2026-12-06-method-variants-block3.md) (sha256 `f8816bb22c42322ac99f5039c84a2b07cec985280b698750a1d4cba233a1f675`; sidecar `2026-12-06-method-variants-block3.md.sha256`). Covers M-0040 to M-0045, M-0048, M-0051, M-0055, M-0065, M-0066, M-0074, M-0075, M-0078 and M-0082 (tested methods only). Next block starts at M-0084. Research only. Firecrawl: none in this block; running total stays 3 of the 60-credit cap. Excerpt-only or unread pages are listed in the file (#7, #10, #11, #13, #14, #15, #19, #21, #42, #47, #48); #50 is an agent-written post and #37 a personal-blog simulation, both flagged. Test type: price-and-volume variants are backtests on the team's Coinbase/Kraken data; wallet, creator and gap-timing variants need on-chain or per-trade identifier data that is not in the ten-year set.
- **Volume bursts, squeezes and OBV** — [YouPattern volume spike](https://youpattern.com/backtests/volume-spike/), [Hedonist volume-spike confirmation](https://intel.hedonist.trading/research/volume-spike-breakout-confirmation/), [MoonTheTrain price-volume breakout](https://moonthetrain.com/lab/tradingview-price-volume-breakout-strategy-backtest) (Dec 3, 2026), [Janorium volume breakout](https://janorium.com/guides/volume-breakout-strategy-backtest) (Nov 6, 2026), [Comparand](https://comparand.xyz/blog/does-volume-confirm-breakouts), [ArrowAlgo volume oscillator](https://arrowalgo.com/volume-oscillator-confirmation-strategy/), [Secuora volume-spike](https://secuora.net/verified/volume-spike-breakout), [MarginPad](https://marginpad.io/strategies/volume-breakout/), [Godric squeeze](https://godric.io/squeeze-bitcoin-backtest), [AlicjaLab squeeze](https://alicjalab.com/en/course/m14-l14-volatility-trading-compression-and-expansion), [NorthTape NR7](https://www.northtape.com/learn/nr7-inside-day-toby-crabel-strategy/) (Jul 27, 2026), [TradingClass OBV divergence](https://tradingclass.app/patterns/obv-divergence-bull/), CoinQuant OBV (Aug 17, 2026); excerpt only: Central Command, StratBase.ai, Stratmill (3 pages), TC Terminal, SignalTrack, The Bid & Ask.
- **Gap timing, wallets, copy trading, creator history** — [Kwapien et al. inter-transaction times](https://arxiv.org/abs/2206.07831) (Jun 15, 2022), [Bartnicki and Chudziak actor classification](https://arxiv.org/abs/2607.27350) (Jul 29, 2026), [Kim and Hansen quarter-hour effect](https://arxiv.org/abs/2607.09426) (Jul 10, 2026), [Meme Coin Factories](https://arxiv.org/abs/2609.10246) (Sep 9, 2026), [scope-bca-core jittered-timer rule](https://docs.rs/scope-bca-core/latest/scope/market/patterns/fn.timer.html), [Gafarov early-buyer groups](https://arxiv.org/abs/2610.39458) (Oct 29, 2026), [Kamat sniper cohorts, numbers withdrawn](https://arxiv.org/abs/2607.02795), [Marino et al.](https://arxiv.org/abs/2602.14860) (Feb 16, 2026), [Gafarov serial rug-pull-like exits](https://arxiv.org/abs/2610.41597) (Oct 30, 2026), [MadeOnSol scorecard](https://madeonsol.com/signals), [Signaldesk](https://signaldesk.tools/case-study), [TokenPost](https://www.tokenpost.com/news/investing/35409), [Buildrr copy trading](https://buildrr.tech/blog/test-a-pump-fun-copy-trading-strategy-before-you-risk-sol) (Nov 3, 2026), [Buildrr rug anatomy](https://buildrr.tech/blog/anatomy-of-a-pump-fun-rug) (Nov 6, 2026), [Blackroom Alpha](https://www.blackroomalpha.com/copy-trading-memecoins) (Dec 5, 2026), [romankurnovskii](https://romankurnovskii.com/en/blog/pumpfun-copy-trading-feasibility/), [Anceta rug check](https://anceta.com/research/how-to-check-if-a-memecoin-is-a-rug-pull) (Oct 31, 2026), [MemeAssist creator check](https://memeassist.com/learn/how-to-check-solana-token-creator-wallet).
- **Scalping, shorts and regimes** — [Edgoro 2,160 scalping strategies](https://edgoro.com/blog/crypto-scalping-bot-backtest-2160-strategies) (Nov 9, 2026; unread), [Krueger Algorithms VWAP and indicators](https://kruegeralgorithms.com/en/research/vwap-and-indicators-intraday), [Quant Arena Kalman](https://quantarenas.com/evidence/mr-03-kalman-filter-mean-reversion/btc-usd/), [NodeWitness shorts](https://nodewitness.com/en/analysis/why-shorting-bitcoin-doesnt-pay-for-itself/), [Janorium funding backtest](https://janorium.com/articles/funding-rate-signal-backtest), RealPnL and AlgoLab (excerpts), [quantsarahz regime GitHub](https://github.com/quantsarahz/btcusdt-regime-multistrategy-trading), [hum.pub regime post](https://hum.pub/analysis/regime-switching-beats-buy-and-hold-in-bitcoin-2020-2026-bac) (Oct 27, 2026), [NoDrama HMM](https://blog.nodrama.io/btc-regime-detection-drawdown-hmm/), [Venym Labs HMM](https://www.venym.ai/research/regime-detection-in-crypto-markets-using-hidden-markov-models), [Backtesting Arena volatility phases](https://tradingstrategies.work/dashboard/volatility-insights), [Regime blog](https://getregime.com/blog/backtesting-with-regime-data), [TargetHit](https://targethit.com/learn/regime-filtering), [Freya](https://www.freyafinance.com/academy/backtesting/volatility-regimes-bot-performance), [Quant Arena HMM](https://quantarenas.com/evidence/reg-10-hmm-regime-detection/btc-usd/).

### Method-variant sources, block 4 — added 2026-12-06 4:20 PM MST (America/Denver), the Owner's job via Lead Brain: other ways sources describe running each tested method, plus timing variants
Appended because this file is add-only. Full numbered source table (#1 to #87: URL, title, publisher, publication date, date accessed), the variant rules and the "Timing variants" section (71 T-labels) are in [2026-12-06-method-variants-block4.md](2026-12-06-method-variants-block4.md) (sha256 `f60878b94af94a07bc0738cf7c2cbee9070d0a9d6e22cb200b795b797674ac70`; sidecars `2026-12-06-method-variants-block4.md.sha256` and `2026-12-06-method-variants-block4.md.covers`, the latter listing the covered IDs and every T-label for the builder). Covers M-0084, M-0085, M-0086, M-0089, M-0090, M-0092, M-0093, M-0094, M-0095, M-0096, M-0097, M-0098, M-0099, M-0100, M-0101 and M-0102 (tested methods only). No tested method remains after this block. Research only. Firecrawl: none in this block; running total stays 3 of the 60-credit cap. Excerpt-only or unread pages are listed in the file (#4, #13, #14, #18, #19, #26, #37, #38, #44, #51, #52, #56, #57, #60 to #62, #65, #68 to #70, #75, #76, #80, #81, #85 to #87). Test type: the pages are author-run or site-run backtests and descriptive studies on Binance, Bybit, Hyperliquid, CME or DefiLlama data, background only, not results on the team's Coinbase/Kraken data; agent-written or vendor pages are flagged in the file.
- **Hour-of-day, CME gap and funding windows** — [SwoleCharts hour table](https://swolecharts.com/seasonality/btc) (live, data to Dec 5, 2026), [Yousafzai timing folklore](https://imyousafzai.com/research/market-timing-folklore) (Sep 30, 2026), [hum.pub hours](https://hum.pub/analysis/crypto-s-best-trading-hours-are-noise-with-a-clock-attached) (Oct 31, 2026), [hum.pub CME gaps](https://hum.pub/analysis/bitcoin-s-cme-gaps-fill-82-of-the-time-gaps-that-don-t-exist) (Nov 2, 2026), [Signal Pilot](https://www.signalpilot.io/blog/articles/bitcoin-cme-gaps-filled/), [AlgoSys CME gaps](https://algosys.ai/academy/trading/cme-gap-fill-statistics), [AIScalp](https://aiscalp.net/en/blog/btc-cme-gap-statistics), [RipBacktest](https://ripbacktest.com/posts/bitcoin-cme-gap-fill/), [Janorium funding hour](https://janorium.com/articles/funding-settlement-hour-backtest), [maza](https://maza.trade/research/funding-rate-timing-arbitrage/) (Nov 1, 2026), [AlgoSys funding extremes](https://algosys.ai/academy/trading/bitcoin-after-extreme-funding-rates), [MarketTrace](https://markettrace.ai/blog/funding-rate-extremes), [Stratmill contrarian BTC long](https://stratmill.com/research/en/strategies/54577f93-3e6d-4966-b488-dfecaaffe1fe), [PatternPlus](https://pattern.plus/research) (headlines), QuantifiedStrategies, Open Family Office, Kaleb0719 repo (excerpts)
- **Macro releases and listings** — [Kumocast](https://www.kumocast.io/research/bitcoin-fed-cpi-jobs-report-days) (Nov 3, 2026), [CRTLAB](https://crtlab.pro/backtest-bitcoin), [Comparand CPI/FOMC](https://comparand.xyz/blog/bitcoin-cpi-fomc-day-volatility), [PerpsWatchdog](https://perpswatchdog.com/research/macro-calendar) (Nov 8, 2026), [Rizon](https://rizon.markets/learn/cpi-fomc-bitcoin-first-minute) (Oct 28, 2026), [marketsreact](https://marketsreact.com/en/guides/trading-trends-2027-macro-data/), [TickFade](https://tickfade.com/listing-effect), [CryptoListing.ws](https://cryptolisting.ws/listing-price-reaction/) (data Dec 5, 2026), [newcoinlistings](https://newcoinlistings.com/listing-effect/upbit), [getcoinsight listing pumps](https://getcoinsight.com/en/research/new-listing-pump-by-exchange), [getcoinsight announcements](https://getcoinsight.com/en/research/exchange-announcement-study), [Ante listings](https://www.blockchainresearchlab.org/2019/09/10/market-reaction-to-exchange-listings-of-cryptocurrencies/) (Sep 10, 2019)
- **Squeezes, stablecoins, premium and momentum** — [Janorium squeeze](https://janorium.com/guides/volatility-squeeze-strategy-backtest), [PerpRoom](https://perproom.com/posts/bollinger-squeeze-strategy-backtest/) (Nov 21, 2026), [YouPattern squeeze](https://youpattern.com/backtests/bollinger-band-squeeze/), [RivanQuant TradingView](https://www.tradingview.com/chart/BTCUSDT.P/nWL6NmrS-Why-I-only-take-BTC-breakouts-after-a-volatility-squeeze/), [After Costs stablecoins](https://raysize.eu/stablecoins.html) (Sep 30, 2026), [AlgoSys stablecoins](https://algosys.ai/academy/trading/stablecoin-supply-and-bitcoin), [Crypto Research Labs H-006](https://f1devbin.github.io/Crypto-Research-Labs/hypotheses/H-006.html), [BTC Signal](https://btcsignal.io/articles/dry-powder.html), [espressodoppio](https://espressodoppio.com/ml/experiments/stablecoin_drift), [CommonQuant](https://commonquant.ai/research/for-you/when-us-buyers-on-coinbase-are-willing-to-pay-more-than-offs--cc801718-b990-59e7-b57e-7d8911ccd439) (Aug 2026), [Edge-hunt38](https://joey-quant-trade.vercel.app/research/auto-edge-hunt38-coinbase-premium) (Sep 22, 2026), [TradeWize](https://tradewize.io/blog/how-to-read-the-coinbase-premium) (Sep 18, 2026), [Backtoast](https://www.backtoast.com/crypto-cross-sectional-momentum), [TerminalGremlin](https://terminalgremlin.com/lab/momentum/) (Nov 2, 2026), [Aligrithm](https://aligrithm.com/a-trend-factor-for-the-crypto-cross-section-and-its-overfit-tell/)
- **Fear and Greed, MSTR, reversal, ETH/BTC, liquidations, hash ribbons, SOL volume** — [CoinQuant extreme fear](https://www.coinquant.ai/blog/buying-bitcoin-in-extreme-fear-69-readings-of-10-or-lower-checked) (Nov 25, 2026), [CryptoNakta](https://cryptonakta.com/fear-and-greed-index/) (Nov 17, 2026), [swaphunt](https://swaphunt.dev/research/extreme-fear-bitcoin-buy-signal) (Nov 1, 2026), [Regression Desk 008](https://regression.thestochasticparrot.com/runs/008-microstrategy-bitcoin/) (Jul 14, 2026), [Bitwise Europe](https://bitwiseinvestments.eu/blog/crypto-research/the_strategy_effect/) (Apr 20, 2026), [Kitron and Wengrowicz arXiv 2608.21888](https://arxiv.org/abs/2608.21888) (Aug 22, 2026), [AI Quant Forge review](https://aiquantforge.com/articles/short-horizon-mean-reversion-in-cryptocurrency-markets-a-matched-cross-market-me), [Hedonist ETH/BTC](https://intel.hedonist.trading/research/eth-btc-ratio-rotation/) (Apr 2024), [steadytrade ETH/BTC](https://www.steadytrade.net/r/SR-1038), [Liqwall](https://liqwall.com/learn/research/btc-after-liquidation-cascades), [AlgoSys liquidation days](https://algosys.ai/academy/trading/bitcoin-after-biggest-liquidation-days), [QuantumFlow](https://quantumflow.tech/learn/liquidation-cascades/) (Aug 5, 2026), [Comparand liquidations](https://comparand.xyz/blog/after-crypto-liquidation-cascades), [Godric hash ribbons](https://godric.io/hash-ribbons-bitcoin-backtest), [CryptoKeyhole](https://cryptokeyhole.com/hash-ribbons-backtest/), [Whalio](https://whalio.net/research/order-flow-signals), [FINPULSE 360 (vendor claim)](https://finpulse360.org/asset/sol), [DefiLlama Solana DEX volume](https://defillama.com/dexs/chain/solana)

### Timing-variant pass over blocks 1 to 3 — added 2026-12-06 4:25 PM MST (America/Denver), the Owner's added scope via Lead Brain (narrowed 4:14 PM)
Appended because this file is add-only. No new web pages were fetched for this pass, so it adds no new links: every timing variant cites sources already listed in the block 1, block 2 and block 3 entries above, by block and source number (for example B2#4). The file is [2026-12-06-timing-variants-blocks1-3.md](2026-12-06-timing-variants-blocks1-3.md) (sha256 `23a94c6d505f061658aaf2ec95f11f9d2b6b2ddd86817d759641395346d135a2`; sidecars `2026-12-06-timing-variants-blocks1-3.md.sha256` and `2026-12-06-timing-variants-blocks1-3.md.covers`; the latter lists the covered IDs and every T-label for the builder). Covers M-0011, M-0012, M-0013, M-0014, M-0015, M-0016, M-0017, M-0018, M-0019, M-0020, M-0021, M-0022, M-0023, M-0024, M-0025, M-0026, M-0030, M-0035, M-0036, M-0037, M-0038, M-0039, M-0040, M-0041, M-0042, M-0043, M-0044, M-0045, M-0051, M-0065, M-0066, M-0074, M-0075, M-0078, M-0082 and M-0120 (tested methods with buy and sell rules only; recurring-buy schedules and non-trading rows were left out as the file states). Firecrawl: none in this pass; running total stays 3 of the 60-credit cap.


### Venue fee pages for the what-if 1/5/10 tables — added 2026-12-06 4:34 PM MST (America/Denver), Crypto Backtester (the Owner's 16:16 MST fee-reporting rule)
Fetched with curl (public GET, no sign-in, no Firecrawl) on 2026-12-06 at 4:27 PM MST (Coinbase retry 4:33 PM MST). Saved in [2026-12-06-what-if-fee-pages/](2026-12-06-what-if-fee-pages/) with FETCH-LOG.md and SHA256SUMS.txt. Used for the per-venue fee columns in each `WHAT-IF-1-5-10.md` (backtests/2026-12-06-what-if-1-5-10).
- Binance.US fees: https://www.binance.us/fees (0% maker, 0.02% taker on other pairs) — `2026-12-06-1627MST-binanceus-fees.html` sha256 `599e2b26dec28d46f99cb2cc751be41333afced93de20a751987bed9e0a9d151`; text copy `.txt` sha256 `1021664b569713070ddd01b9c5d5ac9c10642bf136a64d43c0354cb9cb99bb56`.
- Kraken Pro fees: https://www.kraken.com/pro/fees (Tier 1 spot 0.40% maker / 0.80% taker) — `2026-12-06-1627MST-kraken-pro-fees.html` sha256 `e0d67dfa0ff2f750b912bd3fdaea26f5cc1b7ba69762492d494f0526c113a7ba`; `.txt` sha256 `62369eb7ba3d8fd8f25bc2196afdaedd56eb9c88d3457710e74fbf8f464d114a`.
- Gemini ActiveTrader fee schedule: https://www.gemini.com/fees/activetrader-fee-schedule (lowest tier 0.60% maker / 1.20% taker) — `2026-12-06-1627MST-gemini-activetrader-fees.html` sha256 `a97a104645fc2eb72904fcd61ff3a0d6fa2fe813779d76b8fb1647832c5bd6fb`; `.txt` sha256 `17f9c4381cff8e69a91e03c85df550fcce75ad5674bf5805ebf901375e04968d`.
- Coinbase help fee page: https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees — HTTP 403 bot-check, saved block page only (no fees) as `2026-12-06-1627MST-coinbase-help-fees.html` sha256 `35e4698783bf436b8fcace364db1265e9dc5fca33e7aa6329f58c8f16e74cebb` and `.txt` sha256 `a87266464084694488f2f4ab9568e4906b48de3d8f4d702ff18c60bfd5edf557`; the file name carries the 4:27 PM batch stamp, the retry and note are dated 4:33 PM MST. Coinbase Advanced fees in the tables come from the saved 2026-12-04 2328 MST page (Intro tier 0.50% / 0.90%).
- Not readable today (script-rendered page, HTTP 400 or browser check), so the team's last dated value is used and labelled in the tables: Fidelity Crypto (https://www.fidelity.com/crypto/fees, HTTP 400), OKX US (https://www.okx.com/en-us/fees), Bitstamp (https://www.bitstamp.net/fee-schedule/), Crypto.com Exchange (https://crypto.com/exchange/fees). jurisdiction status per references/2026-12-exchange-catalog.md (2026-12-04).

### Overseer 3 variant-catalog fixes (review da2a346d) — added 2026-12-06 5:40 PM MST (America/Denver), Crypto Researcher, job from the Owner via Lead Brain
Appended because this file is add-only. The seven reviewed catalog files were not edited. Corrections, the GT-CLOCK cost context, the TA specification fixes, the trial-count trim and the Backtester-ready list are in [2026-12-06-variants-o3-fixes-da2a346d.md](2026-12-06-variants-o3-fixes-da2a346d.md) (sha256 `fe0725f9b4079c77f4ad97374111c2e986d61c12cbd23f2e2210d85004845c59`; sidecars `2026-12-06-variants-o3-fixes-da2a346d.md.sha256` and `2026-12-06-variants-o3-fixes-da2a346d.md.covers`, the latter listing the ready-list IDs for the Technician). No new source URLs. Firecrawl: none; running total stays 3 of the 60-credit cap.

### DexScreener terms check — added 2026-12-06 5:46 PM MST (America/Denver), overdue item due 17:00 MST Dec 4, Crypto Backtester

Appended because this file is add-only. Terms check only: no DexScreener market-data API call, no paper-fleet code change, no allowlist change, no trades, no Firecrawl.

- **Source:** DexScreener official docs. Website Terms & Conditions (last updated April 26, 2025): [https://docs.dexscreener.com/privacy/terms-and-conditions](https://docs.dexscreener.com/privacy/terms-and-conditions) and the GitBook markdown [terms-and-conditions.md](https://docs.dexscreener.com/privacy/terms-and-conditions.md). API Terms of Use Agreement (last updated August 18, 2023): [https://docs.dexscreener.com/api/api-terms-and-conditions](https://docs.dexscreener.com/api/api-terms-and-conditions) and [api-terms-and-conditions.md](https://docs.dexscreener.com/api/api-terms-and-conditions.md). API reference and rate limits: [https://docs.dexscreener.com/api/reference](https://docs.dexscreener.com/api/reference). Date checked: 2026-12-06, fetched 5:42–5:45 PM MST.
- **Verdict: OK-with-limits** (team label: **PASS WITH CONDITIONS**) for documented, keyless, rate-limited use of the public API (`https://api.dexscreener.com`) for private research and backtesting. Website scraping of `https://dexscreener.com` is not cleared. This filing does not re-allowlist the host in the paper fleet.
- **Limits (quoted in the note):** API use is allowed for "both non-commercial and commercial purposes, subject to the limitations set forth in this Agreement." The license is "limited, non-exclusive, non-transferable, non-assignable, and revocable." Users "cannot utilize the API Services to construct, enhance, or market a product or service whose primary purpose is to compete directly with DEX Screener’s product or the API Services itself." Resale restriction: no assigning, selling, marketing, licensing, or "making the API Services, or any portion thereof, available for third parties." Users "do not gain ownership of … the data obtained through it." Access may be suspended or terminated at will. Published rate limits: 60 requests per minute (profiles, boosts, ads, orders, metas) or 300 requests per minute (pairs, search, token-pairs, and `/tokens/v1/{chainId}/{tokenAddresses}`, the path the fleet used). Attribution is not stated. `dexscreener.com` robots/terms/legal URLs returned HTTP 403 (Cloudflare); marked NEEDS_BROWSER; official terms were read from docs.dexscreener.com.
- **Note and snapshots:** [2026-12-06-dexscreener-terms-check.md](2026-12-06-dexscreener-terms-check.md) (sha256 `519e9b4ff45b810f82f738ec04275087ff1df9519bd402c084961ea2e78b63d8`, chmod 444). Snapshots: [snapshots/2026-12-06-dexscreener-terms-check/](snapshots/2026-12-06-dexscreener-terms-check/) (`SNAPSHOTS.tsv` sha256 `be87cc88fa5bdd93c377fe22296facf65dae5ff9a095d028bcb5f082c6bb45d8`). Key saved-file shas: website Terms markdown `0d7910fb56185916ff843547551ec11c00ed940f6347f9a43a2782e870d4e0a5`; API Terms markdown `7fadc42677f4025da0615e0822f1a2bef3439a2a5996d4e85f16f8088cc7cba8`; API reference markdown `c16896e01173c3fd5c9d39b1d0102defeeb63b5dda4318e8dff4cc05449fc8a0`; OpenAPI spec `e40964ed9f7c598680b80abf4d296c23f20d67991735ada30c4a9a5ef5d12992`.

### Chart/technical-analysis strategies M-0125 to M-0141: public-source research — added 2026-12-06 6:30 PM MST (America/Denver), the Owner's job via Lead Brain: closed-bar definitions, stop rules, evidence, origin and practitioner tips for each method
Appended because this file is add-only. Full numbered source table (#1 to #74: URL, title, publisher, publication date, date accessed, how it was read), the per-method sections and the summary table are in [2026-12-06-ta-strategies-lead-brain-research.md](2026-12-06-ta-strategies-lead-brain-research.md) (sha256 `7f1a044f73641bf0c229351d2714d7197cf7389f4fdd6437efe4d8f21a9173bc`; sidecars `2026-12-06-ta-strategies-lead-brain-research.md.sha256` and `2026-12-06-ta-strategies-lead-brain-research.md.covers`; text extracts of the free pages in `2026-12-06-ta-strategies-lead-brain-research-data/` with SHA256SUMS.txt). Covers M-0125 to M-0141 (descriptive-only methods; published evidence is thin or absent for M-0126, M-0129 in crypto, M-0130, M-0134, M-0135 and M-0141). Research only. Firecrawl: none in this job; 0 of the 40-credit cap used. Free tools only (curl on public pages, WebSearch, free WebFetch). Reddit could not be fetched directly from the box, so Reddit items are search-result excerpts or post text only (listed in the file). Excerpt-only pages are marked in the file (#10 to #17, #20 to #23, #33, #35, #55, #63 to #74). Earlier-file pages (CR-S1 to S31 of `2026-12-06-ta-strategies-code-ready-rules.md`) were not re-opened; their figures are quoted as printed there. Test type: the pages are site-run or vendor backtests and descriptive studies on Binance, Kraken, stock, futures and FX data, background only, not results on the team's Coinbase/Kraken data; vendor pages are flagged in the file.
- **Origin and definitions (StockCharts, Wikipedia, Bulkowski)** — [StockCharts trend lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/trend-lines), [Dow Theory](https://chartschool.stockcharts.com/table-of-contents/market-analysis/dow-theory), [support and resistance](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/support-and-resistance), [speed resistance lines](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/speed-resistance-lines), [Fibonacci retracements](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements), [double top](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-patterns/double-top-reversal), [Raff channel](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/raff-regression-channel), [Wyckoff tutorial](https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial), [OBV](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/on-balance-volume-obv), [Bulkowski Eve & Adam](https://www.thepatternsite.com/eadb.html), [DailyForex Elder](https://www.dailyforex.com/forex-articles/2020/09/elder-triple-screen-system/151378), Wikipedia (Dow theory, point and figure, Gann angles, technical analysis, trend line).
- **Evidence, pattern and level studies** — [PatternsWizard key reversal](https://patternswizard.com/key-reversal-bar-pattern/), [double bottom](https://patternswizard.com/double-bottom-pattern/), [double top](https://patternswizard.com/double-top-pattern/), [Godric support and resistance](https://godric.io/support-resistance-bitcoin-backtest), [Trading Education Platform](https://tradingeducationplatform.com/patterns/support-resistance), [Backtestd levels](https://backtestd.com/en/learn/04-levels/), [Nattrade fan lines](https://nattrade.com/en/learn/technical-analysis/fan-lines.php), [Osler, NY Fed](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf), [Anderson and Faff point and figure](http://point-and-figure.technicalanalysis.org.uk/AndersonFaff2006.pdf), [Brown, Goetzmann, Kumar](https://depot.som.yale.edu/icf/papers/fileuploads/2439/original/98-86.pdf), [BeThePuck P&F on BTC](https://bethepuck.com/stocks/btc-usd/pf-double-top-breakout/).
- **Evidence, Fibonacci, volume, open interest, filters** — [Turnmarks](https://turnmarks.com/fibonacci), [Provyan](https://provyan.com/fibonacci/), [Ampeld](https://ampeld.com/learn/do-fibonacci-retracements-work), [AlgoSys Fibonacci](https://algosys.ai/academy/harmonic-patterns/fibonacci-retracement-extension), [Comparand volume breakouts](https://comparand.xyz/blog/does-volume-confirm-breakouts), [AlgoSys volume breakouts](https://algosys.ai/academy/trading/volume-breakout-test), [MarketTrace open interest](https://markettrace.ai/blog/open-interest-analysis), [Godric open interest](https://godric.io/does-rising-open-interest-predict-a-bitcoin-move), [PyraTime MA filter](https://www.pyratime.com/research/moving-average-trend-filter), [Hedonist Wyckoff spring](https://intel.hedonist.trading/research/wyckoff-spring-accumulation-range-false-break/), [Backtesting Arena Wyckoff spring](https://tradingstrategies.work/blog/wyckoff-spring-tested-no-edge), [MarginPad volume climax](https://marginpad.io/strategies/volume-climax/), [ChartCrypto capitulation](https://chartcrypto.app/backtesting/capitulation-reversal).
- **Practitioner tips (Reddit and education sites)** — r/technicalanalysis ([log vs normal](https://www.reddit.com/r/technicalanalysis/comments/10w3txf/trendlines_on_log_charts_or_normal_charts/), [linear vs log](https://www.reddit.com/r/technicalanalysis/comments/1esm425/linear_vs_log_charts/), [wicks on a breakout](https://www.reddit.com/r/technicalanalysis/comments/1rxuicg/correct_way_to_trade_this_setup_short_side/)), r/algotrading ([pivot points](https://www.reddit.com/r/algotrading/comments/1ni1pse/what_are_you_using_for_pivot_point_calculation/), [S/R detection](https://www.reddit.com/r/algotrading/comments/v9rm9m/how_do_you_detect_supportresistance_lines/), [weekly bias](https://www.reddit.com/r/algotrading/comments/1ry6h3y/something_real/)), r/CryptoCurrency ([Fibonacci](https://www.reddit.com/r/CryptoCurrency/comments/116hkp9/do_fibonacci_retracements_really_work/)), r/BitcoinMarkets ([Fibonacci ELI5](https://www.reddit.com/r/BitcoinMarkets/comments/22xtrq/eli5_fibonacci_retracements/)), r/Daytrading ([capitulation](https://www.reddit.com/r/Daytrading/comments/v886ux/capitulation/), [volume](https://www.reddit.com/r/Daytrading/comments/1n5joho/how_exactly_does_anyone_make_sense_of_volume/), [higher timeframes](https://www.reddit.com/r/Daytrading/comments/1n7i08g/why_do_so_many_traders_neglect_higher_time_frames/)), r/Trading ([Fibonacci](https://www.reddit.com/r/Trading/comments/1jk8e9c/how_to_use_fibonacci/)); [Binance Academy trend lines](https://www.binance.com/en/academy/articles/trend-lines-explained), [IBKR Campus climaxes](https://www.interactivebrokers.com/campus/traders-insight/securities/technical-analysis/reversal-bar-patterns-part-3-buying-and-selling-climaxes/), [LuxAlgo fan principle](https://www.luxalgo.com/library/concept/fan-principle/).

### DexScreener paper-fleet API allowlist — added 2026-12-06 6:38 PM MST (America/Denver), Lead Brain decision 6:35 PM, Crypto Backtester

Appended because this file is add-only. Paper only. No market-data use in this filing except one connectivity test noted in the fleet note after it runs. No Firecrawl. No trades.

- **Decision:** (Dec 6, 2026 6:35 PM, Lead Brain) allowed: keyless public API, ≤60 req/min, per terms check 519e9b4f; website scraping off.
- **Terms check:** [2026-12-06-dexscreener-terms-check.md](2026-12-06-dexscreener-terms-check.md) sha256 `519e9b4ff45b810f82f738ec04275087ff1df9519bd402c084961ea2e78b63d8` (OK-with-limits / PASS WITH CONDITIONS). Official terms: [API Terms of Use](https://docs.dexscreener.com/api/api-terms-and-conditions) (last updated August 18, 2023) and [website Terms](https://docs.dexscreener.com/privacy/terms-and-conditions) (last updated April 26, 2025).
- **Fleet:** exact host `api.dexscreener.com` added to `ALLOWED_HOSTS_EXACT` in `backtests/paper-fleet/fleet/config.py`; throttle 1.05 s; website hosts stay refused. Note: [../backtests/paper-fleet/notes/2026-12-06-1835-DEXSCREENER-API-ALLOWLIST.md](../backtests/paper-fleet/notes/2026-12-06-1835-DEXSCREENER-API-ALLOWLIST.md). Logged in decisions.md at 18:35 MST.

### Official state-availability pages re-read — 2026-12-06 18:37 MST (America/Denver), Crypto Backtester, for Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM)
Appended because this file is add-only. Snapshots (html, headers, text extracts) and sha256 values: [2026-12-06-jurisdiction-venue-pages/](2026-12-06-jurisdiction-venue-pages/) (FETCH-LOG.md and SHA256SUMS.txt). curl only; no Firecrawl. Findings in FETCH-LOG.md. URLs and fetch dates:

- Kraken: https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states — fetched 2026-12-06 18:37:03 MST, HTTP 200, html sha256 prefix 2e8bbc1aae04.
- Binance.US: https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions — fetched 2026-12-06 18:37:03 MST, HTTP 200, page stamp November 4, 2026, html sha256 prefix 0db13e7878c5.
- Gemini: https://www.gemini.com/areas-of-availability/jurisdiction-us — fetched 2026-12-06 18:37:03 MST, HTTP 200, html sha256 prefix 4be4fc0619ea.
- Fidelity Crypto: https://www.fidelity.com/crypto/help/account-basics/availability-by-state — fetched 2026-12-06 18:37:03 MST, HTTP 200, html sha256 prefix 58ab90b8be5c.
- Coinbase licenses: https://www.coinbase.com/legal/licenses — fetched 2026-12-06 18:37:03 MST, HTTP 200, html sha256 prefix 4afbba56248e (no "the Owner's jurisdiction" in the saved HTML).
- Coinbase US user agreement: https://www.coinbase.com/legal/user_agreement/united_states — fetched 2026-12-06 18:37:13 MST, HTTP 200, html sha256 prefix c063d801ade9 (no "the Owner's jurisdiction" in the saved HTML).
- OKX US: https://www.okx.com/en-us/help/us-licenses — fetched 2026-12-06 18:37:03 MST, HTTP 200, html sha256 prefix cda57db76f53.
- Bitstamp USA: https://www.bitstamp.net/legal/usa-inc/ — fetched 2026-12-06 18:37:03 MST and again 18:37:13 MST; HTTP 200 but Incapsula challenge (212-byte body), html sha256 prefix d02032286070. WebFetch also got a browser check. NEEDS_BROWSER.
- Crypto.com App states: https://help.crypto.com/en/articles/2692288-in-which-u-s-states-the-crypto-com-app-is-available — fetched 2026-12-06 18:37:13 MST, HTTP 200, page date September 15, 2025, html sha256 prefix fc95d3890464.
- Crypto.com available markets: https://help.crypto.com/en/articles/1341655 — fetched 2026-12-06 18:37:13 MST, HTTP 200 (301 then 200), html sha256 prefix 50c6e11edc53.
- Crypto.com App geo-restrictions: https://help.crypto.com/en/articles/5792178 — fetched 2026-12-06 18:37:13 MST, HTTP 200 (301 then 200), html sha256 prefix f243fa980467.
- Crypto.com Web: https://help.crypto.com/en/articles/9805276-where-is-crypto-com-web-available — fetched 2026-12-06 18:37:13 MST, HTTP 200, page date May 20, 2025, html sha256 prefix d83946805b47.
- Crypto.com Exchange supported-countries: https://crypto.com/exchange/supported-countries — fetched 2026-12-06 18:37:13 MST, HTTP 200, JavaScript shell with no state list, html sha256 prefix f0cfacce980f.
