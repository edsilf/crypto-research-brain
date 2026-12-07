# FULL-YEAR LOOKBACK — in-sample hindsight, NOT a gate pass

**Status: INTERIM (the lookback is final only after data covers Jan 1, 2026 to Jan 1, 2027; the Owner t205u).** Run at 2026-12-04T12:14:07-07:00. None of these strategies has passed the 100-trade, t>3 gate. This is not a gate test.

- Run window: 2025-12-01 00:00 MST to 2026-12-04 00:00 MST (exclusive; data through Dec 3, 2026). Headline year starts 2026-01-01 00:00 MST, cap 2027-01-01 00:00 MST.
- 70/30 split over the full run window at **2026-08-15 15:00 MDT**: block A = 2025-12-01 00:00 MST to 2026-08-15 15:00 MDT (entries before the split); block B (holdout) = 2026-08-15 15:00 MDT to 2026-12-04 00:00 MST. Registered rules used unchanged on both blocks (no tuning), so block B is a time-split report, not a tuning holdout.
- Start equity **$1,000** on 2025-12-01 (continuous book). The headline year is also shown **rebased to $1,000 at 2026-01-01** (a fresh book; Dec 2025 bars used only for indicator warm-up). Fresh $1,000 books are also run inside each block.
- Costs: RT = max(1.60% Kraken taker x2 + measured Kraken RT (2026-12-03 snapshot proxy, $300 walk, max per coin), 0.70%); 2x row = hurdle (rule COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md, sha 1660d5a2…650c). Coins without a Kraken measurement are fee-only (lower bound): POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR.
- Risk: {'risk_per_trade': 0.005, 'max_gross_exposure_x': 1.0, 'max_open': 5, 'daily_loss_stop': 0.02, 'min_notional': 10.0}. Shorts are paper shorts, no borrow/funding modelled.
- R1 paused intervals: R1 applied as written (no GAP-RULE amendment on file at plan time). All paused intervals are on/after 2026-12-04 00:10:42 MST, so none falls inside this run window yet.
- Options: **NOT MEASURED**: Deribit terms restrictive for US persons (ToS 2.4); no Deribit data pulled. See terms/DERIBIT-TERMS-CHECK-2026-12-04.md.
- Sharpe = mean daily simple equity return / sample SD x sqrt(365), rf 0. t = mean / SE of per-trade net return on equity at entry. 'fees $' = gross − net (all modelled costs).

## S1_trend_momentum: trend_momentum v1 (paper-fleet CEX, rules sha 00454176…3749)
Coins with data: 27 (AAVE, ADA, APT, ATOM, AVAX, BCH, BONK, BTC, DOGE, DOT, ETC, ETH, FIL, HBAR, LINK, LTC, NEAR, PEPE, POL, SHIB, SOL, SUI, TRUMP, UNI, WIF, XLM, XRP).

### combined — cost row `gross` (gross, no costs)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 170 | 35.3% | -106.03 | 0.00 | -106.03 | 1,000.00 | 910.15 | -8.98 | -14.58 | -2.91 | -1.55 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 2106 | 42.0% | 208.72 | 0.00 | 208.72 | 910.15 | 1,099.84 | 20.84 | -27.31 | 0.71 | 1.14 |
| Full run (2025-12-01..latest; continuous) | 2276 | 41.5% | 102.68 | 0.00 | 102.68 | 1,000.00 | 1,099.84 | 9.98 | -27.31 | 0.43 | 0.68 |
| Block A first 70% (slice of continuous) | 1556 | 40.3% | -95.38 | 0.00 | -95.38 | 1,000.00 | 920.60 | -7.94 | -27.31 | -0.13 | -0.26 |
| Block B last 30% holdout (slice of continuous) | 720 | 44.2% | 198.06 | 0.00 | 198.06 | 920.60 | 1,099.84 | 19.47 | -21.86 | 1.57 | 1.50 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 2107 | 42.2% | 248.42 | 0.00 | 248.42 | 1,000.00 | 1,245.20 | 24.52 | -27.50 | 0.79 | 1.18 |

Open at end: 2 (unrealized $-2.84, not in trade stats). Entry skips: {'max_open': 5835, 'already_open_on_coin': 1063, 'daily_loss_stop': 413, 'exposure_cap_full_or_min_notional': 3057}.

