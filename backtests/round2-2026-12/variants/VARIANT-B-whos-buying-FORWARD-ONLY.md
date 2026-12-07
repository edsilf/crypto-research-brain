# Round 2 variant spec B: who's buying / wallet signals (B1, B3 forward-only; B2 dropped) and the forward-confirmation protocol
STATUS: DRAFT pending Overseer 3 + Lead Brain review, NOT RUN. Part of PREREG-round2-2026-12-04.md (master).

## Status table
| id | idea | status | in the Holm family |
|---|---|---|---|
| B1 | Kraken public-trade taker buy/sell imbalance, majors (BTC, ETH, SOL) | FORWARD-ONLY. No historical claim. No 2022-2025 train window exists (Kraken Trades history is paged at 1,000 trades per call, about 1 call per second; BTC alone has millions of trades a year; the raw/quotes/kraken/trades logger holds one day at the time of writing). | NO (reserved slot, p = 1, MASTER section 3) |
| B2 | Coin Metrics on-chain activity | DROPPED. Ruling R3 (Coin Metrics failed its terms check; its puller is off; raw/history/coinmetrics is quarantined). No conditional primary, no substitute. | NO (reserved slot, p = 1) |
| B3 | MELT Solana early wallets / smart-money filter | FORWARD-ONLY via the paper fleet's smart_money_shadow v1 (preregistration/smart_money_shadow.md, canonical rules sha256 83f2026ce97a1d688685f160d60125fb109ddebe18eac95e639dfca8b6159cd6). FLAGGED UNDERPOWERED. Kept OUT of the Holm verdict. | NO (reserved slot, p = 1) |
Binance data is never used. No Firecrawl. Free public data only. Nothing here starts a process or a collector; collection is a Lead Technician task.

## B1 forward protocol (written now, evaluated only on data collected after the start)
- Start: first full UTC day after the master's sha256 is logged and after the Lead Technician confirms the Kraken trades logger is running for XBTUSD, ETHUSD, SOLUSD (taker side b/s from public Trades). If it is not confirmed, the start moves to the first day it is, and the move is recorded. No backfill, no historical series, no stitching of the earlier 35-day pulse pulls.
- Bars: closed 4h bars aligned 00/04/08/12/16/20 UTC. buyVol and sellVol = summed taker volume by side. Imbalance I_t = (buyVol - sellVol) / (buyVol + sellVol); a bar with zero volume has no value.
- Signal: z_t = (I_t - mean) / sd over the previous 180 closed 4h bars (30 days; all 180 must exist, so the first 30 days are warm-up). LONG signal when z_t >= +2.0 at the close of bar t. Fill (shadow, hypothetical) at the next 4h open. Stop 2.0 x ATR14, target 3.0 x ATR14 on 4h bars (R:R 1.5), time stop 30 bars, cooldown 6 bars, one position per coin, global max 5, 0.5% risk, 1x, 2% Denver-day stop, $10 minimum. Costs as MASTER section 6 (Kraken-primary, measured spread/slippage from the live Kraken book at the time of the signal replaces the 2026 proxy). Dec 9, 2026 is a no-entry day (decisions item 12).
- Shadow only: hypothetical entries are logged with equity_after per fill; NO orders, NO paper-fleet promotion without the Owner's approval.
- Primary statistic: mean net return on equity at entry per shadow trade; primary p = volatility-matched random-entry p (1,000 draws, same construction as P-4h); gating t = cluster t with 7-day blocks; edge bar n >= 100 shadow trades and t > 3, net > 0 on the pass/fail and 2x rows. Evaluated ONCE, at the later of 100 shadow trades and 90 days after the start. Before that only signal COUNTS may be inspected (no returns). Own forward family (B1, B3 together, m = 2) for Holm.
- Majors only: BTC, ETH, SOL (the three coins with enough Kraken volume for the imbalance to be stable). Alts are not measured.

## B3 forward protocol
- Rules: smart_money_shadow v1 exactly as registered (long when >= 2 distinct smart wallets each net-bought >= $200 within 60 minutes; smart = realized pnl > 0, >= 3 realized sells, win share >= 0.6, ranked only from wallets the fleet itself observed). No parameter change here.
- Cost: DEX pass/fail = max(measured all-in, 2% per side) and its 2x hurdle (COST-RULE DEX amendments). Not a CEX cost.
- Historical MELT (Dec 2024 to Feb 2025, cohort 2025-02-15..28) is descriptive context only: it ends before the 2025-07-01 holdout start, covers a single regime and is far below 100 independent trades. Already used by round-1 (a)/(b). CC BY-NC 4.0, fine for non-commercial use under R4. No Holm role.
- Evaluation only after >= 100 shadow trades AND >= 90 days; until then only counts.
- Data-source note I cannot settle: smart_money_shadow v1 as registered ingests GeckoTerminal public pool trades, and Lead Brain dropped GeckoTerminal at 2026-12-03 23:50 MST (robots.txt). Whether the shadow is still collecting from an allowed source is a Lead Technician / Lead Brain question. If it is not collecting, B3 has no data path and stays "not measured".

## Forward confirmation protocol for the historical variants (what "needs forward or paper confirmation" means)
- Forward set = data after the holdout end, i.e. bars that open at or after 2026-12-04 00:00:00 UTC. The frozen specs and frozen code (hashed at run time) are re-run on the extended snapshot; nothing is refit. This is a re-run on later data, not an order of any kind.
- F-4h, F-1d, F-1w, W-4h, W-1d: their historical result has no weight. They count only if the forward set alone meets the edge bar (>= 100 trades, cluster t > 3, net > 0 on pass/fail and 2x rows, matched random-entry and placebo p <= 0.05). Forward trade counts for slower variants may take years; below 100 forward trades the status stays "not enough data".
- P-4h, P-1d, W-1w, B1: the historical block (holdout) is a screen. Promotion to paper needs forward data meeting the same bar, then the go-live order (backtest, 30 days paper, small size, the Owner). Pulse entries stay backtest-only unless the Owner approves otherwise.
- Paper trading of anything in this round needs a passed test and the Owner's explicit approval. An agent's say-so is never the Owner's approval.
