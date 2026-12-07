"""Throttled, retrying GET-only HTTP client for public market data. Refuses Binance hosts and any
non-GET call except read-only Solana JSON-RPC (getAccountInfo, getTransaction, getRecentPrioritizationFees)."""
import time, json, os, random, fcntl, socket, urllib.parse, requests
from . import config

class DataError(Exception):
    pass

class Client:
    def __init__(self, logger):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "paper-fleet/1.0 (research, read-only)"
        # DNS / bare sockets are not covered by requests' timeout; cap them process-wide.
        socket.setdefaulttimeout(20)
        self.last = {}
        self.calls = {}
        self.fails = {}
        self.log = logger

    def _host(self, url):
        h = urllib.parse.urlparse(url).netloc
        hostname = h.lower().split("@")[-1].split(":")[0]
        # Exact allowlist wins (api.dexscreener.com). Website hosts containing "dexscreener" stay forbidden.
        if hostname in getattr(config, "ALLOWED_HOSTS_EXACT", set()):
            return h
        if any(f in h.lower() for f in config.FORBIDDEN_HOST_FRAGMENTS):
            raise DataError(f"forbidden host {h}")
        return h

    def _wait(self, host):
        gap = config.THROTTLE.get(host, 0.5)
        dt = time.time() - self.last.get(host, 0)
        if dt < gap:
            time.sleep(gap - dt)
        self.last[host] = time.time()

    # ---- GeckoTerminal policy (default for every call to that host) ----
    # * exponential backoff + jitter on 429 / 5xx / network errors (honours Retry-After), up to GT_TRIES attempts
    # * a box-wide flock (config.GT_LOCK_FILE) serialises GeckoTerminal calls with any other job that takes the same lock and
    #   keeps a global minimum gap between calls (the file stores the time of the last call)
    # * no GeckoTerminal request is started during minute :05 of any hour (another job owns it); the call waits until :06
    def _gt_blackout_wait(self):
        while True:
            lt = time.localtime()
            if lt.tm_min not in config.GT_BLACKOUT_MINUTES: return
            wait = 60 - lt.tm_sec + 1 + random.random()
            self.log("info", f"GeckoTerminal blackout minute :{lt.tm_min:02d}; waiting {wait:.0f}s")
            self.gt_blackout_waits = getattr(self, "gt_blackout_waits", 0) + 1
            time.sleep(wait)

    def _gt_get(self, url, params, timeout):
        host = "api.geckoterminal.com"
        err = None
        for i in range(config.GT_TRIES):
            self._gt_blackout_wait()
            os.makedirs(os.path.dirname(config.GT_LOCK_FILE), exist_ok=True)
            with open(config.GT_LOCK_FILE, "a+") as lf:
                t0 = time.time()
                while True:                                  # wait for other GeckoTerminal users (bounded)
                    try: fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB); break
                    except BlockingIOError:
                        if time.time() - t0 > 180: raise DataError("GeckoTerminal lock held by another job for >180 s")
                        time.sleep(0.5)
                self.gt_lock_wait_s = getattr(self, "gt_lock_wait_s", 0.0) + (time.time() - t0)
                lf.seek(0); txt = lf.read().strip()
                try: last = float(txt.split()[0]) if txt else 0.0
                except ValueError: last = 0.0
                gap = max(config.THROTTLE.get(host, 2.2), getattr(self, "gt_extra_gap", 0.0) + config.THROTTLE.get(host, 2.2))
                dt_ = time.time() - last
                if dt_ < gap: time.sleep(gap - dt_)
                self._gt_blackout_wait()                      # the minute may have rolled over while waiting
                self.calls[host] = self.calls.get(host, 0) + 1
                retry_after = None
                try:
                    r = self.s.get(url, params=params, timeout=timeout)
                    code = r.status_code
                except requests.RequestException as e:
                    r, code, err = None, None, str(e)
                lf.seek(0); lf.truncate(); lf.write(f"{time.time():.3f} paper-fleet pid={os.getpid()}\n"); lf.flush()
                fcntl.flock(lf, fcntl.LOCK_UN)
            if r is not None and code == 200:
                self.gt_extra_gap = max(0.0, getattr(self, "gt_extra_gap", 0.0) - 0.25)
                try: return r.json()
                except ValueError as e: err = str(e)
            elif r is not None and code != 429 and code < 500:
                raise DataError(f"HTTP {code} {url} {r.text[:200]}")
            elif r is not None:
                err = f"HTTP {code}"
                self.gt_429 = getattr(self, "gt_429", 0) + (1 if code == 429 else 0)
                try: retry_after = float(r.headers.get("Retry-After", ""))
                except ValueError: retry_after = None
                if code == 429: self.gt_extra_gap = min(5.0, getattr(self, "gt_extra_gap", 0.0) + 1.0)
            back = retry_after if retry_after else min(config.GT_BACKOFF_CAP, config.GT_BACKOFF_BASE * (2 ** i))
            back = back + random.random() * 0.25 * back
            self.gt_retries = getattr(self, "gt_retries", 0) + 1
            self.log("warn", f"GeckoTerminal {err}; retry {i + 1}/{config.GT_TRIES - 1} in {back:.0f}s", detail=url)
            if i < config.GT_TRIES - 1: time.sleep(back)
        self.fails[host] = self.fails.get(host, 0) + 1
        raise DataError(f"{err} (after {config.GT_TRIES} attempts with exponential backoff) {url}")

    def _http_timeout(self, timeout):
        if timeout is None:
            timeout = getattr(config, "HTTP_TIMEOUT", (5, 15))
        return timeout

    def _check_deadline(self):
        d = getattr(self, "deadline", None)
        if d is not None and time.time() > d:
            raise DataError("run deadline reached; skipping request")

    def _retry_sleep(self, i, err, headers=None, url=""):
        """Bounded backoff. Retry-After may be a delay in seconds; x-ratelimit-reset is often a Unix timestamp, not a delay."""
        cap = getattr(config, "HTTP_RETRY_SLEEP_CAP_S", 10)
        wait = 0.0
        raw = None
        if headers is not None:
            raw = headers.get("Retry-After") or headers.get("x-ratelimit-reset")
            try:
                wait = float(raw) if raw not in (None, "") else 0.0
            except (TypeError, ValueError):
                wait = 0.0
            if wait > 300:  # treat as Unix timestamp, not a sleep duration
                wait = max(0.0, wait - time.time())
        if wait <= 0:
            wait = 2 * (i + 1)
        wait = min(cap, wait)
        self.log("warn", f"http retry {i + 1} after {err}; sleeping {wait:.1f}s", detail=str(url)[:200])
        end = time.time() + wait
        while True:
            self._check_deadline()
            left = end - time.time()
            if left <= 0:
                break
            time.sleep(min(0.5, left))

    def get(self, url, params=None, tries=None, timeout=None):
        host = self._host(url)
        # GeckoTerminal stays refused. Only api.dexscreener.com is allowlisted among DexScreener hosts.
        if tries is None:
            tries = getattr(config, "HTTP_TRIES", 3)
        timeout = self._http_timeout(timeout)
        err = None
        for i in range(tries):
            self._check_deadline()
            self._wait(host)
            self.calls[host] = self.calls.get(host, 0) + 1
            try:
                r = self.s.get(url, params=params, timeout=timeout)
                if r.status_code == 429 or r.status_code >= 500:
                    err = f"HTTP {r.status_code}"
                    self._retry_sleep(i, err, r.headers, url)
                    continue
                if r.status_code != 200:
                    raise DataError(f"HTTP {r.status_code} {url} {r.text[:200]}")
                return r.json()
            except DataError:
                raise
            except (requests.RequestException, ValueError) as e:
                err = str(e)
                if i < tries - 1:
                    self._retry_sleep(i, err, None, url)
        self.fails[host] = self.fails.get(host, 0) + 1
        raise DataError(f"{err} {url}")

    def solana_rpc(self, method, params, tries=None):
        assert method in ("getAccountInfo", "getTransaction", "getRecentPrioritizationFees"), "only read-only RPC methods are allowed"
        url = "https://api.mainnet-beta.solana.com"
        host = self._host(url)
        if tries is None:
            tries = getattr(config, "HTTP_TRIES", 3)
        timeout = self._http_timeout(None)
        err = None
        for i in range(tries):
            self._check_deadline()
            self._wait(host)
            self.calls[host] = self.calls.get(host, 0) + 1
            try:
                r = self.s.post(url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=timeout)
                if r.status_code == 429 or r.status_code >= 500:
                    err = f"HTTP {r.status_code}"
                    self._retry_sleep(i, err, r.headers, url)
                    continue
                r.raise_for_status()
                j = r.json()
                if "error" in j:
                    raise DataError(str(j["error"]))
                return j["result"]
            except DataError:
                raise
            except (requests.RequestException, ValueError) as e:
                err = str(e)
                if i < tries - 1:
                    self._retry_sleep(i, err, None, url)
        self.fails[host] = self.fails.get(host, 0) + 1
        raise DataError(f"{err} solana {method}")
