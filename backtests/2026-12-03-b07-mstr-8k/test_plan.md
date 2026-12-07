# B07 item 9: Strategy (MSTR) Monday BTC-purchase 8-Ks (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: SEC EDGAR submissions JSON for CIK 0001050446 (incl. older filing pages); each 8-K primary document fetched (User-Agent with contact, <= 5 req/s). Purchase 8-K = 8-K whose text states the company acquired/purchased bitcoin in the reported period (regex on 'acquired|purchased' within 200 chars of 'bitcoin' plus a BTC amount 'approximately [0-9,]+ bitcoins?'). Event = such an 8-K with filingDate on a Monday (US/Eastern). Coinbase BTC-USD 1h candles.
- Entry time: the first hourly open at or after max(Monday 09:00 ET, acceptanceDateTime). Windows: +1h, +24h, +72h after entry. Control: all other Mondays from the first event to the last bar, entry Monday 09:00 ET, same windows.
- Event-study stat (spec): Welch t of mean(event) - mean(control), one-sided > 0; Holm over 3 windows.
- Trading rule: long BTC at entry, exit after the window, net of PF. Primary = 24h (spec's Monday 09:00 to Tuesday 09:00 ET); 1h and 72h secondary (no fit selection). Split 70/30 by event date.
- Baselines: buy-and-hold over segment; random-entry over all Monday 09:00 ET slots; control-Monday mean.
