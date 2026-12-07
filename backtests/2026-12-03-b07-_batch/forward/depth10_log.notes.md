# Sidecar notes for `depth10_log.csv`

Moved out of the CSV on 2026-12-04 12:54:04 MST so parsers can read the file without `comment='#'`.
The '#' lines below are copied verbatim and were not edited.
Original copied to `depth10_log.csv.bak-20261204-notes` before the CSV was rewritten.
The spread and depth loggers append data rows only; they were not restarted.

- Pre-move sha256 of `depth10_log.csv` (same as the backup): `58cf69158d2f26a589f0d7213b7376b18f23d9ff4a6dccf0c3fabf71ba6ea17c`
- sha256 of `depth10_log.csv.bak-20261204-notes`: `58cf69158d2f26a589f0d7213b7376b18f23d9ff4a6dccf0c3fabf71ba6ea17c`
- Post-move sha256 of `depth10_log.csv`: `87c792681bc0cb5ed72c5aa10dbf0e8942817e64252d967565be20742e04c8eb`
- Pre-move size: 26520 bytes. Post-move size: 25023 bytes.
- '#' lines moved: 2.
- '#' lines remaining in the CSV after the move: 0.

## Disclosures (verbatim)

```
# GAP_DISCLOSURE 2026-12-04 08:11:26 MST: last data row 2026-12-04 07:16:02 UTC (00:16:02 MST), next data row 2026-12-04 14:42:32 UTC (07:42:32 MST), gap 26790 s (7.442 h). Not filled. Also a 649 s gap 07:48:07–07:58:56 MST. Same box-wide stall as spread_log and quotes.
# CORRECTION 2026-12-04 11:07:53 MST: high-frequency quote/trade logs show the first stall began at 00:10:42 MST, not 00:16. Measured (recv/ts_utc, America/Denver): kraken quotes last pre-hole row 00:10:41.897 MST, next 00:16:03.216 MST, gap 321.319 s; then 12 s of data until 00:16:15.942 MST; then the long hole to 02:56:13.244 MST (9597.3 s). kraken trades: last pre-hole 00:10:42.081 MST, next 00:16:03.216 MST, gap 321.135 s; data through 00:16:15.603; long hole 9633.0 s to 02:56:48.580. coinbase quotes: last pre-hole 00:10:42.247 MST, next 00:16:03.222 MST, gap 320.975 s; data through 00:16:15.990; long hole 9597.3 s. coinbase trades: last pre-hole 00:10:42.156 MST, next 00:16:03.223 MST, gap 321.066 s. binanceus quotes: last pre-hole 00:10:41.897 MST, next 00:16:03.260 MST, gap 321.363 s. Earlier disclosure lines that used 00:16 as the freeze start are incomplete; they marked the start of the long hole and the fleet run, after a 5-minute first hole and ~12 s of data. Earlier lines were not edited. Not filled. For this 5-minute REST log, there is no row at 00:10:42; last row before the 00:16:02 snapshot was 00:07:41 MST; the 501 s gap 00:07:41–00:16:02 contains the 00:10:42–00:16:03 quote-log hole.
```
