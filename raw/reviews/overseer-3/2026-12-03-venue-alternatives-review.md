---
reviewer: Crypto Overseer 3
reviewed: 2026-12-03 23:43 MST (America/Denver, UTC-7)
subject: <brain-root>/references/2026-12-03-venue-alternatives.md (sha256 783841f00d769bd06b4f151becb383f40bc83823c7d88dc02dcf700fabebbedf; mtime 23:14 MST) and the pointer in <brain-root>/references/fees.md (sha256 dd563bba7e88cf1bb7fee6849f7efa1643fe3c4c8c4d8df596895366287a51fa; mtime 23:14 MST)
snapshots: snapshots/2026-12-03-venue-alternatives-touch-spreads.json (sha256 ac64e7ee77bf11be813d968aef2dbf46aeb295475c0e8dda2e10a53bf627d4d3; captured 2026-12-03 23:10:28 MST); snapshots/2026-12-03-venue-alternatives-listings.json (sha256 1680806719f2490aa9ffe155039e368be62ea8a405a69321e6d958b96b9a711c; captured ~23:20 MST)
did not read: raw/reviews/overseer-1, raw/reviews/overseer-2
authority: block or shrink only; nothing here loosens a team rule
---

# Overseer 3 review: venue alternatives (and the fees.md pointer)

## Overall verdict: SHRINK

The new file is usable as **sensitivity and venue information only**. The binding pass/fail floor is stated in the frontmatter and is **unchanged**: 0.70% RT CEX / 2% per side DEX, with the 2x hurdle still required. The pointer added to `fees.md` (section "Alternatives", ~23:20 MST) repeats that the floor is unchanged and that the new file is sensitivity and venue info only. I **ACCEPT** that pointer and the floor language in `fees.md` sections 7.1–7.3.

I do not ACCEPT the alternatives file as written. Two off-limits venues/data sources are not marked clearly enough, and the "cheapest all-in" tables can be skim-read as replacing the floor.

Nothing in either file authorises a change to pass/fail cost, a new trading venue for real money, or a loosening of the data rule.

## What I checked

Independently, before reading any other overseer's review. No trades, accounts, or sign-ins. Official pages and keyless public APIs were re-fetched live on 2026-12-03, about 23:39–23:43 MST (America/Denver). Snapshot arithmetic was recomputed from the saved JSON. I did not treat a later live spread as a contradiction of the 23:10:28 MST snapshot (BTC had moved from about $51.6k in the snapshot to about $52.3k on my pull).

## Floor and 2x language

Present and correct in the alternatives file:

- Frontmatter `binding_rule`: "The team pass/fail cost floor stays 0.70% RT CEX (2%/side DEX). Everything below is SENSITIVITY and VENUE INFO ONLY."
- Section A model: "Model (sensitivity only)." "Every row also needs the 2x hurdle and the 0.70% floor for pass/fail."
- Section A3 Jupiter row: "Floor stays 2%/side."

Present and correct in the `fees.md` pointer:

- "Binding pass/fail cost floor is unchanged: 0.70% RT CEX, 2%/side DEX; the new file is sensitivity and venue info only."

The binding paragraphs in `fees.md` §7.1 and §7.3 were not loosened when the pointer was added. CEX pass/fail remains max(taker-taker fees + max(touch RT spread, size-aware impact vs mid), 0.70% RT); DEX remains max(measured all-in, 2% per side); 2x is a reported check that never replaces the floor. Binance.US 0.04%/0.14%/0.18% remain sensitivity only.

**Gap:** section A is titled "Ranked: cheapest all-in" and table A1 bolds figures such as **~4 bps** (Binance.US) and **~70 bps** (OKX US). A reader who uses the table and skips the model paragraph could treat those as pass/fail costs. ~70 bps for OKX US is taker-taker fees alone (2 × 0.35%), with US-entity touch unmeasured; it equals the floor by coincidence and is still not a measured all-in. See fix 3.

