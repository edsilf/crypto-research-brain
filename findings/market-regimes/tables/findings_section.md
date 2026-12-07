## How results change with market conditions

### What we found (Dec 5, 2026, ~12:55 PM MST)

This breaks every finished backtest that had trade-by-trade data into rising, sideways and falling stretches. A stretch is rising when the coin's past 90 days were up more than 15%, falling when they were down more than 15%, and sideways otherwise. There's also a second view by calendar era. Each view is shown before fees and after Kraken costs. The labels use trailing or hindsight data, so this describes what happened. It isn't a signal.

- **Fees, more than crashes, explain most of the losses.** For the sized $1,000 books (four-mood, phi, pulse, Winter cycle, S1/S2), the trades before fees came out slightly positive in every mood. Summed across strategies, that was about +516% of the account in rising stretches, +122% in sideways and +173% in falling. Kraken costs on the same trades were about 5,590%, roughly 7× the market result.
- Of 100 strategy-and-mood cells, 44 were positive before fees and negative after. Only 10 stayed positive after Kraken fees. At a Binance.US-like ~0.10% round trip, 45 would be positive.
- **Crashes still hurt.** In the 2022 bear, only 1 of 19 strategies was positive even before fees, and in 2025–26 only 5 of 29. In the 2020–21 bull it was 14 of 17, and in 2023–24, 21 of 28.
- **Rising stretches, after fees:** Coinbase premium +11.4% per trade (61 trades), Pulse volume-spike daily +4.1% (47), SOL DEX volume +3.2% (37), weekly cross-section momentum +3.1% (288), stablecoin supply +1.9% (490). The long holds among these mostly matched what holding the coin did over the same days.
- **Sideways stretches, after fees:** Winter PHI-FULL +2.7% (31 trades, borderline), Pulse volume-spike daily +2.0% (38), S2 biweekly +0.15% (122). Stablecoin supply made +1.6% per trade before fees, while a random hold made about 0%.
- **Positive before fees, then sunk by costs:** the S1 family (V3 +0.63% per trade, S1 +0.35%), the four-mood calm leg +0.40%, S2 +0.49%, Winter PHI-FULL +0.55%, phi-nest +0.49%. Each would be roughly +0.03% to +0.5% per trade at a ~0.10% fee.
- Phi swing designs, pulse divergence, Fear & Greed and the 15-minute reversal were flat or negative even before fees, in every mood.

![Where the money went: market result in each mood (before fees) vs fees paid, per strategy family](../charts/12_fees_vs_market_by_family.png)

![Fee drag per strategy: before fees, at ~0.10% round trip, and at Kraken's ~1.6%](../charts/11_fee_drag_all_strategies.png)

![Average % per trade before fees, strategies × calendar eras](../charts/10_heatmap_gross_by_era.png)

![Bitcoin price shaded by market mood (trailing 90-day change)](../charts/01_regime_timeline_btc.png)

### Files

- Full report: [findings/market-regimes/REPORT.md](../REPORT.md). It has the tables for every strategy in every mood and era, the sets with no per-trade data, and the method.
- Rule written before results: `findings/market-regimes/REGIME-RULE.md`. Charts (16): `findings/market-regimes/charts/`. Tables and code: `findings/market-regimes/tables/`, `findings/market-regimes/code/`.

---

