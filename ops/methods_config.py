"""Per-method search spec for methods_build.py (folders, extra files, terms, row keys).
Entries themselves (names, status, outcomes) live in ops/methods_entries.json.
Edit entries.json when a method's status/outcome changes, add a SPEC line here for a new method, then run:
    python3 <brain-root>/ops/methods_build.py
"""
import re
B = "backtests/"
LB = B + "lookback-2026"; LBD = LB + "/ten-year/dca"; LB10 = LB + "/ten-year"; LB5 = LB + "/five-year"
R2 = B + "round2-2026-12"; PHI = B + "2026-12-04-phi-designs"; WC = B + "2026-12-04-winter-cycle"
W2 = B + "2026-12-05-winter-2"; PS = B + "2026-12-04-pulse-set"; FM = B + "2026-12-04-four-mood"
LF = B + "2026-12-04-lowfee-scalping"; SH = B + "2026-12-05-shorts-futures-set"; B07 = B + "2026-12-03-b07-_batch"
PR = B + "preregs/"
D3 = B + "2026-12-03-"
DCA_SCOPE = ["FINDINGS.md", "decisions.md", "RULES.md", "references/SOURCES.md", "dashboard/", "decisions/", "raw/research/2026-12-04-dca-timing-popularity.md", LB]
ACT_SCOPE = ["FINDINGS.md", "decisions.md", "dashboard/", "decisions/", LB, R2 + "/PREREG-round2-2026-12-04.md", R2 + "/results.md"]
R2_SCOPE = ["FINDINGS.md", "decisions.md", "dashboard/", "decisions/", "references/", "raw/", R2, PHI, WC, PS, FM, W2, B + "PREREG-LOG.md"]

# id -> dict(folders, files, preregs, terms, scope, rows, sections, charts, chart_re, head, related, wide)
S = {}
def add(i, **k): S[i] = k

# ---- Recurring buys -------------------------------------------------------------------------
DCAF = dict(folders=[LBD], files=[LB + "/PLAN-2026-12-04-1140-lookback.md", LB + "/LEAD-BRAIN-NOTIFY.md"], scope=DCA_SCOPE,
            charts=["findings/recurring-buys/charts/*", "findings/archive/recurring-buys/*", LBD + "/charts/*"], wide=True)
add("M-0001", **DCAF, terms=[r"CS:\bM1\b", "Monthly on the 1st"], sections=[(LBD + "/results.md", r"Control levels", 120)])
add("M-0002", **DCAF, terms=[r"CS:\bM2\b", "1st and 15th"], sections=[(LBD + "/results.md", r"Control levels", 120)])
add("M-0003", **DCAF, terms=[r"CS:\bC3\b", "lump-sum", "Lump-sum"], sections=[(LBD + "/results.md", r"Control levels", 120), (LB10 + "/results.md", r"Lump-sum buy-and-hold", 40)])
add("M-0004", **DCAF, terms=[r"CS:\bB1\b(?!u)"], rows=[(LBD + "/results.md", [r"^B1(_|$)"])])
add("M-0005", **DCAF, terms=[r"CS:\bB1u\b"], rows=[(LBD + "/results.md", [r"^B1u(_|$)"])])
add("M-0006", **DCAF, terms=[r"CS:\bB2\b"], rows=[(LBD + "/results.md", [r"^B2(_|$)"])])
add("M-0007", **DCAF, terms=[r"CS:\bC0\b"], rows=[(LBD + "/results.md", [r"^C0(_|$)"])])
add("M-0008", **DCAF, terms=["day-and-hour", "heatmap", "grid pick"], rows=[(LBD + "/results.md", [r"^(biweekly|monthly)_"])])
# ---- WINTER-2 (queued) ----------------------------------------------------------------------
W2F = dict(folders=[W2], scope=None, wide=True, preregs=[], related=["M-0026"])
for i, t in [("M-0009", ["W2-A-DCA-PHASE", "WINTER-2 A"]), ("M-0010", ["W2-B-FIBGAP", "WINTER-2 B"]), ("M-0027", ["W2-C-FW", "WINTER-2 C"]),
             ("M-0028", ["W2-D-RANK", "WINTER-2 D"]), ("M-0029", ["W2-E-COMP", "WINTER-2 E"]), ("M-0108", ["Anchored Fibonacci day", "anchored Fib"])]:
    add(i, **W2F, terms=t + ["references/2026-12-05-d-winter-fractal-economics-review"], rows=[(W2 + "/PREREG.md", ["ANY:" + re.escape(t[0])])])