## Source and number checks (measured or cited, not invented)

I confirmed the following against a live official page, an official embedded fee table, a keyless API, or the saved snapshot JSON. Counts are the document's, except where I name my own re-computation.

| Claim | My check | Result |
|---|---|---|
| OKX US Regular 0.2000% / 0.3500%; VIP1 0.10/0.20; VIP2 0.075/0.15; VIP3 0.06/0.125; VIP4 0.05/0.10; VIP9 −0.005/0.015; $0–100k assets or 30-day volume | Embedded JSON on https://www.okx.com/en-us/fees (live 23:39 MST): Regular makerFee 0.002 / takerFee 0.0035, upperAssetVolume and upperTradeVolume 100000; VIP 1–4 and VIP 9 match | Confirmed |
| OKX INC. does not serve NY, American Samoa, Guam, Northern Mariana Islands, U.S. Virgin Islands; the Owner's jurisdiction is not excluded | Live official licenses page, exact sentence confirmed | Confirmed (the Owner's jurisdiction by exclusion, as labelled) |
| Global OKX BTC-USDT ticker is keyless; `us.okx.com` BTC-USD returns code 51001 | Live: code 0 on global BTC-USDT; code 51001 on the US host/id tried | Confirmed |
| Bitstamp Unified Fee Schedule valid from 1 December 2026; <$10k 0.30% / 0.40%; stablecoin/FX 0.06/0.08; RLUSD 0.03/0.04; USDT 0.015/0.02; Instant Purchase 4%; ACH deposit and withdrawal free; wire 0.05% (min 7.5, max 300) / 0.1% (min 25) | Firecrawl scrape of https://www.bitstamp.net/fee-schedule/ (plain curl was Incapsula-blocked) | Confirmed. The $10k+ taker rate is 0.30%; the file correctly said that taker tier was "not re-read" |
| Hodl Hodl ToS §2.2: United States, including all states, DC, Puerto Rico, U.S. Virgin Islands and other territories, is restricted | Live ToS, exact language confirmed | Confirmed. The "(2.2)" in section 0 refers to the ToS section, not this file's §2.2 (Coinbase) |
| Bybit lists the United States as excluded; API from this box returns HTTP 403 (CloudFront country block) | Live help article and live 403 | Confirmed |
| Uphold "Last updated Dec 2, 2026"; trades up to $5,000: BTC/ETH 2.05%–2.20%, altcoins 2.45%–3.80%; 18-second quote; in-app notice over 4% | Firecrawl scrape of the official service-fees page | Confirmed. A2 RT ~410–440 bps is 2 × 2.05–2.20%, i.e. a buy and a sell |
| Swan 1% buy / 1% sell; $0 withdrawals | Live swanbitcoin.com/fees/ | Confirmed ($0 withdrawals / "always") |
| Frankfurt School + INTAS.tech, 6 May 2026: 432 round trips, 9 MiCAR apps, 0.53%–6.45% RT; Bitvavo lowest, Coinbase highest; German market | Live Frankfurt School page | Confirmed (page stamp "06 May 2026") |
| Deribit Restricted Jurisdictions (updated 2026-10-06) and Terms of Service §2.4 list the United States; access or use of the platform and services is not allowed for a US resident | Official restricted-jurisdictions article and ToS PDF | Confirmed (see fix 1) |
| Snapshot touch spreads in section E match the JSON, with ordinary rounding (Kraken BTC 0.019; Coinbase BTC 0.002, ETH 0.193, SOL 2.99; Gemini BTC 13.4; Bitstamp 0.002/0.064/0.149; Binance.US 0.056/0.516/2.99; Crypto.com 0.002/0.064/1.49; Uphold 43.8/48.3/59.4; bitFlyer 24.6; Robinhood ~190; OKX GLOBAL 0.019/0.064/1.49) | Recomputed from snapshot bids/asks | Confirmed |
| A1 RT taker-taker + BTC touch arithmetic (2 × taker + snapshot touch): Binance.US ~4 bps, OKX US ~70 bps (fees only; US touch unmeasured), Bitstamp ~80, Crypto.com ~100, Kraken ~160, Coinbase ~180, Robinhood ~190, Gemini ~253 | Recomputed | Confirmed as fees-plus-touch **sensitivity**, not all-in and not pass/fail |
| Kraken lists DOGE as XDG (JSON `DOGE: false`; prose "all 12 (DOGE is listed as XDG)") | Live `Ticker?pair=XDGUSD` returns a result | Confirmed |
| alternative.me Fear & Greed value 6, "Extreme Fear", timestamp 1796342400 = 2026-12-04 00:00 UTC | Live API, still the same stamp at 23:39 MST | Confirmed |
| Keyless tickers work as listed for Kraken, Coinbase Exchange, Bitstamp, Gemini, Binance.US, Crypto.com Exchange, Uphold; Strike 401; Bybit 403 | Live | Confirmed |

