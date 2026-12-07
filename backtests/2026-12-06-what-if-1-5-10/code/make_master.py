"""Writes results.md (master record) for the what-if backfill. Reads ops/methods_entries.json for names/status."""
import json, os
B = "<brain-root>"; HERE = f"{B}/backtests/2026-12-06-what-if-1-5-10"
ent = {e["id"]: e for e in json.load(open(f"{B}/ops/methods_entries.json"))}
www = json.load(open(f"{HERE}/outputs/www_lines.json"))
FILES = {  # what-if file -> ids
 "backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md": "M-0001 M-0002 M-0003 M-0004 M-0005 M-0006 M-0007 M-0008",
 "backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md": "M-0011 M-0012 M-0013 M-0014 M-0015 M-0016 M-0017 M-0018",
 "backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md": "M-0123",
 "backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md": "M-0009 M-0010 M-0027 M-0028 M-0029",
 "backtests/round2-2026-12/WHAT-IF-1-5-10.md": "M-0019 M-0020 M-0021 M-0035 M-0036 M-0037 M-0040 M-0041",
 "backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md": "M-0026",
 "backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md": "M-0022 M-0023 M-0024 M-0025",
 "backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md": "M-0043 M-0044 M-0045",
 "backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md": "M-0082",
}
R_NOHARNESS = "tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass"
R_ONCHAIN = "tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book"
R_FWD = "forward paper only: needs live or forward data; no historical rule set to re-simulate"
R_QUEUED = "queued: no locked result or finished code yet"
R_DESC = "descriptive-only entry: no locked rule set or code that opens positions"
NM = {
 "M-0042": "tested as a paired veto-versus-no-veto comparison on S1 signals, with no standalone $1,000 book",
 "M-0046": "queued; the sampled Coinbase taker data was fetched only for the locked bars and not extended to 2026-12-06 (the TK variants of M-0057 share this limit)",
 "M-0057": "forward paper; the sampled Kraken/Coinbase taker data was not extended to 2026-12-06 and has no multi-year history",
 "M-0075": "tested on 1-minute data with its own harness (and Hyperliquid funding); no trailing-window book was built, and 1-minute history for 5 and 10 years was not fetched",
 "M-0078": "tested with its own harness that pays real futures funding (OKX) and borrowing costs; the spot Kraken-primary book function does not represent that, and no trailing-window book was built",
 "M-0120": "tested as a small pilot with its own code (BTC, ETH, SOL daily and 4h; holdout n 15 to 75); trailing-window runner not built in this pass",
 "M-0124": "descriptive-only roll-up; its component rows are measured under their own method ids (S1 = M-0011, S2 = M-0012, V3 = M-0015, WC-PHI-FULL = M-0026, PHI-NEST = M-0025, FM-CALM = M-0082); its spacing variants and recurring controls were not re-simulated",
 "M-0030": R_NOHARNESS, "M-0031": "tested as a claims review; there are no trading rules to simulate",
 "M-0038": R_NOHARNESS + " (the Kraken alt-swing data ends 2026-09-30, daily to 2026-12-02, before the window end)",
 "M-0039": R_NOHARNESS, "M-0084": R_NOHARNESS + " (study data starts 2019-01-01, so a 10-year window is not available)",
 "M-0083": R_DESC, "M-0085": R_NOHARNESS, "M-0086": R_NOHARNESS + " (Kraken futures funding history is about one year)",
 "M-0089": R_NOHARNESS, "M-0090": R_NOHARNESS, "M-0092": R_NOHARNESS + " (study data starts 2019-01-01)",
 "M-0093": R_NOHARNESS, "M-0094": R_NOHARNESS, "M-0095": R_NOHARNESS, "M-0096": R_NOHARNESS, "M-0097": R_NOHARNESS + " (15-minute data from 2023-01-01)",
 "M-0098": R_NOHARNESS, "M-0099": R_NOHARNESS, "M-0100": R_NOHARNESS, "M-0101": R_NOHARNESS, "M-0102": R_NOHARNESS,
 "M-0048": R_ONCHAIN, "M-0051": R_ONCHAIN, "M-0055": "tested as a simulation of bot timing patterns; there is no price-based $1,000 book",
 "M-0065": R_ONCHAIN, "M-0066": R_ONCHAIN, "M-0074": R_ONCHAIN,
 "M-0119": R_QUEUED, "M-0142": R_QUEUED + " (a permutation harness, not a trading rule)", "M-0143": R_QUEUED, "M-0144": R_QUEUED, "M-0145": R_QUEUED, "M-0146": 'tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE, counted as a failed result (no verdict); no $1,000 what-if because it is a 14-day Kraken BTC/ETH taker-flow veto screen (holdout 4.2 days) with no multi-year data and no standalone book', "M-0147": 'tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE (holdout flagged 46, needs 100), counted as a failed result (no verdict); no $1,000 what-if because it is a classification screen on a pump.fun DEX token cohort (NOT EXECUTABLE BY the Owner), not a continuous Coinbase or Kraken price series', "M-0079": R_QUEUED, "M-0080": R_QUEUED,
}
done = set(i for v in FILES.values() for i in v.split())
rows = []
for i, e in ent.items():
    if i in done: continue
    r = NM.get(i)
    if r is None:
        r = {"descriptive only": R_DESC, "forward paper": R_FWD, "queued": R_QUEUED}.get(e["status"], "no reason recorded")
    rows.append((i, e["name"], e["status"], r))