### combined — cost row `pf` (headline net)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 145 | 32.4% | -52.14 | 394.40 | -446.55 | 1,000.00 | 568.35 | -43.16 | -43.16 | -22.34 | -8.66 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 779 | 34.5% | 76.28 | 615.80 | -539.51 | 568.35 | 13.94 | -97.55 | -97.55 | -13.92 | -20.53 |
| Full run (2025-12-01..latest; continuous) | 924 | 34.2% | 24.14 | 1,010.20 | -986.06 | 1,000.00 | 13.94 | -98.61 | -98.61 | -14.54 | -22.26 |
| Block A first 70% (slice of continuous) | 915 | 34.5% | 24.44 | 1,008.30 | -983.85 | 1,000.00 | 16.15 | -98.39 | -98.39 | -19.25 | -21.96 |
| Block B last 30% holdout (slice of continuous) | 9 | 0.0% | -0.30 | 1.90 | -2.21 | 16.15 | 13.94 | -13.66 | -13.66 | -4.44 | -8.29 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 917 | 34.4% | 188.16 | 1,173.67 | -985.51 | 1,000.00 | 14.49 | -98.55 | -98.56 | -15.28 | -22.28 |
| Block A fresh $1,000 | 915 | 34.5% | 24.44 | 1,008.30 | -983.85 | 1,000.00 | 16.15 | -98.39 | -98.39 | -19.18 | -21.96 |
| **Block B holdout fresh $1,000** | 569 | 40.9% | 129.46 | 964.96 | -835.51 | 1,000.00 | 164.19 | -83.58 | -83.58 | -17.97 | -12.56 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 1835, 'already_open_on_coin': 552, 'daily_loss_stop': 1529, 'exposure_cap_full_or_min_notional': 7806}.

Split of the combined `pf` book: **long trades only**

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 66 | 28.8% | -53.41 | 182.35 | -235.76 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -6.60 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 359 | 32.6% | -1.40 | 290.37 | -291.77 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -15.77 |
| Full run (2025-12-01..latest; continuous) | 425 | 32.0% | -54.81 | 472.72 | -527.53 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -17.10 |
| Block A first 70% (slice of continuous) | 417 | 32.6% | -54.58 | 471.07 | -525.65 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -16.72 |
| Block B last 30% holdout (slice of continuous) | 8 | 0.0% | -0.23 | 1.64 | -1.87 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -7.40 |

Split of the combined `pf` book: **short trades only**

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 79 | 35.4% | 1.26 | 212.05 | -210.79 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -5.69 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 420 | 36.2% | 77.69 | 325.43 | -247.75 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -13.48 |
| Full run (2025-12-01..latest; continuous) | 499 | 36.1% | 78.95 | 537.48 | -458.53 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -14.61 |
| Block A first 70% (slice of continuous) | 498 | 36.1% | 79.02 | 537.22 | -458.20 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | -14.57 |
| Block B last 30% holdout (slice of continuous) | 1 | 0.0% | -0.07 | 0.26 | -0.33 | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | n/a (split of the combined book) | not measured |

### combined — cost row `pf2x` (2x hurdle)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 120 | 16.7% | -21.12 | 583.90 | -605.02 | 1,000.00 | 394.98 | -60.50 | -60.50 | -40.21 | -14.00 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 420 | 20.2% | 54.11 | 438.03 | -383.91 | 394.98 | 11.07 | -97.20 | -97.20 | -12.27 | -21.07 |
| Full run (2025-12-01..latest; continuous) | 540 | 19.4% | 32.99 | 1,021.92 | -988.93 | 1,000.00 | 11.07 | -98.89 | -98.89 | -13.60 | -24.71 |
| Block A first 70% (slice of continuous) | 536 | 19.6% | 33.06 | 1,020.38 | -987.32 | 1,000.00 | 12.68 | -98.73 | -98.73 | -17.86 | -25.03 |
| Block B last 30% holdout (slice of continuous) | 4 | 0.0% | -0.07 | 1.54 | -1.62 | 12.68 | 11.07 | -12.76 | -12.76 | -3.64 | -12.93 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 1060, 'daily_loss_stop': 1954, 'already_open_on_coin': 355, 'exposure_cap_full_or_min_notional': 8737}.

### long_only — cost row `gross` (gross, no costs)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 79 | 32.9% | -59.43 | 0.00 | -59.43 | 1,000.00 | 940.57 | -5.94 | -13.20 | -2.43 | -1.16 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 1174 | 40.4% | -120.58 | 0.00 | -120.58 | 940.57 | 819.98 | -12.82 | -31.20 | -0.35 | -0.52 |
| Full run (2025-12-01..latest; continuous) | 1253 | 39.9% | -180.02 | 0.00 | -180.02 | 1,000.00 | 819.98 | -18.00 | -31.20 | -0.51 | -0.80 |
| Block A first 70% (slice of continuous) | 828 | 38.9% | -191.78 | 0.00 | -191.78 | 1,000.00 | 822.36 | -17.76 | -31.20 | -0.87 | -1.21 |
| Block B last 30% holdout (slice of continuous) | 425 | 41.9% | 11.77 | 0.00 | 11.77 | 822.36 | 819.98 | -0.29 | -29.76 | 0.14 | 0.27 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 1174 | 40.4% | -128.20 | 0.00 | -128.20 | 1,000.00 | 871.80 | -12.82 | -31.20 | -0.35 | -0.52 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 2386, 'already_open_on_coin': 649, 'exposure_cap_full_or_min_notional': 1413, 'daily_loss_stop': 17}.