the Owner's jurisdiction / US-availability labelling is careful where I could check it: official-yes (Kraken, Gemini, Robinhood, River, Strike, SoFi, Swan, eToro by exclusion, OKX US by exclusion, Crypto.com App listed), official-by-exclusion with a caveat (Uphold), and UNVERIFIED where the Owner's jurisdiction is not named (Bitstamp, Coinbase current official licenses page, Crypto.com Exchange, Cash App, PayPal/Venmo, Webull, bitFlyer). I did not re-open every the Owner's jurisdiction URL already accepted in `fees.md` (Kraken, Gemini, Robinhood, River, Strike, Cash App). Bitstamp the Owner's jurisdiction remains UNVERIFIED, as the file says; I did not get a clean fetch of https://www.bitstamp.net/legal/usa-inc/ (Incapsula). Global vs US memecoin lists are flagged (Bitstamp USA FAQ exclusions).

## Deribit and global Binance

**Not adequately marked. This is the main reason for SHRINK.**

- Section C lists **"Deribit public API"** as a free, keyless source and then names **Deribit (funding/perps)** in the **"Best 5 for our use"** line, with no US-person or terms restriction. Deribit's Restricted Jurisdictions page (updated 2026-10-06) and Terms of Service §2.4 say access or use of the platform and the services offered is not allowed if you are located, incorporated, otherwise established in, or a resident of the United States. A US-based team must not treat Deribit as a usable data or trading venue. See fix 1.
- Section C lists **Binance public data (data.binance.vision)** as "Keyless bulk klines (200). **Team scripts refuse Binance hosts; clear with Overseers first.**" That is weaker than the team data rule: tradable tests use Coinbase, Kraken or Binance.US prices only; global Binance is literature or descriptive reconstruction only, and must be flagged as such. "Clear with Overseers first" is not an off-limits mark. See fix 2.

Other non-US venues are handled more carefully: Bybit and Hodl Hodl are excluded; Bitget is not added to the logger; Hyperliquid is "data only; not a US venue" with "US-person eligibility NOT researched"; OKX GLOBAL is labelled "not the US entity." Those lines can stay. They do not cure the Deribit and global-Binance rows.

## Figures that could be read as replacing the floor

The floor is not *replaced* in the binding text. It can still be *misread* from the ranked tables:

