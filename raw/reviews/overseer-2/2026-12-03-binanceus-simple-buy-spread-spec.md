---
author: Crypto Overseer 2
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
status: measurement-spec (no data collected yet)
related_review: <brain-root>/raw/reviews/overseer-2/2026-12-03-batch-06-venue-fees-review.md
purpose: Measure the hidden spread on Binance.US Buy/Sell/Convert (One Click Buy/Sell, OCBS) so the Backtester can add a second cost profile alongside the Advanced all-in defaults.
safety: Never confirm a trade. No orders. No fund moves. No accept-quote or place-order API calls.
---

# Binance.US simple Buy/Sell/Convert spread measurement spec

The Owner uses **both** venue interfaces. Advanced/Spot trades use the adopted all-in defaults in `fees.md` (BTC/ETH 0.14% RT, SOL 0.18% RT, survive 2x; other names need a pair-specific depth walk). This spec is only for the **simple Buy/Sell/Convert** screen, where the official fees page says the cost is "a spread built into the price rather than a maker-taker fee," shown on Preview Purchase, size not disclosed.

**Until a sample that meets the design below is in hand, the simple screen is not backtestable.** Do not copy the Advanced 0.14%/0.18% figures onto it, and do not treat a 0% published maker/taker rate as the all-in cost.

## 1. Safety

- Open the Preview Purchase (or Sell / Convert preview) screen only. **Never press Confirm, Buy, Sell, Convert, or any equivalent.**
- Do not call `POST /sapi/v1/otc/orders`, `POST /sapi/v1/convert/acceptQuote`, or any other accept/place endpoint.
- Do not move funds, change payment methods in a way that charges a card, or leave a preview that auto-submits.
- A browser helper, if used, may read the preview DOM and take a screenshot. It must have no click or submit path to confirm.
- If a quote becomes executable (a `quoteId` that the official docs say can be passed to an order endpoint), **do not send it anywhere that can place an order.** Discard that method and use the on-screen preview instead.
- Payment method for every quote in this sample: **available USD or crypto balance**, not debit/credit, Apple Pay, or Google Pay. Card rails carry a separate 3.99% fee on Binance.US and would contaminate the spread sample.

## 2. How to capture the quote

A logged-in Binance.US session is required. There is **no public, unauthenticated quote** for this screen.

### 2.1 Preferred method: Preview Purchase, no confirm

Two acceptable ways to record the same screen:

1. **Manual capture by the Owner.** On Buy, Sell, or Convert, enter the pair, side, size, and payment method (USD/crypto balance). Open Preview Purchase. Screenshot the full preview (quoted price, you pay, you receive, any fee line, any spread line, payment method, and any expiry or countdown). Write down the local time to the second (America/Denver) at the moment the preview is showing that price.
2. **Browser helper on the Owner's already logged-in session.** The helper reads the preview fields and the wall-clock time. It must not press confirm, and it must not store session cookies or API keys off the machine beyond what is needed to parse that one preview.

Record, from the preview itself:

- `interface`: Buy, Sell, or Convert
- `side`: buy or sell (Convert: state from-asset and to-asset; treat USD→crypto as a buy and crypto→USD as a sell)
- `pair` and the quoted asset
- `quote_price` (the price used to convert notional to units; if the screen does not print a unit price, infer it as in §4)
- `you_pay_amount` / `you_pay_asset`
- `you_receive_amount` / `you_receive_asset`
- `fee_line_amount` / `fee_line_asset` if shown, else `none_shown`
- `spread_line` if shown separately, else `bundled_in_price`
- `payment_method`
- `quote_shown_at_mst` and `quote_shown_at_utc_ms` if the page exposes one
- `quote_expires_at` or countdown, if shown
- A screenshot path or hash

### 2.2 Public and signed APIs: what exists, and what not to use

