# Terms and access facts for FUNDING-CARRY amendments FC-1 (Binance data) and FC-2 (wider history and coins) — 2026-12-05 01:10 MST

Written by the Crypto Backtester executor. Facts with quotes, links and snapshots; no venue verdicts (the Owner's no-verdict rule). Not legal advice. Snapshots fetched 2026-12-05 01:00–01:02 MST with plain curl (no proxy, no header spoofing); see SNAPSHOTS.tsv (URL, HTTP status, final URL, bytes, sha256, time). Pages that are script shells or bot-challenged to curl were read once with the fetch tool where possible; where that also failed it is stated.

## BitMEX — NOT MEASURED
- Exchange status: www.bitmex.com home page (snapshot bitmex-public-data-2026-12-05-0100MST.html; public.bitmex.com redirected there): "BitMEX ceased trading on 23 September 2026. All exchange services have ended." ToS PDF (bitmex-tos-pdf-2026-12-05-0100MST.pdf, https://www.bitmex.com/www-assets/documents/hdr-global-trading-terms-of-service-september-2026.pdf), clause 1.2: "BitMEX ceased exchange operations on 23 September 2026 (the "Closure Date")."
- Access from this box: the documented public REST endpoint https://www.bitmex.com/api/v1/funding?symbol=XBTUSD returned HTTP 403 (CloudFront "The request could not be satisfied") at 00:58 MST, as it did earlier. public.bitmex.com (historical dumps) redirects to the home page (302 -> 200 home).
- ToS clause 10.5: "We may block or geo-block persons located in certain Restricted Jurisdictions from accessing or using the Website ... You must not attempt in any way to circumvent any such restriction, including by use of any virtual private network to obfuscate your location." Clause 18 (Intellectual Property): "All restrictions relating to use of the Services in these Terms of Service shall apply to data available through any APIs" and "you may not use any data mining, robots or similar data-gathering or extraction methods."
- Result: no BitMEX funding was fetched. BitMEX history (from about 2016) is NOT MEASURED. Reasons: the host blocks this box, the ToS forbids circumvention and automated extraction, and the exchange has closed.

## Binance (global) — Binance Vision public archive
- Decision: The Owner, Lead Brain's chat, 2026-12-05 00:58 MST (card answer "Yes, use it as data only", then 00:58:22 MST "Yeah, go ahead and use Binance for data whenever you need to"), as relayed and checked by the parent agent. Data only, no trading.
- Binance Vision Dataset Terms, Version 1.0, Last Updated August 26, 2026 (binance-public-data-terms-2026-12-05-0100MST.md; https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md, linked from the repository README "Dataset Terms"):
  - 1.2: supplemental to and subject to the Binance Terms of Use.
  - 2.3: "Binance grants any individual or legal entity ... access to the Datasets free of charge subject to the terms set forth in these Vision Dataset Terms."
  - 3.1: datasets provided under "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License (CC BY-NC-SA 4.0)". 3.4: "Commercial licensing is strictly excluded ...".
  - 4.1: "Permitted non-commercial uses are limited to academic research, non-monetized open educational projects, algorithmic historical backtesting for purely personal non-production research, and non-commercial open-source data science evaluations."
  - 4.2: "You shall not use the Datasets for live proprietary trading execution, automated commercial order generation, or signal distribution to third parties for direct or indirect compensation."
  - 4.5: redistributed derivative works must attribute "Binance Vision" and stay CC BY-NC-SA 4.0.
  - 7.1–7.2: abide by posted rate limits; no routines "designed to circumvent rate restrictions".
- Repository README (binance-public-data-readme-2026-12-05-0100MST.html): "The website Binance Data Collection (https://data.binance.vision/) offers easy access for anyone to download Binance's public market data"; "Licence: MIT" (README footer; the dataset terms above govern the data).
- Binance Terms of Use (https://www.binance.com/en/terms): HTTP 202 with an empty body to curl (bot challenge); the fetch tool timed out twice. Text NOT captured; the eligibility clause was not read.
- Access from this box: data.binance.vision served files (HTTP 200). The futures API host https://fapi.binance.com/fapi/v1/fundingRate returned HTTP 451: "Service unavailable from a restricted location according to 'b. Eligibility' in https://www.binance.com/en/terms." The API host was not used further; nothing was routed around it.
- Archive coverage facts: USDT-M fundingRate monthly files start 2020-01 (BTCUSDT 2019-09 -> 404); USDT-M klines monthly start 2020-01; no fundingRate daily files and no 2026-12 monthly file at fetch time. Funding before 2020-01 is in the API only (451 here), so it is NOT MEASURED.
- Facts for Lead Brain's ruling: the use here is a personal historical backtest (4.1 wording). 4.2 bars live proprietary trading execution with the Datasets: any later paper or live step that uses results derived from these data needs a fresh terms check. The Binance Terms of Use text was not captured and the API host refuses this location by citing its eligibility clause.

## Deribit — not used
- Public API reachable: https://www.deribit.com/api/v2/public/get_funding_rate_history (BTC-PERPETUAL and ETH-PERPETUAL hourly records from 2019-04-30; earlier windows return none; instrument "future_type":"reversed" = inverse, BTC-settled).
- Terms page https://www.deribit.com/pages/information/terms-of-service (snapshot deribit-terms-2026-12-05-0100MST.html) is a script shell; the fetch tool returned only the title "Crypto Options and Futures Exchange - Deribit by Coinbase". Terms text NOT captured.
- Not used: it adds about 4 months (2019-04-30 to 2020-01-01) for two coins only, on an inverse contract with no matching spot leg in the same archive, and its terms text was not read. NOT MEASURED.

## OKX archive before 2022 — not used
- OKX market-data-history (module 3, funding) lists BTC-USDT-SWAP and DOGE-USDT-SWAP 2021-09 only, then nothing until 2022-01 (archive resumes 2022-01-16). An isolated month followed by a gap of over 3 months fails the set's coverage rule (gap > 24 h), so it is not used.

## Bitfinex — not used
- https://api-pub.bitfinex.com/v2/status/deriv/tBTCF0:USTF0/hist returns minute-level status snapshots (first 2019-08-22), not a settlement-level funding history. Settlement history would have to be rebuilt from minute snapshots. Terms pages at https://www.bitfinex.com/legal/terms and /legal/api returned 404 (snapshots saved). NOT MEASURED.

## Not touched
- Binance.US data hosts were not fetched in this amendment (not needed). The Binance.US fee file remains a sensitivity cost row only.
- Bybit (HTTP 403 earlier), Coinbase INTX (redirected): unchanged, not used.
