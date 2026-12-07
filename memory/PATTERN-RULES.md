# Loss-memory pattern tags — fixed, coded, deterministic rules

- Written: 2026-12-04 11:11 America/Denver (MST, UTC-7)
- Code: `memory/pattern_rules.py` (this document is the spec; the code is the implementation)
- Use: tag each row in `memory/losses.csv` with exactly one `pattern_tag`
- Facts are computed only from data available at `entry_time` (no lookahead)
- Unknown fields are the string `missing`. Values are never guessed or invented.

## Data sources (entry-time only)

- OHLC: local archive `raw/history/coinbase/` (1h for BTC, ETH, SOL; 1d for the archive USD books) and `raw/history/kraken/` as a fallback when Coinbase has no bar at or before entry. A bar is usable only if its period **end** is `<= entry_time` (the bar has closed). The last such bar is used. Kraken `XBT` maps to BTC, `XDG` to DOGE.
- Spread: last row in `backtests/_shared/spread_log.csv` with timestamp `< entry_time` for the same asset (Kraken preferred). The `utc` column is UTC even when it has no timezone suffix. If no such row exists, spread is `missing`.
- Event calendar: `backtests/2026-12-03-macro-fomc-cpi-nfp/data/events.csv` (FOMC / CPI / NFP). Each row's `date` + `time_et` is parsed as America/New_York and converted to America/Denver. The event-day flag is `yes` when the entry's America/Denver calendar date equals that event's America/Denver calendar date, else `no`. If the calendar file cannot be read, the flag is `missing`.
- Time of day: hour 0–23 in America/Denver at `entry_time`.

If a needed series has a gap or does not exist for that coin and time, the affected fact is `missing`.

## Market-fact definitions

Trend bucket (lookback = 24 hours when hourly bars exist, else 1 daily bar vs the daily bar 1 day earlier):

- Let `r` be (last closed close / close at lookback) - 1
- `up` if `r >= +0.010` (1.0%)
- `down` if `r <= -0.010`
- `flat` if `-0.010 < r < +0.010`
- `missing` if either close is unavailable

Volatility bucket:

- Hourly coins: let `s24` be the sample standard deviation of the last 24 simple hourly close-to-close returns whose bar ends are `<= entry_time`. Let `s168` be the same over the last 168 hourly returns (7 days).
  - `high` if `s24 >= 1.5 * s168`
  - `low` if `s24 <= 0.7 * s168`
  - `normal` otherwise
- Daily-only coins: `s5` over the last 5 daily returns, `s20` over the last 20 daily returns, same 1.5 / 0.7 thresholds.
- `missing` if either window cannot be filled

Recent move:

- Hourly coins: last closed 1h simple return ending `<= entry_time`
- Daily-only: last closed 1d simple return ending `<= entry_time`
- Stored as a decimal (e.g. -0.0123) or `missing`

Spread: `spread_bps` from the last pre-entry spread_log row, or `missing`.

## Pattern tags (exactly one; first match in this list wins)

The list is a fixed priority order. "First in time" is implemented as this order: tags that can be known from earlier-available conditions (calendar day, then pre-entry spread, then the move already printed at entry, then the pre-existing trend, then the pre-existing vol regime) are checked first. The first rule that is true assigns the tag. Later rules are not considered.

1. `event_day_entry` — event-day flag is `yes`
2. `wide_spread` — spread_bps is measured and `>= 20.0`
3. `large_prior_move` — recent_move is measured and `abs(recent_move) >= 0.030` (3.0%)
4. `against_trend` — trend is `up` or `down`, and the side is opposite (`long` when trend is `down`, or `short` when trend is `up`)
5. `high_vol` — vol bucket is `high`
6. `residual` — trend, or recent_move, or spread, or event-day flag is measured, but rules 1–5 did not match
7. `missing` — none of the facts needed for rules 1–6 were measured (default when everything required is `missing`)

## Lessons (deterministic templates; no free-form judgement)

- `event_day_entry`: "Entry fell on a pre-registered FOMC/CPI/NFP calendar day in America/Denver."
- `wide_spread`: "Entry-time quoted spread was at least 20 bps."
- `large_prior_move`: "A move of at least 3% was already in place at entry (1h when hourly bars exist, else 1d)."
- `against_trend`: "The side was opposite the pre-entry 24h (or 1d) trend bucket."
- `high_vol`: "Pre-entry realized volatility was high versus its recent baseline (1.5x)."
- `residual`: "A loss with measured entry-time facts that did not match an earlier pattern rule."
- `missing`: "Required entry-time market facts were not measured; no pattern was assigned."

## Record identity and hook

`record_id` is `L-` plus the first 16 hex characters of sha256(method `|` coin `|` side `|` entry_time `|` exit_time `|` net_usd). Collision suffix `-<n>` is added only if needed.

New paper losses are appended by `memory/append_loss.py`, called from the fleet after a closed fill with primary `pnl < 0`. Existing rows are never deleted. Schema changes use an archive + carry-over copy.
