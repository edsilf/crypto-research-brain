[Skip to content](https://cryptoquant.com/blog/6b045e2925900016f066580b-Coinbase-Premium-Index-Explained-How-to-Read-US-Spot-Demand-for-Bitcoin#main-content)

The [Coinbase Premium Index](https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index) is the percent gap between Bitcoin's price on Coinbase and its price on Binance. It has been positive on 60.7% of days since 2020, and the sign alone has not predicted returns. The readings that carried an edge were rarer: two-sigma spikes, flips after long streaks, and deep discounts in a downtrend.

![Coinbase Premium Index, 14-day average (bars), against the BTC price (black), January 2020 to November 22, 2026. The premium was negative on 286 of 326 days in 2026. Source: CryptoQuant.](https://bucket.cryptoquant.com/blog/eysad3_0428ad282f8906e193f8ae3cc070a92430ff62cf4d3155ec6c491f341b012d8a.png)

Coinbase Premium Index, 14-day average (bars), against the BTC price (black), January 2020 to November 22, 2026. The premium was negative on 286 of 326 days in 2026. Source: CryptoQuant.

## The Coinbase Premium Index, explained

Coinbase quotes Bitcoin in US dollars. Binance quotes it in USDT. The index measures how far the first price sits above or below the second:

Coinbase Premium Gap = Coinbase BTC/USD − Binance BTC/USDT

Coinbase Premium Index = Coinbase Premium Gap ÷ Binance BTC/USDT × 100

On November 22, 2026, Coinbase traded $108.07 below Binance, an index reading of −0.1764%. CryptoQuant reads a value above zero as US buying pressure and a value below zero as US selling pressure. The [Coinbase premium user guide](https://userguide.cryptoquant.com/cryptoquant-metrics/fund-premium/coinbase-premium) covers the definition.

The numbers are small. Between January 1, 2020 and November 22, 2026, the median daily reading was +0.0133%, and 81.8% of days sat within ±0.1%. Flow metrics show coins moving, as in our playbook on [when Bitcoin exchange inflows matter](https://cryptoquant.com/blog/6afe506827da9460d2ae9545-Exchange-Netflow-When-Bitcoin-Inflows-Actually-Matter). The premium shows where buyers are paying up.

## What the backtest shows

The test uses 2,518 daily readings and the BTC price from January 1, 2020 to November 22, 2026. A two-sigma reading is more than two standard deviations from the index's mean of the previous 365 days. On November 22, 2026, those lines sat at +0.0589% and −0.1844%, about +$36 and −$113. Readings within seven days of each other count once. A flip is the first day on the other side of zero after at least 14 straight days. Returns run from the day's close.

| Setup | Days or events | 7-day median | 30-day median | Up after 30 days | 90-day median |
| --- | --- | --- | --- | --- | --- |
| All days (baseline) | 2,518 | +0.4% | +1.8% | 55% | +7.1% |
| Premium positive, every day | 1,529 | +0.7% | +1.6% | 54% | +7.4% |
| Premium negative, every day | 989 | −0.1% | +2.1% | 57% | +5.7% |
| Above +2 sigma | 15 | +2.0% | +9.5% | 73% | +8.7% |
| Below −2 sigma | 29 | −0.7% | −2.0% | 48% | −5.5% |
| Below −2 sigma, price under its 200-day average | 20 | −0.5% | −6.3% | 42% | −14.1% |
| Below −2 sigma, price above its 200-day average | 9 | −0.9% | +4.7% | 62% | +7.9% |
| Flip to positive after 14+ negative days | 18 | +0.7% | +4.5% | 61% | +7.3% |
| Flip to negative after 14+ positive days | 31 | −1.6% | −1.9% | 45% | −0.8% |

The daily sign carries no edge. The 30-day median was +1.6% after positive days and +2.1% after negative days, against +1.8% for all days. The extremes separated.

Every signal row has fewer than 35 events, so treat them as tendencies, not rules. The row above the 200-day average has nine events, too few to lean on. Two of the 29 readings below −2 sigma, on October 26 and November 20, 2026, do not have a 30-day outcome yet.

![Median 30-day BTC return after Coinbase premium signals, January 2020 to November 22, 2026: +9.5% after readings above +2 sigma and −6.3% after readings below −2 sigma with price under its 200-day average, against +1.8% for all days. Source: CryptoQuant.](https://bucket.cryptoquant.com/blog/81sdnyXT_a7a969e75b30994ecabf9739b528b06be20abd13cb645ba991f84aae41dbef20.png)

Median 30-day BTC return after Coinbase premium signals, January 2020 to November 22, 2026: +9.5% after readings above +2 sigma and −6.3% after readings below −2 sigma with price under its 200-day average, against +1.8% for all days. Source: CryptoQuant.

## How to read the Coinbase premium

### 1\. Read the streak, not the day

Since 2020 the median negative run has lasted one day. A single day above or below zero is noise.

Longer windows carry more. In the 52 full months with a positive average premium, BTC's median monthly return was +6.35%. In the 30 months with a negative average, it was −3.85%. That is mostly a same-month relationship. The correlation between a month's average premium and the next month's return was 0.159.

The yearly view matches. The premium was positive on 88.5% of days in 2021 and on 12.3% of days in 2026 through November 22, with BTC down 31% for the year. The exception is 2024. The premium was positive on 51.9% of days, its average was −0.0002%, and BTC gained 111%.

![Share of days with a positive Coinbase premium by year, 2020 to November 22, 2026: 88.5% in 2021, 60.5% in 2022 and 12.3% in 2026. Source: CryptoQuant.](https://bucket.cryptoquant.com/blog/8iHDAM_5ce36953a5c9639c98418333c95362656a29a696b9b4510754f6dd3d24057ccd.png)

Share of days with a positive Coinbase premium by year, 2020 to November 22, 2026: 88.5% in 2021, 60.5% in 2022 and 12.3% in 2026. Source: CryptoQuant.

### 2\. Treat a two-sigma spike as the strongest reading

Fifteen readings since 2020 were more than two standard deviations above the trailing-year mean. BTC was higher 30 days later after 11 of them. On January 28, 2021, the index hit +0.372% with BTC at $33,432, and BTC was 38.1% higher 30 days later.

The edge has thinned. The nine events from 2020 to 2023 had a median 30-day return of +18.5%. The six since 2024 had a median of +0.5%, and three of them were lower. The most recent, +0.1825% on October 10, 2025 at $112,941, was followed by −7.3% in 30 days and −19.4% in 90. The same day saw the largest open interest flush on record, covered in our playbook on [funding rates and open interest](https://cryptoquant.com/blog/6b00240125900016f06619dd-Bitcoin-Funding-Rates-and-Open-Interest-How-to-Read-a-Leverage-Flush).

### 3\. Watch the first negative day after a long positive stretch

The premium turned negative after at least 14 straight positive days 31 times. BTC's median return was −1.6% over the next 7 days and −1.9% over 30 days, against +0.4% and +1.8% for all days. On October 26, 2025, it turned negative after 48 positive days at $114,546, and BTC was 23.8% lower 30 days later.

The edge is modest. BTC was higher after 30 days in 14 of the 31 cases. The mirror signal, a flip to positive after 14 or more negative days, had a median of +4.5% in 30 days across 18 events, but only half were higher after 7 days.

### 4\. Check the trend before reading a deep discount

A premium below −2 sigma is not a contrarian buy signal by itself. With price under its 200-day average, the median 30-day return was −6.3% and the 90-day median was −14.1%. On January 28, 2026, the index read −0.1541% with BTC at $89,164, under a 200-day average of $104,710. BTC fell 18.1% in 7 days and 26.1% in 30.

Above the 200-day average, the same reading has tended to mark a dip that recovered. On October 25, 2024, the index read −0.2006% with BTC at $66,572, above its 200-day average of $63,291. BTC was 47.2% higher 30 days later.

## When the Coinbase premium misleads

Stablecoin stress. The index compares a dollar pair with a USDT pair, so a move in stablecoin prices shifts it without any change in demand. From March 10 to 13, 2023, the index printed +0.394%, +0.8057%, +1.0091% and +0.4417%. USDC closed at $0.954 on March 11 in CryptoQuant's stablecoin price data.

A long positive streak into a top. The premium was positive for 43 straight days from November 15 to December 27, 2021. BTC fell from $63,596 to $50,718 over that run, a decline of 20.2%.

A flip that fades. On January 5, 2026, the premium turned positive after 22 negative days, at +0.011% with BTC at $93,831. It was negative again the next day, and BTC was 22.2% lower 30 days later.

Two venues only. The index does not measure ETF flows or other exchanges, so pair it with [Bitcoin ETF demand growth](https://cryptoquant.com/asset/btc/chart/demand/etf-demand-growth-30-day).

## A five-step checklist

1.

Count the streak on the current side of zero.

2.

Compare the reading with two standard deviations of its past 365 days, not a fixed level.

3.

Smooth it with a 14-day or 30-day average.

4.

Check price against its 200-day average before reading a deep discount.

5.

Cross-check [exchange netflow](https://cryptoquant.com/asset/btc/chart/exchange-flows/exchange-netflow-total), [funding rates](https://cryptoquant.com/asset/btc/chart/derivatives/funding-rates) and the [taker buy sell ratio](https://cryptoquant.com/asset/btc/chart/derivatives/taker-buy-sell-ratio), and rule out a stablecoin move.

## What the Coinbase premium is saying now

As of November 22, 2026, the index reads −0.1764% with BTC at $61,164. The premium has been negative for 79 straight days, since September 5, and on 197 of the last 201 days. Its 30-day average of −0.1476% is the lowest in the sample.

On November 20, the index printed −0.2316%, below the −2 sigma line, with price under its 200-day average of $72,541. That setup has the weakest record in the table, but it is not a certainty. The same setup on February 5, 2026, at −0.1889% and $62,809, was followed by +7.1% in 30 days and +29.7% in 90.

One positive day would not change the read. A positive print on August 26, 2026 ended a 112-day negative run, and the premium was negative again by August 28. A 14-day average back above zero, from −0.131% now, would be the first sign of a shift. Our post on [how deep the Bitcoin dip is](https://cryptoquant.com/blog/6b0033dc69f4771eacc5f395-How-Deep-Is-the-Bitcoin-Dip-What-On-Chain-Data-Says) covers the wider on-chain picture.

![Daily Coinbase Premium Index (bars) against the BTC price, January 2025 to November 22, 2026. The index has been negative for 79 straight days, with a reading of −0.18% and a gap of −$108 on November 22. Source: CryptoQuant.](https://bucket.cryptoquant.com/blog/rZBSdD_7a7d55f089c820a97478beda809cbd9abd56c919dd5a7b199b3328894afa859f.png)

Daily Coinbase Premium Index (bars) against the BTC price, January 2025 to November 22, 2026. The index has been negative for 79 straight days, with a reading of −0.18% and a gap of −$108 on November 22. Source: CryptoQuant.

## Track it live

Paired chart: [Bitcoin Coinbase Premium Index chart](https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index)

Related charts: [Bitcoin ETF demand growth](https://cryptoquant.com/asset/btc/chart/demand/etf-demand-growth-30-day), [Bitcoin exchange netflow](https://cryptoquant.com/asset/btc/chart/exchange-flows/exchange-netflow-total), [Bitcoin funding rates](https://cryptoquant.com/asset/btc/chart/derivatives/funding-rates), [Bitcoin taker buy sell ratio](https://cryptoquant.com/asset/btc/chart/derivatives/taker-buy-sell-ratio)

API: /v1/btc/market-data/coinbase-premium-index returns the index and the gap through the [CryptoQuant API](https://cryptoquant.com/apis)

MCP: pull the same series into your agent with [CryptoQuant MCP](https://cryptoquant.com/mcp)

[Start free on CryptoQuant](https://cryptoquant.com/asset/btc/summary)

## FAQ

### What is the Coinbase Premium Index?

The Coinbase Premium Index is the percent difference between the BTC/USD price on Coinbase and the BTC/USDT price on Binance. A value above zero means Bitcoin costs more on Coinbase, which CryptoQuant reads as US buying pressure. The [live Coinbase Premium Index chart](https://cryptoquant.com/asset/btc/chart/market-data/coinbase-premium-index) shows it by day, hour and minute.

### What does a negative Coinbase premium mean?

A negative premium means Bitcoin trades at a discount on Coinbase relative to Binance, which points to selling pressure from US spot traders. One negative day says little, because the sign changes often. Deep discounts while price is under its 200-day average have had the weakest forward returns in CryptoQuant's backtest.

### Is a positive Coinbase premium bullish?

Not by itself. The premium is positive on most days, and returns after positive days have been close to the average for all days. The stronger readings are spikes that are unusually high against the past year, best read with [funding rates and open interest](https://cryptoquant.com/blog/6b00240125900016f06619dd-Bitcoin-Funding-Rates-and-Open-Interest-How-to-Read-a-Leverage-Flush) for leverage context.

### What is the difference between the Coinbase Premium Index and the Coinbase Premium Gap?

The gap is the dollar difference between the Coinbase and Binance prices. The index divides that gap by the Binance price. Use the index to compare across years, because the same dollar gap is a smaller percentage at a higher Bitcoin price.

### Why does the Coinbase premium move when demand has not changed?

The index compares a US dollar pair with a USDT pair, so a move in stablecoin prices shifts it without any change in buying. Check [exchange netflow](https://cryptoquant.com/blog/6afe506827da9460d2ae9545-Exchange-Netflow-When-Bitcoin-Inflows-Actually-Matter) before reading a spike as demand.

### Keep reading

[Exchange Netflow: When Bitcoin Inflows Actually Matter](https://cryptoquant.com/blog/6afe506827da9460d2ae9545-Exchange-Netflow-When-Bitcoin-Inflows-Actually-Matter)

[Bitcoin Funding Rates and Open Interest: How to Read a Leverage Flush](https://cryptoquant.com/blog/6b00240125900016f06619dd-Bitcoin-Funding-Rates-and-Open-Interest-How-to-Read-a-Leverage-Flush)

[How to Read Bitcoin Exchange Reserve](https://cryptoquant.com/blog/6afe504a27da9460d2ae9544-How-to-Read-Bitcoin-Exchange-Reserve)

## Cookie Consent

By continuing to browse or by clicking ‘Accept’, you agree to the storing of cookies on your device to enhance your site experience and for analytical purposes. To learn more about how we use the cookies, please see our [Privacy Policy](https://cryptoquant.com/privacy-policy).

Accept