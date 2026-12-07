# Four-mood regime switching

- **Status:** idea, queued after low-fee scalping
- **Approved by:** The Owner, 2026-12-04 18:35 MST (t255u)
- **Source:** a "quant prompt for Claude" image the Owner shared (t254u). Its exam matches our gate.

## Rules (fixed by prereg/amendment before any outcome)
Each bar is labelled using only earlier data:
- CALM: low volatility and a clear trend. Trend-follow with a trailing stop.
- RANGING: low volatility, no trend. Mean-revert at the band edges with tight stops.
- NERVOUS: volatility rising fast. Half size, wider stops, fewer entries.
- FREE FALL: a sharp drop with volatility in its top 10%. No new trades, exits only.
- If the signals conflict, the label is UNKNOWN and nothing opens. The label only changes after 3 bars agree.
- Inputs: trend slope, ATR percentile, drawdown from the 20-day high.

Plain-code kill switch: 15% drawdown from peak, 3% daily loss, 3 losses in a row, max 3 open, data at most 2 bars old.
Test on ten-year data, BTC/ETH/SOL plus the basket, with Kraken costs as the main row and Hyperliquid fees as sensitivity. Ablations: the regime filter on S1/S2 versus the regime filter alone.