### long_only — cost row `pf` (headline net)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 74 | 28.4% | -75.93 | 231.23 | -307.16 | 1,000.00 | 692.84 | -30.72 | -32.05 | -14.11 | -7.18 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 721 | 35.2% | 36.88 | 702.89 | -666.01 | 692.84 | 26.83 | -96.13 | -96.19 | -15.11 | -20.24 |
| Full run (2025-12-01..latest; continuous) | 795 | 34.6% | -39.05 | 934.13 | -973.17 | 1,000.00 | 26.83 | -97.32 | -97.37 | -14.96 | -21.47 |
| Block A first 70% (slice of continuous) | 718 | 33.6% | -43.35 | 917.21 | -960.56 | 1,000.00 | 40.48 | -95.95 | -96.03 | -17.88 | -20.54 |
| Block B last 30% holdout (slice of continuous) | 77 | 44.2% | 4.30 | 16.92 | -12.61 | 40.48 | 26.83 | -33.73 | -33.78 | -9.31 | -6.37 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 810 | 35.8% | 53.60 | 1,023.82 | -970.22 | 1,000.00 | 29.78 | -97.02 | -97.07 | -15.85 | -20.59 |
| Block A fresh $1,000 | 717 | 33.6% | -43.34 | 916.89 | -960.23 | 1,000.00 | 39.74 | -96.03 | -96.10 | -17.94 | -20.50 |
| **Block B holdout fresh $1,000** | 394 | 38.3% | 87.50 | 823.77 | -736.26 | 1,000.00 | 263.74 | -73.63 | -73.63 | -15.37 | -11.22 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 978, 'already_open_on_coin': 514, 'daily_loss_stop': 339, 'exposure_cap_full_or_min_notional': 3092}.

### long_only — cost row `pf2x` (2x hurdle)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 67 | 16.4% | -44.92 | 383.00 | -427.92 | 1,000.00 | 572.08 | -42.79 | -43.01 | -17.38 | -10.30 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 386 | 11.9% | 38.38 | 596.98 | -558.60 | 572.08 | 13.48 | -97.64 | -97.64 | -13.87 | -24.27 |
| Full run (2025-12-01..latest; continuous) | 453 | 12.6% | -6.54 | 979.98 | -986.52 | 1,000.00 | 13.48 | -98.65 | -98.66 | -14.12 | -26.28 |
| Block A first 70% (slice of continuous) | 445 | 12.8% | -6.30 | 976.71 | -983.01 | 1,000.00 | 16.99 | -98.30 | -98.31 | -18.22 | -26.61 |
| Block B last 30% holdout (slice of continuous) | 8 | 0.0% | -0.24 | 3.27 | -3.51 | 16.99 | 13.48 | -20.66 | -20.66 | -5.17 | -11.97 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 680, 'already_open_on_coin': 275, 'daily_loss_stop': 1069, 'exposure_cap_full_or_min_notional': 3241}.

### short_only — cost row `gross` (gross, no costs)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 112 | 35.7% | -61.22 | 0.00 | -61.22 | 1,000.00 | 952.02 | -4.80 | -12.21 | -1.67 | -1.07 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 1175 | 43.9% | 445.00 | 0.00 | 445.00 | 952.02 | 1,380.22 | 44.98 | -18.34 | 1.40 | 2.35 |
| Full run (2025-12-01..latest; continuous) | 1287 | 43.2% | 383.78 | 0.00 | 383.78 | 1,000.00 | 1,380.22 | 38.02 | -18.34 | 1.15 | 1.95 |
| Block A first 70% (slice of continuous) | 914 | 42.1% | 156.85 | 0.00 | 156.85 | 1,000.00 | 1,148.24 | 14.82 | -18.34 | 0.76 | 1.12 |
| Block B last 30% holdout (slice of continuous) | 373 | 45.8% | 226.93 | 0.00 | 226.93 | 1,148.24 | 1,380.22 | 20.20 | -14.65 | 2.06 | 1.82 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 1177 | 44.0% | 475.98 | 0.00 | 475.98 | 1,000.00 | 1,472.18 | 47.22 | -18.25 | 1.45 | 2.36 |

Open at end: 2 (unrealized $-3.57, not in trade stats). Entry skips: {'max_open': 3523, 'already_open_on_coin': 623, 'exposure_cap_full_or_min_notional': 1457, 'daily_loss_stop': 36}.

### short_only — cost row `pf` (headline net)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 95 | 34.7% | 0.29 | 301.26 | -300.97 | 1,000.00 | 713.70 | -28.63 | -28.63 | -14.10 | -6.46 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 771 | 35.5% | 95.47 | 767.14 | -671.67 | 713.70 | 27.36 | -96.17 | -96.17 | -13.51 | -19.00 |
| Full run (2025-12-01..latest; continuous) | 866 | 35.5% | 95.77 | 1,068.40 | -972.64 | 1,000.00 | 27.36 | -97.26 | -97.26 | -13.57 | -20.07 |
| Block A first 70% (slice of continuous) | 789 | 35.9% | 96.52 | 1,051.65 | -955.13 | 1,000.00 | 44.85 | -95.52 | -95.52 | -15.43 | -18.31 |
| Block B last 30% holdout (slice of continuous) | 77 | 31.2% | -0.75 | 16.75 | -17.51 | 44.85 | 27.36 | -38.99 | -38.99 | -10.09 | -9.01 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 855 | 36.3% | 147.28 | 1,114.62 | -967.34 | 1,000.00 | 32.66 | -96.73 | -96.73 | -14.17 | -19.23 |
| Block A fresh $1,000 | 788 | 35.8% | 96.18 | 1,051.34 | -955.15 | 1,000.00 | 44.64 | -95.54 | -95.54 | -15.42 | -18.32 |
| **Block B holdout fresh $1,000** | 336 | 43.5% | 77.46 | 709.99 | -632.53 | 1,000.00 | 365.72 | -63.43 | -63.43 | -11.88 | -8.89 |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 1426, 'already_open_on_coin': 576, 'exposure_cap_full_or_min_notional': 3707, 'daily_loss_stop': 353}.