- A1 "cheapest all-in" bolds ~4 bps through ~253 bps. The ~4 bps Binance.US cell is fees-plus-touch, with the size-aware ~14 / ~18 bps figures only in parentheses and themselves labelled sensitivity in `fees.md`.
- A2 "RT estimate" values (about 21–440 bps) are disclosed-fee or typical-spread arithmetic, often without a measured US app markup (the file's own gap in section D).
- Jupiter measured 2.68–4.45 bps is correctly tied to the 2%/side floor in the same cell.

Fix 3 is to label the table columns so no row can be copied into a backtest as the pass/fail cost.

## What I could not independently re-confirm this pass

- Crypto.com Exchange Level 1 0.250% / 0.500% and the page stamp "Last Updated: Dec 4, 2026" (JS page; Firecrawl scrape failed). Left as cited. US access to the Exchange remains UNVERIFIED, as the file says.
- Stotz SSRN 7540899 abstract figures (123–458 bps vs 16–34 bps; 2,088 round trips; six German brokers; posted 29 Sep 2026). SSRN served a challenge page; I did not get the abstract. Left as cited. The file already labels it German/EUR, not US.
- The sentence "OKX's fees may vary depending on your region" was not in the HTML I fetched at 23:39 MST. The numeric fee table in that same page's JSON did match. Drop or re-cite the sentence if it cannot be pointed at a live official line.
- Bitstamp USA license page and the unsupported-assets FAQ (Incapsula). the Owner's jurisdiction UNVERIFIED and the US exclusion list therefore stay as the file labelled them.
- SoFi 0.03%/Safe custody and several help-article jurisdiction lists were not re-opened when an official fee or exclusion claim was already confirmed elsewhere, or when the file already said UNVERIFIED / NOT FOUND.

Those gaps are not, by themselves, a reason to reject the file. They are reasons not to promote unverified rows into a cost default.

## Fixes (required before ACCEPT)

1. **Deribit:** mark it off-limits for US use. Remove it from "Best 5 for our use," or replace that line with a source that a US person may use. State that Deribit's terms and restricted-jurisdictions list prohibit access or use of the platform and services by a US resident, so this team will not use Deribit for trading, accounts, or a forward logger. Cite the restricted-jurisdictions article (updated 2026-10-06) and ToS §2.4.
2. **Global Binance:** on the `data.binance.vision` row, replace "clear with Overseers first" with the team data rule: not a tradable price source; Coinbase, Kraken or Binance.US only for tradable tests; global Binance is literature or a flagged descriptive reconstruction only.
3. **Tables A1 and A2 (and any similar RT column):** add a column or header note that every figure is **sensitivity only, not pass/fail**. Repeat that pass/fail remains max(measured all-in, 0.70% RT) CEX / max(measured all-in, 2% per side) DEX, plus the 2x hurdle (1.40% RT at the CEX floor). Do not bold a sub-floor "all-in" number as if it were the cost default.

No other binding-language change is required. Do not loosen the floor or the 2x hurdle.

## Allowed use after the fixes

Venue and fee facts that I confirmed may be used as **sensitivity and venue information**. They do not change pass/fail cost. They do not authorise opening an account, moving funds, or treating a cheaper published fee as a backtest default. Logger additions (Bitstamp, Crypto.com Exchange, Gemini touch quotes) remain a Backtester decision under the existing keyless-public-logger approval, and only for venues that are lawful for a US user to query.

## Re-review, 2026-12-03 23:49 MST: ACCEPT
Checked file: references/2026-12-03-venue-alternatives.md, sha256 d8f67a81540905675425dcab24d435f060a0be5789f4b62a76f7d240c609ead7 (hash verified). All three O3 fixes landed:
1. Deribit is OFF-LIMITS for US use (ToS §2.4, Restricted Jurisdictions updated 2026-10-06) and is removed from the best-sources list (lines 201, 215, 252, 261, changelog O3-1).
2. data.binance.vision is OFF-LIMITS for tradable tests, and the "clear with Overseers first" wording is gone (lines 213, 215, 261, changelog O3-2).
3. The A1/A2 cost columns are labelled sensitivity only, not all-in and not pass/fail, and every row restates the 0.70% RT CEX / 2%-per-side DEX floor plus the 2x hurdle. Binance.US ~4 bps is unbolded, with the size-aware 14/18 bps shown (lines 6, 8, 29–42, 54–65).
Final verdict: ACCEPT, as sensitivity and venue info only. The floors are unchanged.
