# T169: saturating fit of EI_NOx vs fuel temperature, compared with the hinge

Verdict: a saturating exponential describes the data about as well as the hinge (better on the two sweep days pooled, worse on 10-22 alone and on the full set), and its time-scale tau differs between the days by 20 % instead of the break by 43 K. But it is not truncation-proof: cutting the 10-22 sweep at 478 K or 450 K moves tau by +49 % and +128 %, and the asymptote is then not determined at all. A quadratic beats both in AICc everywhere. So quote the initial slope and the fraction of the rise done by 450 K, quote the half-rise temperature with a wide interval, and treat the asymptote as an extrapolation. Files: `t169_saturating_fit.py`, `t169_output.txt`, `t169_fits.csv`, `t169_bootstrap.csv`, `t169_truncation.csv`, `t169_headline.json`, `t169_saturating_fit.png`.

Set and method. Jet A, pilot_and_main, 1 MPa, phi_metered 0.47-0.51, x = t_fuel_avg_k, y = measured EI_NOx (g/kg), same frame as T168: n = 27 (10-15), 34 (10-22), 61 pooled. Full set = all days, n = 91; the two days with one case each (2020-11-13, 2021-04-01) are dropped because a per-day offset would absorb them, leaving n = 89 on 9 days. Forms: linear a + s (T-300); hinge (two segments, break free, 1 K grid, at least 4 points per side); exponential a + b (1 - exp(-(T-300)/tau)); quadratic. Day offsets enter linearly and are centred so the case-weighted mean offset is zero, so a + b is the asymptote of the average day. For each form the nonlinear parameter (tau or break) is scanned and the rest solved by least squares (variable projection). AICc = n ln(RSS/n) + 2k + 2k(k+1)/(n-k-1), k counting every fitted parameter including the break or tau, the offsets and the noise sigma. Tau is bounded to 3-1000 K (only a bound-hit in the 10-22 <= 420 K truncation).

![fits](t169_saturating_fit.png)

## 1. Fits (RMS in g/kg; dAICc relative to the best form in each set, lower is better)
| set | form | parameters | RMS | AICc | dAICc |
|---|---|---|---|---|---|
| 10-15 (n=27) | linear | slope 0.054 | 0.399 | -42.6 | 46.2 |
| | hinge | break 400 K, slopes 0.063 / 0.040 | 0.161 | -85.8 | 3.0 |
| | exp | tau 249 K, asymptote 28.8 | 0.163 | -88.3 | 0.5 |
| | quad | 0.0719, -1.05e-4 | 0.161 | -88.8 | 0 |
| 10-22 (n=34) | linear | slope 0.042 | 0.571 | -31.4 | 115.6 |
| | hinge | break 443 K, slopes 0.055 / 0.023 | 0.111 | -137.7 | 9.3 |
| | exp | tau 204 K, asymptote 25.7 | 0.139 | -125.0 | 21.9 |
| | quad | 0.0690, -1.07e-4 | 0.100 | -146.9 | 0 |
| both sweep days, common shape + offset (n=61) | linear | slope 0.046 | 0.636 | -46.5 | 164.3 |
| | hinge | break 446 K, slopes 0.058 / 0.020 | 0.192 | -187.7 | 23.1 |
| | exp | tau 196 K, asymptote 25.6 | 0.189 | -191.9 | 18.9 |
| | quad | 0.0724, -1.17e-4 | 0.162 | -210.8 | 0 |
| full set, common shape + 8 offsets (n=89) | linear | slope 0.044 | 0.919 | 10.5 | 89.2 |
| | hinge | break 449 K, slopes 0.058 / 0.015 | 0.555 | -73.9 | 4.8 |
| | exp | tau 169 K, asymptote 24.0 | 0.573 | -71.0 | 7.7 |
| | quad | 0.0755, -1.32e-4 | 0.549 | -78.7 | 0 |

