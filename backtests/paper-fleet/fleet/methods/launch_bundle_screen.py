from .base import Method

class LaunchBundleScreen(Method):
    name = "launch_bundle_screen"; version = "v1"; category = "experimental"; stub = True
    segments = ("dex",)
    description = "STUB. Launch-bundle / insider-cluster negative filter. Needs launch-window transactions (first slots after mint) for each live token; not available from the public sources used here at an hourly cadence. Offline result lives in backtests/2026-12-03-launch-bundle-screen/."
    RULES = {"status": "stub - no trades", "reason": "live launch-bundle features (bundled supply share, co-purchase clusters, Jito bundles) need per-token launch transactions; GeckoTerminal/DexScreener expose only recent trades and public RPC history paging is too heavy per run",
             "to_enable": "a v2 with an indexer/RPC source for launch transactions, registered as a new version"}
    not_measured = ["everything (stub)"]
