# Cost-rule amendment: Kraken Pro is the team's primary venue (decided by the Owner 2026-12-03 23:22 MST, relayed by Lead Brain)
- Written 2026-12-04T06:24:25Z UTC (2026-12-03 23:24 MST); chmod 444; sha256 logged in backtests/PREREG-LOG.md BEFORE any paper-fleet code was changed for it.
- Sits next to `COST-RULE-2026-12-03-2220.md` (sha256 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b). It REPLACES only that file's CEX pass/fail line. The DEX pass/fail line, the 2x hurdle, "strictest rule wins", and the results.json `cost_passfail` / `cost_sensitivity` objects stand.
- Applies to the paper fleet (backtests/paper-fleet) going forward from the first fleet run after this entry is logged. Past results, trades and rows are NOT rewritten. Existing open paper trades are re-scored under BOTH the old and the new rule and both are recorded (backtests/paper-fleet/rescore/).
- PAPER ONLY. No trades, no orders, no messages.

## New CEX PASS/FAIL cost (round trip, per trade)
cost = max( 2 x Kraken Pro entry-tier taker 0.80% per side + measured Kraken touch spread + size-aware slippage from walking the Kraken public book at the paper size , 0.70% RT floor )
- i.e. 1.60% + measured spread/slippage, taker-taker (about 1.60%+ RT). The 0.70% floor can never bind while Kraken taker is 0.80%/side, but stays in the formula.
- The result must also pass at 2x this pass/fail cost (Overseer 2 hurdle, unchanged).
- Strictest rule wins: the new cost is higher than the 22:20 CEX cost for every trade, so it supersedes it for pass/fail.
- Fee basis: Kraken Pro spot Tier 1 (entry tier) 0.40% maker / 0.80% taker. Verified snapshot: references/snapshots/2026-12-03-2258MST-kraken-pro-fees.html (sha256 ad117b429d9f0e054da1b6f95c6039b416e274c542dae1fcfb55fc1dff394c6b; fetched 2026-12-03 22:58:56 MST from https://www.kraken.com/pro/fees; also references/snapshots/2026-12-03-2258MST-kraken-pro-fees.meta.txt and fee-verification-note.md).
- Spread and slippage: measured by the fleet from Kraken PUBLIC data (Depth order book via the keyless public API, walked for the paper notional on each leg; touch spread = best ask minus best bid over mid). Coinbase public book is only a logged fallback if Kraken is unavailable for a symbol. Fill/mark reference prices use the Kraken book mid where possible. Candle bars used for signals and stop/target scans are unchanged (registered rule data source).
- No Binance data is used anywhere.

## SENSITIVITY only (never pass/fail), logged as `cost_sensitivity` / `pnl_<profile>` columns
- Kraken maker-maker 0.40% per side (0.80% RT) + measured spread/slippage (maker fills not demonstrated).
- Binance.US Advanced 0.14% RT BTC/ETH, 0.18% RT SOL (<= $10k clips), or measured if larger; plus its 2x.
- Lead Brain's venue reference `references/2026-12-03-venue-alternatives.md` (draft for overseer review): OKX US ~70 bps RT (0.35% taker x2), Bitstamp ~80 bps RT (0.40% taker x2), Kraken Pro ~160 bps RT (equals the new pass/fail fee basis). These are fee-based reference rows; each is logged as fee + the measured Kraken spread/slippage as a proxy, because those venues' own books are not measured by the fleet.
- Superseded 22:20 CEX pass/fail (Binance.US 0.02%/leg + measured, floor 0.70% RT, and its 2x) is kept as a reference column `legacy_2220` / `legacy_2220_2x` so old and new can be compared.
- Retained from the 22:20 note, unchanged: Binance.US simple Buy/Convert (null until measured), Kraken T1 mixed 1.20% row, Coinbase Advanced Intro.

## What does not change
DEX pass/fail = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2% per side), plus 2x hurdle (a separate, later DEX amendment will state the measured components). Risk limits, controls, strategy rules, verdict bar (plus the 2x condition) are unchanged.
