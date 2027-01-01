# Daily free crypto data pulls

Plain box script that replaced the paused bot routine "Daily free crypto data pulls".
The Owner approved check-in-only mode via Lead Brain, and asked that this 06:00 America/Denver
job become a cron (or fallback loop) script with no AI and no bot turn.

The script never trades, never signs in, never uses paid keys, never talks to Deribit
or global Binance, and never messages anyone.

## Paths

- Puller: `daily_pull.py` (Python 3 stdlib only; no venv, no pip packages)
- Wrapper: `run-daily-pull.sh`
- Scheduler bootstrap: `ensure-scheduler.sh` (reinstalls/restarts after a box replacement)
- Fallback loop: `scheduler-loop.sh` (used only if cron cannot be installed or started)
- Logs: `logs/` in this directory (not under `build/`, `dist/`, or `.cache/`)
- Output: `<brain-root>/raw/research/daily/YYYY-MM-DD/` (America/Denver date)
- Backlog line: `<brain-root>/raw/research/researcher-backlog.md`

## What a run does

For the current America/Denver date it writes one JSON file per source, then `manifest.md`
(source, URL, UTC fetch time, OK/failed, sha256). It appends exactly one backlog line:

    <date> daily pull (script) ran: N/M sources OK

If 3 or more of the 8 sources fail, it also writes `FAILURES.md` in that day's folder
so it is visible at the next check-in. Failed sources are logged as failed; numbers
are never invented or backfilled.

Sources (public, no-login REST only):

1. alternative.me Fear & Greed, latest 2 days, with the attribution line
   `Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)`
2. DefiLlama total stablecoin supply (`stablecoins.llama.fi` all-chains chart)
3. Coin Metrics community API — DISABLED and quarantined 2026-12-04 under Lead Brain ruling R3 (`decisions/2026-12-04-1110-lead-brain-rulings.md`). `fetch_coinmetrics` in daily_pull.py was already commented out at 08:15 MST. The 2026-12-04 output `coinmetrics-btc-eth.json` was moved to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/research/daily/2026-12-04/coinmetrics-btc-eth.json`.
4. Coinbase Exchange public daily and hourly candles for BTC-USD, ETH-USD, SOL-USD, last 2 days
5. Kraken public daily OHLC for XBTUSD, ETHUSD, SOLUSD, last 2 days
6. Binance.US public daily klines for BTCUSDT, ETHUSDT, SOLUSDT, last 2 days (never api.binance.com)
7. mempool.space 3-day hashrate and the difficulty adjustment
8. Farside BTC ETF flow table: plain HTTP GET of `https://farside.co.uk/btc/`. If the
   response is a block or challenge page, the source is logged as failed. The script
   does not try to get around a block.

## Schedule

Target: every day at 06:00 America/Denver.

`ensure-scheduler.sh` tries, in order:

1. `apt-get install -y cron` if cron is missing, start the daemon, and install a user
   crontab line (`0 6 * * *` with `TZ=America/Denver` and `CRON_TZ=America/Denver`).
2. If cron cannot be installed or the daemon will not stay up, a `nohup` background
   loop that sleeps until the next 06:00 local and then runs the pull.

The pull is idempotent: if `YYYY-MM-DD/.complete` already exists, a second invocation
the same Denver day exits 0 and does not refetch. A run that crashed before writing
`.complete` may be retried.

Manual run (for a test, or if today's 06:00 was missed and you want it now):

    <brain-root>/scripts/daily-pulls/run-daily-pull.sh

To overwrite a completed day (rarely needed):

    <brain-root>/scripts/daily-pulls/run-daily-pull.sh --force

## Persistence caveats

Box replacements can wipe installed packages and running processes. The files in
this directory and the `<brain-root>/raw/research/daily/` output are
on the workspace disk and should survive; the cron package, the cron daemon, and
a nohup loop will not. After a fresh box, run:

    <brain-root>/scripts/daily-pulls/ensure-scheduler.sh

The current scheduler mode is recorded in `scheduler-mode.txt`.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