### short_only — cost row `pf2x` (2x hurdle)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 88 | 15.9% | 4.25 | 492.63 | -488.37 | 1,000.00 | 521.12 | -47.89 | -47.89 | -22.42 | -11.05 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 406 | 15.8% | 41.45 | 539.17 | -497.72 | 521.12 | 13.90 | -97.33 | -97.33 | -13.41 | -23.11 |
| Full run (2025-12-01..latest; continuous) | 494 | 15.8% | 45.70 | 1,031.80 | -986.10 | 1,000.00 | 13.90 | -98.61 | -98.61 | -14.06 | -25.51 |
| Block A first 70% (slice of continuous) | 492 | 15.9% | 45.66 | 1,030.92 | -985.27 | 1,000.00 | 14.73 | -98.53 | -98.53 | -19.16 | -25.62 |
| Block B last 30% holdout (slice of continuous) | 2 | 0.0% | 0.04 | 0.87 | -0.83 | 14.73 | 13.90 | -5.62 | -5.62 | -1.81 | not measured |

Open at end: 0 (unrealized $0.00, not in trade stats). Entry skips: {'max_open': 1013, 'already_open_on_coin': 314, 'exposure_cap_full_or_min_notional': 4198, 'daily_loss_stop': 909}.

### Per-coin (continuous book, `pf` row; sorted by net $)

| coin | in fleet-19 | trades | win rate | gross $ | net $ | long n / net $ | short n / net $ | Dec 2025 n / net $ | 2026 n / net $ | cost basis |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| WIF | True | 16 | 56.2% | 22.14 | 5.89 | 8 / 1.81 | 8 / 4.08 | 3 / 10.58 | 13 / -4.69 | 1.60% + measured Kraken 21.606 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| SUI | True | 7 | 57.1% | 10.76 | 3.58 | 3 / 4.90 | 4 / -1.32 | 1 / 5.15 | 6 / -1.57 | 1.60% + measured Kraken 4.674 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| BONK | True | 8 | 37.5% | -5.08 | -12.36 | 5 / -8.54 | 3 / -3.82 | 1 / -7.29 | 7 / -5.07 | 1.60% + measured Kraken 19.890 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| SHIB | False | 20 | 50.0% | 11.84 | -13.96 | 8 / -9.10 | 12 / -4.87 | 5 / -5.12 | 15 / -8.84 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| UNI | True | 17 | 35.3% | 6.61 | -16.61 | 10 / -11.45 | 7 / -5.16 | 7 / -13.27 | 10 / -3.34 | 1.60% + measured Kraken 6.431 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ADA | True | 39 | 48.7% | 26.39 | -19.94 | 18 / -4.73 | 21 / -15.21 | 12 / -10.69 | 27 / -9.25 | 1.60% + measured Kraken 8.186 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| PEPE | True | 14 | 35.7% | -0.99 | -21.44 | 5 / -12.81 | 9 / -8.63 | 4 / -5.30 | 10 / -16.14 | 1.60% + measured Kraken 6.120 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ETC | False | 31 | 29.0% | -6.04 | -21.63 | 16 / -13.20 | 15 / -8.43 | 1 / -5.83 | 30 / -15.80 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| LINK | True | 23 | 43.5% | -2.17 | -24.29 | 11 / -4.44 | 12 / -19.84 | 3 / -18.54 | 20 / -5.74 | 1.60% + measured Kraken 7.179 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| FIL | False | 19 | 42.1% | -3.74 | -24.78 | 10 / -17.23 | 9 / -7.56 | 4 / -8.66 | 15 / -16.12 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| APT | False | 25 | 40.0% | 0.55 | -25.32 | 10 / -17.49 | 15 / -7.83 | 5 / -13.65 | 20 / -11.68 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| DOT | True | 33 | 45.5% | 5.22 | -27.05 | 16 / -10.73 | 17 / -16.33 | 5 / -11.31 | 28 / -15.74 | 1.60% + measured Kraken 11.302 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| POL | False | 44 | 25.0% | 4.13 | -27.18 | 18 / -5.21 | 26 / -21.97 | 4 / -2.68 | 40 / -24.50 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| TRUMP | True | 29 | 41.4% | 12.77 | -27.73 | 12 / -24.22 | 17 / -3.52 | 1 / -2.48 | 28 / -25.25 | 1.60% + measured Kraken 8.681 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| XLM | True | 31 | 29.0% | -0.52 | -30.43 | 16 / -24.24 | 15 / -6.20 | 4 / -10.24 | 27 / -20.19 | 1.60% + measured Kraken 3.256 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| NEAR | False | 25 | 32.0% | -9.24 | -31.55 | 10 / -12.24 | 15 / -19.31 | 4 / -23.88 | 21 / -7.67 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| AVAX | True | 26 | 26.9% | -5.27 | -32.74 | 15 / -10.32 | 11 / -22.42 | 4 / -16.04 | 22 / -16.71 | 1.60% + measured Kraken 8.206 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| LTC | True | 33 | 21.2% | -5.00 | -37.24 | 17 / -12.73 | 16 / -24.51 | 6 / -10.58 | 27 / -26.66 | 1.60% + measured Kraken 2.532 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| DOGE | True | 45 | 40.0% | 15.09 | -39.47 | 22 / -8.57 | 23 / -30.90 | 11 / -34.56 | 34 / -4.91 | 1.60% + measured Kraken 3.431 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| HBAR | False | 25 | 24.0% | -15.09 | -41.48 | 12 / -20.80 | 13 / -20.69 | 4 / -18.57 | 21 / -22.91 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| AAVE | True | 23 | 21.7% | -15.02 | -42.77 | 14 / -21.55 | 9 / -21.21 | 6 / -21.81 | 17 / -20.95 | 1.60% + measured Kraken 9.851 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ATOM | False | 59 | 33.9% | 4.46 | -45.61 | 23 / -28.54 | 36 / -17.08 | 4 / -7.44 | 55 / -38.17 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| BCH | True | 37 | 29.7% | -6.54 | -51.10 | 14 / -27.18 | 23 / -23.92 | 7 / -22.62 | 30 / -28.47 | 1.60% + measured Kraken 7.786 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| XRP | True | 53 | 32.1% | -8.21 | -66.04 | 16 / -20.87 | 37 / -45.17 | 9 / -48.62 | 44 / -17.42 | 1.60% + measured Kraken 1.196 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| SOL | True | 64 | 39.1% | -7.09 | -69.63 | 33 / -45.14 | 31 / -24.49 | 10 / -43.85 | 54 / -25.78 | 1.60% + measured Kraken 2.984 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ETH | True | 73 | 35.6% | 3.62 | -92.62 | 35 / -60.10 | 38 / -32.53 | 12 / -49.19 | 61 / -43.43 | 1.60% + measured Kraken 2.580 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| BTC | True | 105 | 24.8% | -9.44 | -152.55 | 48 / -102.83 | 57 / -49.72 | 8 / -50.04 | 97 / -102.51 | 1.60% + measured Kraken 5.683 bps RT (max of 2026-12-03 snapshots, $300 walk) |

