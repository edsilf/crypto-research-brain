GAP_DISCLOSURE 2026-12-04 08:11:26 MST
Kraken quotes 2026-12-04.csv.gz (recv ts_utc): gap 9597 s (2.666 h) 00:16:15–02:56:13 MST; gap 16901 s (4.695 h) 02:58:54–07:40:35 MST. The 14:40:35Z resume row still carried exch_ts 09:58:53Z (stale). Kraken trades: gap 9633 s 00:16:15–02:56:48 MST; gap 16943 s 02:58:53–07:41:17 MST (resume exch_ts was live 14:41:17Z). Coinbase quotes: same two holes, 9597 s and 16902 s, 00:16:15–02:56:13 and 02:58:53–07:40:35 MST. 07:35 MST is inside the second hole: these contemporaneous logs do not contain that time. Not filled. Box-wide stall.

## CORRECTION 2026-12-04 11:07:53 MST

CORRECTION 2026-12-04 11:07:53 MST: high-frequency quote/trade logs show the first stall began at 00:10:42 MST, not 00:16. Measured (recv/ts_utc, America/Denver): kraken quotes last pre-hole row 00:10:41.897 MST, next 00:16:03.216 MST, gap 321.319 s; then 12 s of data until 00:16:15.942 MST; then the long hole to 02:56:13.244 MST (9597.3 s). kraken trades: last pre-hole 00:10:42.081 MST, next 00:16:03.216 MST, gap 321.135 s; data through 00:16:15.603; long hole 9633.0 s to 02:56:48.580. coinbase quotes: last pre-hole 00:10:42.247 MST, next 00:16:03.222 MST, gap 320.975 s; data through 00:16:15.990; long hole 9597.3 s. coinbase trades: last pre-hole 00:10:42.156 MST, next 00:16:03.223 MST, gap 321.066 s. binanceus quotes: last pre-hole 00:10:41.897 MST, next 00:16:03.260 MST, gap 321.363 s. Earlier disclosure lines that used 00:16 as the freeze start are incomplete; they marked the start of the long hole and the fleet run, after a 5-minute first hole and ~12 s of data. Earlier lines were not edited. Not filled.

## 2026-12-05 addendum (Lead Technician)

No quotes from 2026-12-04 21:26:51 to 2026-12-05 14:06:54 MST (box replaced ~01:14 MST; logger venv wiped). Not backfilled; treat as missing. See ops/INCIDENTS.csv rows box_replaced and restart.
