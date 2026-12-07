# Binance.US Cryptocurrency Trading Fees (snapshot extract)

Source: official page https://www.binance.us/fees (canonical same URL).
Fetched: 2026-12-04 22:25:55 MST (HTTP Date Sat, 05 Dec 2026 05:25:55 GMT).
HTML snapshot: binanceus-fees-2026-12-04-2225MST.html (sha256 eec3c487173de43f18902517d25cde86b65bd491e0cba537edbe91ca5f42d01e, 211197 bytes).
Tool: keyless curl GET, no sign-in. Page commit 7cb01566f93c43eb9471cc965fa41ae299463dfe.

This file is a readable extract of the published Advanced (Spot) fee schedule. The HTML snapshot is the primary record. No Binance or Binance.US price data is included.

## Published base rates (Advanced / Spot)

From the page body (repeated on the official page):

- Tier 0 pair (currently BNB/USD only): flat **0% maker** and **0.01% taker**, regardless of 30-day trading volume.
- All other pairs (Tier I): **0% maker** and **0.02% taker**.
- On Tier I pairs, the taker fee lowers to **0.01%** once 30-day trading volume reaches **$500 million** or more.
- Maker fees stay **0%**, with no subscription fees or trading volume requirements.

Quoted sentence from the fetched page:

> Binance.US charges a flat 0% maker and 0.01% taker fee on the Tier 0 pair (currently BNB/USD only), and 0% maker and 0.02% taker on all other pairs. The 0.02% taker rate lowers to 0.01% once your 30-day trading volume hits $500 million or more.

## BNB discount and the VIP table

The page offers a **5% discount** when trading fees are paid in BNB (available BNB only; staked BNB cannot be used). 0.02% × 0.95 = 0.0190%, and 0.01% × 0.95 = 0.0095%. The VIP table on the page shows those discounted taker rates:

| VIP Level | 30d Trade Volume (USD) | Tier 0 maker | Tier 0 taker | Tier I maker | Tier I taker |
|---|---|---:|---:|---:|---:|
| VIP 1 | <$10K | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 2 | $10K - $50K | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 3 | $50K - $100K | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 4 | $100K - $1M | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 5 | $1M - $20M | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 6 | $20M - $100M | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 7 | $100M - $300M | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 8 | $300M - $500M | 0.0000% | 0.0095% | 0.0000% | 0.0190% |
| VIP 9 | ≥$500M | 0.0000% | 0.0095% | 0.0000% | 0.0095% |

The VIP table is labelled on the page next to "Use BNB to pay for fees, enjoy 5% off". The undiscounted published base rates in the page prose are 0%/0.01% (Tier 0) and 0%/0.02% (all other pairs).

Fee tier is based on 30-day trading volume, updated daily at 8:00 PM ET, per the page.

## Zero-fee pairs and other conditions

- There is **no pair with a 0% taker fee**. Maker is 0% on every Advanced (Spot) pair.
- The only named special pair is **BNB/USD (Tier 0)**, at 0% maker / 0.01% taker (0.0095% taker if paying in BNB).
- Buy, Sell, and Convert use a spread built into the price, not the maker-taker schedule. Those spreads are **not measured** here and are not used for the BUS_TT row.
- Bank transfer (ACH) deposit and withdrawal: free (not a trading fee).
- Crypto withdrawal fees are separate and are not used for the BUS_TT row.
- No subscription or membership fee.
- BitGo-powered accounts (the page names New York and North Carolina) have different withdrawal/convert fees; the Advanced (Spot) maker-taker table above is the one used for this cost row.

## What this snapshot does not include

- No Binance.US or global Binance price, candle, or order-book data.
- Global Binance (including data.binance.vision) remains banned.
