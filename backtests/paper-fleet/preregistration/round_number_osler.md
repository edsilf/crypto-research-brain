# Pre-registration: round_number_osler v1 (experimental, segment cex)

- Registered: 2026-12-04T05:27:08Z UTC (2026-12-03 22:27 MST), before any code ran for this method.
- Rules SHA-256: `4bfc7a6300df2c00fad2c9a17c97227471c974d4e1acf900915882ae5b08e0f4` (sha256 of the canonical JSON below, sort_keys=True)
- Module source SHA-256 (informational): `d6519a2ac65505d8663c8df2954fa1df7e5a58fc87fb3872bfe60651cbf45071`
- PAPER ONLY. No real orders; public market-data endpoints only; no Binance price data.
- IMMUTABLE: this file is read-only and its file hash is in backtests/PREREG-LOG.md. Changes go in a dated amendment (preregistration/amendments/) or a new method version.

## Description
Osler-style round-number clustering on BTC/ETH/SOL (paper only): BOUNCE at a round level (orders/take-profits cluster at round numbers, Osler 2000) vs BREAK through it (stop-losses cluster just beyond round numbers, Osler 2003), with our stop placed just BEYOND the level, never on it. Random-level control: identical rules on a density-matched grid (same spacing) shifted by a random offset, in book 'random_level'.

