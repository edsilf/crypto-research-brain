from .base import Method, trend_signal, trend_intent, mark_used, TREND_RULES_TEXT
from .. import config

class LineageGraveyard(Method):
    name = "lineage_graveyard"; version = "v1"; category = "experimental"
    segments = ("dex",)
    description = ("trend_momentum entries on Solana memecoins only, VETOED when the token's pump.fun creator wallet is in the "
                   "rug-dev graveyard (>=3 earlier MELT high-risk tokens; the DEV k=3 rule selected in "
                   "backtests/2026-12-03-rug-deployer-graveyard). Negative filter only.")
    RULES = {"base_signal": TREND_RULES_TEXT,
             "creator_lookup": "public Solana RPC getAccountInfo on the pump.fun bonding-curve PDA (seeds 'bonding-curve'+mint, program 6EF8rrec...); creator = bytes 49..81. Cached per mint.",
             "graveyard": "data/graveyard_melt_dev_high.csv: dev wallets (first trader of the mint tx) of MELT tokens labelled 'high' (MELT label.csv, migrations 2024-12-09..2025-02-28); flag if n_high >= 3",
             "graveyard_sha256": "recorded at registration (see file hash below)",
             "veto": "flag -> skip the entry. Unknown creator (not a pump.fun mint, pre-2025 curve layout without creator field, RPC error) -> not measured -> entry allowed, logged",
             "funding_source_trace": "NOT MEASURED live (needs multi-hop wallet history; public RPC history paging is too heavy for an hourly run)",
             "launch_bundle_overlap": "NOT MEASURED live (needs launch-window transactions)",
             "check_log": "data/lineage_checks.csv logs every universe memecoin once per mint (flag rate over time)",
             "universe": "rotating Solana memecoins only", "sides": ["long", "short (paper)"]}
    not_measured = ["funding-source (multi-hop funder) tracing", "launch-bundle overlap with graveyard wallets",
                    "creator for non-pump.fun mints"]
    K = 3
    hash_files = [config.GRAVEYARD_FILE]

    def _flag(self, ctx, coin):
        info = ctx.creator_of(coin)
        cr = info.get("creator")
        n = ctx.graveyard.get(cr, 0) if cr else None
        flagged = (n is not None and n >= self.K)
        return flagged, cr, n, info.get("note")

    def entries(self, ctx, st, book):
        out = []
        seen = st.setdefault("checked_mints", [])
        for coin in self.universe(ctx):
            if coin["mint"] not in seen:
                fl, cr, n, note = self._flag(ctx, coin)
                ctx.log_row("lineage_checks.csv", dict(ts=ctx.now_iso, coin=coin["sym"], mint=coin["mint"],
                            meme_tier=coin.get("meme_tier"), creator=cr, creator_note=note, graveyard_n_high=n,
                            flagged=fl, funding_trace="not measured", bundle_overlap="not measured"))
                seen.append(coin["mint"])
            sig = trend_signal(ctx, coin, st)
            if not sig: continue
            mark_used(st, coin, sig)
            fl, cr, n, note = self._flag(ctx, coin)
            if fl:
                ctx.log_row("lineage_checks.csv", dict(ts=ctx.now_iso, coin=coin["sym"], mint=coin["mint"],
                            meme_tier=coin.get("meme_tier"), creator=cr, creator_note="VETO " + str(note),
                            graveyard_n_high=n, flagged=True, funding_trace="not measured", bundle_overlap="not measured"))
                continue
            out.append(trend_intent(ctx, coin, sig, note=f"lineage:{'clean' if cr else 'not_measured'}"))
        del seen[:-500]
        return out
