> **2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST:** Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Fleet quote-API use and DEX marks are research measurements by a US-located reader, with that Terms fact attached. See `<brain-root>/references/2026-12-05-jupiter-wording-correction.md` and `<brain-root>/references/2026-12-04-jupiter-terms-check.md`.

# Paper fleet (PAPER ONLY)

Recurring simulated trading across many coins and methods. **No real orders, ever**: the code only calls public
market-data GET endpoints (Kraken [primary CEX venue], Coinbase Exchange [candles + fallback],
Jupiter `GET https://api.jup.ag/swap/v1/quote` only (Metis), Jito public `tip_floor`, and — when a method calls it —
DexScreener `GET https://api.dexscreener.com/...` only) and read-only Solana RPC
(`getAccountInfo`, `getTransaction`, `getRecentPrioritizationFees`). **No GeckoTerminal** (dropped 2026-12-03 23:50 MST,
robots.txt binding). **DexScreener:** `(Dec 6, 2026 6:35 PM, Lead Brain) allowed: keyless public API, ≤60 req/min, per terms check 519e9b4f; website scraping off`. Host allowlisted: `api.dexscreener.com` only, throttled at 1.05 s (≤60 req/min). `dexscreener.com` website hosts stay refused. Current methods still mark DEX books on Jupiter and keep memecoin rotation frozen (GeckoTerminal still dropped; no allowed DEX OHLC/trade source). No wallet, no signing, never Jupiter `/swap` or `/execute`,
no Jito bundle POST, no `lite-api.jup.ag`. There is no order, trade, account or transfer call anywhere, and the HTTP layer
refuses any host containing "binance". Binance.US-listed coins are priced from Coinbase/Kraken.

## Command

```bash
<brain-root>/backtests/paper-fleet/venv/bin/python <brain-root>/backtests/paper-fleet/run_fleet.py
```

- Idempotent and overlap-safe: `state/run.lock` (flock). A second concurrent run exits 0 immediately. Each signal bar is
  acted on once per coin per method; an equity point closer than 5 min to the previous one replaces it.
- Fault-tolerant: every data source and every method is wrapped; failures go to `logs/errors.jsonl` / `logs/fleet.log`
  and the run continues. Open positions on a coin with no data are left open and marked at the last known price.
- Venv: `venv/` (Python 3.13, `requirements.txt`: requests and its deps). Rebuild: `python3 -m venv venv && venv/bin/pip install -r requirements.txt`.
- Runtime ~2.5-3 min per run (throttled).

## Recommended frequency: hourly, at ~12 minutes past the hour (cron `12 * * * *`)

- All methods decide on **closed 1h bars**; running more often adds no new decisions (only finer stop checks), running
  less often skips signal bars (signals must be from the latest bar, closed <= 2 h ago) and the 21:00 UTC timing test.
- ~12 gives exchanges time to finalize the hour's candle and keeps the run's GeckoTerminal calls away from minute :05.
- **GeckoTerminal is not used.** Lead Brain dropped GeckoTerminal at 23:50 MST on 2026-12-03 because its robots.txt is
  binding (file sha 0eda72f7…798d2). The HTTP layer still refuses that host (and `lite-api.jup.ag`, and every DexScreener host other than `api.dexscreener.com`).
  The fleet stays on :12 so it does not share a minute with any leftover GeckoTerminal job, and is single-instance (`state/run.lock`).
  `fleet_loop.sh` (pid in `fleet_loop.pid`) execs `run_fleet.py` fresh each hour; no restart is needed after code changes. Do not start a
  second pass by hand while the loop is in its run window.
- API budget per run: Coinbase candles, Kraken books + ticker, Jupiter quotes at 5.1 s (allowlist cap 12/min shared), Solana RPC, 1 Jito
  tip_floor, and DexScreener `api.dexscreener.com` at 1.05 s (≤60 req/min) if a method calls it. No GeckoTerminal, no DexScreener website scrape, no CoinGecko rotation pull while the memecoin universe is frozen.

