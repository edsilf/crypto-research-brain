# PHI-DESIGNS results

BACKTEST ONLY.
BLOCK B (holdout) was viewed by earlier work and is information-only; it can fail a variant or keep it at its label, never promote it.
BLOCK A is mixed (2022-01-01..2024-01-01 17:00 UTC viewed by earlier studies; 2017–2021 is not known to be viewed).
SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not.
The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed; this set inherits it.
The four designs are the team's specs, not Winter's literal method.
Historical spreads are a 2026-12-03 proxy (Coinbase prices with Kraken costs; 8 coins use the fee-only 1.60% lower bound).
same entries as the other family, differs only in exit; not independent confirmation.

PREREG sha 6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71; CODE-HASHES sha f770bc55bc37c5daaa3f3e62d8947c343b9d165e417aab74608cdc256c859e23.
Amendment 1 (O3 report-only) sha 838c309a467657ff94a35563c4b2b6568feea999deac86066628da2cd7094350.
Holm m = 7 (unchanged). DSR is reported at n=7 (set), n=209 (coded G6 floor), n=314 (prior high on the log), and N* = 330 (highest cumulative on the report date: four-mood RUN COMPLETE row 2026-12-05 11:51 MST, code raised itself to 330 via effective configs). Binding DSR gate for a CANDIDATE is DSR >= 0.95 at N* = 330.
PBO (set, CSCV S=16): Block A 0.105206, Block B 0.16589. Near-empty series flagged in PBO and G7: PHI-SWING-4h-ST (A n=36, B n=33), PHI-CONF-4h (A n=71, B n=66), PHI-NEST-4h (A n=67, B n=58). All 7 series remain in Holm, DSR and PBO; Holm m stays 7.
var_sr (set, from saved results): Block A 0.00149873, Block B 0.0033484.
Mtime-versus-log: PREREG.md and the code files carry mtime 23:16 MST, later than the 22:42 lock row; the sha equals the logged sha and is authoritative, not the mtime.
SOURCES.md sha at run start 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825, recorded next to the sha cited at lock, f70d2903.
Kraken spread CSV sha fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581.
Binance.US taker from parser rule 2 (0.0002 per side). BUS rows are sensitivity only and never rescue a failure.
Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs): not measured (winter-cycle results JSON not present at report time). No de-duplication of trial counts. A pass in this set is never cited as confirming a CX-* result.

## Per-variant results (pass/fail = Kraken-primary cost row)

| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR n=7 | DSR floor (209) | DSR 314 | DSR N*=330 | gates passed (coded) | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHI-TIME-4h | SCREEN | A | 1239 | 0.373688 | -0.875969 | -0.877316 | -2.44608 | -7.08872 (316) | -10.5742 | -0.00164659 | -0.00363103 | 1 | 0.872128 / 0.314685 / 0.305694 | 2.2806e-22 | 2.76191e-36 | 9.17467e-38 | 6.07871e-38 | False | - |
| PHI-TIME-4h | SCREEN | B (info-only) | 1146 | 0.356021 | -0.862767 | -0.866527 | -3.47244 | -6.72455 (154) | -10.6928 | -0.00168732 | -0.0034229 | 1 | 0.2997 / 0.000999001 / 0.001998 | 4.23232e-19 | 2.66892e-31 | 1.33502e-32 | 9.29299e-33 | False | - |
| PHI-TIME-4h | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-TIME-1d | SCREEN | A | 211 | 0.345972 | -0.196069 | -0.25561 | -0.807127 | -1.99495 (91) | -2.92187 | -0.00100541 | -0.00156956 | 1 | 0.765235 / 0.987013 / 0.987013 | 3.09943e-07 | 3.42197e-15 | 4.18358e-16 | 3.23973e-16 | False | - |
| PHI-TIME-1d | SCREEN | B (info-only) | 214 | 0.327103 | -0.255437 | -0.267042 | -1.38509 | -2.80178 (59) | -4.07111 | -0.0013462 | -0.00194162 | 1 | 0.835165 / 0.767233 / 0.767233 | 1.70939e-07 | 3.35876e-15 | 4.46754e-16 | 3.49589e-16 | False | - |
| PHI-TIME-1d | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-ST | SCREEN | A | 36 | 0.25 | -0.126788 | -0.137623 | -1.29404 | -3.80685 (33) | -4.06155 | -0.00374387 | -0.00592398 | 1 | 1 / 0.975025 / 0.974026 | 5.56245e-12 | 5.22045e-23 | 3.09117e-24 | 2.19347e-24 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-SWING-4h-ST | SCREEN | B (info-only) | 33 | 0.393939 | -0.0567464 | -0.0670938 | -0.889172 | -1.60024 (27) | -1.67062 | -0.00174727 | -0.00357942 | 1 | 0.551449 / 0.293706 / 0.32967 | 6.91788e-06 | 5.80374e-13 | 8.67907e-14 | 6.88572e-14 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-SWING-4h-ST | verdict | - | INSUFFICIENT SAMPLE and FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-S | INFORMATION-ONLY | A | 250 | 0.384 | -0.413604 | -0.420829 | -1.88429 | -4.93215 (168) | -5.85731 | -0.00211129 | -0.00416639 | 1 | 1 / 0.841159 / 0.848152 | 1.25795e-16 | 6.55549e-29 | 3.06393e-30 | 2.11434e-30 | False | - |
| PHI-SWING-4h-S | INFORMATION-ONLY | B (info-only) | 254 | 0.314961 | -0.486858 | -0.489873 | -3.2054 | -6.84789 (126) | -7.49378 | -0.00260001 | -0.00440949 | 1 | 1 / 0.901099 / 0.897103 | 9.7237e-17 | 5.83525e-28 | 3.653e-29 | 2.61237e-29 | False | - |
| PHI-SWING-4h-S | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-T | SCREEN | A | 511 | 0.383562 | -0.606811 | -0.61223 | -1.98553 | -5.81896 (225) | -7.17739 | -0.00179827 | -0.00368872 | 1 | 0.79021 / 0.639361 / 0.631369 | 3.26922e-16 | 1.07367e-27 | 6.19758e-29 | 4.38803e-29 | False | - |
| PHI-SWING-4h-T | SCREEN | B (info-only) | 503 | 0.397614 | -0.55267 | -0.587887 | -2.36349 | -4.19655 (135) | -6.21102 | -0.00156499 | -0.00332742 | 0.0629371 | 0.00899101 / 0.011988 / 0.00599401 | 1.57768e-11 | 9.91919e-21 | 9.72275e-22 | 7.33695e-22 | False | - |
| PHI-SWING-4h-T | verdict | - | FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-CONF-4h | INFORMATION-ONLY | A | 71 | 0.352113 | -0.125313 | -0.135891 | -0.887267 | -2.81247 (55) | -2.8485 | -0.00186774 | -0.00346135 | 1 | 0.639361 / 0.58042 / 0.57043 | 1.67497e-08 | 9.775e-18 | 8.63291e-19 | 6.42667e-19 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-CONF-4h | INFORMATION-ONLY | B (info-only) | 66 | 0.484848 | -0.0553896 | -0.0572499 | -0.614513 | -1.25269 (45) | -1.35604 | -0.000844809 | -0.00264213 | 0.689311 | 0.114885 / 0.033966 / 0.020979 | 0.000102863 | 9.22291e-11 | 1.77159e-11 | 1.44869e-11 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-CONF-4h | verdict | - | INSUFFICIENT SAMPLE and FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-NEST-4h | SCREEN | A | 67 | 0.447761 | -0.0736794 | -0.0982438 | -0.407 | -1.06178 (43) | -1.52692 | -0.00111278 | -0.00316778 | 0.839161 | 0.11988 / 0.103896 / 0.164835 | 7.6797e-05 | 3.82209e-11 | 6.83593e-12 | 5.54147e-12 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-NEST-4h | SCREEN | B (info-only) | 58 | 0.258621 | -0.159849 | -0.161148 | -1.74928 | -4.37567 (39) | -4.26428 | -0.00297712 | -0.00476439 | 1 | 0.848152 / 0.896104 / 0.849151 | 9.78423e-10 | 5.86805e-19 | 5.43734e-20 | 4.0732e-20 | False | insufficient sample (<100 scored trades); INSUFFICIENT SAMPLE |
| PHI-NEST-4h | verdict | - | INSUFFICIENT SAMPLE and FAIL | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |

## Net R:R (counts and ratios only; not a gate)
Gross R:R is exactly 1.5 (2.0 ATR stop, 3.0 ATR target). Formulas as in Amendment 1 section 5.

