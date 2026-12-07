# Numba

JIT compiler for numeric Python. The team uses it in the low-fee scalping engine kernels.

- **Version checked:** 0.68.1 (installed on the box). Docs in the clone: `docs/source/user/jit.rst`. Repo: https://github.com/numba/numba. Hosted docs: https://numba.readthedocs.io/. Date: 2026-12-06.
- **Install:** Official installing guide: `pip install numba` or `conda install numba` (numba docs `user/installing.rst` and `user/5minguide.rst`).

**Calls the team actually uses** (user JIT docs, checked 2026-12-06):

- `numba.njit` / `numba.njit(...)` — the 0.68.1 docstring calls `njit` a legacy decorator equivalent to the preferred `jit()` API; read the `jit` page for the full argument list.
- `@jit` is documented as the same as `@jit(nopython=True)` or `@njit` since Numba 0.59.
- Useful `jit` flags documented in the user guide: `nogil=True` (releases the GIL in nopython mode; usual thread-safety rules apply), `cache=True` (file cache).

**Gotchas:** Cache files are deserialized with pickle; a malicious cache can run code, so the cache directory must be trusted. Cache invalidation can miss changes in functions defined in another file. Object mode is a different path; do not assume every Python feature compiles. This is for speeding research kernels, not for placing live orders.

**Don't guess** supported types or compiler flags — if a kernel fails to compile, read the JIT docs and the error, and do not silently fall back to object mode without saying so.
