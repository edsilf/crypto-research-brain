# Proposed SOURCES.md text for FC AMENDMENTS FC-1 and FC-2 (for Brain Architect; the Backtester did not edit SOURCES.md)

Written 2026-12-05 01:22 MST by the Crypto Backtester executor. SOURCES.md is add-only and Brain Architect's. Proposed: append the block below at the end of
<brain-root>/references/SOURCES.md (current sha 79686fbe5fad37a9a22354aa7ac9177d7377d8746a24d25dffea642b3c1ce91f, 291 lines).
After it is added, fill each amendment's sec 0b cell with: "references/SOURCES.md lines <first>-<last>, file sha256 <sha after the edit>" and run
bash prereg/lock_fc_amend.sh (it refuses while either cell says MISSING, or if anything outside sec 0b differs from the frozen drafts).

----- begin proposed text -----

### §9 update — 2026-12-05 <time added> MST: Binance data admitted (the 00:58 MST rule change) and FUNDING-CARRY widened (the Owner, Lead Brain chat, 00:57–00:58 MST)
**Binance data, data only (the 00:58 MST rule change).** The Owner, 2026-12-05 00:58 MST, answering whether the Backtester should use global Binance funding-rate history as data only for the funding test: "Yes, use it as data only." Then at 00:58:22 MST: "Yeah, go ahead and use Binance for data whenever you need to." So Binance data (global and US) may be used for any research, as data only, with no trading. The terms check and this sources-first rule still apply, and Binance files keep their own MANIFEST.
- **Source:** Binance Vision public archive, [data.binance.vision](https://data.binance.vision/), with its [Vision Dataset Terms v1.0 (Aug 26, 2026)](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). The data are CC BY-NC-SA 4.0; 4.1 lists "algorithmic historical backtesting for purely personal non-production research" as a permitted use; 4.2 bars "live proprietary trading execution"; attribute "Binance Vision". The futures API host fapi.binance.com returns HTTP 451 to this box and was not used. The Binance Terms of Use text was not captured (empty 202 response). Facts and snapshots: [TERMS-FC-AMENDMENTS-2026-12-05.md](../terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md).
- **Amendment:** [AMENDMENT-FC-1](AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md) (frozen draft sha256 fcce7423…288b).

**FUNDING-CARRY widened (more history, more coins).** The Owner, 2026-12-05 00:57 MST: widen FUNDING-CARRY with more history and more coins before anything runs; "this widens the data, not the design." The entry rules (FC-SIGN, FC-BE30, FC-BE15) are unchanged.
- **More history:** Binance Vision USDT-M funding and klines from 2020-01 (BTC, ETH and the point-in-time universe). BitMEX (about 2016 onward) is **not measured**: its API returns 403 to this box, its ToS forbids circumvention and automated extraction, and the exchange stopped trading on 23 Sep 2026. Deribit (inverse contract, from 2019-04-30; terms text not captured), the pre-2022 OKX archive (one isolated month) and Bitfinex (minute snapshots only; terms URLs 404) are not used.
- **More coins:** each month (the 1st, 00:00 UTC), the top 25 Binance USDT perps by trailing 30-day quote volume, counting only perps with full 30-day history and a matching Binance spot pair, and excluding stablecoins. Not today's list. Survivorship tag kept. Open interest is not used (its archive starts 2021-12).
- **Testing:** 9 new variants (BTC-BN, ETH-BN, TOP25-BN × 3 rules), so FUNDING-CARRY Holm m = 21 and the set-wide DSR trial count = 323. Effective N (overlap clusters, entry weeks, cross-coin design effect, Newey–West t) is reported for every variant. Backtest only, train first and then holdout, with O3 and Lead Brain clearance rows after the new CODE LOCK.
- **Amendment:** [AMENDMENT-FC-2](AMENDMENT-FC-2-2026-12-05-WIDEN.md) (frozen draft sha256 64047019…8df9).

----- end proposed text -----