| variant | block | scored trades | median stop distance % | median pass/fail cost in R | mean R multiple net of cost |
|---|---|---|---|---|---|
| PHI-TIME-4h | A | 1239 | 5.56929 | 0.293558 | -0.330441 |
| PHI-TIME-4h | B (info-only) | 1146 | 5.05208 | 0.327096 | -0.337465 |
| PHI-TIME-1d | A | 211 | 16.496 | 0.0984404 | -0.201083 |
| PHI-TIME-1d | B (info-only) | 214 | 14.8193 | 0.108281 | -0.26924 |
| PHI-SWING-4h-ST | A | 36 | 4.9601 | 0.327367 | -0.748774 |
| PHI-SWING-4h-ST | B (info-only) | 33 | 4.61076 | 0.353369 | -0.349454 |
| PHI-SWING-4h-S | A | 250 | 4.7234 | 0.347599 | -0.422258 |
| PHI-SWING-4h-S | B (info-only) | 254 | 4.83085 | 0.337433 | -0.520003 |
| PHI-SWING-4h-T | A | 511 | 5.26818 | 0.310624 | -0.359653 |
| PHI-SWING-4h-T | B (info-only) | 503 | 4.70832 | 0.351249 | -0.312998 |
| PHI-CONF-4h | A | 71 | 5.36196 | 0.315835 | -0.373548 |
| PHI-CONF-4h | B (info-only) | 66 | 5.04759 | 0.333233 | -0.168962 |
| PHI-NEST-4h | A | 67 | 4.40654 | 0.370969 | -0.222555 |
| PHI-NEST-4h | B (info-only) | 58 | 5.29577 | 0.314409 | -0.595424 |

## CX / phi twin overlap (counts only, from saved trade files)
Entry key = (coin, fill_t, entry). Round-trip key adds (exit_t, exit). Exits differ by design, so round-trip overlap is not a confirmation test. Missing CX files: not measured.

| variant | block | n PHI trades | n CX trades | shared entries | shared round trips |
|---|---|---|---|---|---|
| PHI-TIME-4h | A | 1239 | 1289 | 1135 | 10 |
| PHI-TIME-4h | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-TIME-1d | A | 211 | 224 | 207 | 0 |
| PHI-TIME-1d | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-ST | A | 36 | 36 | 36 | 0 |
| PHI-SWING-4h-ST | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-S | A | 250 | 247 | 246 | 0 |
| PHI-SWING-4h-S | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-T | A | not measured | not measured | not measured | not measured |
| PHI-SWING-4h-T | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-CONF-4h | A | not measured | not measured | not measured | not measured |
| PHI-CONF-4h | B (info-only) | not measured | not measured | not measured | not measured |
| PHI-NEST-4h | A | not measured | not measured | not measured | not measured |
| PHI-NEST-4h | B (info-only) | not measured | not measured | not measured | not measured |

## Cost rows (Kraken primary pf and 2x; BUS sensitivity only)

