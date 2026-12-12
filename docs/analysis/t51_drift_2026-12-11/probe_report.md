# Probe and mixing: what the exhaust composition says (2026-12-11)

Predictor (complete combustion, metered streams) agrees with film_balance.csv to 1.6 % (CO2) and 2.7 % (O2) max [Verified]. Data: 262 cases, 21 days (emissions run 2026-12-08_0f94eda). Scripts: an.py, figs.py; per-case table per_case.csv.

**Answer to the O2 question.** Yes, O2 reads 2-13 % above the mixed prediction (Fig 1 middle). Your point stands: O2 can only enter via the air, so the excess means the sampled gas holds more air-derived O2 than the metered streams predict (more unburnt/lean-core air, an air meter reading low, or an O2 channel offset). It cannot come from the N2 film.

## Figures
- `fig1_per_day.png`: CO2 ratio, O2 ratio and implied extra diluent per day. Caption: beta > 1 means the probe sees more diluent (inert gas) per unit carbon than a fully mixed sample would. Carbon is conserved, so less CO2 per carbon burned means the gas was thinned by something carbon-free. CO2 here is 0.96 of prediction after 2025-10-29 (about 4 % extra gas) and about 1.00-1.03 before.
- `fig3_signatures.png`: the (CO2, O2) plane. N2 dilution moves a point left and down; air dilution moves it left and up.
- `fig4_split.png`: N2 vs air needed per day, and measured vs predicted O2.

## Dilution split (two equations, two unknowns) [Verified: computed]
Medians per era, extra moles relative to the mixed gas:

| era | CO2 meas/pred | O2 meas/pred | extra N2 / film N2 | extra air / metered air |
|---|---|---|---|---|
| 2020-22 (12 days) | 1.016 | 1.048 | -0.09 | +0.02 |
| 2025-09-30 to 10-22 | 1.000 | 1.125 | -0.12 | +0.06 |
| 2025-10-29 on | 0.963 | 1.102 | -0.03 | +0.07 |

Two separate effects appear:
1. **O2 excess, air-like**: +2 % of air moles in 2020-22, +6-7 % in 2025-26. It exists in 2025-09/10 while CO2 still closes.
2. **CO2 step at 2025-10-29, N2-like or fuel-like**: the CO2 shift (-3.7 %) is accounted for by the N2 term rising by about 0.09 of the film flow while the air term is unchanged (0.061 to 0.07).

One-parameter alternatives, matched to CO2, then compared with measured O2 (mean O2 residual, percentage points, 2025-10-29 on): film N2 only +0.95 (O2 under-predicted); extra air only or air meter k=1.06 +0.18; fuel over-read 4 % +0.43. Air-type explanations fit best (residual sd 0.18, near the day-to-day scatter), but none matches the 2025-09/10 days, where CO2 closes yet O2 is +0.8 pp high [Verified].

## Hypotheses vs signatures
- (i) Wall-side film N2 only: predicts CO2 low and O2 slightly low (Fig 3 blue line). Data: O2 high in every era. Excluded as the sole cause [Verified]; film/air ratio is also nearly constant, so no lever to test it [Medium].
- (ii) Leaner/air-rich gas at the probe: CO2 low and O2 high; the 2025-10-29+ cluster lies on this line [Verified]. Not unique.
- (iii) Air metering +6 %: indistinguishable from (ii) using CO2 and O2 alone (k=1.060 +/- 0.017) [Verified].
- (iv) Fuel over-read 4 %: leaves O2 residual +0.43 pp; not excluded for CO2 alone [Medium]. It would not explain the 2025-09/10 O2 excess.
- O2 analyser offset: the post-era fit is O2_meas = 0.889 pred + 1.50 pp, an offset of about 0.8 pp, not a pure gain; an offset appears in 2025-09/10 (+1.09 pp) and not in 2020-22 (+0.01 pp) [Verified]. A per-era FTIR O2 check is not excluded [Medium].

## Probe-hole erosion [Medium/Low]
Enlarged holes alone change flow, not composition; composition changes only if the sample weighting across the duct changes (a choked multi-hole probe gives equal weight per hole by area). If outer/wall holes grew, weight moves toward film-N2-rich gas: CO2 down, O2 down or flat (hypothesis i). If core holes grew toward the lean/unburnt air, CO2 down, O2 up (ii). The O2 excess favours ii-type weighting over wall-side N2, but nothing here measures hole size [Low]. Records: no erosion, replacement or probe-change entry in docs/, references/*.txt or notes; hole diameter is open (data_request.md item 4; McDonald papers used 0.89 and 0.38 mm holes, a different rig). The `notes` column of cases.csv is empty for all days.

Within 2025-26: a step, not a trend. D/N (extra diluent) median is 0.000 on 2025-10-07 and 10-22 and 0.024-0.050 on all later days; slope after the step is -0.003 per year (no growth, [Verified]). A step at a hardware change favours replaced/changed hardware over gradual erosion [Medium].

Hardware events found in cases.csv (not in docs): config 7 from 2025-09-30, config 8 from 2025-11-10; vn_hpw6 venturi 0.065 to 0.077 in at 2025-10-22 (the day before the CO2 step); vn_em (emission venturi) diameter 0.010, 0.009, 0.021, 0.017 in over eras; film flows unchanged. None coincides with 2025-10-29 itself, and the day 2025-10-29 is the first in the 2025-10-29+ cluster [Verified].

## What would settle it
1. Calibration gas (known CO2, O2, N2) through the probe at rig conditions, cold, and on the FTIR directly: separates the O2 offset from the sample.
2. Probe inspection: measure and photograph all five holes (diameter, burrs, erosion); compare with design.
3. A traverse or per-hole sampling at a fixed condition, with film on/off: if CO2 and O2 move together with film flow, it is wall-side gas; if O2 stays high with film off, it is air or O2 metering.
4. Air-venturi and fuel meter checks around 2025-10-29 (T51/T52), including whether anything changed before that day.
