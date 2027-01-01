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
        TVP + "/NOTE-TV-1-rejected-cells-and-runnable-list-2026-12-06.md", TVP + "/NOTE-TV-2-risk-wall-stops-short-legs-2026-12-06.md", TVP + "/NOTE-TV-3-split-holdout-data-pins-m0017-2026-12-06.md", TVP + "/NOTE-TV-4-cell-definitions-labels-sources-2026-12-06.md", TVP + "/NOTE-TV-5-stats-frozen-section6-costs-dsr-holm-2026-12-06.md", TVP + "/NOTE-TV-6-synthetic-power-control-2026-12-06.md", TVP + "/SHA256SUMS-NOTES-2026-12-06.txt",
    ],
    scope=["references/2026-12-06-variants-o3-fixes-da2a346d.md", "references/2026-12-06-timing-variants-blocks1-3.md", "raw/reviews/overseer-3/2026-12-06-timing-variants-prereg-review.md"],
    wide=False,
    terms=["timing variants", "T-variant", "PREREG-TV-COMMON", "-T1", "-T2"],
    related=["M-0011", "M-0012", "M-0017", "M-0035", "M-0040"])


# ---- CB-23 widening extension (2026-12-06, Crypto Backtester): new row M-0152; prereg only, nothing run ----
add("M-0152", folders=[CB23 + "/widening-feasibility"], files=[CB23 + "/prereg/PREREG-CB23-WIDENING.md", CB23 + "/prereg/NOTE-CB23-COMMON-3-o3-conditions-C-o1-to-C-o5.md", CB23 + "/prereg/NOTE-CB23-COMMON-4-binance-us-venue-row.md", CB23 + "/prereg/NOTE-CB23-COMMON-5-correct-note4-jurisdiction-group.md", CB23 + "/REVIEW-PACKET-for-O3.md"],
    scope=["references/SOURCES.md", "references/2026-12-06-method-variants-block2.md", "references/2026-12-06-ta-strategies-code-ready-rules.md"], wide=False,
    terms=["PREREG-CB23-WIDENING", "CB-23 widening", "cb23w"], related=["M-0125", "M-0128", "M-0131", "M-0136", "M-0139", "M-0149", "M-0150"])


# ---- Profit-saving research (2026-12-06, for Lead Brain; the Owner via Brain Architect 9:17 PM, 33% ideas 9:20 PM): M-0153 to M-0160; research and queue only, nothing run ----
PSQ = B + "queue/2026-12-06-profit-saving-queue.md"
for _i, _t, _rel in [("M-0153", ["PS-HOUSE", "house money"], ["M-0003", "M-0154", "M-0158"]),
                     ("M-0154", ["PS-SLICE33", "Doubling-slice"], ["M-0003", "M-0153", "M-0158"]),
                     ("M-0155", ["PS-CAL", "Calendar rebalance"], ["M-0003", "M-0156"]),
                     ("M-0156", ["PS-BAND", "Threshold-band rebalance"], ["M-0003", "M-0155"]),
                     ("M-0157", ["PS-HWM33", "High-water-mark skim"], ["M-0003", "M-0154"]),
                     ("M-0158", ["PS-PARTIAL-TRAIL", "Partial take-profit"], ["M-0003", "M-0153", "M-0154"]),
                     ("M-0159", ["PS-SAVE33", "never-sold bag"], ["M-0017", "M-0160", "M-0003"]),
                     ("M-0160", ["PS-CORE33", "33% core hold"], ["M-0017", "M-0159", "M-0003"])]:
    add(_i, folders=([B + "queue"] if _i == "M-0153" else [B + "2026-12-07-profit-saving-b"] if _i in ("M-0159", "M-0160") else []), files=[PSQ] + ([B + "2026-12-07-profit-saving-b/prereg/PREREG-PS-B.md"] if _i in ("M-0154", "M-0155", "M-0156", "M-0157", "M-0158") else []), scope=["references/2026-12-06-profit-saving-research.md"], wide=False, terms=_t, related=_rel)

# ---- The Owner's traded-slice sweep (2026-12-06 9:34-9:35 PM, via Brain Architect): M-0161, flip of M-0160; research and queue only, nothing run ----
add("M-0161", folders=[B + "2026-12-07-profit-saving-b"], files=[PSQ], scope=["references/2026-12-06-profit-saving-research.md"], wide=False,
    terms=["PS-SLICE-SWEEP", "traded-slice", "the Owner's traded-slice sweep"], related=["M-0160", "M-0159", "M-0017", "M-0003"])

# ---- Dec 8 tested-strategy shortlist DRAFT preregs (Crypto Researcher, for Lead Brain): M-0162..M-0164; DRAFT only, nothing run ----
_SLD = "raw/research/preregs-draft/"
_SLC = _SLD + "2026-12-08-DRAFT-prereg-COMMON-long-short-timing.md"
for _i, _f, _t, _rel in [("M-0162", "V5", ["V5-T-A", "V5 long-short timing draft", "CMB-1", "CMB-2"], ["M-0017", "M-0012", "M-0078"]),
                         ("M-0163", "VS1d", ["VS-T-A", "VS-1d long-short timing draft", "CMB-3", "CMB-4"], ["M-0043", "M-0088"]),
                         ("M-0164", "P1d", ["P-T-A", "P-1d long-short timing draft", "CMB-5"], ["M-0041", "M-0078"])]:
    add(_i, folders=[], files=["raw/research/2026-12-08-tested-strategy-shortlist.md"], preregs=[_SLD + "2026-12-08-DRAFT-prereg-" + _f + "-timing-long-short.md", _SLC],
        scope=["raw/research/2026-12-08-tested-strategy-shortlist.md"], wide=False, terms=_t, related=_rel)

# ---- BTC drawdown-trigger DCA (M-0165) and BTC split-timing ladder (M-0166), 2026-12-08, Lead Brain OVERDRIVE brief and parent add-ons; locked, NOT RUN ----
add("M-0165", folders=[B + "2026-12-08-btc-drawdown-dca"], files=["references/2026-12-08-bitstamp-ohlc-terms-check.md"], scope=["references/2026-12-08-bitstamp-ohlc-terms-check.md"], wide=False,
    terms=["btc-drawdown-dca", "drawdown DCA", "BTC-DD-DCA"], related=["M-0001", "M-0003", "M-0166"])
add("M-0166", folders=[B + "2026-12-08-btc-split-timing-ladder"], files=["references/2026-12-08-bitstamp-ohlc-terms-check.md"], scope=["references/2026-12-08-bitstamp-ohlc-terms-check.md"], wide=False,
    terms=["btc-split-timing-ladder", "split timing ladder", "BTC-SPLIT-LADDER"], related=["M-0001", "M-0003", "M-0165"])

# ---- Dec 8 higher-frequency DRAFT prereg family (Crypto Researcher, the Owner's direction via Lead Brain 10:32 MST): M-0167..M-0172; DRAFT only, nothing run ----
_HFD = "raw/research/preregs-draft/"
_HFC = _HFD + "2026-12-08-DRAFT-prereg-HF-family-COMMON.md"
for _i, _f, _t, _rel in [("M-0167", "HF-V5", ["V5H-1", "HF-V5"], ["M-0017", "M-0162"]),
                         ("M-0168", "HF-VS", ["VSH-1", "HF-VS"], ["M-0043", "M-0163"]),
                         ("M-0169", "HF-P", ["PH-1", "HF-P"], ["M-0041", "M-0164"]),
                         ("M-0170", "HF-REGIME", ["RG-1", "HF-REGIME"], ["M-0015", "M-0011", "M-0043"]),
                         ("M-0171", "HF-MULTIHORIZON", ["MH-S", "HF-MULTIHORIZON"], ["M-0143", "M-0144"]),
                         ("M-0172", "HF-TREND28-5", ["TR-S", "HF-TREND28-5"], ["M-0143", "M-0144"])]:
    add(_i, folders=[], files=["raw/research/2026-12-08-tested-strategy-shortlist.md"], preregs=[_HFD + "2026-12-08-DRAFT-prereg-" + _f + ".md", _HFC],
        scope=["raw/research/2026-12-08-tested-strategy-shortlist.md"], wide=False, terms=_t, related=_rel)