Exp minus hinge in AICc: -2.5 (10-15), +12.6 (10-22), -4.2 (pooled sweep days), +2.9 (full set). [Verified: `t169_fits.csv`.] Reading it: on the pooled sweep days the saturating form beats the hinge by 4.2 AICc points, which is mild support (a difference of 2 to 6 is usually called positive, not strong, evidence [Medium: rule of thumb, Burnham and Anderson 2002, recalled, unverified]). On the full set the hinge wins by 2.9, i.e. they are not distinguished. The quadratic has the same parameter count as the exponential and wins everywhere, so the data support "concave and flattening" but do not demand a true plateau. The quadratic's maximum is at about 609 K on the pooled sweep days (0.0724 / (2 x 1.17e-4) above 300 K), just beyond the data, and 10-22 alone reaches about 21 g/kg at 549 K (read from the figure) with a smooth bend. [High]

## 2. Tau across days, bootstrap
Case bootstrap (resample cases within each day, B = 2000, seed 0, percentiles 2.5-97.5 %):
| quantity | 10-15 alone | 10-22 alone | both days, common shape |
|---|---|---|---|
| tau (K) | 250 (217-293) | 204 (184-226) | 197 (182-220) |
| half-rise temperature 300 + tau ln2 (K) | 473 (450-503) | 441 (428-457) | 437 (426-453) |
| asymptote (g/kg) | 28.8 (27.2-31.0) | 25.7 (25.0-26.8) | 25.7 (25.0-26.8) |
| initial slope b/tau (g/kg/K) | 0.074 (0.070-0.080) | 0.075 (0.071-0.080) | 0.078 (0.074-0.082) |
| mean slope 300-350 K (g/kg/K) | 0.068 (0.064-0.071) | 0.066 (0.064-0.070) | 0.069 (0.066-0.072) |

Day bootstrap (resample the 9 days of the full set with their cases, B = 2000; one resample in 2000 hit the tau bound): tau 173 (96-248), asymptote 24.2 (20.3-27.9), b/tau 0.083 (0.072-0.12), 300-350 K slope 0.072 (0.065-0.092) g/kg/K, half-rise temperature 420 (367-472) K (medians with 2.5-97.5 % ranges). The full-set point estimates are tau 169, asymptote 24.0, b/tau 0.084.

Is tau stable between the days where the break was not? Partly. The initial slope is the same on both days (0.074 vs 0.075) and so is the 300-350 K mean slope; that is the stable part. Tau is 250 vs 204 K: log-ratio 95 % interval 0.02-0.39, P(tau15 > tau22) = 0.98, so tau still differs, by 22 %. In break-like units the half-rise temperature differs by 32 K (3-64 K) vs 43 K for the break, a modest reduction not an elimination. [Medium: the case bootstrap treats cases as independent, but the sweeps consist of about 6 set-point clusters of 4-5 repeats (see the figure), so the true uncertainty is larger, and the day bootstrap is the more honest interval.] The 10-15 asymptote is an extrapolation: that sweep stops at 478 K, where the fitted curve has completed only 1 - exp(-178/249) = 51 % of its saturation.

## 3. Truncation of the 10-22 sweep (and 10-15)
| day | range | n | hinge break (K) | tau (K) [16-84 %] | half-rise T (K) | asymptote (g/kg) [16-84 %] |
|---|---|---|---|---|---|---|
| 10-22 | full (<= 549) | 34 | 443 | 204 [195-213] | 441 | 25.7 [25.4-26.1] |
| | <= 478 | 25 | 413 | 304 [271-475] | 511 | 31.2 [29.3-40.6] |
| | <= 450 | 24 | 384 | 466 [395-597] | 623 | 40.2 [36.3-47.6] |
| | <= 420 | 20 | 391 | 992 (at bound) | 987 | 70 [45-71] |
| 10-15 | full (<= 478) | 27 | 400 | 249 [234-268] | 472 | 28.8 [28.0-29.8] |
| | <= 450 | 21 | 330 (grid edge) | 303 [255-375] | 510 | 32.0 [29.3-36.1] |