# ---- Active trading rules -------------------------------------------------------------------
ACTF = dict(folders=[LB10, LB5, LB + "/fee-aware", LB + "/benchmarks"], scope=ACT_SCOPE, wide=True,
            charts=["findings/active-trading/charts/*", "findings/archive/active-trading/*", LB10 + "/charts/*", LB5 + "/charts/*"])
def act(i, key, terms, rel):
    add(i, **ACTF, terms=terms, rows=[(LB10 + "/results.md", [key]), (LB5 + "/results.md", [key])], related=rel, chart_re=terms[0].replace("CS:", "").replace(r"\b", ""))
act("M-0011", r"^S1_combined", [r"CS:\bS1\b"], ["M-0013", "M-0014", "M-0015", "M-0016", "M-0018", "M-0082", "M-0078", "M-0042"])
act("M-0012", r"^S2_J1K1", [r"CS:\bS2\b"], ["M-0017", "M-0095"])
act("M-0013", r"^V1_", [r"CS:\bV1\b"], ["M-0011", "M-0018"])
act("M-0014", r"^V2_", [r"CS:\bV2\b"], ["M-0011", "M-0018"])
act("M-0015", r"^V3_", [r"CS:\bV3\b"], ["M-0011"])
act("M-0016", r"^V4_", [r"CS:\bV4\b"], ["M-0011"])
act("M-0017", r"^V5_", [r"CS:\bV5\b", "biweekly trading rule"], ["M-0012"])
act("M-0018", r"^V6_", [r"CS:\bV6\b"], ["M-0011", "M-0013", "M-0014"])
# ---- Round 2 (W, F, P) ------------------------------------------------------------------------
R2F = dict(folders=[R2], scope=R2_SCOPE, wide=True)
def r2(i, key, terms, chart, rel):
    add(i, **R2F, terms=terms, rows=[(R2 + "/results.md", [key]), (R2 + "/results-train-report.md", [key])], charts=chart, chart_re=key.replace("^", ""), related=rel)
CH_PHI = ["findings/golden-ratio-phi/charts/*"]; CH_FIB = ["findings/fibonacci/charts/*"]; CH_PUL = ["findings/pulse/charts/*"]
r2("M-0019", r"^W-4h", [r"CS:\bW-4h\b"], CH_PHI, ["M-0020", "M-0021", "M-0022", "M-0026", "M-0031"])
r2("M-0020", r"^W-1d", [r"CS:\bW-1d\b"], CH_PHI, ["M-0019", "M-0021", "M-0026"])
r2("M-0021", r"^W-1w", [r"CS:\bW-1w\b"], CH_PHI, ["M-0019", "M-0020"])
r2("M-0035", r"^F-4h", [r"CS:\bF-4h\b"], CH_FIB, ["M-0036", "M-0037", "M-0038", "M-0030"])
r2("M-0036", r"^F-1d", [r"CS:\bF-1d\b"], CH_FIB, ["M-0035", "M-0037", "M-0038"])
r2("M-0037", r"^F-1w", [r"CS:\bF-1w\b"], CH_FIB, ["M-0035", "M-0036"])
r2("M-0040", r"^P-4h", [r"CS:\bP-4h\b", "candle-proxy pulse"], CH_PUL, ["M-0041", "M-0043", "M-0044", "M-0045"])
r2("M-0041", r"^P-1d", [r"CS:\bP-1d\b"], CH_PUL, ["M-0040", "M-0043"])
r2("M-0042", r"^P-veto", [r"CS:\bP-veto\b", "Pulse as a skip filter"], CH_PUL, ["M-0011", "M-0040"])
# ---- Phi designs / winter cycle ------------------------------------------------------------------
PHIF = dict(folders=[PHI], scope=None, wide=True, charts=["findings/golden-ratio-phi/charts/*"], related=["M-0026", "M-0019"])
add("M-0022", **PHIF, terms=["PHI-TIME"], rows=[(PHI + "/results.md", [r"^PHI-TIME"])], chart_re="PHI-TIME")
add("M-0023", **PHIF, terms=["PHI-SWING"], rows=[(PHI + "/results.md", [r"^PHI-SWING"])], chart_re="PHI-SWING")
add("M-0024", **PHIF, terms=["PHI-CONF"], rows=[(PHI + "/results.md", [r"^PHI-CONF"])], chart_re="PHI-CONF")
add("M-0025", **PHIF, terms=["PHI-NEST"], rows=[(PHI + "/results.md", [r"^PHI-NEST"])], chart_re="PHI-NEST")
add("M-0026", folders=[WC], scope=None, terms=["WINTER-CYCLE", "WC-1d", "CX-PHI-"], wide=False,
    charts=["findings/golden-ratio-phi/charts/*", "findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png"],
    related=["M-0022", "M-0023", "M-0024", "M-0025", "M-0009", "M-0027", "M-0028", "M-0029"],
    sections=[(WC + "/results.md", r"## Verdict summary", 30)])
