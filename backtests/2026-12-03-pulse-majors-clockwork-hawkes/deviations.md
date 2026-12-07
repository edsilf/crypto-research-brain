# Deviations / clarifications (plan unchanged)
1. A weak ridge penalty 1e-3 × Σ(a_b − mean(a))² on the 60 minute-of-hour log-baselines is added to the likelihood for numerical stability (4-hour windows give each bin only ~4 minutes of data); the plan said plain ML. Applied identically to the Hawkes and the Poisson comparator.
2. Session dummies are relative to the 00-08 session; windows spanning a session boundary use the dummy of each minute's session.
3. An engine crash-test on a single day (2026-11-20, ETH only) was run before the real run to debug code; its output was deleted and not used.
4. Hawkes bounds: alpha/beta branching in [~0, 0.999]; beta in [0.01, 200]/s; windows where the fit sits at the bound are counted in 'share at 0.99+ bound'.
