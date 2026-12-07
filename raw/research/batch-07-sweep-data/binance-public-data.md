[Skip to content](https://github.com/binance/binance-public-data#start-of-content)

You signed in with another tab or window. [Reload](https://github.com/binance/binance-public-data) to refresh your session.You signed out in another tab or window. [Reload](https://github.com/binance/binance-public-data) to refresh your session.You switched accounts on another tab or window. [Reload](https://github.com/binance/binance-public-data) to refresh your session.Dismiss alert

{{ message }}

master

[**1** Branch](https://github.com/binance/binance-public-data/branches) [**0** Tags](https://github.com/binance/binance-public-data/tags)

[Go to Branches page](https://github.com/binance/binance-public-data/branches)[Go to Tags page](https://github.com/binance/binance-public-data/tags)

Go to file

Code

Open more actions menu

## Latest commit

[![alplabin](https://avatars.githubusercontent.com/u/122352306?v=4&size=40)](https://github.com/alplabin)[alplabin](https://github.com/binance/binance-public-data/commits?author=alplabin)

[Merge](https://github.com/binance/binance-public-data/commit/d571690eb66760763b0bd6e27e8cd35603c7e244) [#441](https://github.com/binance/binance-public-data/pull/441)

2 months agoOct 16, 2026

[d571690](https://github.com/binance/binance-public-data/commit/d571690eb66760763b0bd6e27e8cd35603c7e244) · 2 months agoOct 16, 2026

## History

[73 Commits](https://github.com/binance/binance-public-data/commits/master/)

Open commit details

[View commit history for this file.](https://github.com/binance/binance-public-data/commits/master/) 73 Commits

## Folders and files

| Name | Name | Last commit message | Last commit date |
| --- | --- | --- | --- |
| [python](https://github.com/binance/binance-public-data/tree/master/python "python") | [python](https://github.com/binance/binance-public-data/tree/master/python "python") | [Merge](https://github.com/binance/binance-public-data/commit/d571690eb66760763b0bd6e27e8cd35603c7e244 "Merge #441") [#441](https://github.com/binance/binance-public-data/pull/441) | 2 months agoOct 16, 2026 |
| [shell](https://github.com/binance/binance-public-data/tree/master/shell "shell") | [shell](https://github.com/binance/binance-public-data/tree/master/shell "shell") | [Microsecond update](https://github.com/binance/binance-public-data/commit/de6bdec7520bcae888d66c362257f120dfc9d65b "Microsecond update") | 2 years agoJan 9, 2025 |
| [updates](https://github.com/binance/binance-public-data/tree/master/updates "updates") | [updates](https://github.com/binance/binance-public-data/tree/master/updates "updates") | [update aggTrade update (](https://github.com/binance/binance-public-data/commit/0a86e822fedfa01a1480613f802e4aa144f9e4f5 "update aggTrade update (#188)") [#188](https://github.com/binance/binance-public-data/pull/188) [)](https://github.com/binance/binance-public-data/commit/0a86e822fedfa01a1480613f802e4aa144f9e4f5 "update aggTrade update (#188)") | 4 years agoOct 5, 2022 |
| [.gitignore](https://github.com/binance/binance-public-data/blob/master/.gitignore ".gitignore") | [.gitignore](https://github.com/binance/binance-public-data/blob/master/.gitignore ".gitignore") | [Kline data update (](https://github.com/binance/binance-public-data/commit/d246b9785575078d02730d02240bf99d9f36feec "Kline data update (#174)  Co-authored-by: Alexander Tanti <[email redacted]>") [#174](https://github.com/binance/binance-public-data/pull/174) [)](https://github.com/binance/binance-public-data/commit/d246b9785575078d02730d02240bf99d9f36feec "Kline data update (#174)  Co-authored-by: Alexander Tanti <[email redacted]>") | 4 years agoAug 9, 2022 |
| [README.md](https://github.com/binance/binance-public-data/blob/master/README.md "README.md") | [README.md](https://github.com/binance/binance-public-data/blob/master/README.md "README.md") | [Add Terms and conditions file](https://github.com/binance/binance-public-data/commit/bd110bb04caad6ad964a0098809f18343b1e104b "Add Terms and conditions file") | 3 months agoSep 30, 2026 |
| [TERMS\_AND\_CONDITIONS.md](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md "TERMS_AND_CONDITIONS.md") | [TERMS\_AND\_CONDITIONS.md](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md "TERMS_AND_CONDITIONS.md") | [Update Terms and condition syntax](https://github.com/binance/binance-public-data/commit/d3357a5c33bac92b60f2afb7f28a63991f099bcd "Update Terms and condition syntax") | 2 months agoOct 16, 2026 |
| View all files |

## Repository files navigation

# Binance Public Data

[Permalink: Binance Public Data](https://github.com/binance/binance-public-data#binance-public-data)

The website [Binance Data Collection](https://data.binance.vision/) offers easy access for anyone to download Binance's public market data, which is aggregated into `daily` or `monthly` files.

All symbols are supported, with new `daily` data becoming available the next day and new `monthly` data at the first monday of the month.

## Data Information

[Permalink: Data Information](https://github.com/binance/binance-public-data#data-information)

### SPOT

[Permalink: SPOT](https://github.com/binance/binance-public-data#spot)

**Note**: The timestamp for SPOT Data from January 1st 2025 onwards will be in microseconds.

#### AggTrades

[Permalink: AggTrades](https://github.com/binance/binance-public-data#aggtrades)

The `aggTrades` files' data is obtained from `/api/v3/aggTrades` API endpoint:

| Aggregate tradeId | Price | Quantity | First tradeId | Last tradeId | Timestamp | Was the buyer the maker | Was the trade the best price match |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.20000000 | 50.00000000 | 0 | 0 | 1735689600010866 | False | True |

#### Klines

[Permalink: Klines](https://github.com/binance/binance-public-data#klines)

The `klines` files' data is obtained from `/api/v3/klines` API endpoint:

| Open time | Open | High | Low | Close | Volume | Close time | Quote asset volume | Number of trades | Taker buy base asset volume | Taker buy quote asset volume | Ignore |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1735689600000000 | 4.15070000 | 4.15870000 | 4.15060000 | 4.15540000 | 539.23000000 | 1735693199999999 | 2240.39860900 | 13 | 401.82000000 | 1669.98121300 | 0 |

All kline intervals are supported:

- `1s`, `1m`, `3m`, `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `8h`, `12h`, `1d`, `3d`, `1w`, `1mo`.
- `1mo` is used instead of `1M` to supprt non-case sensitive file systems.

#### Trades

[Permalink: Trades](https://github.com/binance/binance-public-data#trades)

The `trades` files' data is obtained from `/api/v3/historicalTrades` API endpoint:

| trade Id | price | qty | quoteQty | time | isBuyerMaker | isBestMatch |
| --- | --- | --- | --- | --- | --- | --- |
| 51175358 | 17.80180000 | 5.69000000 | 101.29224200 | 1735689600010866 | True | True |

### FUTURES

[Permalink: FUTURES](https://github.com/binance/binance-public-data#futures)

- USD-M Futures
- COIN-M Futures

#### AggTrades

[Permalink: AggTrades](https://github.com/binance/binance-public-data#aggtrades-1)

The `aggTrades` files' data is the same as that from `/fapi/v1/aggTrades` or `/dapi/v1/aggTrades` API endpoints:

| Aggregate tradeId | Price | Quantity | First tradeId | Last tradeId | Timestamp | Was the buyer the maker |
| --- | --- | --- | --- | --- | --- | --- |
| 26129 | 0.01633102 | 4.70443515 | 27781 | 27781 | 1498793709153 | true |

#### Klines

[Permalink: Klines](https://github.com/binance/binance-public-data#klines-1)

USD-M Futures `klines` files' data is from `/fapi/v1/klines` API endpoint:

| Open time | Open | High | Low | Close | Volume | Close time | Quote asset volume | Number of trades | Taker buy base asset volume | Taker buy quote asset volume | Ignore |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1499040000000 | 0.01634790 | 0.80000000 | 0.01575800 | 0.01577100 | 148976.11427815 | 1499644799999 | 2434.19055334 | 308 | 1756.87402397 | 28.46694368 | 17928899.62484339 |

COIN-M Futures `klines` files' data is from `/dapi/v1/klines` API endpoint:

| Open time | Open | High | Low | Close | Volume | Close time | Base asset volume | Number of trades | Taker buy volume | Taker buy base asset volume | Ignore |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1591258320000 | 9640.7 | 9642.4 | 9640.6 | 9642.0 | 206 | 1591258379999 | 2.13660389 | 48 | 119 | 1.23424865 | 0 |

#### Trades

[Permalink: Trades](https://github.com/binance/binance-public-data#trades-1)

USD-M Futures `trades` files' data is from `/fapi/v1/trades` API endpoint and save into a file with these columns:

| trade Id | price | qty | quoteQty | time | isBuyerMaker |
| --- | --- | --- | --- | --- | --- |
| 28457 | 4.00000100 | 12.00000000 | 48.00 | 1499865549590 | true |

COIN-M Futures `trades` files' data is from `/dapi/v1/trades` API endpoint and save into a file with these columns:

| trade Id | price | qty | baseQty | time | isBuyerMaker |
| --- | --- | --- | --- | --- | --- |
| 28457 | 9635.0 | 1 | 0.01037883 | 1591250192508 | true |

## How to download programatically

[Permalink: How to download programatically](https://github.com/binance/binance-public-data#how-to-download-programatically)

```
# Examples for downloading monthly Spot 1h lines for "ADABKRW" symbol.
curl -s "https://data.binance.vision/data/spot/monthly/klines/ADABKRW/1h/ADABKRW-1h-2020-08.zip" -o ADABKRW-1h-2020-08.zip
wget "https://data.binance.vision/data/spot/monthly/klines/ADABKRW/1h/ADABKRW-1h-2020-08.zip"
```

More examples are available in the form of helper scripts in both the `python` and `shell` folders of this repository for downloading from the website.
In case you want to obtain all current running symbols from Spot and Futures, you can take use of `shell/fetch-all-trading-pairs.sh` script.

## CHECKSUM

[Permalink: CHECKSUM](https://github.com/binance/binance-public-data#checksum)

Each zip file has a `.CHECKSUM` file together in the same folder to verify data integrity. The verification can be done through:

```
# Linux
sha256sum -c BNBUSDT-1m-2021-01.zip.CHECKSUM

# MacOS
shasum -a 256 -c BNBUSDT-1m-2021-01.zip.CHECKSUM
```

### Updates

[Permalink: Updates](https://github.com/binance/binance-public-data#updates)

Archived files may be updated at a later date as a result of recently discovered issues. Below is an exhaustive list of updates performed to the archive, containing the file path for reference, and CHECKSUMs of the replaced file and the replacement file:

| Date | Changelog File | Note |
| --- | --- | --- |
| 2022-08-08 | [updates/2022-08-08\_kline\_updates.zip](https://github.com/binance/binance-public-data/blob/master/updates/2022-08-08_kline_updates.zip) | Fixed inconsistent data |
| 2022-04-21 | [updates/2022-04-21\_aggregate\_trade\_updates.zip](https://github.com/binance/binance-public-data/blob/master/updates/2022-04-21_aggregate_trade_updates.zip) | Align to the [Spot aggregate trade data change](https://github.com/binance/binance-spot-api-docs/blob/master/CHANGELOG.md#2022-04-12) |

## Dataset Terms

[Permalink: Dataset Terms](https://github.com/binance/binance-public-data#dataset-terms)

For details on how this dataset may be used, please see the [`TERMS_AND_CONDITIONS`](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md) document.

## Issue/Question

[Permalink: Issue/Question](https://github.com/binance/binance-public-data#issuequestion)

Please open an issue [here](https://github.com/binance/binance-public-data/issues).

## Licence

[Permalink: Licence](https://github.com/binance/binance-public-data#licence)

MIT

## About

Details on how to get Binance public data

### Topics

[binance](https://github.com/topics/binance) [futures](https://github.com/topics/futures) [historical-data](https://github.com/topics/historical-data) [market-data](https://github.com/topics/market-data) [options](https://github.com/topics/options) [public](https://github.com/topics/public) [spot](https://github.com/topics/spot)

### Resources

[Readme](https://github.com/binance/binance-public-data#readme-ov-file)

[Activity](https://github.com/binance/binance-public-data/activity)

[Custom properties](https://github.com/binance/binance-public-data/custom-properties)

### Stars

**2.6k** stars

### Watchers

**41** watching

### Forks

[**624** forks](https://github.com/binance/binance-public-data/forks)

[Report repository](https://github.com/contact/report-content?content_url=https%3A%2F%2Fgithub.com%2Fbinance%2Fbinance-public-data&report=binance+%28user%29)

## [Releases](https://github.com/binance/binance-public-data/releases)

No releases published

## [Contributors](https://github.com/binance/binance-public-data/graphs/contributors) 27 (27)

- [![2pd](https://avatars.githubusercontent.com/u/365354?s=64&v=4)](https://github.com/2pd)
- [![chairz](https://avatars.githubusercontent.com/u/31032561?s=64&v=4)](https://github.com/chairz)
- [![alplabin](https://avatars.githubusercontent.com/u/122352306?s=64&v=4)](https://github.com/alplabin)
- [![aisling-2](https://avatars.githubusercontent.com/u/112478306?s=64&v=4)](https://github.com/aisling-2)
- [![petacz](https://avatars.githubusercontent.com/u/4623052?s=64&v=4)](https://github.com/petacz)
- [![darienhuang](https://avatars.githubusercontent.com/u/91532715?s=64&v=4)](https://github.com/darienhuang)
- [![Ninj0r](https://avatars.githubusercontent.com/u/7782576?s=64&v=4)](https://github.com/Ninj0r)
- [![tantialex](https://avatars.githubusercontent.com/u/17701918?s=64&v=4)](https://github.com/tantialex)
- [![aisling11](https://avatars.githubusercontent.com/u/19312514?s=64&v=4)](https://github.com/aisling11)
- [![0xzkzhao](https://avatars.githubusercontent.com/u/2425141?s=64&v=4)](https://github.com/0xzkzhao)
- [![ishuen](https://avatars.githubusercontent.com/u/12228644?s=64&v=4)](https://github.com/ishuen)
- [![rokups](https://avatars.githubusercontent.com/u/19151258?s=64&v=4)](https://github.com/rokups)
- [![BoogalooLi](https://avatars.githubusercontent.com/u/25627435?s=64&v=4)](https://github.com/BoogalooLi)
- [![bmedygral](https://avatars.githubusercontent.com/u/28438179?s=64&v=4)](https://github.com/bmedygral)

[\+ 13 contributors](https://github.com/binance/binance-public-data/graphs/contributors)

## Languages

- [Python91%](https://github.com/binance/binance-public-data/search?l=python)
- [Shell9%](https://github.com/binance/binance-public-data/search?l=shell)

You can’t perform that action at this time.