| variant | block | row | trades | mean net/trade | total return | max DD |
|---|---|---|---|---|---|---|
| PHI-TIME-4h | A | Kraken primary (pass/fail) | 1239 | -0.00164659 | -0.875969 | -0.877316 |
| PHI-TIME-4h | A | Kraken 2x hurdle | 837 | -0.00363103 | -0.953922 | -0.953922 |
| PHI-TIME-4h | A | maker sensitivity | 1269 | -0.000827331 | -0.666116 | -0.687338 |
| PHI-TIME-4h | A | gross (no fee) sensitivity | 1275 | 2.44242e-05 | -0.0129517 | -0.266837 |
| PHI-TIME-4h | A | Binance.US sensitivity only | 1274 | -7.76896e-05 | -0.13349 | -0.304087 |
| PHI-TIME-4h | A | Binance.US 2x sensitivity only | 1269 | -0.000158809 | -0.218102 | -0.344465 |
| PHI-TIME-4h | A | ref 0.70% sensitivity | 1270 | -0.000664752 | -0.58949 | -0.635303 |
| PHI-TIME-4h | A | ref 1.40% sensitivity | 1257 | -0.00131824 | -0.818307 | -0.831057 |
| PHI-TIME-4h | B (info-only) | Kraken primary (pass/fail) | 1146 | -0.00168732 | -0.862767 | -0.866527 |
| PHI-TIME-4h | B (info-only) | Kraken 2x hurdle | 859 | -0.0034229 | -0.949742 | -0.950055 |
| PHI-TIME-4h | B (info-only) | maker sensitivity | 1141 | -0.000868605 | -0.647658 | -0.675782 |
| PHI-TIME-4h | B (info-only) | gross (no fee) sensitivity | 1145 | 9.20732e-05 | 0.0562048 | -0.215084 |
| PHI-TIME-4h | B (info-only) | Binance.US sensitivity only | 1145 | -2.53977e-07 | -0.0497972 | -0.248487 |
| PHI-TIME-4h | B (info-only) | Binance.US 2x sensitivity only | 1145 | -9.37391e-05 | -0.146318 | -0.284991 |
| PHI-TIME-4h | B (info-only) | ref 0.70% sensitivity | 1142 | -0.000645575 | -0.545702 | -0.585911 |
| PHI-TIME-4h | B (info-only) | ref 1.40% sensitivity | 1147 | -0.00140749 | -0.810964 | -0.819094 |
| PHI-TIME-1d | A | Kraken primary (pass/fail) | 211 | -0.00100541 | -0.196069 | -0.25561 |
| PHI-TIME-1d | A | Kraken 2x hurdle | 209 | -0.00156956 | -0.28442 | -0.330944 |
| PHI-TIME-1d | A | maker sensitivity | 211 | -0.000764365 | -0.153685 | -0.220041 |
| PHI-TIME-1d | A | gross (no fee) sensitivity | 211 | -0.000491657 | -0.1034 | -0.177822 |
| PHI-TIME-1d | A | Binance.US sensitivity only | 211 | -0.000518828 | -0.108545 | -0.182098 |
| PHI-TIME-1d | A | Binance.US 2x sensitivity only | 211 | -0.000545999 | -0.11366 | -0.186353 |
| PHI-TIME-1d | A | ref 0.70% sensitivity | 211 | -0.000717809 | -0.145297 | -0.213014 |
| PHI-TIME-1d | A | ref 1.40% sensitivity | 211 | -0.000926435 | -0.182501 | -0.244168 |
| PHI-TIME-1d | B (info-only) | Kraken primary (pass/fail) | 214 | -0.0013462 | -0.255437 | -0.267042 |
| PHI-TIME-1d | B (info-only) | Kraken 2x hurdle | 214 | -0.00194162 | -0.345027 | -0.353845 |
| PHI-TIME-1d | B (info-only) | maker sensitivity | 214 | -0.00105744 | -0.207744 | -0.22782 |
| PHI-TIME-1d | B (info-only) | gross (no fee) sensitivity | 214 | -0.000750782 | -0.153802 | -0.183854 |
| PHI-TIME-1d | B (info-only) | Binance.US sensitivity only | 214 | -0.000783111 | -0.159654 | -0.188652 |
| PHI-TIME-1d | B (info-only) | Binance.US 2x sensitivity only | 214 | -0.00081544 | -0.165467 | -0.193422 |
| PHI-TIME-1d | B (info-only) | ref 0.70% sensitivity | 214 | -0.00100345 | -0.1985 | -0.220209 |
| PHI-TIME-1d | B (info-only) | ref 1.40% sensitivity | 214 | -0.00125612 | -0.240871 | -0.254971 |
| PHI-SWING-4h-ST | A | Kraken primary (pass/fail) | 36 | -0.00374387 | -0.126788 | -0.137623 |
| PHI-SWING-4h-ST | A | Kraken 2x hurdle | 36 | -0.00592398 | -0.19312 | -0.200886 |
| PHI-SWING-4h-ST | A | maker sensitivity | 36 | -0.00268776 | -0.0927995 | -0.105279 |
| PHI-SWING-4h-ST | A | gross (no fee) sensitivity | 36 | -0.00156376 | -0.0552291 | -0.0729987 |
| PHI-SWING-4h-ST | A | Binance.US sensitivity only | 36 | -0.00168445 | -0.0593343 | -0.0761953 |
| PHI-SWING-4h-ST | A | Binance.US 2x sensitivity only | 36 | -0.00180514 | -0.0634224 | -0.0793815 |
| PHI-SWING-4h-ST | A | ref 0.70% sensitivity | 36 | -0.00248786 | -0.086224 | -0.0990201 |
| PHI-SWING-4h-ST | A | ref 1.40% sensitivity | 36 | -0.00341196 | -0.11624 | -0.127574 |
| PHI-SWING-4h-ST | B (info-only) | Kraken primary (pass/fail) | 33 | -0.00174727 | -0.0567464 | -0.0670938 |
| PHI-SWING-4h-ST | B (info-only) | Kraken 2x hurdle | 33 | -0.00357942 | -0.112281 | -0.119813 |
| PHI-SWING-4h-ST | B (info-only) | maker sensitivity | 33 | -0.00085665 | -0.0285584 | -0.0444739 |
| PHI-SWING-4h-ST | B (info-only) | gross (no fee) sensitivity | 33 | 8.48712e-05 | 0.00212196 | -0.034292 |
| PHI-SWING-4h-ST | B (info-only) | Binance.US sensitivity only | 33 | -1.05598e-05 | -0.00103036 | -0.0354494 |
| PHI-SWING-4h-ST | B (info-only) | Binance.US 2x sensitivity only | 33 | -0.000105991 | -0.00417323 | -0.0366056 |
| PHI-SWING-4h-ST | B (info-only) | ref 0.70% sensitivity | 33 | -0.000694423 | -0.0233366 | -0.0426157 |
| PHI-SWING-4h-ST | B (info-only) | ref 1.40% sensitivity | 33 | -0.00147372 | -0.0481724 | -0.0591248 |
| PHI-SWING-4h-S | A | Kraken primary (pass/fail) | 250 | -0.00211129 | -0.413604 | -0.420829 |
| PHI-SWING-4h-S | A | Kraken 2x hurdle | 250 | -0.00416639 | -0.650103 | -0.652962 |
| PHI-SWING-4h-S | A | maker sensitivity | 250 | -0.00110786 | -0.245966 | -0.2604 |
| PHI-SWING-4h-S | A | gross (no fee) sensitivity | 250 | -5.17207e-05 | -0.0179904 | -0.0931673 |
| PHI-SWING-4h-S | A | Binance.US sensitivity only | 250 | -0.000154602 | -0.0429156 | -0.100963 |
| PHI-SWING-4h-S | A | Binance.US 2x sensitivity only | 250 | -0.000257482 | -0.0672133 | -0.108694 |
| PHI-SWING-4h-S | A | ref 0.70% sensitivity | 250 | -0.000929723 | -0.211582 | -0.22797 |
| PHI-SWING-4h-S | A | ref 1.40% sensitivity | 250 | -0.00180773 | -0.367226 | -0.376203 |
| PHI-SWING-4h-S | B (info-only) | Kraken primary (pass/fail) | 254 | -0.00260001 | -0.486858 | -0.489873 |
| PHI-SWING-4h-S | B (info-only) | Kraken 2x hurdle | 254 | -0.00440949 | -0.676941 | -0.677892 |
| PHI-SWING-4h-S | B (info-only) | maker sensitivity | 254 | -0.00173492 | -0.360176 | -0.36487 |
| PHI-SWING-4h-S | B (info-only) | gross (no fee) sensitivity | 254 | -0.00082617 | -0.193604 | -0.209068 |
| PHI-SWING-4h-S | B (info-only) | Binance.US sensitivity only | 254 | -0.000918912 | -0.212403 | -0.226252 |
| PHI-SWING-4h-S | B (info-only) | Binance.US 2x sensitivity only | 254 | -0.00101165 | -0.230768 | -0.243065 |
| PHI-SWING-4h-S | B (info-only) | ref 0.70% sensitivity | 254 | -0.00157729 | -0.33396 | -0.338969 |
| PHI-SWING-4h-S | B (info-only) | ref 1.40% sensitivity | 254 | -0.00233425 | -0.450855 | -0.454283 |
| PHI-SWING-4h-T | A | Kraken primary (pass/fail) | 511 | -0.00179827 | -0.606811 | -0.61223 |
| PHI-SWING-4h-T | A | Kraken 2x hurdle | 505 | -0.00368872 | -0.847833 | -0.847949 |
| PHI-SWING-4h-T | A | maker sensitivity | 511 | -0.000890521 | -0.374052 | -0.398791 |
| PHI-SWING-4h-T | A | gross (no fee) sensitivity | 509 | -2.87063e-06 | -0.0145719 | -0.202313 |
| PHI-SWING-4h-T | A | Binance.US sensitivity only | 509 | -9.23221e-05 | -0.058406 | -0.216598 |
| PHI-SWING-4h-T | A | Binance.US 2x sensitivity only | 509 | -0.000181774 | -0.100299 | -0.232488 |
| PHI-SWING-4h-T | A | ref 0.70% sensitivity | 509 | -0.00076821 | -0.332535 | -0.368019 |
| PHI-SWING-4h-T | A | ref 1.40% sensitivity | 511 | -0.00150761 | -0.543645 | -0.550925 |
| PHI-SWING-4h-T | B (info-only) | Kraken primary (pass/fail) | 503 | -0.00156499 | -0.55267 | -0.587887 |
| PHI-SWING-4h-T | B (info-only) | Kraken 2x hurdle | 504 | -0.00332742 | -0.817564 | -0.819246 |
| PHI-SWING-4h-T | B (info-only) | maker sensitivity | 504 | -0.000672925 | -0.298377 | -0.37832 |
| PHI-SWING-4h-T | B (info-only) | gross (no fee) sensitivity | 503 | 0.000253167 | 0.120133 | -0.125795 |
| PHI-SWING-4h-T | B (info-only) | Binance.US sensitivity only | 503 | 0.000160867 | 0.0692684 | -0.129652 |
| PHI-SWING-4h-T | B (info-only) | Binance.US 2x sensitivity only | 504 | 6.39399e-05 | 0.0182539 | -0.154284 |
| PHI-SWING-4h-T | B (info-only) | ref 0.70% sensitivity | 504 | -0.000509495 | -0.23787 | -0.329451 |
| PHI-SWING-4h-T | B (info-only) | ref 1.40% sensitivity | 503 | -0.00125429 | -0.476462 | -0.523405 |
| PHI-CONF-4h | A | Kraken primary (pass/fail) | 71 | -0.00186774 | -0.125313 | -0.135891 |
| PHI-CONF-4h | A | Kraken 2x hurdle | 71 | -0.00346135 | -0.219825 | -0.227234 |
| PHI-CONF-4h | A | maker sensitivity | 71 | -0.00110731 | -0.0763364 | -0.0933752 |
| PHI-CONF-4h | A | gross (no fee) sensitivity | 71 | -0.000270121 | -0.0193357 | -0.0645946 |
| PHI-CONF-4h | A | Binance.US sensitivity only | 71 | -0.00035367 | -0.0251533 | -0.0674451 |
| PHI-CONF-4h | A | Binance.US 2x sensitivity only | 71 | -0.000437219 | -0.030937 | -0.0702874 |
| PHI-CONF-4h | A | ref 0.70% sensitivity | 71 | -0.000964265 | -0.0668521 | -0.088573 |
| PHI-CONF-4h | A | ref 1.40% sensitivity | 71 | -0.00162548 | -0.110017 | -0.121245 |
| PHI-CONF-4h | B (info-only) | Kraken primary (pass/fail) | 66 | -0.000844809 | -0.0553896 | -0.0572499 |
| PHI-CONF-4h | B (info-only) | Kraken 2x hurdle | 65 | -0.00264213 | -0.15888 | -0.159932 |
| PHI-CONF-4h | B (info-only) | maker sensitivity | 66 | -8.3334e-06 | -0.00185097 | -0.0355515 |
| PHI-CONF-4h | B (info-only) | gross (no fee) sensitivity | 66 | 0.000873183 | 0.0577808 | -0.0280793 |
| PHI-CONF-4h | B (info-only) | Binance.US sensitivity only | 66 | 0.000786318 | 0.0517515 | -0.0288895 |
| PHI-CONF-4h | B (info-only) | Binance.US 2x sensitivity only | 66 | 0.000699453 | 0.0457556 | -0.0296992 |
| PHI-CONF-4h | B (info-only) | ref 0.70% sensitivity | 66 | 0.000141267 | 0.00803387 | -0.0342212 |
| PHI-CONF-4h | B (info-only) | ref 1.40% sensitivity | 66 | -0.000590649 | -0.0394243 | -0.0503336 |
| PHI-NEST-4h | A | Kraken primary (pass/fail) | 67 | -0.00111278 | -0.0736794 | -0.0982438 |
| PHI-NEST-4h | A | Kraken 2x hurdle | 67 | -0.00316778 | -0.193377 | -0.196735 |
| PHI-NEST-4h | A | maker sensitivity | 67 | -0.000113159 | -0.00938514 | -0.0681474 |
| PHI-NEST-4h | A | gross (no fee) sensitivity | 67 | 0.00106401 | 0.0720064 | -0.0453304 |
| PHI-NEST-4h | A | Binance.US sensitivity only | 67 | 0.000958198 | 0.0644522 | -0.046815 |
| PHI-NEST-4h | A | Binance.US 2x sensitivity only | 67 | 0.000852385 | 0.0569495 | -0.0482977 |
| PHI-NEST-4h | A | ref 0.70% sensitivity | 67 | 6.75625e-05 | 0.00268506 | -0.0656321 |
| PHI-NEST-4h | A | ref 1.40% sensitivity | 67 | -0.000807104 | -0.0544677 | -0.0873913 |
| PHI-NEST-4h | B (info-only) | Kraken primary (pass/fail) | 58 | -0.00297712 | -0.159849 | -0.161148 |
| PHI-NEST-4h | B (info-only) | Kraken 2x hurdle | 58 | -0.00476439 | -0.243066 | -0.243066 |
| PHI-NEST-4h | B (info-only) | maker sensitivity | 58 | -0.00211287 | -0.116469 | -0.119177 |
| PHI-NEST-4h | B (info-only) | gross (no fee) sensitivity | 58 | -0.00118985 | -0.0677255 | -0.0755566 |
| PHI-NEST-4h | B (info-only) | Binance.US sensitivity only | 58 | -0.00129184 | -0.0732362 | -0.0793329 |
| PHI-NEST-4h | B (info-only) | Binance.US 2x sensitivity only | 58 | -0.00139383 | -0.0787152 | -0.0830944 |
| PHI-NEST-4h | B (info-only) | ref 0.70% sensitivity | 58 | -0.00194606 | -0.107849 | -0.110829 |
| PHI-NEST-4h | B (info-only) | ref 1.40% sensitivity | 58 | -0.00270228 | -0.146286 | -0.148003 |

