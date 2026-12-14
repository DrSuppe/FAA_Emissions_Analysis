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
