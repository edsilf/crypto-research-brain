# Pre-registration: pilot test of the Fractal Wave / D. Winter "harmonic coherence" rule on crypto
Written 2026-12-03 21:52 MST by Backup Crypto Researcher, BEFORE running any statistic. Data: Coinbase daily candles already downloaded by batch 04 (read-only copy of ../batch-04-phi-test/data/*_1d.csv; not modified).

Rule (mechanical reading of the vendor's own description: 200-day window, FFT power spectrum, act only when dominant harmonics exceed a power threshold, extrapolate harmonics in phase, exit time known at entry = half the dominant cycle):
1. At each day t (close), window = last 200 daily closes. x = log close, remove linear trend, Hann taper, rFFT.
2. Band: periods 10-100 days. Coherence share S = power in top-3 bins / total power in band.
3. Flag if S >= q, where q = 80th percentile of S over the TRAIN period of that asset (no return information used).
4. Forecast: sum of the top-3 harmonics (amplitude, phase from the FFT of the un-tapered detrended window) extrapolated forward. Dominant period P = period of top bin. Horizon H = round(P/2), clipped to [5, 50] days. Direction = sign(f(t+H) - f(t)).
5. Trade: enter at close t in forecast direction (long or short), exit at close t+H. No overlap: next signal only after exit.
6. Costs 0.70% round trip (same base case as batch 04); also 0 and 1.30%.
7. Split: first 70% of each asset's days = train, last 30% = holdout (by trade entry date). Nothing is tuned on returns.
8. Placebo A: same trades, random direction, 2000 draws -> one-sided p for mean gross return.
9. Phi variant: flag instead when ratio of the top-2 peak periods is within +/-3% of 1.618; placebo = same rule for 50 target ratios evenly spaced in [1.30, 2.00] excluding [1.57, 1.67]; compare hit rate of phi target vs distribution of placebo targets.
10. Descriptive: directional hit rate of the forecast on all days (overlapping) for flagged vs unflagged days.
Success (frozen): pooled holdout (BTC+ETH+SOL) mean net return > 0 at 0.70% cost AND placebo-A p < 0.05 AND n >= 30. Otherwise "no edge found in pilot". This is a pilot, not a Backtester-grade test (single parameter set, daily only, small n expected).

## Deviation 1 (added 21:56 MST after the first run, before looking at any phi-variant return statistic)
The phi variant as written never triggered (phi_n = 0 on all assets). Reason: with a 200-day FFT, the band 10-100 days covers only bins k = 2..20, and the top-2 bins are usually adjacent (Hann leakage), so the "ratio" is an integer ratio such as 3/2 (most common on BTC: 2,232 of 3,956 days), 2/1, 4/3, 5/2. 5/3 = 1.667 sits just outside the +/-3% phi window. Fix (v2): take the two largest LOCAL MAXIMA of the band power spectrum that are not adjacent bins, refine each peak frequency by parabolic interpolation on log power, and use the ratio of their interpolated periods. Placebo targets unchanged. The main harmonic-coherence trade rule is unchanged.
