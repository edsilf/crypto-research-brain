"""Binding cost rule 2026-12-03 22:20 MST. Builds cost_passfail / cost_sensitivity objects from _shared/cost_model.json (measured Kraken book spread+slippage)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); FLOOR_CEX = 0.0070; FLOOR_DEX_SIDE = 0.02
def load():
    p = os.path.join(HERE, "cost_model.json")
    return json.load(open(p)) if os.path.exists(p) else None
def cex_rows(asset="BTC", notional="10000"):
    cm = load(); k = cm["venues"][f"kraken_{asset}"] if cm else None
    sp = k["spread_bps_p90"] / 1e4 if k else None; sl = 2 * k["slip_side_bps"][notional]["p90"] / 1e4 if k else None
    meas = (sp + sl) if k else None
    def row(fee_rt, name):
        allin = (fee_rt + meas) if meas is not None else None
        pf = max(allin, FLOOR_CEX) if allin is not None else None
        return dict(venue=name, fee_rt=fee_rt, measured_spread=sp, measured_slippage_rt=sl, measured_allin=allin, floor_rt=FLOOR_CEX, passfail_rt=pf, hurdle_2x_rt=(2 * pf if pf is not None else None))
    return {"binance_us": row(0.0004, "Binance.US (taker-taker 0.04% RT; floor binds)"), "kraken_t1": row(0.0160, "Kraken Pro T1 taker-taker 1.60% RT"), "coinbase_adv_intro": row(0.0180, "Coinbase Advanced Intro taker 0.90%/side")}
def sensitivity(asset="BTC"):
    a = 0.0014 if asset in ("BTC", "ETH") else 0.0018
    return {"binance_us_advanced_allin_rt": a, "binance_us_advanced_allin_2x_rt": 2 * a, "binance_us_buy_convert": None, "binance_us_buy_convert_note": "not measured (null until Overseer 2 spec lands)",
            "kraken_t1_mixed_rt": 0.0120, "kraken_t1_maker_maker_rt": 0.0080, "coinbase_adv_intro_maker_per_side": 0.0050, "note": "sensitivity only, never pass/fail"}
def dex(measured_allin_rt=None):
    pf = max(measured_allin_rt, 2 * FLOOR_DEX_SIDE) if measured_allin_rt is not None else None
    return dict(floor_rt=2 * FLOOR_DEX_SIDE, measured_allin_rt=measured_allin_rt, passfail_rt=pf, passfail_rt_if_measured_missing_is_floor=2 * FLOOR_DEX_SIDE, hurdle_2x_rt=2 * (pf if pf is not None else 2 * FLOOR_DEX_SIDE),
                status="measured all-in components (swap fee, priority/gas, tips, MEV, slippage) NOT available: results at the floor are provisional and not counted as pass; a fail at the floor is a fail")