## Methods (each pre-registered before any code ran for it; see `preregistration/` and `../PREREG-LOG.md`)

CEX segment (Coinbase/Kraken coins: BTC ETH SOL + XRP DOGE ADA AVAX LINK LTC DOT BCH UNI AAVE SUI XLM BONK WIF TRUMP PEPE), NET of the pass/fail cost:

| method | category | what |
|---|---|---|
| trend_momentum | standard | Donchian-48 breakout + EMA-100 filter, long + paper short, 2 ATR stop / 3 ATR target / 48 h |
| pulse_veto | experimental | trend entries vetoed on clockwork gaps (CV<0.5) or concentration (veto-only pulse overlay) |
| pulse_fade | experimental | trend entries; longs skipped / exited when buy gaps lengthen (Overseer 2 fading clause 1) |
| timing_macro_weekend | experimental | trend entries vetoed −2h/+4h around FOMC/CPI/NFP (`macro_calendar.csv`) and on weekends |
| timing_hour21 | experimental | BTC/ETH/SOL long 21:00→23:00 UTC (rejected for money; paper test) |
| round_number_osler | experimental | Osler round-number bounce vs break on BTC/ETH/SOL ($1,000 / $100 / $1 levels per Spec A), stop 0.25 ATR beyond the level, 2R target, 48 h, plus a density-matched **random-level control** book |

DEX segment (rotating Solana memecoins), net at the DEX pass/fail cost where all components are measured (see costs):

| method | category | what |
|---|---|---|
| trend_momentum_dex | standard | same trend rule (Donchian-24 / EMA-48, 24 h) |
| pulse_veto_dex / pulse_fade_dex | experimental | same overlays on DEX trades (wallet = tx_from_address) |
| lineage_graveyard | experimental | trend entries vetoed if the pump.fun creator wallet has >=3 MELT high-risk tokens (DEV k=3 rule from `../2026-12-03-rug-deployer-graveyard`). Funding-source tracing + bundle overlap: **not measured** |
| smart_money_shadow | experimental | wallets ranked only from trades this fleet observed earlier; long when >=2 "smart" wallets net-buy >= $200 in 60 min. Collecting data (0 smart wallets on day 1) |
| launch_bundle_screen | experimental, **STUB** | needs launch-window transactions per live token; not available from these public sources at hourly cadence |

Phi/Fib: **closed for trading** (team decision 2026-12-03). It was never registered or run in this fleet, so no amendment or data exists.
Hyperliquid TWAP following: not built (no public all-market TWAP feed found that does not need a wallet list).

Every method also has a **buy-and-hold baseline** (equal-weight universe) and a **random-entry control** (same count,
side, stop/target %, holding time and sizing on a random coin of the same universe; deterministic seed).

## Risk and costs

- $1,000 pretend bankroll per method / control / baseline; 0.5% of marked equity risked per trade (size = risk / stop
  distance); stop on every trade; R:R >= 1.5; max 5 open; exposure <= 1x equity; 2% daily loss stop.
- **Cost rules in force (strictest wins):** `../COST-RULE-2026-12-03-2220.md` (sha256 924edd28...4b6b), with its CEX line replaced by
  `../COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md` (sha256 1660d5a2...650c; Kraken Pro is the primary venue, decided by the Owner
  23:22 MST Dec 3) and its DEX line implemented by `../COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md`
  (sha256 d8f115a3...e10c). Both amendments are chmod 444 and hashed in `../PREREG-LOG.md`; `fleet/prereg.py` refuses to run a method whose
  amendment file is missing, changed or not in the log, and pins each method's amended rules hash (originals stay registered, preregistration files untouched).
  Fills are gross at the reference price; each **cost profile** keeps its own cash (`fleet/profiles.py`).
