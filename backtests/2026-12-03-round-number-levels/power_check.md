# Planted-effect power check (written before real holdout results)

powered=True

```json
{
 "powered": true,
 "families": {
  "primary": {
   "holdout_round": {
    "touches": 14795,
    "bounces": 11303,
    "breaks": 3491,
    "bounce_rate": 0.7639743156471781,
    "break_rate": 0.235958093950659
   },
   "holdout_placebo": {
    "touches": 22928,
    "bounces": 13213,
    "breaks": 9714,
    "bounce_rate": 0.5762822749476623,
    "break_rate": 0.42367411025819957
   },
   "holdout_p": 0.0004997501249375312,
   "holdout_diff": 0.18769204069951584,
   "train_p": 0.0004997501249375312,
   "train_diff": 0.20755373835985702
  },
  "coarse": {
   "holdout_round": {
    "touches": 2828,
    "bounces": 2156,
    "breaks": 672,
    "bounce_rate": 0.7623762376237624,
    "break_rate": 0.2376237623762376
   },
   "holdout_placebo": {
    "touches": 7522,
    "bounces": 4687,
    "breaks": 2835,
    "bounce_rate": 0.6231055570327041,
    "break_rate": 0.3768944429672959
   },
   "holdout_p": 0.0004997501249375312,
   "holdout_diff": 0.1392706805910583,
   "train_p": 0.0004997501249375312,
   "train_diff": 0.1388571706996109
  }
 },
 "note": "Synthetic 5-year hourly random walk with 80% planted support bounces at BTC 1000 / ETH 100. Same bounce and permutation code."
}
```
