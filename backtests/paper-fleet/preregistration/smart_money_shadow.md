# Pre-registration: smart_money_shadow v1 (experimental, segment dex)

- Registered: 2026-12-04T05:27:08Z UTC (2026-12-03 22:27 MST), before any code ran for this method.
- Rules SHA-256: `83f2026ce97a1d688685f160d60125fb109ddebe18eac95e639dfca8b6159cd6` (sha256 of the canonical JSON below, sort_keys=True)
- Module source SHA-256 (informational): `f379ec391b66b74ba5449c24a6a8004c7959658fe5afb77ce15582d9f0685ef5`
- PAPER ONLY. No real orders; public market-data endpoints only; no Binance price data.
- IMMUTABLE: this file is read-only and its file hash is in backtests/PREREG-LOG.md. Changes go in a dated amendment (preregistration/amendments/) or a new method version.

## Description
Paper-only shadow of 'smart' Solana wallets, ranked ONLY from wallet trades this fleet has itself observed earlier (GeckoTerminal public pool trades, wallet = tx_from_address). No vendor labels, no live following.

## Exact rules (canonical spec)
```json
{
  "category": "experimental",
  "description": "Paper-only shadow of 'smart' Solana wallets, ranked ONLY from wallet trades this fleet has itself observed earlier (GeckoTerminal public pool trades, wallet = tx_from_address). No vendor labels, no live following.",
  "extra_books": [],
  "method": "smart_money_shadow",
  "rules": {
    "data": "each run: <=300 latest trades per tracked memecoin pool from GeckoTerminal; new trades (dedup by tx|wallet|side|usd) archived to data/dex_trades/YYYY-MM-DD.csv",
    "fill": "market at the run price (DexScreener mid, gross; Jupiter quote cost logged); observed delay = run time - latest qualifying buy (logged)",
    "no_lookahead": "smart set is computed from wallet stats BEFORE this run's trades are ingested; the signal uses this run's new trades",
    "params": {
      "signal": {
        "min_net_buy_usd_each": 200.0,
        "min_smart_wallets": 2,
        "window_s": 3600
      },
      "smart": {
        "min_realized_pnl_usd": 0.0,
        "min_realized_sells": 3,
        "min_win_share": 0.6
      }
    },
    "sides": [
      "long"
    ],
    "signal": "long when >= 2 distinct smart wallets each net-bought >= $200 of the token within the last 60 min",
    "source_notes": "whale-backtest-specs Test D (paper-only research); vendor smart-money lists NOT used",
    "stop": "2 x ATR(14) on closed 1h bars",
    "target": "3 x ATR(14) (R:R 1.5)",
    "time_stop": "24 h",
    "universe": "rotating Solana memecoins",
    "wallet_scoring": "average-cost realized PnL per wallet per token on OBSERVED trades only (sells beyond observed holdings ignored); smart = >=3 realized sells, >=60% profitable, total realized PnL > 0"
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
