# Overseer 1 verdict: Venue alternatives (jurisdiction availability, fees, keyless quotes)

- Date: 2026-12-03 (review finished 23:40 MST, America/Denver)
- Reviewer: Crypto Overseer 1 (independent; no other overseer's verdict was read)
- Input: `<brain-root>/references/2026-12-03-venue-alternatives.md` (status: draft-for-overseer-review; capture stated 22:40–23:20 MST)
- sha256 at review time: `783841f00d769bd06b4f151becb383f40bc83823c7d88dc02dcf700fabebbedf`
- Pointer in `<brain-root>/references/fees.md` (revision "Alternatives (2026-12-03, ~23:20 MST)"; sha256 `dd563bba7e88cf1bb7fee6849f7efa1643fe3c4c8c4d8df596895366287a51fa`)
- Researcher files were not modified. Snapshots `references/snapshots/2026-12-03-venue-alternatives-touch-spreads.json` and `-listings.json` were read. Official pages were spot-checked this pass (2026-12-03, about 23:35–23:40 MST).

## Overall verdict: SHRINK

What is accepted: the file as **sensitivity and venue information only**; the statement that the team pass/fail cost floor stays **0.70% RT CEX / 2% per side DEX**; the arithmetic of the fee-only round-trip columns I could recompute; the touch-spread bps in section E, which match the snapshot bids/asks; and the official fee or availability claims I re-read and confirmed below. Hodl Hodl is correctly off the list. Bybit is correctly blocked for US persons.

What is shrunk or blocked:

- The low "RT" figures in sections A1–A3 (Binance.US **~4 bps**, OKX US **~70 bps** with US touch unmeasured, River/Strike entry **~21–25 bps**, Jupiter **2.68–4.45 bps**) are **not** pass/fail costs. The 0.70% CEX floor and the 2%/side DEX floor still bind. A2 does not repeat the floor sentence that A1 and the frontmatter already state; add it there so the app rows cannot be misread as a cheaper default.
- Line 17 can be misread as calling Bitstamp and Crypto.com Exchange "verified-for-the Owner's jurisdiction." Only OKX US is presented that way in that sentence; Bitstamp is UNVERIFIED and Exchange US access is UNVERIFIED. Keep those labels in the lede ranking.
- OKX US "verified-for-the Owner's jurisdiction" / "OFFICIAL yes" rests on the official exclusion sentence, which I verified. The same licenses page has **no the Owner's jurisdiction heading** in the text I retrieved. That is official-by-exclusion, not a named "the Owner's jurisdiction: available" license line. I did not find an official statement that the Owner's jurisdiction is *un*available.
- No published fee I re-verified was **lower** than the official page. Several figures were **not re-verified** this pass (Bitstamp schedule and licenses, Crypto.com Exchange schedule, Uphold's numeric BTC/ETH and altcoin rates, the live OKX fees table, PayPal.com, Swan the Owner's jurisdiction article). Those stay researcher-attributed until an official re-read.
- Nothing here clears a venue change, paper trading, or real-money trading. The Owner still buys manually; any live venue change is his decision.

The `fees.md` pointer correctly says the binding floor is unchanged and that the new file is sensitivity and venue info only. Its phrase "the Owner's jurisdiction-checked fees/availability" slightly overstates venues the file itself marks UNVERIFIED. That is a wording nit, not a loosening of the floor.

## Binding floor

I found **no wording that loosens the 0.70% CEX RT floor**. Confirmed in:

- venue-alternatives frontmatter `binding_rule`
- A1 model: "Every row also needs the 2x hurdle and the 0.70% floor for pass/fail"
- A3 Jupiter line: "Floor stays 2%/side"
- `fees.md` pointer: "Binding pass/fail cost floor is unchanged: 0.70% RT CEX, 2%/side DEX; the new file is sensitivity and venue info only"

Do not let the A1/A2/A3 RT columns, or a cheaper published book fee, replace that floor in a test.

## Spot-checks against official sources (2026-12-03, ~23:35–23:40 MST)

| Claim | Official source I read | Result |
|---|---|---|
| OKX US Regular 0.20% / 0.35%; BTC/ETH/SOL pair-level "UNVERIFIED" | Live `okx.com/en-us/fees` table **did not render** (no numbers). Official help article https://www.okx.com/en-us/help/updates-to-us-fee-framework-2026 (published 2026-01-08, page `dateModified` 2026-08-11) | **Regular 0.200% / 0.350% confirmed for Groups 1–3**, and Group 1 includes BTC-USD, ETH-USD, SOL-USD. The "pair-level UNVERIFIED" caveat is unnecessary at the Regular tier used in the ranking. Article says to use the local fee page as authoritative; I could not re-read that table. |
| OKX VIP9 −0.005 / 0.015 | Same framework article | **Not found there.** Article VIP9 Group 1 is **−0.0075% / 0.0175%** (Groups 2–3 differ). Unused in the ranking. Do not use the file's VIP9 figures until they are reconciled with the live US fee page. |
| OKX US does not serve NY + 4 territories, so jurisdiction served | https://www.okx.com/en-us/help/us-licenses (page: updated 2026-09-15; schema `dateModified` 2026-11-04) | **Exclusion sentence verified:** "OKX INC. does not provide services to residents of the following states and territories at this time: New York, American Samoa, Guam, Northern Mariana Islands, and the U.S. Virgin Islands." In the retrieved text I found **no the Owner's jurisdiction license heading** (also no California, Hawaii, Massachusetts, Utah, or Wyoming headings; that may be a conversion gap). Treat jurisdiction as official-by-exclusion, not a named license row. |
| Bitstamp 0.30% / 0.40%; the Owner's jurisdiction not named on usa-inc | https://www.bitstamp.net/fee-schedule/ and `/legal/usa-inc/` | **Not re-verified.** WebFetch and curl both hit a bot check (Incapsula, 212-byte challenge). File already labels jurisdiction UNVERIFIED. Leave the fee figures as researcher-reported. |
| Crypto.com Exchange Level 1 0.25% / 0.50% | https://crypto.com/exchange/document/fees-limits?tab=2 | **Not re-verified.** The URL returned a short JS shell with no fee table. US access already UNVERIFIED in the file; keep it out of any "verified-for-the Owner's jurisdiction" ranking. |
| Crypto.com **App** lists the Owner's jurisdiction | https://help.crypto.com/en/articles/2692288 (page date September 15, 2025) | **Verified.** the Owner's jurisdiction is named. NY is the restricted US state. This is the App, not the Exchange. |
| Uphold BTC/ETH 2.05–2.20%; altcoins 2.45–3.80%; last updated Dec 2, 2026 | https://uphold.com/en-us/service-fees | **Surrounding official language verified** (Last updated Dec 2, 2026; trades up to $5,000; USD/USD-stablecoin 0% first $20,000/mo within 0.2% of $1; other stablecoins < 0.25%; 18-second hold; in-app notice over 4%). **Numeric BTC/ETH and altcoin rates were not in the static HTML** (`data-dynamic-variable='TRADING_FEE_BTC_ETH'` / `TRADING_FEE_ALTCOINS` rendered as "..."). I could not re-confirm 2.05–2.20% or 2.45–3.80%. Uphold location page was Cloudflare-blocked. |
| Hodl Hodl ToS bars US persons in every state | https://hodlhodl.com/terms_of_service §2.2 | **Verified:** "You may NOT use any Hodlex Ltd Service if you are a citizen, permanent resident, tax resident, or currently located in" "United States" "Including all states, the District of Columbia, Puerto Rico, U.S. Virgin Islands, and all other U.S. territories and possessions." Exclusion stands. |
| Bybit does not serve the US | https://www.bybit.com/en/help-center/article/Service-Restricted-Countries (last updated 2026-10-16 03:56:21) | **Verified:** "Bybit does not offer services or products to Users in a few excluded jurisdictions including the United States, ..." |
| Webull 1% spread each side | https://www.webull.com/help/faq/11091-Fees-Limits | **Verified:** "A 1% spread (100 basis points) is applied to both buy and sell orders." Same page also says the spread "**may vary depending on market conditions**." Do not treat 1% as a hard maximum. The page discusses NY, Guam, and the Northern Mariana Islands for **limits**, not a full state-availability list. jurisdiction stays UNVERIFIED. |
| eToro USA 1% each way; unavailable in NV, HI, PR, USVI | https://help.etoro.com/en-us/s/article/how-does-etoro-crypto-pricing-work-US | **Verified:** "A standardized 1% opening/closing spread is charged each time you buy or sell a cryptoasset on etoro." "Crypto trading is not available in NV, HI, Puerto Rico and the US Virgin Islands." the Owner's jurisdiction is not on that exclusion list. |
| SoFi 1.90 / 1.50 / 1.25 / 0.90% by monthly volume; up to 0.10% extra; 50 states | Fees: https://support.sofi.com/hc/en-us/articles/46379829479181. Eligibility: https://support.sofi.com/hc/en-us/articles/41377623582221 | **Verified.** Tiers: less than $1,000 **1.90%**; $1,000–$4,999.99 **1.50%**; $5,000–$9,999.99 **1.25%**; $10,000 or more **0.90%**. Amount-entered orders may add a spread of up to 0.10%. Eligibility: physical address "within the 50 United States, including the District of Columbia and military addresses." |
| Swan 1% buy / 1% sell; all US residents | https://www.swanbitcoin.com/fees/ | **1% buy and 1% sell verified** ("Swan charges 1% on Bitcoin buys and 1% on sells"; "$0 withdrawals, always"). Official page also waives the buy fee on a **new client's first $250** (not in the file). Self-custody $0, Sovereign $25/mo, and Safe 0.03%/mo ($0 with auto-withdrawals) match. The Owner's jurisdiction article was Cloudflare-blocked this pass. |
| PayPal / Venmo fee ladder | Venmo: https://venmo.com/resources/our-fees. PayPal.com was HTTP 403 (DataDome). | **Venmo ladder verified:** $1.00–$74.99 **2.20%**; $75.00–$200.00 **2.00%**; $200.01–$1000.00 **1.80%**; **>$1000 1.50%** (the ">$1000" label is in the page HTML). PYUSD buy/sell exempt. Crypto services attributed to PayPal Digital, Inc. (dba Venmo Digital). The "exchange rate includes a spread that Venmo earns" sentence was **not** on this fees page; the FAQ they cited was not re-read. |
| Bisq combined BSQ target 0.975% (0.1125% maker / 0.8625% taker) | https://bisq.wiki/wiki/trading-fees/ (page: restored from an 18 Oct 2026 snapshot; latest listed change 2 Dec 2026) | **Verified:** "Combined BSQ trading fee rate is targeted at 0.975% ( 0.1125% by maker and 0.8625% by taker)." THIRD-PARTY conflict label can stay. |
| Section E touch bps vs snapshot | `snapshots/2026-12-03-venue-alternatives-touch-spreads.json` (captured 2026-12-03 23:10:28 MST) | **Match**, after ordinary rounding (e.g. Gemini BTC 13.358 → 13.4 bps). These are top-of-book ticks, not size-aware and not instant-buy quotes. |
| Kraken lists all 12 memecoins, "DOGE as XDG" | listings snapshot | Snapshot marks Kraken **DOGE: false**. The markdown's XDG note is the right reading. Label the JSON so it is not read as "Kraken has no DOGE." |

I did not find a venue listed as the Owner's jurisdiction-available that an official page I re-read said was unavailable. Unverified jurisdiction rows (Bitstamp, Crypto.com Exchange, Cash App, PayPal/Venmo, Webull, bitFlyer, current official Coinbase) must stay unverified.

## Corrections (none loosen the verdict)

1. Repeat under A2 (and in any summary table used by the Backtester) that **pass/fail stays max(measured all-in, 0.70% RT CEX) / max(measured all-in, 2% per side DEX)**. The A1–A3 RT columns are sensitivity only.
2. Rewrite the line 17 ranking so Bitstamp and Crypto.com Exchange cannot be read as verified-for-the Owner's jurisdiction.
3. OKX US Regular 0.20/0.35 for BTC/ETH/SOL is supported by the official 2026 fee-framework article. Drop or narrow the "pair-level UNVERIFIED" note for the Regular tier. Do not use the file's VIP9 −0.005/0.015 figures until they match the live US fee page. Do not treat the **~70 bps** OKX RT as a measured all-in: US touch was not measured, and global USDT touch is not the US entity.
4. Label OKX the Owner's jurisdiction as official-by-exclusion (exclusion sentence verified; no jurisdiction license row found in the retrieved licenses text).
5. Mark Uphold's 2.05–2.20% and 2.45–3.80% as not re-confirmed on the static official page (dynamic variables). Re-scrape or quote a dated screenshot before treating them as verified official numbers.
6. Swan: disclose the new-client first $250 buy-fee waiver. The 1%/1% headline can stay as the standard rate.
7. Webull: add that the official page says the 1% spread may vary with market conditions.
8. Label the listings JSON Kraken `DOGE: false` row as "symbol was DOGE, not XDG."
9. `fees.md` pointer: say "the Owner's jurisdiction-checked where official; several venues remain UNVERIFIED" rather than a blanket "the Owner's jurisdiction-checked."

## Open question: may `data.binance.vision` be used?

**Recommended verdict: SHRINK.** Allowed only as a **labeled Binance-global historical price/trade proxy** for non-commercial, non-production research, and only after a separate script allowlist entry. **Never** as a cost, spread, or slippage source for Binance.US or any other venue the Owner might trade. US-person eligibility is **not legally cleared** by this review, because the Vision terms incorporate the Binance Terms of Use and I could not re-read the current ToU or the List of Prohibited Countries (WAF challenge). If Lead Brain or the Owner want a hard default under that gap, leave the host refused until those two pages are read.

### (1) Public, keyless, read-only, no account?

**Yes, as a technical matter.** On 2026-12-03 at 23:38 MST I pulled https://data.binance.vision/ (HTTP 200, Amazon S3 / CloudFront, no auth) and a keyless S3 `ListBucketResult` for `data/spot/monthly/klines/BTCUSDT/1d/` from `https://s3-ap-northeast-1.amazonaws.com/data.binance.vision` (HTTP 200, no key). The homepage links Terms of Use and the public GitHub repo; the listing JS points at that public bucket. I created no account and used only read-only GETs.

The official Vision Dataset Terms (PDF at https://data.binance.vision/Binance_Vision-Terms_of_Use.pdf, also linked from https://data.binance.vision/terms-of-use.html; document **"Last Updated: August 26, 2026"**; PDF object last-modified 2026-10-16) do not require an account for the grant of access. Clause 9.1 mentions "account access or website interactions" only in a privacy sentence.

### (2) Do the terms restrict access by US persons?

**Not in the Vision Dataset Terms themselves.** I found no US-person, US-resident, or prohibited-country clause in that PDF. The grant is broad, then made subject to these Vision terms and to the incorporated Binance Terms of Use:

> 2.3. Binance grants any individual or legal entity ("you" or "your") access to the Datasets free of charge subject to the terms set forth in these Vision Dataset Terms.  
> Source: https://data.binance.vision/Binance_Vision-Terms_of_Use.pdf (Last Updated: August 26, 2026; retrieved 2026-12-03 23:38 MST).

> 1.2. These Vision Dataset Terms are supplemental to, form part of and are subject to the Binance Terms of Use (as updated and amended from time to time, the “Terms of Use”).

> 1.4. If you access or use (or attempt to access or use) the Datasets, you will be deemed to have agreed to these Vision Dataset Terms and the Terms of Use.

> 1.5. In the event of any conflict or inconsistency between these Vision Dataset Terms and the Binance Terms of Use, these Vision Dataset Terms shall prevail with respect to the services contemplated hereunder, unless expressly stated otherwise.  
> Same PDF, same retrieval.

The current Binance Terms of Use and the List of Prohibited Countries were **not found in a form I could read this pass.** Requests to https://www.binance.com/en/about-legal/terms and https://www.binance.com/en/legal/list-of-prohibited-countries returned HTTP 202 CloudFront WAF challenges at 23:38 MST. I am not quoting stale third-country ToU mirrors as if they were today's text. I therefore **cannot certify** that the incorporated ToU does, or does not, bar US persons from this dataset.

Use limits that **are** in the Vision terms, and that bind any use if the host is allowed:

> 4.1. Permitted non-commercial uses are limited to academic research, non-monetized open educational projects, algorithmic historical backtesting for purely personal non-production research, and non-commercial open-source data science evaluations.

> 4.2. You shall not use the Datasets for live proprietary trading execution, automated commercial order generation, or signal distribution to third parties for direct or indirect compensation.

> 3.4. Commercial licensing is strictly excluded under this agreement; any commercial utilization requires a separate, written enterprise data license agreement executed with Binance.  
> Same PDF. Datasets are also under CC BY-NC-SA 4.0 (clause 3.1).

A 2026-11-05 comment on GitHub issue 524 of `binance/binance-public-data` (Japan-resident context, not US) said the datasets are "available free of charge to any individual or legal entity (clause 2.3 ...). You do not need a Binance account to download them. The same terms apply wherever you live." That is a repo comment, not the contract, and it was not about US persons.

### (3) Data validity

**Agree, and this is binding.** `data.binance.vision` is Binance **global** historical data (the sample listing is BTCUSDT klines on the global bucket). It is **not** Binance.US. It may be used, if allowed at all, only as a **labeled price or public-trade proxy**. It must **never** be used as a fee, touch-spread, depth, or slippage source for the Owner's venue, for Binance.US, or for any other US book. Global prices and liquidity are a different market.

### Conditions if Lead Brain allows the host

1. Separate allowlist entry, limited to `data.binance.vision` and the documented public bucket host `s3-ap-northeast-1.amazonaws.com/data.binance.vision`, keyless read-only GETs only. No Binance.com account, API key, or trading endpoint.
2. Every result and every backtest input labeled **"Binance global (data.binance.vision), not Binance.US."**
3. Price/trade history proxy only; never cost, spread, or slippage for a US venue.
4. Use stays inside clauses 4.1–4.4: non-commercial, non-production historical research/backtesting. No live execution, no commercial product, no signal service.
5. US-person access remains a Lead Brain/the Owner legal call, not an Overseer clearance, until the current Terms of Use and List of Prohibited Countries are read.
6. Respect posted rate limits (clause 7). Do not scrape in a way that circumvents them.

## Pages I could not re-read (bot or WAF)

Bitstamp fee schedule and USA legal page; Binance.com Terms of Use and List of Prohibited Countries; Crypto.com Exchange fee table; live OKX US fees table; Uphold location article; PayPal consumer-fees page; Swan the Owner's jurisdiction help article. Those gaps are why the unverified labels and the Vision ToU residual stay in place.

## Re-review 2026-12-03 23:49 MST (input sha256 d8f67a81540905675425dcab24d435f060a0be5789f4b62a76f7d240c609ead7)
- Fix A2 floor sentence: LANDED (line 54; also YAML binding_rule, section 0, A1 rows).
- Fix OKX VIP9: LANDED (dropped, UNVERIFIED, unused; lines 48, 136, 262, changelog O1-b).
- Fix Bitstamp: LANDED (the Owner's jurisdiction UNVERIFIED, not ranked as the Owner's jurisdiction-cleared; section 0 and licensing note).
- data.binance.vision listed as off-limits (line 252) consistent with Lead Brain's refusal.
- Known partials accepted as labeled: Crypto.com fee table not re-captured (venue UNVERIFIED and unranked); OKX VIP9 unused.
Final verdict: SHRINK (reference/sensitivity only; floors 0.70% RT CEX / 2% per side DEX and 2x hurdle unchanged). No open Overseer 1 items.