add("M-0030", folders=["raw/research/batch-04-phi-test"], terms=["phi-crypto-test", "batch-04-phi-test"], related=["M-0035", "M-0038"])
add("M-0031", terms=["Winter v3", "phi-d-winter-golden-ratio-markets"], related=["M-0019", "M-0026"])
add("M-0034", folders=[D3 + "phi-coherence-fft"], terms=["phi-coherence-fft"], related=["M-0026", "M-0120"])
add("M-0038", folders=[D3 + "fib-kraken-alt-swings"], terms=["fib-kraken-alt-swings"], charts=CH_FIB, related=["M-0035", "M-0036"])
add("M-0039", folders=[D3 + "round-number-levels"], terms=["round-number-levels", "round_number_osler"])
# ---- Pulse ------------------------------------------------------------------------------------
PSF = dict(folders=[PS], scope=None, wide=True, charts=["findings/pulse/charts/*"], related=["M-0040", "M-0041"])
add("M-0043", **PSF, terms=["PULSE-VOLSPIKE", r"CS:\bVS-(4h|1d)\b"], rows=[(PS + "/results.md", [r"^VS-"])], chart_re="VS-")
add("M-0044", **PSF, terms=["PULSE-QUIETLOUD", r"CS:\bQL-(4h|1d)\b"], rows=[(PS + "/results.md", [r"^QL-"])], chart_re="QL-")
add("M-0045", **PSF, terms=["PULSE-DIVERGE", r"CS:\bDV-(4h|1d)\b"], rows=[(PS + "/results.md", [r"^DV-"])], chart_re="DV-")
add("M-0046", **PSF, terms=["PULSE-TAKER", r"CS:\bTK-(4h|1d)\b", "TKS1000"], rows=[(PS + "/results.md", [r"^TK-"])], chart_re="TK-")
add("M-0047", folders=[], terms=["clockwork", "pulse-inter-trade-gaps", "pulse_veto"], related=["M-0049"])
add("M-0048", terms=["ragged gaps", "pulse-inter-trade-gaps"])
add("M-0049", folders=[D3 + "pulse-lengthening-gaps-fading"], terms=["pulse_fade", "pulse-lengthening-gaps-fading"], related=["M-0047"])
add("M-0050", folders=[D3 + "pulse-majors-clockwork-hawkes"], terms=["pulse-hawkes-intensity", "pulse-majors-clockwork-hawkes"])
add("M-0051", folders=[D3 + "pulse-fresh-token-auc-unique-buyers"], terms=["pulse-unique-wallets", "fresh-token-auc-unique-buyers"])
add("M-0055", folders=[D3 + "pulse-jittered-bot-sim"], terms=["pulse-jittered-bot-sim"])
add("M-0056", folders=[D3 + "pulse-veto-baseline"], terms=["pulse-veto-baseline"])
# ---- Whales / wallets --------------------------------------------------------------------------
add("M-0057", folders=[R2], scope=R2_SCOPE, terms=["round-2 B1", r"CS:\bB1 \(whale"], wide=True)
add("M-0058", folders=[R2], scope=R2_SCOPE, terms=["round-2 B3", "Smart-wallet filter"], wide=True)
add("M-0063", folders=[D3 + "throwaway-funding-chain-veto"], terms=["whale-funding-source-tracing", "throwaway-funding-chain-veto"])
add("M-0065", folders=[], terms=["smart_money_shadow", "smart-money-copy-following"], files=["backtests/paper-fleet/preregistration/smart_money_shadow.md"])
add("M-0066", folders=[D3 + "rug-deployer-graveyard"], terms=["rug-deployer-graveyard", "lineage_graveyard", "rug-dev veto", "rug-dev-veto"], preregs=[PR + "*rug-dev-veto*"], files=["backtests/paper-fleet/preregistration/lineage_graveyard.md"])
add("M-0067", folders=[D3 + "launch-bundle-screen"], terms=["launch-bundle", "bundled_nojito"], preregs=[PR + "*launch-bundle-screen*", PR + "*rug-dev-veto-and-launch-bundle*"], files=["backtests/paper-fleet/preregistration/launch_bundle_screen.md"])
add("M-0071", folders=[D3 + "pump-pattern-veto-coinbase"], terms=["pump-group avoid list", "pump-pattern-veto-coinbase", "pump-group-avoid-list"], preregs=[PR + "*pump-group-avoid-list*"])
add("M-0074", folders=[D3 + "clean-creator-history"], terms=["clean-creator-history", "CLEAN_2"])
add("M-0061", folders=[], terms=["Hyperliquid", "HL whale"], preregs=[PR + "whale-forward-paper*"])
add("M-0059", terms=["exchange netflow", "net flows"], preregs=[PR + "whale-forward-paper*"])
add("M-0060", terms=["wallet lineage", "Wallet lineage"], preregs=[PR + "whale-forward-paper*"])
add("M-0062", terms=["Whale Alert"], preregs=[PR + "whale-forward-paper*"])
# ---- Scalping, venues, shorts, moods -------------------------------------------------------------
add("M-0075", folders=[LF], scope=None, terms=["lowfee-scalping", "low-fee scalping"], head=[(LF + "/results-summary.md", 80)])
add("M-0078", folders=[SH], scope=None, wide=True, terms=["SHORT-ALLOWED", r"CS:\bSA-"], related=["M-0079", "M-0080", "M-0011"])
add("M-0079", folders=[SH], scope=None, wide=True, terms=["FUNDING-CARRY", r"CS:\bFC-"], related=["M-0078", "M-0086", "M-0148"])
add("M-0080", folders=[SH, B + "2026-12-06-hedge-v2"], scope=None, wide=True, terms=["HEDGE", r"CS:\bHG-"], related=["M-0078"])
add("M-0081", folders=[], terms=["prediction-markets-crypto-forward", "Polymarket"], preregs=[PR + "prediction-markets-crypto-forward*", PR + "*prediction-markets*"], related=["M-0116"])
add("M-0082", folders=[FM], scope=None, terms=["FOUR-MOOD", r"CS:\bFM-(FULL|CALM|RANGE|NERV)\b"], rows=[(FM + "/results.md", [r"^FM-", r"^S[12]\+RF"])], related=["M-0011", "M-0012"])
# ---- Timing -----------------------------------------------------------------------------------
add("M-0084", folders=[D3 + "time-of-day"], terms=["time-of-day", "timing_hour21"], files=["backtests/paper-fleet/preregistration/timing_hour21.md"])
add("M-0086", folders=[D3 + "funding-rate-windows"], terms=["funding-rate-windows"], related=["M-0079"])
add("M-0088", folders=[], terms=["macro no-entry", "timing_macro_weekend", "K2 windows"], preregs=[PR + "*macro-no-entry*"], files=["backtests/paper-fleet/preregistration/timing_macro_weekend.md"], related=["M-0089"])
add("M-0089", folders=[D3 + "macro-fomc-cpi-nfp"], terms=["macro-fomc-cpi-nfp"], related=["M-0088"])
add("M-0092", folders=[D3 + "quiet-vol-breakout"], terms=["quiet-vol-breakout"])
# ---- Batch 07 (Dec 3 screens) ------------------------------------------------------------------
def b07(i, slug, key, extra=(), prer=()):
    add(i, folders=[D3 + slug], scope=None, terms=[slug] + list(extra), rows=[(B07 + "/B07-SUMMARY.md", ["ANY:" + key])], files=[B07 + "/B07-SUMMARY.md", B07 + "/test_plan-COMMON.md"], preregs=list(prer))