Coins with no closed trade in this book: none.

## S2_xs_momentum_J1K1: B07 item 3 xs-momentum J1K1 (long only) + lookback-only 2xATR14 stop overlay
Coins with data: 27 (AAVE, ADA, APT, ATOM, AVAX, BCH, BONK, BTC, DOGE, DOT, ETC, ETH, FIL, HBAR, LINK, LTC, NEAR, PEPE, POL, SHIB, SOL, SUI, TRUMP, UNI, WIF, XLM, XRP).

### long_stop2atr — cost row `gross` (gross, no costs)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 11 | 36.4% | 3.83 | 0.00 | 3.83 | 1,000.00 | 985.37 | -1.46 | -2.01 | -3.29 | 0.48 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 148 | 36.5% | -36.54 | 0.00 | -36.54 | 985.37 | 970.75 | -1.48 | -12.57 | -0.09 | -0.40 |
| Full run (2025-12-01..latest; continuous) | 159 | 36.5% | -32.71 | 0.00 | -32.71 | 1,000.00 | 970.75 | -2.93 | -12.57 | -0.22 | -0.34 |
| Block A first 70% (slice of continuous) | 115 | 36.5% | -80.86 | 0.00 | -80.86 | 1,000.00 | 904.40 | -9.56 | -12.35 | -1.56 | -1.97 |
| Block B last 30% holdout (slice of continuous) | 44 | 36.4% | 48.15 | 0.00 | 48.15 | 904.40 | 970.75 | 7.34 | -8.28 | 1.70 | 0.89 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 148 | 36.5% | -36.40 | 0.00 | -36.40 | 1,000.00 | 967.04 | -3.30 | -12.57 | -0.27 | -0.40 |

Open at end: 3 (unrealized $3.46, not in trade stats). Entry skips: {}. Weeks ranked 52, traded 52.

