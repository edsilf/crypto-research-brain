"""four-mood frozen constants (PREREG.md sha c1f7654e...692a). Nothing here is tuned."""
H = 3600; D = 86400
WINDOW_START = 1483254000      # 2017-01-01 00:00 MST
CAP = 1798786800               # 2027-01-01 00:00 MST
END_EXCL = 1796367600          # 2026-12-04 00:00 MST
SPLIT = 1704128400             # 2024-01-01 17:00 UTC
S2022 = 1641020400; S2026 = 1767250800
R_HOLDOUT = 0.41761; POWER_N = 240
BANK = 1000.0
BASE = dict(
    N_ATR=14, N_SLOPE=168, N_PCT=2160, N_RISE=24, N_DD=480, N_BAND=72, HYST=3,
    P_FF=0.90, DD_FF=-0.10, RHO_NERV=1.5, P_LOW=0.50, T_TREND=1.0, T_FLAT=0.5, BW_MAX=10.0,
    BO_C=24, STOP_C=2.0, TRAIL_C=3.0, HOLD_C=168,
    ZONE=0.15, STOP_R=0.5, HOLD_R=48,
    BO_N=48, STOP_N=3.0, TRAIL_N=4.5, HOLD_N=168, NERV_SIZE=0.5, NERV_SPACING=24,
    COOLDOWN=6,
    K_DD=0.15, K_COOLDOWN=720, K_DAILY=0.03, K_STREAK=3, K_STREAK_PAUSE=24, K_MAXOPEN=3,
)
REGIME_PARAMS = ["T_TREND", "T_FLAT", "P_LOW", "P_FF", "DD_FF", "RHO_NERV", "BW_MAX", "N_SLOPE", "N_PCT", "N_RISE", "N_BAND"]
SUB_PARAMS = {"CALM": ["BO_C", "STOP_C", "TRAIL_C", "HOLD_C"], "RANGE": ["ZONE", "STOP_R", "HOLD_R"], "NERV": ["BO_N", "STOP_N", "TRAIL_N", "HOLD_N"]}
INT_PARAMS = {"N_SLOPE", "N_PCT", "N_RISE", "N_BAND", "BO_C", "HOLD_C", "HOLD_R", "BO_N", "HOLD_N"}
# Kraken measured RT (bps) from paper-fleet/data/kraken_touch_spread_2026-12-03.csv (sha fa3f74b7...1581): max buy + max sell at 300 USD
KRK_MEAS_BPS = {"BTC": 5.6828, "ETH": 2.5796, "SOL": 2.9840}
ROWS = ["KRK_PF", "KRK_PF_2X", "KRK_PF_2X_D1", "KRK_MAKER", "HL_TT", "HL_MM", "BUS_TT", "BUS_TT_2X", "GROSS"]
def rt(coin, row, meas=None):
    """round-trip cost fraction (PREREG section 7). meas = measured bps (None -> not measured, fee only)."""
    m = (KRK_MEAS_BPS.get(coin) if meas is None else meas)
    mm = (m / 1e4) if m is not None else 0.0
    pf = max(0.016 + mm, 0.007)
    bus = 0.0004 + mm   # BUS_TT: 2 x Binance.US base taker 0.02% + same measured Kraken RT (Amendment 3; sensitivity only)
    return {"KRK_PF": pf, "KRK_PF_2X": 2 * pf, "KRK_PF_2X_D1": 2 * pf, "KRK_MAKER": 0.008 + mm,
            "HL_TT": 0.0009, "HL_MM": 0.0003, "BUS_TT": bus, "BUS_TT_2X": 2 * bus, "GROSS": 0.0}[row]
def delay_of(row): return 1 if row == "KRK_PF_2X_D1" else 0
UNITS = {"BTC": ["BTC"], "ETH": ["ETH"], "SOL": ["SOL"], "BASKET": ["BTC", "ETH", "SOL"]}
FM_VARIANTS = {"FM-FULL": ("CALM", "RANGE", "NERV"), "FM-CALM": ("CALM",), "FM-RANGE": ("RANGE",), "FM-NERV": ("NERV",)}
def family():
    fam = []
    for u in ["BTC", "ETH", "SOL", "BASKET"]:
        for v in ["FM-FULL", "FM-CALM", "FM-RANGE", "FM-NERV", "S1+RF", "RF-HOLD"]: fam.append(f"{v}|{u}")
    fam.append("S2+RF|U27"); assert len(fam) == 25
    return fam
M_HOLM = 25; N_TRIALS = 25; N_TRIALS_CUM = 227; SEED = 20261204; B_RAND = 1000; B_SHUF = 1000
def plateau_configs(variant):
    """PREREG G7: base + 0.8x / 1.2x one parameter at a time."""
    if variant in FM_VARIANTS:
        names = REGIME_PARAMS + sum((SUB_PARAMS[s] for s in FM_VARIANTS[variant]), [])
    else: names = list(REGIME_PARAMS)
    out = [("base", dict(BASE))]
    for n in names:
        for f in (0.8, 1.2):
            p = dict(BASE)
            if n == "P_FF": p[n] = round(1 - f * (1 - BASE[n]), 10)
            elif n in INT_PARAMS: p[n] = int(round(BASE[n] * f))
            else: p[n] = BASE[n] * f
            out.append((f"{n}x{f}", p))
    return out
