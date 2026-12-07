# WebFetch text capture (curl got HTTP 403; this is the fetch tool's markdown of the public page), captured 2026-12-05 ~00:26 MST
URL: https://help.coinbase.com/en/coinbase/derivatives/us-perpetual-futures-overview
Excerpts (verbatim):
- "This article addresses our US-regulated derivatives offering which is available to residents of the US, Canada, and most countries in the European Economic Area ("EEA")."
- "For US customers, derivatives balances are held with Coinbase Financial Markets (CFM), which is a CFTC registered futures commission merchant and a member of the National Futures Association."
- "Coinbase Financial Markets (CFM) offers both dated futures and perpetual futures."
- "Contracts expire after five years" / "The current contracts will expire on December 20, 2030"
- "Every hour, on the hour, funding payments are made between participants who have a position on the perpetual futures market based on the funding rate"
- "When the funding rate is positive, long position holders pay short position holders"
- "Your accumulated funding balance settles into the derivatives cash account at around 12 AM ET on weekdays."
- "Funding payment = Funding Rate * Open Position Quantity * Contract Multiplier * Futures Mark Price * -1"
- Funding rate: hourly premium TWAP of 20 three-minute (futures mark - spot mark)/spot mark/24 samples, smoothed (Premium * 0.75) + (Previous Funding Rate) * 0.25.
