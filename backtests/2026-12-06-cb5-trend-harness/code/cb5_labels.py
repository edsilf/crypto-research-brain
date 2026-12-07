"""CB-5 label strings (CONDITIONS-HX-COMMON-2026-12-06-O3.md section 5 and REPORT-SPEC-CB5-2026-12-06.md). Pure constants; no data access."""
PERM_NOTE = "i.i.d.-bar permutation; volatility clustering not preserved"
SCREEN = "SCREEN"
SURVIVORSHIP = "survivorship (2026 list)"
BLOCK_B = "Block B information-only (seen window)"
RISK = "RISK-RULE-NON-COMPLIANT (no per-trade stop) SCREEN"
LS_NOT_EXEC = "NOT EXECUTABLE BY the Owner, research only"
COST_SNAP = "one-day 2026-12-03 Kraken spread snapshot applied to all years; unmeasured coins fee-only LOWER BOUND"
FLAT_SLEEVES = "flat sleeves count in the equal-sleeve mean (conservative)"
GATE_CONST = "gate constants set by Backtester, source qualitative"
POWER_MARGINAL = "harness power marginal (lower bound under 80%)"
NOT_VALIDATED = "NOT VALIDATED"
INSUFFICIENT = "INSUFFICIENT SAMPLE (n < 100): no verdict on edge"
NOT_APPLICABLE = "NOT APPLICABLE"
BINANCE_US_STATUS = "status per owner"          # the Owner via Lead Brain, 2026-12-06 17:26 MST; replaces "data-only for the team"
KRAKEN_STATUS = "pass/fail cost venue (Kraken-primary rule)"
VENUE_NOT_GATE = "venue rows are descriptive only: never used for selection, never a gate"

def p_text(p, adjusted=None):
    """a permutation p printed with the volatility-clustering label (and the Holm-adjusted p when given)"""
    if p is None: return "not measured"
    s = f"p = {p:.6g}" + (f" (Holm-adjusted m = 15: {adjusted:.6g})" if adjusted is not None else "")
    return f"{s} [{PERM_NOTE}]"

def verdict_labels(ls=False, block="A", validated=True, power_marginal=False):
    out = [SCREEN, SURVIVORSHIP, RISK, COST_SNAP, FLAT_SLEEVES, GATE_CONST]
    if block == "B": out.append(BLOCK_B)
    if ls: out.append(LS_NOT_EXEC)
    if not validated: out.append("harness " + NOT_VALIDATED)
    if power_marginal: out.append(POWER_MARGINAL)
    return out
