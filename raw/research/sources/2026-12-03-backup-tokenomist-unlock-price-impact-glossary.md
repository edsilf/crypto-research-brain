# Unlock Price Impact

Unlock price impact is the measured price behaviour around a token unlock across three windows: the drift before the date, the reaction on the day, and the path after it. It regularly diverges from the size of the release, because a published schedule lets the market position before any token moves.

TradFi parallel: Like an IPO lockup expiration, where the date is known long in advance and the only question is when the stock reprices. The parallel is loose: the equity literature finds small effects concentrated around the expiry rather than spread over the weeks before it.

#### Key Takeaways

- 01

Most of the move lands early, on the study's descriptive readings: the one month pre-event median is -14.7% (p < 0.001, n=164) and the two week median is -9.1%

- 02

Because vesting calendars are public, the main risk window is the month before the unlock rather than the day itself

- 03

The effect is conditional, not uniform: against matched peers, established tokens sit near -2.57% and not significantly (p=0.42), while newly listed ones sit near -16.02%

- 04

Unlock size relative to a thin float drives the drop, not whether the tokens go to insiders or to the community

- 05

Crowded positioning can invert the expected outcome, as when negative funding around a TRUMP unlock resolved in a short squeeze


#### How It Works

Most of the move lands before the date. In Tokenomist's study of unlock events, the one month pre-event median is -14.7% (p < 0.001, n=164) and the two week pre-event median is -9.1%. Both are descriptive readings rather than controlled ones, so they record what happened around unlocks without separating the unlock from the market, and the study flags its findings as correlational rather than causal. Vesting calendars are public, that being the entire point of publishing one, so in an efficient market the price adjusts to known future supply in advance and the dreaded unlock-day dump is usually already in the price. The practical consequence for a holder is that the main risk window is the month before the unlock, not the unlock day.

That is also why the single headline number for unlock impact misleads. The raw one month median across 236 tracked events is -16.26% relative to Bitcoin, and 72.5% of events closed lower a month later, but most of that belongs to the broad market and to the kind of token that schedules large unlocks, not to the unlock itself. Measured against matched non-unlocking peers the effect splits in two: close to nothing for established tokens, at a median of -2.57% that is not statistically significant (p=0.42), and a real hit for newly listed ones, at a median of -16.02%. One of the study's own controls returned a null result too, at -1.07% with p=0.47. The variable carrying the effect is unlock size relative to a thin float, not whether the recipient is labelled an insider. Of the early-stage events that hold the entire controlled effect, most were large relative to market cap and most were non-insider allocations.

The window after the date is where divergence is most visible, and the sign is not fixed. With Bitcoin's influence removed, SAND fell roughly 9% in the five days before one unlock and roughly another 14% in the ten days after, a case where the release compounded the move rather than clearing it. ApeCoin ran the opposite pattern across its monthly cliff unlocks: price movement around the events was predominantly positive, with a size-weighted gain of about 16% in the 15 days before the cliff. Same mechanic, opposite sign, which is why impact has to be measured per token against a benchmark rather than inferred from the release size.

Positioning is the third thing that can invert the outcome. Anticipation of large TRUMP unlocks pushed traders into short positions and drove funding rates deeply negative, and when a demand catalyst arrived instead of the expected selling, the crowded short side was squeezed and price rose through a supply increase of more than 20%. The same token had already fallen more than 80% from its peak before any major unlock, repricing without the supply event at all. Both cases point the same way: unlock price impact is a measurement, taken against a benchmark and a peer set over a stated window, not a property you can read off the size of the release.

#### Real World Examples

The pre-event drift across 164 unlocks

The one month pre-event median is -14.7% (p < 0.001, n=164) and the two week median is -9.1%. These are descriptive, uncontrolled readings: the unlock date is typically the midpoint of a longer downward trend rather than its starting point, which is consistent with a public schedule being priced in but does not isolate the unlock as the cause.

ApeCoin: the run-up that precedes the cliff

