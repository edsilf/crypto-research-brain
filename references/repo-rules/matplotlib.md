# Matplotlib

Plotting. The team builds result and regime charts, then saves PNGs.

- **Version checked:** 3.11.2 (installed on the box). Docs: [Matplotlib 3.11.2](https://matplotlib.org/3.11.2/). Repo: https://github.com/matplotlib/matplotlib. Date: 2026-12-06.
- **Install:** Official install docs (v3.11.2 source): `python -m pip install -U matplotlib`. Also `conda install matplotlib` or `conda install -c conda-forge matplotlib`. Non-interactive backends Agg, ps, pdf, and svg work out of the box.

**Calls the team actually uses** (3.11.2 docs / installed docstrings):

- `matplotlib.use(backend, *, force=True)` — call this before creating figures when you need a non-interactive backend. Official non-interactive names include `agg`, `cairo`, `pdf`, `pgf`, `ps`, `svg`, `template`. `force=True` raises `ImportError` if the backend cannot be set up.
- `matplotlib.pyplot.subplots(nrows=1, ncols=1, *, sharex=False, sharey=False, squeeze=True, width_ratios=None, height_ratios=None, subplot_kw=None, gridspec_kw=None, **fig_kw) -> (fig, ax)`
- `Figure.savefig(fname, *, transparent=None, dpi='figure', format=None, metadata=None, bbox_inches=None, pad_inches=0.1, facecolor='auto', edgecolor='auto', backend=None, **kwargs)`
- `matplotlib.pyplot.close(fig=None)` — `fig` may be `None` (current), a `Figure`, an int, a name, or `'all'`. Docs: after `savefig()` without `show()`, you must `close()` to free memory.

**Gotchas:** A 1×1 `subplots()` returns a single Axes, not a 1×1 array, unless `squeeze=False`. Headless box runs should use a non-interactive backend such as `agg`.

**Don't guess** backend names or `savefig` keywords — use the 3.11.2 pages.