- **CEX PASS/FAIL** `passfail` = max(2 x Kraken Pro Tier-1 taker 0.80% + measured Kraken touch spread + size-aware slippage from walking
  the live Kraken public `Depth` book at the paper size on each leg, 0.70% RT floor) = **1.60%+ RT**; `passfail_2x` = twice that (the 2x hurdle:
  a pass must also be positive, beat baseline and random control at 2x). Fee basis: `../../references/snapshots/2026-12-03-2258MST-kraken-pro-fees.html`.
  Fill/mark prices: Kraken public Depth mid and Ticker mid (Coinbase book only as a logged fallback, see `book_source`); candles for signals and
  stop/target scans stay Coinbase Exchange (registered rule data; Kraken OHLC fallback). Stop/target fills found in a bar scan are costed with the Kraken book at the processing run (`book_ts`).
  - SENSITIVITY only: `kraken_t1_maker` (maker-maker 0.40%/side = 0.80% RT + measured), `kraken_t1_mixed`, `binanceus_advanced` (0.14% RT BTC/ETH,
    0.18% SOL or measured if larger) and `_2x`, `okx_us_ref` (~70 bps) and `bitstamp_ref` (~80 bps) from `../../references/2026-12-03-venue-alternatives.md`
    (fee-based; the Kraken spread/slippage is used as a proxy because those books are not measured), `binanceus_buy_convert` (null), `coinbase_adv_intro`.
    `legacy_2220` / `legacy_2220_2x` = the superseded Binance.US 0.04% + measured, 0.70% floor rule, kept as a reference column.
  - **Switch-over is not retroactive:** past files are archived untouched in `archive/pre-kraken-amendment-20261203-2326/` (sha256 manifest); the
    old-rule accounting of existing books, positions and curves is kept as `legacy_2220`; `rescore/<stamp>-kraken-primary-open-trades-old-vs-new-rule.csv|json`
    re-scores every open paper position under BOTH rules (and 2x), recording both. Because the columns changed, the previous `trades.csv` / `controls.csv` were
    renamed `*.pre-schema-<UTC stamp>.csv` (content unchanged) and new files start with the new header (`cost_rule` column per row).
- **DEX PASS/FAIL** per leg = max(measured all-in, **2%**), round trip = entry leg + exit leg; `passfail_2x` = twice. all-in = Jupiter public quote cost
  vs the DexScreener mid at the paper size (swap/LP fee + price impact, floored at 0) + (base fee + priority fee + Jito tip) in USD / leg notional + MEV allowance.
  Measured in `fleet/dexcost.py` each run and written, timestamped, to `dex_cost_model.json` (latest) and `data/dex_cost_measurements.csv` (history):
  base + priority fee from sampled real swap transactions on the tracked pools (`getTransaction`, `data/dex_tx_costs.csv`), cross-checked with
  `getRecentPrioritizationFees`; Jito tip = public `tip_floor` landed p75; MEV = heuristic same-block sandwich scan of the archived public trade tape (a
  **lower bound**, reported as a caveat). If a component cannot be measured the fill is not entered / the exit is deferred, and the component is listed in `blocked_reasons`.
  Sensitivity: `gross` (mid to mid), `measured_allin_no_floor`. Stub methods stay BLOCKED. As of the 23:53 sources change: GeckoTerminal is not called; all six DEX methods are BLOCKED for new entries (no allowed OHLC/trade source). Open DEX positions are marked and exited on the Jupiter quote; MEV is BLOCKED and the 2% per-side floor binds. On 2026-12-06 18:35 MST Lead Brain allowlisted the keyless `api.dexscreener.com` API (≤60 req/min; website scraping off); this pass does not switch marks or rotation onto it, and DEX new entries stay blocked until an allowed OHLC/trade source exists. Historical GT/DS data is labelled in `data/SOURCE-LABELS-2026-12-03.md` and archived under `archive/pre-gecko-drop-20261203-2353/`.

## Pulse data rule
Trade records that share a timestamp are collapsed into one order before any gap/burst computation.

