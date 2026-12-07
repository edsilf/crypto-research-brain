# Ideas backlog (candidate methods; none validated)
Updated 2026-12-03 11:15 PM MST from the frozen batch 07 revision (`2026-12-03-batch-07-broad-sweep.md`, sha256 `8c8260624686710660a60c01d0f7d753b11ac1ef047908c3bcdfbd153f982d90`). Status of every row: untested as a pre-registered backtest. Overseer counts are reconnaissance, not results. Pre-registration (sha256 in `backtests/PREREG-LOG.md`) is the Backtester's step before any code. Costs: pass/fail = max(measured all-in, 0.70% RT) CEX / max(measured, 2% per side) DEX, plus 2x stress. Gate: 100+ independent trades, t>3, holdout, multiple-testing correction — items 1, 2, 4 and 5 cannot meet it.

| # | Candidate | O1 | O2 | O3 | One-line status |
|---|---|---|---|---|---|
| 1 | Stablecoin supply growth regime | SHRINK (filter/veto) | SHRINK | SHRINK (one frozen BTC-only exploratory filter; other variants blocked) | Claim/indirect. BRL: issuance follows downturns. Benchmark matched random / always-long, not zero. ~95–114 raw trades, ~42–48 independent episodes. Ready as an exploratory filter only, with a stop and DefiLlama archives. |
| 2 | Coinbase premium | SHRINK Rule A; REJECT Variant B | SHRINK Rule A; REJECT Variant B | REJECT as entry (context only) | 51.9% is 2024; 2020–2026 is 60.7%. Vendor: daily sign has no edge. Variant B dropped (vendor's weakest cell, n=20, 30d median −6.3%). Rule A has not fired in 2026 (39–42 entries). Global Binance signal is non-compliant. |
| 3 | Long-only cross-sectional momentum | REJECT for trading | SHRINK (expected to fail the floor) | REJECT | Different object from the paper's long-short perp spread. Universe = Binance.US-liquid names (O1: 54 USD pairs, 40 under $100k/day). Cost = floor × turnover. arXiv 2606.00060 dropped. |
| 4 | Fear & Greed extreme-fear entries | SHRINK (descriptive only) | REJECT as entry | REJECT as entry (context only) | Not a trade rule. 33 fresh entries (28 non-overlap at 30d). Code Meets Capital is SPY/CNN, not crypto. SSRN 4407405 abstract is negative. Cite arXiv 2602.07018 v4, not v2. |
| 5 | Google Trends attention shock | REJECT | SHRINK to descriptive (route first) | REJECT | Data route blocked (pytrends archived 2025-04-17; official API alpha-only). ~12–15 signal weeks per 5 years (order of magnitude). No pre-registration until a route is proven and archived. |
| 6 | 15-min reversal after taker flow | REJECT | REJECT | REJECT (negative control only) | Gross 1.3 bp vs 70 bp floor (~54×). Survivor-set universe. No global Binance; Coinbase 15m has no taker-buy column. |
| 7 | US-exchange listing announcements | REJECT as an entry | REJECT | REJECT as a trade (observation log OK) | Shockwaves is a global-events paper, not listings. Ante uses daily CMC cross-listings (≥31 days history), not 1-minute entry. Rug/pump fields for a log only. |
| 8 | BTC options risk-reversal | SHRINK (read-only collection) | SHRINK (forward logging only) | SHRINK (context only; never an entry) | RR = IVcall − IVput (eq. 2). Univariate t=1.91, R² 0.66%; July-2024 t=0.84; OOS R² 0.093%; no costs modelled. ~15 months to warm-up + 100 days. |
| 9 | Strategy (MSTR) announcements | Event study first | SHRINK | SHRINK | Event study only. Use EDGAR acceptance time. The 2026-12-04 date is UTC, not an anomaly. |
| 10 | ETH/BTC rotation | Cannot reach the gate | REJECT | REJECT | Claim/hype. O2: 48 switches, 24 into ETH. Stop required; no tradable rule here. |
| 11 | Liquidation-style rebound | No stop = not allowed | REJECT as an entry | REJECT | Falling-knife. No stop = not allowed. Compliant venues only (no global Binance). |
| 12 | Hash ribbons | Regime tag at most | REJECT | REJECT as a rule | Single-digit n; 90-day hold had no stop; cited page failed in 2025–26. |
| 13 | Solana DEX volume regime | Marketing sources | REJECT | REJECT | Contemporaneous; no stop on the draft 7-day hold; not a trade rule. |
| 14 | STH cost-basis (Glassnode) | Blocked | NOT TESTABLE | REJECT until data | Login / HTTP 401. |
| 15 | Crowd-euphoria veto | Blocked | NOT TESTABLE | REJECT until data | No free history; Reddit unscrapeable. Veto-only if data appear. |
| 16 | Hyperliquid whale positioning | Forward collection only | REJECT | REJECT | Claim-only; perp not US-tradable; draft 7-day long had no stop. |
| 17 | Order-book depth veto | Safe (veto only) | ACCEPT (veto only) | ACCEPT (veto only) | Only ACCEPT. Forward-log Binance.US book first (clip ≤$10k); freeze the threshold before collecting. |
| 18 | Polymarket odds lead-lag | No evidence | REJECT | REJECT | Placeholders; likely coincident. |
| 19 | F&G spread multiplier | Safe (tighten only) | SHRINK | SHRINK | v4: HAC 11.81 bp, p=.101; v2 effect sizes withdrawn. Multiplier ≥1 only. |

O3 overall: SHRINK for the batch. No top-8 item is ACCEPTED. Nothing authorises money.

Backtester priority (from O3, consistent with O1 B1–B7 and O2): (1) item 17 + item 19 forward logging; (2) item 1 one frozen BTC-only exploratory filter, forward window (historical 70/30 is contaminated); (3) item 9 event study, no entries; (4) item 8 Deribit public snapshots as context, under logger approval; (5) optional descriptive item 2 on a compliant venue pair. Do not test 3, 4, 5, 6 (except a negative control), 7 (except a log), 10–16, 18 as entries.