b07("M-0093", "b07-stablecoin-supply", "stablecoin", prer=[PR + "*stablecoin-supply*"])
b07("M-0094", "b07-coinbase-premium", "premium")
b07("M-0095", "b07-xs-momentum", "momentum")
b07("M-0096", "b07-fear-greed", "fear", prer=[PR + "*fng-spread-context*"])
b07("M-0097", "b07-15m-reversal", "15m|reversal")
b07("M-0098", "b07-mstr-8k", "mstr|8k")
b07("M-0099", "b07-ethbtc-rotation", "eth.?btc")
b07("M-0100", "b07-liquidation-proxy", "liquidation")
b07("M-0101", "b07-hash-ribbons", "hash")
b07("M-0102", "b07-sol-dex-volume", "dex")
# ---- Filters / paper ----------------------------------------------------------------------------
add("M-0103", folders=[], terms=["binanceus-depth-veto", "depth logger", "F1 depth"], preregs=[PR + "binanceus-depth-veto*", PR + "binanceus-narrowing*"])
add("M-0104", folders=[], terms=["stablecoin-supply-btc-filter"], preregs=[PR + "*stablecoin-supply-btc-filter*"], related=["M-0093"])
add("M-0105", folders=[], terms=["common-veto-filter-clauses", "PATTERNPLUS"], preregs=[PR + "*common-veto-filter*", PR + "*veto-filter-prereg*", PR + "*token-unlock*", PR + "*macro-no-entry*"])
add("M-0106", folders=["backtests/paper-fleet"], terms=["paper-fleet", "paper fleet"], files=["paper-fleet.md"] + ["backtests/paper-fleet/preregistration/" + n for n in
    ["launch_bundle_screen.md", "lineage_graveyard.md", "pulse_fade.md", "pulse_fade_dex.md", "pulse_veto.md", "pulse_veto_dex.md", "round_number_osler.md",
     "smart_money_shadow.md", "timing_hour21.md", "timing_macro_weekend.md", "trend_momentum.md", "trend_momentum_dex.md"]])