## Buy-and-hold baselines
```
{
 "A": {
  "BTC": {
   "ret": 42.35879393196348,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": 267.6092523616548,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": 1.5908999919012343,
   "from_utc": "2021-06-17 00:00:00+00:00",
   "late_start": true
  },
  "basket_eq_weight": {
   "ret": 108.4429858134082,
   "n_coins": 3
  }
 },
 "B": {
  "BTC": {
   "ret": 0.18143664257021253,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": -0.3387776934850799,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": -0.3764141540076873,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "basket_eq_weight": {
   "ret": -0.47630478259943976,
   "n_coins": 23
  }
 },
 "full_10y": {
  "BTC": {
   "ret": 51.08445912054381,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": 179.54573473125294,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": 0.6424173380740741,
   "from_utc": "2021-06-17 00:00:00+00:00",
   "late_start": true
  },
  "basket_eq_weight": {
   "ret": 79.48981606236363,
   "n_coins": 3
  }
 },
 "2022_2027": {
  "BTC": {
   "ret": 0.07471792656147924,
   "from_utc": "2022-01-01 07:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": -0.5883339444668264,
   "from_utc": "2022-01-01 07:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": -0.6142100557243939,
   "from_utc": "2022-01-01 07:00:00+00:00",
   "late_start": false
  },
  "basket_eq_weight": {
   "ret": -0.7160463220666508,
   "n_coins": 17
  }
 },
 "2026_only": {
  "BTC": {
   "ret": -0.4228792774262704,
   "from_utc": "2026-01-01 07:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": -0.48589650194498213,
   "from_utc": "2026-01-01 07:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": -0.4664909994225217,
   "from_utc": "2026-01-01 07:00:00+00:00",
   "late_start": false
  },
  "basket_eq_weight": {
   "ret": -0.4516227779613355,
   "n_coins": 27
  }
 }
}
```