[View →](https://tokenomist.ai/apecoin)

Across ApeCoin's monthly cliff unlocks since TGE, price movement around the events was predominantly positive, showing a size-weighted gain of roughly 16% in the 15 days before the cliff, with a maximum upside of 97% and a maximum downside of 23% despite bearish market conditions. Size showed only a weak correlation with the move at the 15 and 7 day marks.

The Sandbox: impact split across both sides of the date

[View →](https://tokenomist.ai/the-sandbox)

Stripping out BTC price influence, SAND declined roughly 9% in the five days leading into an unlock and roughly another 14% in the ten days after it, a cumulative move of about 23% around the event. On-chain claim data showed 93.87% of the released tokens were claimed, so the supply genuinely reached holders rather than sitting idle.

TRUMP: the squeeze that inverted the trade

[View →](https://tokenomist.ai/official-trump)

Anticipation of massive unlocks pushed traders into shorts and funding rates deeply negative. A demand catalyst then arrived, the newly vested supply was absorbed by buyers, and a short squeeze forced covering and drove price higher through a supply increase of over 20%. A rare case where the expected direction reversed entirely.

New token versus established token

The same matched-peer test that produces a mild -4.85% median overall resolves into roughly nothing for established tokens (-2.57%, p=0.42, so not significant) and a substantial hit for newly listed ones (-16.02%). A uniform figure overstates the risk for mature, liquid tokens and understates it badly for new ones.

#### Frequently Asked Questions

If the drop happens before the date, is there anything left to trade on unlock day?

Usually very little, especially on established tokens where the controlled effect is close to zero and not statistically significant. An unlock calendar is highly public, and a public signal gets crowded out as more traders act on it, so any edge decays. The study covering this data spans a single market cycle and cannot settle whether a tradeable edge survives at all once borrowing cost, timing and position sizing are accounted for. Treat the drift as a risk window to manage rather than a signal to trade.

Why do some tokens rise through an unlock?

Because supply is only one side of the equation. ApeCoin's monthly cliffs were predominantly followed by positive price movement, and TRUMP rose through a supply increase of more than 20% when a demand catalyst arrived and squeezed a crowded short. Newly vested supply that meets equivalent demand is absorbed without a decline. The unlock sets how much has to be absorbed; the demand and liquidity around it decide the outcome.

How do I measure unlock price impact properly?

Measure it relative to a benchmark, over a stated window, against a peer set. Roughly half the variance in crypto returns comes from a single market factor that Bitcoin loads heavily on, so a raw move around an unlock is mostly the market. Subtracting the benchmark isolates the token-specific part, and comparing against similar non-unlocking tokens removes the rest. On Tokenomist, the WenUnlocks chart plots a token's release schedule alongside its price and BTC or ETH, which is the same comparison done visually.

Do insider unlocks hit harder than community unlocks?

The data says no. Among the early-stage events that carry the controlled effect, most were large relative to market cap and most were non-insider allocations. Across large unlocks generally, non-insider tranches fell considerably further than insider ones. The predictive variable is unlock value against circulating market cap on a thin float, so flagging risk by insider status is the wrong filter.

How does this differ from supply pressure?

Supply pressure is the mechanism: new supply arriving in the order book and pushing price down along the demand curve. It says nothing about when the effect lands. Unlock price impact is the measurement of when and how much, and the answer is often weeks before the date rather than on it. You need both: the mechanism explains why size relative to liquidity matters, the measurement tells you which window actually carried the move.

#### Related Terms

[supply pressure](https://tokenomist.ai/learn/glossary-term/supply-pressure) [supply overhang](https://tokenomist.ai/learn/glossary-term/supply-overhang) [cliff unlock](https://tokenomist.ai/learn/glossary-term/cliff-unlock) [absorption capacity](https://tokenomist.ai/learn/glossary-term/absorption-capacity) [unlock calendar](https://tokenomist.ai/learn/glossary-term/unlock-calendar) [float percentage](https://tokenomist.ai/learn/glossary-term/float-percentage)

#### Track on Tokenomist

[WenUnlocks Chart](https://tokenomist.ai/wenunlocks) [Emission Screener](https://tokenomist.ai/emission/screener) [Overview Dashboard](https://tokenomist.ai/overview)

Supply-side analysis for educational purposes. Not financial advice. Verify assumption and precision labels on the relevant token page.

[![Tokenomist](https://imgproxy.tokenomist.ai/_/f:webp/rt:fill/w:48/plain/https://space.tokenomist.ai/assets/logo/tokenomist/logo.webp)](https://tokenomist.ai/overview)

Tokenomist.ai provides a complete solution for supply-side tokenomics data. Analyze future token emissions, track vesting schedules, and compare standardized tokenomics and allocation across projects to gain actionable insights

Product

[Tokenomist Pro](https://tokenomist.ai/pricing) [Tokenomist API](https://enterprise.tokenomist.ai/) [Research](https://tokenomist.ai/research) [Data Service & Consulting](mailto:[email redacted]) [Resource Library](https://docs.tokenomist.ai/) [API Integration](https://tokenomist.ai/pricing?plan=api-plan) [Self Listing](https://listing.tokenomist.ai/v2)

Company

[Daosurv.com](http://daosurv.com/) [Terms of Service](https://tokenomist.ai/terms) [Privacy Policy](https://tokenomist.ai/privacy)Cookie settings

Social

[Twitter](https://x.com/Tokenomist_ai) [Community](https://telegram.me/daosurv) [Announcement](https://telegram.me/Tokenomist_Announce)

Contact Us

[Contact Us](mailto:[email redacted]) [Listing Request](mailto:[email redacted])Feedback & Token Request [Career](mailto:[email redacted])

© 2026 DaoSurv Pte. Ltd. All Rights Reserved.

[Terms of Service](https://tokenomist.ai/terms)

[Privacy Policy](https://tokenomist.ai/privacy)

[Overview](https://tokenomist.ai/?sort-key=upcomingEvent.dateUnix&sort-direction=asc&page-size=25&watchlist=false)[Watchlist & Alert](https://tokenomist.ai/alerts)[Research](https://tokenomist.ai/research)

Cookies on Tokenomist

We use cookies to sign you in and keep the site secure. By accepting, you agree to our [Terms](https://tokenomist.ai/terms) and [Privacy Policy](https://tokenomist.ai/privacy).

Analytics and marketing cookies

Optional

Helps us improve the site and measure our ads.

Accept cookies & Terms