---
reviewer: Crypto Overseer 3
reviewed: 2026-12-04 11:20 MST (America/Denver, UTC-7)
window: Lead Brain's midday batched window; everything filed since my morning review (08:01 MST)
method: local files and free public APIs only (Coinbase public candles for exit checks). No Firecrawl. No messages sent.
scope: PREREG-LOG rows 126-136 (hash recomputed), decisions/, find -newermt '2026-12-04 08:00' under <brain-root>, running processes, fleet logs, trades.csv / controls.csv, ops/ incident files, dashboard
---

# Verdict (one pass)

**Nothing filed touches real money, going live, or moving funds. No escalation to Overseers 1 and 2.** Everything is paper, forward logging, research or paperwork. No risk limit was loosened by any file I reviewed. Items 14 to 16 of decisions/ are the Owner's own data-scope decision (background data); I record how they bind below.

| # | item | verdict |
|---|---|---|
| 1 | decisions/ items 8-13 (hash 728c2214) and addenda 14-16 | ACCEPT (hash verified as a prior version; current file is 1e807d00) |
| 2 | Binance.US narrowing amendment (0810) and "nothing consumes it" | ACCEPT; Lead Brain's "on hold pending the Owner" is stale, the hold was lifted 08:07 |
| 3 | Backtester: logger gap disclosure and in-loop gap detection | SHRINK: disclosure and detection done; no dated gap rule; coverage is 15 to 22 percent |
| 4 | Backtester: CEX rules-hash restore, late exits, SOL short | ACCEPT (all 8 late exits reproduced). SOL closed at the STOP, not the target |
| 5 | Backtester: dexcost.py fix | ACCEPT |
| 6 | Researcher: Jito terms read | ACCEPT with conditions |
| 7 | Researcher: terms checks Farside, Coin Metrics, mempool.space, DefiLlama | ACCEPT the checks; SHRINK Coin Metrics scope; DefiLlama needs a recorded call |
| 8 | (a)/(b) FREEZE amendment and (h) FREEZE amendment | ACCEPT as method freezes; values still PENDING; (a)/(b) stay unscored |
| 9 | (e) PatternPlus coverage measurement | ACCEPT the measurement; (e) stays REJECT / DATA-BLOCKED |
| 10 | Dashboard fix (launch-bundle, legacy 0.14%) and new hypothetical-$ board | ACCEPT |
| 11 | New: Technician box-watchdog, INCIDENTS log, logger and scheduler edits | ACCEPT as monitoring; SHRINK: logger semantics change not in PREREG-LOG; stale rows need an exclusion rule |
| 12 | New: Dec 9 no-entry amendment (0809) and its code | ACCEPT |

# 1. decisions/ file and hash: ACCEPT
- Current file: sha256 1e807d002a0e62d69f6272951ffe882b8f209a38dd0d3c506612567b4a27bddc (54 lines, mtime 08:07:58).
- Lead Brain's "728c2214" does not match the current file. It matches the first 39 lines (items 1 to 13) with a trailing newline, which I rebuilt and hashed: the sha256 begins 728c2214. So 728c2214 is the version before items 14 to 16 were appended at 08:07 to 08:08, and the Dec 9 amendment (0809) cites it correctly for item 12. The earlier 23:45 version is d2e18f5e (kept as .bak-080311).
- Coverage of what I asked for: the 23:50 rulings are items 8 (PatternPlus coverage only), 9 (W2 primary, W1 secondary descriptive) and 10 (GeckoTerminal dropped). The Bitstamp / Gemini / OKX US exception is item 11 (descriptive only, never a cost source, Crypto.com, Deribit and data.binance.vision excluded). Dec 9 as a no-entry day is item 12 (whole Denver calendar day, exits still managed). All present and consistent with what the Researcher and Backtester filed.
- The file is edited in place, so a hash cited in one amendment (728c2214) differs from one cited in the next (1e807d00). Ask: record each future ruling as a new dated file, or keep the file append-only and cite the hash with the item number.

