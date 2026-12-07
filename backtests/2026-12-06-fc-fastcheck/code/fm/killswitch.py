"""PREREG section 6 kill switch K1-K5, plain code. Book-wide state; bar indices g are hourly steps on the book's clock."""
from datetime import datetime
from zoneinfo import ZoneInfo
DEN = ZoneInfo("America/Denver")
def denver_day(close_ts):
    """the Denver calendar day an hour ending at close_ts belongs to"""
    return datetime.fromtimestamp(close_ts - 1, DEN).date()
def fill_day(fill_ts):
    return datetime.fromtimestamp(fill_ts, DEN).date()

class KillSwitch:
    def __init__(s, P, eq0):
        s.P = P; s.peak = eq0; s.k1_until = -1; s.resume_pending = False
        s.day = None; s.day_start = eq0; s.prev_eq = eq0; s.halt_day = None
        s.streak = 0; s.pause_until = -1; s.flatten = False; s.events = []
    def on_close(s, g, close_ts, eq):
        """call at every bar close with close-marked equity. Sets s.flatten for the next open."""
        d = denver_day(close_ts)
        if d != s.day:
            s.day = d; s.day_start = s.prev_eq          # equity at the last close at or before the Denver midnight
        s.prev_eq = eq
        if s.resume_pending: return                     # flat and halted: nothing to test
        if eq > s.peak: s.peak = eq
        if eq <= (1 - s.P["K_DD"]) * s.peak:
            s.flatten = True; s.k1_until = g + s.P["K_COOLDOWN"]; s.resume_pending = True
            s.events.append(("K1_drawdown", close_ts, eq, s.peak)); return
        if s.halt_day != d and eq <= (1 - s.P["K_DAILY"]) * s.day_start:
            s.flatten = True; s.halt_day = d; s.events.append(("K2_daily_loss", close_ts, eq, s.day_start))
    def on_trade_closed(s, g_exit, net):
        if net < 0:
            s.streak += 1
            if s.streak >= s.P["K_STREAK"]:
                s.pause_until = g_exit + s.P["K_STREAK_PAUSE"]; s.streak = 0; s.events.append(("K3_streak", g_exit, None, None))
        else: s.streak = 0
    def can_enter(s, g_fill, fill_ts, n_open, eq_now):
        """returns (ok, reason). eq_now = equity at the last close (used for the K1 peak reset at resume)."""
        if g_fill <= s.k1_until: return False, "K1_halt"
        if s.resume_pending:
            s.resume_pending = False; s.peak = eq_now
        if s.halt_day is not None and fill_day(fill_ts) == s.halt_day: return False, "K2_halt"
        if g_fill <= s.pause_until: return False, "K3_pause"
        if n_open >= s.P["K_MAXOPEN"]: return False, "K4_cap"
        return True, None
def stale_ok(present, placeholder, ts, i):
    """K5: bars i-1 and i present, contiguous, non-placeholder"""
    return (i >= 1 and present[i] and present[i - 1] and not placeholder[i] and not placeholder[i - 1] and ts[i] - ts[i - 1] == 3600)
