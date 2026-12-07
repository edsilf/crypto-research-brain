# Binance.US fee source and BUS_TT cost-row definition

BUS_BASE_TAKER_PCT: 0.02%

The line above is the machine-readable base-tier Advanced (Spot) taker fee per side, as a percent, for all pairs other than Tier 0 (BNB/USD). It is 0.02, taken from the official page check at 2026-12-04 22:25:55 MST. Winter-cycle and phi guards parse this line. This file is the sole copy of BINANCEUS-FEES.md (the earlier identical copy at backtests/lookback-2026/terms/ was removed so a two-copy guard will not refuse).

Written 2026-12-04 22:28 MST (America/Denver, box clock) by Crypto Backtester. This file defines a **fee / cost row only**. It does not authorize Binance or Binance.US price data. Global Binance (including data.binance.vision) remains banned. Kraken stays the primary pass/fail row; Binance.US rows are sensitivity / descriptive only and never rescue a failure.

Authority: decisions.md, 2026-12-04 22:26 MST — the Owner approves Binance.US fees as a cost row (t278 widget).

## 1. Official source and check time

- URL (official Binance.US fee page): https://www.binance.us/fees
- Canonical URL on the page: https://www.binance.us/fees
- Check time: **2026-12-04 22:25:55 MST** (America/Denver). This is the HTTP `Date` on the successful keyless curl (`Sat, 05 Dec 2026 05:25:55 GMT`).
- HTTP status: 200
- Tool: `curl -sS -L`, keyless GET, no sign-in. User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36
- Page commit attribute: `7cb01566f93c43eb9471cc965fa41ae299463dfe`

Snapshots (content-identical copies in both places):

| file | path | sha256 | bytes |
|---|---|---|---:|
| HTML snapshot | backtests/_shared/fees/binanceus-fees-2026-12-04-2225MST.html | eec3c487173de43f18902517d25cde86b65bd491e0cba537edbe91ca5f42d01e | 211197 |
| HTML snapshot (copy) | backtests/lookback-2026/terms/binanceus-fees-2026-12-04-2225MST.html | eec3c487173de43f18902517d25cde86b65bd491e0cba537edbe91ca5f42d01e | 211197 |
| curl meta | backtests/_shared/fees/binanceus-fees-2026-12-04-2225MST.meta.txt | 003a05d8ba5dc78207f5715f931d9c0a8d3038fe85d7a48a7cd51694625ace00 | |
| readable extract | backtests/_shared/fees/binanceus-fees-2026-12-04-2225MST.md | 4d7244ee6312831065c3ec4263c03a580d2ad2888a6f9c45533b481ee2749e21 | |

A prior snapshot at references/snapshots/2026-12-03-2258MST-binanceus-fees.html (sha256 94a7884db8c4fe7c2da27e1ed51eeea10f438dc32268fece26f73d42e4ca1bff, also 211197 bytes, same page commit) has the same published rate strings. The new HTML sha256 differs (dynamic page payload). This file uses only the 22:25:55 MST fetch, not a remembered number.

## 2. Base-tier maker and taker fees per side (Advanced / Spot)

Taken from the official page prose, not from the BNB-discounted VIP table:

- **Tier 0** (currently BNB/USD only): maker **0%** per side, taker **0.01%** (0.0001) per side. Flat; not volume-dependent.
- **All other pairs (Tier I)**, including BTC, ETH and SOL used in current preregs: maker **0%** per side, taker **0.02%** (0.0002) per side.
- The Tier I taker fee lowers to 0.01% only after 30-day trading volume of $500 million or more. That volume is not assumed. The **base-tier** taker used below is **0.02%**.

Quoted from the fetched page:

> Binance.US charges a flat 0% maker and 0.01% taker fee on the Tier 0 pair (currently BNB/USD only), and 0% maker and 0.02% taker on all other pairs. The 0.02% taker rate lowers to 0.01% once your 30-day trading volume hits $500 million or more.

The page also offers a 5% discount when fees are paid in BNB (0.02% × 0.95 = 0.0190%; 0.01% × 0.95 = 0.0095%). The VIP table on the page shows those discounted taker rates for VIP 1–8, and 0.0095% taker on Tier I at VIP 9 (≥ $500 million). **BUS_TT does not take the BNB discount** and does not assume VIP 9.

## 3. Zero-fee pairs and conditions

- Maker is **0%** on every Advanced (Spot) pair, with no subscription fee and no volume requirement.
- **No pair has a 0% taker fee.** The only named special pair is BNB/USD (Tier 0) at 0.01% taker.
- Buy / Sell / Convert uses a spread built into the price, not the maker-taker schedule. Those spreads are **not measured** and are not used for BUS_TT.
- Deposit/withdrawal fees (ACH free, crypto withdrawal dynamic, BitGo-state withdrawal 0.05%, etc.) are not trading fees and are not used for BUS_TT.

## 4. BUS_TT row definition (sensitivity / descriptive only)

For any coin that is not the Tier 0 pair BNB/USD:

- `BUS_TT` = 2 × base taker + the same measured Kraken spread/slippage proxy the prereg already uses
  - 2 × 0.0002 = **0.0004** round-trip fee
  - plus measured Kraken buy + sell mid-to-VWAP cost at 300 USD from `kraken_touch_spread_2026-12-03.csv` (sha256 fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581)
- `BUS_TT_2X` = 2 × BUS_TT
- Half of the RT is charged at entry and half at exit, on notional, matching each prereg's existing cost arithmetic (`c = RT/2` per side).
- Coins with no Kraken measurement: fee only (BUS_TT = 0.0004), labelled **lower bound**.
- The 0.70% team floor is **not** applied to BUS_TT. That floor stays on the Kraken primary pass/fail row.
- Kraken remains the primary pass/fail row. BUS_TT and BUS_TT_2X are sensitivity / descriptive only and never a verdict row.

Computed RT for the three coins named in the four-mood and pulse preregs (measured Kraken RT = BTC 5.6828 bps, ETH 2.5796 bps, SOL 2.9840 bps):

| coin | 2 × 0.02% taker | measured Kraken RT | BUS_TT | BUS_TT_2X |
|---|---:|---:|---:|---:|
| BTC | 0.0004 | 0.00056828 | 0.00096828 | 0.00193656 |
| ETH | 0.0004 | 0.00025796 | 0.00065796 | 0.00131592 |
| SOL | 0.0004 | 0.00029840 | 0.00069840 | 0.00139680 |
| unmeasured coin | 0.0004 | not measured | 0.0004 (lower bound) | 0.0008 (lower bound) |

Other coins that appear in a prereg and that have a row in the same Kraken CSV use the same formula: BUS_TT = 0.0004 + (max buy_cost_bps_usd300 + max sell_cost_bps_usd300) / 1e4.

BNB/USD (Tier 0) is not in the current families. If a later test needed it, the fee leg would be 2 × 0.01% = 0.0002 plus the same spread proxy, by a dated amendment. It is not used here.

## 5. What this file does not do

- Does not change any locked prereg in place. Locked preregs receive this row only by dated amendment.
- Does not re-run any finished or locked backtest.
- Does not fetch or use Binance / Binance.US prices.
