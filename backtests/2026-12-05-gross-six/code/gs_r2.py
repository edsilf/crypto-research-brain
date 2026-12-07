"""GROSS-SIX adapter for WC-1d-200-PHI-FULL and PHI-NEST-4h (and their -SP twins) on the LOCKED round-2 engine (PREREG sections 4, 7).
Signals come from the byte-identical copies wc_signals.py / phi_signals.py (winter-cycle / phi-designs); wc_common.py -> phi_common.py verifies the
nine locked round-2 modules before they are imported. The cost model is the locked round-2 CostModel plus one BUS_TT row ("bus").
SP2 filters the signal list only; the engine is untouched."""
import gs_common as GC
import wc_common as W            # noqa: E402  (sets PHI_SNAP to the round-2 snapshot, verifies round-2 code)
import wc_signals as G, phi_signals as X
E = W.E
NAMES = {"WC-PHI-FULL": "WC-1d-200-PHI-FULL", "PHI-NEST": "PHI-NEST-4h"}

class GSCost(E.CostModel):
    """locked rows unchanged + bus = 2 x Binance.US base taker + measured Kraken RT (bus_taker None -> BUS_TT not measured)"""
    def __init__(self, meas_rt=None, bus_taker=None): super().__init__(meas_rt); self.bus = bus_taker
    @classmethod
    def build(cls, bus_taker=None, spread_csv=None):
        return cls(E.CostModel.from_csv(spread_csv or W.SPREAD_CSV).meas, bus_taker)
    def rt(self, coin, row):
        if row == "bus":
            if self.bus is None: raise ValueError("BUS_TT not measured")
            return GC.bus_rt(coin, self.bus, self.meas)
        return super().rt(coin, row)

def signals(mkt, book):
    s = book[:-3] if book.endswith("-SP") else book; name = NAMES[s]
    sigs = G.signals_for(mkt, name) if s == "WC-PHI-FULL" else X.signals_for(mkt, name)
    if book.endswith("-SP"):
        sigs = GC.thin_sp2(sigs, lambda z: z.coin, lambda z: int(z.t_sig), lambda z: int(z.hold_s))
    return sigs

def trades_from_result(R, book, row, block):
    rows = []
    for t in R.trades:
        rows.append(dict(book=book, row=row, block=block, coin=t["coin"], side=("long" if t["side"] > 0 else "short"), entry_t=int(t["fill_t"]),
                         exit_t=int(t["exit_t"]), entry_px=float(t["entry"]), exit_px=float(t["exit"]), notional=float(t["notional"]),
                         eq_entry=float(t["eq_entry"]), gross_usd=float(t["gross"]), cost_usd=float(t["cost"]), net_usd=float(t["net"]),
                         reason=t["reason"], scored=bool(t["scored"])))
    return rows

def run(book, row, block, a, b, mkt, cost, sig_cache):
    if book not in sig_cache: sig_cache[book] = signals(mkt, book)
    sigs = sig_cache[book]
    R = E.run_book(mkt, sigs, a, b, GC.ROW_R2[row], cost)
    return dict(trades=trades_from_result(R, book, row, block), points=[(a, GC.BANK)] + [(int(t), float(e)) for t, e in R.equity],
                open_at_end=len(R.open_at_end), skips=dict(R.skips), extra=dict(n_signals=sum(1 for z in sigs if a <= z.t_sig < b), final_equity=float(R.final_equity)))