## Exact rules (canonical spec)
```json
{
  "category": "experimental",
  "description": "Osler-style round-number clustering on BTC/ETH/SOL (paper only): BOUNCE at a round level (orders/take-profits cluster at round numbers, Osler 2000) vs BREAK through it (stop-losses cluster just beyond round numbers, Osler 2003), with our stop placed just BEYOND the level, never on it. Random-level control: identical rules on a density-matched grid (same spacing) shifted by a random offset, in book 'random_level'.",
  "extra_books": [
    "random_level"
  ],
  "method": "round_number_osler",
  "rules": {
    "ATR": "ATR(14) on closed 1h bars",
    "bounce_long": "prev close > L, bar low <= L (traded through), bar low > L - 0.25 ATR (stop zone not hit), bar close > L -> long",
    "bounce_short": "prev close < L, bar high >= L, bar high < L + 0.25 ATR, bar close < L -> paper short",
    "break_long": "prev close < L and bar close >= L + 0.25 ATR -> long",
    "break_short": "prev close > L and bar close <= L - 0.25 ATR -> paper short",
    "difference_from_spec_A": "paper fleet extension: trades both bounce and break, paper shorts allowed, SOL included, no 50-day trend filter, target 2R; Spec A's own offline test is separate (backtests/2026-12-03-round-number-levels)",
    "level_choice": "of all levels satisfying a rule, the one nearest the bar close; break preferred on ties",
    "levels": "exact multiples of step: BTC $1,000, ETH $100, SOL $1; subgroup tag 'major' = multiple of 5 x step",
    "random_level_control": "same rules on levels (k + u) x step, u ~ U(0.2, 0.8) drawn per coin per UTC day from sha256(coin|day|round-level-offset); book random_level (controls.csv), equity_curve.random_level",
    "sides": [
      "long",
      "short (paper)"
    ],
    "source": "Researcher's locked Spec A (raw/research/batch-04-phi-test/backtest-specs.md, sha256 32945505...) for levels, stop hygiene and placebo; Osler 2000/2003 via raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md",
    "stop": "just beyond the level: long L - 0.25 ATR, short L + 0.25 ATR (never exactly at the round number)",
    "target": "2.0 R from the reference price (R = |price - stop|); R:R >= 1.5 re-checked after measured costs",
    "time_stop": "48 h",
    "timeframe": "1h closed bars; decision each run on the latest closed bar (closed <= 2 h ago), once per bar per coin",
    "universe": [
      "BTC",
      "ETH",
      "SOL"
    ]
  },
  "shared": {
    "cex_universe": {
      "alts": [
        "XRP",
        "DOGE",
        "ADA",
        "AVAX",
        "LINK",
        "LTC",
        "DOT",
        "BCH",
        "UNI",
        "AAVE",
        "SUI",
        "XLM",
        "BONK",
        "WIF",
        "TRUMP",
        "PEPE"
      ],
      "majors": [
        "BTC",
        "ETH",
        "SOL"
      ],
      "pricing": "Coinbase Exchange public candles/book; Kraken public fallback; never Binance price data"
    },
    "controls": {
      "baseline": "equal-weight buy-and-hold of the method's universe from its first run (costs per the segment model on entry); for DEX, re-formed only when the memecoin rotation changes",
      "random_control": "for every strategy entry, one entry on a uniformly random coin of the same universe (seed = sha256(trade_id)), same side, same stop and target distance in %, same max holding time, same 0.5% risk sizing on its own $1,000 book"
    },
    "costs": {
      "binding_rule_file": "backtests/COST-RULE-2026-12-03-2220.md",
      "binding_rule_sha256": "924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b",
      "book_depth": "if the visible book (Coinbase 50 levels) cannot fill the size, the remainder is priced at the last level and flagged",
      "excluded": "instant-buy / Kraken+ / simple-app routes as pass/fail; Coinbase Exchange table; fees.md line 467 ignored per the cost rule",
      "fills": "gross at the reference (CEX market: live book mid; stop/target fills: the level; DEX: DexScreener mid); each profile charges its own round-trip cost, half booked at entry (entry leg measured twice) and trued up at exit with both measured legs",
      "model": "PASS/FAIL = max(Binance.US taker fee both legs 0.04% + full bid-ask spread + size-aware slippage measured by walking the live Coinbase Exchange L2 book (Kraken Depth fallback) for the paper size at each fill, 0.70% RT); must also pass at 2x. Sensitivity rows (never pass/fail): binanceus_advanced (0.14%/0.18% RT defaults or measured if larger, + 2x), binanceus_buy_convert (null), kraken_t1 taker/mixed/maker, coinbase_adv_intro. Venue basis vs Binance.US not measured (no Binance data used).",
      "profiles": {
        "binanceus_advanced": "SENSITIVITY: Binance.US Advanced: max(0.14% RT BTC/ETH | 0.18% RT SOL, 0.04% fees + measured); other pairs 0.04% + measured pair walk",
        "binanceus_advanced_2x": "SENSITIVITY: 2 x binanceus_advanced",
        "binanceus_buy_convert": "SENSITIVITY: Binance.US simple Buy/Convert: NULL until Overseer 2's spread-measurement spec lands",
        "coinbase_adv_intro": "SENSITIVITY: Coinbase Advanced US Intro 0.50% maker / 0.90% taker per side, taker-taker 1.80% RT + measured",
        "kraken_t1_maker": "SENSITIVITY: Kraken Pro T1 maker-maker 0.80% RT + measured (maker fills not demonstrated)",
        "kraken_t1_mixed": "SENSITIVITY: Kraken Pro T1 maker-in/taker-out 1.20% RT + measured (maker fills not demonstrated)",
        "kraken_t1_taker": "SENSITIVITY: Kraken Pro T1 taker-taker 1.60% RT + measured spread/slippage",
        "passfail": "max(Binance.US taker both legs 0.04% + measured spread + size slippage, 0.70% RT)",
        "passfail_2x": "2 x pass/fail cost (Overseer 2 hurdle)"
      },
      "stop_fill_note": "stop/target fills found in a bar scan are costed with the book snapshot taken at the processing run (logged book_ts)"
    },
    "no_lookahead": "decisions use closed 1h bars (open + 3600 <= decision time) and prices/books/trades observed at decision time only",
    "risk": {
      "bankroll_usd": 1000.0,
      "daily_loss_stop": 0.02,
      "max_exposure_x_equity": 1.0,
      "max_open": 5,
      "min_notional_usd": 10.0,
      "min_reward_risk": 1.5,
      "risk_per_trade": 0.005,
      "sizing": "size = 0.5% x marked equity (primary fee row; gross for DEX) / |reference price - stop|, cut to fit the 1x exposure cap",
      "stops": "every trade has a stop; closed bars after entry are scanned stop-first; a bar opening beyond a level fills at its open; the run price is also checked each run"
    },
    "segment": "cex",
    "verdict_bar": {
      "BLOCKED": "a required results field is missing or not measurable (e.g. DEX net costs, stubs)",
      "approval": "paper results are never self-approved; Overseers and the Owner decide",
      "fail": "closed trades >= 100 and any pass condition false",
      "pass": "closed trades >= 100 AND t_stat > 3 (pass/fail cost) AND pass/fail net return > baseline AND > random control AND net return at 2x cost > 0, > baseline and > random control AND DSR >= 0.95 AND >= 30 days of paper",
      "pending": "otherwise"
    }
  },
  "stub": false,
  "version": "v1"
}
```
