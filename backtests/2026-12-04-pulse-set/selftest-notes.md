# Self-test notes (synthetic data only)
Frozen full run: selftest-results.json, 53 of 55 PASS, 200 control draws per control, 1,065 s (logs/selftest-full.log). The two failures are left as recorded; the harness was not re-tuned after the full run.
1. "planted effect detected [DV-4h]" FAILED on its mean > 0 sub-criterion only. The three controls did detect the planted rebound (C1, C2, C3 p = 0.0050 each, the floor at 200 draws). The PASS/FAIL-row mean was -0.0009614749527139126 (n 272) and the gross-row mean was +0.0017125840649859139. The planted rebound was smaller than the 1.64% round-trip cost (diagnostic: selftest-dv4h-diagnostic.json). One harness change was made before the full run, after the quick run (40 draws): the DV planted rebound went from 16 h x 0.003 to 24 h x 0.0045 per hour, because the planted -4.8% bar widens ATR14. It was disclosed in the code comment and not changed again.
2. "null does NOT pass G5 [TK-4h]" FAILED on seed 11 (C1 0.0498, C2 0.0498, C3 0.0299, mean -0.0025006891099611976). A null false-positive-rate check over 20 fresh null markets at 100 draws (selftest-fpr-TK-4h.json) gave 0 of 20 G5 passes and 0 of 20 C1 <= 0.05. The mean of (observed minus mean of the control means) was -9.344826577285914e-05 (sd 0.0002494368516216977), so no positive bias showed. The seed-11 result reads as a chance borderline event for one seed.
All other 53 checks passed:
- guard: 9 log cases, driver refusal, holdout lock;
- Holm m=8 and reserved slots, zero trades giving p = 1, labels, the cost floor;
- taker side mapping, 1d aggregation, validity, and NOT MEASURED;
- brute-force flag equality for all 8 variants;
- no lookahead for all 8, plus fill timing;
- planted detection for 7 of 8, and null non-detection for 7 of 8.