## Memecoin rotation (first run of each UTC day; `fleet/config.py: MEME_RULE`)
Established tier: CoinGecko `solana-meme-coins` by 24h volume (top 40) → Solana mint → best SOL/USDC pair on DexScreener;
liquidity >= $250k, 24h vol >= $500k, pool age >= 7 d, symbols already on the CEX list excluded, take 6. Fresh tier:
GeckoTerminal PumpSwap pools by 24h volume (pages 1-3), age >= 48 h, DexScreener liquidity >= $50k, vol >= $250k, take 4.
Coins with open positions stay tracked until closed. History: `data/memecoin_rotation.csv`.
Rotation stays frozen: GeckoTerminal is still dropped, and the listing path was not re-enabled when `api.dexscreener.com` was allowlisted on 2026-12-06 18:35 MST.

## Files
- `run_fleet.py` entrypoint; `fleet/` package (config, http, data, costs, book, pulse, prereg, evaluate, solana, methods/ one module per method)
- `preregistration/<method>.md` (read-only; hashes in `../PREREG-LOG.md`; amendments in `preregistration/amendments/`)
- `trades.csv` strategy rows, append-only (one `open` row on entry, one `closed` row on exit) Open rows are never dropped on a schema change (old rows are copied into the new header; a end-of-run check backfills any still-open position missing from the CSV). with venue, cost_model, cost_rule, cost columns (CEX spread/slippage bps; DEX quote/impact/network/MEV/all-in bps), gross_pnl, pnl (pass/fail cost), pnl_2x, pnl_<sensitivity profile>
- `controls.csv` random-entry control and random-level control rows (same columns, `book` column)
- `results/<method>.json` rewritten each run with appended equity points (schema below)
- `state/` fleet_state.json (books, open positions, curves), universe.json, smart_money_wallets.json, run.lock
- `data/` pulse_checks.csv, fade_checks.csv, lineage_checks.csv, memecoin_rotation.csv, dex_trades/YYYY-MM-DD.csv (raw DEX trades for later research, grows ~MBs/day), dex_tx_costs.csv, dex_cost_measurements.csv, graveyard_melt_dev_high.csv
- `dex_cost_model.json` latest timestamped DEX cost components; `rescore/` old-vs-new rule re-score; `archive/` pre-amendment copies of trades/controls/results/state
- `logs/` fleet.log, errors.jsonl; `runs.csv` one row per run; `macro_calendar.csv` (add new official dates as they are published)

## results/<method>.json
method, version, category, status ('paper'), segment, venue, cost_model, test_window {start,end}, trade_count, win_rate,
total_return_pct, max_drawdown_pct (negative %), sharpe (per-trade, unannualized, null < 10 trades), t_stat, baseline_return_pct,
random_control_return_pct (all at the PASS/FAIL cost), total_return_pct_2x, cost_passfail {rule, returns, baseline, random,
at_2x {...}}, cost_sensitivity {profile: {label, total/baseline/random returns}}, cost_rule {file, sha256}, holdout_pass (null), dsr (null < 30 trades), pbo (fleet CSCV, null until enough data), n_trials
(registered non-stub methods), verdict (pending/pass/fail/BLOCKED vs the pre-registered bar), blocked_reasons, equity_curve
{strategy, baseline, random, passfail_2x*, sens_<profile>*, [random_level]} as [[ts, value], ...]; DEX files carry `gross_return_pct` plus net fields at the DEX pass/fail cost, `dex_cost_model` and `cost_caveats`; a fill whose costs
could not be measured leaves the net fields null (and the verdict BLOCKED with the missing component). Nulls mean not measured; nothing is estimated. Paper results are never self-approved.

## Changing a rule
Never edit a preregistration file. Add a dated amendment with `fleet.prereg.write_amendment(...)` before the method's
first trade, or bump `version` in the method class (new preregistration, new results file, fresh books). The run blocks a
method whose code rules no longer match its registered hash, or whose preregistration file hash changed.
