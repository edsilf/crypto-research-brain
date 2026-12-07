from .trend_momentum import TrendMomentum
from .pulse_veto import PulseVeto
from .pulse_fade import PulseFade
from .lineage_graveyard import LineageGraveyard
from .timing_macro_weekend import TimingMacroWeekend
from .timing_hour21 import TimingHour21
from .round_number_osler import RoundNumberOsler
from .smart_money_shadow import SmartMoneyShadow
from .launch_bundle_screen import LaunchBundleScreen

# phi/Fib: CLOSED for trading by team decision 2026-12-03 (never registered in this fleet, no data logged).
ALL = [TrendMomentum("cex"), PulseVeto("cex"), PulseFade("cex"), TimingMacroWeekend("cex"), TimingHour21("cex"),
       RoundNumberOsler("cex"),
       TrendMomentum("dex"), PulseVeto("dex"), PulseFade("dex"), LineageGraveyard("dex"), SmartMoneyShadow("dex"),
       LaunchBundleScreen("dex")]
