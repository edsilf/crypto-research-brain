# Standard usage report

Use this format whenever the owner asks how much of the weekly usage limit is used.

1. **Percent used and left, and the reset time.** Give exact figures, such as "83.3% used, 16.7% left, resets Wednesday 7:04 PM local time". Always show the reset in the owner's local time zone.
2. **A pie chart of the whole weekly limit.** Use one "Left" slice, plus one slice per seat (Lead Brain, Backtester, Researcher, Overseer, Technician, CEO, other bots). Each seat's slice is its share of the whole limit, not its share of what has been used:
   `slice = seat's share of usage x percent used`, and `Left = 100 - percent used`.
   All slices together add up to 100.
3. **One line on extra credits.** Give the extra-credit balance, or what happens at 100% (for example, "no extra credits, so all bots stop at 100% until the reset"), with a short plain explanation.

Keep the wording plain. Read the numbers from the platform's usage report and never estimate them.

## Chart script

`python3 usage_pie.py <percent_used> "Seat=share%" ...` prints the Mermaid pie. Example, with made-up numbers:

```
python3 usage_pie.py 60 "Backtester=40" "Researcher=25" "Lead Brain=15" "CEO=10" "Overseer=10"
```

Pair it with `brain_share.py`, which records the brain's share against everyone else's and works out how long 0 to 100% would take for the brain alone.

## Reporting protocol
"Give ready-to-use results, and when there are several options, compare them and recommend the best one." In a usage or pacing report, that means giving the numbers ready to act on (the needed speed and rounds per day). When several presets or plans fit, compare them side by side and name the one that fits the week best, with a short reason.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