add("M-0107", terms=["linked-articles-audit"])
# ---- Backlog items (no folders) ------------------------------------------------------------------
add("M-0111", terms=["Google Trends"]); add("M-0112", terms=["listing announcements", "US-exchange listing"]); add("M-0113", terms=["risk-reversal", "risk reversal"])
add("M-0114", terms=["STH cost-basis", "short-term-holder cost basis"]); add("M-0115", terms=["Crowd-euphoria", "euphoria veto"]); add("M-0116", terms=["Polymarket odds"], related=["M-0081"])
add("M-0117", terms=["spread multiplier", "fng-spread"], preregs=[PR + "*fng-spread-context*"], related=["M-0096"])
add("M-0109", terms=["cepstrum", "Cepstrum"], related=["M-0026"]); add("M-0110", terms=["sqrt(phi)", "square root of phi", "1.272"], related=["M-0026"])

# ---- Backup researcher studies kept under raw/research --------------------------------------------
add("M-0118", folders=["raw/research/backup-pulse-sample"], terms=["backup-pulse-sample", "pulse-sample-run"], related=["M-0119", "M-0048"])
add("M-0119", folders=["raw/research/backup-pulse-scaled"], terms=["backup-pulse-scaled", "pulse-logger"], related=["M-0118", "M-0103"])
add("M-0120", folders=["raw/research/backup-phi-winter-pilot"], terms=["backup-phi-winter-pilot", "phi-winter-harmonic-pilot", "Winter harmonic pilot"],
    files=["raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md"], related=["M-0034", "M-0026", "M-0031"])
# ---- lookback-2026 root and first DCA version; batch-07 batch folder ------------------------------------
for i in ["M-0001","M-0002","M-0003","M-0004","M-0005","M-0006","M-0007","M-0008"]:
    S[i]["folders"] = [LBD, LB + "/dca"]
    S[i]["files"] = S[i].get("files", []) + [LB + "/AMENDMENT-*", LB + "/PLAN-*"]
for i in ["M-0011","M-0012","M-0013","M-0014","M-0015","M-0016","M-0017","M-0018"]:
    S[i]["folders"] = [LB, LB10, LB5, LB + "/fee-aware", LB + "/benchmarks"]
for i in ["M-0093","M-0094","M-0095","M-0096","M-0097","M-0098","M-0099","M-0100","M-0101","M-0102","M-0103","M-0113"]:
    S[i]["folders"] = list(S.get(i, {}).get("folders", [])) + [B07]
    S[i]["wide"] = True

