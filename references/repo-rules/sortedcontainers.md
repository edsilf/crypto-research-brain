# sortedcontainers

Pure-Python sorted list, dict, and set. The team's backup pulse logger venv installs it (`ops/restore/restore-all.sh`).

- **Version checked:** 2.4.0 (PyPI on 2026-12-06). Clone tip `3ac3586` (2024-03-01). Repo: https://github.com/grantjenks/python-sortedcontainers. Docs: http://www.grantjenks.com/docs/sortedcontainers/. Date: 2026-12-06.
- **Install:** `pip install sortedcontainers` (README).

**Calls the team needs** (2.4.0 source docstrings):

- `from sortedcontainers import SortedList, SortedDict, SortedSet`
- `SortedList(iterable=None, key=None)` — values stay sorted; they must stay comparable. Then `.add(value)`, `.update(iterable)` (methods named in the class docstring).
- `SortedDict(*args, **kwargs)` — constructor accepts the usual dict-style args; read the class docs before passing `key=`.

**Gotchas:** Ordering must not change while a value is stored (class docstring). There is no I/O, auth, or trading API here. Use it as an in-memory sorted structure for research/logging (e.g. the pulse logger), not as a substitute for a time-series database.

**Don't guess** method names (`add` vs `append`, `update` vs `extend`) — read the SortedList/SortedDict pages.