Checked 2026-12-03 22:19:33 MST against `api.binance.us` and the official Binance.US API docs (https://docs.binance.us/):

| Endpoint | Auth | What it is | Use for this measurement? |
|---|---|---|---|
| `GET /api/v3/ticker/bookTicker` and `GET /api/v3/depth` | Public, no key | Order-book mid and depth | **Yes**, for the contemporaneous mid (§3) |
| `GET /sapi/v1/ocbs/quote` or `/api/v3/ocbs/quote` | — | **Not found** (HTTP 404 on an unauthenticated GET tonight) | No |
| `GET /sapi/v1/ocbs/orders` | Signed (unauthenticated GET tonight returned `{"code":-2014,"msg":"API-key format invalid."}`) | **Order history** of already submitted OCBS trades, not a live preview | **No** as a primary method. Do not place orders to populate it. Past fills may be a later supplement only if a contemporaneous mid can be reconstructed, which this spec does not assume. |
| `POST /sapi/v1/otc/quotes` | Signed HMAC | Official "request for quote." If the account has enough `fromCoin`, the response includes a `quoteId` that **can be passed to `POST /sapi/v1/otc/orders` to execute.** If balance is insufficient, docs say the payload is informational and has no `quoteId`. Examples on the docs are crypto-to-crypto (e.g. BTC/USDT, SHIB/KSHIB), so this may **not even be the same product** as the fiat simple Buy screen. | **Do not use** for this sample. It can mint an executable quote, and it may not match OCBS. |
| `POST /sapi/v1/convert/getQuote` (international Binance Convert) | — | **Not on api.binance.us** (HTTP 404 tonight) | No |

Conclusion: measure the simple screen from the **logged-in Preview Purchase UI**. Do not build the sample on a signed quote API.

## 3. How to capture mid at the same moment

Use the public book, not a Coinbase or Kraken mid, and not a Binance.com mid.

- Primary: `GET https://api.binance.us/api/v3/depth?symbol={PAIR}&limit=20` (or 100). Mid = `(best_bid + best_ask) / 2` from that book. Also store best bid, best ask, bid/ask size at the touch, and the response time.
- Acceptable companion: `GET https://api.binance.us/api/v3/ticker/bookTicker?symbol={PAIR}`. Depth is preferred, because a dust-sized touch can move. Tonight's work showed a 13-second gap between two depth pulls was already enough for the book to change, and a bookTicker-only touch understated executable book cost.
- Also call `GET https://api.binance.us/api/v3/time` so the mid has an exchange server clock as well as the local clock.
- **Timestamp match:** the mid request must start within **5 seconds** of `quote_shown_at`. Prefer same second. If the mid's server time or local receipt is **more than 10 seconds** from the quote timestamp, **discard and recapture both**. Do not interpolate mids.
- Record `mid_lag_seconds`. If a preview refreshes while the mid is in flight, discard and start over (§5).

Pair symbols must be the Binance.US book symbol that corresponds to the preview asset (for example BTCUSD for a USD↔BTC buy/sell). If the Owner previews a pair that has no USD book (for example a USDT-only listing), use that book's mid and say so; do not silently substitute BTCUSD.

## 4. Formula

Let `mid` be the contemporaneous Binance.US mid from §3.

If the preview prints a unit `quote_price` in USD per unit of crypto, use it. If it only prints notionals, infer:

- **Buy** (USD or stable in, crypto out): `quote_price = you_pay_usd / you_receive_crypto`
- **Sell** (crypto in, USD or stable out): `quote_price = you_receive_usd / you_pay_crypto`

If `you_pay` or `you_receive` already subtracts or adds a separate fee, also compute a **gross** unit price from the residual (crypto or USD before the fee line) and store both.

Spread versus mid (this is the hidden markup, in decimal and in bps):

- Buy: `spread = (quote_price - mid) / mid` ; `spread_bps = spread × 10,000`
- Sell: `spread = (mid - quote_price) / mid` ; `spread_bps = spread × 10,000`

A positive number means the customer did worse than mid. A negative number is possible and should be kept, not clipped; it is still part of the distribution.

**All-in premium** (what the Backtester should eventually use), so a separate fee line is not missed or double-counted:

- Buy: `all_in = (total_usd_debited / crypto_credited - mid) / mid`
- Sell: `all_in = (mid - total_usd_credited / crypto_debited) / mid`

`total_usd_debited` (or credited) is the change in the user's USD, including any fee line denominated in USD. If the fee is charged in crypto, include it in the crypto leg. If no fee line is shown, `all_in` equals `spread` by construction; still store `fee_line_amount = none_shown`.

Do not add the Advanced 0.02% taker fee on top of this. The official page says simple Buy/Sell/Convert is a spread product, not maker/taker. If a fee line appears, it is already in `all_in`.

## 5. Expired or refreshed quotes

- The recorded quote must be the one **on screen at the mid-capture instant**. If the preview refreshes or the countdown resets, throw away the previous numbers and recapture quote + mid as a new row.
- If the quote expires before the mid is in hand, discard. Do not confirm in order to "lock" a price.
- If the Owner or the helper edits size, asset, or payment method, that is a new quote.
- Rows with `mid_lag_seconds > 10` are invalid.
- Do not average two successive previews into one row.

## 6. Sample design

Pre-register the grid. Do not drop quiet hours after seeing them, and do not keep only the tight prints.

**Pairs.** BTC, ETH, and SOL, plus **two small-cap names the Owner actually buys on the simple screen** (name them before collecting; they must be listed Binance.US pairs with a live two-sided USD or USDT book). Do not substitute an unlisted or DEX-only token. If he does not buy small caps on this screen, say so and run the majors only; do not invent names.

**Sides.** Buy and sell for each pair (and Convert, if he uses it, as a separate `interface` with the same sides).

**Sizes.** $25, $100, $500, and $1,000, plus one larger clip that matches a size he actually uses if that is above $1,000 (record the exact notional). Sizes are USD notional on the USD leg.

**Times.** At least **three calendar days**, and on each day at least one print in each of:

- a quiet overnight or early-morning Denver window
- a New York morning window (including around 10:00 ET)
- the 15:00–16:00 ET window
- a **volatile** window: either a scheduled macro print (for example a CPI/FOMC/NFP release), or a 5-minute realized-vol window in the top quartile of the prior 30 days for that pair

**Minimum sample per cell.** A cell is `(pair, side, size, interface)`.

- Provisional cost profile: at least **10** valid rows per cell, over at least three days, before a **p75** may be quoted, and that p75 is labelled provisional.
- Adopted cost profile: at least **20** valid rows per cell, including at least **5** from volatile windows, before a **p90** may be used as the Backtester default.
- If a cell cannot be filled (preview unavailable, book missing, or size rejected), mark the cell `not_executable` and do not copy another cell's percentile onto it.

## 7. Output CSV schema

One row per valid (or explicitly invalid) quote. File name suggestion: `binanceus-simple-spread-YYYY-MM-DD.csv`. Times in America/Denver, plus UTC ms.

```
sample_id
captured_by                 # owner_manual | browser_helper
interface                   # buy | sell | convert
side                        # buy | sell
pair                        # e.g. BTCUSD
payment_method              # usd_balance | crypto_balance | (reject card)
size_usd
you_pay_amount
you_pay_asset
you_receive_amount
you_receive_asset
quote_price
fee_line_amount             # numeric or empty
fee_line_asset              # or none_shown
spread_line_shown           # bundled_in_price | numeric text | none_shown
quote_shown_at_mst
quote_shown_at_utc_ms
quote_expires_at_mst        # empty if not shown
mid
best_bid
best_ask
touch_bid_qty
touch_ask_qty
mid_source                  # depth | bookTicker
mid_captured_at_mst
mid_server_time_utc_ms
mid_lag_seconds
spread                      # decimal, §4
spread_bps
all_in                      # decimal, §4
all_in_bps
valid                       # Y | N
invalid_reason              # empty, or stale_mid | refreshed | expired | card_rail | missing_fields | ...
screenshot_path
notes
```

Keep invalid rows in a side file or with `valid=N` so the discard rule is auditable. Do not include API keys, session cookies, or account numbers.

## 8. How to set the Backtester cost profile

- **Until this sample exists, the simple screen is not backtestable.** No placeholder spread may be invented, and the Advanced 0.14%/0.18% RT defaults may not be reused as a stand-in.
- When a cell meets the §6 minimum, the default all-in cost for that cell is a **conservative percentile, not the mean**: **p90** of `all_in` once n ≥ 20; a **provisional p75** only while 10 ≤ n < 20. Report p50 and p90 alongside, for context, but do not pass a test on the mean or the median.
- Every simple-screen backtest must also survive a **2x hurdle** on that percentile (the same rule as Advanced). A result that only works at p50, or only at 1x, is not a pass.
- If a later cell's p90 is higher than the current default, tighten to the new p90. Do not loosen a default because a quieter week printed a lower mean.
- If p90 at a given size is extreme, or previews fail, treat that pair/size as not executable on the simple screen. Do not average it into BTC's default.
- Round-trip simple-screen cost, when both legs use this interface, is buy all-in + sell all-in for that pair and size (each at its percentile), then survive 2x that sum. Do not assume a symmetric spread.
- Advanced and simple are **two separate cost profiles**. Tag every backtest with the interface. A strategy that would be executed on the simple screen must use the simple profile, or it does not count.

## 9. Open questions to resolve during collection (not blockers for starting)

- Confirm the two small-cap names the Owner actually buys on this screen, if any.
- Confirm whether he uses Convert as well as Buy/Sell, and which sizes he actually types.
- If the preview unit price disagrees with `you_pay / you_receive`, keep both and use all-in from the cash-and-units fields.