# ---- BACKUP phi timing candidate preregs (2026-12-08, Secondary Researcher): M-0173; candidate preregs, pending O3+Lead Brain keys, not frozen ----
add("M-0173", folders=[B + "2026-12-08-backup-phi-timing"], files=["raw/research/2026-12-08-backup-phi-timing-variants.md"], preregs=["backtests/2026-12-08-backup-phi-timing/prereg/*"],
    scope=["raw/research/2026-12-08-backup-phi-timing-variants.md", "references/2026-12-08-backup-phi-fibonacci-timing-literature.md"], wide=False,
    terms=["backup-phi-timing", "FIB-DAYCOUNT", "PHI-HOLD-CLOCK", "PHI-RETRACE-IN-WINDOW", "FIB-LADDER-TREND", "PARENT-LEAD BRIDGE"],
    related=["M-0032", "M-0108", "M-0022", "M-0010", "M-0021", "M-0026", "M-0025", "M-0034"])
# Cross-links to V1 FIB-DAYCOUNT (M-0173) from M-0032 and M-0108; copy the shared WINTER-2 related list so other WINTER-2 rows are unchanged.
add("M-0032", related=["M-0173"])
S["M-0108"]["related"] = list(S["M-0108"].get("related", [])) + ["M-0173"]

# ---- O3 batch 3 refiles (-v2) (Crypto Researcher, 2026-12-08): v2 files linked to the existing rows ----
for _i, _f in [("M-0163", "VS1d-timing-long-short"), ("M-0164", "P1d-timing-long-short")]:
    S[_i].setdefault("preregs", []).append("raw/research/preregs-draft/2026-12-08-DRAFT-prereg-" + _f + "-v2.md")
    S[_i]["preregs"].append("raw/research/preregs-draft/2026-12-08-DRAFT-prereg-COMMON-long-short-timing-v2.md")
for _i, _f in [("M-0169", "HF-P"), ("M-0171", "HF-MULTIHORIZON"), ("M-0172", "HF-TREND28-5")]:
    S[_i].setdefault("preregs", []).append("raw/research/preregs-draft/2026-12-08-DRAFT-prereg-" + _f + "-v2.md")
    S[_i]["preregs"].append("raw/research/preregs-draft/2026-12-08-DRAFT-prereg-HF-family-COMMON-v2.md")

# ---- BATCH1 v2 Block A study folder & notes-work verification folder (2026-12-11, Lead Researcher, Lead Brain check-in) ----
B1_DIR = B + "2026-12-10-batch1"
B1_NW = B + "2026-12-10-batch1-notes-work"
for _i in [f"M-{n:04d}" for n in range(174, 209)]:
    add(_i, folders=([B1_DIR, B1_NW] if _i == "M-0174" else [B1_DIR]), wide=False)

# ---- RetroValix v2 Block A study folder (2026-12-11, Lead Researcher, Lead Brain check-in) ----
RV_DIR = B + "2026-12-10-retrovalix"
for _i in ["M-0216", "M-0217", "M-0218"]:
    add(_i, folders=[RV_DIR], wide=False)

# ---- ML decision-tree / gradient-boosting future idea (2026-12-11, Lead Researcher, Lead Brain check-in; HELD) ----
add("M-0223", folders=[], files=["research/ML-TREE-MODELS-FUTURE-IDEA-2026-12-10.md"],
    scope=["research/ML-TREE-MODELS-FUTURE-IDEA-2026-12-10.md"], wide=False,
    terms=["ML-TREE", "LightGBM", "gradient boosting", "decision-tree"], related=["M-0001", "M-0003", "M-0174"])

# ---- Regime-switching / session-timing preregs RS-ONIGHT and RS-MOOD (2026-12-11, Crypto Researcher, Lead Brain 8:10 AM MT check-in, backlog CR-26) ----
_RS_P = ["raw/research/preregs-draft/RS-COMMON-v1.md", "raw/research/preregs-draft/RS-SHA256SUMS.txt"]
add("M-0224", folders=[], files=["raw/research/2026-12-09-regime-switching-timing-candidates.md"], preregs=["raw/research/preregs-draft/RS-ONIGHT-v1.md"] + _RS_P,
    scope=["raw/research/2026-12-09-regime-switching-timing-candidates.md"], wide=False,
    terms=["RS-ONIGHT", "RS1-G0", "RS1-SMA", "RS1-MAX", "overnight hold", "New York clock"], related=["M-0083", "M-0084", "M-0174", "M-0216"])
add("M-0225", folders=[], files=["raw/research/2026-12-09-regime-switching-timing-candidates.md", "findings/market-regimes/REGIME-RULE.md"], preregs=["raw/research/preregs-draft/RS-MOOD-v1.md"] + _RS_P,
    scope=["raw/research/2026-12-09-regime-switching-timing-candidates.md"], wide=False,
    terms=["RS-MOOD", "RS4-MSA", "RS4-MSB", "mood switch"], related=["M-0082", "M-0121", "M-0216", "M-0174", "M-0178"])

# ---- O1 SHRINK amendments for M-0164, M-0172, M-0119 (2026-12-12, Lead Researcher, Lead Brain 10:10 AM MT catch-up round) ----
for _i, _f in [("M-0164", "P1D"), ("M-0172", "TREND")]:
    S[_i].setdefault("preregs", []).append("raw/research/preregs-draft/" + _f + "-AMENDMENT-3-v1.md")
    S[_i]["preregs"].append("raw/research/preregs-draft/" + _f + "-AMENDMENT-3-SHA256SUMS.txt")
S["M-0119"].setdefault("preregs", []).extend(["raw/research/backup-pulse-scaled/PREREG-2026-12-12-backup-pulse-scaled-amendment-20261212-1022-O1-SHRINK-C1-C8.md", "raw/research/backup-pulse-scaled/PULSE-SCALED-AMENDMENT-7-SHA256SUMS.txt"])

# ---- Cross-method combination family CX1..CX6 (2026-12-12, Lead Researcher, Lead Brain 10:10 AM MT catch-up round + the Owner 10:11 AM MT doubled batch) ----
_CX_P = ["raw/research/preregs-draft/COMBO-FAMILY-v1.md", "raw/research/preregs-draft/COMBO-COMMON-v1.md", "raw/research/preregs-draft/COMBO-SHA256SUMS.txt"]
_CX_F = ["raw/research/2026-12-12-cross-method-combos-evidence.md"]
for _i, _t, _r in [
    ("M-0226", ["CX1", "ROT-VT", "CX1-RV40", "CX1-GA40"], ["M-0196", "M-0217", "M-0145", "M-0214"]),
    ("M-0227", ["CX2", "DD-THROTTLE", "equity-curve throttle"], ["M-0196", "M-0174", "M-0165", "M-0197"]),
    ("M-0228", ["CX3", "TURTLE-200", "CX3-DC", "CX3-CH"], ["M-0144", "M-0174", "M-0195", "M-0177"]),
    ("M-0229", ["CX4", "ROT-IV200", "CX4-T2M20-IV"], ["M-0196", "M-0214", "M-0174"]),
    ("M-0230", ["CX5", "PULLBACK", "CX5-TX", "CX5-BX"], ["M-0198", "M-0178", "M-0174", "M-0175"]),
    ("M-0231", ["CX6", "ST-WEEKLY", "CX6-EN", "CX6-EX"], ["M-0176", "M-0209", "M-0139"])]:
    add(_i, folders=[], files=_CX_F, preregs=list(_CX_P), scope=list(_CX_F), wide=False, terms=_t, related=_r)

# ---- Backup top-6 standalone family BK-TOP6-FAMILY-v1 + Amendment 1 (2026-12-12, Crypto Researcher [backup], Lead Brain 10:24 / 10:48 AM MT; job tag bk-top6-v1) ----
_BK_P = ["raw/research/preregs-draft/2026-12-12-backup-top6-standalone-family-prereg.md", "raw/research/preregs-draft/2026-12-12-backup-top6-standalone-family-prereg.md.sha256", "raw/research/preregs-draft/2026-12-12-backup-top6-standalone-family-prereg-amendment-1.md", "raw/research/preregs-draft/2026-12-12-backup-top6-standalone-family-prereg-amendment-1.md.sha256"]
_BK_F = ["raw/research/2026-12-12-backup-btc-eth-sol-standalone-methods.md"]
for _i, _t, _r in [
    ("M-0232", ["BK-05", "UPSIDE-VAR", "BK-05-BTC"], ["M-0174", "M-0216"]),
    ("M-0233", ["BK-03", "NEAR365", "BK-03-B-BTC"], ["M-0237", "M-0174"]),
    ("M-0234", ["BK-16", "REBAL-THIRDS", "BK-16-2-MONTHLY"], ["M-0229", "M-0196"]),
    ("M-0235", ["BK-01", "KAMA", "BK-01-A-BTC"], ["M-0174", "M-0176"]),
    ("M-0236", ["BK-02", "CLENOW", "BK-02-A-PF"], ["M-0196", "M-0229"]),
    ("M-0237", ["BK-12", "R1W", "BK-12-B-BTC"], ["M-0233", "M-0196"])]:
    add(_i, folders=[], files=_BK_F, preregs=list(_BK_P), scope=list(_BK_F), wide=False, terms=_t, related=_r)

