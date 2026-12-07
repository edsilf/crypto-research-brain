# Kraken margin opening + rollover rates used for MARGIN_KRK rows (snapshot 2026-12-05 00:02 MST)
Sources: kraken.com/pro/fees (sha daafb0021bacf42b4b7e4710cf4e783fff997b90900019d5dca202319f742021) and support article 206161568 (sha 760cc87dbb84712b2bdc1784bc30238e00f74407e17f5ea51e98bee3612c7d4f, "Last updated: July 28, 2026").
Rule: MARGIN_GATE (gating) = upper end of the Pro range = 2 x the support-article rate for every coin (BTC 0.02%, all others 0.04%, per open and per 4 h). MARGIN_LO (sensitivity) = support-article rate (BTC 0.01%, others 0.02%). Charged on notional at the 1h open at or before each 4 h mark.
| coin | Pro page open / roll per 4h | support article open / roll | GATE | LO |
|---|---|---|---|---|
| BTC | 0.01%-0.02% / 0.01%-0.02% | 0.0100% / 0.0100% | 0.02% | 0.01% |
| ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, DOT, LTC | 0.02%-0.04% / 0.02%-0.04% | 0.020% / 0.020% | 0.04% | 0.02% |
| BCH, POL, UNI, ATOM, XLM, AAVE, NEAR, APT, ETC, FIL, HBAR, SHIB, PEPE, BONK, WIF, SUI, TRUMP | not listed on the Pro page | 0.020% / 0.020% | 0.04% | 0.02% |
Rates are today's; historical margin rates were not published in a form that was read, so applying them to 2022-2026 is an assumption (disclosed in PREREG-SHORT-ALLOWED sec 7).
