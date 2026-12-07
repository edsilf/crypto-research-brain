#!/usr/bin/env python3
"""Compile crypto-brain research, overseer verdicts, backtests and paper-fleet
results into data.json and a plain-text ledger (what-works.md).

Re-run from anywhere:

    python3 <brain-root>/dashboard/build_data.py

The script never invents numbers: table 'measured' strings are quoted from
research/review files, and any later backtest or paper-fleet figures are read
from results.json on disk.
"""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path("<brain-root>")
RESEARCH = ROOT / "raw" / "research"
REVIEWS = ROOT / "raw" / "reviews"
BACKTESTS = ROOT / "backtests"
PAPER_FLEET = BACKTESTS / "paper-fleet"
from money_data import build_money_board, write_all_trades, write_data_index

OUT_DIR = Path(__file__).resolve().parent
DATA_JSON = OUT_DIR / "data.json"
LEDGER_MD = OUT_DIR / "what-works.md"

TZ = ZoneInfo("America/Denver")
ZONE_LABEL = "Mountain Time"

FAMILY_ORDER = ["timing", "pulse", "lineage", "phi", "shorts", "other"]
FAMILY_LABEL = {
    "timing": "Timing",
    "pulse": "Pulse",
    "lineage": "Lineage / whale",
    "phi": "Phi",
    "shorts": "Shorts",
    "other": "Other",
}
VERDICT_ORDER = ["ACCEPT", "SHRINK", "REJECT"]
MAX_LINES_PER_CHART = 7  # plus one buy-and-hold baseline

# ---------------------------------------------------------------------------
# Method catalog. Verdicts are filled from overseer files; measured strings
# are taken from the research/review files named in `source`.
# ---------------------------------------------------------------------------

