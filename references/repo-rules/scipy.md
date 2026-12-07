# SciPy

Scientific computing. The team uses `scipy.stats` in backtest stats (normal quantiles, skew, kurtosis, t-tests).

- **Version checked:** 1.18.1 (installed on the box). Repo: https://github.com/scipy/scipy. Current hosted reference: https://docs.scipy.org/doc/scipy/reference/ (the versioned URL `.../scipy-1.18.1/...` returned 404 on 2026-12-06). Signatures below are from the installed 1.18.1 official docstrings. Date: 2026-12-06.
- **Install:** Official page https://scipy.org/install/: `python -m pip install scipy`, or `conda install scipy` / `mamba install scipy`.

**Calls the team actually uses** (1.18.1 docstrings):

- `scipy.stats.norm.ppf(x, loc=0, scale=1)` and `scipy.stats.norm.cdf(x, loc=0, scale=1)` (and `sf`). `loc`/`scale` are the usual SciPy frozen-shape defaults; confirm on the current `scipy.stats.norm` page if you pass others.
- `scipy.stats.skew(a, axis=0, bias=True, nan_policy='propagate', *, keepdims=False)`
- `scipy.stats.kurtosis(a, axis=0, fisher=True, bias=True, nan_policy='propagate', *, keepdims=False)` — `fisher=True` is excess kurtosis (normal → 0). The `fisher` default is from the 1.18.1 docstring.
- `scipy.stats.t.sf(x, df, loc=0, scale=1)`
- `scipy.stats.ttest_1samp` / `ttest_ind` — use the 1.18.1 docstring / current reference; do not invent `alternative=` or nan-policy defaults.

**Gotchas:** `nan_policy` defaults to `'propagate'`. Skew/kurtosis `bias=True` is the default (biased estimator). Do not treat SciPy t-test p-values as live trading signals.

**Don't guess** argument defaults — read the installed docstring or the current reference page.