lines = []
w = lines.append
w("# What if I had started: 1, 2.5, 5 and 10 year tables for the finished methods (backfill, 2026-12-06)\n")
w("**Folder name.** This folder is still named `backtests/2026-12-06-what-if-1-5-10/` because the Owner asked that the name stay unchanged. The tables in it cover **1, 2.5, 5 and 10 year** trailing windows.\n")
w("Written by the Crypto Backtester on 2026-12-06 (America/Denver) under the Owner’s standing rule of 2026-12-06 15:50 MST (RULES.md, \"What if I had started\" view). These are descriptive tables, not new tests: no PREREG-LOG key rows, no p-values, no edge claims. Locked results files and preregistrations were not edited; each study got a new `WHAT-IF-1-5-10.md` beside its results.\n")
w("## What is measured\nFor each finished method that has runnable locked rules, the locked rules were re-simulated unchanged over four true trailing windows, each starting with **$1,000** and ending at the latest closed Coinbase 1-hour bar (**2026-12-06 16:00 MST**): 1 year from 2025-12-06 00:00 MST, 2.5 years from 2024-06-06 00:00 MDT, 5 years from 2021-12-06 00:00 MST, 10 years from 2016-12-06 00:00 MST. Solana and the 3-coin basket have no Coinbase bars before 2021-06-17, so their \"10 years\" column starts 2021-06-17 00:00 MDT (about 5.47 years); this is stated in each table. Each table sits next to plain buy-and-hold (lump sum, same dates, same cost row).\n")
w("## Cost rule (differs from the standing 10 bps + slippage rule)\nEvery table uses the cost row of the study it comes from, which is the team's Kraken-primary pass/fail row (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`, code `lookback.rt_frac`): round trip = max(1.60% + measured Kraken spread for the coin, 0.70%), half charged on each fill, and the exit half at the final sale at the latest close. This is the cost row used by all the locked studies in the tables; it is more expensive than 10 bps plus slippage per fill and was not changed. Four-mood uses its `KRK_PF` row, which is the same rule.\n")
w("## How the values are defined\n- Recurring-buy rules (M-0001 to M-0010, M-0123): the $1,000 is the whole budget, split evenly over the scheduled buys in the window (locked M-0008 convention); undeployed cash earns 0; everything is sold at the latest close, so the exit half of the round trip is charged and there are no open trading positions at the valuation close.\n- S1 / S2 style books (M-0011 to M-0018): last daily mark minus the exit fee owed on positions still open at the end (open-position exit fees ARE deducted at the valuation close). M-0011, M-0013, M-0015 and M-0018 are labeled NOT EXECUTABLE BY the Owner (they can go short; Binance.US spot has no shorts or perps).\n- Round-2, winter, pulse and four-mood trading books (M-0019 to M-0029, M-0035 to M-0045, M-0082): equity marked at the last close; open-position exit fees are NOT deducted at the valuation close, so those values are slightly high, and the open counts are listed in the tables.\n- Buy-and-hold: the whole $1,000 bought at the open of the first 1-hour bar at or after the window start, sold at the latest close.\n")
w("## Data source\nLocked ten-year Coinbase Exchange parquet files (the locked studies' own data), extended by `code/build_data.py` with closed public candles from the keyless Coinbase Exchange endpoint `GET https://api.exchange.coinbase.com/products/<COIN>-USD/candles` (1h to the bar opened 2026-12-06 22:00 UTC, 1d to the bar opened 2026-12-05 00:00 UTC; fetched 2026-12-06 16:06 MST). 27 coins, saved in `data/1h` and `data/1d`; per-series row counts in `data/fetch_info.json`. No Binance, no Firecrawl, no keys. The locked folders were not written to. Cross-check against the round-2 data snapshot (`round2-2026-12/data-snapshot/1h`): for all 27 coins, every bar present in both has identical open, high, low, close and volume (0 differences). One coverage difference: for XRP the snapshot lacks 14,538 hourly rows (2021-11-15 to 2023-07-13 UTC) that the locked ten-year file has; the locked suspension handling is applied by the engines, and the round-2 validation below matched the locked results.\n")
w("## Validation (before any trailing window was run)\nEach runner imports the locked engine unchanged and was first run over the locked study's own window and end date; full output in `outputs/validation.log`:\n- DCA family: M1 equity and buy-and-hold for BTC, ETH, BTC+ETH, SOL ten-year match `lookback-2026/ten-year/dca/results.json` to 6 decimals (8 of 8 values).\n- Weekly day-of-week: W-Mon and W-Fri net USD for BTC, ETH, SOL match `2026-12-05-weekly-dow/results/results-holdout.json` (6 of 6).\n- S1 combined: 1,288 trades and equity 9.9402 match the locked file. S2 (V5): equity 848.1405 matches; the trade count is 419 here versus 415 in the locked JSON, and net USD is -166.74 versus -147.88, because of the data-gap exclusion list applied to current data. The equity figure is what the tables use.\n- Round-2 W-1d, F-1d, P-1d: trade counts and win rates equal `results-train.json` (55, 146, 334).\n- Winter-2: schedule check against `pairs-train.csv` (191 rows, 0 mismatches; fibgap-21 277 rows, 0 buys missing from the schedule); five trading variants equal on trade count and win rate.\n- Winter-cycle and phi-designs: 13 variants equal on trade count and win rate.\n- Pulse set (VS, QL, DV in 4h and 1d): 6 variants equal on trade count and win rate.\n- Four-mood FM-CALM on the basket: 246 trades and net -455.7455 equal the locked train result.\nSome methods in the tables (for example M-0123 variants other than W-Mon/W-Fri, M-0010 other lags, M-0020/21 and M-0036/37 timeframes beyond the 1d checks) were validated through the same engine and a neighboring variant, not each one separately.\n")
w("## Locked modules used (read-only imports)\n- `backtests/lookback-2026/lookback.py` (sha256 prefix 355ae3fb7b47), `backtests/lookback-2026/dca/engine.py` (eb29f94657e1), `backtests/lookback-2026/ten-year/bh10.py` (11513d90ffc5)\n- round-2 engine and variants (`round2-2026-12/code`), winter-cycle (`2026-12-04-winter-cycle/code`), pulse-set (`2026-12-04-pulse-set/code/pulse_engine`), four-mood (`2026-12-04-four-mood/code/fm_*`), winter-2 schedules.\n- `sys.dont_write_bytecode = True` in every runner so no `__pycache__` is created in locked folders.\n")
w("## Before fees, after fees and venues (the Owner’s fee-reporting rule, 2026-12-06 16:16 MST)\nEvery WHAT-IF-1-5-10.md ends with a section that shows each row before fees (no fee, no spread) and after fees under the team's Kraken-primary cost row (0.80% per fill plus the measured Kraken spread; this is the same cost as the \"rule\" column in the main tables), plus venue columns on the same trade log (only the fee changes). Ranked jurisdiction-usable venues, by rising taker fee, are Binance.US Advanced 0.02% (status per owner), Kraken Pro 0.80%, Coinbase Advanced 0.90%, Fidelity Crypto 1.00% and Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are cheaper than most of that list but the Owner’s jurisdiction is not confirmed for them, so they are listed and flagged, not ranked. (Dec 6, 2026 5:26 PM, the Owner via Lead Brain) Binance.US is a full fee and net row, not a footnote. Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate. An automated check confirms that, on every method and window, the net value falls or stays as the published taker fee rises (`outputs/venue_validation.log` and `outputs/validation.log`). Fee pages, sha256 and read-today status: `references/2026-12-06-what-if-fee-pages/FETCH-LOG.md` and `SHA256SUMS.txt`. Fees from Coinbase, Fidelity, OKX US, Bitstamp and Crypto.com Exchange could not be read from today's pages (script-rendered, 403, 400 or a browser check) and use the team's last saved value with its date. Code: `code/venue_tables.py`, `code/make_venue.py`; checks in `outputs/venue_validation.log`; values in `outputs/venue_values.json`.\n")
w("## Per-trade and per-buy files\n`outputs/per-buy-dca-family.csv`, `outputs/per-buy-calendar-extras.csv` (one row per scheduled buy and coin), `outputs/trades-active.csv`, `outputs/trades-r2.csv`, `outputs/trades-w2.csv`, `outputs/trades-wc.csv`, `outputs/trades-pulse.csv`, `outputs/trades-fourmood.csv` (one row per trade, plus rows flagged `still_open_at_end` for positions open at the end). Buy-and-hold is a single buy and sale per coin and window (prices in `outputs/dca_family.json`, key `bh`).\n")
w("## Tables written (new files, one per study)\n")
w("| File | Methods |\n|---|---|")
for f, ids in FILES.items():
    disp = ", ".join(ids.split())
    if f == "backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md":
        disp += " (M-0011, M-0013, M-0015, M-0018: NOT EXECUTABLE BY the Owner)"
    w(f"| `{f}` | {disp} |")