## Descriptive windows (from locked final_phi.py; fresh $1,000 book; no p-value, no gate)
| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |
|---|---|---|---|---|---|---|---|---|
| PHI-TIME-4h | full_10y | -945.504 (1595) | -961.373 | -892.786 | 28.9385 | -187.508 | -341.43 | -0.94607 |
| PHI-TIME-4h | 2022_2027 | -940.362 (1452) | -956.262 | -828.773 | -69.7714 | -223.536 | -340.684 | -0.940899 |
| PHI-TIME-4h | 2026_only | -659.621 (414) | -824.952 | -504.768 | -161.335 | -198.452 | -238.743 | -0.672578 |
| PHI-TIME-1d | full_10y | -400.677 (427) | -531.834 | -327.404 | -238.648 | -248.257 | -257.745 | -0.418472 |
| PHI-TIME-1d | 2022_2027 | -342.341 (321) | -458.557 | -276.86 | -201.753 | -210.045 | -218.252 | -0.348281 |
| PHI-TIME-1d | 2026_only | -118.568 (66) | -159.048 | -98.192 | -76.2373 | -78.42 | -80.5979 | -0.121463 |
| PHI-SWING-4h-ST | full_10y | -176.34 (69) | -283.718 | -118.708 | -53.2243 | -60.3035 | -67.331 | -0.188737 |
| PHI-SWING-4h-ST | 2022_2027 | -128.011 (52) | -214.34 | -82.9 | -32.4513 | -37.9392 | -43.3969 | -0.142074 |
| PHI-SWING-4h-ST | 2026_only | -25.2001 (13) | -47.0255 | -14.4074 | -2.92414 | -4.05448 | -5.18371 | -0.0427713 |
| PHI-SWING-4h-S | full_10y | -699.096 (504) | -885.566 | -517.551 | -208.111 | -246.204 | -282.471 | -0.699381 |
| PHI-SWING-4h-S | 2022_2027 | -619.714 (365) | -815.446 | -461.755 | -224.67 | -252.837 | -279.987 | -0.624579 |
| PHI-SWING-4h-S | 2026_only | -167.62 (76) | -281.219 | -105.484 | -34.3422 | -42.2671 | -50.1287 | -0.193597 |
| PHI-SWING-4h-T | full_10y | -824.529 (1013) | -944.097 | -560.82 | 103.81 | 6.81666 | -83.8764 | -0.828033 |
| PHI-SWING-4h-T | 2022_2027 | -725.513 (740) | -922.257 | -451.873 | 94.4506 | 19.9485 | -51.7787 | -0.728142 |
| PHI-SWING-4h-T | 2026_only | -328.838 (166) | -532.019 | -195.304 | -33.0739 | -52.3133 | -69.7037 | -0.352204 |
| PHI-CONF-4h | full_10y | -179.141 (138) | -348.531 | -83.7118 | 31.3313 | 19.3507 | 7.50778 | -0.187118 |
| PHI-CONF-4h | 2022_2027 | -139.573 (95) | -272.074 | -68.8531 | 14.2703 | 5.8572 | -2.4873 | -0.140691 |
| PHI-CONF-4h | 2026_only | -37.9562 (16) | -66.9182 | -23.5293 | -8.17292 | -9.64045 | -11.106 | -0.0444421 |
| PHI-NEST-4h | full_10y | -221.751 (125) | -389.44 | -124.761 | -0.595749 | -13.5042 | -26.2485 | -0.243132 |
| PHI-NEST-4h | 2022_2027 | -220.997 (92) | -351.637 | -148.689 | -56.8842 | -66.2371 | -75.4992 | -0.22965 |
| PHI-NEST-4h | 2026_only | -68.8809 (19) | -104.173 | -51.3333 | -32.3051 | -34.3799 | -36.4505 | -0.081136 |

## Verdict summary

| variant | label | verdict | twin note |
|---|---|---|---|
| PHI-TIME-4h | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-TIME-1d | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-ST | SCREEN | INSUFFICIENT SAMPLE and FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-S | INFORMATION-ONLY | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-SWING-4h-T | SCREEN | FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-CONF-4h | INFORMATION-ONLY | INSUFFICIENT SAMPLE and FAIL | same entries as the other family, differs only in exit; not independent confirmation |
| PHI-NEST-4h | SCREEN | INSUFFICIENT SAMPLE and FAIL | same entries as the other family, differs only in exit; not independent confirmation |

No variant in this set is independent confirmation of a winter-cycle CX result.
