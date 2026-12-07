"""SHORTS/FUTURES SET constants (PREREG-SHORT-ALLOWED.md, PREREG-FUNDING-CARRY.md, PREREG-HEDGE.md). Frozen; no outcome-dependent value."""
from pathlib import Path
H = 3600; D = 86400
SET_DIR = Path(__file__).resolve().parent.parent
BT = SET_DIR.parent                                           # backtests/
R2_SNAP = BT / "round2-2026-12" / "data-snapshot-10y"         # LOCKED Coinbase ten-year snapshot (MANIFEST-10y sha below)
R2_MANIFEST_SHA = "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb"
SPREAD_CSV = R2_SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv"
# window (funding-limited): free point-in-time funding history (OKX archive) begins 2022-01-16 16:00 UTC
FW_START = 1642377600        # 2022-01-17 00:00 UTC: first UTC midnight after the first OKX settlement in the archive
SPLIT = 1704128400           # 2024-01-01 17:00 UTC (team split, round-2 Amendment 4; moved at 14:16 MST 2026-12-04)
END_EXCL = 1796367600        # 2026-12-04 07:00 UTC = 00:00 MST (latest complete Denver day of the locked snapshot)
BLOCK_A_DAYS = (SPLIT - FW_START) / D; BLOCK_B_DAYS = (END_EXCL - SPLIT) / D; R_BA = BLOCK_B_DAYS / BLOCK_A_DAYS
LB_UNIVERSE = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","DOT","LTC","BCH","POL","UNI","ATOM","XLM","AAVE","NEAR",
               "SHIB","APT","SUI","FIL","ETC","HBAR","BONK","WIF","TRUMP","PEPE"]      # lookback-2026/fetch_data.py UNIVERSE (S1/S2 registered)
MAJORS = ["BTC", "ETH", "SOL"]
# costs
KRK_TAKER = 0.0080           # Kraken Pro Tier-1 spot taker per side (COST-RULE 2326)
KRF_TAKER = 0.0005           # Kraken Futures Tier-1 taker per side (kraken.com/pro/fees snapshot 2026-12-05 00:02 MST), SENSITIVITY
TEAM_FLOOR_RT = 0.0070
# Kraken spot-margin short fees (gate row = upper bound of kraken.com/pro/fees range where listed, else 2 x support-article rate;
# LO row = support-article rate). Percent per position: opening fee once; rollover every 4 h after the open (Kraken "begins after 4 hours").
MARGIN_GATE = {"BTC": 0.0002}; MARGIN_GATE_DEFAULT = 0.0004
MARGIN_LO = {"BTC": 0.0001}; MARGIN_LO_DEFAULT = 0.0002
ROLL_S = 4 * H
# funding sources: OKX archive = PRIMARY (only free source reaching Block A); Hyperliquid = sensitivity (from 2023-05/06); Kraken Futures = descriptive (2025-12-03 on)
FUND_PRIMARY = "okx"
N_TRIALS_CUM = 371           # FC-3 lock-time log max (floor 323); previously: raise-only: 314 (264 winter-cycle incl. phi 7 + 10 prediction-markets + 20 SA + 12 FC + 8 HG) + 9 FC-2 widened variants (AMENDMENT FC-2)
SEED0 = 26261205
B_CTRL = 1000
M = {"SA": 20, "FC": 21, "HG": 8}   # FC 12 locked OKX variants + 9 Binance-data variants (AMENDMENT FC-2)
POWER_N = 67                 # ceil(100 / R_BA): Block A trades needed to expect 100 Block B trades at equal rate (R_BA = 1.49373)
