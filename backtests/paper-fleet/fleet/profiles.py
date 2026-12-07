"""Cost profiles. BINDING: backtests/COST-RULE-2026-12-03-2220.md (sha256 924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b)
as amended for CEX by backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 1660d5a2...650c).
Every position is filled GROSS at the reference mid; each profile then charges its own round-trip cost:
  pass/fail CEX = max(2 x Kraken Pro taker 0.80% + measured Kraken touch spread + size-aware Kraken book walk, 0.70% RT);
                  the 2x hurdle (passfail_2x) applies on top.
  pass/fail DEX = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2% per side)
  sensitivity rows (never pass/fail): Kraken maker-maker, Binance.US Advanced (+2x), OKX US / Bitstamp venue references,
                  Binance.US Buy/Convert (null), Kraken mixed, Coinbase Advanced Intro; legacy_2220 = superseded reference.
'measured' for one leg = (book VWAP for the paper size - mid)/mid = half spread + walk beyond the touch (Kraken public
Depth book; Coinbase L2 only as fallback). Both legs measured -> full spread + slippage on the round trip."""

COST_RULE_FILE = "backtests/COST-RULE-2026-12-03-2220.md"
COST_RULE_SHA = "924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b"
KRAKEN_AMEND_FILE = "backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md"
KRAKEN_AMEND_SHA = "1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c"
DEX_AMEND_FILE = "backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md"
DEX_AMEND_SHA = "d8f115a3bbe94fe7dc3b8ef4936b04af70be8d536f0c0ddb679af1d298b5e10c"
DEX_SOURCES_AMEND_FILE = "backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md"
DEX_SOURCES_AMEND_SHA = "a23fe94aed421fa16c7aaab4bf1512661a150312bedac7bd84122ffa79b38082"
KRAKEN_TAKER = 0.0080        # Kraken Pro Tier 1 taker per side (snapshot references/snapshots/2026-12-03-2258MST-kraken-pro-fees.html)
KRAKEN_MAKER = 0.0040
BUS_TAKER = 0.0002           # Binance.US taker 0.02%/leg: used ONLY by the superseded legacy_2220 reference column
FLOOR_RT = 0.0070

def _bus_adv_default(sym):
    return {"BTC": 0.0014, "ETH": 0.0014, "SOL": 0.0018}.get(sym)

CEX = {
    # name: (label, fn(sym, meas_rt) -> RT cost fraction or None)
    "passfail": ("PASS/FAIL (Kraken Pro primary, amendment 2026-12-03 23:26): max(2 x 0.80% taker + measured Kraken spread + size slippage, 0.70% RT)",
                 lambda sym, m: max(2 * KRAKEN_TAKER + m, FLOOR_RT)),
    "passfail_2x": ("2x HURDLE: 2 x the Kraken pass/fail cost", lambda sym, m: 2 * max(2 * KRAKEN_TAKER + m, FLOOR_RT)),
    "legacy_2220": ("SUPERSEDED reference (COST-RULE-2220 CEX line): max(Binance.US 0.04% RT + measured + slippage, 0.70% RT); not pass/fail any more",
                    lambda sym, m: max(2 * BUS_TAKER + m, FLOOR_RT)),
    "legacy_2220_2x": ("SUPERSEDED reference: 2 x legacy_2220", lambda sym, m: 2 * max(2 * BUS_TAKER + m, FLOOR_RT)),
    "kraken_t1_maker": ("SENSITIVITY: Kraken Pro maker-maker 0.40%/side (0.80% RT) + measured spread/slippage (maker fills not demonstrated)", lambda sym, m: 2 * KRAKEN_MAKER + m),
    "kraken_t1_mixed": ("SENSITIVITY: Kraken Pro maker-in/taker-out 1.20% RT + measured", lambda sym, m: KRAKEN_MAKER + KRAKEN_TAKER + m),
    "binanceus_advanced": ("SENSITIVITY: Binance.US Advanced: max(0.14% RT BTC/ETH | 0.18% RT SOL, 0.04% fees + measured); other pairs 0.04% + measured pair walk",
                           lambda sym, m: max(_bus_adv_default(sym) or 0.0, 2 * BUS_TAKER + m)),
    "binanceus_advanced_2x": ("SENSITIVITY: 2 x binanceus_advanced", lambda sym, m: 2 * max(_bus_adv_default(sym) or 0.0, 2 * BUS_TAKER + m)),
    "okx_us_ref": ("SENSITIVITY (Lead Brain venue reference, draft): OKX US ~70 bps RT (0.35% taker x2) + measured Kraken spread/slippage as proxy", lambda sym, m: 0.0070 + m),
    "bitstamp_ref": ("SENSITIVITY (Lead Brain venue reference, draft): Bitstamp ~80 bps RT (0.40% taker x2) + measured Kraken spread/slippage as proxy", lambda sym, m: 0.0080 + m),
    "binanceus_buy_convert": ("SENSITIVITY: Binance.US simple Buy/Convert: NULL until Overseer 2's spread-measurement spec lands", lambda sym, m: None),
    "coinbase_adv_intro": ("SENSITIVITY: Coinbase Advanced US Intro 0.90% taker per side, 1.80% RT + measured", lambda sym, m: 0.0180 + m),
}
DEX_SIDE_FLOOR = 0.02
# DEX profiles are PER LEG: fn(sym, m_leg) -> cost fraction of that leg's notional, where m_leg is the measured all-in leg cost
# (Jupiter quote cost vs mid + network cost / notional + MEV allowance; see fleet/dexcost.py and costs.measure_dex) or None.
DEX = {
    "gross": ("GROSS: mid to mid, no costs (labelled gross)", lambda sym, m: 0.0),
    "passfail": ("PASS/FAIL (DEX sources amendment 2026-12-03 23:53): per leg max(measured all-in without MEV, 2%); MEV BLOCKED; 2% floor binds",
                 lambda sym, m: None if m is None else max(m, DEX_SIDE_FLOOR)),
    "passfail_2x": ("2x HURDLE: 2 x the DEX pass/fail cost", lambda sym, m: None if m is None else 2 * max(m, DEX_SIDE_FLOOR)),
    "measured_allin_no_floor": ("SENSITIVITY: measured all-in per leg with NO 2% floor", lambda sym, m: m),
}

def table(segment):
    return CEX if segment == "cex" else DEX

def primary(segment):
    return "passfail"

def labels(segment):
    return {k: v[0] for k, v in table(segment).items()}

def rt_cost(segment, profile, sym, meas_rt):
    """CEX only. meas_rt: measured round-trip fraction (entry leg + exit leg) or None. (DEX profiles are per leg, see DEX.)"""
    fn = table(segment)[profile][1]
    if meas_rt is None:
        return None if segment == "cex" else fn(sym, None)
    return fn(sym, meas_rt)

def static_null(segment):
    """profiles that are null by definition (not measurable at all)"""
    return [p for p in table(segment) if table(segment)[p][1]("BTC", 0.001) is None]