# ---- COMBO-AMENDMENT-1-v1 closes O3 C1 to C12 for M-0226..M-0231 (2026-12-12, Lead Researcher, Lead Brain 10:54 AM MT) ----
for _i in ["M-0226", "M-0227", "M-0228", "M-0229", "M-0230", "M-0231"]:
    S[_i].setdefault("preregs", []).append("raw/research/preregs-draft/COMBO-AMENDMENT-1-v1.md")

# ---- catalog coverage for the two Dec 12 code-lock folders (Lead Researcher, 2026-12-12 11:05 MST; catalog_check gap, Lead Brain 10:54 AM MT request required exit 0) ----
S["M-0164"].setdefault("folders", []).append("backtests/2026-12-12-p-1d-v2")
S["M-0172"].setdefault("folders", []).append("backtests/2026-12-12-trend-28-5-v2")

# ---- M-0164 / M-0172 v2 CODE LOCK v1 study folders (2026-12-12 11:02 MST, Crypto Backtester, Lead Brain 10:39 AM MT order; PREREG-LOG lines 695-696) ----
add("M-0164", folders=[B + "2026-12-12-p-1d-v2"], wide=False)
add("M-0172", folders=[B + "2026-12-12-trend-28-5-v2"], wide=False)

# ---- BK-TOP6-FAMILY-v1 CODE LOCK v1 study folder (2026-12-12 11:22 MST, Crypto Backtester, Lead Brain Dec 12 order; O2 re-review bd34c0cc line 698; PREREG-LOG line 704) ----
for _i in ["M-0232", "M-0233", "M-0234", "M-0235", "M-0236", "M-0237"]:
    add(_i, folders=[B + "2026-12-12-bk-top6-v1"], wide=False)

# ---- COMBO-FAMILY-v1 CODE LOCK v1 study folder (2026-12-12 12:25 MST, Crypto Backtester, Lead Brain Dec 12 queue order; O3 re-review 3bccefc4 line 699; PREREG-LOG line 729) ----
for _i in ["M-0226", "M-0227", "M-0228", "M-0229", "M-0230", "M-0231"]:
    add(_i, folders=[B + "2026-12-12-combo-v1"], wide=False)

# ---- SLR stop-loss re-research family M-0238..M-0240 (2026-12-12, Lead Researcher, Lead Brain Noon check-in; the Owner's Stop-Loss Research Rule 12:02 PM MT) ----
_SLR_P = ["raw/research/preregs-draft/SLR-FAMILY-v1.md", "raw/research/preregs-draft/SLR-COMMON-v1.md", "raw/research/preregs-draft/SLR-SHA256SUMS.txt"]
_SLR_F = ["raw/research/2026-12-12-no-stop-loss-reresearch-audit.md"]
for _i, _t, _r in [
    ("M-0238", ["SLR-T1", "SLR-T1-BTC", "SLR-T1-ETH", "SLR-T1-SOL"], ["M-0174", "M-0195", "M-0198", "M-0227", "M-0235"]),
    ("M-0239", ["SLR-R1-M20", "R1 + stop"], ["M-0196", "M-0226", "M-0227", "M-0229"]),
    ("M-0240", ["SLR-TR", "SLR-TR-S", "SLR-TR-SW"], ["M-0172", "M-0145", "M-0205"])]:
    add(_i, folders=[], files=_SLR_F, preregs=list(_SLR_P), scope=list(_SLR_F), wide=False, terms=_t, related=_r)
S["M-0172"].setdefault("preregs", []).extend(_SLR_P)
S["M-0172"].setdefault("files", []).extend(_SLR_F)

# ---- SLR-AMENDMENT-1-v1 closes O1 C1 to C9 for M-0238..M-0240 (2026-12-12, Lead Researcher, Lead Brain 12:40 PM MT) ----
for _i in ["M-0238", "M-0239", "M-0240"]:
    S[_i].setdefault("preregs", []).append("raw/research/preregs-draft/SLR-AMENDMENT-1-v1.md")

# ---- SLR-FAMILY-v1 CODE LOCK v1 study folder (2026-12-12 13:15 MST, Crypto Backtester, Lead Brain Dec 12 order; O1 clearance 0a829ef5 line 737; PREREG-LOG line 741) ----
for _i in ["M-0238", "M-0239", "M-0240"]:
    add(_i, folders=[B + "2026-12-12-slr-v1"], wide=False)


# ---- MKT-REGIME market-type switching family M-0241..M-0244 (2026-12-13, Lead Researcher, Lead Brain Sun Dec 13 8:19 PM MT check-in; the Owner Dec 8 backlog; Dec 12 Stop-Loss and Three-Criteria rules) ----
_MKT_P = ["raw/research/preregs-draft/MKT-REGIME-FAMILY-v1.md", "raw/research/preregs-draft/MKT-REGIME-COMMON-v1.md", "raw/research/preregs-draft/MKT-REGIME-SHA256SUMS.txt"]
_MKT_F = ["raw/research/2026-12-13-market-type-switching-evidence.md"]
for _i, _t, _r in [
    ("M-0241", ["MR-A-BTC", "MR-A-ETH", "MR-A-SOL"], ["M-0225", "M-0238", "M-0174"]),
    ("M-0242", ["MR-B-BTC", "MR-B-ETH", "MR-B-SOL"], ["M-0225", "M-0179", "M-0082"]),
    ("M-0243", ["MR-C-BE", "MR-C-BES"], ["M-0227", "M-0214", "M-0082"]),
    ("M-0244", ["MR-D-ETH", "MR-D-SOL"], ["M-0229", "M-0196", "M-0216"])]:
    add(_i, folders=[], files=_MKT_F, preregs=list(_MKT_P), scope=list(_MKT_F), wide=False, terms=_t, related=_r)
# MKT-REGIME source lines L162 to L168 in references/SOURCES.md name M-0241..M-0244 (R-RESEARCH link; 2026-12-13, Lead Researcher)
for _i in ["M-0241", "M-0242", "M-0243", "M-0244"]:
    S[_i]["scope"].append("references/SOURCES.md")

# ---- Backup stop-first family BK-RC6-FAMILY-v1 + Amendment 1 (2026-12-13, Crypto Researcher [backup], Lead Brain 8 PM MT Dec 13 check-in; job tag bk-rc6-v1) ----
_RC6_P = ["raw/research/preregs-draft/2026-12-13-backup-rc6-stop-first-family-prereg.md", "raw/research/preregs-draft/2026-12-13-backup-rc6-stop-first-family-prereg.md.sha256", "raw/research/preregs-draft/2026-12-13-backup-rc6-stop-first-family-prereg-amendment-1.md", "raw/research/preregs-draft/2026-12-13-backup-rc6-stop-first-family-prereg-amendment-1.md.sha256"]
_RC6_F = ["raw/research/2026-12-13-backup-stop-first-rc6-batch.md"]
for _i, _t, _r in [
    ("M-0245", ["BK-09", "MAX30", "BK-09-A-PF"], ["M-0196", "M-0205", "M-0239", "M-0227", "M-0241"]),
    ("M-0246", ["BK-15", "BK-15-BTC", "R90+VOL"], ["M-0145", "M-0171", "M-0040", "M-0227"]),
    ("M-0247", ["BK-10", "AVWAP", "BK-10-BTC"], ["M-0182", "M-0127", "M-0134"]),
    ("M-0248", ["BK-04-B", "SKEW60", "BK-04-B-BTC"], ["M-0217", "M-0145", "M-0238"]),
    ("M-0249", ["BK-06-B", "AMIHUD", "BK-06-B-BTC"], ["M-0103", "M-0040", "M-0238"]),
    ("M-0250", ["BK-07-B", "BTC-GATE", "BK-07-B-ETH"], ["M-0196", "M-0213", "M-0218", "M-0244"])]:
    add(_i, folders=[], files=_RC6_F, preregs=list(_RC6_P), scope=list(_RC6_F), wide=False, terms=_t, related=_r)