The break moved 30 K and 59 K (443 to 413 to 384). Tau moved +100 K and +262 K, and the asymptote from 25.7 to 31.2 to 40.2. In relative terms tau is not more truncation-stable than the break; in fact it is worse. The reason is generic: once the data stop before the curve has bent, tau and the asymptote are close to collinear (a straight line is tau -> infinity), so both are only fixed by the sampled range. The 300 K initial slope b/tau is the exception: 0.075 to 0.067 to 0.063 g/kg/K, a 15 % change. [Verified: `t169_truncation.csv`; the 16-84 % ranges there use 300 resamples.] This truncation result also bounds what the asymptote can claim: 10-22 samples up to 549 K, which is only 1.2 tau above 300 K.

## 4. What the paper can quote
Initial slope: robust. Half-rise temperature (or tau): usable with a wide interval. Asymptote: only as a model extrapolation. All from the full-set common-shape exponential with day offsets; intervals from the day bootstrap (2.5-97.5 %, which includes between-day scatter).
| quantity | point | 95 % interval | status |
|---|---|---|---|
| mean slope over 300-350 K | 0.072 g/kg/K (0.069 from the two sweep days) | 0.065-0.092 | [Medium] stable across days (0.066-0.068 per day) and truncations (0.063-0.075 as b/tau) |
| e-folding scale tau | 170 K (196 K on the sweep days) | 96-248 | [Low-Medium] differs 249 vs 204 K between sweep days and moves +49 % under truncation |
| half-rise temperature 300 + tau ln2 | 417 K (436 K on the sweep days) | 367-472 | same as tau |
| saturation level a + b | 24.0 g/kg (25.6 on the sweep days) | 20.3-27.9 | [Low] extrapolated beyond the data for most days; not identified under truncation |
| fraction of the 366 to 589 K rise done by 450 K | 0.53 (0.51 on the sweep days) | 0.48-0.65 | [Medium] |

The fitted rise from 366 K to 589 K is 14.5 to 21.5 g/kg (7.0 g/kg) on the full set, and 18.2 g/kg at 450 K. The fraction is more robust than tau (about 0.48-0.54 per day, the 10-22 truncated fits are not shown), but it is model dependent: the quadratic gives 0.62, the exponential 0.53. [Medium: quadratic value computed by hand from the coefficients in the table, not in the script output.] The saturating form therefore adds one honest statement: more than half of the rise has happened by 450 K, and the remainder arrives slowly. The data do not set a plateau level.

## Paper text
The NOx emission index rises almost linearly at about 0.07 g/kg per kelvin of fuel temperature between 300 and 350 K and bends over above roughly 400 K, so that about half of the rise between 366 and 589 K (7 g/kg) has taken place by 450 K. We describe this bend with a saturating exponential with a temperature scale of about 170 K (interval 100 to 250 K) and per-day offsets; unlike a two-segment fit, whose break moves between 400 and 444 K from one test day to the next and by 30 to 60 K when the sweep is truncated, the initial slope is the same on both sweep days. The saturation level implied by the fit, about 24 g/kg (20 to 28 g/kg), lies beyond most of the sampled range and should be read as an extrapolation. A quadratic fits the data slightly better than either form, so the data support a flattening response but do not by themselves demonstrate a plateau.

## Confidence summary
- [Verified] all table values (stored data, scripts as listed); exp beats hinge by 4.2 AICc on pooled sweep days, loses by 2.9 on the full set and 12.6 on 10-22 alone.
- [High] a quadratic is preferred over both; a linear fit is excluded (dAICc 89 to 165).
- [Medium] initial slope 0.07 g/kg/K and fraction ~0.5 by 450 K are stable across days and truncations.
- [Low] tau and the asymptote as fuel-physics constants: they move with the sampled range.
- Not done: day-block bootstrap for the sweep days (clusters share set points), a hinge bootstrap for AICc uncertainty, singleton days included.
