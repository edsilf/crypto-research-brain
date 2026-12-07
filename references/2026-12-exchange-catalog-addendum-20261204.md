> Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): verdict wording below ("not usable from the US", "Not usable from the US, including the Owner's jurisdiction", "not a venue the Owner can use") is withdrawn; facts: Jupiter's Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States."

<!-- CORRECTION 2026-12-05 00:16 MST: Venue-verdict wording in this addendum ("not usable from the US", "Not usable from the US, including the Owner's jurisdiction", "not a venue the Owner can use") is withdrawn. The fact is Jupiter's Terms of Use (file dated 21 January 2025): it "does not interact with digital wallets located in, established in, or a resident of the United States." Dec 3 quote figures remain research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md. This file's body is not rewritten. -->

# Addendum to 2026-12-exchange-catalog.md (2026-12-04 23:58 MST)
Written 2026-12-04 23:58 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain (follow-up 23:53 MST). The catalog itself was left unchanged so its hash stays `fe9518f93e95a0d5de33f0d28b45841adde42a9a5408b74e7c0f0c810e6d5913` (file is writable, but already hashed and queued). Research only; no accounts, no Firecrawl on this follow-up (0 credits).

This addendum has two parts: (1) Jupiter marked "not usable from the US," now on a full official Terms read; (2) jurisdiction availability for Cash App bitcoin buying, River, and Bitstamp USA.

## 1. Jupiter: not usable from the US
The catalog (lines 8, 11, 125, 135) labelled Jupiter's US unavailability as a `[claim]` because the Terms had been read only from search excerpts. That label is superseded.

**Update:** Jupiter's Interface (https://jup.ag) and Mobile App are **not usable from the United States, including the Owner's jurisdiction.** Official. Full quotes, URLs and the 21 January 2025 file date are in [2026-12-04-jupiter-terms-check.md](2026-12-04-jupiter-terms-check.md). The governing clause, from the official file `terms-of-use-21-january-2025.docx` (read 2026-12-04 23:54 MST):

> Prohibited Localities. Jupiter does not interact with digital wallets located in, established in, or a resident of the United States, [...] You must not use any software or networking techniques, including use of a Virtual Private Network (VPN) to modify your internet protocol address or otherwise circumvent or attempt to circumvent this prohibition.

The 2.68–4.45 bps SOL/USDC figures in the catalog remain as research observations of the quote API. They are **RESEARCH-ONLY** and are not a venue the Owner can use. See [2026-12-04-jupiter-research-only-flag.md](2026-12-04-jupiter-research-only-flag.md).

Swap-table row, corrected label:

| Venue | Fee | Markup/spread | KYC / US | Chains | Notes |
|---|---|---|---|---|---|
| Jupiter | Swap V2 platform fee SOL-stable 2 bps; measured live round trip 2.68 to 4.45 bps (Backup, 2026-12-03 22:04:43 MST; fees.md). RESEARCH-ONLY. | priority fees, tips, MEV not measured | **Not usable from the US, including the Owner's jurisdiction** `[official]`, Terms of Use file dated 21 January 2025 | Solana | Interface and App prohibited. Quote-API measurements do not clear the venue. |

the Owner's jurisdiction-unavailable list, corrected: add "Jupiter Interface and Mobile App (US, official Terms, 21 January 2025 file)." Remove the "claim excerpts" qualifier from the catalog's Jupiter line.

## 2. jurisdiction availability follow-up (Cash App, River, Bitstamp USA)
the Owner's jurisdiction still does not regulate money transmitters (official doa.mt.gov/bfid page, already in the catalog). A missing jurisdiction row on a licence list is not a "no."

### 2.1 River — AVAILABLE in the Owner's jurisdiction `[official]`
**Source:** River Help Center, "Which states are supported by River?", https://support.river.com/hc/en-us/articles/45684651229715-Which-states-are-supported-by-River  
**Page date:** "April 12, 2026 16:35 Updated" (zone not stated on the page).  
**Read:** 2026-12-04 23:54 MST, via WebFetch (plain curl later returned HTTP 403).

Exact lines:

> River can only service clients residing in the United States. To be eligible, your primary residence must be one of our approved states or territories.
>
> We support every US state except:
>
> - Nevada
> - New York

