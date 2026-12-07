# Amendment: prediction-markets-crypto-forward logger package, 2026-12-06 17:23 MST

Parent prereg: backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md (sha256 d07be7c0e5e5e0fd2ac64a7cc116114a7474a373522f682e8a8848950394b24d). The parent is not edited.
Prior amendments, also not edited: 20261205-0008 (sha256 3fab7e85564a29c8abda2128059eb80ba18232551a9a86d641b810e80f1be6bd) and 20261205-0016-correction (sha256 465815ef8e52c71c2ac21bc74fc517ae9466609a5c99e97544ae79a3967eec42).
Filed by: Crypto Researcher, 2026-12-06 17:23 MST (America/Denver).
Authority: Overseer 3 review raw/reviews/overseer-3/2026-12-06-prediction-markets-review.md (sha256 ef3c3f2d623edb0e8869a80e3e624dda555e44345176a33a14d63b826e3ff754; PREREG-LOG 15:03 MST, status SHRINK, FORWARD-PAPER LOGGING ONLY). Lead Brain's Polymarket US public-gateway ruling of 2026-12-05 00:07 MST, PASS WITH CONDITIONS (all six conditions, recorded in the 00:08 amendment). Access report sha re-logged by Lead Brain at 15:05 MST as 418a1a36176a785185c375e3bb98c02d50663d524d84ae85c76602cf43ed2dfc.

This amendment files the logger package O3 required before the paper clock can start. It does not start the logger as a counted series, and it does not start the paper clock. Overseer 3 reviews this filing first.

## 0. What this amendment does and does not do

It freezes: (1) the exact Polymarket US public gateway URLs, paths and params; (2) the logger code sha256; (3) who runs the script and when; (4) one dry run labelled "dry run, not counted"; (5) a locked volume floor chosen from that dry run.

It does not: start the paper clock; approve counted logging; change parent sections 4–7; reopen Kalshi; ingest Polymarket international; backfill price history; create a crontab or edit `ops/` scripts; open an account; place an order; or use Firecrawl.

O3 conditions 5–8 (n < 100 cannot PASS; t-stat > 3; T1 both-side size ≥ 100; private storage; two-key review after a later paper period; no money use) stay in force and are not waived.

## 1. Frozen endpoints

File: `scripts/predmarkets/pm_us_endpoints_frozen.json`
sha256: `c3946af3b65633cd46e3ee8521ec25f2429487f650820167e5506bd0e5cba5e6`

Gateway base: `https://gateway.polymarket.us` (docs.polymarket.us, production server). Docs were re-read on 2026-12-06 (no Firecrawl). Paths this logger calls:

- GET `https://gateway.polymarket.us/v1/markets` with `categories=crypto`, `closed=false` on a snapshot poll (`closed=true` may be used only on a settle pass to look up a previously logged market that has since closed), `limit=100`, `offset=0, 100, 200, …` until a short page.
- GET `https://gateway.polymarket.us/v1/markets/{slug}/book` (no query params). Best bid and size are the highest `bids[].px` / `bids[].qty`; best ask and size are the lowest `offers[].px` / `offers[].qty`.
- GET `https://gateway.polymarket.us/v1/markets/{slug}/settlement` (no query params), only in a separate `--settle` pass, and only when the market's settlement instant T is at least 45 minutes in the past.

Documented public GETs that this logger does not call, and must not be added without a later amendment: `/v1/markets/{slug}/bbo` (book already supplies the BBO and best-level sizes); `/v1/events`; `/v1/price-history` (O3: no backfill, no historical calibration).

Companion sources, not on the Polymarket US gateway: GET `https://api.kraken.com/0/public/Ticker?pair=XBTUSD` and GET `https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1`, under the existing Kraken public ticker/OHLC terms check (PASS WITH CONDITIONS).

In-scope markets are identified from Retail `assetPriceTerms` only (crypto schema: do not parse the slug to classify):