w("\n## One-line results by method (BTC row first where a method runs per coin)\nRule value / buy-and-hold value, 1 year / 2.5 years / 5 years / 10 years, $1,000 start. Full tables, open counts and exact dates are in the files above.\n")
for f, ids in FILES.items():
    for i in ids.split():
        if i in www:
            lab = " | ".join(www[i]).replace("basket_btceth", "BTC+ETH")
            if i in ("M-0011", "M-0013", "M-0015", "M-0018") and "NOT EXECUTABLE BY the Owner" not in lab:
                lab += " [NOT EXECUTABLE BY the Owner]"
            w(f"- **{i} {ent[i]['name']}**: " + lab)
w("\n## Not measured, with the reason\n")
w("| Method | Name | Catalog status | Not measured because |\n|---|---|---|---|")
for i, n, s, r in rows: w(f"| {i} | {n} | {s} | {r} |")
w("\nThe \"no $1,000 book function\" rows are a coverage gap in this pass, not a finding: those studies report per-trade returns or pooled statistics, and a trailing-window runner for each can be built if the Owner wants those backfilled.\n")
w("## Code, rerun\n```\ncd <brain-root>/backtests/2026-12-06-what-if-1-5-10\npython3 code/build_data.py            # fetch / extend data (the overlay is already saved; re-running moves the cut-off)\nsh code/run_all.sh      # all runners in sequence (also writes the per-trade CSVs)\npython3 code/validate_dca_weekly.py\npython3 code/venue_tables.py ; python3 code/make_tables.py ; python3 code/make_venue.py ; python3 code/make_master.py\n```\nThe runners are separate processes because several locked folders each define a module named `engine`. Outputs are JSON in `outputs/`. Re-fetching extends the data past 2026-12-06 16:00 MST, so the end date and every value will move; the frozen cut-off is in `data/fetch_info.json`.\n")
open(f"{HERE}/results.md", "w").write("\n".join(lines))
open(f"{HERE}/README.md", "w").write(
"**Folder name.** This folder is still named `2026-12-06-what-if-1-5-10` because the Owner asked that the name stay unchanged. The tables in it cover **1, 2.5, 5 and 10 year** trailing windows.\n\n"
"Backfill of the 1 / 2.5 / 5 / 10 year \"what if I had started\" tables (the Owner’s standing rule, 2026-12-06 15:50 MST, with the 2.5-year window added 2026-12-06, the Owner via Lead Brain). Start with results.md. Code in code/, data overlay in data/, raw numbers in outputs/. The per-study tables are WHAT-IF-1-5-10.md files beside each study's results.\n"
)
print(len(rows), "not measured rows;", len(done), "measured ids")