# ---- Results by market condition (Dec 5, 2026): regime re-cut; REPORT.md added to each covered method's trail ----
MR = "findings/market-regimes"
add("M-0121", folders=[MR], files=[MR + "/REGIME-RULE.md", MR + "/REPORT.md"], terms=["market-regimes", "How results change with market conditions"],
    charts=[MR + "/charts/*"], wide=False,
    related=["M-0001","M-0002","M-0003","M-0004","M-0011","M-0012","M-0082","M-0022","M-0043","M-0026","M-0093","M-0094"])
for _i in ["M-0001","M-0002","M-0003","M-0004","M-0011","M-0012","M-0013","M-0014","M-0015","M-0016","M-0017","M-0018",
           "M-0022","M-0023","M-0024","M-0025","M-0026","M-0043","M-0044","M-0045","M-0082",
           "M-0093","M-0094","M-0095","M-0096","M-0097","M-0098","M-0100","M-0101","M-0102"]:
    S.setdefault(_i, {})
    S[_i]["files"] = list(S[_i].get("files", [])) + [MR + "/REPORT.md"]

# ---- WEEKLY-DOW and GROSS-SIX (Dec 5, 2026) ----------------------------------------------
WD = B + "2026-12-05-weekly-dow"; GS = B + "2026-12-05-gross-six"
add("M-0123", folders=[WD], terms=["WEEKLY-DOW"], wide=False,
    charts=["findings/market-regimes/charts/2026-12-05-weekly-dow-regimes.png"],
    related=["M-0001", "M-0002", "M-0008", "M-0124"],
    sections=[(WD + "/results/results.md", r"## 1. Verdicts", 20),
              (WD + "/results/results.md", r"## 2. Best weekly day", 15)])
add("M-0124", folders=[GS], terms=["GROSS-SIX", "GROSS-SIX vs CONTROLS"], wide=False,
    files=[GS + "/report/ADDENDUM-C-LABELS.md"],
    charts=["findings/market-regimes/charts/2026-12-05-gross-six-regimes.png",
            "findings/market-regimes/charts/2026-12-05-gross-six-eras.png",
            GS + "/report/charts/*"],
    related=["M-0011", "M-0012", "M-0015", "M-0025", "M-0026", "M-0082", "M-0001", "M-0123"],
    sections=[(GS + "/results.md", r"## Edge bar", 20),
              (GS + "/results.md", r"## DSR", 20),
              (GS + "/report/ADDENDUM-C-LABELS.md", r"## 1. Kraken taker row", 45)])

# ---- Classic chart strategies (Lead Brain public-source study, 2026-12-06) ----------
# Descriptive-only untested ideas. Trails point at the shareable reference and SOURCES.md.
# No backtest folder yet.
TAREF = "references/2026-12-06-technical-analysis-strategies.md"
TAF = dict(files=[TAREF], scope=["references/SOURCES.md", TAREF], wide=False)
_TA = [
    ("M-0125", ["Dow Theory confirmation", "BTC ETH confirmation"], ["M-0011", "M-0139"]),
    ("M-0126", ["Failure swings", "nonfailure swing"], ["M-0023", "M-0137"]),
    ("M-0127", ["role reversal", "support and resistance"], ["M-0039", "M-0114"]),
    ("M-0128", ["Trendline bounce", "trendline break"], ["M-0011", "M-0092", "M-0131", "M-0141"]),
    ("M-0129", ["Fan principle", "fan lines"], ["M-0128"]),
    ("M-0130", ["45-degree", "trendline slope"], ["M-0128", "M-0138", "M-0141"]),
    ("M-0131", ["Trend channels", "price channel", "return line"], ["M-0128", "M-0092"]),
    ("M-0132", ["percentage retracements", "one-third", "two-thirds"], ["M-0133", "M-0035"]),
    ("M-0133", ["Fibonacci retracement zone", "38.2", "61.8 zone"], ["M-0035", "M-0036", "M-0037", "M-0030", "M-0132"]),
    ("M-0134", ["Speed resistance lines", "speedlines"], ["M-0132", "M-0128"]),
    ("M-0135", ["Internal trendlines"], ["M-0128"]),
    ("M-0136", ["Reversal days", "selling climax"], ["M-0140"]),
    ("M-0137", ["Double tops", "Double bottoms", "neckline"], ["M-0126"]),
    ("M-0138", ["Point and figure", "point-and-figure", "3-box"], ["M-0130", "M-0137"]),
    ("M-0139", ["Multi-timeframe", "degrees of trend"], ["M-0121", "M-0128", "M-0011"]),
    ("M-0140", ["open interest confirmation", "volume confirmation of breaks"], ["M-0136"]),
    ("M-0141", ["Logarithmic-scale trendlines", "semi-log trendline"], ["M-0128", "M-0131", "M-0130"]),
]
for _i, _terms, _rel in _TA:
    add(_i, **TAF, terms=_terms, related=_rel)

