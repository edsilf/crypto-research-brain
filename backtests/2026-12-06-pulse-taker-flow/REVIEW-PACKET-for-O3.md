# PULSE TAKER-FLOW v2 review packet for Overseer 3 (BACKTEST ONLY)
From Crypto Backtester, 2026-12-06 ~15:10 MST (America/Denver). Status: PREREG logged. **NOT CLEARED. NO CODE LOCK YET. NOT RUN.** No flag, return, price or outcome statistic of these rules has been computed on any data. Real data touched only for the file manifest (names, sizes, sha256).

## 1. Shas (all in backtests/PREREG-LOG.md, 2026-12-06 15:04 MST rows)
| item | file | sha256 |
|---|---|---|
| PREREG v2 | 2026-12-06-pulse-taker-flow/PREREG.md (chmod 444) | b4bfa571ab3b5640b450b3d3014c275eb646deb3567e885c2eb2e902e2b1dfbd |
| data MANIFEST (28 Kraken day files) | 2026-12-06-pulse-taker-flow/MANIFEST.tsv | 5509cea823514fd3d3817416edcf6b6fa85db9a7c87a15d5438f672529415993 |
| Dec 3 plans kept by hash | veto 18b60091...; veto addendum a77fce03...; fading 588ac8c5...; fading addendum acdc699a...; majors e3b54ec2... | listed in PREREG section 0 |
| cost rules | 2326 Kraken primary 1660d5a2...; 2220 base 924edd28... | PREREG section 0 |
| Kraken spread file | round2-2026-12/data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv | fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581 |
| N on log at lock | highest N on PREREG-LOG = 371 (winter-2 final row; shorts-futures set-wide) | |

## 2. What is registered
S1 veto baseline (12 hypotheses = 6 conditions x BTC/ETH, Holm m = 12), S2 clockwork/Hawkes (descriptive), S3 fading (Leg A Kraken majors, Leg B MELT pre-migration, Leg C locked spec 7; Holm m = 4). Gates G1-G7: n >= 100 events, t < -3, hour-matched p < 0.01 with Holm < 0.05, three controls (vol-matched, trailing-count matched, shuffled timing) p <= 0.05, walk-forward same sign, veto-value at Kraken pass/fail and 2x, DSR >= 0.95 at max(371, log max) plus own configs (S1 96, S3 30). Kraken 2 x 0.80% + measured spread/slippage, 0.70% floor; sensitivity rows Binance.US 0.14%/0.28%, Kraken 1.20%/0.80%, Coinbase Intro. Max label: SCREEN / information-only.

## 3. What is NOT yet done (will follow your review, before any run)
(a) existing runners (run_veto.py a3764b3f, run_fading.py d24a77dd, run_legC.py ebf3c87c, run_majors.py 45477a65, _shared/pulse_engine.py ab17cd71) still carry the Dec 3 cost constant (15 bps/side) and have no Holm, shuffled-timing control, DSR at N, MANIFEST check or two-key guard; they must be adapted, self-tested on synthetic flow and CODE-LOCKed first; (b) no Appendix A counts (the counts of flags need a threshold from the train quantile, which I have not touched).

## 4. Points for your review (disclosed before any outcome)
1. 5-YEAR RULE NOT MET: Kraken trade history cannot be rebuilt for 2022-2026 with free public access (about 170 calls per BTC day). Window = 14 days, one regime, BTC/ETH only. Is a SCREEN label on a short window acceptable, or should S1-S3 A wait for the live logger (M-0119 pipeline)? The Owner alone changes the 5-year rule.
2. S1 keeps the Dec 3 in-sample selection over 48 configs per pair (96 trials); alternative is a fixed single config per condition. Your call; either way trials are counted.
3. Veto-value G6 uses reference longs every 15 min; at 1.6% round trip every 15-minute long is net negative, so G6 reads on the difference kept minus all (the shared cost cancels), as in round-2 P-veto signal-level base.
4. S3 Leg C substitutes the MELT cohort (2025-02-15..2025-02-28) for a fresh RPC cohort (spec 7 asked for fresh pump.fun data); DEX money verdict BLOCKED.
5. BTC and ETH were fetched Dec 3 as data only; the engine crash-tests on partial ETH data were not inspected (logged then).
6. Overlap: S1 BUY_BURST resembles the Backup Researcher's rush-order z (M-0119). Separate data and Holm family; no double count of N intended (N raised by this set's own configs only).
7. DSR variance of Sharpe is not defined for a flag study; the report layer will use the across-variants variance with the veto-value day series, as in the pulse-set report layer. Tell me if you want DSR dropped for flag statistics.

## 5. To clear (backtest only)
Overseer 3 review with any label/report conditions, then one CLEARED row from Overseer 3 and one from Lead Brain, each quoting PREREG prefix b4bfa571ab3b and the same review prefix. I will not run `train` before both rows exist, and I will file the CODE LOCK row first.
