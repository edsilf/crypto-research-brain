# tqdm

Progress bars for loops. Used in `backtests/_shared/melt_feat_gen_reference.py`.

- **Version checked:** 4.70.1 (clone tag `v4.70.1` / PyPI on 2026-12-06; not installed in the box system Python). Repo: https://github.com/tqdm/tqdm. Date: 2026-12-06.
- **Install:** `pip install tqdm` (README).

**Calls the team actually uses** (README and `tqdm/std.py` in 4.70.1):

- `from tqdm import tqdm`
- `tqdm(iterable)` — wrap any iterable: `for token_tx_file in tqdm(tx_file_list): ...`
- `trange(N)` is documented as a shortcut for `tqdm(range(N))`.
- Constructor (from `tqdm.tqdm.__init__` in 4.70.1 source): `tqdm(iterable=None, desc=None, total=None, leave=True, file=None, ncols=None, mininterval=0.1, maxinterval=10.0, miniters=None, ascii=None, disable=False, unit='it', unit_scale=False, dynamic_ncols=False, smoothing=0.3, bar_format=None, initial=0, position=None, postfix=None, unit_divisor=1000, write_bytes=False, lock_args=None, nrows=None, colour=None, delay=0.0, gui=False, **kwargs)`

**Gotchas:** If the iterable has no length, pass `total=` or the bar has no percentage. Set `disable=True` to turn the bar off (for logs). This is a UI helper, not a data or trading API.

**Don't guess** constructor flags — use the README or the 4.70.1 `__init__` list above.