METHODS: list[dict] = [
    # --- timing (standard) ---
    {
        "id": "hour-of-day",
        "name": "Hour-of-day / sessions",
        "family": "timing",
        "category": "standard",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-time-of-day-sessions.md",
        "date": "2026-12-03",
        "measured": "Volume and volatility peak at 10:00 and 15:00–16:00 ET (Schmidt & Kraft, FRL, 2026). No confirmed hourly direction edge.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"time-of-day / sessions"],
            "overseer-2": [r"hour-of-day and fixing-window|activity profile"],
            "overseer-3": [r"time-of-day, sessions"],
        },
        # O2 split this idea; the activity-calendar claim is ACCEPT.
        "verdict_override": {"overseer-2": "ACCEPT"},
    },
    {
        "id": "hour-of-day-directional",
        "name": "Hour-of-day directional entry",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "researched",
        "source": "backtests/2026-12-03-time-of-day/results.json",
        "date": "2026-12-03",
        "measured": "not measured",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"time-of-day / sessions"],
            "overseer-2": [r"hourly/weekday return edge"],
            "overseer-3": [r"time-of-day, sessions"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
        "ledger_default": "doesn't",
        "ledger_why": "All three overseers rejected the directional timing rules on the Dec 3 backtest batch. The BTC A_utc21 holdout missed even on the legacy Binance.US 0.14% RT sensitivity row (not pass/fail).",
    },
    {
        "id": "cme-gap",
        "name": "CME weekend gap",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-time-of-day-sessions.md",
        "date": "2026-12-03",
        "measured": "Gap level was first in 161 of 392 decided races vs 231 for the mirror level (41%). CME has traded 24/7 since May 29, 2026.",
        "ledger_default": "doesn't",
        "ledger_why": "The gap-fill rule lost to a mirror-level placebo, and the weekend gap itself ended when CME went 24/7 on May 29, 2026.",
        "match": {
            "overseer-1": [r"cme gap"],
            "overseer-2": [r"cme gap fill"],
            "overseer-3": [r"time-of-day, sessions"],  # bundled; will override
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT"},
        # O3 bundled CME with time-of-day as SHRINK; leave parsed unless override.
    },
    {
        "id": "funding-windows",
        "name": "Funding-rate windows",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-funding-rate-windows.md",
        "date": "2026-12-03",
        "measured": "Settlement is at 00/08/16 UTC (faster 1–4h at caps since May 2, 2025). Pre-funding price drift was not measured. One low-vetting paper reported +0.506% over the next 24h after extreme negative funding.",
        "ledger_default": "doesn't",
        "ledger_why": "The locked 24h spot-long after bottom-decile funding failed the pre-registered holdout under the binding 70 bps cost and still missed on the legacy Binance.US 0.14% RT sensitivity row (BTC net -11.12 bps, t=-0.51, n=119; not pass/fail).",
        "match": {
            "overseer-1": [r"funding-rate windows|funding extreme|funding-extreme"],
            "overseer-2": [r"funding-extreme|funding bottom-decile|funding extreme 24h"],
            "overseer-3": [r"funding bottom-decile|funding-rate windows"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "etf-flows",
        "name": "ETF flow timing",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-etf-flow-timing.md",
        "date": "2026-12-03",
        "measured": "BTC activity concentrates around the 16:00 ET ETF valuation window. DWF Labs: flows correlate 0.54 with BTC's prior five days and 0.03 with the next five (price usually moves first).",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"etf flow"],
            "overseer-2": [r"etf flows as a leading signal"],
            "overseer-3": [r"etf flow"],
        },
        "verdict_override": {"overseer-2": "REJECT"},
    },
    {
        "id": "fomc",
        "name": "FOMC / CPI / NFP",
        "family": "timing",
        "category": "standard",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md",
        "date": "2026-12-03",
        "measured": "Short-term volatility roughly doubles around FOMC, CPI and NFP in several samples; direction is mixed. Next scheduled events: jobs report Dec 4, FOMC Dec 8–9, CPI Dec 10, 2026.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"fomc / cpi / nfp"],
            "overseer-2": [r"macro event calendar \(fomc"],
            "overseer-3": [r"fomc / cpi / nfp"],
        },
        "verdict_override": {"overseer-2": "ACCEPT"},
        "ledger_why": "Overseers kept a no-entry window around NFP, FOMC and CPI as a risk veto only. It is not an entry rule.",
    },
    {
        "id": "upbit-listings",
        "name": "Upbit / Bithumb listings",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-korean-listings.md",
        "date": "2026-12-03",
        "measured": "Median first-day gain for fresh Upbit KRW listings was +42% through June 14, 2026 and +10% on the 14 listings after June 15 (Four Pillars, Aug 2026). Gains were typically given back within days.",
        "ledger_default": "doesn't",
        "ledger_why": "The first-day pop decayed after mid-June 2026, and the overseers rejected it as not executable by hand (KRW rails, minute-level latency).",
        "match": {
            "overseer-1": [r"korean exchange listings"],
            "overseer-2": [r"korean listing"],
            "overseer-3": [r"korean exchange listings"],
        },
    },
    {
        "id": "unlocks",
        "name": "Token unlocks",
        "family": "timing",
        "category": "standard",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-timing-token-unlocks.md",
        "date": "2026-12-03",
        "measured": "Matched-peer tests: −16.02% in the 30 days before large unlocks for new tokens, −2.57% (p=0.42) for established ones. Uncontrolled one-month median was −14.7% (Tokenomist, n=164).",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"token unlocks"],
            "overseer-2": [r"unlock as a buy veto|unlock pre-drift"],
            "overseer-3": [r"token unlocks"],
        },
        "verdict_override": {"overseer-2": "SHRINK"},
    },
    # --- lineage / whale (experimental) ---
    {
        "id": "funding-source-tracing",
        "name": "Funding-source tracing",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-funding-source-tracing.md",
        "date": "2026-12-03",
        "measured": "First-funder chains (≤3 hops) cluster scam operators in measured datasets. A Bitcoin multi-input-heuristic test reported cluster precision/recall of 0.36/0.44 (Müller). Trading-edge lift is not measured.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"funding-source tracing"],
            "overseer-2": [r"funding-source tracing"],
            "overseer-3": [r"funding-source tracing"],
        },
    },
    {
        "id": "mixer-hops",
        "name": "Mixer / bridge hops",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-mixer-bridge-hops.md",
        "date": "2026-12-03",
        "measured": "Tornado Cash basic linkage 5.1–12.6%; a statistical FIFO rule added 15–22 percentage points. Bridge tools reported 92.5% coverage on 7 protocols.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"mixer and bridge hops"],
            "overseer-2": [r"mixer and bridge hops"],
            "overseer-3": [r"mixer / bridge hops"],
        },
    },
    {
        "id": "rug-dev-graveyard",
        "name": "Rug-dev graveyard",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "backtesting",
        "source": "raw/research/2026-12-03-whale-rug-deployer-graveyard.md",
        "date": "2026-12-03",
        "measured": "Serial rug operators are documented on Uniswap, PancakeSwap, Solana and pump.fun. Predictive lift of a graveyard list as a pre-trade filter is not measured.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"rug-deployer graveyard"],
            "overseer-2": [r"rug-dev graveyard"],
            "overseer-3": [r"rug-deployer graveyard"],
        },
    },
    {
        "id": "launch-bundle",
        "name": "Launch-bundle screen",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "backtesting",
        "source": "raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md",
        "date": "2026-12-03",
        "measured": "MELT: 36.5% of supply is held by coordinated accounts on average. The best model-ranked top-100 basket still lost 26.64% per unit vs 60.71% unfiltered (migration price, random one-hour exit, no fees).",
        "measured_note": "Those figures are from the MELT bundled_all run, a different object from the live bundled_nojito screen; the 0.40 threshold may not transfer, and the DEX money verdict is blocked. All three overseers shrunk it. Forward test pending; courtesy veto only.",
        "ledger_default": "not enough data",
        "ledger_why": "Not enough data (forward test pending; courtesy veto only). The MELT bundled_all holdout is a different object from the live bundled_nojito screen, the 0.40 threshold may not transfer, and the DEX money verdict is blocked. All three overseers shrunk it. It has not cleared the full team bar (70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, and 30 days of paper) at the Kraken-primary cost.",
        "match": {
            "overseer-1": [r"launch bundle / insider-cluster"],
            "overseer-2": [r"launch bundle / insider-cluster"],
            "overseer-3": [r"launch bundle / insider-cluster"],
        },
    },
    {
        "id": "smart-money-copy",
        "name": "Smart-money copying",
        "family": "lineage",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-smart-money-copy-following.md",
        "date": "2026-12-03",
        "measured": "A pump.fun follower was negative in all 32 out-of-sample configs (Gafarov). Jia & Sun's Polymarket live test: 20 buys, −3.04 USDC.",
        "ledger_default": "doesn't",
        "ledger_why": "Every measured follow-the-wallet test in the research lost money out of sample.",
        "match": {
            "overseer-1": [r"smart-money copy following"],
            "overseer-2": [r"smart-money copy-following"],
            "overseer-3": [r"smart-money copy following"],
        },
    },
    {
        "id": "labeled-wallet-bait",
        "name": "Labeled-wallet bait",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md",
        "date": "2026-12-03",
        "measured": "Simulation work shows copy and front-run of labeled wallets is feasible. How often this happens in the wild is not measured.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"labeled-wallet bait"],
            "overseer-2": [r"labeled-wallet bait"],
            "overseer-3": [r"labeled-wallet bait"],
        },
    },
    {
        "id": "tools-comparison",
        "name": "Wallet tools comparison",
        "family": "lineage",
        "category": "experimental",
        "use": "Reference",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-tools-comparison.md",
        "date": "2026-12-03",
        "measured": "Pricing and free-tier limits were checked against vendor pages. No vendor's label accuracy has an independent benchmark.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"tools comparison"],
            "overseer-2": [r"tools comparison"],
            "overseer-3": [r"tools comparison"],
        },
    },
    {
        "id": "x-smart-wallet-posts",
        "name": "X 'Grok + smart wallets' posts",
        "family": "lineage",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-whale-x-grok-smart-wallet-hype-posts.md",
        "date": "2026-12-03",
        "measured": "The '$150 → $8,640' posts label themselves as a SIMULATED SESSION and carry referral links. No trade logs.",
        "ledger_default": "doesn't",
        "ledger_why": "The posts describe a simulated session and do not include trade logs. Measured copy-follow tests went the other way.",
        "match": {
            "overseer-1": [r"grok \+ smart wallets|x \"grok"],
            "overseer-2": [r"grok \+ smart wallets"],
            "overseer-3": [r"grok \+ smart wallets"],
        },
    },
    # --- pulse (experimental) ---
    {
        "id": "gap-regularity",
        "name": "Gap regularity (clockwork flag)",
        "family": "pulse",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "backtesting",
        "source": "raw/research/2026-12-03-pulse-inter-trade-gaps.md",
        "date": "2026-12-03",
        "measured": "Timing entropy was 3.33 for organic wallets vs 3.17 for MEV and Sybil wallets (15,813 actors, arXiv 2607.27350). Clock-aligned bursts also occur in ordinary perp flow.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"gap regularity as wash"],
            "overseer-2": [r"clockwork gaps = wash"],
            "overseer-3": [r"clockwork gaps = wash"],
        },
    },
    {
        "id": "ragged-gaps",
        "name": "Ragged gaps as 'human'",
        "family": "pulse",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-pulse-inter-trade-gaps.md",
        "date": "2026-12-03",
        "measured": "Timing entropy barely separated organic wallets (3.33) from MEV/Sybil (3.17). A 2026 exchange-anomaly study found the suspect regime more irregular, not less (arXiv 2607.13916).",
        "ledger_default": "doesn't",
        "ledger_why": "Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork.",
        "match": {
            "overseer-1": [r"gap regularity as wash|ragged = human"],
            "overseer-2": [r"ragged gaps = human"],
            "overseer-3": [r"ragged gaps = human"],
        },
        "verdict_override": {"overseer-1": "REJECT"},
    },
    {
        "id": "lengthening-gaps",
        "name": "Lengthening gaps = fading",
        "family": "pulse",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-pulse-inter-trade-gaps.md",
        "date": "2026-12-03",
        "measured": "not measured",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"lengthening gaps = fading"],
            "overseer-2": [r"gaps lengthening = fading"],
            "overseer-3": [r"lengthening gaps = fading"],
        },
    },
    {
        "id": "hawkes-bursts",
        "name": "Hawkes intensity / bursts",
        "family": "pulse",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "backtesting",
        "source": "raw/research/2026-12-03-pulse-hawkes-intensity.md",
        "date": "2026-12-03",
        "measured": "Self-excitation in trade arrivals is documented (mostly equities, FX, futures, some BTC). Branching-ratio estimates are sensitive to regime shifts and timestamp batching. The only crypto profit claim found is an abstract-level backtest on a USDT/USD book.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"hawkes intensity"],
            "overseer-2": [r"hawkes/markov-modulated burst|branching ratio / intensity as a \*predictor"],
            "overseer-3": [r"hawkes intensity"],
        },
        # O1 rejected trading use; O2 rejected the predictor and shrunk the burst flag; O3 shrunk.
        # Row use is Filter (burst-skip flag). O2 flag verdict is SHRINK.
        "verdict_override": {"overseer-2": "SHRINK"},
    },
    {
        "id": "unique-wallet-growth",
        "name": "Unique-wallet growth",
        "family": "pulse",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-pulse-unique-wallets.md",
        "date": "2026-12-03",
        "measured": "Early-signal followers lost money in all 32 configurations in Gafarov 2610.39458 (single 88.3-hour window; 154,045 of 200,443 launches had a complete creation record).",
        "ledger_default": "doesn't",
        "ledger_why": "The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations.",
        "match": {
            "overseer-1": [r"unique-wallet / unique-buyer growth as buy"],
            "overseer-2": [r"rising unique wallets/buyers"],
            "overseer-3": [r"unique-wallet / unique-buyer counts"],
        },
        # O3 bundled signal + filter as SHRINK; the growth-as-signal claim was not accepted.
        "verdict_override": {"overseer-3": "REJECT"},
    },
    {
        "id": "wallet-concentration",
        "name": "Wallet concentration",
        "family": "pulse",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "backtesting",
        "source": "raw/research/2026-12-03-pulse-unique-wallets.md",
        "date": "2026-12-03",
        "measured": "MELT: 36.5% of supply held by coordinated accounts on average. Manipulators in the literature favor transaction count over volume.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"wallet counts / concentration|count-without-volume"],
            "overseer-2": [r"wallet/funder-cluster concentration"],
            "overseer-3": [r"unique-wallet / unique-buyer counts"],
        },
    },
    {
        "id": "pulse-desk-demo",
        "name": "8no0x8 Pulse Desk demo",
        "family": "pulse",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-pulse-8no0x8-demo-review.md",
        "date": "2026-12-03",
        "measured": "Screen recording only: no hashes, wallets or code. Dashboard clock reads Nov 30 on a Dec 3 post. Overseer 3's arithmetic: a $24,860 WIF win came from a ~$92K position, about 16% of the $562,319.28 shown balance.",
        "ledger_default": "doesn't",
        "ledger_why": "The demo has no trade hashes, wallets or code, the dashboard date does not match the post, and the headline compares mid-day P&L to the day total.",
        "match": {
            "overseer-1": [r"8no0x8"],
            "overseer-2": [r"8no0x8"],
            "overseer-3": [r"8no0x8"],
        },
    },
    # --- phi (experimental) ---
    {
        "id": "phi-levels",
        "name": "Phi / Fibonacci levels",
        "family": "phi",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "raw/research/2026-12-03-phi-crypto-test.md",
        "date": "2026-12-03",
        "measured": "Pre-registered Coinbase BTC/ETH/SOL test: all Holm-adjusted holdout p-values = 1.00. Hourly 0.618 rule lost 0.71% per trade after 0.70% costs over 628 holdout trades (win rate 26.8%).",
        "ledger_default": "doesn't",
        "ledger_why": "The team's pre-registered BTC/ETH/SOL test found no Fibonacci edge versus random placebos in the holdout. The 0.618 hourly rule lost 0.71% per trade after costs (628 trades).",
        "match": {
            "overseer-1": [r"fibonacci levels|phi levels|0\.618"],
            "overseer-2": [r"fibonacci levels|phi levels|0\.618"],
            "overseer-3": [r"fibonacci levels|phi levels|0\.618"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "d-winter-phi",
        "name": "D. Winter phi-market claims",
        "family": "phi",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "raw/research/2026-12-03-phi-d-winter-golden-ratio-markets.md",
        "date": "2026-12-03",
        "measured": "v3 pre-registered test (long-only, 4h): no cell passes. Holdout excess vs always-long ranged from -0.39% to +0.33% per trade; all Holm p = 1.0. Sample n = 15–75 (under 100), so the result is 'no evidence of an edge; underpowered'. The v1 daily pilot had 17 holdout trades; always-long beat it (+5.97% vs +3.15% gross).",
        "ledger_default": "not enough data",
        "ledger_why": "Overseers rejected Winter/phi v3 for trading. The pre-registered test found no passing cell and was underpowered (n=15–75).",
        "match": {
            "overseer-1": [r"D. Winter|fractalwave"],
            "overseer-2": [r"D. Winter|fractalwave"],
            "overseer-3": [r"D. Winter|fractalwave"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "fib-time-cycles",
        "name": "Fibonacci time cycles",
        "family": "phi",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-phi-fibonacci-time-cycles.md",
        "date": "2026-12-03",
        "measured": "The one rigorous test found (Dow, 1915–2003) reported no Fibonacci time-ratio clustering beyond chance. No crypto test has been run.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"fibonacci time"],
            "overseer-2": [r"fibonacci time"],
            "overseer-3": [r"fibonacci time"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "elliott-wave",
        "name": "Elliott Wave",
        "family": "phi",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-phi-elliott-wave.md",
        "date": "2026-12-03",
        "measured": "Fibonacci wave ratios failed a bootstrap test in the literature. Prechter's audited Hulbert timing record: −5.40%/year for short-on-sell, 2000–2016. No crypto test has been run.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"elliott wave"],
            "overseer-2": [r"elliott wave"],
            "overseer-3": [r"elliott wave"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "round-numbers",
        "name": "Round-number levels",
        "family": "phi",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md",
        "date": "2026-12-03",
        "measured": "Orders cluster at round numbers and published levels (Osler 2000/2003). The effect is small and is not a phi-ratio effect. No crypto test has been run yet.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"round-number|round number"],
            "overseer-2": [r"round-number|round number"],
            "overseer-3": [r"round-number|round number"],
        },
        "verdict_override": {"overseer-1": "SHRINK", "overseer-2": "SHRINK", "overseer-3": "SHRINK"},
    },
    {
        "id": "fomc-fade",
        "name": "FOMC / CPI / NFP fade",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-macro-fomc-cpi-nfp/results.json",
        "date": "2026-12-03",
        "measured": "Holdout of the fixed 5-minute-reaction fade (enter t+6m, exit t+246m): 7 FOMC trades (the bar is n>=100), win rate 14.3%, return -4.38%, t=-2.21. Binding 70 bps cost: net -63.6 bps/trade. Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail): net -7.57 bps, t=-0.26. Holdout miss.",
        "ledger_default": "doesn't",
        "ledger_why": "All three overseers rejected the directional macro fade. The holdout had only 7 trades and was still negative on the legacy Binance.US 0.14% RT sensitivity row (not pass/fail).",
        "match": {
            "overseer-1": [r"macro fomc / cpi / nfp"],
            "overseer-2": [r"macro: 2c fomc fade|fomc fade"],
            "overseer-3": [r"macro fomc/cpi/nfp, directional fade"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "quiet-vol-breakout",
        "name": "Quiet-vol 4h breakout",
        "family": "timing",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-quiet-vol-breakout/results.json",
        "date": "2026-12-03",
        "measured": "BTC holdout: 18 trades, win rate 27.8%, return -21.16% vs buy-and-hold -17.57%, gross -58.0 bps, binding 70 bps net -128.0 bps, t=-2.09. Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail): BTC net -72.0 bps, t=-1.17; ETH n=22, net +39.6 bps, t=0.60, both below the 100-trade bar. Holdout miss.",
        "ledger_default": "doesn't",
        "ledger_why": "All three overseers rejected the quiet-vol breakout. The BTC holdout was already negative on a gross basis, and both assets had fewer than 100 trades.",
        "match": {
            "overseer-1": [r"quiet-vol 4h breakout"],
            "overseer-2": [r"quiet-vol 4h breakout"],
            "overseer-3": [r"quiet-vol 4h breakout"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "rush-order-veto",
        "name": "Rush-order burst veto",
        "family": "pulse",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md",
        "date": "2026-12-03",
        "measured": "La Morgia et al. reported F1 91.8% (2020, 104 Binance events) and 94.5% (2023, 317 events) at 25-second chunks for detecting coordinated pumps. Not tested live on Binance.US. A scaled 22-pair public quote logger for the team's test has been running since 22:44 MST on Dec 3, 2026.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"rush-order burst detector"],
            "overseer-2": [r"rush-order burst as a detector"],
            "overseer-3": [r"rush-order"],
        },
        "verdict_override": {"overseer-1": "SHRINK", "overseer-2": "SHRINK", "overseer-3": "SHRINK"},
    },
    {
        "id": "three-wallet-rule",
        "name": "3-wallet rule",
        "family": "lineage",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md",
        "date": "2026-12-03",
        "measured": "The 'UNKNOWN + 3 smart wallets in 10 min' leg of the bloodline sort has no measured holdout as a buy rule.",
        "ledger_default": "not enough data",
        "ledger_why": "All three overseers who split this leg rejected it as an entry rule.",
        "match": {
            "overseer-1": [r"3 smart wallets in 10 min"],
            "overseer-2": [r"3 smart wallets in 10 min"],
            "overseer-3": [r"bloodline sort"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "fresh-wallet-alerts",
        "name": "Fresh-wallet alerts",
        "family": "lineage",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md",
        "date": "2026-12-03",
        "measured": "Fresh-wallet pre-event funding is described on Hyperliquid and Polymarket. No team holdout measures it as a profitable alert.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"fresh-wallet pre-event funding"],
            "overseer-2": [r"fresh-wallet pre-event funding"],
            "overseer-3": [r"fresh-wallet pre-event funding"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "pump-group-copying",
        "name": "Pump-group copying",
        "family": "lineage",
        "category": "experimental",
        "use": "Signal",
        "stage_default": "researched",
        "source": "raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md",
        "date": "2026-12-03",
        "measured": "Coordinated pump groups are a documented phenomenon. Joining, copying or front-running those groups was rejected as an entry rule. A list of documented pump groups, which hasn't held up so far as a filter, was kept as a shrink/veto by some overseers.",
        "ledger_default": "not enough data",
        "ledger_why": "Copying or front-running pump groups and VIP calls was rejected by the overseers.",
        "match": {
            "overseer-1": [r"joining, copying or front-running pump"],
            "overseer-2": [r"coordinated pump groups"],
            "overseer-3": [r"coordinated pump groups"],
        },
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "eth-netflow",
        "name": "ETH exchange netflow",
        "family": "lineage",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "researched",
        "source": "raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md",
        "date": "2026-12-03",
        "measured": "Chi, Chu & Hao report that ETH exchange net-inflow predicts lower ETH returns. Overseers kept this as context only, not as an entry rule.",
        "ledger_default": "not enough data",
        "match": {
            "overseer-1": [r"eth exchange net-inflow"],
            "overseer-2": [r"eth exchange net-inflow"],
            "overseer-3": [r"eth exchange netflow"],
        },
        "verdict_override": {"overseer-1": "SHRINK", "overseer-2": "SHRINK", "overseer-3": "SHRINK"},
    },
    {
        "id": "trend-momentum",
        "name": "Trend momentum",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "paper",
        "source": "backtests/paper-fleet/results/trend_momentum.json",
        "date": "2026-12-03",
        "measured": "Paper-fleet Donchian breakout with an EMA trend filter, long and paper-short. Live paper run started; no closed trades yet as of the 10:27 PM Mountain Time snapshot on Dec 3, 2026.",
        "ledger_default": "not enough data",
        "match": {},
    },
    {
        "id": "stablecoin-supply",
        "name": "Stablecoin supply growth",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "stablecoin-supply",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "coinbase-premium",
        "name": "Coinbase premium",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "coinbase-premium",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "xs-momentum",
        "name": "Cross-sectional momentum (long only)",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "xs-momentum",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "fear-greed",
        "name": "Fear & Greed extreme fear",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "fear-greed",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "reversal-15m",
        "name": "15-minute reversal after taker flow",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "15m-reversal",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "mstr-8k",
        "name": "MSTR Monday purchase filing",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "mstr-8k",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "ethbtc-rotation",
        "name": "ETH/BTC rotation",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "ethbtc-rotation",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "liquidation-proxy",
        "name": "Liquidation proxy (SOL)",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "liquidation-proxy",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "hash-ribbons",
        "name": "Hash ribbons (miner stress)",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "hash-ribbons",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "sol-dex-volume",
        "name": "SOL DEX volume",
        "family": "other",
        "category": "standard",
        "use": "Signal",
        "stage_default": "backtested",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
        "date": "2026-12-03",
        "b07_label": "sol-dex-volume",
        "measured": "Batch 07 holdout failed.",
        "ledger_default": "doesn't",
        "ledger_why": "Failed its pre-registered holdout at the Kraken Pro cost and at the 0.70% floor. All three overseers rejected it for trading and the holdout is used up.",
        "match": {},
        "verdict_override": {"overseer-1": "REJECT", "overseer-2": "REJECT", "overseer-3": "REJECT"},
    },
    {
        "id": "depth-veto",
        "name": "Order-book depth veto",
        "family": "other",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "forward-logging",
        "source": "raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md",
        "date": "2026-12-03",
        "measured": "Not scored yet. Kraken and Coinbase depth is logged every 5 minutes (primary); Binance.US depth is a separate descriptive arm. The frozen 60-day window opens after the warm-up ends 2026-12-10 23:24 MST.",
        "ledger_default": "not enough data",
        "match": {},
        "verdict_override": {"overseer-1": "SHRINK", "overseer-2": "SHRINK", "overseer-3": "ACCEPT"},
    },
    {
        "id": "stablecoin-btc-filter",
        "name": "BTC stablecoin-supply filter",
        "family": "other",
        "category": "experimental",
        "use": "Filter",
        "stage_default": "forward-logging",
        "source": "raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md",
        "date": "2026-12-03",
        "measured": "Record-only forward log of one rule. The USDC_BTC variant (F2) is retired. Its backtest holdout for total_BTC was n=33, net -10.93 bps, t=-0.09 at the Kraken cost.",
        "ledger_default": "not enough data",
        "match": {},
        "verdict_override": {"overseer-1": "SHRINK", "overseer-2": "SHRINK", "overseer-3": "SHRINK"},
    },
]

NEXT_TESTS = [
    {
        "text": "Live observation of the November jobs report (Employment Situation) on Fri Dec 4, 2026, 8:30 AM ET / 6:30 AM Mountain Time (BLS schedule, verified by Overseers 1 and 2).",
        "status": "upcoming",
        "source": "raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md",
    },
    {
        "text": "Live out-of-sample observation of the FOMC meeting on Dec 8–9, 2026 (federalreserve.gov calendar; statement time for Dec 9 not yet posted; recent statements have been 2:00 PM ET).",
        "status": "upcoming",
        "source": "raw/research/2026-12-03-batch-01-trading-timings.md",
    },
    {
        "text": "Live observation of the November CPI release on Thu Dec 10, 2026, 8:30 AM ET / 6:30 AM Mountain Time (BLS, verified by Overseer 1).",
        "status": "upcoming",
        "source": "raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md",
    },
    {
        "text": "Order-book depth veto: Kraken and Coinbase depth is logged every 5 minutes. Warm-up ends Dec 10, 2026 at 11:24 PM MST, then a frozen 60-day window runs to Feb 8, 2027. Nothing is scored before then.",
        "status": "in_progress",
        "source": "backtests/2026-12-03-b07-_batch/B07-SUMMARY.md",
    },
    {
        "text": "Scaled pulse test: the free public quote logger has been running since 22:44 MST on Dec 3, 2026. It started with 22 pairs on Coinbase, Kraken and Binance.US; since 11:23 PM MST it also logs Gemini, Bitstamp and OKX US (those three are descriptive only).",
        "status": "in_progress",
        "source": "raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2321-VENUES.md",
    },
    {
        "text": "Paper fleet: 12 methods now score hourly at :12 under the Kraken cost rule. Verdicts stay pending until 100 closed trades and 30 days.",
        "status": "in_progress",
        "source": "backtests/paper-fleet/README.md",
    },
]

# ---------------------------------------------------------------------------
# Overseer parsing
# ---------------------------------------------------------------------------

VERDICT_RE = re.compile(r"\b(ACCEPT|SHRINK|REJECT)\b", re.I)


def _normalize_verdict(text: str) -> str | None:
    t = text or ""
    # "ACCEPT the negative finding" is an agreement with a null/failed result,
    # not an approval of the method. Prefer the trading-use word when both appear.
    if re.search(r"accept the negative finding", t, re.I):
        return "REJECT"
    if re.search(r"reject for trading", t, re.I):
        return "REJECT"
    matches = VERDICT_RE.findall(t)
    if not matches:
        return None
    return matches[0].upper()


def _strip_md(text: str) -> str:
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_overseer_tables(path: Path) -> list[dict]:
    """Return item rows from the first markdown table that has a Verdict column."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    rows: list[dict] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("|") and re.search(r"Verdict", line, re.I):
            header = [_strip_md(c) for c in line.strip().strip("|").split("|")]
            header_l = [h.lower() for h in header]
            try:
                vcol = next(i for i, h in enumerate(header_l) if "verdict" in h)
            except StopIteration:
                i += 1
                continue
            # item column: usually the second column ('Item' / 'Idea')
            icol = 1 if len(header) > 1 else 0
            for j, h in enumerate(header_l):
                if h in {"item", "idea", "idea / claim", "idea / file"}:
                    icol = j
                    break
            i += 1
            # skip separator
            if i < len(lines) and re.match(r"^\|\s*[-:| ]+$", lines[i]):
                i += 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                parts = [_strip_md(c) for c in lines[i].strip().strip("|").split("|")]
                # pad
                while len(parts) < len(header):
                    parts.append("")
                item = parts[icol] if icol < len(parts) else ""
                verdict_cell = parts[vcol] if vcol < len(parts) else ""
                verdict = _normalize_verdict(verdict_cell)
                if item and not item.startswith("---") and verdict:
                    rows.append({"item": item, "verdict": verdict, "raw": verdict_cell})
                i += 1
            # only the first verdict table (the per-item table); later tables are checks
            if rows:
                return rows
        else:
            i += 1
    return rows


def load_all_overseer_rows() -> list[dict]:
    out: list[dict] = []
    if not REVIEWS.exists():
        return out
    for overseer_dir in sorted(REVIEWS.iterdir()):
        if not overseer_dir.is_dir():
            continue
        who = overseer_dir.name  # overseer-1
        for path in sorted(overseer_dir.glob("*.md")):
            batch = "unknown"
            m = re.search(r"batch-0(\d)", path.name)
            if m:
                batch = f"batch-{m.group(1).zfill(2)}"
            for row in parse_overseer_tables(path):
                out.append(
                    {
                        "overseer": who,
                        "batch": batch,
                        "file": str(path.relative_to(ROOT)),
                        **row,
                    }
                )
    return out


def match_verdict(method: dict, who: str, rows: list[dict]) -> str | None:
    override = (method.get("verdict_override") or {}).get(who)
    if override:
        return override
    patterns = (method.get("match") or {}).get(who) or []
    if not patterns:
        return None
    compiled = [re.compile(p, re.I) for p in patterns]
    hits = []
    for row in rows:
        if row["overseer"] != who:
            continue
        item = row["item"]
        if any(p.search(item) for p in compiled):
            hits.append(row["verdict"])
    if not hits:
        return None
    uniq = list(dict.fromkeys(hits))
    if len(uniq) == 1:
        return uniq[0]
    # If a method matched several split rows with different verdicts and no
    # override was provided, keep the most restrictive.
    rank = {"REJECT": 0, "SHRINK": 1, "ACCEPT": 2}
    return sorted(uniq, key=lambda v: rank.get(v, 9))[0]





# ---------------------------------------------------------------------------
# Batch 07, cost rules, veto preregistrations, venues
# ---------------------------------------------------------------------------

B07_SUMMARY = BACKTESTS / "2026-12-03-b07-_batch" / "B07-SUMMARY.md"
KRAKEN_AMENDMENT = BACKTESTS / "COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md"
DEX_AMENDMENT = BACKTESTS / "COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md"
DEX_COST_MODEL = PAPER_FLEET / "dex_cost_model.json"

PREREGS = [
    {"id": "a", "name": "Rug-dev veto", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "Forward log on DEX paper only. An unknown creator is vetoed."},
    {"id": "b", "name": "Launch-bundle screen", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "Forward veto only. Not a buy screen."},
    {"id": "c", "name": "Pump-group list (hasn't held up so far)", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "A list only, which hasn't held up so far as a filter. Joining or copying a pump group stays rejected."},
    {"id": "d", "name": "Macro no-entry windows", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "Tightens only. Needs about 3 years of forward events to prove."},
    {"id": "e", "name": "Token-unlock filter", "o1": "REJECT", "o2": "REJECT", "o3": "REJECT",
     "note": "Closed for insufficient coverage per R5 (decisions/2026-12-04-1110-lead-brain-rulings.md): closed as coverage insufficient (PatternPlus 4/19 tokens)."},
    {"id": "f", "name": "Order-book depth veto", "o1": "SHRINK", "o2": "SHRINK", "o3": "ACCEPT",
     "note": "Forward logging only. Kraken and Coinbase depth is primary; Binance.US is a separate descriptive arm."},
    {"id": "g", "name": "BTC stablecoin-supply filter", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "The one allowed stablecoin filter, record-only. The USDC_BTC variant (F2) is retired."},
    {"id": "h", "name": "Fear & Greed spread context", "o1": "SHRINK", "o2": "SHRINK", "o3": "SHRINK",
     "note": "Descriptive log only. It can only raise the cost estimate."},
]

VENUES = {
    "primary": "Kraken Pro",
    "logger_added": ["Gemini", "Bitstamp", "OKX US"],
    "skipped": "Crypto.com (its terms forbid automated data collection)",
    "off_limits": ["Deribit", "data.binance.vision"],
}


def _minus(s: str) -> str:
    return (s or "").replace("\u2212", "-").strip()


def _split_t(cell: str) -> tuple[str, str]:
    cell = _minus(cell)
    m = re.match(r"^([+-]?[\d.]+(?:\s*/wk(?:\s+excess)?)?)\s*\((?:[^;)]*;\s*t\s*)?([+-]?[\d.]+)\)", cell)
    if m:
        return m.group(1).strip(), m.group(2)
    return cell, ""


def load_b07() -> list[dict]:
    if not B07_SUMMARY.exists():
        return []
    rows = []
    for line in B07_SUMMARY.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or "---" in line or line.startswith("| item"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 10:
            continue
        item, folder, primary, n, gross, n70, n14, npf, holm, verdict = cells[:10]
        _f = folder.replace("b07-", "", 1).strip()
        folder_slug = re.sub(r"\s.*$", "", _f).strip()
        variant = _f[len(folder_slug):].strip()
        variant = variant.split("\u2014")[0].strip()
        n70v, n70t = _split_t(n70)
        npfv, npft = _split_t(npf)
        rows.append({
            "item": item,
            "label": folder_slug,
            "primary": primary,
            "variant": variant,
            "n": _minus(n),
            "gross": _minus(gross),
            "net70": n70v, "net70_t": n70t,
            "net_kraken": npfv, "net_kraken_t": npft,
            "verdict": "FAIL",
            "verdict_raw": verdict,
        })
    return rows


def b07_measured(rows: list[dict]) -> dict:
    by = defaultdict(list)
    for r in rows:
        by[r["label"]].append(r)
    out = {}
    for label, rs in by.items():
        bits = []
        for r in rs:
            tag = f"{r['variant'] or r['primary']}: " if len(rs) > 1 else ""
            g = r["gross"]
            gtxt = g.replace(" /wk excess", " bps a week above the baseline") if "/wk" in g else f"{g} bps"
            bits.append(
                f"{tag}holdout n {r['n']}; gross {gtxt}; net {r['net_kraken']} bps at the Kraken cost (t {r['net_kraken_t']}); net {r['net70']} bps at the 0.70% floor (t {r['net70_t']})"
            )
        out[label] = "; ".join(bits) + ". Failed."
    return out


def load_cost_rules() -> dict:
    import hashlib
    k_sha = hashlib.sha256(KRAKEN_AMENDMENT.read_bytes()).hexdigest() if KRAKEN_AMENDMENT.exists() else ""
    d_sha = hashlib.sha256(DEX_AMENDMENT.read_bytes()).hexdigest() if DEX_AMENDMENT.exists() else ""
    dex = {}
    if DEX_COST_MODEL.exists():
        try:
            m = json.loads(DEX_COST_MODEL.read_text(encoding="utf-8"))
            c = m.get("components") or {}
            dex = {
                "network_usd_per_tx": c.get("network_usd_per_tx"),
                "priority_fee_usd_p75": c.get("priority_fee_usd_p75"),
                "jito_tip_usd_p75": c.get("jito_tip_usd_p75"),
                "mev_candidates": (m.get("mev_scan") or {}).get("candidates"),
                "mev_trades_scanned": (m.get("mev_scan") or {}).get("trades_scanned"),
                "measured_at": m.get("measured_at_denver"),
            }
        except (OSError, ValueError):
            dex = {}
    return {
        "kraken_sha": k_sha,
        "kraken_sha_short": k_sha[:8],
        "dex_sha_short": d_sha[:8],
        "dex_components": dex,
    }


# ---------------------------------------------------------------------------
# Backtests and paper fleet
# ---------------------------------------------------------------------------

# Folder name -> method id, used when a results.json lands in a known test dir.
FOLDER_TO_METHOD = {
    "2026-12-03-time-of-day": "hour-of-day-directional",
    "2026-12-03-rug-deployer-graveyard": "rug-dev-graveyard",
    "2026-12-03-launch-bundle-screen": "launch-bundle",
    "2026-12-03-funding-rate-windows": "funding-windows",
    "2026-12-03-macro-fomc-cpi-nfp": "fomc-fade",
    "2026-12-03-quiet-vol-breakout": "quiet-vol-breakout",
    "2026-12-03-pulse-lengthening-gaps-fading": "lengthening-gaps",
    "2026-12-03-pulse-veto-baseline": "gap-regularity",
    "2026-12-03-phi-coherence-fft": "d-winter-phi",
    "2026-12-03-round-number-levels": "round-numbers",
    "2026-12-03-fib-kraken-alt-swings": "phi-levels",
}

SKIP_DIR_PARTS = {".venv", "venv", "node_modules", "__pycache__", "__MACOSX", "debug_placeholder_cost", "_archive"}

PAPER_ID_MAP = {
    "launch_bundle_screen": "launch-bundle",
    "lineage_graveyard": "rug-dev-graveyard",
    "pulse_fade": "lengthening-gaps",
    "pulse_fade_dex": "lengthening-gaps",
    "pulse_veto": "gap-regularity",
    "pulse_veto_dex": "gap-regularity",
    "round_number_osler": "round-numbers",
    "smart_money_shadow": "smart-money-copy",
    "timing_hour21": "hour-of-day-directional",
    "timing_macro_weekend": "fomc",
    "trend_momentum": "trend-momentum",
    "trend_momentum_dex": "trend-momentum",
}

QUOTE_LOGGER = {
    "text": "The free public quote logger for the scaled pulse test has been running since 22:44 MST on Dec 3, 2026. It started with 22 pairs on Coinbase, Kraken and Binance.US; since 11:23 PM MST it also logs Gemini, Bitstamp and OKX US top-of-book (descriptive only).",
    "started_at": "2026-12-03 22:44:03 MST",
    "source": "backtests/PREREG-LOG.md",
}


def _first(d: dict, *keys, default=None):
    if not isinstance(d, dict):
        return default
    lower = {str(k).lower().replace(" ", "_"): v for k, v in d.items()}
    for k in keys:
        if k in d and d[k] is not None:
            return d[k]
        lk = str(k).lower()
        if lk in lower and lower[lk] is not None:
            return lower[lk]
    return default


def _num(val, default=None):
    if val is None or isinstance(val, bool):
        return default
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, str):
        s = val.strip().replace(",", "").replace("%", "")
        try:
            return float(s)
        except ValueError:
            return default
    return default


def _bool(val, default=None):
    if val is None:
        return default
    if isinstance(val, bool):
        return val
    if isinstance(val, str):
        s = val.strip().lower()
        if s in {"true", "yes", "pass", "passed", "1"}:
            return True
        if s in {"false", "no", "fail", "failed", "0"}:
            return False
    return default


def _pct_unit(val) -> float | None:
    """Return a percentage point figure (e.g. -92.45), or None."""
    n = _num(val)
    if n is None:
        return None
    # Fractions in [-1.5, 1.5] excluding obvious already-percent values like 0.183 win rates
    # are handled by the caller. For returns already stored as -92.45, keep them.
    return n


def thin_labels(labels: list[str], keep: int = 6) -> list[str]:
    n = len(labels)
    if n == 0:
        return []
    if n <= keep:
        out = []
        for i, x in enumerate(labels):
            if x:
                out.append(str(x))
            elif i == 0:
                out.append("Start")
            elif i == n - 1:
                out.append("End")
            else:
                out.append("")
        return out
    idxs = sorted(set(round(i * (n - 1) / (keep - 1)) for i in range(keep)))
    out = []
    for i, lab in enumerate(labels):
        if i in idxs:
            text = str(lab) if lab else ("Start" if i == 0 else ("End" if i == n - 1 else str(i + 1)))
            out.append(text)
        else:
            out.append("")
    if not out[0]:
        out[0] = "Start"
    if not out[-1]:
        out[-1] = "End"
    return out


def _pairs_to_curve(raw, scale: float | None = None) -> dict | None:
    if raw is None:
        return None
    points: list[tuple[str, float]] = []
    if isinstance(raw, dict) and "values" in raw:
        values = raw["values"]
        labels = raw.get("labels") or raw.get("dates") or [""] * len(values)
        for i, v in enumerate(values):
            n = _num(v)
            if n is None:
                continue
            lab = labels[i] if i < len(labels) else ""
            points.append((str(lab) if lab else "", n))
    elif isinstance(raw, list) and raw and isinstance(raw[0], (list, tuple)) and len(raw[0]) >= 2:
        for item in raw:
            n = _num(item[1])
            if n is None:
                continue
            points.append((str(item[0]), n))
    elif isinstance(raw, list) and raw and isinstance(raw[0], dict):
        for item in raw:
            v = _first(item, "equity", "value", "bankroll", "y", "pnl_cum", "cum_pnl")
            n = _num(v)
            if n is None:
                continue
            lab = _first(item, "label", "date", "t", "time", "x", default="")
            points.append((str(lab) if lab is not None else "", n))
    elif isinstance(raw, list):
        for v in raw:
            n = _num(v)
            if n is None:
                continue
            points.append(("", n))
    if not points:
        return None
    values = [p[1] for p in points]
    labels_raw = [p[0] for p in points]
    if scale:
        values = [v * scale for v in values]
    return {"values": values, "labels": thin_labels(labels_raw), "raw_n": len(values), "dates": labels_raw}


def infer_equity_scale(values: list[float]) -> tuple[float | None, str]:
    """If a curve is a growth index around 1.0, scale to a $1,000 bankroll."""
    if not values:
        return None, "raw"
    first = values[0]
    mx = max(abs(v) for v in values)
    if 0.4 <= first <= 2.5 and mx < 30:
        return 1000.0, "bankroll_1000"
    return None, "raw"


def _slug(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "method"


def guess_family(name: str) -> str:
    n = name.lower()
    if any(k in n for k in ("hour", "fomc", "cpi", "nfp", "funding", "etf", "upbit", "bithumb", "unlock", "cme", "session", "timing")):
        return "timing"
    if any(k in n for k in ("pulse", "gap", "hawkes", "wallet-growth", "unique-wallet", "clockwork", "8no0x8")):
        return "pulse"
    if any(k in n for k in ("whale", "lineage", "graveyard", "rug", "bundle", "mixer", "smart-money", "funding-source", "bait")):
        return "lineage"
    if any(k in n for k in ("phi", "fib", "elliott", "winter", "golden", "round-number")):
        return "phi"
    if any(k in n for k in ("short", "fade")):
        return "shorts"
    return "other"


def method_id_for(data: dict, path: Path) -> str:
    folder = path.parent.name
    if folder in FOLDER_TO_METHOD:
        return FOLDER_TO_METHOD[folder]
    raw_name = str(_first(data, "method", "name", "id", default=path.stem) or path.stem)
    if raw_name in PAPER_ID_MAP:
        return PAPER_ID_MAP[raw_name]
    mid = _first(data, "method_id", "id")
    if mid and mid in {m["id"] for m in METHODS}:
        return str(mid)
    if mid and mid in PAPER_ID_MAP:
        return PAPER_ID_MAP[str(mid)]
    name = str(_first(data, "method", "name", default=folder) or folder)
    # loose name match against catalog
    nl = name.lower()
    for m in METHODS:
        if m["id"] in nl or m["name"].lower() in nl:
            return m["id"]
    return _slug(name)



def _extract_14bps_holdouts(data: dict) -> list[dict]:
    """Pull 0.14% RT sensitivity holdout figures when the results file has them."""
    cs = data.get("cost_sensitivity") or {}
    headline = cs.get("headline") if isinstance(cs, dict) else None
    if not isinstance(headline, dict):
        return []
    preferred = ["BTC-USD", "BTC", "hyperliquid|BTC"]
    keys = [k for k in preferred if k in headline] + [k for k in headline if k not in preferred]
    out = []
    for key in keys:
        node = headline.get(key)
        if not isinstance(node, dict):
            continue
        candidates = []
        if isinstance(node.get("S_BA14_holdout"), dict):
            candidates.append((None, node["S_BA14_holdout"]))
        for ck, cell in node.items():
            if not isinstance(cell, dict):
                continue
            ho = cell.get("holdout") or cell.get("S_BA14_holdout")
            if isinstance(ho, dict):
                candidates.append((ck, ho))
        for cell_name, ho in candidates:
            rt = ho.get("rt_bps")
            if rt not in (None, 14, 14.0):
                continue
            net = _num(ho.get("net_bps") if "net_bps" in ho else ho.get("mean_net_bps"))
            if net is None:
                continue
            out.append({
                "asset": key,
                "cell": cell_name,
                "net_bps": net,
                "t": _num(ho.get("t") if "t" in ho else ho.get("t_stat")),
                "n": _num(ho.get("n")),
            })
            break
        if len(out) >= 2:
            break
    return out


def normalize_result(data: dict, path: Path) -> dict | None:
    if not isinstance(data, dict):
        return None
    source = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    method_name = str(_first(data, "method", "name", "strategy", default=path.parent.name))
    mid = method_id_for(data, path)
    catalog = next((m for m in METHODS if m["id"] == mid), None)
    family = (catalog or {}).get("family") or _first(data, "family") or guess_family(method_name)
    category = (catalog or {}).get("category") or _first(data, "category")

    ret = _num(_first(data, "total_return_pct", "return_pct", "return", "total_return", "net_return", "pnl", "ret"))
    baseline = _num(_first(data, "baseline_return_pct", "baseline", "baseline_return", "bh_return", "buy_hold_return"))
    dd = _num(_first(data, "max_drawdown_pct", "drawdown", "max_drawdown", "maxdd", "dd"))
    win = _num(_first(data, "win_rate", "winrate", "hit_rate"))
    if win is not None and win > 1.5:
        win = win / 100.0

    precision = _num(_first(data, "precision"))
    recall = _num(_first(data, "recall"))
    fpr = _num(_first(data, "false_positive_rate", "fpr"))
    kind = "filter" if precision is not None and _first(data, "trade_count") in (None, 0) else "strategy"

    rec = {
        "method": (catalog or {}).get("name") or method_name,
        "method_id": mid,
        "family": family if family in FAMILY_ORDER else "other",
        "category": category,
        "kind": kind,
        "status": _first(data, "status", default="backtested"),
        "trade_count": _num(_first(data, "trade_count", "trades", "n", "n_trades")),
        "win_rate": win,
        "return": ret,
        "drawdown": dd,
        "sharpe": _num(_first(data, "sharpe", "sharpe_ratio")),
        "t_stat": _num(_first(data, "t_stat", "tstat", "t")),
        "baseline": baseline,
        "holdout_pass": _bool(_first(data, "holdout_pass", "holdout", "passed_holdout", "passed")),
        "dsr": _num(_first(data, "dsr")),
        "pbo": _num(_first(data, "pbo")),
        "walk_forward_pass": _bool(_first(data, "walk_forward_pass", "walkforward_pass")),
        "precision": precision,
        "recall": recall,
        "false_positive_rate": fpr,
        "rugs_caught": _num(_first(data, "rugs_caught")),
        "total_rugs": _num(_first(data, "total_rugs")),
        "good_tokens_wrongly_flagged": _num(_first(data, "good_tokens_wrongly_flagged")),
        "total_good_tokens": _num(_first(data, "total_good_tokens")),
        "selected_hour_utc": _first(data, "selected_hour_utc"),
        "test_window": _first(data, "test_window", "holdout_window"),
        "holdout_window": _first(data, "holdout_window"),
        "notes": _first(data, "notes"),
        "equity_curve": None,
        "baseline_curve": None,
        "equity_units": None,
        "source": source,
    }

    raw_ec = _first(data, "equity_curve", "equity", "bankroll_curve", "curve")
    strategy_raw = baseline_raw = None
    note = None
    if isinstance(raw_ec, dict) and ("strategy" in raw_ec or "baseline" in raw_ec):
        strategy_raw = raw_ec.get("strategy")
        baseline_raw = raw_ec.get("baseline")
        note = raw_ec.get("note")
    else:
        strategy_raw = raw_ec
        baseline_raw = _first(data, "baseline_curve", "buy_hold_curve", "buy_and_hold_curve", "bh_curve")

    # Infer scale from the unscaled strategy values.
    probe = _pairs_to_curve(strategy_raw)
    scale = None
    units = "raw"
    if probe:
        scale, units = infer_equity_scale(probe["values"])
    rec["equity_units"] = note or units
    rec["equity_curve"] = _pairs_to_curve(strategy_raw, scale=scale)
    rec["baseline_curve"] = _pairs_to_curve(baseline_raw, scale=scale)
    rec["equity_scale"] = scale
    rec["segment"] = _first(data, "segment")
    rec["verdict"] = _first(data, "verdict")
    rec["blocked_reasons"] = _first(data, "blocked_reasons") or []
    rec["open_trades"] = _num(_first(data, "open_trades"))
    rec["stub"] = bool(_first(data, "stub", default=False))
    rec["description"] = _first(data, "description")
    rec["last_run"] = _first(data, "last_run")
    rec["days_of_paper"] = _num(_first(data, "days_of_paper"))
    rec["paper_method"] = _first(data, "method")
    rec["catalog_id"] = rec["method_id"]
    rec["sens_14bps"] = _extract_14bps_holdouts(data)
    rec["return_2x"] = _num(_first(data, "total_return_pct_2x"))
    _ec = data.get("equity_curve")
    _s = _ec.get("strategy") if isinstance(_ec, dict) else None
    rec["equity_last"] = None
    if isinstance(_s, list) and _s and isinstance(_s[-1], (list, tuple)) and len(_s[-1]) >= 2:
        rec["equity_last"] = _num(_s[-1][1])
    return rec


def _iter_result_records(path: Path) -> list[dict]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    records = []
    if isinstance(data, list):
        for item in data:
            rec = normalize_result(item, path) if isinstance(item, dict) else None
            if rec:
                records.append(rec)
    elif isinstance(data, dict):
        bundled = _first(data, "methods", "results", "strategies")
        if isinstance(bundled, list):
            for item in bundled:
                rec = normalize_result(item, path) if isinstance(item, dict) else None
                if rec:
                    records.append(rec)
        elif isinstance(bundled, dict) and "equity_curve" not in data and "method" not in data:
            for key, item in bundled.items():
                if not isinstance(item, dict):
                    continue
                item = {**item, "method": item.get("method") or key}
                rec = normalize_result(item, path)
                if rec:
                    records.append(rec)
        else:
            rec = normalize_result(data, path)
            if rec:
                records.append(rec)
    return records


def _is_skipped(path: Path) -> bool:
    return any(part in SKIP_DIR_PARTS for part in path.parts)


def load_backtests() -> list[dict]:
    if not BACKTESTS.exists():
        return []
    out = []
    for path in BACKTESTS.rglob("results.json"):
        if _is_skipped(path):
            continue
        if "paper-fleet" in path.parts:
            continue
        if path.parent.name.startswith("2026-12-03-b07-"):
            continue  # batch 07 is read from B07-SUMMARY.md
        out.extend(_iter_result_records(path))
    known = {m["id"] for m in METHODS} | set(FOLDER_TO_METHOD.values())
    return [r for r in out if r.get("method_id") in known]


def folders_in_progress() -> set[str]:
    found: set[str] = set()
    if not BACKTESTS.exists():
        return found
    for folder, mid in FOLDER_TO_METHOD.items():
        d = BACKTESTS / folder
        if d.is_dir() and mid:
            results = d / "results.json"
            if not results.exists():
                found.add(mid)
    return found


def _chart_from_recs(recs: list[dict], family: str, family_label: str) -> dict | None:
    recs = [
        r for r in recs
        if r.get("equity_curve") and r["equity_curve"].get("raw_n", 0) >= 2
        and (
            (max(r["equity_curve"]["values"]) != min(r["equity_curve"]["values"]))
            if r["equity_curve"].get("values")
            else False
        )
    ]
    if not recs:
        return None
    recs = sorted(recs, key=lambda r: -abs((r.get("return") or 0) - (r.get("baseline") or 0)))
    recs = recs[:MAX_LINES_PER_CHART]
    longest = max(recs, key=lambda r: r["equity_curve"]["raw_n"])
    labels = longest["equity_curve"]["labels"]
    lines = []
    ceiling = floor = None
    units = recs[0].get("equity_units")
    scale = recs[0].get("equity_scale")
    for r in recs:
        vals = r["equity_curve"]["values"]
        lines.append({"label": r["method"], "values": vals, "id": r["method_id"]})
        ceiling = max(vals) if ceiling is None else max(ceiling, max(vals))
        floor = min(vals) if floor is None else min(floor, min(vals))
    secondary = None
    # If a single-method chart, prefer its own baseline as the dashed line.
    if len(recs) == 1 and recs[0].get("baseline_curve"):
        secondary = {"label": "Buy-and-hold", "values": recs[0]["baseline_curve"]["values"]}
        ceiling = max(ceiling, max(recs[0]["baseline_curve"]["values"]))
        floor = min(floor, min(recs[0]["baseline_curve"]["values"]))
    else:
        for r in recs:
            if r.get("baseline_curve"):
                secondary = {"label": "Buy-and-hold", "values": r["baseline_curve"]["values"]}
                ceiling = max(ceiling, max(r["baseline_curve"]["values"]))
                floor = min(floor, min(r["baseline_curve"]["values"]))
                break
    if ceiling == floor:
        ceiling = (ceiling or 0) + 1
        floor = (floor or 0) - 1
    pad = ((ceiling - floor) * 0.05) or 1
    # Bankroll charts should not force a 0 floor if the path stays above it.
    return {
        "family": family,
        "family_label": family_label,
        "labels": labels,
        "lines": lines,
        "secondary": secondary,
        "ceiling": ceiling + pad,
        "floor": floor - pad,
        "units": units,
        "scale": scale,
    }



def _utc_to_jurisdiction(ts: str) -> str:
    if not ts:
        return ""
    try:
        raw = ts.strip().replace("Z", "+00:00")
        dt = datetime.fromisoformat(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo("UTC"))
        local = dt.astimezone(TZ)
        return local.strftime("%b %-d, %Y, %-I:%M %p") + f" ({ZONE_LABEL})"
    except (ValueError, TypeError):
        return ts


def load_paper_fleet() -> dict:
    empty = {"methods": [], "charts": [], "leaderboard": [], "has_data": False}
    if not PAPER_FLEET.exists():
        return empty
    methods = []
    search_roots = [PAPER_FLEET, PAPER_FLEET / "results"]
    seen: set[Path] = set()
    for root in search_roots:
        if not root.exists():
            continue
        for path in root.rglob("results.json"):
            if _is_skipped(path) or path in seen:
                continue
            seen.add(path)
            methods.extend(_iter_result_records(path))
        for path in root.glob("*.json"):
            if root == PAPER_FLEET:
                continue
            if _is_skipped(path) or path in seen or path.name.startswith("."):
                continue
            if path.name in {"data.json", "package.json"}:
                continue
            seen.add(path)
            methods.extend(_iter_result_records(path))
    trades_files = [
        p for p in [PAPER_FLEET / "trades.csv"]
        if p.exists()
    ]
    if not methods:
        return {**empty, "trades_files": [str(p.relative_to(ROOT)) for p in trades_files]}

    by_family: dict[str, list[dict]] = defaultdict(list)
    for rec in methods:
        fam = rec.get("family") or "other"
        if fam not in FAMILY_ORDER:
            fam = "other"
            rec["family"] = fam
        by_family[fam].append(rec)

    charts = []
    for fam in FAMILY_ORDER:
        ch = _chart_from_recs(by_family.get(fam, []), fam, FAMILY_LABEL[fam])
        if ch:
            charts.append(ch)

    leaderboard = []
    for r in methods:
        ret = r.get("return")
        if ret is None:
            continue
        base = r.get("baseline")
        vs = (ret - base) if base is not None else ret
        leaderboard.append(
            {
                "method": r["method"],
                "method_id": r["method_id"],
                "family": r.get("family") or "other",
                "return": ret,
                "baseline": base,
                "vs_baseline": vs,
                "trade_count": r.get("trade_count"),
                "win_rate": r.get("win_rate"),
                "sharpe": r.get("sharpe"),
                "drawdown": r.get("drawdown"),
            }
        )
    leaderboard.sort(key=lambda x: x["vs_baseline"], reverse=True)
    if len(leaderboard) <= 8:
        board = leaderboard
    else:
        top = leaderboard[:5]
        seen_ids = {x["method_id"] for x in top}
        board = top + [x for x in leaderboard[-5:] if x["method_id"] not in seen_ids]

    open_trades = []
    closed_trades = []
    csv_open_keys = set()
    # Technician 2026-12-06: trades.csv keeps the original open row after a trade closes. Skip open rows whose
    # trade_id already has a closed row, so the open list matches real open positions.
    closed_ids = set()
    for tf in trades_files:
        try:
            with tf.open(newline="", encoding="utf-8") as fh:
                for row in csv.DictReader(fh):
                    if (row.get("status") or "").strip().lower() == "closed" and row.get("trade_id"):
                        closed_ids.add(row["trade_id"])
        except OSError:
            continue
    for tf in trades_files:
        try:
            with tf.open(newline="", encoding="utf-8") as fh:
                for row in csv.DictReader(fh):
                    exit_v = (row.get("exit") or row.get("exit_time") or "").strip()
                    status = (row.get("status") or "").strip().lower()
                    is_open = (not exit_v) or status in {"open", "held", "active"}
                    if status == "closed" or (exit_v and status != "open"):
                        closed_trades.append({
                            "method": row.get("method"),
                            "segment": row.get("segment"),
                            "coin": row.get("coin"),
                            "side": row.get("side"),
                            "notional": _num(row.get("notional")),
                            "gross": _num(row.get("gross_pnl")),
                            "net": _num(row.get("pnl")),
                            "net_2x": _num(row.get("pnl_2x")),
                            "reason": row.get("exit_reason"),
                            "entry_jurisdiction": _utc_to_jurisdiction(row.get("entry_time") or ""),
                            "exit_jurisdiction": _utc_to_jurisdiction(row.get("exit_time") or ""),
                        })
                        continue
                    if not is_open:
                        continue
                    if row.get("trade_id") in closed_ids:
                        continue
                    csv_open_keys.add((row.get("method"), row.get("coin")))
                    ts = row.get("timestamp") or row.get("entry_time") or ""
                    # 2026-12-04T05:27:08Z -> 2026-12-03 10:27 PM Mountain Time
                    local = _utc_to_jurisdiction(ts)
                    open_trades.append({
                        "method": row.get("method"),
                        "segment": row.get("segment"),
                        "coin": row.get("coin"),
                        "side": row.get("side"),
                        "entry": _num(row.get("entry")),
                        "entry_display": row.get("entry"),
                        "timestamp": ts,
                        "timestamp_jurisdiction": local,
                        "trade_id": row.get("trade_id"),
                        "status": row.get("status") or "open",
                        "notional": _num(row.get("notional")),
                        "gross": None,
                        "net_new_rule": None,
                        "source": "trades.csv",
                    })
        except OSError:
            continue

    rescore_rows = {}
    rdir = PAPER_FLEET / "rescore"
    for rp in (sorted(rdir.glob("*.csv")) if rdir.exists() else []):
        try:
            with rp.open(newline="", encoding="utf-8") as fh:
                for row in csv.DictReader(fh):
                    if row.get("book") != "strategy":
                        continue
                    rescore_rows[(str(row.get("method") or "").split("/")[0], row.get("coin"))] = row
        except OSError:
            continue
    state_path = PAPER_FLEET / "state" / "fleet_state.json"
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            state = {}
        for mkey, mval in (state.get("methods") or {}).items():
            mname = mkey.split("@")[0]
            strat = mval.get("strategy") or {}
            for o in strat.get("open") or []:
                key = (mname, o.get("sym"))
                if key in csv_open_keys:
                    continue
                rs = rescore_rows.get(key) or {}
                open_trades.append({
                    "method": mname,
                    "segment": strat.get("segment"),
                    "coin": o.get("sym"),
                    "side": o.get("side"),
                    "entry": _num(o.get("entry")),
                    "entry_display": str(o.get("entry")),
                    "timestamp": o.get("entry_ts"),
                    "timestamp_jurisdiction": _utc_to_jurisdiction(rs.get("entry_time") or ""),
                    "trade_id": o.get("trade_id"),
                    "status": "open",
                    "notional": _num(o.get("notional")),
                    "gross": _num(rs.get("gross_unrealized_pnl")),
                    "net_new_rule": _num(rs.get("new_rule_pnl_if_closed_now")),
                    "source": "fleet state + re-score file (not yet in trades.csv)",
                })
    for t in open_trades:
        if t.get("gross") is None:
            rs = rescore_rows.get((t.get("method"), t.get("coin")))
            if rs:
                t["gross"] = _num(rs.get("gross_unrealized_pnl"))
                t["net_new_rule"] = _num(rs.get("new_rule_pnl_if_closed_now"))

    status_rows = []
    for r in methods:
        reasons = r.get("blocked_reasons") or []
        verdict = (r.get("verdict") or "").upper() if r.get("verdict") else ""
        if verdict == "BLOCKED" or (r.get("segment") == "dex" and reasons):
            fleet_status = "Blocked"
        elif (r.get("open_trades") or 0) > 0 or (r.get("trade_count") or 0) > 0:
            fleet_status = "Open trades" if (r.get("open_trades") or 0) > 0 else "Paper"
        else:
            fleet_status = "Paper"
        status_rows.append({
            "method": r.get("paper_method") or r["method"],
            "display_name": r["method"],
            "segment": (r.get("segment") or "").upper() or "—",
            "status": fleet_status,
            "verdict": r.get("verdict"),
            "trade_count": r.get("trade_count") or 0,
            "open_trades": int(r.get("open_trades") or 0),
            "return": r.get("return"),
            "return_2x": r.get("return_2x"),
            "baseline": r.get("baseline"),
            "equity": r.get("equity_last"),
            "blocked_reason": "; ".join(reasons) if reasons else "",
            "stub": r.get("stub"),
            "closed": sum(1 for c in closed_trades if c.get("method") == (r.get("paper_method") or r["method"])),
        })

    return {
        "has_data": True,
        "methods": methods,
        "charts": charts,
        "leaderboard": board,
        "status_rows": status_rows,
        "open_trades": open_trades,
        "closed_trades": closed_trades,
        "trades_files": [str(p.relative_to(ROOT)) for p in trades_files],
        "dex_blocked": sum(1 for r in status_rows if r["status"] == "Blocked"),
        "method_count": len(methods),
        "last_run": max((r.get("last_run") for r in methods if r.get("last_run")), default=None),  # newest run (Technician 2026-12-06)
    }


def format_backtest_measured(rec: dict) -> str:
    if rec.get("kind") == "filter" and rec.get("precision") is not None:
        prec = rec["precision"] * 100
        reca = (rec["recall"] * 100) if rec.get("recall") is not None else None
        fpr = (rec["false_positive_rate"] * 100) if rec.get("false_positive_rate") is not None else None
        bits = [f"Holdout precision {prec:.2f}%"]
        if reca is not None:
            bits.append(f"recall {reca:.2f}%")
        if fpr is not None:
            bits.append(f"FPR {fpr:.2f}%")
        if rec.get("rugs_caught") is not None and rec.get("total_rugs") is not None:
            bits.append(f"rugs caught {int(rec['rugs_caught']):,}/{int(rec['total_rugs']):,}")
        if rec.get("good_tokens_wrongly_flagged") is not None and rec.get("total_good_tokens") is not None:
            bits.append(
                f"good tokens wrongly flagged {int(rec['good_tokens_wrongly_flagged']):,}/{int(rec['total_good_tokens']):,}"
            )
        if rec.get("t_stat") is not None:
            bits.append(f"t={rec['t_stat']:.2f}")
        if rec.get("holdout_pass") is True:
            bits.append("holdout pass")
        elif rec.get("holdout_pass") is False:
            bits.append("holdout miss")
        return "; ".join(bits) + "."
    bits = []
    if rec.get("selected_hour_utc") is not None:
        bits.append(f"Selected hour {int(rec['selected_hour_utc']):02d}:00 UTC")
    if rec.get("trade_count") is not None:
        bits.append(f"{int(rec['trade_count']):,} trades")
    if rec.get("win_rate") is not None:
        bits.append(f"win rate {rec['win_rate']*100:.1f}%")
    if rec.get("return") is not None:
        bits.append(f"return {rec['return']:+.2f}%")
    if rec.get("baseline") is not None:
        bits.append(f"buy-and-hold {rec['baseline']:+.2f}%")
    if rec.get("drawdown") is not None:
        bits.append(f"drawdown {rec['drawdown']:+.2f}%")
    if rec.get("sharpe") is not None:
        bits.append(f"Sharpe {rec['sharpe']:.2f}")
    if rec.get("t_stat") is not None:
        bits.append(f"t={rec['t_stat']:.2f}")
    if rec.get("holdout_pass") is True:
        bits.append("holdout pass")
    elif rec.get("holdout_pass") is False:
        bits.append("holdout miss")
    for s in rec.get("sens_14bps") or []:
        asset = s.get("asset") or ""
        short = (asset.split("|")[-1] if asset else "").strip()
        piece = "Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail)"
        if short:
            piece += f" {short}"
        piece += f" holdout net {s['net_bps']:+.2f} bps"
        if s.get("t") is not None:
            piece += f", t={s['t']:.2f}"
        bits.append(piece)
    if rec.get("sens_14bps"):
        bits.append(
            "Kraken-primary pass/fail is at least 160 bps (1.60%) RT in fees alone, and the 2x hurdle is at least 3.20% RT"
        )
    return "; ".join(bits) + "." if bits else (rec.get("notes") or "not measured")


def detect_stage(method: dict, backtests: list[dict], paper: dict, in_progress: set[str]) -> str:
    mid = method["id"]
    for rec in paper.get("methods") or []:
        if rec["method_id"] == mid:
            return "paper"
    for rec in backtests:
        if rec["method_id"] == mid:
            return "backtested"
    # Already completed in research (e.g. the pre-registered phi test) should
    # not be downgraded just because a follow-up folder has appeared.
    default = method.get("stage_default") or "researched"
    if default == "backtested":
        return "backtested"
    if mid in in_progress:
        return "backtesting"
    return default


def _meaningful_result(rec: dict | None) -> bool:
    if not rec:
        return False
    if rec.get("holdout_pass") is not None:
        return True
    if rec.get("kind") == "filter" and rec.get("precision") is not None:
        return True
    if (rec.get("trade_count") or 0) > 0:
        return True
    return False


def _result_for(method_id: str, backtests: list[dict], paper: dict) -> dict | None:
    for rec in backtests:
        if rec["method_id"] == method_id and _meaningful_result(rec):
            return rec
    for rec in paper.get("methods") or []:
        if rec["method_id"] == method_id and _meaningful_result(rec):
            return rec
    return None


def measured_for(method: dict, backtests: list[dict], paper: dict) -> str:
    rec = _result_for(method["id"], backtests, paper)
    text = format_backtest_measured(rec) if rec else (method.get("measured") or "not measured")
    extra = method.get("measured_note")
    if extra:
        text = text.rstrip(".") + ". " + extra
    return text


def _paper_days(method_id: str, paper: dict) -> float:
    days = 0.0
    for rec in paper.get("methods") or []:
        if rec.get("method_id") == method_id or rec.get("catalog_id") == method_id:
            days = max(days, float(rec.get("days_of_paper") or 0))
    return days


def _gates_missing(method: dict, rec: dict, paper: dict) -> list[str]:
    """Full team bar: 70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, 30 days paper."""
    missing = []
    if rec.get("holdout_pass") is not True:
        missing.append("a 70/30 holdout pass")
    n = rec.get("trade_count") or 0
    if n < 100:
        missing.append("100+ trades")
    t = rec.get("t_stat")
    if t is None or t <= 3:
        missing.append("t>3")
    dsr = rec.get("dsr")
    pbo = rec.get("pbo")
    if not isinstance(dsr, (int, float)) or dsr < 0.95:
        missing.append("DSR >= 0.95")
    if pbo is None:
        missing.append("a PBO figure")
    if not rec.get("walk_forward_pass"):
        missing.append("a walk-forward pass")
    if _paper_days(method["id"], paper) < 30:
        missing.append("30 days of paper")
    return missing


def ledger_verdict(method: dict, backtests: list[dict], paper: dict) -> tuple[str, str]:
    rec = _result_for(method["id"], backtests, paper)
    if rec:
        passed = rec.get("holdout_pass")
        ret = rec.get("return")
        base = rec.get("baseline")
        if passed is True:
            missing = _gates_missing(method, rec, paper)
            if not missing:
                return (
                    "works",
                    "Passed the full team bar (70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, and 30 days of paper) at the Kraken-primary cost and the 3.20% RT 2x hurdle. "
                    + format_backtest_measured(rec),
                )
            why = method.get("ledger_why") or (
                "Did not clear the full team bar (missing "
                + ", ".join(missing)
                + "). A holdout pass alone is not enough."
            )
            return "not enough data", why
        if passed is False:
            return "doesn't", "The pre-registered holdout did not pass. " + format_backtest_measured(rec)
        if ret is not None and base is not None and ret <= base:
            return "doesn't", format_backtest_measured(rec)
        if ret is not None and ret < 0:
            return "doesn't", format_backtest_measured(rec)
    return method.get("ledger_default") or "not enough data", method.get("ledger_why") or ""


def verdict_counts(methods: list[dict]) -> dict:
    counts = {fam: {"ACCEPT": 0, "SHRINK": 0, "REJECT": 0} for fam in FAMILY_ORDER}
    for m in methods:
        fam = m["family"]
        for who in ("overseer_1", "overseer_2", "overseer_3"):
            v = m["verdicts"].get(who)
            if v in counts[fam]:
                counts[fam][v] += 1
    labels, accept, shrink, reject, families_present = [], [], [], [], []
    for fam in FAMILY_ORDER:
        total = sum(counts[fam].values())
        if total == 0:
            continue
        labels.append(FAMILY_LABEL[fam])
        accept.append(counts[fam]["ACCEPT"])
        shrink.append(counts[fam]["SHRINK"])
        reject.append(counts[fam]["REJECT"])
        families_present.append(fam)
    return {
        "labels": labels,
        "series": [
            {"name": "Accept", "values": accept},
            {"name": "Shrink", "values": shrink},
            {"name": "Reject", "values": reject},
        ],
        "families": families_present,
        "raw": {fam: counts[fam] for fam in families_present},
    }


def build_backtest_charts(backtests: list[dict]) -> list[dict]:
    # One chart per completed backtest that has an equity curve, so mixed units
    # (bankroll index vs cumulative filter stakes) are never drawn together.
    known = {m["id"] for m in METHODS}
    charts = []
    for rec in backtests:
        if rec.get("method_id") not in known:
            continue
        if not rec.get("equity_curve"):
            continue
        ch = _chart_from_recs([rec], rec.get("family") or "other", rec["method"])
        if not ch:
            continue
        ch["method_id"] = rec["method_id"]
        ch["kind"] = rec.get("kind")
        charts.append(ch)
    return charts


def build_disclosures(paper: dict) -> list[dict]:
    """Plain-language data notices (Technician 2026-12-06). Counts come from trades.csv; nothing is backfilled."""
    ar = [t for t in (paper.get("closed_trades") or []) if str(t.get("reason") or "").endswith("_at_run_price")]
    gap = [t for t in (paper.get("closed_trades") or []) if t.get("reason") == "stop_gap"]
    names = "; ".join(f"{t['method']} {t['coin']} exit {t['exit_jurisdiction']} ({t['reason']}, net {t['net']:+.2f})" for t in ar)
    return [
        {"id": "fleet-outage-2026-12-05",
         "text": "Paper-fleet outage: no fleet runs from about 1:12 AM to 2:12 PM MST on Dec 5, 2026, because the computer was replaced and the loops were down until they were restarted. Stops and targets could not be scanned during that time, and the fleet resumed with a fresh run. Nothing was backfilled."},
        {"id": "vm-pauses-2026-12-04",
         "text": "Dec 4, 2026: the host paused the virtual machine many times (13 silent stretches, 12:10 AM to 11:03 AM MST), so the quote logger and paper fleet have holes then. The holes are not filled in or interpolated. See raw/quotes/GAP-DISCLOSURE-2026-12-04.md and ops/INCIDENTS.csv."},
        {"id": "quote-gap-2026-12-04-05",
         "text": "Quote logger gap: no quotes from 9:26:51 PM MST Dec 4 to 2:06:54 PM MST Dec 5, 2026 (about 16.7 hours; computer replaced). Not backfilled."},
        {"id": "at-run-price-exits",
         "text": f"{len(ar)} closed paper trades have exit reason *_at_run_price: they were closed at the price seen when a run resumed after a pause or outage, not at the stop or target level. P&L values are as recorded and were not changed. " + names + (f". Also {len(gap)} stop_gap exit(s) (filled at the next scan after a gap)." if gap else ".")},
    ]


def build() -> dict:
    now = datetime.now(TZ)
    as_of = now.strftime("%Y-%m-%d")
    as_of_full = now.strftime("%Y-%m-%d %H:%M:%S %Z") + " (America/Denver, UTC" + now.strftime("%z")[:3] + ":" + now.strftime("%z")[3:] + ")"
    as_of_display = now.strftime("%b %-d, %Y") + f" ({ZONE_LABEL})"

    overseer_rows = load_all_overseer_rows()
    backtests = load_backtests()
    paper = load_paper_fleet()
    in_progress = folders_in_progress()
    b07_rows = load_b07()
    b07_text = b07_measured(b07_rows)

    methods_out = []
    for raw in METHODS:
        v1 = match_verdict(raw, "overseer-1", overseer_rows)
        v2 = match_verdict(raw, "overseer-2", overseer_rows)
        v3 = match_verdict(raw, "overseer-3", overseer_rows)
        stage = detect_stage(raw, backtests, paper, in_progress)
        measured = measured_for(raw, backtests, paper)
        if raw.get("b07_label") and raw["b07_label"] in b07_text:
            measured = b07_text[raw["b07_label"]]
        verdict, why = ledger_verdict(raw, backtests, paper)
        methods_out.append(
            {
                "id": raw["id"],
                "name": raw["name"],
                "family": raw["family"],
                "family_label": FAMILY_LABEL[raw["family"]],
                "category": raw["category"],
                "use": raw["use"],
                "stage": stage,
                "verdicts": {"overseer_1": v1, "overseer_2": v2, "overseer_3": v3},
                "measured": measured,
                "source": raw.get("source"),
                "date": raw.get("date") or as_of,
                "ledger_verdict": verdict,
                "ledger_why": why,
            }
        )

    payload = {
        "title": "Crypto Methods Scoreboard",
        "as_of": as_of,
        "as_of_full": as_of_full,
        "built_at": now.isoformat(timespec="seconds"),
        "newest_source_data_at": paper.get("last_run"),
        "newest_source_data_at_jurisdiction": _utc_to_jurisdiction(paper.get("last_run") or ""),
        "as_of_display": as_of_display,
        "data_disclosures": build_disclosures(paper),
        "zone": ZONE_LABEL,
        "methods": methods_out,
        "verdict_counts": verdict_counts(methods_out),
        "backtests": backtests,
        "backtest_charts": build_backtest_charts(backtests),
        "paper_fleet": {
            "has_data": paper.get("has_data", False),
            "charts": paper.get("charts") or [],
            "leaderboard": paper.get("leaderboard") or [],
            "status_rows": paper.get("status_rows") or [],
            "open_trades": paper.get("open_trades") or [],
            "dex_blocked": paper.get("dex_blocked") or 0,
            "method_count": paper.get("method_count") or 0,
            "last_run": paper.get("last_run"),
            "last_run_jurisdiction": _utc_to_jurisdiction(paper.get("last_run") or ""),
            "closed_trades": paper.get("closed_trades") or [],
        },
        "batch07": b07_rows,
        "cost_rules": load_cost_rules(),
        "preregs": PREREGS,
        "venues": VENUES,
        "next_tests": NEXT_TESTS,
        "notes": {
            "backtests_found": len(backtests),
            "paper_fleet_found": len(paper.get("methods") or []),
            "overseer_rows": len(overseer_rows),
            "quote_logger": QUOTE_LOGGER,
        },
    }
    money = build_money_board(methods=payload["methods"], paper=payload.get("paper_fleet") or {})
    payload["money"] = {k: v for k, v in money.items() if k != "all_trades"}
    payload["_all_trades"] = money.get("all_trades") or []
    payload["_money_full"] = money
    return payload


def render_ledger(payload: dict) -> str:
    lines = [
        "# Crypto methods ledger",
        "",
        f"As of {payload['as_of_display']}.",
        "",
        "Verdict key: **works** = passed the full team bar at the Kraken-primary cost and the 3.20% RT 2x hurdle "
        "(70/30 holdout, 100+ trades, t>3, Holm/DSR/PBO, walk-forward, and 30 days of paper). A holdout pass alone is not enough. "
        "**doesn't** = a measured miss, a failed or null test, or a claim that did not hold up; "
        "**not enough data** = researched or in testing, including a screen or veto that has not cleared the full bar.",
        "",
    ]
    by_fam: dict[str, list] = defaultdict(list)
    for m in payload["methods"]:
        by_fam[m["family"]].append(m)
    for fam in FAMILY_ORDER:
        recs = by_fam.get(fam)
        if not recs:
            continue
        lines.append(f"## {FAMILY_LABEL[fam]}")
        lines.append("")
        for m in recs:
            lines.append(f"### {m['name']}")
            lines.append(f"- Verdict: {m['ledger_verdict']}")
            if m.get("ledger_why"):
                lines.append(f"- Why: {m['ledger_why']}")
            lines.append(f"- Category: {m['category']}; use: {m['use']}; stage: {m['stage']}")
            o1, o2, o3 = m["verdicts"]["overseer_1"], m["verdicts"]["overseer_2"], m["verdicts"]["overseer_3"]
            lines.append(
                "- Overseers: "
                f"1 {o1 or 'pending'}, "
                f"2 {o2 or 'pending'}, "
                f"3 {o3 or 'pending'}"
            )
            lines.append(f"- Measured: {m['measured']}")
            lines.append(f"- Date: {m['date']}")
            if m.get("source"):
                lines.append(f"- Source: {m['source']}")
            lines.append("")
    cr = payload.get("cost_rules") or {}
    lines += [
        "## Active cost rule (filed Dec 3, 2026, 11:24 PM MST; fleet applied it at 11:40 PM MST)",
        "",
        "- CEX pass/fail cost = max(Kraken Pro taker 0.80% per side x 2 + measured touch spread + size-aware slippage, 0.70% round-trip floor). The result must also pass at 2x that cost, which is at least 3.20% RT. Kraken Pro is the primary venue.",
        f"- Source: backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 {cr.get('kraken_sha_short', '')}...).",
        "- Binance.US 0.14%/0.18% RT, Kraken maker, OKX US and Bitstamp rows are labelled sensitivity only and never decide pass or fail.",
        "- DEX pass/fail = max(measured all-in per leg, 2% per side), plus 2x. The 2% floor binds. Components are measured per backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md.",
        "",
    ]
    b07 = payload.get("batch07") or []
    if b07:
        lines += ["## Batch 07 (10 testable items): all FAIL at the Kraken cost and at the 0.70% floor", ""]
        for r in b07:
            nm = r["label"] + (f" {r['variant']}" if r.get("variant") else "")
            lines.append(f"- {nm}: n {r['n']}; gross {r['gross']}; net {r['net_kraken']} at the Kraken cost (t {r['net_kraken_t']}); net {r['net70']} at 0.70% (t {r['net70_t']})")
        lines.append("")
    pre = payload.get("preregs") or []
    if pre:
        lines += ["## Veto and filter preregistrations (Overseer 1 / 2 / 3)", ""]
        for r in pre:
            lines.append(f"- ({r['id']}) {r['name']}: {r['o1']} / {r['o2']} / {r['o3']}. {r['note']}")
        lines.append("")
    pf = payload.get("paper_fleet") or {}
    lines += [f"Built {payload.get('as_of_full')}; newest paper-fleet data {payload.get('newest_source_data_at_jurisdiction')}.", ""]
    if payload.get("data_disclosures"):
        lines += ["## Data notices", ""] + [f"- {x['text']}" for x in payload["data_disclosures"]] + [""]
    if pf.get("has_data"):
        lines += [f"## Paper fleet (last run {pf.get('last_run_jurisdiction')}; hourly at :12)", ""]
        for r in pf.get("status_rows") or []:
            ret = "n/a" if r.get("return") is None else f"{r['return']:+.2f}%"
            eq = "n/a" if r.get("equity") is None else f"${r['equity']:,.2f}"
            lines.append(f"- {r['display_name']} ({r['segment']}): {r['status']}; open {r['open_trades']}, closed {r['closed']}; return {ret} at the Kraken/DEX cost; equity {eq}")
        lines.append("")
        for t in pf.get("closed_trades") or []:
            lines.append(f"- Closed: {t['method']} {t['coin']} {t['side']} (${t['notional']:,.0f}); gross {t['gross']:+.2f}, net {t['net']:+.2f}, net at 2x {t['net_2x']:+.2f}; exit {t['reason']}")
        for t in pf.get("open_trades") or []:
            g = "n/a" if t.get("gross") is None else f"{t['gross']:+.2f}"
            n = "n/a" if t.get("net_new_rule") is None else f"{t['net_new_rule']:+.2f}"
            lines.append(f"- Open: {t['method']} {t['coin']} {t['side']} (${(t.get('notional') or 0):,.0f}); gross {g}, net under the new rule {n}")
        lines.append("")
    nt = payload.get("notes") or {}
    if nt.get("quote_logger"):
        lines += ["## Quote logger and venues", "", "- " + nt["quote_logger"]["text"], ""]
        v = payload.get("venues") or {}
        lines += [
            f"- Primary venue: {v.get('primary')}. Logger also covers {', '.join(v.get('logger_added', []))}. Skipped: {v.get('skipped')}. Off-limits: {', '.join(v.get('off_limits', []))}.",
            "",
        ]
    lines.append("## Next tests")
    lines.append("")
    for t in payload["next_tests"]:
        lines.append(f"- ({t['status']}) {t['text']}")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = build()
    money = payload.pop("_money_full", None)
    trades = payload.pop("_all_trades", [])
    if money is None:
        money = {**(payload.get("money") or {}), "all_trades": trades}
    write_all_trades(money)
    write_data_index(money)
    DATA_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    LEDGER_MD.write_text(render_ledger(payload), encoding="utf-8")
    n = len(payload["methods"])
    works = sum(1 for m in payload["methods"] if m["ledger_verdict"] == "works")
    doesnt = sum(1 for m in payload["methods"] if m["ledger_verdict"] == "doesn't")
    ned = sum(1 for m in payload["methods"] if m["ledger_verdict"] == "not enough data")
    print(f"Wrote {DATA_JSON}")
    print(f"Wrote {LEDGER_MD}")
    print(
        f"{n} methods: {works} works, {doesnt} doesn't, {ned} not enough data; "
        f"{payload['notes']['backtests_found']} backtest results, "
        f"{payload['notes']['paper_fleet_found']} paper-fleet results, "
        f"{payload['notes']['overseer_rows']} overseer table rows, "
        f"{(payload.get('money') or {}).get('n_with_money', 0)} money results, "
        f"{len(trades)} all_trades rows."
    )
    print(f"Wrote {OUT_DIR / 'all_trades.csv'}")
    print(f"Wrote {OUT_DIR / 'DATA-INDEX.md'}")


if __name__ == "__main__":
    main()