- BTC and `ASSET_CLASS_CRYPTO`, and
- UD60: `ASSET_PRICE_MARKET_TYPE_UP_DOWN` with a 60-minute horizon (documented enum `1h`, plus the spellings listed in the endpoints file if they appear), or
- ABD: `ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW` with horizon `daily`.

T is `assetPriceTerms.windowEnd` when present. RANGE, ONE_TOUCH, weekly Above/Below, non-BTC symbols, and markets with `assetPriceTerms` null are out of this prereg family. Kalshi is out (terms FAIL). Polymarket international is not called.

## 2. Logger code

File: `scripts/predmarkets/pm_us_snapshot.py`
sha256: `500afa0c45892cdefce5ccf18449dd16e724c1b672319916fbb6069585bdac71`

The script is a plain Python 3 program (stdlib only). It does keyless GETs, waits so that at most 2 requests a second are sent, caches identical URLs for 30 seconds, and on HTTP 429 waits at least 1 second and retries with exponential backoff at most 3 times. Poll-time UTC and MST are stamped when each request is made. Each raw response is sha256-hashed in `run_meta.json`. There is no price-history call, no Kalshi call, and no Polymarket-international call.

Commands:

- `--dry-run` writes under `forward/predmarkets/dry-run-not-counted/<stamp>/` and is excluded from scoring.
- `--poll` writes under `forward/predmarkets/pre-clock-not-counted/<stamp>/` until the clock is started.
- `--settle` reads previously logged slugs and, only if T is at least 45 minutes in the past, GETs the settlement path into `settlement.jsonl`.
- `--counted` is refused unless `scripts/predmarkets/CLOCK-STARTED` exists. This filing does not create that file.

