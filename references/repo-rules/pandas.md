# pandas

Tables, CSV/Parquet I/O, and datetimes. Heavy use in backtests (`DataFrame`, `read_csv`, `read_parquet`, `to_datetime`).

- **Version checked:** 3.0.6 (installed on the box). Docs: [pandas 3.0.6](https://pandas.pydata.org/pandas-docs/version/3.0/). Repo: https://github.com/pandas-dev/pandas. Date: 2026-12-06.
- **Install:** `pip install pandas` or `conda install -c conda-forge pandas` (from the README).

**Calls the team actually uses** (pandas 3.0.6 docs / installed docstrings):

- `pandas.read_csv(filepath_or_buffer, *, sep=<no_default>, delimiter=None, header='infer', names=<no_default>, index_col=None, usecols=None, dtype=None, ... parse_dates=None, date_format=None, encoding=None, on_bad_lines='error', ...)` — many more keyword-only args; see the 3.0.6 page rather than inventing them.
- `pandas.read_parquet(path, engine='auto', columns=None, storage_options=None, dtype_backend=<no_default>, filesystem=None, filters=None, to_pandas_kwargs=None, **kwargs)` — `engine='auto'` tries pyarrow, then fastparquet.
- `pandas.to_datetime(arg, errors='raise', dayfirst=False, yearfirst=False, utc=False, format=None, exact=<no_default>, unit=None, origin='unix', cache=True)`
- `pandas.concat(objs, *, axis=0, join='outer', ignore_index=False, keys=None, levels=None, names=None, verify_integrity=False, sort=<no_default>, copy=<no_default>)`
- `pandas.DataFrame` / `pandas.Timestamp` / `pandas.Series` — use the 3.0.6 constructor pages; do not invent arguments.

**Gotchas:** `read_csv` leaves date columns as `object` unless you set `parse_dates` / `date_format`. `to_datetime(..., unit=...)` is for numeric epochs (`'s'`, `'ms'`, `'us'`, `'ns'`); mixed time zones raise unless `utc=True`. `dayfirst=True` is not strict. Parquet needs pyarrow or fastparquet installed.

**Don't guess** 3.x keyword-only signatures or timestamp units — open the 3.0.6 reference page.