### long_stop2atr — cost row `pf` (headline net)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 11 | 36.4% | 3.78 | 6.79 | -3.00 | 1,000.00 | 979.88 | -2.01 | -2.45 | -4.33 | -0.35 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 148 | 29.1% | -37.28 | 102.21 | -139.49 | 979.88 | 859.90 | -12.24 | -19.36 | -1.20 | -1.91 |
| Full run (2025-12-01..latest; continuous) | 159 | 29.6% | -33.50 | 108.99 | -142.49 | 1,000.00 | 859.90 | -14.01 | -19.36 | -1.32 | -1.94 |
| Block A first 70% (slice of continuous) | 115 | 31.3% | -78.51 | 79.77 | -158.28 | 1,000.00 | 829.98 | -17.00 | -18.73 | -2.86 | -4.08 |
| Block B last 30% holdout (slice of continuous) | 44 | 25.0% | 45.01 | 29.22 | 15.79 | 829.98 | 859.90 | 3.60 | -9.93 | 0.89 | 0.37 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 148 | 29.1% | -37.39 | 102.52 | -139.91 | 1,000.00 | 862.49 | -13.75 | -19.36 | -1.37 | -1.91 |
| Block A fresh $1,000 | 111 | 31.5% | -89.63 | 76.24 | -165.87 | 1,000.00 | 829.98 | -17.00 | -18.73 | -2.86 | -4.81 |
| **Block B holdout fresh $1,000** | 45 | 26.7% | 76.37 | 37.04 | 39.33 | 1,000.00 | 1,042.22 | 4.22 | -9.93 | 1.02 | 0.67 |

Open at end: 3 (unrealized $3.06, not in trade stats). Entry skips: {}. Weeks ranked 52, traded 52.

### long_stop2atr — cost row `pf2x` (2x hurdle)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 11 | 36.4% | 3.74 | 13.54 | -9.80 | 1,000.00 | 974.41 | -2.56 | -2.89 | -5.16 | -1.17 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 148 | 25.7% | -37.95 | 192.27 | -230.22 | 974.41 | 761.50 | -21.85 | -25.63 | -2.25 | -3.45 |
| Full run (2025-12-01..latest; continuous) | 159 | 26.4% | -34.21 | 205.81 | -240.02 | 1,000.00 | 761.50 | -23.85 | -25.63 | -2.35 | -3.56 |
| Block A first 70% (slice of continuous) | 115 | 27.8% | -76.23 | 153.10 | -229.33 | 1,000.00 | 761.55 | -23.85 | -24.82 | -4.00 | -6.17 |
| Block B last 30% holdout (slice of continuous) | 44 | 22.7% | 42.02 | 52.71 | -10.69 | 761.55 | 761.50 | -0.01 | -11.57 | 0.07 | -0.15 |

Open at end: 3 (unrealized $2.72, not in trade stats). Entry skips: {}. Weeks ranked 52, traded 52.

### long_nostop_equalweight_SENSITIVITY — cost row `pf` (headline net)

| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 (2025-12-01..12-31, separate line; continuous book) | 11 | 36.4% | 21.18 | 43.54 | -22.36 | 1,000.00 | 866.01 | -13.40 | -16.39 | -4.15 | -0.32 |
| **Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1) | 141 | 30.5% | -382.77 | 291.99 | -674.76 | 866.01 | 305.53 | -64.72 | -73.34 | -1.30 | -2.03 |
| Full run (2025-12-01..latest; continuous) | 152 | 30.9% | -361.60 | 335.53 | -697.12 | 1,000.00 | 305.53 | -69.45 | -73.34 | -1.43 | -2.05 |
| Block A first 70% (slice of continuous) | 109 | 33.0% | -407.77 | 264.95 | -672.72 | 1,000.00 | 313.89 | -68.61 | -72.15 | -2.38 | -3.86 |
| Block B last 30% holdout (slice of continuous) | 43 | 25.6% | 46.17 | 70.58 | -24.41 | 313.89 | 305.53 | -2.67 | -49.97 | 0.27 | 0.18 |
| **Headline 2026 rebased: fresh $1,000 at 2026-01-01** | 141 | 30.5% | -391.53 | 298.66 | -690.19 | 1,000.00 | 312.52 | -68.75 | -73.34 | -1.51 | -2.03 |
| Block A fresh $1,000 | 105 | 33.3% | -421.39 | 259.53 | -680.92 | 1,000.00 | 313.89 | -68.61 | -72.15 | -2.38 | -4.09 |
| **Block B holdout fresh $1,000** | 44 | 27.3% | 215.78 | 233.70 | -17.92 | 1,000.00 | 990.68 | -0.93 | -49.97 | 0.34 | 0.34 |

Open at end: 4 (unrealized $5.13, not in trade stats). Entry skips: {}. Weeks ranked 52, traded 52.

### Per-coin (continuous book, `pf` row; sorted by net $)