Each snapshot row includes the parent prereg fields that can be filled at poll time (slug, T, strike or price-to-beat, best bid/ask and sizes, mid, spread, market state, Kraken XBTUSD bid/ask/last with its timestamp, the last 720 one-minute OHLC closes' count and the OHLC response sha, and the book-response sha). It also labels whether the poll fell inside a prereg window (UD60 T−55m/T−30m/T−10m ±60 s; ABD T−6h/T−1h ±120 s). A poll outside those tolerances is recorded at poll time and is not backfilled.

## 3. Operator

Who: the Crypto Researcher.

When: at Lead Brain's standing 8:00 AM, 1:00 PM, and 7:00 PM America/Denver check-ins, and at other times only if Lead Brain asks. The command is:

`python3 <brain-root>/scripts/predmarkets/pm_us_snapshot.py --poll`

and, on the same check-in, `--settle` as well once prior snapshot rows exist (`--poll --settle`).

This is not a scheduled job. This filing does not edit the crontab or any existing `ops/` script.

Window fit, stated descriptively: when ABD expiry T is 5:00 PM ET, that is 3:00 PM MST (in this December window, EST = UTC−5, MST = UTC−7). The prereg ABD snapshots are then 9:00 AM MST (T−6h) and 2:00 PM MST (T−1h), each ±120 s. The 8:00 AM / 1:00 PM / 7:00 PM MST check-ins do not fall inside those tolerances, and they also do not systematically fall inside the UD60 ±60 s tolerances. Check-in rows are poll-time snapshots. Under the parent prereg, a snapshot outside its tolerance is MISSING for scoring, with no substitution. A later Technician-owned scheduler would be needed to hit the windows if the clock is ever started; that scheduler is not built here, and the clock is not started here.

## 4. Dry run, not counted

Directory: `forward/predmarkets/dry-run-not-counted/2026-12-06T1721MST`
Label: "dry run, not counted". Excluded from scoring. Not day 1 of the paper clock.

- `snapshot.jsonl` sha256 `ff93d5145b844b2508f6ba914b29f19e2e7c9a61f06b9cf31384ae5a2220e9bb` (100 lines)
- `run_meta.json` sha256 `310589ff6f5031eda083c658731b74d4295cdae482061ed3965c1c618c66ebc5`
- `SUMMARY.md` sha256 `376f2650869febc5b8bc67ae542db899a538a4a6eeb0407ee955aa366757119b`

The dry run used the frozen script (sha256 500afa0c…) and the frozen endpoints file (sha256 c3946af3…). It ran from 2026-12-06 17:21:13 MST to 17:22:10 MST. The locked filter file did not yet exist, so `meets_log_filter` is unset on those rows. A later note, `FILTER-APPLIED-AFTER-LOCK.md`, applies the locked rule to the already-filed jsonl and does not rewrite it.

Observed in this dry run:

- 1185 open crypto markets were listed (12 pages of `limit=100`; last page 85). 0 HTTP errors on list, book, or Kraken calls (114 gateway-or-companion calls, 0 non-200). Price-history was not called.
- In-scope: ABD 100 (BTC, `ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW`, horizon `daily`, expiry 2026-12-07 22:00:00 UTC = 5:00 PM ET / 3:00 PM MST). UD60: 0. One BTC Up/Down market was listed with horizon `1d` and is out of this family. If UD60 is still unlisted when a later amendment starts the clock, that family is "INSUFFICIENT (unproven)" under parent section 1.
- Of the 100 ABD books: 97 two-sided, 3 one-sided (no offer). Book HTTP errors: 0.
- Spreads on the 97 two-sided books: 0.01 on 61, 0.02 on 31, 0.03 on 5 (min 0.01, median 0.01, p75 0.02, p90 0.02, max 0.03).
- Best-level sizes: 47 books had best-bid size ≥ 100; 38 had best-ask size ≥ 100; 10 had both ≥ 100. Among two-sided books the median best-ask size was 0.1.
- No row fell inside a prereg snapshot window (the next ABD T is 2026-12-07 15:00 MST; the nearest named horizon was T−6h, 56326 seconds away).
- Kraken XBTUSD ticker and 720 one-minute OHLC closes were recorded with no ticker/OHLC error.
- `--settle` was not exercised on this run: no previously logged market had a T at least 45 minutes in the past (the listed ABD ladder's T is still in the future). The settle path is implemented in the frozen code.

## 5. Locked cap / floor

File: `scripts/predmarkets/pm_us_log_filter_frozen.json`
sha256: `91e42698a2665030bf6f9bde1c579a2570845abf6946b2a2195723cd7ace52a7`

Rule: a listed in-scope market is logged as meeting the filter when the best bid size and the best ask size, each taken from the best level of `/v1/markets/{slug}/book`, are both present and each is at least 100. No spread cap is locked.

Justification, from the dry run and from already-frozen figures only: 100 is the parent prereg's paper lot L and its paper-entry size condition, and is the figure O3 required on both sides of a T1 unit. In this dry run, two-sided spreads were all 0.01–0.03, so a spread cap at or above the observed maximum would not have removed thin books. Median best-ask size on two-sided books was 0.1. The volume floor would have been met by 10 of the 100 in-scope ABD books (90 would not). The parent ABD mid filter of 0.05–0.95 is left in section 4 and is not restated as a log cap; of those 10 books, 5 also had mid in [0.05, 0.95] inclusive.

The logger records every in-scope market it sees and, once the filter file is present, marks `meets_log_filter`. Counted scoring, if a later amendment starts the clock, uses only rows that meet this filter and also fall inside the prereg snapshot tolerances. This amendment does not start that clock.

## 6. Conditions carried forward

All six of Lead Brain's gateway conditions remain in force: personal non-commercial research only; keyless GETs to documented public endpoints only; at most 2 requests a second with identical responses cached for 30 seconds or more; back off on 429; private brain storage only, with no redistribution, no published index and no settlement use; no account, no app, no sign-in and no orders.

Poll-time timestamps only. No backfill. Settlement only in a separate pass at least 45 minutes after T. Kalshi: no data without Kalshi's written permission. Polymarket international: background only.

Stored snapshots are private personal research logs only.

## 7. Frozen files

The parent prereg and the 00:08 and 00:16 amendments are not edited. After hash time this amendment is chmod 444, as are the endpoints file, the logger script, and the log-filter file.

No logger is started as a counted series by this amendment. No paper clock is started.
