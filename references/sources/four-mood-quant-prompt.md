# Four-mood "quant prompt" picture

- **Original source unknown.** The Owner cannot find the post or article it came from. He treats it as an interesting idea, shared December 4, 2026.
- **When the Owner shared it:** December 4, 2026, 6:33 PM MST (America/Denver), with Lead Brain (CFO). The Owner approved a backtest two minutes later, at 6:35 PM MST.
- **The picture itself was not saved.** We looked in Lead Brain's chat around 6:30–6:36 PM MST and in the crypto folder. The transcript of that message has only the Owner's words ("The claim here in this photo is that this prompt turns Claude, trading bot, into something that reads the markets like quant"). No image file was stored in Lead Brain's attachments at that time, and no copy turned up in the brain. If the Owner still has the photo, we can drop it in this folder later as `four-mood-quant-prompt.<ext>`.

## What the prompt said, as we recorded it

This is **not** an OCR of the photo. It is the version written down that evening on the strategy page, in Lead Brain's reply, and in the later pre-registration.

The claim in the photo, in the Owner's words, was that the prompt turns a Claude trading bot into something that "reads the markets like a quant."

Lead Brain's read of the picture (6:33 PM MST): it is a prompt for how to build and check a bot, not a secret edge. The "exam" in it is close to our own gate: beat buy-and-hold after costs, survive double fees, beat 1,000 random strategies, and keep working on data it was not tuned on. It also has a plain-code kill switch (not the AI) after a 15% drop or 3 losses in a row, and it waits for 30 days of paper trading plus a typed "go live" before any real money.

The idea we are testing is the four moods, using only earlier data:

- **Calm:** low jumpiness and a clear trend — follow the trend with a trailing stop.
- **Ranging:** low jumpiness, no trend — trade the edges of the range with tight stops.
- **Nervous:** jumpiness rising fast — half size, wider stops, fewer entries.
- **Free fall:** a sharp drop, with jumpiness in its top 10% — no new trades, exits only.
- If the signs disagree, the label is "unknown" and nothing new is opened. The label only changes after 3 bars agree.

Kill switch, as written into the test: 15% drop from the peak, 3% daily loss, 3 losses in a row, at most 3 open trades, and data no more than 2 bars old.

## Related pages

- [strategies/four-mood-regime.md](../../strategies/four-mood-regime.md)
- [backtests/2026-12-04-four-mood/PREREG.md](../../backtests/2026-12-04-four-mood/PREREG.md)
- [FINDINGS: moods](../../FINDINGS.md#market-moods--regime-switching)
- [SOURCES.md, moods section](../SOURCES.md#6-mood-and-regime-four-mood-quant-prompt)