| coin | in fleet-19 | trades | win rate | gross $ | net $ | long n / net $ | short n / net $ | Dec 2025 n / net $ | 2026 n / net $ | cost basis |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NEAR | False | 11 | 54.5% | 45.24 | 38.79 | 11 / 38.79 | 0 / 0.00 | 1 / 1.82 | 10 / 36.97 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| DOGE | True | 6 | 33.3% | 23.03 | 18.14 | 6 / 18.14 | 0 / 0.00 | 0 / 0.00 | 6 / 18.14 | 1.60% + measured Kraken 3.431 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| LINK | True | 6 | 33.3% | 12.89 | 8.34 | 6 / 8.34 | 0 / 0.00 | 1 / -1.06 | 5 / 9.40 | 1.60% + measured Kraken 7.179 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| SOL | True | 5 | 40.0% | 10.14 | 6.12 | 5 / 6.12 | 0 / 0.00 | 0 / 0.00 | 5 / 6.12 | 1.60% + measured Kraken 2.984 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| UNI | True | 10 | 50.0% | 8.92 | 3.20 | 10 / 3.20 | 0 / 0.00 | 1 / -1.93 | 9 / 5.13 | 1.60% + measured Kraken 6.431 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| FIL | False | 4 | 25.0% | 4.73 | 2.58 | 4 / 2.58 | 0 / 0.00 | 0 / 0.00 | 4 / 2.58 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| APT | False | 1 | 100.0% | 2.68 | 2.14 | 1 / 2.14 | 0 / 0.00 | 1 / 2.14 | 0 / 0.00 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| POL | False | 1 | 100.0% | 2.47 | 2.13 | 1 / 2.13 | 0 / 0.00 | 0 / 0.00 | 1 / 2.13 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| BONK | True | 4 | 50.0% | 4.49 | 1.96 | 4 / 1.96 | 0 / 0.00 | 0 / 0.00 | 4 / 1.96 | 1.60% + measured Kraken 19.890 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| PEPE | True | 7 | 42.9% | -0.55 | -4.54 | 7 / -4.54 | 0 / 0.00 | 0 / 0.00 | 7 / -4.54 | 1.60% + measured Kraken 6.120 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| TRUMP | True | 2 | 0.0% | -4.68 | -5.48 | 2 / -5.48 | 0 / 0.00 | 0 / 0.00 | 2 / -5.48 | 1.60% + measured Kraken 8.681 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| SUI | True | 6 | 50.0% | -1.87 | -5.51 | 6 / -5.51 | 0 / 0.00 | 1 / -2.31 | 5 / -3.20 | 1.60% + measured Kraken 4.674 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ETH | True | 9 | 33.3% | -3.31 | -10.70 | 9 / -10.70 | 0 / 0.00 | 1 / -2.96 | 8 / -7.75 | 1.60% + measured Kraken 2.580 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| AVAX | True | 8 | 25.0% | -6.94 | -12.23 | 8 / -12.23 | 0 / 0.00 | 0 / 0.00 | 8 / -12.23 | 1.60% + measured Kraken 8.206 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| ADA | True | 5 | 0.0% | -9.79 | -12.55 | 5 / -12.55 | 0 / 0.00 | 0 / 0.00 | 5 / -12.55 | 1.60% + measured Kraken 8.186 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| BCH | True | 10 | 40.0% | -7.83 | -14.64 | 10 / -14.64 | 0 / 0.00 | 2 / 2.56 | 8 / -17.20 | 1.60% + measured Kraken 7.786 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| AAVE | True | 9 | 11.1% | -9.57 | -14.88 | 9 / -14.88 | 0 / 0.00 | 1 / -1.89 | 8 / -12.99 | 1.60% + measured Kraken 9.851 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| DOT | True | 7 | 28.6% | -12.66 | -16.91 | 7 / -16.91 | 0 / 0.00 | 1 / 3.40 | 6 / -20.31 | 1.60% + measured Kraken 11.302 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| HBAR | False | 8 | 12.5% | -14.16 | -19.41 | 8 / -19.41 | 0 / 0.00 | 0 / 0.00 | 8 / -19.41 | 1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound) |
| LTC | True | 8 | 0.0% | -17.73 | -23.35 | 8 / -23.35 | 0 / 0.00 | 0 / 0.00 | 8 / -23.35 | 1.60% + measured Kraken 2.532 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| BTC | True | 12 | 41.7% | -11.68 | -25.28 | 12 / -25.28 | 0 / 0.00 | 1 / -2.78 | 11 / -22.50 | 1.60% + measured Kraken 5.683 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| XLM | True | 10 | 10.0% | -22.35 | -28.01 | 10 / -28.01 | 0 / 0.00 | 0 / 0.00 | 10 / -28.01 | 1.60% + measured Kraken 3.256 bps RT (max of 2026-12-03 snapshots, $300 walk) |
| XRP | True | 10 | 0.0% | -24.95 | -32.41 | 10 / -32.41 | 0 / 0.00 | 0 / 0.00 | 10 / -32.41 | 1.60% + measured Kraken 1.196 bps RT (max of 2026-12-03 snapshots, $300 walk) |

Coins with no closed trade in this book: ATOM, ETC, SHIB, WIF.

