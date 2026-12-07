# GAP_DISCLOSURE 2026-12-04 08:11:26 MST

This file had not been created yet. live_event_check.py writes here only after scoring (NFP 11:05 MST today, CPI 2026-12-10). No rows are missing from a started live_log; the 60s loop would have been frozen 00:16–07:48 MST with the rest of the box. Not filled.

## NFP 2026-12-04T13:30:00+00:00 (scored 2026-12-04T18:05:18.183572+00:00)
```json
{
 "event": "NFP",
 "t_utc": "2026-12-04T13:30:00+00:00",
 "scored_at": "2026-12-04T18:05:18.183572+00:00",
 "fed_url": null,
 "time_et_used": null,
 "footnote": null,
 "assets": {
  "BTC": {
   "event": {
    "ret5": 0.008425122245683037,
    "ret30": -0.003100913048758369,
    "ret60": -0.00419793417449843,
    "ret_5_240": -0.037196843691342796,
    "vol60": 1755.2525621099999,
    "hl60": 0.0031908598208980534,
    "minutes_present": 60
   },
   "control_means": {
    "abs5": 0.003516100314916809,
    "abs30": 0.003178293044020536,
    "abs60": 0.00412647062000035,
    "vol60": 738.41171682,
    "hl60": 0.0012749965844948339
   },
   "control_windows": [
    "2026-11-27T13:30:00+00:00",
    "2026-11-20T13:30:00+00:00",
    "2026-11-13T13:30:00+00:00",
    "2026-10-30T13:30:00+00:00"
   ],
   "V_hit": false,
   "R_hit": true
  },
  "ETH": {
   "event": {
    "ret5": 0.008243500317057784,
    "ret30": 8.877615726077259e-05,
    "ret60": 0.004984147114774906,
    "ret_5_240": -0.024849056603773567,
    "vol60": 15224.91039709,
    "hl60": 0.0025485994260223003,
    "minutes_present": 60
   },
   "control_means": {
    "abs5": 0.0038509865846562963,
    "abs30": 0.005625079846698633,
    "abs60": 0.005551269411939508,
    "vol60": 10932.187496837501,
    "hl60": 0.0015962752765968993
   },
   "control_windows": [
    "2026-11-27T13:30:00+00:00",
    "2026-11-20T13:30:00+00:00",
    "2026-11-13T13:30:00+00:00",
    "2026-10-30T13:30:00+00:00"
   ],
   "V_hit": false,
   "R_hit": true
  }
 }
}
```

## GAP_DISCLOSURE_CORRECTION 2026-12-04 11:07:53 MST

CORRECTION 2026-12-04 11:07:53 MST: high-frequency quote/trade logs show the first stall began at 00:10:42 MST, not 00:16. Measured (recv/ts_utc, America/Denver): kraken quotes last pre-hole row 00:10:41.897 MST, next 00:16:03.216 MST, gap 321.319 s; then 12 s of data until 00:16:15.942 MST; then the long hole to 02:56:13.244 MST (9597.3 s). kraken trades: last pre-hole 00:10:42.081 MST, next 00:16:03.216 MST, gap 321.135 s; data through 00:16:15.603; long hole 9633.0 s to 02:56:48.580. coinbase quotes: last pre-hole 00:10:42.247 MST, next 00:16:03.222 MST, gap 320.975 s; data through 00:16:15.990; long hole 9597.3 s. coinbase trades: last pre-hole 00:10:42.156 MST, next 00:16:03.223 MST, gap 321.066 s. binanceus quotes: last pre-hole 00:10:41.897 MST, next 00:16:03.260 MST, gap 321.363 s. Earlier disclosure lines that used 00:16 as the freeze start are incomplete; they marked the start of the long hole and the fleet run, after a 5-minute first hole and ~12 s of data. Earlier lines were not edited. Not filled.