the Owner's jurisdiction is a US state and is not in the exception list, so River's own official list includes the Owner's jurisdiction. River's Terms of Service (last updated Nov 10, 2026, https://river.com/legal/terms) require residence "in a state or jurisdiction in which we operate" and point readers to that list ("please visit here"). Bitcoin only, as already recorded.

**Catalog correction:** move River from "NOT CONFIRMED" to **the Owner's jurisdiction available, official.** Recurring 0% after the first week and the 1.00% standard fee are unchanged.

### 2.2 Cash App (bitcoin buying) — NOT CONFIRMED
No official Cash App supported-states page, help article, or terms schedule was found that names the Owner's jurisdiction or lists the states where bitcoin buying is offered.

What official pages do say, all read 2026-12-04 ~23:55 MST:

1. **Cash App Terms of Service**, https://cash.app/us/en/legal/tos, Last Updated: December 1, 2026. US residence is required. Some features "may only be available in certain states." For Virtual Currency Services:

> The Company may not make all of the Virtual Currency Services available in all markets and jurisdictions, and may restrict or prohibit use of all or a portion of the Virtual Currency Services from certain states, territories, or jurisdictions (“Restricted Locations”). You must not attempt to use the Virtual Currency Services if you are located in any of those Restricted Locations.

The Terms define "Restricted Locations" but **do not list them.**

2. **Bitcoin and Stablecoin Disclosures**, https://cash.app/us/en/legal/bitcoin-disclosures (also linked from cash.app/legal). "Virtual currency services are not licensable activity in all U.S. states and territories." "Where you live may impact some of the products and services we provide." The "Licenses" link on that page goes to https://squareup.com/us/en/legal/general/licenses and, from cash.app/legal, also https://block.xyz/legal/licenses. State-specific disclosure headings on the bitcoin page (Connecticut, Maine, Minnesota, North Dakota, Rhode Island, Tennessee, Vermont, Washington) are disclosure text, not a supported-states list. **the Owner's jurisdiction is not named.** The page does not list excluded states for bitcoin buying.

3. **Block / Square Licenses**, https://block.xyz/legal/licenses and https://squareup.com/us/en/legal/general/licenses (NMLS 942933). **No jurisdiction row.** That is expected: the Owner's jurisdiction does not license money transmitters. Absence of a licence row is not a finding that bitcoin buying is or is not offered.

**Best evidence class:** official pages confirm US-resident eligibility and the existence of unnamed "Restricted Locations"; they do not confirm the Owner's jurisdiction. Third-party aggregators (for example cryptobystate) claim all 50 states plus DC; that remains a `[claim]`, as in the catalog.

**Catalog status stays NOT CONFIRMED** for Cash App bitcoin buying in the Owner's jurisdiction.

### 2.3 Bitstamp (Bitstamp USA) — NOT CONFIRMED
No current official Bitstamp or Bitstamp USA supported-states page, help article, or terms schedule naming the Owner's jurisdiction could be loaded.

Attempts on 2026-12-04 23:55–23:56 MST: curl of https://www.bitstamp.net/legal/, `/licenses/`, `/license/`, `/legal/licenses/`, `/en-us/legal/`, `/faq/`, and `/help/` each returned HTTP 200 with a 212-byte shell (the same pattern as the fee-schedule page, which needs a browser). `https://support.bitstamp.us/` failed TLS. WebSearch did not surface a current official help URL that lists US states. Firecrawl was not used on this follow-up: no working official state-list URL was identified, only empty shells and stale blog posts.

The one official Bitstamp page that does mention US states, successfully fetched, is stale:

- Blog, 6 July 2022, "Avalanche AVAX trading is Now Live for US Bitstamp Customers," https://blog.bitstamp.net/post/avalanche-avax-is-now-live-for-us-bitstamp/
- Quote: "Customers can now buy, sell, send, receive and store AVAX in all US states and territories*." Footnote: "* Not offered in the following states: Hawaii, Louisiana, Nevada and New Jersey."
- That list is more than four years old, is about one asset listing, and is not a current supported-states page. Not used as a 2026 the Owner's jurisdiction answer.

Third-party pages in 2026 (CryptoRestrictions, 10 Nov 2026; Blocklr, citing a Bitstamp FAQ, 30 Sep 2026; Datawallet, 2 Dec 2026) claim Bitstamp USA serves every US state except Hawaii and Nevada. Those are `[claim]`. The official FAQ those reviews cite was not fetched here.

**Catalog status stays NOT CONFIRMED** for Bitstamp USA in the Owner's jurisdiction. Best evidence class: third-party claim, plus a 2022 official footnote that is too old to rely on.

## 3. Catalog list updates (read these instead of the matching lines in the original)
- **the Owner's jurisdiction confirmed, official (add River):** Kraken, Coinbase (US-wide; official jurisdiction list not found), Binance.US, Gemini, Crypto.com, Robinhood, Strike, Swan, eToro US, Fidelity, **River**.
- **Not confirmed, unchanged by this addendum:** Cash App, PayPal, Venmo, Bitstamp USA, SoFi, Public, Webull, Schwab, OKX US, Coinbase's own jurisdiction list.
- **Not available, official (add Jupiter, firmer than the catalog's claim label):** Bitget, Bybit, **Jupiter Interface and Mobile App**, plus Changelly still a claim, ChangeNOW main site (US via Pro only).

## 4. Firecrawl
None on this follow-up. 0 credits.
