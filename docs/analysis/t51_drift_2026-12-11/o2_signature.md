# The O2 signature of the 2025-09-30 step (architect, 2026-12-14; input: film_bias_era.md, drift_timeseries.md)

Observed (dry basis, measured/predicted majors, Jet A matched phi; film_bias_era.md): CO2 ratio 1.018 (2022) -> 0.973 (from 2025-09-30), i.e. **-4.6 %**;
O2 ratio 1.044 -> 1.094, i.e. **+4.8 %**. Raw matched-phi medians (emissions_cases.csv, Jet A, phi_metered 0.47-0.51): O2 dry 7.57 % (2022, n 6) -> 7.96 % (2025, n 18),
CO2 dry 4.84 -> 4.73 %.

Predicted O2 ratio change for a -4.6 % CO2 ratio, by cause (f = 0.046; o = 0.076 dry O2 base):
| cause | mechanism | O2 ratio change | verdict |
|---|---|---|---|
| N2 film bias at the probe (hole clogging shifts sampling toward the film-rich wall stream) | dilution by an O2-free stream | -f = **-4.6 %** | sign wrong: excluded as the main cause [High] |
| air in-leak into the sample train | dilution by 21 % O2 | -f + 0.21 f / o = **+8.2 %** | too large by ~3.4 points; possible as part of a mixture [Medium] |
| FTIR CO2 span error alone | measured CO2 only | 0 | needs a coincident +4.8 % O2 sensor error [Low] |
| metered phi too high by 4.6 % (main-fuel meter over-reads or air meter under-reads) | prediction wrong on both: CO2_pred too high by 4.6 %, O2_pred ~ (1 - phi) too low by f phi/(1 - phi) = 4.6 % at phi 0.5 | **+4.6 %** | matches CO2 and O2 together [Medium-High] |

Reading. The step is fuel-independent, a jump between campaigns (no creep within 2025 or 2026, drift_timeseries.png), and moves CO2 and O2 by equal and
opposite relative amounts. That is the signature of the *prediction* (the metered fuel/air ratio) being off by +4.6 % since 2025-09-30, not of the sample
being diluted. The film is fully mixed at the plane in 2020-22 (F1: majors 1.00 +/- 0.02 with the film as N2), and a film bias of the size needed
(+0.03 absolute sampling weight) would have pushed O2 the other way. The user's point that the coriolis range never changed (T97) does not exclude a
*scale* change: a DAQ scaling constant, a venturi discharge coefficient or transducer calibration, or a meter re-zero at the campaign start are all
one-off events, which the jump shape favours over wear. H2O cannot discriminate (condensation, panel d).
Checks that discriminate, cheapest first: (1) air venturi constants and transducer calibration 2022 vs 2025, and the DAQ scale (not range) of the fuel
channels; (2) fuel-meter zero in the pre-test idle TDMS readings per era (T111); (3) span gas through the line (T98): the CO2 reading tests the FTIR
span, the bottle's certified O2 tests the O2 sensor; (4) a sample-line leak check (pressure decay) for the air-leak share.

## Update 2026-12-14 (after docs/data/o2_sensor.md): what if the O2 channel is not trusted
The O2 column is a separate add-on sensor cell (Electrovac SO-XX-250 per the lab's EmissionReport.pdf; 0.1-25 % range, 1 % of range
accuracy = +/-0.25 % absolute), not an FTIR measurement. MKS wrote on 2023-07-26 that the sensor option was discontinued for poor reliability
and the unit's sensor is "likely non-functional"; no calibration of it is on record. The 2022 -> 2025 shift is +0.39 % absolute, 1.6x the stated
accuracy, and the channel already read 3-6 % above the complete-combustion prediction in 2020-22 (drift_timeseries.png panel c). So the O2
signature above is only as good as that sensor. Without O2:
- The carbon-balance emission indices are untouched (O2 enters no EI).
- "Film is nitrogen" rests on the facility (the purge gas is metered N2), "film reaches the probe" on the CO2 ratio alone (1.000 vs 0.68 if
  it did not), and "fully mixed vs. an unmixed plane whose average the probe samples" cannot be separated by any major (see the paper sentence).
- The cause of the 2025 step is open again between: metered fuel/air ratio +4.6 % (one-off scale change), N2 film bias at the probe
  (hole deposits, the user's hypothesis), an air in-leak, and the FTIR CO2 span. Fuel lot (F24) and recipe (T110) stay excluded; the jump
  shape favours a one-off event over progressive clogging [Medium].
- The decisive check is now the span bottle with certified O2 (T98): if the sensor reads the bottle's O2 within ~1 % at 191 C, the O2
  signature stands and metering is the cause; if it is off by ~5 %, the film-bias and leak hypotheses return, and the venturi/DAQ checks
  (T113) and the leak check decide.
