# PatternPlus coverage of the (e) 19-token universe (coverage measurement only)

**Data: [PatternPlus](https://pattern.plus)** — licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution required: "Show 'Data: PatternPlus' linked to https://pattern.plus wherever you show or pass on this data."

Written: 2026-12-04 08:02 MST (box clock America/Denver). Author: Crypto Researcher, Lead Brain 8 AM MST check-in block. For Overseer 3 batch review. Paper / research only. No trading outcome was computed. No funds were moved.

## Status
- Spec (e) token-unlock filter stays **REJECT / DATA-BLOCKED**. This file does not unblock it.
- PatternPlus (`pattern.plus/api/v1`) is approved for **coverage measurement only** (combined amendment `backtests/preregs/2026-12-04-veto-filter-prereg-amendment-20261203-2352-LEAD-BRAIN-DECISIONS-PATTERNPLUS-MACRO-GECKO.md`, sha256 `0eda72f797ec888aecac1d63eb25e0811a03af099eedfb2d8471c3d8478798d2`, decided by Lead Brain at 23:50 MST on 2026-12-03). It is descriptive and requires CC BY 4.0 attribution.
- Evidence class: **measured** (counts taken from one archived `tokens.json` pull). Schedule accuracy, identity of each catalog row with the Coinbase/Kraken USD pair, and any effect of unlocks on returns: **not measured**.
- Uncovered non-BTC/ETH tokens (no PatternPlus unlocks file) have unknown unlock status = no trade (F-UNKNOWN). That rule is already in force while (e) is DATA-BLOCKED.

## Universe (from the frozen (e) prereg)
Source: `backtests/preregs/2026-12-04-token-unlock-filter-prereg.md` (sha256 `00f81874f22db9719bbe288c3b2c2ace858969ce4f3547920d7355b0ac5cde71`), section 3: "Coinbase and Kraken USD pairs of the fleet CEX universe: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, UNI, AAVE, SUI, XLM, BONK, WIF, TRUMP, PEPE, intersected with pairs that also have a Kraken USD spot market at decision time." Count: 19 tokens. 17 are non-BTC/ETH.

## Terms / robots check before this pull
A terms check already existed: `references/2026-12-04-unlock-calendar-terms-check.md` (sha256 `fe9ab59cbcecb52e0bcec068d083a1fbeb0a1aee12cee13f73fa7a8ac6f83aeb`), read 2026-12-03 about 23:36–23:45 MST. Before this pull, robots.txt and the developers page were re-read. Snapshots: `raw/research/sources/patternplus/2026-12-04/`.

| URL | Fetched (America/Denver) | Fetched (UTC) | HTTP | sha256 | Note |
|---|---|---|---|---|---|
| https://pattern.plus/robots.txt | 2026-12-04 07:58:52 MST | 2026-12-04 14:58:52 UTC | 200 | `726b4003ea8b0d7fa3d08acb49e0cd51101e588b7a125b157bdb7420a3575019` | `User-agent: *`; `Disallow: /search`; `Disallow: /search?*`; `Disallow: /pricing?`; `Allow: /`. `/api/v1/` is not disallowed. Same substance as the 2026-12-03 check; sitemaps are also listed. |
| https://pattern.plus/developers | 2026-12-04 07:59:36 MST | 2026-12-04 14:59:36 UTC | 200 | `59578acea1c22af44eca2b887f05aa80d22724976c1b5891bfb0ac2bf72eea5d` | Page heading "Updated Dec 4, 2026". Still: plain JSON, no key, no sign-up, rebuilt every day; "The one rule" attribution text above; data is CC BY 4.0; "The files change once a day, around 04:00 UTC. Cache them; calling more often returns the same file." No numeric request limit is published. Footer: "data refreshed 2026-12-04 05:44 UTC". |
| https://pattern.plus/api/v1/tokens.json | 2026-12-04 08:00:00 MST | 2026-12-04 15:00:00 UTC | 200 | `545abae6f613f3a4bc9a988e873362040d3622fc8617b1ad0c3f889053aab9e8` | 562,322 bytes. File fields: `as_of` = 2026-12-04; `rebuilt` = 2026-12-04T05:44:54+00:00 (2026-12-03 22:44:54 MST); `count` = 2655; `license.name` = CC BY 4.0; `attribution.text` = "Data: PatternPlus"; `attribution.url` = https://pattern.plus. Pull was after 05:00 UTC, at least 10 seconds after the developers-page request, one try, no retry needed. |

No change that would halt the coverage pull (licence, request-limit publication, or robots.txt) was seen relative to the 2026-12-03 terms check. The PatternPlus `/terms` page and `/sources` page were not re-fetched in this block. No other PatternPlus API file was pulled (`unlocks.json`, `unlocks/{slug}.json`, `calendar.json`, predictions, calls, or anything else). Coverage of whether an unlocks file exists is the `unlocks` field on each `tokens.json` row: a URL, or `null`. The developers page states that `unlocks/{slug}.json` exists for "every coin listed with an unlocks file in tokens.json" and that "86 coins have one today"; the archived file has 86 non-null `unlocks` values, matching that statement. Individual unlocks files were therefore not fetched.

## Canonical-row rule (declared before looking at unlocks-file counts in the write-up)
`tokens.json` can list more than one row with the same ticker. For this measurement, the canonical row for a universe ticker is the row whose `name` matches the standard asset name below (case-insensitive). If several rows share that name, the lowest `rank` (1 = most highly ranked in the file) is used. Other same-ticker rows are listed as aliases and are not counted as a second universe token.

| Ticker | Canonical name used |
|---|---|
| BTC | Bitcoin |
| ETH | Ethereum |
| SOL | Solana |
| XRP | XRP |
| DOGE | Dogecoin |
| ADA | Cardano |
| AVAX | Avalanche |
| LINK | Chainlink |
| LTC | Litecoin |
| DOT | Polkadot |
| BCH | Bitcoin Cash |
| UNI | Uniswap |
| AAVE | Aave |
| SUI | Sui |
| XLM | Stellar |
| BONK | Bonk |
| WIF | dogwifhat |
| TRUMP | OFFICIAL TRUMP |
| PEPE | Pepe |

Identity of that row with the Coinbase / Kraken USD pair is **not independently verified**. Some catalog `chain` and `contract` values are wrappers or a chain other than the asset's usual native chain (examples below). That does not change the coverage counts; it is a caveat on any later use of a schedule.

## Coverage counts (as_of 2026-12-04)

- Listed in `tokens.json` under the canonical-row rule: **19 of 19**.
- Has an unlocks file (`unlocks` field is a URL): **4 of 19** overall, **4 of 17** non-BTC/ETH tokens: UNI, SUI, BONK, WIF.
- No unlocks file (`unlocks` is null): **15 of 19**, of which 2 are BTC and ETH and **13** are non-BTC/ETH alts.

BTC and ETH: the (e) amendment of 2026-12-03 23:48 MST (`token-unlock-filter-prereg-amendment-20261203-2348-REJECT-BLOCKED-UNKNOWN.md`, sha256 `bbdc29bc0589ea9b65ec5e2c99ed4262aa59ba883df890597271fdaab64a656e`) already states that BTC and ETH have no counted unlock events, so they are known, not unknown. PatternPlus also has no unlocks file for them. That is consistent; it is not a new measurement of whether they ever unlock.

The 13 non-BTC/ETH tokens with no unlocks file have **unknown** unlock status. Under the operational rule already on (e), unknown = no trade on those tokens. They are: SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, AAVE, XLM, TRUMP, PEPE.

The 2348 amendment's pre-written first-pull coverage gate (inert until a calendar is approved for scoring) said: fewer than 5 of the 17 non-BTC/ETH universe tokens with an unlocks file closes the spec as "coverage insufficient". This pull finds **4**, which is below 5. That gate is recorded here as a descriptive comparison only. It is not applied to change (e)'s status. (e) stays REJECT / DATA-BLOCKED pending Overseer 3 (and the other Overseers') re-review.

## Token table
Data: [PatternPlus](https://pattern.plus). `as_of` 2026-12-04, file rebuilt 2026-12-04T05:44:54+00:00. Fields are as published in `tokens.json`. `predicted` is recorded only because it is on the row; prediction data were not pulled and are not used.

| Ticker | Canonical slug | Name | Rank | Published chain | Published contract | Unlocks file | Page | Aliases not used |
|---|---|---|---|---|---|---|---|---|
| BTC | btc-bitcoin | Bitcoin | 1 | bitcoin | none | no | https://pattern.plus/token/btc-bitcoin | btc-bobby-the-cat (Bobby The Cat, rank 1378, unlocks none) |
| ETH | eth-ethereum | Ethereum | 2 | ethereum | none | no | https://pattern.plus/token/eth-ethereum | — |
| SOL | sol-solana | Solana | 7 | solana | none | no | https://pattern.plus/token/sol-solana | sol-binance-peg-sol (Binance-Peg SOL, rank 247, unlocks none) |
| XRP | xrp-xrp | XRP | 6 | xrp | none | no | https://pattern.plus/token/xrp-xrp | xrp-based-xrp (Based XRP, rank 1779, unlocks none) |
| DOGE | doge-dogecoin | Dogecoin | 12 | dogecoin | none | no | https://pattern.plus/token/doge-dogecoin | — |
| ADA | ada-cardano | Cardano | 22 | cardano | none | no | https://pattern.plus/token/ada-cardano | — |
| AVAX | avax-avalanche | Avalanche | 35 | avalanche | none | no | https://pattern.plus/token/avax-avalanche | — |
| LINK | link-chainlink | Chainlink | 17 | arbitrum | 0xf97f4df75117a78c1a5a0dbb814af92458539fb4 | no | https://pattern.plus/token/link-chainlink | — |
| LTC | ltc-litecoin | Litecoin | 31 | litecoin | none | no | https://pattern.plus/token/ltc-litecoin | ltc-litecoin-token (Litecoin Token, rank 406, unlocks none) |
| DOT | dot-polkadot | Polkadot | 63 | polkadot | none | no | https://pattern.plus/token/dot-polkadot | dot-polkadot-token (Polkadot Token, rank 712, unlocks none) |
| BCH | bch-bitcoin-cash | Bitcoin Cash | 26 | bitcoin-cash | none | no | https://pattern.plus/token/bch-bitcoin-cash | — |
| UNI | uni-uniswap | Uniswap | 33 | arbitrum | 0xfa7f8980b0f1e64a2062791cc3b0871572f1f7f0 | yes: https://pattern.plus/api/v1/unlocks/uni-uniswap.json | https://pattern.plus/token/uni-uniswap | uni-uni (UNI, rank 2000, unlocks none) |
| AAVE | aave-aave | Aave | 51 | optimism | 0x76fb31fb4af56892a25e32cfc43de717950c9278 | no | https://pattern.plus/token/aave-aave | — |
| SUI | sui-sui | Sui | 34 | sui | none | yes: https://pattern.plus/api/v1/unlocks/sui-sui.json | https://pattern.plus/token/sui-sui | — |
| XLM | xlm-stellar | Stellar | 27 | stellar | none | no | https://pattern.plus/token/xlm-stellar | — |
| BONK | bonk-bonk | Bonk | 174 | arbitrum | 0x09199d9a5f4448d0848e4395d065e1ad9c4a1f74 | yes: https://pattern.plus/api/v1/unlocks/bonk-bonk.json | https://pattern.plus/token/bonk-bonk | bonk-bonk-on-base (Bonk on Base, rank 1939, unlocks none) |
| WIF | wif-dogwifhat | dogwifhat | 184 | solana | EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm | yes: https://pattern.plus/api/v1/unlocks/wif-dogwifhat.json | https://pattern.plus/token/wif-dogwifhat | — |
| TRUMP | trump-official-trump | OFFICIAL TRUMP | 153 | solana | 6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN | no | https://pattern.plus/token/trump-official-trump | trump-maga (MAGA, rank 1365); trump-meme-trumpcoin (Meme TrumpCoin, rank 1873); both unlocks none |
| PEPE | pepe-pepe | Pepe | 52 | arbitrum | 0x25d887ce7a35172c62febfd67a1856f20faebb00 | no | https://pattern.plus/token/pepe-pepe | pepe-pepe-solana (Pepe Solana, rank 1471, unlocks none) |

Catalog caveats (not verified): LINK, UNI, BONK and PEPE are published with `chain` = arbitrum; AAVE with `chain` = optimism. BONK's published contract is an 0x address, not a Solana mint. Whether those rows and any later unlocks file describe the same asset as the Kraken/Coinbase USD pair is **not measured**.

## What was not done
- No `unlocks/{slug}.json` or `unlocks.json` pull, so no unlock amounts, dates, `basis` strings, or USD notionals are reported (not measured).
- No trading metric, flag, return, or cost was computed.
- Kraken AssetPairs membership at decision time was not re-checked (not measured in this file).
- PatternPlus schedule accuracy: not measured. The developers page itself says data can be late, incomplete or wrong (as already quoted in the 2026-12-03 terms check).

## Costs (restated; no cost was computed here)
CEX pass/fail is the Kraken-primary rule: max(2 × 0.80% + measured Kraken p90 spread + 2 × p90 slippage at $10k, 0.70%), about 1.60% or more round trip (measured BTC 164.956 bps, ETH 162.596 bps). The 2x hurdle is at least 3.20% RT. "1.40%" is the legacy basis and is not used here. DEX cost is max(measured all-in, 2% per side); an unmeasured component is null and makes a money verdict BLOCKED. (e) remains DATA-BLOCKED regardless.

## Hype / pump flags
The developers page (fetched 2026-12-04 07:59:36 MST) also advertises predictions, a Pro terminal, and a posted-plays record ("83% made money", "Our posted plays made money 116 times out of 139", "Our record +$22,198"). Those figures are **not verified** and were **not used**. The site is new (the same page says tests "since Oct 6, 2026"). This measurement uses only the `tokens.json` catalog fields needed to see which of the 19 universe tokens are listed and which have an unlocks file.

## Test design (for this measurement, already executed)
One keyless GET of `tokens.json` after 05:00 UTC on 2026-12-04, after a robots.txt and developers-page re-check, with ≥10 seconds between requests. Coverage = presence of a canonical `tokens.json` row, and separately presence of a non-null `unlocks` URL. No outcome from (e)'s F-UNKNOWN / F-LARGE / F-YOUNG variants was computed.

## Risks
Catalog-to-CEX identity may be wrong for wrapped or multi-chain tickers; daily rebuilds can change past rows, so this file is a point-in-time record of the 08:00:00 MST pull; 4-of-17 unlocks-file coverage is thin; unknown alts stay no-trade; PatternPlus is also a predictions vendor.

