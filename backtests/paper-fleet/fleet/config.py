"""Fleet-wide configuration. PAPER ONLY: nothing here can place an order; only public market-data GET endpoints
(plus the read-only Solana JSON-RPC getAccountInfo) are used. Binance / Binance.US endpoints are never called."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_DIR = os.path.join(ROOT, "state")
RESULTS_DIR = os.path.join(ROOT, "results")
PREREG_DIR = os.path.join(ROOT, "preregistration")
LOG_DIR = os.path.join(ROOT, "logs")
DATA_DIR = os.path.join(ROOT, "data")
TRADES_CSV = os.path.join(ROOT, "trades.csv")
CONTROLS_CSV = os.path.join(ROOT, "controls.csv")
EQUITY_DIR = os.path.join(ROOT, "equity")
EQUITY_SNAPSHOTS = os.path.join(EQUITY_DIR, "equity_snapshots.csv")
SHADOW_DIR = os.path.join(ROOT, "shadow")
SHADOW_TRADES = os.path.join(SHADOW_DIR, "trades.csv")
SHADOW_CONTROLS = os.path.join(SHADOW_DIR, "controls.csv")
RUNS_CSV = os.path.join(ROOT, "runs.csv")
LOCK_FILE = os.path.join(STATE_DIR, "run.lock")
STATE_FILE = os.path.join(STATE_DIR, "fleet_state.json")
PREREG_LOG = os.path.join(os.path.dirname(ROOT), "PREREG-LOG.md")
BRAIN_ROOT = os.environ.get("FLEET_BRAIN_ROOT", "<brain-root>")   # amendment paths are relative to this
TEAM_PREREG_LOG = os.path.join(BRAIN_ROOT, "backtests", "PREREG-LOG.md")  # read-only check that amendment hashes are logged
AMEND_DIR = os.path.join(ROOT, "preregistration", "amendments")
UNIVERSE_FILE = os.path.join(STATE_DIR, "universe.json")
MACRO_CALENDAR = os.path.join(ROOT, "macro_calendar.csv")
GRAVEYARD_FILE = os.path.join(DATA_DIR, "graveyard_melt_dev_high.csv")

# ---- team risk rules (fixed; see README) ----
BANKROLL = 1000.0            # pretend USD per method (and per control / baseline)
RISK_PER_TRADE = 0.005       # 0.5% of marked equity risked per trade: size = risk / stop distance
MAX_OPEN = 5                 # max open positions per book
MAX_EXPOSURE = 1.0           # sum of open notional <= 1.0 x marked equity (size is cut to fit)
DAILY_LOSS_STOP = 0.02       # no new entries for the rest of the UTC day once equity < 98% of day-start equity
MIN_RR = 1.5                 # reward:risk at entry must be >= 1.5 (measured from the slipped fill)
MIN_NOTIONAL = 10.0          # skip if the allowed notional is below $10
# ---- BINDING COST RULE: backtests/COST-RULE-2026-12-03-2220.md (sha256 924edd28...4b6b); profiles in fleet/profiles.py ----
# CEX line amended 2026-12-03 23:26 (Kraken Pro primary). Supersedes the earlier 10 bps + slippage default and the 22:06 / 22:19 cost notes.
COST_MODEL_CEX = ("PASS/FAIL = max(2 x Kraken Pro entry-tier taker 0.80%/side + full touch spread + size-aware slippage measured by "
                  "walking the live Kraken PUBLIC Depth book for the paper size at each fill, 0.70% RT floor) = 1.60%+ RT; must also pass at 2x "
                  "(backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md, amends COST-RULE-2026-12-03-2220.md CEX line). "
                  "Sensitivity only: Kraken maker-maker 0.80% RT, Binance.US Advanced 0.14%/0.18% RT (+2x), OKX US ~70 bps / Bitstamp ~80 bps references "
                  "(fee-based, Kraken spread as proxy), Kraken mixed, Coinbase Adv Intro, Buy/Convert (null); legacy_2220 = superseded reference.")
COST_MODEL_DEX = ("PASS/FAIL per leg = max(measured all-in without MEV, 2% per side): fills at the Jupiter executable quote "
                  "(GET https://api.jup.ag/swap/v1/quote, labelled Metis; swap fee and impact already in the fill) + network USD "
                  "(historical sampled base + priority p75 + Jito public tip_floor p75) / notional. MEV is unmeasured and BLOCKED "
                  "(GeckoTerminal dropped; archived-tape scan not used). The 2% floor binds. Must also pass at 2x. Verdict stays BLOCKED "
                  "while MEV is unmeasured and while there is no allowed DEX OHLC/trade source for signals "
                  "(backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md). Sensitivity: measured_allin_no_floor (no MEV, no floor); gross is mid to mid.")
BOOK_DEPTH_NOTE = "if the visible book (Coinbase 50 levels) cannot fill the size, the remainder is priced at the last level and flagged"
TIME_EXIT_TOLERANCE_S = 600  # a time stop fires at the first run >= (deadline - 10 min) to absorb cron jitter
STALE_BAR_LIMIT_S = 2 * 3600 # a signal bar must have closed within the last 2 h

# ---- universe ----
MAJORS = ["BTC", "ETH", "SOL"]
ALTS = ["XRP", "DOGE", "ADA", "AVAX", "LINK", "LTC", "DOT", "BCH", "UNI", "AAVE", "SUI", "XLM",
        "BONK", "WIF", "TRUMP", "PEPE"]
# Kraken altnames used only when Coinbase fails (fallback pricing source)
KRAKEN_PAIR = {"BTC": "XBTUSD", "ETH": "ETHUSD", "SOL": "SOLUSD", "XRP": "XRPUSD", "DOGE": "XDGUSD",
               "ADA": "ADAUSD", "AVAX": "AVAXUSD", "LINK": "LINKUSD", "LTC": "LTCUSD", "DOT": "DOTUSD",
               "BCH": "BCHUSD", "UNI": "UNIUSD", "AAVE": "AAVEUSD", "SUI": "SUIUSD", "XLM": "XLMUSD",
               "BONK": "BONKUSD", "WIF": "WIFUSD", "TRUMP": "TRUMPUSD", "PEPE": "PEPEUSD"}
# Binance.US listing status is NOT queried (no Binance data). Only what Overseer 1 recorded in
# raw/research/2026-12-03-batch-03-pulse-theories.md (exchangeInfo re-check 2026-12-03) is marked "yes".
BINANCE_US_LISTED = {"BONK": "yes (BONKUSD/BONKUSDT, Overseer 1 note)", "WIF": "yes (WIFUSDT only, Overseer 1 note)",
                     "TRUMP": "yes (TRUMPUSD, Overseer 1 note)"}

# memecoin rotation rule (documented in README and every memecoin method's preregistration)
MEME_RULE = {
    "rotation": "first run of each UTC day (or when state/universe.json is missing)",
    "established_tier": {
        "source": "CoinGecko public /coins/markets?category=solana-meme-coins&order=volume_desc (top 40)",
        "mint_map": "CoinGecko /coins/list?include_platform=true -> platforms.solana",
        "exclude": "symbols already in the Coinbase/Kraken universe (those are priced from CEX)",
        "pool": "DexScreener /tokens/v1/solana: highest-liquidity pair quoted in SOL or USDC",
        "min_liquidity_usd": 250000, "min_vol24_usd": 500000, "min_pool_age_days": 7, "take": 6,
    },
    "fresh_tier": {
        "source": "GeckoTerminal /networks/solana/dexes/pumpswap/pools?sort=h24_volume_usd_desc pages 1-3",
        "filter": "base mint not in established tier, one pool per base token, quote SOL or USDC",
        "min_liquidity_usd": 50000, "min_vol24_usd": 250000, "min_pool_age_hours": 48, "take": 4,
        "liquidity_source": "DexScreener liquidity.usd (GeckoTerminal reserve_in_usd is unreliable on pumpswap)",
    },
    "ohlcv": "FROZEN: was GeckoTerminal ohlcv/hour; no longer fetched (GeckoTerminal dropped 2026-12-03 23:50 MST)",
    "price_now": "Jupiter executable quote GET api.jup.ag/swap/v1/quote (Metis); DexScreener mid is not used",
    "carry": "coins with open positions stay tracked after rotating out until closed; rotation itself is frozen (no allowed listing source; GeckoTerminal still dropped)",
    "status_from_2026_12_03_2353": "frozen: no new GeckoTerminal or DexScreener calls; existing 2026-12-04 universe kept as labelled history",
    "status_from_2026_12_06_1835": "api.dexscreener.com allowlisted for keyless public API use (see ALLOWED_HOSTS_EXACT); rotation and DexScreener mids stay unused in this pass; GeckoTerminal still refused; dexscreener.com website scraping off",
}

# per-host minimum spacing between requests (seconds), well inside published public limits
# api.dexscreener.com: 1.05 s => about 57 requests/min, at or under Lead Brain's 60/min cap (the 300/min pair endpoints included).
THROTTLE = {"api.exchange.coinbase.com": 0.15, "api.kraken.com": 1.1, "api.coingecko.com": 6.5,
            "api.mainnet-beta.solana.com": 0.5, "api.jup.ag": 5.1, "bundles.jito.wtf": 60.0,
            "api.dexscreener.com": 1.05}
# (Dec 6, 2026 6:35 PM, Lead Brain) allowed: keyless public API, ≤60 req/min, per terms check 519e9b4f; website scraping off
# Only the exact host api.dexscreener.com is excepted from the "dexscreener" fragment below.
# dexscreener.com, www.dexscreener.com, docs.dexscreener.com and any other DexScreener website host stay refused.
ALLOWED_HOSTS_EXACT = {"api.dexscreener.com"}
# geckoterminal is refused (Lead Brain dropped GeckoTerminal; robots.txt binding).
# global Binance (binance.com / data.binance.vision) stays refused. lite-api.jup.ag is not called (allowlist is api.jup.ag).
FORBIDDEN_HOST_FRAGMENTS = ["binance", "geckoterminal", "dexscreener", "lite-api.jup"]

# Cost-rule amendments applied to the pre-registered methods (files are chmod 444 and their sha256 is in backtests/PREREG-LOG.md).
# prereg.ensure() verifies each file exists, matches this sha256 and is present in PREREG-LOG.md before accepting the changed rules.
AMENDMENTS = [
    dict(id="dex_sources_jupiter_gecko_dropped_2353", segment="dex", path="backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md",
         sha256="a23fe94aed421fa16c7aaab4bf1512661a150312bedac7bd84122ffa79b38082"),
    dict(id="dex_measured_components_2340", segment="dex", path="backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md",
         sha256="d8f115a3bbe94fe7dc3b8ef4936b04af70be8d536f0c0ddb679af1d298b5e10c"),
    dict(id="kraken_primary_2326", segment="cex", path="backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md",
         sha256="1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c"),
    dict(id="fomc_dec9_no_entry_0809", segment="cex", path="backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md",
         sha256="8896b5595ded872ead1ce46714195913d8b3f15e7b8101673a7ad667077a8f85"),
    dict(id="fomc_dec9_no_entry_0809", segment="dex", path="backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md",
         sha256="8896b5595ded872ead1ce46714195913d8b3f15e7b8101673a7ad667077a8f85"),
]
# Whole America/Denver calendar days with no new paper entries (exits still managed). 2026-12-09 binds until the FOMC time is verified.
NO_ENTRY_DATES_AMERICA_DENVER = ("2026-12-09",)

# GeckoTerminal is dropped (Lead Brain 23:50 MST, robots.txt binding). These constants are unused; the HTTP layer refuses the host.
GT_TRIES = 0
GT_LOCK_FILE = "<workspace>/locks/geckoterminal.lock"
JUPITER_QUOTE = "https://api.jup.ag/swap/v1/quote"
JUPITER_QUOTE_LABEL = "Metis"

# Code-reliability caps (not a trading-rule change). A single pass must finish well under the hourly loop.
RUN_DEADLINE_S = 900
HTTP_TIMEOUT = (5, 15)  # connect, read seconds
HTTP_TRIES = 3
HTTP_RETRY_SLEEP_CAP_S = 10
