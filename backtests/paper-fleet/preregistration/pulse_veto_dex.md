# Pre-registration: pulse_veto_dex v1 (experimental, segment dex)

- Registered: 2026-12-04T05:27:08Z UTC (2026-12-03 22:27 MST), before any code ran for this method.
- Rules SHA-256: `c1a30756f6f7b8ac4add3585a50cd3e003a233dd6ccc3f980375e4fc17a40985` (sha256 of the canonical JSON below, sort_keys=True)
- Module source SHA-256 (informational): `544751eaab217b90935e84f58f2d26843e1420a7385b274c5eeece80c0e51ba6`
- PAPER ONLY. No real orders; public market-data endpoints only; no Binance price data.
- IMMUTABLE: this file is read-only and its file hash is in backtests/PREREG-LOG.md. Changes go in a dated amendment (preregistration/amendments/) or a new method version.

## Description
trend_momentum entries, VETOED when public trade flow looks clockwork-regular or concentrated (veto-only pulse overlay). [DEX segment: Solana memecoins, GROSS P&L only]

## Exact rules (canonical spec)
```json
{
  "category": "experimental",
  "description": "trend_momentum entries, VETOED when public trade flow looks clockwork-regular or concentrated (veto-only pulse overlay). [DEX segment: Solana memecoins, GROSS P&L only]",
  "extra_books": [],
  "method": "pulse_veto_dex",
  "rules": {
    "base_signal": {
      "fill": "market at decision time: CEX = measured VWAP from walking the live public L2 book for the paper size (+ taker fee rows); DEX = DexScreener mid (gross), Jupiter quote cost logged",
      "long_entry": "last closed close > highest high of the previous N closed bars (N = donchian, excluding the signal bar) AND last close > EMA(ema) of closes",
      "params": {
        "cex": {
          "atr": 14,
          "donchian": 48,
          "ema": 100,
          "max_hold_h": 48,
          "min_bars": 120,
          "stop_atr": 2.0,
          "target_atr": 3.0
        },
        "meme": {
          "atr": 14,
          "donchian": 24,
          "ema": 48,
          "max_hold_h": 24,
          "min_bars": 50,
          "stop_atr": 2.0,
          "target_atr": 3.0
        }
      },
      "short_entry": "last closed close < lowest low of the previous N closed bars AND last close < EMA(ema) (paper short)",
      "signal_freshness": "signal bar must be the latest closed bar and have closed <= 2 h before the decision; each bar acted on once per coin",
      "stop": "stop_atr x ATR(14) from the fill",
      "target": "target_atr x ATR(14) from the fill (R:R 1.5)",
      "time_stop": "max_hold_h hours after entry (fires at the first run >= deadline - 10 min)",
      "timeframe": "1h bars, closed bars only (bar open + 3600 s <= decision time); decision at each run"
    },
    "sides": [
      "long",
      "short (paper)"
    ],
    "universe": "the method segment: cex = Coinbase/Kraken list; dex = rotating Solana memecoins",
    "veto": {
      "clockwork": {
        "cv_max": 0.5,
        "last_n_orders": 200,
        "min_orders": 50
      },
      "concentration": {
        "cex_last_n_orders": 200,
        "cex_max_order_share": 0.25,
        "dex_max_wallet_buy_share": 0.25,
        "dex_min_buys": 20,
        "dex_window_s": 3600
      },
      "merge": "trade records sharing an identical timestamp are collapsed into one order before any gap computation (team rule)",
      "rule": "veto if CV of gaps between the last 200 merged orders < 0.5, OR concentration above its threshold",
      "trades_source": "CEX: Coinbase /products/{sym}-USD/trades (Kraken Trades fallback); DEX: GeckoTerminal pool trades (<=300, wallet = tx_from_address)",
      "unknown": "if neither feature can be measured the entry is NOT vetoed (logged as not measured)",
      "when": "computed only when a base signal fires, from the latest public trades at decision time"
    }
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
      "model": "PASS/FAIL = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2% per side) -> NULL: priority/gas, tips and MEV are not measured. Gross (mid-to-mid) logged separately; dex_floor = P&L at max(Jupiter quote swap fee + impact, 2%/side) is an UPPER BOUND on net.",
      "profiles": {
        "dex_floor": "UPPER BOUND on net: round trip max(Jupiter quote swap fee + price impact entry+exit, 4% = 2%/side); priority/gas, tips, MEV excluded",
        "gross": "GROSS: mid to mid, no costs (labelled gross)",
        "passfail": "max(measured all-in incl. priority/gas, tips, MEV; 2%/side): NULL - priority/gas, tips, MEV not measured",
        "passfail_2x": "2 x pass/fail: NULL (pass/fail not measurable)"
      },
      "stop_fill_note": "stop/target fills found in a bar scan are costed with the book snapshot taken at the processing run (logged book_ts)"
    },
    "memecoin_universe": {
      "carry": "coins with open positions stay tracked after rotating out until closed",
      "established_tier": {
        "exclude": "symbols already in the Coinbase/Kraken universe (those are priced from CEX)",
        "min_liquidity_usd": 250000,
        "min_pool_age_days": 7,
        "min_vol24_usd": 500000,
        "mint_map": "CoinGecko /coins/list?include_platform=true -> platforms.solana",
        "pool": "DexScreener /tokens/v1/solana: highest-liquidity pair quoted in SOL or USDC",
        "source": "CoinGecko public /coins/markets?category=solana-meme-coins&order=volume_desc (top 40)",
        "take": 6
      },
      "fresh_tier": {
        "filter": "base mint not in established tier, one pool per base token, quote SOL or USDC",
        "liquidity_source": "DexScreener liquidity.usd (GeckoTerminal reserve_in_usd is unreliable on pumpswap)",
        "min_liquidity_usd": 50000,
        "min_pool_age_hours": 48,
        "min_vol24_usd": 250000,
        "source": "GeckoTerminal /networks/solana/dexes/pumpswap/pools?sort=h24_volume_usd_desc pages 1-3",
        "take": 4
      },
      "ohlcv": "GeckoTerminal /networks/solana/pools/{pool}/ohlcv/hour (USD, 300 bars)",
      "price_now": "DexScreener priceUsd of the selected pair",
      "rotation": "first run of each UTC day (or when state/universe.json is missing)"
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
    "segment": "dex",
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
