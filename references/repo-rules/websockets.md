# websockets

Python WebSocket client and server library. The team's backup pulse logger venv installs it (`ops/restore/restore-all.sh`).

- **Version checked:** 17.4 (PyPI on 2026-12-06). Clone default branch tip `02a8a46` (2026-12-06). Repo: https://github.com/python-websockets/websockets. Docs: https://websockets.readthedocs.io/. Date: 2026-12-06.
- **Install:** `pip install websockets` (official intro docs: https://websockets.readthedocs.io/en/stable/intro/index.html).

**Calls the pulse logger / team needs** (README examples + asyncio reference):

- Sync client (README): `from websockets.sync.client import connect` then `with connect("ws://localhost:8765") as websocket:` / `websocket.send(...)` / `message = websocket.recv()`.
- Asyncio server (README): `from websockets.asyncio.server import serve` then `server = await serve(echo, "localhost", 8765)` and `await server.serve_forever()`.
- Asyncio client is documented as `connect` in `docs/reference/asyncio/client.rst` (`websockets.asyncio.client`). Exact parameter list is in that page / the function docstring — do not invent keepalive or ping defaults.

**Gotchas:** Default implementation is asyncio; there is also a `threading` (sync) API and a trio API — do not mix them. This library does not implement exchange authentication; any private market-data stream still needs that venue's own auth, and live order streams are **off-limits without the Owner's approval**. Reconnect, ping, and close-code behavior: see the docs, not guesses.

**Don't guess** import paths (`websockets.asyncio.client` vs `websockets.sync.client` vs legacy) — copy from the current docs.