# ---- CB-5 (2026-12-06): four-gate harness, EMA/Donchian, TSMOM ------------------------------
CB5 = B + "2026-12-06-cb5-trend-harness"
for _i, _t, _rel in [("M-0142", ["four-gate", "_harness", "HX-COMMON", "Masters"], ["M-0011", "M-0143", "M-0144", "M-0145"]),
                     ("M-0143", ["EMA 20/50", "EMA-DONCHIAN", "EMA fast/slow"], ["M-0011", "M-0142"]),
                     ("M-0144", ["Donchian", "EMA-DONCHIAN"], ["M-0011", "M-0142"]),
                     ("M-0145", ["TSMOM", "volatility targeting"], ["M-0011"])]:
    add(_i, folders=[CB5, B + "_harness"], files=[B + "STATUS-CB5-2026-12-06.md"], scope=["references/SOURCES.md", B + "STATUS-CB5-2026-12-06.md"], wide=False, terms=_t, related=_rel)
# 2026-12-06 (Crypto Backtester): the PREREG-LOG row "CB-5 STATUS memo" lists backtests/STATUS-CB5-2026-12-06.md as a set; catalog_check wants it in study_paths of one row.
S["M-0142"]["preregs"] = [B + "STATUS-CB5-2026-12-06.md"]


# ---- CB-1 (2026-12-06): pulse taker-flow v2 and throwaway funding-chain veto v2 (Crypto Backtester) ------------
CB1_PTF = B + "2026-12-06-pulse-taker-flow"; CB1_TFV = B + "2026-12-06-throwaway-funding-veto"
add("M-0146", folders=[CB1_PTF], files=[CB1_PTF + "/PREREG.md", CB1_PTF + "/results.md"], preregs=[B + "STATUS-CB1-2026-12-06.md"], scope=["references/SOURCES.md", B + "STATUS-CB1-2026-12-06.md"], wide=False,
    terms=["pulse-taker-flow", "taker-flow veto", "PTF-S1", "PTF-S3A"], related=["M-0147", "M-0040", "M-0041", "M-0042", "M-0055"])
add("M-0147", folders=[CB1_TFV], files=[CB1_TFV + "/PREREG.md", CB1_TFV + "/results.md"], preregs=[B + "STATUS-CB1-2026-12-06.md"], scope=["references/SOURCES.md", B + "STATUS-CB1-2026-12-06.md"], wide=False,
    terms=["throwaway-funding-veto", "throwaway funding", "TFV-F1", "TFV-F2"], related=["M-0146", "M-0051", "M-0052"])

# ---- FC train-block fast-check (2026-12-06): descriptive cross-check, not official ------------
FCX = B + "2026-12-06-fc-fastcheck"
add("M-0148", folders=[FCX], files=[FCX + "/README.md"], scope=["references/SOURCES.md"], wide=False,
    terms=["FC-FASTCHECK", "fc-fastcheck", "CROSS-CHECK, NOT OFFICIAL"], related=["M-0079"])


# ---- CB-23 (2026-12-06): TA sets and two Fibonacci variants (preregs only) -------------------
CB23 = B + "2026-12-06-cb23-ta-fib"
for _i, _pf, _t in [("M-0125", "PREREG-DOW.md", ["PREREG-DOW", "DOW-CONF"]), ("M-0128", "PREREG-TL.md", ["PREREG-TL", "TL-BREAK"]),
                    ("M-0131", "PREREG-CH.md", ["PREREG-CH", "CH-REG"]), ("M-0136", "PREREG-VR.md", ["PREREG-VR", "VR-SC"]),
                    ("M-0139", "PREREG-WT.md", ["PREREG-WT", "WT-FILTER"])]:
    _s = S[_i]
    _s["folders"] = list(_s.get("folders", [])) + [CB23]
    _s["files"] = list(_s.get("files", [])) + [CB23 + "/prereg/" + _pf, CB23 + "/prereg/PREREG-CB23-COMMON.md", CB23 + "/REVIEW-PACKET-for-O3.md"]
    _s["terms"] = list(_s.get("terms", [])) + _t