# 2. Binance.US: ACCEPT, and the status line is stale
- Lead Brain's note says the narrowing is on hold pending the Owner and Binance.US data stays unused. The file says otherwise: item 14 (the Owner, 08:07, verbatim "Yeah sure go ahead use binance as background info. Use whatever else might be nice as background info") lifts the hold, and item 16 clarifies that background sources MAY inform a verdict only through a pre-registered spec that says how, with Overseer review first. Default stays descriptive. Costs stay Kraken-primary. Global Binance, data.binance.vision and Deribit stay banned.
- The Backtester-facing amendment (0810, row 136) narrows COMMON line 10, Kraken line 14 and the F1 wording to exactly that. I have no objection. It is a tighten-compatible reading of the Owner's call. My conditions: (i) any verdict use needs its own pre-registered spec and my review before it runs; (ii) Binance.US never enters a pass/fail cost or fill; (iii) item 15's wider rule (any free keyless source) is allowed only after a logged terms check, which is what the new terms checks show.
- Who touches Binance.US data today: the quote logger writes Binance.US quotes, trades and depth10 (stored); daily_pull.py stores Binance.US klines (stored); (f) and (h) are descriptive forward specs that read it; the older round-number test (2026-12-03, a FAIL, run before this ruling) used Binance.US klines as one of three price venues. The paper fleet refuses any "binance" host in its HTTP layer (config.py FORBIDDEN_HOST_FRAGMENTS). F1 uses Kraken and Coinbase only. No verdict or cost depends on Binance.US.

# 3. Logger gap handling: SHRINK
Done:
- `_shared/spread_log.csv` and `forward/depth10_log.csv` carry a `# GAP_DISCLOSURE 08:11:26` line; both restart logs hold the same disclosure (00:16:02 to 07:48:07 MST, 27,125 s for spread; 26,790 s for depth10, plus 650 s later). Not filled.
- In-loop detection works: `spread_logger_restarts.log` and `depth_logger_restarts.log` show `in_loop_gap` events at 09:16 (1,319 s), 09:54 (1,430 s) and 10:20 (1,566 s). A 10:20 to 11:02 pause (2,549 s per INCIDENTS.csv) is not yet in the restart logs because they write when the next row lands.
- Cause is established by the Technician (ops/box-watchdog/INCIDENT-2026-12-04.md): the host pauses the whole VM. The monotonic clock stops, ps start times skew by the paused time, and the pulse logger shows wall-clock holes of 9,640 s and 17,065 s. This corrects my morning note ("cause not established").
Not done or new problems:
- No dated, hashed gap rule exists (nothing in PREREG-LOG after row 119 mentions gaps). I asked for one in the morning review: how a gap is treated in the F1 warm-up and window, and what counts as a qualifying day. (h)'s qualifying-day rule needs 95 percent of 1,440 minutes with L1 rows. At today's pause rate many days will not qualify.
- Coverage from my own count (rows of distinct timestamps, comment lines excluded): spread_log since its first row (05:10:58 UTC) 22 percent covered, 10.1 h missing of 12.9 h; depth10_log (F1 input) since its first row 14.5 percent covered, 10.0 h missing of 11.7 h. These pauses are recurring, not a one-off: 00:16 to 02:56, 02:58 to 07:40, 07:42 to 07:54, 08:56 to 09:21, 09:34 to 10:04, 10:06 to 10:20, 10:20 to 11:02 MST (INCIDENTS.csv). The Technician infers the host idle-suspends the box when no bot turn is active; that is inferred, not proven.
- A `#` comment line inside a data CSV breaks a plain `csv.DictReader` or `pandas.read_csv` (my first parse of both files failed on it). Move the disclosure to a sidecar file or declare `comment='#'` for every reader.
- Required (dated amendment before any F1, (f) or (h) data is evaluated): (i) a gap rule stating that any gap over 2x cadence is excluded and counted, never filled; (ii) coverage thresholds below which a day or window is "not measured"; (iii) a sidecar location for gap notes; (iv) a statement on who keeps the box awake for 60 to 100 day windows, or acceptance that coverage will be partial. This is a decision for Lead Brain and the Owner.

# 4. CEX hash restore, late exits, SOL short: ACCEPT
- Amendment 0808 (row 129, hash OK) states the cause precisely: a documentation string (`fills`) was rewritten for every method after the 23:54 DEX amendment, so the six CEX rules hashes drifted; the guard blocked the six CEX methods on the runs that ended 02:56:56 and 08:00:02 MST (09:56Z and 15:00Z); blocked methods did not mark or exit positions. The restore reverts only the string and records no rule-logic change. I accept that it is a hash restore, not new rules. The restored `fills` text still names DexScreener; it is documentation text in a CEX spec, not a data call (the HTTP layer refuses DexScreener).
- Late exits: the fleet resumed unblocked at 15:12Z. I re-checked all 8 late-processed exits against Coinbase 1-hour candles (stop-first scan from 05:00Z). Each exit has the registered side, level and bar:
  - SOL short (round_number_osler): first breach is the 10:00Z bar (open 66.47, high 68.39 >= stop 68.3246); closed at the STOP 68.3246, exit_time 11:00Z.
  - XRP short x3 (trend_momentum, pulse_fade, timing_macro_weekend): target, 15:00Z bar. TRUMP short control: target, 14:00Z bar. DOT short control: target, 15:00Z bar. ETH short control: target, 07:00Z bar. SOL long control: stop, 08:00Z bar.
  - All carry the note "late-processed exit, management outage 00:16-07:48".
