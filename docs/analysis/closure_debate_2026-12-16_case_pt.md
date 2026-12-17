# D40 closure-step debate, round 2: the PRESSURE-TRANSDUCER case (advocate B, 2026-12-16)

Thesis: the 2025 step (CO2 dry m/p 1.018 -> 0.973, F19/F26) is a calibration or scaling error of the air-venturi pressure transducer, replaced between the 2020-22 and 2025-26 campaigns (user's suspicion, not documented anywhere). Method: `cases.csv`, U3 `emissions_cases.csv` (run 2026-12-08_0f94eda), Stage B `model_final.csv` (closure r = measured dry CO2 / model dry CO2, non-condensing days, Jet A + HEFA), `configs/tdms_pressure_calibration.csv`, `docs/data/tdms_pressure_calibration.md`, TDMS channel properties read on /Volumes/crank (read-only). Scratch scripts in /tmp/pt (not kept; numbers below reproducible from the three CSVs). The step is a different, scattered quantity from F19's Cd (same sign and size, r = 1.023 vs 0.975 medians here).

## 1. Which PTs enter the metering

| quantity | meter | PT in the path? | evidence |
|---|---|---|---|
| main + pilot fuel | Coriolis, 4-20 mA | No. A Coriolis meter needs no pressure. Fuel-line PTs (`*_fuel_pressure_psia`) are logged but do not set the flow | metering case 1.5, user; [Medium], the DAQ formula is not in the repo |
| main air | venturi VN-MA, throat 0.725 in in every era (cases.csv) | Yes: PT-MA-CD-001 (GE UNIK5000, 0-1000 psia = 0-10 V, 100 psi/V) upstream, plus a line thermocouple. TDMS Slope = 100 in 2024-04-19 and in all nine 2025-26 days | calibration.md; own read of the 2024 file: Slope 100, Zeroing Target 14.7, Unit psia [Verified] |
| film air | VN-FC1/FC2 | Same kind of PT chain, throats constant | metering_report s.0 |

The air venturi is read as choked (a dp-type venturi would be mdot ~ sqrt(dp x P)). Under choking mdot = K P0/sqrt(T0): one PT, linear in it. On the 2025-11-12 days P0 = 144.1 psia (case 507, P3 0.51 MPa) and 227.4 psia (case 518, P3 1.02 MPa) (calibration.md F3 check), i.e. 9.9 and 15.7 bar. [Verified, arithmetic; choked: Medium]. The sheet's air formula (which PT, which T0) is not in the repo; I assume it uses PT-MA-CD-001.

Required size for a 4.6 % over-read of phi (air under-read 4.6 %):
- gain error: -4.6 % on P0 (a dp error of 9 % would be needed only if the venturi were unchoked, mdot ~ sqrt(dp P)); [arithmetic Verified]
- offset error: -0.72 bar = -10.4 psi at 15.7 bar (about 1 % of the 1000 psia span). The zero file corrects any offset at atmosphere, so an offset needs to be in the sheet's air calculation but not in the logger zero, or a span error. A mis-ranged replacement (different full scale with the old 100 psi/V kept) gives a pure gain error of any size;
- gauge read as absolute: -14.4/227 = -6.3 % at 15.7 bar, near the target. But pt-ma-cd-001 reads 0.146-0.156 V at zero flow on all nine days = 14.6-15.6 psi = ambient (within +1.2 psi of the day's patm), so it is an absolute sensor, zero stable, no step 2025 -> 2026. This variant is out for the 2025-26 unit [High]. Wrong sign anyway if the sheet adds patm to an absolute reading (+6 % over-read).

## 2. The strongest case for B

1. A transducer swap is a step event, the right shape (F26: a jump between 2022-09 and 2025-09-30, flat inside each campaign, per-day medians IQR ~0.01), and it is the classic cause of a pure gain step. Fuel (Coriolis) has no PT, so "PTs changed" is a hypothesis about air only.
2. No logger constant would reveal it. Slope 100 psi/V and the zero (0.146-0.156 V) are identical across 2024 and 2025-26 and 2022 has no LF TDMS on the share; the DAQ would convert any replacement the same way. A sensor with a different range or factory span and the same scaling is invisible in our records.
3. The 2025-26 low-pressure cases carry no deficit. Of 167 non-condensing 2025-26 cases, the 38 at p4 ~ 0.52 MPa (air 0.41 kg/s, phi 0.30, 6 days) read r = 1.036 (O2 ratio 1.018), the 129 at ~1 MPa (air 0.59, 9 days) read r = 0.966 (O2 1.117). The 2022 baseline is 1.019-1.026 (1 MPa). So the full 4.6-7 % deficit exists only at the high-pressure setting. A fuel gain error or a probe problem does not know about P0. A pressure-dependent error is what a PT/venturi problem looks like. This also reframes F46's "pilot-only cases recover": all 38 pilot-only cases are the low-pressure cases (cross-tab pilot-only x low-P is a single block: no pilot-only case at 1 MPa in this set). The recovery that disfavoured a main-coriolis error is therefore confounded with air flow and pressure and cannot discriminate fuel from air [High, own cross-tab].
4. Within 1 MPa there is no lever (air 0.586-0.603 kg/s, 3 %), so closure vs flow cannot be tested inside the high-pressure cluster: r vs phi there is flat (slope -0.08, r = -0.14, n = 129). The one flow contrast in 2025-26 is the pressure step, and it matches.
5. 2022-07-06 and 2021-05-13 are the only 2 MPa days (11 cases, air 1.18 kg/s, p4 1.9-2.0 MPa): none exist in 2025-26 (p4 max 1.03 MPa; F44 check confirms 2 MPa is 2021-22 only). They show r = 1.054 vs 1.019 at 1 MPa in the old-PT era (5 + 6 cases, one of them 2021-05-13 which has the odd 1.07 day), so the old PT showed no deficit growing with P. A new-PT 2 MPa run is a clean prediction (section 4).

## 3. Signature test, and where it hurts

Gain error: air error constant in P0, so the same r deficit at 0.5 and 1 MPa. Offset error d: error d/P0, larger at low flow.

| quantity | value | reads as |
|---|---|---|
| r at 1 MPa, 2025-26 (129 cases) | 0.966 | -5 % vs 2022 (1.019-1.023) |
| r at 0.5 MPa, 2025-26 (38 cases) | 1.036 | +1.5 % vs 2022 level, no deficit |
| 2025-26 r vs air, all 167 | -0.40 per kg/s (r = -0.84), vs p4 -0.152 per MPa (r = -0.86) | monotone, but collinear with phi (r = -0.85) and pilot-only |
| partial slopes with phi in the model | air -0.17 +/- 0.06, phi -0.21 +/- 0.05; p4 -0.097 +/- 0.026, phi -0.13 +/- 0.06 | flow/pressure and phi not separable [Low] |
| within-day (demeaned, n = 167) | r vs air -0.42 (corr -0.88); same over p4 | one day (2025-10-29) holds both pressures: 6 cases at 0.98 MPa 0.97-0.98 and 7 at 0.5 MPa 1.02-1.07, same day, same instruments |

Both naive signatures fail. A gain error predicts equality; an offset predicts a bigger error at the LOW flow, the opposite of what is seen (deficit only at high flow). A single g + d/P0 model fitted to the two points (e = +1.7 % at 9.9 bar, -4.6 % at 15.7 bar, baseline r = 1.02) needs g = -15 % and d = +1.7 bar (+24 psi): no plausible PT fault. Only a non-linear sensor (saturation, wrong range word at the high end, a damaged diaphragm), a different venturi regime (unchoked at low P0) or a combination of PT error plus something that vanishes at low pressure and phi would fit. This is the weakest part of the case.

Same-day test, 2025-10-29: closure stepped by 0.05 within one day with no instrument swap. Same-day change of PT calibration is impossible; B has to say the PT is pressure-dependent, not time-dependent [Medium].

## 4. Numbers that cut against B

- The air flow function air x sqrt(T3)/p4 (kg s^-1 K^0.5 MPa^-1), a PT-sensitive check because P4 (PT-TA-002) is independent of P0, at p4 0.7-1.2 MPa: config 3 (2022-06/07, FTIR era) 16.56; config 7 (2024-04 to 2025-10) 16.29; config 8 16.39; config 2 16.31, config 5 17.08, config 6 16.08 (cases.csv medians, n = 4-108). An air under-read of 4.6 % relative to P4 predicts 3 -> 7/8 near -4.6 %; observed -1.0 to -1.6 %. Config effects are +/-3 % (5 vs 6 vs 2), so the test has a +/-3 % floor: it bounds a P0/P4 relative gain change to about -1.6 % + 3 % but does not support B [Medium]. 2024 equals 2025 at config 7 (16.00-16.31), so an air change would have to precede 2024-03, inside the 2022-09 to 2024-03 gap.
- The same flow function at 0.5 MPa is 21.3 (2020-22, 71 cases), 17.6 (2024, 38), 20.9 (2025-26, 69): the low-pressure branch is high in every era (about +27 % against 1 MPa), so that jump is geometry/flow function, not a PT effect; the new PT is not what makes low-P air look different.
- If P0 were wrong by 4.6 % and P4 right, the flow function at 1 MPa would step at the PT swap. It did not step by more than ~1.6 % (config-confounded). For B to hold, P0 and P4 PTs (all UNIK-type, same installation) must have been replaced together by sensors with the same relative error: a common-mode gain error on all PTs (e.g. a changed excitation or reference) would cancel in air/p4 and stay hidden. That is the live version of B [Low-Medium].
- The check channels pt-ta-001 (P3) and pt-ta-002 (P4) reproduce the sheet to 0.002 psi (calibration.md), but that proves the formula, not the PT: the sheet is built from the same channels.
- Fuel Coriolis has no PT; B cannot explain a fuel error. F26 gave the metering ranking (fuel 60 : 40 air side) for sign reasons; B competes only on the air share.
- Absolute-ambient check of pt-ma-cd-001, 9 days: zero implied vs patm -0.13 to +1.16 psi (mean ~0.5), so zero offset is <0.2 % of 227 psia. Not a 10 psi zero error.
- Closure here is CO2 only: O2 ratio 1.117 (1 MPa) vs 1.018 (0.5 MPa): the O2 shift tracks the same split, which a metering error predicts (equal and opposite) and the 4.6 % PT error would reproduce; so B passes the F26 O2 test as well as any metering cause.

## 5. What would confirm or kill

| record or test | confirms B | kills B |
|---|---|---|
| PT-MA-CD-001 calibration certificate, serial and install date, plus any maintenance log or purchase order 2022-2025 (not found: /Volumes search `-iname "*calib*"` finds only Purdue depot paths, e.g. goddard/rocketlab "Transducer Calibration", tgportal; not this rig; /Volumes/kaysert not mounted so its folders could not be searched) | a new serial after 2022-09, or a range different from 1000 psia | same serial and certified span within 0.25 % FS |
| Instrumentation list history (the list used for calibration.md; 25 PT rows) 2022 vs 2025 | PT-MA-CD-001 or its range changed | unchanged |
| 2022 DAQ constants / LabVIEW scaling (no 2022 TDMS on the share; the 2024-12 DAQ backup `/Volumes/crank/data/FAA-HFC/DAQ_backup_20241211` holds 62 TDMS files from 2024-03/04 with the same 100 psi/V) | different slope or zero in 2022 | same |
| Dead-weight or reference-gauge check on PT-MA-CD-001 at 100, 150, 225 psia (3 points, 1 h, no fire): compare reading to reference | error above 1 % FS or non-linear between 150 and 230 psia | within 0.25 % FS at all three |
| Same check on PT-TA-002 (P4) and on every other PT in the air meter chain | all PTs share a gain offset (common-mode) | |
| Air-meter check without PTs: a cold flow at 1 MPa and 0.5 MPa read against a calibrated reference meter or an inline Coriolis | air error 4.6 % at 1 MPa, ~0 at 0.5 MPa | air within 1 % at both |
| A 2 MPa run on the new PT (existing 2 MPa days are old-PT only) | closure deficit grows or the flow function steps | no change |
| A 1 MPa pilot-only case and a 0.5 MPa main+pilot case (breaks the pilot-only / low-P confound, no hardware) | deficit follows pressure, not fuel path | deficit follows pilot-only, i.e. fuel or sampling |

The last row is the cheapest: the 2025-26 data contain no pilot-only case at 1 MPa and no main+pilot case at 0.5 MPa [Verified cross-tab], so the confound in section 2.3 can be broken only with new rig time or the 2024 TDMS (no FTIR there, but PT-MA/PT-TA flow function at 0.5 MPa main+pilot vs pilot-only can be read).

## 6. Weakest point, and confidence

Weakest point: no single PT gain or offset produces "deficit at 1 MPa, none at 0.5 MPa"; a gain error predicts equality, an offset predicts the opposite, and fitting both needs a -15 % gain with +24 psi, which no certified UNIK5000 does. The one datum that favours B (pressure dependence) is also what a pilot-only/lean-gas mixing effect (C, phi 0.30 vs 0.50) and the lean-end sampling would give, since pressure, air, phi and pilot-only are one collinear block in 2025-26. Second: the P4-referenced air flow function steps by only -1.0 to -1.6 % across the swap, which needs P0 and P4 to have changed together. Third: no record shows a PT change; the documented constants (Slope, zero) did not change.

Confidence (tags): PT change is the cause of the step [Low], 10-15 %; B-as-air-PT specifically is bounded above by F46's 55 % metering mass, of which air is the 40-60 % share [Low]; the pilot-only recovery cannot be used against the main-fuel or the air hypothesis alone [High]; the PT-MA-CD-001 is an absolute, zero-stable, 100 psi/V unit in 2025-26 [High]; B needs a non-linear or common-mode PT fault [Medium].
