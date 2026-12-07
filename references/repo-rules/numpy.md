# NumPy

Array library for numerical work. The team uses it in most backtests (arrays, nans, random, stats helpers).

- **Version checked:** 2.5.5 (installed on the box). Official docs: [NumPy v2.5](https://numpy.org/doc/2.5/). Repo: https://github.com/numpy/numpy. Date: 2026-12-06.
- **Install:** Official page https://numpy.org/install/: `pip install numpy`, or `conda install numpy` in an environment. `uv pip install numpy` is also listed.

**Calls the team actually uses** (signatures from the v2.5 docs / 2.5.5 docstrings):

- `numpy.array(object, dtype=None, *, copy=True, order='K', subok=False, ndmin=0, ndmax=0, like=None)`
- `numpy.where(condition, [x, y, ]/)` — with only `condition`, this is a shorthand for `np.asarray(condition).nonzero()`; docs prefer `nonzero` for subclasses.
- `numpy.full(shape, fill_value, dtype=None, order='C', *, device=None, like=None)`
- `numpy.arange([start,] stop[, step,], dtype=None, *, device=None, like=None)` — half-open `[start, stop)`. Docs warn that a non-integer step (e.g. 0.1) is often better done with `linspace`.
- `numpy.zeros(shape, dtype=None, order='C', *, device=None, like=None)` — default dtype is `float64`.
- `numpy.asarray(a, dtype=None, order=None, *, device=None, copy=None, like=None)`

**Gotchas:** `np.nan` comparisons are never equal; use `numpy.isnan`. `arange` with floats can be one element off. `device` (added in 2.0) must be `"cpu"` if passed. `ndmax` is new in 2.4.0.

**Don't guess** the signature or dtype/order defaults — read the v2.5 page for the function you are calling.