## Reading notes and not-measured items
- S1 under Kraken pass/fail costs loses most of the book in block A, so later trades are tiny (min notional $10 then blocks most entries; see skips). Block B as a slice of the continuous book therefore has few trades; use the **Block B fresh $1,000** line for the holdout. Per-coin $ for S1 are dominated by early trades for the same reason.
- Why S1 bleeds: in the combined pf book the median position is 24.2% of equity (mean 27.5%, max 100% at the 1x cap; i.e. median stop about 2.1% away), so the ~1.63% round-trip cost is about 0.4% of equity per trade at the median, close to the 0.5% risk unit (figures from outputs/s1_combined_pf_trades.csv, first run).
- Not measured: options (Deribit terms); historical Kraken spread/slippage (Dec 3 snapshot used as proxy); Kraken spread for POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR (fee-only lower bound); short borrow/funding; DSR/PBO/permutation (descriptive lookback, not a gate test); Dec 2026 after the last complete day.
- S2's 2% daily loss stop cannot bind: entries happen only at the Sunday 00:00 UTC open, before any loss that day.

<!-- BEGIN BH-FEE-V4 -->
## Buy-and-hold benchmarks (same windows; $1,000; pf taker MAIN)

### Headline 2026, fresh $1,000 at 2026-01-01

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 combined (2026 rebased) | -985.51 | 14.49 | -98.56 | -15.2790 |
| S2 J1K1 + stop (2026 rebased) | -139.91 | 862.49 | -19.36 | -1.3692 |
| V5 S2 biweekly (fee-aware 2026 rebased) | -82.23 | 913.48 | -14.88 | -0.7928 |
| B&H BTC | -422.80 | 577.20 | -47.08 | -1.1487 |
| B&H ETH | -485.83 | 514.17 | -53.80 | -0.9617 |
| B&H SOL | -466.42 | 533.58 | -56.74 | -0.7947 |
| B&H basket | -458.35 | 541.65 | -51.41 | -1.0324 |

### Dec 2025 slice (continuous book, start $1,000 on 2025-12-01) vs Dec 2025-onward B&H

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 combined, Dec 2025 slice of continuous book | -446.55 | 568.35 | -43.16 | -22.3426 |
| S2, Dec 2025 slice of continuous book | -3.00 | 979.88 | -2.45 | -4.3306 |
| B&H BTC (Dec 2025 onward, through 2026-12-04) | -414.37 | 585.63 | -47.08 | -1.0096 |
| B&H ETH (Dec 2025 onward, through 2026-12-04) | -459.20 | 540.80 | -53.80 | -0.7620 |
| B&H SOL (Dec 2025 onward, through 2026-12-04) | -475.01 | 524.99 | -56.74 | -0.7217 |
| B&H basket (Dec 2025 onward, through 2026-12-04) | -449.53 | 550.47 | -51.42 | -0.8883 |

The Dec 2025 strategy lines are one month of a book that continues into 2026; the B&H Dec 2025-onward lines are a lump-sum held through the whole remaining window. They are not the same holding period.

## Official Kraken Pro fee note (sensitivity, not a pass/fail change)

Quoted from the official Kraken Pro fees page [https://www.kraken.com/pro/fees](https://www.kraken.com/pro/fees), fetched 2026-12-04 12:25:53 MST (local snapshot sha256 `5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3`, file `lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html`). JSON-LD / page quote: Spot fees, Tier 1: "0.40% maker, 0.80% taker".

The Owner's actual fee tier is unknown and is not assumed. Pass/fail stays on the registered COST-RULE-2026-12-03-2326 row: max(2 × 0.80% taker + measured Kraken spread, 0.70% floor). The official base-tier taker (0.80%/side both legs) plus the same measured spread **equals that MAIN row by construction**. The official base-tier maker (0.40%/side both legs) plus the same spread is a **sensitivity only** (0.80% RT + spread; maker fills were not demonstrated, and stop exits would still be taker).

| book | MAIN: 2326 / official taker both legs + spread, net $ | (a) official maker both legs + same spread, net $ | (b) official taker both legs + spread, net $ | note |
|---|---:|---:|---:|---|
| S1 combined, 2026 rebased (no maker row in this book) | -985.51 | not measured | -985.51 | (b) equals MAIN by construction |
| S2, 2026 rebased (no maker row in this book) | -139.91 | not measured | -139.91 | (b) equals MAIN by construction |
| V5, 2026 rebased | -82.23 | -53.98 | -82.23 | (b) equals MAIN by construction |
| B&H BTC, 2026 | -422.80 | -418.16 | -422.80 | (b) equals MAIN by construction |
| B&H ETH, 2026 | -485.83 | -481.70 | -485.83 | (b) equals MAIN by construction |
| B&H SOL, 2026 | -466.42 | -462.13 | -466.42 | (b) equals MAIN by construction |
| B&H basket, 2026 | -458.35 | -454.00 | -458.35 | (b) equals MAIN by construction |

See five-year/results.md for the V4 floor investigation (real, not a bug).
<!-- END BH-FEE-V4 -->

## Charts
- charts/s1_equity.png, charts/s2_equity.png (Dec 2025 shaded; 70/30 split marked; dashed = 2026 rebased to $1,000).

## Files
- outputs/*_trades.csv (one row per closed trade with equity_after), outputs/*_daily.csv (daily account $), outputs/s2_weekly_picks.csv
- data/ (Coinbase public candles; see DATA-SOURCES.md), terms/ (Deribit terms check)
