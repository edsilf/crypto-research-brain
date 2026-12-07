# NOTE CB23-COMMON-6-jurisdiction-venue-list: one jurisdiction venue list (supersedes NOTE 5's grouping only)

Written 2026-12-06 18:40 MST (America/Denver; the PREREG-LOG row time governs) by the Crypto Backtester. Source: Lead Brain, Dec 6, 2026 6:35 PM MST, "one jurisdiction venue list." Report spec only. No rule, grid, gate, window, split or cost-rule change. This is a new file. It does not edit NOTE 5 (locked, chmod 444) or any other CB-23 file. Another worker is building CB-23 code; this note is add-only.

This file is distinct from `NOTE-CB23-COMMON-6-event-extension-implementation.md` (already filed, event-extension implementation). The two files share the "NOTE 6" number in different filenames; they cover different subjects.

Read with NOTE 2, NOTE 4, and NOTE 5. Where this file and NOTE 5 disagree on jurisdiction grouping, this file governs. NOTE 4's Binance.US full-row rules (label, ranking by fee, never a gate) stay in force except where NOTE 5's group membership is replaced below.

## (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list)

One list for every venue table in this brain, including all CB-23 reports (the seven primaries and the widening extension):

1. Confirmed for the Owner's jurisdiction: Kraken Pro, Coinbase Advanced (venue status per owner), Gemini, Fidelity, and Binance.US (labelled "status per owner"). These form the jurisdiction-usable ranking group. Order inside the group: cheapest published taker fee first, same trade log at every venue.
2. Not confirmed: OKX US and Bitstamp. Keep them in the tables, marked "the Owner's jurisdiction not confirmed," after the confirmed group.
3. Crypto.com Exchange: keep it as "the Owner's jurisdiction not confirmed" unless its official page says otherwise. The Exchange supported-countries page fetched 2026-12-06 18:37:13 MST (https://crypto.com/exchange/supported-countries) was a JavaScript shell with no state list, so it stays "the Owner's jurisdiction not confirmed." (The Crypto.com App states page does name the Owner's jurisdiction; that is the App, not the Exchange.)
4. Kraken stays the only pass/fail venue (Kraken-primary cost row, 2x hurdle). Binance.US is never a gate and is never used to select a rule, a config, a coin or a leg. No verdict, Holm family, DSR count or catalog status depends on it. Table label: "venue table, descriptive; Kraken-primary remains pass/fail."
5. Binance (global) stays data-only. No bot opens an account or trades on Binance or Binance.US.

## What this changes from NOTE 5

NOTE 5 grouped Kraken Pro, Gemini, OKX US and Binance.US as the jurisdiction-usable set, and placed Coinbase Advanced and Bitstamp after the group as not confirmed. Under this file:

- Coinbase Advanced moves into the confirmed group (venue status per owner; Lead Brain's list).
- Fidelity is in the confirmed group (it was not in NOTE 5's group).
- OKX US moves out of the confirmed group and is marked "the Owner's jurisdiction not confirmed."

## Official pages re-read 2026-12-06 18:37 MST

Snapshots and shas: `references/2026-12-06-jurisdiction-venue-pages/` (FETCH-LOG.md, SHA256SUMS.txt). curl only.

- Kraken (https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states, HTTP 200): does not offer services to residents of New York and Maine. the Owner's jurisdiction is not excluded.
- Binance.US (https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions, HTTP 200, stamp November 4, 2026): the Owner's jurisdiction is named under Supported States and Regions.
- Gemini (https://www.gemini.com/areas-of-availability/jurisdiction-us, HTTP 200): "Gemini is available in the Owner's jurisdiction."
- Fidelity Crypto (https://www.fidelity.com/crypto/help/account-basics/availability-by-state, HTTP 200): "In the Owner's jurisdiction, Fidelity Digital Assets provides custody and trading of cryptocurrencies in Fidelity Crypto accounts and Fidelity Crypto IRAs."
- Coinbase licenses and US user agreement (https://www.coinbase.com/legal/licenses and https://www.coinbase.com/legal/user_agreement/united_states, both HTTP 200): the word "the Owner's jurisdiction" does not appear in either saved HTML. Confirmation of Coinbase Advanced for this list is the Owner's use plus Lead Brain's 6:35 PM statement, not a Coinbase state table read today.
- OKX US (https://www.okx.com/en-us/help/us-licenses, HTTP 200): does not provide services to residents of New York, American Samoa, Guam, Northern Mariana Islands, and the U.S. Virgin Islands. the Owner's jurisdiction is not in that exclusion. The license-table state codes on the same page do not include jurisdiction. This is not treated as a statement that OKX is unavailable in the Owner's jurisdiction, and the venue is still "the Owner's jurisdiction not confirmed."
- Bitstamp (https://www.bitstamp.net/legal/usa-inc/): fetch refused (Incapsula challenge; WebFetch also got a browser check). NEEDS_BROWSER. Still "the Owner's jurisdiction not confirmed."

No fetched official page said a confirmed venue is unavailable in the Owner's jurisdiction. Nothing was silently dropped.