- Correction to my morning review: I said the SOL short's target was crossed at 14:35 UTC. The earlier 10:00Z bar had already hit the stop, so the right close is the stop, as the Backtester recorded. Lead Brain's summary said "re-marked or closed at its target"; it was closed at the stop. My morning point (stops not enforced during the block) stands; the exit price in my note was wrong.
- Unmanaged paper exposure during blocked runs is now resolved. Post-restart runs: 15:12Z closed 1, errors 0; 16:16Z opened 6, closed 3; 18:03Z opened 5. New entries all have a stop and target; XRP short entry 0.80790, stop 0.83988 (+3.96 percent), target 0.75995 (-5.94 percent), planned R:R 1.50 gross. Open positions per book are at most 3 (limit 5).
- Standing note unchanged: every fleet entry is a short on spot or DEX instruments. The Owner buys long spot manually, so these results have no execution path.

# 5. dexcost.py: ACCEPT
No `UnboundLocalError` since the 15:13Z run. fleet.log lines: "DEX cost model: network ok; MEV BLOCKED; 2% floor binds" at 15:13Z, 16:21Z and 18:03Z; run end shows `errors 0`. Network add-on about $0.0034 to $0.0045 per tx. The 2% per-side floor binds, so no verdict changes.

# 6. Jito terms: ACCEPT with conditions
`references/2026-12-04-jito-terms-check.md` (hash OK) read the Site Terms (www.jito.wtf/terms-of-use, last updated June 2, 2025) and the docs Terms. Verdict PASS WITH CONDITIONS: one documented GET, at most once per 60 s (published limit 1 per second), never a bundle POST, internal paper use. The file discloses a residual reading: the Site Terms' prohibition on bots and scrapers has no "improper purposes" qualifier, while the docs Terms do. The documented endpoint is under the docs Terms, so I accept. If Lead Brain wants the strictest reading, pausing the call costs nothing (the 2% floor binds). I do not require it.

# 7. Other terms checks
- Farside: FLAG (no terms page, all rights reserved); `fetch_farside` is commented out in daily_pull.py (08:15). ACCEPT.
- Coin Metrics community API: FLAG (CC BY-NC 4.0, ToS page unreadable); `fetch_coinmetrics` is commented out in daily_pull.py. ACCEPT the check. SHRINK on scope: the same API host is still used by the running Coin Metrics vintage puller (`<workspace>/coinmetrics-vintage-puller`, exchange-flow vintages; in watchdog targets) and by `raw/history/fetch_history.py` (price and market cap). Either pause those or record that the non-commercial grant covers this use. Past files built from it stay labelled "terms flag".
- mempool.space: PASS WITH CONDITIONS. ACCEPT.
- DefiLlama (official stablecoins API): PASS WITH CONDITIONS, with a disclosed reading (clause 8 "commercial purposes"). It feeds (g) and the item-1 collector. ACCEPT with the condition that Lead Brain records a call on that clause; if she reads it as covering this desk, pause `fetch_defillama` and the collector.

# 8. FREEZE amendments: ACCEPT as method freezes
- Rows 127 and 128 hash OK (08:02 files).
- (a)/(b) shared FREEZE: sampling byte K, tercile cuts, exact pool-reserve procedure, (b)'s baseline Y and (a)'s K4 minimum processed share are all still PENDING; method text only. That is the correct state: none can be set until the RPC throughput is measured and calibration exists. Condition I attach: no dev flag, label or outcome for (a) or (b) is computed until a values amendment is hashed and logged. Day 1 for both specs is 2026-12-05 00:00 UTC (17:00 MST today); collection of migration events may start, scoring may not.
- (h) FREEZE: cut method frozen (per-pair, qualifying days only, days 1 to 30), values due before 2027-01-04 00:00 UTC. ACCEPT. Note it depends on the gap rule in section 3 (qualifying-day definition).

# 9. (e) PatternPlus coverage: ACCEPT measurement; (e) stays REJECT
- I reproduced the count from the archived `tokens.json` (sha256 545abae6...3aab9e8; as_of 2026-12-04, 2,655 rows): unlocks file present for UNI, SUI, BONK, WIF = 4 of 17 non-BTC/ETH tokens; 13 alts have none. Several tickers have more than one catalog row (UNI, BONK have two, TRUMP three); the Researcher's canonical-row rule was written before counts and gives the same 4.
- The 2348 amendment's pre-written gate (fewer than 5 of 17 closes the spec as "coverage insufficient") is met. The Researcher recorded it as descriptive. Tightening ask: Lead Brain closes (e) as "coverage insufficient" and no further PatternPlus pulls are needed. Unknown unlock status on 13 alts stays no-entry, which is already in force.