for _i, _t, _rel in [("M-0149", ["FR-L0382", "ByStock"], ["M-0035", "M-0036", "M-0037", "M-0133", "M-0150"]),
                     ("M-0150", ["FR-GP", "golden pocket"], ["M-0035", "M-0036", "M-0037", "M-0133", "M-0149"])]:
    add(_i, folders=[CB23], files=[CB23 + "/prereg/PREREG-FIB.md", CB23 + "/prereg/PREREG-CB23-COMMON.md", CB23 + "/REVIEW-PACKET-for-O3.md"],
        scope=["references/SOURCES.md", "references/2026-12-06-method-variants-block2.md"], wide=False, terms=_t, related=_rel)

# ---- What-if 1/5/10 backfill (2026-12-06, Crypto Backtester): descriptive tables, no new test; folder holds code, data overlay, per-trade CSVs and results.md ----
WI = B + "2026-12-06-what-if-1-5-10"
for _i in ["M-0001"]:
    S[_i]["folders"] = list(S[_i].get("folders", [])) + [WI]

# ---- SA-03 / SA-05 block backfill (2026-12-06, Crypto Backtester): descriptive post-hoc venue and regime blocks for ops/method_blocks/; no new test ----
SAB = B + "2026-12-06-sa-blocks-backfill"
for _i in ["M-0001"]:
    S[_i]["folders"] = list(S[_i].get("folders", [])) + [SAB]

# ---- Timing variants package (2026-12-06, Crypto Backtester): M-0151; prereg filed 18:44 MST, not code-locked, not run ----
TV = B + "2026-12-06-timing-variants"
TVP = TV + "/prereg"
add("M-0151", folders=[TV], files=[
        TVP + "/PREREG-TV-COMMON.md", TVP + "/PREREG-TV-S1S2.md", TVP + "/PREREG-TV-WINTER.md",
        TVP + "/PREREG-TV-FIB.md", TVP + "/PREREG-TV-PULSE.md", TVP + "/PREREG-TV-EVENT.md",
        TVP + "/PREREG-TV-OTHER.md", TVP + "/PREREG-TV-TAPAPER.md", TVP + "/SHA256SUMS.txt",
        TVP + "/DEFINITIONS-T1-T2.md", TVP + "/CELL-TO-PARENT-MAP.md", TVP + "/ELIGIBLE-PARENTS.md",
        TVP + "/FORMAT-COMPARISON-LINES.md", TVP + "/README.md", TVP + "/CB23-INTERACTION-NOTES.md",
    ],
    scope=["references/2026-12-06-variants-o3-fixes-da2a346d.md", "references/2026-12-06-timing-variants-blocks1-3.md"],
    wide=False,
    terms=["timing variants", "T-variant", "PREREG-TV-COMMON", "-T1", "-T2"],
    related=["M-0011", "M-0012", "M-0017", "M-0035", "M-0040"])


# ---- CB-23 widening extension (2026-12-06, Crypto Backtester): new row M-0152; prereg only, nothing run ----
add("M-0152", folders=[CB23 + "/widening-feasibility"], files=[CB23 + "/prereg/PREREG-CB23-WIDENING.md", CB23 + "/prereg/NOTE-CB23-COMMON-3-o3-conditions-C-o1-to-C-o5.md", CB23 + "/prereg/NOTE-CB23-COMMON-4-binance-us-venue-row.md", CB23 + "/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md", CB23 + "/REVIEW-PACKET-for-O3.md"],
    scope=["references/SOURCES.md", "references/2026-12-06-method-variants-block2.md", "references/2026-12-06-ta-strategies-code-ready-rules.md"], wide=False,
    terms=["PREREG-CB23-WIDENING", "CB-23 widening", "cb23w"], related=["M-0125", "M-0128", "M-0131", "M-0136", "M-0139", "M-0149", "M-0150"])