# ---- Backup BK-WQ-FAMILY-v1 (2026-12-14, Crypto Researcher [backup], Lead Brain 00:50 MST Dec 14 request; job tag bk-wq-v1) ----
_WQ_P = ["raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg.md.sha256", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-amendment-1.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-amendment-1.md.sha256", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note.md.sha256", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-p6.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-p6.md.sha256", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-2.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-2.md.sha256", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-3.md", "raw/research/preregs-draft/2026-12-14-backup-wq-stop-first-family-prereg-prelock-note-3.md.sha256"]
_WQ_F = ["raw/research/2026-12-14-backup-m0203-m0225-disposition.md", "raw/research/2026-12-10-weekly-brief-r1-candidates.md"]
add("M-0209", folders=[], files=list(_WQ_F), preregs=list(_WQ_P), scope=list(_WQ_F), wide=False, terms=["BMSB", "BMSB-BTC", "20W SMA / 21W EMA band", "bk-wq-v1"], related=["M-0231", "M-0139", "M-0174", "M-0191", "M-0241"])
add("M-0214", folders=[], files=list(_WQ_F), preregs=list(_WQ_P), scope=list(_WQ_F), wide=False, terms=["IVOL-30", "IVOL-90", "inverse-vol basket", "bk-wq-v1"], related=["M-0229", "M-0234", "M-0226", "M-0155", "M-0194"])

# ---- Backup three-criteria family BK-3C-FAMILY-v1 (2026-12-14, Crypto Researcher [backup], Lead Brain overnight push 00:50 MST Dec 14; job tag bk-3c-v1) ----
_3C_P = ["raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg.md", "raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg.md.sha256"]
_3C_F = ["raw/research/2026-12-14-backup-three-criteria-batch.md"]
for _i, _t, _r in [
    ("M-0251", ["BK-21", "WS30", "WS30-PF"], ["M-0209", "M-0191", "M-0144", "M-0246"]),
    ("M-0252", ["BK-22", "PSAR-W", "PSARW-PF"], ["M-0231", "M-0195", "M-0228", "M-0245"]),
    ("M-0253", ["BK-23", "COPP-M", "COPP-PF"], ["M-0232", "M-0001", "M-0214"]),
    ("M-0254", ["BK-24", "HA-W", "HAW-BTC"], ["M-0209", "M-0231", "M-0040"]),
    ("M-0255", ["BK-25", "AROON-D", "AROON-BTC"], ["M-0144", "M-0228", "M-0241"])]:
    add(_i, folders=[], files=_3C_F, preregs=list(_3C_P), scope=list(_3C_F), wide=False, terms=_t, related=_r)

# ---- Lead Researcher LR3C-FAMILY-v1 (M-0256, M-0257 new; M-0177, M-0180 refiled), Job C disposition, HF-MULTIHORIZON-AMENDMENT-3, M-0169 drop proposal, MKT-REGIME-AMENDMENT-1 (2026-12-14, Lead Researcher, Lead Brain 00:50 MST Dec 14 relay; job tag lr3c-v1) ----
_LR_P = ["raw/research/preregs-draft/LR3C-FAMILY-v1.md", "raw/research/preregs-draft/LR3C-COMMON-v1.md", "raw/research/preregs-draft/LR3C-SHA256SUMS.txt"]
_LR_F = ["raw/research/2026-12-14-three-criteria-breakout-batch.md"]
_DISP = "raw/research/2026-12-14-M0175-M0202-disposition.md"
for _i, _t, _r in [
    ("M-0256", ["LR-MRB", "LR-MRB-BTC", "LR-MRB-ETH", "lr3c-v1"], ["M-0228", "M-0233", "M-0177"]),
    ("M-0257", ["LR-SQZ", "LR-SQZ-BTC", "LR-SQZ-ETH", "lr3c-v1"], ["M-0180", "M-0179", "M-0177"])]:
    add(_i, folders=[], files=list(_LR_F), preregs=list(_LR_P), scope=list(_LR_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")
for _i in ["M-0177", "M-0180"]:
    S[_i].setdefault("preregs", []).extend(_LR_P)
    S[_i].setdefault("files", []).extend(_LR_F + [_DISP])
S["M-0171"].setdefault("preregs", []).extend(["raw/research/preregs-draft/HF-MULTIHORIZON-AMENDMENT-3-v1.md", "raw/research/preregs-draft/HF-MULTIHORIZON-AMENDMENT-3-SHA256SUMS.txt"])
S["M-0169"].setdefault("files", []).append("raw/research/2026-12-14-M0169-drop-proposal.md")
for _i in ["M-0241", "M-0242", "M-0243", "M-0244"]:
    S[_i].setdefault("preregs", []).extend(["raw/research/preregs-draft/MKT-REGIME-AMENDMENT-1-v1.md", "raw/research/preregs-draft/MKT-REGIME-AMENDMENT-1-SHA256SUMS.txt"])


# ---- BK-3C AMENDMENT 1 (2026-12-14, Crypto Researcher [backup]): add the amendment to the M-0251..M-0255 prereg lists ----
for _i in ["M-0251","M-0252","M-0253","M-0254","M-0255"]:
    S[_i]["preregs"] = list(S[_i]["preregs"]) + ["raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg-amendment-1.md", "raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg-amendment-1.md.sha256"]

# ---- Lead Researcher Jobs 7 to 10 (2026-12-14, Lead Brain 01:25 to 01:27 MST): M-0169 correction addendum, LR3C-AMENDMENT-1, disposition CORRECTION-1, HF-MULTIHORIZON-AMENDMENT-4 ----
S["M-0169"].setdefault("files", []).append("raw/research/2026-12-14-M0169-drop-proposal-CORRECTION-1.md")
for _i in ["M-0256", "M-0257", "M-0177", "M-0180"]:
    S[_i].setdefault("preregs", []).extend(["raw/research/preregs-draft/LR3C-AMENDMENT-1-v1.md", "raw/research/preregs-draft/LR3C-AMENDMENT-1-SHA256SUMS.txt"])
    S[_i].setdefault("files", []).append("raw/research/2026-12-14-three-criteria-breakout-batch-ADDENDUM-1.md")
for _i in [f"M-{n:04d}" for n in range(175, 203)]:
    S[_i].setdefault("files", []).append("raw/research/2026-12-14-M0175-M0202-disposition-CORRECTION-1.md")
S["M-0171"].setdefault("preregs", []).extend(["raw/research/preregs-draft/HF-MULTIHORIZON-AMENDMENT-4-v1.md", "raw/research/preregs-draft/HF-MULTIHORIZON-AMENDMENT-4-SHA256SUMS.txt", "raw/research/preregs-draft/2026-12-08-DRAFT-prereg-HF-MULTIHORIZON.md", "raw/research/preregs-draft/2026-12-08-DRAFT-prereg-HF-family-COMMON.md"])

# ---- M-0171 multi-horizon code-v1 study folder (2026-12-14, Lead Technician, Lead Brain 01:34 MST; CODE ONLY, NOT LOCKED: O1 SHRINK line 787, Amendment 4 line 792 O1 re-review pending) ----
S["M-0171"].setdefault("folders", []).append(B + "2026-12-14-m0171-a3")

# ---- BK-3C code-v1 study folder (2026-12-14, Lead Technician, Lead Brain 01:34 MST; CODE ONLY, NOT LOCKED: O3 ACCEPT row 793 under B1 to B10) ----
for _i in ["M-0251", "M-0252", "M-0253", "M-0254", "M-0255"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-14-bk-3c-v1")

# ---- M-0119 backup pulse scaled code study folder (2026-12-14, Crypto Backtester build; catalog link added by Lead Technician on Lead Brain 01:59 MST) ----
S["M-0119"].setdefault("folders", []).append(B + "2026-12-14-m0119-pulse-v1")
# ---- M-0119 amendment 8, exposure-matched random pauses (2026-12-14, Crypto Researcher [backup], Lead Brain 03:45 MST) ----
S["M-0119"].setdefault("preregs", []).extend(["raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-prereg-amendment-8.md", "raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-prereg-amendment-8.md.sha256"])
S["M-0119"].setdefault("preregs", []).extend(["raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-g10-rp-predeclaration.md", "raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-g10-rp-predeclaration.md.sha256"])
S["M-0119"].setdefault("preregs", []).extend(["raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-g10-rp-predeclaration-note-1.md", "raw/research/preregs-draft/2026-12-14-backup-m0119-pulse-g10-rp-predeclaration-note-1.md.sha256"])  # pre-declaration note 1, 2026-12-14, Crypto Researcher [backup], Lead Brain 04:10 MST  # G10 RP re-run pre-declaration, 2026-12-14, Crypto Researcher [backup], Lead Brain 03:59 MST

# ---- BK-3C AMENDMENT 2 (2026-12-14, Crypto Researcher [backup]): add the amendment to the M-0251..M-0255 prereg lists ----
for _i in ["M-0251","M-0252","M-0253","M-0254","M-0255"]:
    S[_i]["preregs"] = list(S[_i]["preregs"]) + ["raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg-amendment-2.md", "raw/research/preregs-draft/2026-12-14-backup-3c-three-criteria-family-prereg-amendment-2.md.sha256"]

# ---- bk-wq-v1 code-v1 study folder (2026-12-14, Lead Technician, Lead Brain 02:26 MST / O1 PREREG 819; CODE ONLY, NOT LOCKED: BMSB-BTC, BMSB-ETH, IVOL-30, IVOL-90) ----
S["M-0209"].setdefault("folders", []).append(B + "2026-12-14-bk-wq-v1")
S["M-0214"].setdefault("folders", []).append(B + "2026-12-14-bk-wq-v1")

# ---- MKT-REGIME code study folder (2026-12-14, Crypto Backtester; job mreg-acd-v1; CODE ONLY, NOT LOCKED: O1 cleared MR-A, MR-C, MR-D to code at PREREG-LOG line 782; M-0242 MR-B not coded) ----
for _i in ["M-0241", "M-0243", "M-0244"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-14-mreg-acd-v1")

# ---- Lead Researcher LR3T-FAMILY-v1 (M-0258 LR-ICH, M-0259 LR-DMI, M-0260 LR-OBV new; 2026-12-15 2026-12-15 09:37 MST, Lead Researcher, Lead Brain 09:2x MT Dec 15 check-in; job tag lr3t-v1) ----
_LT_P = ["raw/research/preregs-draft/LR3T-FAMILY-v1.md", "raw/research/preregs-draft/LR3T-COMMON-v1.md", "raw/research/preregs-draft/LR3T-SHA256SUMS.txt"]
_LT_F = ["raw/research/2026-12-15-lr3t-trend-confirmation-batch.md"]
for _i, _t, _r in [
    ("M-0258", ["LR-ICH", "ICH-D-BTC", "ICH-D-ETH", "ICH-W-BTC", "ICH-W-ETH", "lr3t-v1"], ["M-0174", "M-0252", "M-0251"]),
    ("M-0259", ["LR-DMI", "DMI-D-BTC", "DMI-D-ETH", "DMI-W-BTC", "DMI-W-ETH", "lr3t-v1"], ["M-0241", "M-0255", "M-0144"]),
    ("M-0260", ["LR-OBV", "OBV-D-BTC", "OBV-D-ETH", "lr3t-v1"], ["M-0045", "M-0246", "M-0174"])]:
    add(_i, folders=[], files=list(_LT_F), preregs=list(_LT_P), scope=list(_LT_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- LR3C code study folder (2026-12-16, Crypto Backtester; job lr3c-v1; CODE ONLY, NOT LOCKED: O1 rows 798, 820, 822 and O3 row 783 cleared LR3C to code; LR-SQZ-SOL out of code scope per O1 L8) ----
for _i in ["M-0256", "M-0257", "M-0177", "M-0180"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-16-lr3c-v1")

# ---- Stop-first variation batch draft-scripts folder (2026-12-16, Lead Researcher; REPORT ONLY research note raw/research/2026-12-16-stop-first-variation-batch.md, PREREG-LOG line 865; no M-number, not a prereg; Lead Brain 14:04 MST Dec 16 coverage request) ----
for _i in ["M-0126", "M-0127", "M-0137", "M-0138", "M-0140"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-16-stop-first-sf-v1")

# ---- LR3T code study folder (2026-12-16, Crypto Backtester; job lr3t-v1; CODE BUILD ON SYNTHETIC DATA ONLY, NOT LOCKED: O2 row 859 and O3 row 861 SHRINK, descriptive screen; Lead Brain catch-up pack item 7) ----
for _i in ["M-0258", "M-0259", "M-0260"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-16-lr3t-v1")

# ---- Secondary Researcher BPR1-FAMILY-v1 (M-0261..M-0264; 2026-12-18, job tag bpr1-v1; CODE BUILD ON SYNTHETIC DATA ONLY, NOT LOCKED: O3 row 906, Lead Brain row 909) ----
_BP_P = ["raw/research/preregs-draft/2026-12-17-backup-proven-r1-be-rotation-sizing-ladder-prereg.md", "raw/research/preregs-draft/2026-12-17-backup-proven-r1-be-rotation-sizing-ladder-prereg.md.sha256", "raw/research/preregs-draft/2026-12-18-backup-btc-eth-sol-drift-caps.md", "raw/research/preregs-draft/2026-12-18-backup-bpr1-erratum-1-caps-and-conditions.md"]
_BP_F = ["raw/research/2026-12-17-backup-proven-strategies-round1.md", "raw/research/2026-12-17-backup-proven-r1-counts.py"]
for _i, _t, _r in [
    ("M-0261", ["BE-R1-SLR", "bpr1-v1"], ["M-0239", "M-0196", "M-0099"]),
    ("M-0262", ["BE-DM-M-SLR", "bpr1-v1"], ["M-0145", "M-0099", "M-0012"]),
    ("M-0263", ["LAD-R1", "LAD-R1-K10", "LAD-R1-K20", "bpr1-v1"], ["M-0239", "M-0226"]),
    ("M-0264", ["LAD-T1", "LAD-T1-BTC-K10", "LAD-T1-ETH-K10", "bpr1-v1"], ["M-0238", "M-0174", "M-0227"])]:
    add(_i, folders=[B + "2026-12-18-bpr1-v1"], files=list(_BP_F), preregs=list(_BP_P), scope=list(_BP_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")
# ---- Secondary Researcher BPR2-FAMILY-v1 (M-0265 W200-SLR, M-0266 W200-ROT-SLR; 2026-12-18, job tag bpr2-v1; CODE BUILD ON SYNTHETIC DATA ONLY, NOT LOCKED: O3 row 907, Lead Brain row 910) ----
_BP2_P = ["raw/research/preregs-draft/2026-12-18-backup-proven-r2-weekly-200d-trend-stop-prereg.md", "raw/research/preregs-draft/2026-12-18-backup-btc-eth-sol-drift-caps.md"]
_BP2_F = ["raw/research/2026-12-18-backup-proven-strategies-round2-gap-d.md", "raw/research/2026-12-18-backup-proven-r2-counts.py"]
for _i, _t, _r in [
    ("M-0265", ["W200-SLR", "W200-SLR-BTC", "W200-SLR-ETH", "W200-SLR-SOL", "bpr2-v1"], ["M-0174", "M-0238", "M-0209", "M-0251"]),
    ("M-0266", ["W200-ROT-SLR", "W200-ROT-SLR-POOL", "bpr2-v1"], ["M-0229", "M-0239", "M-0261", "M-0262"])]:
    add(_i, folders=[B + "2026-12-18-bpr2-v1"], files=list(_BP2_F), preregs=list(_BP2_P), scope=list(_BP2_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- STAGE2-OPTC-7CAND (M-0267..M-0273; 2026-12-19, job tag optc-7cand; CODE BUILD v1 ON SYNTHETIC DATA ONLY, NOT LOCKED: prereg row 923, Erratum 1 row 925, O3 row 926, Lead Brain row 927) ----
_OPTC_P = [
    "raw/research/preregs-draft/2026-12-19-stage2-optc-7cand-prereg.md",
    "raw/research/preregs-draft/2026-12-19-stage2-optc-erratum-1.md",
    "raw/research/preregs-draft/2026-12-18-backup-btc-eth-sol-drift-caps.md",
]
_OPTC_F = [
    "raw/research/2026-12-19-top5-lowfee-100-variations-part1.md",
    "raw/research/2026-12-19-top5-lowfee-100-variations-part2.md",
    "backtests/2026-12-19-100var-stage1-screen/STAGE1-100VAR-CALIBRATION-SUMMARY.md",
]
for _i, _t, _r in [
    ("M-0267", ["ENS-R1-GARCH-FILTER", "V-078", "optc-7cand"], ["M-0239", "M-0217", "M-0226"]),
    ("M-0268", ["SLR-R1-BTC-BREADTH", "V-007", "optc-7cand"], ["M-0239"]),
    ("M-0269", ["SLR-R1-12H-TWAP3", "V-052", "optc-7cand"], ["M-0239"]),
    ("M-0270", ["ENS-CX3-T1-CORE", "V-073", "optc-7cand"], ["M-0228", "M-0238"]),
    ("M-0271", ["CX3-PIT-TOP5-BOOK", "V-064", "optc-7cand"], ["M-0228"]),
    ("M-0272", ["CX3-12H-DC110", "V-055", "optc-7cand"], ["M-0228"]),
    ("M-0273", ["SLR-T1-PYRAMID-1ADD", "V-040", "optc-7cand"], ["M-0238"]),
]:
    add(_i, folders=[B + "2026-12-19-stage2-optc-7cand", B + "2026-12-19-100var-stage1-screen"], files=list(_OPTC_F), preregs=list(_OPTC_P), scope=list(_OPTC_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- STAGE2-100NEW-8CAND (M-0274..M-0281; 2026-12-20, job tag stage2-100new-8cand; pre-lock code build, NOT LOCKED: prereg v1 row 948) ----
# 2026-12-20 (Lead Technician, lead-brain-approved plan ask-3iibuw): register the Stage 2 study folder and its Stage 1 REPORT ONLY screen folder
# (PREREG-LOG rows 946, 954, 955, 959, 960), the same way STAGE2-OPTC-7CAND registers backtests/2026-12-19-100var-stage1-screen.
_S2NEW_P = [
    "raw/research/preregs-draft/2026-12-20-stage2-100new-8cand-prereg-v1.md",
]
_S2NEW_F = [
    "raw/research/2026-12-20-100-new-untested-methods-part2.md",
    "backtests/2026-12-20-stage1-100new-screen/STAGE1-100NEW-CALIBRATION-REPORT.md",
]
for _i, _t, _r in [
    ("M-0274", ["VFLOW-MFI14-R1", "N-063", "stage2-100new-8cand"], ["M-0239"]),
    ("M-0275", ["XSR-MOM-VOLPEN-R1", "N-081", "stage2-100new-8cand"], ["M-0239"]),
    ("M-0276", ["ADAPT-CHAND-ONLY-CX3", "N-077", "stage2-100new-8cand"], ["M-0228"]),
    ("M-0277", ["ADAPT-HMA55-CX3", "N-073", "stage2-100new-8cand"], ["M-0228"]),
    ("M-0278", ["VFLOW-VPT-CX6", "N-068", "stage2-100new-8cand"], ["M-0239"]),
    ("M-0279", ["ADAPT-T3-34-TR28", "N-074", "stage2-100new-8cand"], ["M-0228"]),
    ("M-0280", ["REG-3FACTOR-RORO-COMP", "N-049", "stage2-100new-8cand"], ["M-0239"]),
    ("M-0281", ["DVRP-SEMI-VOL-GARCH", "N-095", "stage2-100new-8cand"], ["M-0217"]),
]:
    add(_i, folders=[B + "2026-12-20-stage2-100new-8cand", B + "2026-12-20-stage1-100new-screen"], files=list(_S2NEW_F), preregs=list(_S2NEW_P), scope=list(_S2NEW_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- Batch 3 Stage 1 portfolio screen folder (2026-12-20, Crypto Backtester; P-001..P-100 REPORT ONLY, PREREG-LOG row 968; no M-number, not a prereg;
# lead-brain-approved plan ask-3iibuw). Covered by linking it to the M-0274..M-0281 standouts it builds on (same pattern as the stop-first draft-scripts folder above).
for _i in ["M-0274", "M-0275", "M-0276", "M-0277", "M-0278", "M-0279", "M-0280", "M-0281"]:
    S[_i].setdefault("folders", []).append(B + "2026-12-20-stage1-batch3-portfolio-screen")

# ---- STAGE2-BATCH3-6CAND (M-0282..M-0287; 2026-12-21, job tag stage2-batch3-6cand; pre-lock harness r3, NOT LOCKED: prereg v1 row 981, O3 prereg review row 984, CFO key row 985, O3 r3 ACCEPT row 993) ----
# 2026-12-21 (Lead Technician, Lead Brain ask-yodlpx): register the Stage 2 study folder backtests/2026-12-20-stage2-batch3-6cand and the
# Stage 1 Batch 3 portfolio screen folder (row 968), the same way STAGE2-100NEW-8CAND registers its Stage 1 screen folder.
_B36_P = [
    "raw/research/preregs-draft/2026-12-20-stage2-batch3-6cand-prereg-v1.md",
]
_B36_F = [
    "raw/research/2026-12-20-batch3-portfolio-100-part1.md",
    "raw/research/2026-12-20-batch3-portfolio-100-part2.md",
    "backtests/2026-12-20-stage1-batch3-portfolio-screen/STAGE1-BATCH3-PORTFOLIO-REPORT.md",
]
for _i, _t, _r in [
    ("M-0282", ["E3-RORO-T3-VS-CHAND", "P-021", "stage2-batch3-6cand"], ["M-0280", "M-0279", "M-0276"]),
    ("M-0283", ["E5-DD6-10-TWAP-BREADTH", "P-049", "stage2-batch3-6cand"], ["M-0269", "M-0268", "M-0275"]),
    ("M-0284", ["DBRB-EDGE-REBAL-4SLV", "P-086", "stage2-batch3-6cand"], ["M-0274", "M-0277", "M-0268", "M-0271"]),
    ("M-0285", ["E2-VOTE3OF5-CROSS-BATCH", "P-015", "stage2-batch3-6cand"], ["M-0274", "M-0276", "M-0275", "M-0268", "M-0270"]),
    ("M-0286", ["E1-EW4-QUAD-ORTHO", "P-007", "stage2-batch3-6cand"], ["M-0274", "M-0276", "M-0275", "M-0267"]),
    ("M-0287", ["E1-EW2-MFI-CHAND", "P-001", "stage2-batch3-6cand"], ["M-0274", "M-0276"]),
]:
    add(_i, folders=[B + "2026-12-20-stage2-batch3-6cand", B + "2026-12-20-stage1-batch3-portfolio-screen"], files=list(_B36_F), preregs=list(_B36_P), scope=list(_B36_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- STAGE2-BATCH4-6CAND (M-0288..M-0293; 2026-12-21, job tag stage2-batch4-6cand; pre-lock harness r1, NOT LOCKED: prereg v1 row 999, O2 prereg key row 1001, CFO key row 1003, outcome-free caps row 1005, draft hashes row 1006) ----
# 2026-12-21 (Lead Technician, Lead Brain ask-dkopca): register M-0288..M-0293 linking backtests/2026-12-21-stage2-batch4-6cand
# and backtests/2026-12-21-stage1-batch4-afterfee-screen (replacing the temporary M-0282..M-0287 placeholder folder link).
_B46_P = [
    "backtests/2026-12-21-stage2-batch4-6cand/PREREG-STAGE2-BATCH4-6CAND-v1.md",
]
_B46_F = [
    "raw/research/2026-12-21-batch4-afterfee-100-part1.md",
    "backtests/2026-12-21-stage1-batch4-afterfee-screen/STAGE1-BATCH4-AFTERFEE-REPORT.md",
]
for _i, _t, _r in [
    ("M-0288", ["X3-AROON25-UP-MFI-R1", "Q-027", "stage2-batch4-6cand"], ["M-0274", "M-0255"]),
    ("M-0289", ["X4-COIN-PEAK-DD-SCALE-R1", "Q-038", "stage2-batch4-6cand"], ["M-0239"]),
    ("M-0290", ["X3-CHOP14-LOW-R1", "Q-028", "stage2-batch4-6cand"], ["M-0239"]),
    ("M-0291", ["X2-ATR-TERCILE-STEP-R1", "Q-018", "stage2-batch4-6cand"], ["M-0239"]),
    ("M-0292", ["X5-PARABOLIC-STEP-TRAIL-R1", "Q-048", "stage2-batch4-6cand"], ["M-0239", "M-0252"]),
    ("M-0293", ["X2-VOLOFVOL-DAMP-MFI-R1", "Q-017", "stage2-batch4-6cand"], ["M-0274"]),
]:
    add(_i, folders=[B + "2026-12-21-stage2-batch4-6cand", B + "2026-12-21-stage1-batch4-afterfee-screen"], files=list(_B46_F), preregs=list(_B46_P), scope=list(_B46_F), wide=False, terms=_t, related=_r)
    S[_i]["scope"].append("references/SOURCES.md")

# ---- STAGE2-BATCH5-RR15-6CAND (M-0294..M-0299; 2026-12-22, job tag stage2-batch5-rr15-6cand; first R:R >= 1.5 paper-eligible Stage 2 prereg v1 row 1013, NOT LOCKED) ----
_B56_P = [
    "backtests/2026-12-22-stage2-batch5-rr15-6cand/PREREG-STAGE2-BATCH5-RR15-6CAND-v1.md",
]
_B56_F = [
    "raw/research/2026-12-22-batch5-rr15-fixedtarget-100-part1.md",
    "raw/research/2026-12-22-batch5-rr15-fixedtarget-100-part2.md",
    "backtests/2026-12-22-stage1-batch5-rr15-screen/STAGE1-BATCH5-RR15-REPORT.md",
    "references/SOURCES.md",
]
for _i, _t, _r in [
    ("M-0294", ["Y3-YZ20-TGT30-VPT-RR25", "R-026", "stage2-batch5-rr15-6cand"], []),
    ("M-0295", ["Y1-VORTEX-CHOP-VPT-RR25", "R-006", "stage2-batch5-rr15-6cand"], []),
    ("M-0296", ["Y8-RS-TOP2-VOLADJ-RR20", "R-071", "stage2-batch5-rr15-6cand"], []),
    ("M-0297", ["Y2-W-SUPERTREND-MFI-RR20", "R-018", "stage2-batch5-rr15-6cand"], []),
    ("M-0298", ["Y10-SLV-MTH-BAND-8C-RR25", "R-098", "stage2-batch5-rr15-6cand"], []),
    ("M-0299", ["Y7-SQZ-STD5-30-VPT-RR20", "R-068", "stage2-batch5-rr15-6cand"], []),
]:
    add(_i, folders=[B + "2026-12-22-stage2-batch5-rr15-6cand", B + "2026-12-22-stage1-batch5-rr15-screen"], files=list(_B56_F), preregs=list(_B56_P), scope=list(_B56_F), wide=False, terms=_t, related=_r)

# ---- Catalog coverage for completed, sealed Stage 1 screens and Dec 27 report-only folders (2026-12-27, Lead Technician, Lead Brain ask-ms3nol) ----
# Folder coverage only, same pattern as the Batch 3 Stage 1 portfolio screen link above: no M-number added, ops/methods_entries.json unchanged.
# Linked to M-0294..M-0299 (STAGE2-BATCH5-RR15-6CAND rows). backtests/tec43-stage2-queue-drafts is NOT linked (Stage 2 draft set, unsealed).
_TEC44_DIRS = [
    B + "2026-12-22-stage1-batch10-untested-screen",
    B + "2026-12-22-stage1-batch11-untested-screen",
    B + "2026-12-22-stage1-batch12-untested-screen",
    B + "2026-12-22-stage1-batch6-untested-screen",
    B + "2026-12-22-stage1-batch7-untested-screen",
    B + "2026-12-22-stage1-batch8-untested-screen",
    B + "2026-12-22-stage1-batch9-untested-screen",
    B + "2026-12-23-700-strategy-campaign-rollup",
    B + "2026-12-23-stage1-batch13-untested-screen",
    B + "2026-12-23-stage1-batch14-untested-screen",
    B + "2026-12-23-stage1-batch15-untested-screen",
    B + "2026-12-23-stage1-batch16-untested-screen",
    B + "2026-12-23-stage1-batch17-untested-screen",
    B + "2026-12-23-stage1-batch18-untested-screen",
    B + "2026-12-23-stage1-batch19-untested-screen",
    B + "2026-12-23-stage1-batch20-untested-screen",
    B + "2026-12-23-stage1-batch21-untested-screen",
    B + "2026-12-23-stage1-batch22-untested-screen",
    B + "2026-12-23-stage1-batch23-untested-screen",
    B + "2026-12-23-stage1-batch24-untested-screen",
    B + "2026-12-23-stage1-batch25-untested-screen",
    B + "2026-12-23-stage1-batch26-untested-screen",
    B + "2026-12-23-stage1-batch27-untested-screen",
    B + "2026-12-23-stage1-batch28-untested-screen",
    B + "2026-12-23-stage1-batch29-untested-screen",
    B + "2026-12-23-stage1-batch30-untested-screen",
    B + "2026-12-23-stage1-batch31-untested-screen",
    B + "2026-12-23-stage1-batch32-untested-screen",
    B + "2026-12-23-stage1-batch33-untested-screen",
    B + "2026-12-23-stage1-batch34-untested-screen",
    B + "2026-12-23-stage1-batch35-untested-screen",
    B + "2026-12-23-stage1-batch36-untested-screen",
    B + "2026-12-23-stage1-batch37-untested-screen",
    B + "2026-12-23-stage1-batch38-untested-screen",
    B + "2026-12-23-stage1-batch39-untested-screen",
    B + "2026-12-23-stage1-batch40-untested-screen",
    B + "2026-12-23-stage1-batch41-untested-screen",
    B + "2026-12-23-stage1-batch42-untested-screen",
    B + "2026-12-23-stage1-batch43-untested-screen",
    B + "2026-12-23-stage1-batch44-untested-screen",
    B + "2026-12-23-stage1-batch45-untested-screen",
    B + "2026-12-23-stage1-batch46-untested-screen",
    B + "2026-12-23-stage1-batch47-untested-screen",
    B + "2026-12-23-stage1-batch48-untested-screen",
    B + "2026-12-23-stage1-batch49-untested-screen",
    B + "2026-12-23-stage1-batch50-untested-screen",
    B + "2026-12-23-stage1-batch51-untested-screen",
    B + "2026-12-23-stage1-batch52-untested-screen",
    B + "2026-12-23-stage1-batch53-untested-screen",
    B + "2026-12-23-stage1-batch54-untested-screen",
    B + "2026-12-23-stage1-batch55-untested-screen",
    B + "2026-12-23-stage1-batch56-untested-screen",
    B + "2026-12-23-stage1-batch57-untested-screen",
    B + "2026-12-23-stage1-batch58-untested-screen",
    B + "2026-12-23-stage1-batch59-untested-screen",
    B + "2026-12-23-stage1-batch60-untested-screen",
    B + "2026-12-23-stage1-batch61-untested-screen",
    B + "2026-12-23-stage1-batch62-untested-screen",
    B + "2026-12-23-stage1-batch63-untested-screen",
    B + "2026-12-23-stage1-batch64-untested-screen",
    B + "2026-12-23-stage1-batch65-untested-screen",
    B + "2026-12-23-stage1-batch66-untested-screen",
    B + "2026-12-23-stage1-batch67-untested-screen",
    B + "2026-12-23-stage1-batch68-untested-screen",
    B + "2026-12-23-stage1-batch69-untested-screen",
    B + "2026-12-23-stage1-batch70-untested-screen",
    B + "2026-12-24-stage1-batch71-untested-screen",
    B + "2026-12-24-stage1-batch72-untested-screen",
    B + "2026-12-24-stage1-batch73-untested-screen",
    B + "2026-12-24-stage1-batch74-untested-screen",
    B + "2026-12-24-stage1-batch75-untested-screen",
    B + "2026-12-24-stage1-batch76-untested-screen",
    B + "2026-12-24-stage1-batch77-untested-screen",
    B + "2026-12-24-stage1-batch78-untested-screen",
    B + "2026-12-24-stage1-batch79-untested-screen",
    B + "2026-12-24-stage1-batch80-untested-screen",
    B + "2026-12-24-stage1-batch81-untested-screen",
    B + "2026-12-24-stage1-batch82-untested-screen",
    B + "2026-12-24-stage1-batch83-untested-screen",
    B + "2026-12-24-stage1-batch84-untested-screen",
    B + "2026-12-24-stage1-batch85-untested-screen",
    B + "2026-12-25-stage1-batch86-untested-screen",
    B + "2026-12-25-stage1-batch87-untested-screen",
    B + "2026-12-25-stage1-batch88-untested-screen",
    B + "2026-12-25-stage1-batch89-untested-screen",
    B + "2026-12-25-stage1-batch90-untested-screen",
    B + "2026-12-25-stage1-batch91-untested-screen",
    B + "2026-12-25-stage1-batch92-untested-screen",
    B + "2026-12-26-stage1-batch100-untested-screen",
    B + "2026-12-26-stage1-batch101-untested-screen",
    B + "2026-12-26-stage1-batch102-untested-screen",
    B + "2026-12-26-stage1-batch103-untested-screen",
    B + "2026-12-26-stage1-batch104-untested-screen",
    B + "2026-12-26-stage1-batch105-untested-screen",
    B + "2026-12-26-stage1-batch106-untested-screen",
    B + "2026-12-26-stage1-batch107-untested-screen",
    B + "2026-12-26-stage1-batch93-untested-screen",
    B + "2026-12-26-stage1-batch94-untested-screen",
    B + "2026-12-26-stage1-batch95-untested-screen",
    B + "2026-12-26-stage1-batch96-untested-screen",
    B + "2026-12-26-stage1-batch97-untested-screen",
    B + "2026-12-26-stage1-batch98-untested-screen",
    B + "2026-12-26-stage1-batch99-untested-screen",
    B + "2026-12-27-batch107-twin-label-erratum",
    B + "2026-12-27-block-a-bad-ticks-audit",
    B + "2026-12-27-consolidated-block-a-ranking",
    B + "2026-12-27-corrected-prices-retest",
    B + "2026-12-27-corrected-prices-retest-remaining",
    B + "2026-12-27-stage1-batch108-log-erratum",
    B + "2026-12-27-stage1-batch108-untested-screen",
    B + "2026-12-27-stage1-batch109-untested-screen",
    B + "2026-12-27-stage1-batch110-untested-screen",
    B + "2026-12-27-stage1-batch111-untested-screen",
    B + "2026-12-27-stage1-batch112-untested-screen",
]
for _i in ["M-0294", "M-0295", "M-0296", "M-0297", "M-0298", "M-0299"]:
    S[_i].setdefault("folders", []).extend(_TEC44_DIRS)

# ---- Catalog coverage for sealed folders completed after the first 2026-12-27 registration pass (Lead Technician, Lead Brain ask-w5rg4r) ----
# Folder coverage only, linked to M-0294..M-0299 like the block above. Sealed study files are not edited; their Block B exposure labels stay as written.
# NOT linked: backtests/2026-12-27-placeholder-trade-audit (no manifest, files writable) and backtests/tec43-stage2-queue-drafts (Stage 2 draft set, unsealed).
_TEC44C_DIRS = [
    B + "2026-12-27-batch113-batch114-review",
    B + "2026-12-27-corrected-prices-change-flags",
    B + "2026-12-27-corrected-prices-earlier-review",
    B + "2026-12-27-corrected-prices-retest-earlier-block-a",
    B + "2026-12-27-result-discrepancy-audit",
    B + "2026-12-27-stage1-batch113-untested-screen",
    B + "2026-12-27-stage1-batch114-untested-screen",
]
for _i in ["M-0294", "M-0295", "M-0296", "M-0297", "M-0298", "M-0299"]:
    S[_i].setdefault("folders", []).extend(_TEC44C_DIRS)

# ---- Catalog coverage for Batches 118-124 (Lead Technician, TEC-49, requested by Lead Brain) ----
# Folder coverage only, linked to M-0294..M-0299 like the block above. Study files and their labels are unchanged.
_TEC49_DIRS = [
    B + "2026-12-27-stage1-batch118-untested-screen",
    B + "2026-12-28-batch119-results-message",
    B + "2026-12-28-stage1-batch119-harness",
    B + "2026-12-28-stage1-batch119-harness-gate-fix",
    B + "2026-12-28-stage1-batch119-untested-screen",
    B + "2026-12-29-batch120-results-message",
    B + "2026-12-29-batch121-results-message",
    B + "2026-12-29-batch122-results-message",
    B + "2026-12-29-batch123-results-message",
    B + "2026-12-29-stage1-batch120-harness",
    B + "2026-12-29-stage1-batch120-untested-screen",
    B + "2026-12-29-stage1-batch121-harness",
    B + "2026-12-29-stage1-batch121-untested-screen",
    B + "2026-12-29-stage1-batch122-harness",
    B + "2026-12-29-stage1-batch122-untested-screen",
    B + "2026-12-29-stage1-batch123-harness",
    B + "2026-12-29-stage1-batch123-untested-screen",
    B + "2026-12-30-batch124-results-message",
    B + "2026-12-30-stage1-batch124-harness",
    B + "2026-12-30-stage1-batch124-untested-screen",
]
for _i in ["M-0294", "M-0295", "M-0296", "M-0297", "M-0298", "M-0299"]:
    S[_i].setdefault("folders", []).extend(_TEC49_DIRS)

# ---- Catalog coverage for Batches 115-117 (Lead Technician, TEC-50, requested by Lead Brain) ----
# Folder coverage only, linked to M-0294..M-0299 like the block above. Study files and their labels are unchanged.
_TEC50_DIRS = [
    B + "2026-12-27-batch115-results-review",
    B + "2026-12-27-batch115-review",
    B + "2026-12-27-batch116-results-review",
    B + "2026-12-27-batch116-review",
    B + "2026-12-27-batch117-results-message-final",
    B + "2026-12-27-batch117-results-review",
    B + "2026-12-27-batch117-review",
    B + "2026-12-27-stage1-batch115-report-supplement",
    B + "2026-12-27-stage1-batch115-untested-screen",
    B + "2026-12-27-stage1-batch116-untested-screen",
    B + "2026-12-27-stage1-batch117-untested-screen",
]
for _i in ["M-0294", "M-0295", "M-0296", "M-0297", "M-0298", "M-0299"]:
    S[_i].setdefault("folders", []).extend(_TEC50_DIRS)

# ---- Secondary Researcher weekly proven research 2026-12-31 (M-0300..M-0314; Round 1 BPR3-FAMILY-v1 and Round 2 BPR4-FAMILY-v1 drafts; NOT appended to PREREG-LOG, NOT LOCKED) ----
add('M-0300', folders=[], files=['research/2026-12-27-batch109-part2-pv051-pv100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md'], preregs=[], scope=['research/2026-12-27-batch109-part2-pv051-pv100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bPV-070\\b'], related=['M-0196', 'M-0229'])
add('M-0301', folders=[], files=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI-079\\b'], related=['M-0300', 'M-0302', 'M-0303'])
add('M-0302', folders=[], files=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI-050\\b'], related=['M-0300', 'M-0301', 'M-0303'])
add('M-0303', folders=[], files=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch122-qi001-qi100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch122-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI-015\\b'], related=['M-0300', 'M-0301'])
add('M-0304', folders=[], files=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQJ-477\\b'], related=['M-0308'])
add('M-0305', folders=[], files=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQJ-480\\b'], related=['M-0304'])
add('M-0306', folders=[], files=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md'], preregs=[], scope=['research/2026-12-29-batch123-part2-qj251-qj500.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-29-stage1-batch123-untested-screen/trade-count-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQJ-353\\b'], related=['M-0304'])
add('M-0307', folders=[], files=['research/2026-12-30-batch124-qk001-qk100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-30-stage1-batch124-untested-screen/five-venue-table.md'], preregs=[], scope=['research/2026-12-30-batch124-qk001-qk100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-30-stage1-batch124-untested-screen/five-venue-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQK-008\\b'], related=['M-0304', 'M-0302'])
add('M-0308', folders=[], files=['research/2026-12-30-batch124-qk001-qk100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-30-stage1-batch124-untested-screen/five-venue-table.md'], preregs=[], scope=['research/2026-12-30-batch124-qk001-qk100.md', 'raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'backtests/2026-12-30-stage1-batch124-untested-screen/five-venue-table.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQK-090\\b'], related=['M-0307', 'M-0304'])
add('M-0309', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r1-bpr3-weekly-top2-ribbon-multilookback-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r1-bpr3-weekly-top2-ribbon-multilookback-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bMLB-TOP2\\b', 'BPR3-FAMILY-v1'], related=['M-0301', 'M-0229', 'M-0296', 'M-0266'])
add('M-0310', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r1-bpr3-weekly-top2-ribbon-multilookback-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round1-gaps-a-b.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r1-bpr3-weekly-top2-ribbon-multilookback-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bMLT-RIB\\b', 'BPR3-FAMILY-v1'], related=['M-0308', 'M-0304'])
add('M-0311', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bCORE50-QI015\\b', 'BPR4-FAMILY-v1'], related=['M-0303', 'M-0160', 'M-0161', 'M-0270'])
add('M-0312', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI015-FF10\\b', 'BPR4-FAMILY-v1'], related=['M-0303', 'M-0263', 'M-0264'])
add('M-0313', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI079-FF05\\b', 'BPR4-FAMILY-v1'], related=['M-0301', 'M-0263'])
add('M-0314', folders=[], files=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md'], preregs=['raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md'], scope=['raw/research/2026-12-31-backup-proven-strategies-round2-gaps-c-d.md', 'raw/research/preregs-draft/2026-12-31-backup-proven-r2-bpr4-core-trend-moderate-sizing-prereg.md', 'references/SOURCES.md', 'decisions.md'], wide=False, terms=['CS:\\bQI015-VT40\\b', 'BPR4-FAMILY-v1'], related=['M-0303', 'M-0226', 'M-0294'])