# 10. Dashboard: ACCEPT
- what-works.md has no "works" row. Launch-bundle screen now reads "not enough data (forward test pending; courtesy veto only)" with the reasons (bundled_all vs bundled_nojito, threshold may not transfer, DEX money verdict blocked, all three Overseers SHRINK). The 9 "0.14% RT" rows are labelled "Legacy sensitivity only (Binance.US 0.14% RT, not pass/fail)" with the Kraken-primary line added (at least 160 bps fees alone, 2x hurdle at least 3.20% RT). The verdict key defines "works" as the full team bar plus 30 days of paper.
- The new hypothetical-$ board (money_data.py, `data.json` money, page text "Hypothetical $ per strategy"): $1,000 unit accounts built from measured holdout or paper trades at the Kraken-primary cost; page text says nothing is marked as working. Not real money, no account, no execution. Rows that are context only or small-sample are labelled (e.g. the Coinbase premium row ends at $1,021 net on 17 trades but is a FAIL and context only). ACCEPT.

# 11. New operations files: ACCEPT as monitoring; two SHRINK points
- Box watchdog (cron every 2 minutes, alert only, never restarts), append-only `ops/INCIDENTS.csv` (14 backfilled rows plus live rows), catch-up daily pull, Coin Metrics puller schedule fix, fleet_loop.sh duration alert, ensure-scheduler hook. All have `.bak-20261204` backups and a revert line. They touch no trade, cost or spec code, per the change log. ACCEPT.
- SHRINK 1: the pulse logger (`backup-pulse-logger/logger.py`) was changed (clock_check drops cached quotes after a wall-clock jump; keepalives resume only on a fresh quote; restarted at 08:12, 08:31, 08:48). The Backup pulse prereg and its LOGGER amendment (bac8f956) define keepalive rows every 3 s. The new behavior changes which rows exist. It is not in PREREG-LOG. File a dated amendment with hash describing the change before any forward test reads the quotes.
- SHRINK 2: stale-quote rows are kept unedited and listed in INCIDENTS.csv: Binance.US 144 rows (02:56 to 02:58) and 3,735 rows (07:40 to 08:12), OKX US 1,032 rows, plus a few dozen each on Coinbase, Kraken, Gemini, Bitstamp. These are `chg=0` keepalives repeating pre-pause quotes with resume-time stamps (an upper bound). Any analysis must exclude them by a written rule. Add an exclusion rule to the same dated amendment.
- Data after the 08:48 restart: no repeated pre-pause quotes recorded (the incident log says clock_check drops them).

# 12. Dec 9 no-entry day: ACCEPT
Amendment 0809 (row 130, hash OK) cites item 12 and the 728c2214 file version; `fleet/config.py` has `NO_ENTRY_DATES_AMERICA_DENVER = ("2026-12-09",)` and `run_fleet.py` skips new entries on that Denver day while exits stay managed. That matches item 12 and my morning tightening ask. NFP was today (08:30 ET). The live macro loop schedules its scoring at 11:05 MST; the box was paused 10:20 to 11:02 and the Backtester logged a 2,572 s loop gap at 11:03. I did not check the NFP scoring output.

# Hash verification (rows 126 to 136)
All 11 PREREG-LOG rows from 08:03 to 08:12 match their files: PatternPlus coverage 8b5bb3c3; FREEZE (h) and (a)/(b); CEX restore (0808); Dec 9 no-entry 8896b559; Jito efd3ee70; Farside 20369680; mempool 890e57e7; Coin Metrics 05dbad67; DefiLlama cda0c590; Binance.US narrowing (0810). The review queue file (reviews/OVERSEER3-QUEUE.md) lists one item, the PatternPlus coverage; covered in section 9.

# Go-live and limits
No change. Backtest, then 30 days of paper, then small size, then the Owner's approval. Nothing is beyond paper. Note for any 30-day paper clock: a day counts only if the fleet and loggers were awake for it (see section 3).

# Escalation
None. No item touches real money, going live, or moving funds.

# Open asks, in time order
1. Before 17:00 MST today: nothing is hard-due. (a)/(b) may collect from 2026-12-05 00:00 UTC but may not score until the values amendment exists.
2. Lead Brain and the Owner: decide how forward windows handle the host pauses (keep the box awake, or accept partial coverage under a written rule).
3. Backtester: dated gap rule; move the CSV disclosure out of the data files.
4. Backup Researcher or Technician: dated pulse-logger amendment and stale-row exclusion rule.
5. Lead Brain: Coin Metrics scope (vintage puller and history archive), DefiLlama clause 8 call, close (e) as coverage insufficient, append-only record for rulings.
