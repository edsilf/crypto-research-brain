"""four-mood frozen constants (PREREG.md sha c1f7654e...692a; AMENDMENT-4 2026-12-05 O3 review aaa80965). Nothing here is tuned."""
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
    RISK_CAP=0.005,   # Amendment 4 item 2: notional <= RISK_CAP x equity / stop_fraction (None only in legacy mechanics self-tests)
    RR_CHECK=True,    # Amendment 4 item 3: RANGING R:R >= 1.5 at the fill (False only in the source-as-written descriptive book)
    K_DD=0.15, K_COOLDOWN=720, K_DAILY=0.02, K_STREAK=3, K_STREAK_PAUSE=24, K_MAXOPEN=3,
)
REGIME_PARAMS = ["T_TREND", "T_FLAT", "P_LOW", "P_FF", "DD_FF", "RHO_NERV", "BW_MAX", "N_SLOPE", "N_PCT", "N_RISE", "N_BAND"]
SUB_PARAMS = {"CALM": ["BO_C", "STOP_C", "TRAIL_C", "HOLD_C"], "RANGE": ["ZONE", "STOP_R", "HOLD_R"], "NERV": ["BO_N", "STOP_N", "TRAIL_N", "HOLD_N"]}
K_DAILY_SENS = 0.03                 # Amendment 4 item 1: the 3% value appears only in the source-as-written descriptive book
K3_LABEL = "kill switch 3%: not the team limit"
# Amendment 4 (Lead Brain 2026-12-05 11:14 MST correction): descriptive comparison book, FM variants only. No gate, no Holm slot, not in m.
SOURCE_AS_WRITTEN = dict(K_DAILY=0.03, RISK_CAP=None, RR_CHECK=False)
SAW_LABEL = "source as written, not team limits (3% daily kill: kill switch 3%: not the team limit; 1 unit = full equity; no RANGING R:R check); descriptive only, no gate, no Holm slot, not in m"
RR_MIN = 1.5; RR_TOL = 1e-9         # Amendment 4 item 3: RANGING skip unless (target - E) / (E - stop) >= 1.5 - 1e-9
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
# Amendment 4 item 5: RF-HOLD stays in m = 25 (the PREREG counts it) with O3's NON-COMPLIANT label; stricter reading: it enters Holm with p = 1 forced.
NON_COMPLIANT = {"RF-HOLD"}
NON_COMPLIANT_LABEL = "NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)"
RR_NOT_ENFORCED_LABEL = "R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper without a new prereg that adds an entry-time R:R rule"
# DSR: n_trials at m = 25 AND at the team cumulative count (floor 314 = highest cumulative count on PREREG-LOG 2026-12-05; raise-only via --cum-trials,
# and raised further by effective configs evaluated, see run_fourmood.cum_trials).
M_HOLM = 25; N_TRIALS = 25; N_TRIALS_CUM = 314; N_TRIALS_CUM_FLOOR_O3 = 227; SEED = 20261204; B_RAND = 1000; B_SHUF = 1000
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
