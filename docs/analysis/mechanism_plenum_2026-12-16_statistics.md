# D41 plenum, specialist 3: what contrasts the 262 cases contain, and their power

2026-12-16. Data: `data/processed/cases.csv` joined to `emissions_cases.csv` (run 2026-12-08_0f94eda) via `case_manifest.csv` (262 cases, 21 days; 224 pilot-and-main, 38 pilot-only). Scratch scripts were run from /tmp (not kept); every number below is a computed count or regression on those files unless tagged otherwise. "Day-level sd" means the sd of per-day fuel-temperature slopes, because the day is the unit that carries campaign, era and metering offsets (T166).

## Bottom line

1. Within a day, fuel temperature is collinear with almost everything else the rig logs (T_main - T_pilot r 0.94-0.99, T3 0.6, film flow 0.8, P4 0.5). The only operating variables that are genuinely independent of fuel temperature are phi (6 sweep days) and the day-to-day offsets. [Verified, computed]
2. Three contrasts in the data can separate circuit and property mechanisms at all: the pilot-only series (one clean day, n 9), the GS190 main-only series (one day, n 5) and the hot-level pressure pairs (3 days, 16 cases, hot end only). Each is a single-day or hot-only contrast, so none has a day-level sd. [Verified, computed]
3. The fuel comparison (HEFA vs Jet A, GS190 vs Jet A) has about 45 % of the slope as its minimum detectable difference, so only a gross property effect can show. [Medium, power arithmetic below]

## Contrast table

Pilot-and-main (pm) cases unless stated. Ranges are over the 1 MPa, T_fuel <= 480 K cases unless stated. "r" is the median within-day |r| with T_fuel_avg over the 11 sweep days with n >= 8 and a T range > 60 K (166 cases).

| variable | range in data | n cases, days | independent of T_fuel? (within-day r) | confounded with |
|---|---|---|---|---|
| T_fuel_avg | 291-596 K | 262, 21 | (the factor) | day, era, fuel |
| phi_metered | 0.33-0.61 (pm); 0.26-0.31 (pilot-only) | 223 pm | yes, median r 0.18 (0.01-0.58). Sweeps of >= 0.10 phi at fixed T on 4 cold days (GS190 08-05, HEFA 11-12, Jet A 2021-04-21, 2022-06-28; n 12, 10, 12, 10) and 3 hot days (GS190 08-16 n 8, Jet A 2022-07-01 n 6, HEFA 11-12 n 4) | the 26-case 2026-10 sweeps hold phi at 0.505, so they carry no phi information |
| T_main - T_pilot primary | -20 to +261 K | 223, 15 days | no, median r 0.94; 13 of 15 days r > 0.8. Residual sd after T_avg is 1-15 K | T_avg. Exceptions: GS190 08-05 and Jet A 2022-07-01 (r 0.16, 0.14: both circuits equal, dT ~ 0), GS190 08-12 main-only (dT 46-261 K) |
| T_pilot vs T_main as separate axes | as above | | same as above | T145: r 0.91-0.999 per day |
| pilot fuel split | 28.8-31.5 % | 223 | partly, median r 0.39 | range 2.7 points, essentially a constant |
| pilot primary/secondary split | 15.8-44.2 % | 223 | partly, median r 0.47 | day (which days carry the extremes was not checked) |
| T3 | 713-786 K | 223, 18 | no, median r 0.62 (0.04-0.94). T3 within-day range is 3-47 K | T_fuel (heated line warms rig, T145/T168); also era (2022-07-06 sits at 783 K) |
| P4 | 0.91-1.03 MPa (1 MPa), 1.81-2.02 MPa (2 MPa) | 207 / 16 | 1 MPa: no (median r 0.51, 12 kPa day offsets); 2 MPa: all cases at 578-591 K | fuel temperature (all 2 MPa cases are hot), day |
| air flow | 0.57-1.20 kg/s | 223 | median r 0.34 | probably the 2 MPa days (max 1.20 kg/s, not checked) |
| film flow | 0.18-0.39 kg/s | 223 | no, median r 0.80, 0.99 on the 2026-10 sweeps | T_fuel (F49: r -0.99) |
| fuel identity | Jet A 166, HEFA 66, GS190 30 | 262 | n/a | era: GS190 2022 only (3 days + 08-12), HEFA 2025-26 only (3 days); never the same campaign (F48) |
| mode | pm 224, pilot-only 38 | 21 | n/a | phi 0.26-0.31 vs 0.33-0.61, T3 600-730 K vs 713-786 K |

## The five requested contrasts

### (1) Operating variables independent of fuel temperature
Only phi (and day, era, fuel) vary without tracking T_fuel. Everything else is within-day collinear or constant to a few percent (pilot split 28.8-31.5 %, air flow constant at 0.588 kg/s on the sweep days). The consequence for mechanism work: a within-day regression cannot attribute the NOx rise to pilot, main, T3 or film flow, because the design matrix has no off-diagonal. At r = 0.97 the variance of a coefficient is inflated by 1/(1-r^2) = 17 (se x4), at 0.99 by 50. [Verified, computed]

### (2) Pilot-only series: 38 cases, 6 days (Jet A 3, HEFA 3); 33 usable on 4 days
Fuel heated with only the pilots burning (main circuit 292-325 K, phi 0.26-0.31, EI_NOx 3.9-6.0 g/kg). This is the one contrast that isolates the pilot circuit. Two caveats cut its power:
- On three of the four usable days T3 moves with fuel temperature (r 0.97-1.00): Jet A 2026-10-15 (T 349-359 K only, T3 +29 K) and HEFA 2026-10-19 (T 349-386 K, T3 +86 K) are T3 sweeps, not fuel temperature sweeps. Their NOx rise implies a T3 sensitivity of ln NOx of 0.0029-0.0033 per K [Medium, 2 days, fuel temperature span small]; Jet A 2025-10-29 (T 339-472 K, T3 +66 K) is mixed.
- Only HEFA 2025-11-12 (n 9, T 298-507 K) has T3 effectively flat (627-635 K): NOx 3.91 to 4.39 g/kg, slope 0.0023 g/kg/K, ln slope 0.054 +- 0.004 per 100 K (OLS se, within-day; no day-level sd exists for a single day). The phi drift on that day (0.300 to 0.287) lowers NOx by roughly 4.9 x 0.013 = 6 % in ln, so the pilot-only effect is, if anything, understated [Medium: phi sensitivity taken from the pilot-and-main sweeps].
- Pooled across the 4 days with day offsets, n 38: ln NOx per 100 K = 0.133 +- 0.018 without T3, 0.097 +- 0.014 with T3, 0.102 +- 0.006 with T3 and phi (demeaned T-T3 correlation 0.45; se are OLS, optimistic). [Verified, computed; Low-Medium as an estimate since T3 coefficient is identified by the 2 T3-sweep days]
- The pilot-and-main ln slope for comparison is 0.29-0.35 per 100 K (see 3 below). So heating the pilots alone gives about 0.05-0.10 per 100 K, i.e. one sixth to one third of the pilot-and-main response. This agrees in direction with T145/F43 (main-only heating reproduces the whole slope). [Medium: different flame, phi 0.29, different baseline]
- UHC and CO respond strongly in pilot-only (HEFA 11-12: ln UHC -0.75, ln CO -0.12 per 100 K; Jet A 10-29: -0.81, -0.36), so fuel temperature does change pilot burnout at T3 fixed. [Verified, computed]

What it isolates: the pilot circuit's own contribution at pilot-only phi. What it cannot: the pilot's contribution in the full flame (different phi and T3), and whether the main circuit has its own temperature effect (the main is cold).

### (3) GS190 main-only series (2022-08-12): n 5, one day
Cases 284-288: T_main 366 to 603 K, pilots 309-350 K (flat above case 285), T3 752-769 K, phi 0.520-0.527. EI_NOx 14.86 to 20.36 (+5.50 g/kg), slope 0.0136 +- 0.0008 g/kg/K over 427-603 K (T145). Case 288 is drift-flagged. [Verified, T145, rechecked from data]
- NO2 rises 1.08 to 1.23 (+0.15, 3 % of the NOx rise). UHC is ~0 throughout (-0.06 to -0.01), CO falls 1.67 to 0.86.
- Power: n 5, one day, so there is no day-level sd. The within-day se (0.0008) is nominal and ignores era and metering offsets (day sd 0.021 for GS190 per T166, i.e. 20 times the within-day se). The result is a clean existence statement (main heating alone raises NOx, about 50 % of the both-heated rise: 0.0136 vs 0.0139 at the same phi and P3) but it carries no replicate for the claim that the pilot contribution is zero. On the same fuel, not Jet A (T145: proxy mechanism). [Medium]
- Wedge: the contrast requires the pilots at 310-350 K while the main goes 366-603 K, and this has been done once, on one fuel.

### (4) Pressure days: 16 cases at 1.81-2.02 MPa, 3 days (Jet A 2021-05-13 n 6, 2022-07-06 n 5; GS190 2022-08-17 n 5)
All 16 cases sit at 578-591 K. No 2 MPa case is cold. Therefore the fuel-temperature slope at 2 MPa cannot be computed, and a slope-vs-pressure scaling test is not possible; only the pressure effect at the hot end is. At fixed phi, hot cases (T > 560 K, n 38 with 1 MPa partners on 5 days):
- ln EI_NOx = a + b phi + c ln(P4/1 MPa): c = 0.558 +- 0.056 (Jet A n 25), 0.542 +- 0.112 (GS190 n 13), 0.540 +- 0.058 pooled (OLS se; day offsets not removed, so inflated confidence). [Verified, computed; Medium]
- This is the NOx-pressure exponent at 585 K. The cold-end exponent is unmeasured: 1 MPa cold P4 spans only 0.91-1.03 MPa (ln span 0.12), so a cold exponent has no leverage.
- Meaning: a spray mechanism acts through penetration and atomisation, which depend on injection pressure drop and air density, so the temperature effect could scale with P. Whether it should be additive or multiplicative with the pressure dependence is a model choice, not a measurement. The data can only say the hot-end NOx scales as P^0.55 like a standard NOx-pressure law, which is neutral on mechanism. [Low-Medium; the spray scaling prediction is not tabulated in the docs and is my reasoning]

### (5) HEFA vs Jet A at matched temperature
- Property contrast: HEFA-SPK is aromatic-free with lower density and higher H/C than Jet A [Medium, general knowledge of the fuel class; lot certificates are requested in docs/data_request.md and not in cases.csv, so the numbers are not in hand]. The volatility and viscosity difference between these lots is not tabulated, so a property-to-NOx mapping cannot be built from the data alone.
- Day-level contrast, band cases, ln slope per 100 K with phi control, T <= 480 K, 1 MPa: Jet A 7 days (n 92) mean 0.35, sd 0.07; HEFA 3 days (n 34) mean 0.29, sd 0.08 (se within day 0.03). Difference -0.06 +- 0.06 (sd of the difference of means = 0.075 x sqrt(1/7 + 1/3) = 0.052). [Verified, computed; the two noisiest 2020-22 Jet A days sit on other injector configurations]
- Minimum detectable difference at 80 % power, alpha 0.05 two-sided: about (t 2.3 + 0.9) x 0.052 = 0.17 ln per 100 K, about 50 % of the Jet A slope. In T166's absolute terms (g/kg/K, band) the day sd of 0.016 gives a difference 0.017 +- 0.017, MDE about 0.05, larger than the whole HEFA slope of 0.024. [Medium: assumes the day sd is stable at k = 3]
- Level contrast at matched phi, same era: NOx ratio 0.978 +- 0.03 (T166, 3 days), i.e. no difference, consistent with HEFA not changing the NOx level at 3 % resolution.
- Era confound: the fuels never shared a campaign; HEFA only has same-era Jet A on 2025-26 days (4-5 Jet A days) (F48).

### (6) NO2/NOx and UHC as extra responses (Jet A, GS190 and HEFA sweep days, matched band, per-day linear slope vs T_fuel, 8 days)
- NO2 slope 0.0003-0.0027 g/kg/K against NOx slope 0.030-0.063 (Jet A and HEFA 2026-10-19); NO2 carries about 3-5 % of the NOx rise. NO2/NOx median 0.083 (Jet A), 0.084 (GS190), 0.125 (HEFA). Jet A bin means by T_fuel: NOx 11.0, 14.2, 17.1, 19.4, 20.1 g/kg; NO2 1.04, 1.17, 1.26, 1.38, 1.40 (290-340 ... 490-600 K). NO2 is 9.5 % of NOx at 315 K and 7.0 % at 545 K. [Verified, computed]
- Day-level correlation of NO2 slope with NOx slope: r 0.63 (8 days), 0.23 on the 5 Jet A days. Those correlations are not distinguishable from zero at 5-8 points (r of 0.63 at n 8 has p about 0.09). UHC slope vs NOx slope: r 0.52 (0.55 Jet A), same caveat.
- UHC in the matched band is about 0.04-0.11 g/kg and flat (bin means 0.088 to 0.041), with the lowest bins sitting at the knee; its slope is dominated by a single Jet A day (2025-09-30, 0.0014). So it carries no information about the NOx mechanism in the pilot-and-main band, but it responds strongly in pilot-only (above). [Verified, computed]
- NO2 as a mechanism discriminator: NO2 forms by HO2 + NO and is quenched in hot zones, so a rising NOx from hot, high-residence-time zones should lower NO2/NOx, while a rise from added fuel-rich-to-lean mixing at lower temperature would hold or raise it. The data show NO2/NOx falling slightly (9.5 to 7.0 %). [Low: reasoned from kinetics, not cited; verify against Lefebvre or a sampling-line-corrected NO2 study before use]

## Analyses possible now, with expected power

| # | analysis | what it separates | n, days | power at the day-level sd |
|---|---|---|---|---|
| A | Pilot-only fuel-T slope at flat T3 (HEFA 2025-11-12, plus T3-adjusted pooled fit) vs pilot-and-main slope on same-era days (HEFA 11-12, 2026-10-19) as a ratio | pilot-circuit share of the NOx rise | 9 + 38 pilot-only; 25 pm same fuel | pilot share estimated 0.05-0.10 per 100 K against 0.29; ratio resolvable to about +-0.05 within day, but a single flat-T3 day, so no day-level sd and no Jet A replicate (the Jet A pilot-only days are T3 sweeps). Detects "pilot share < 1/3" now; cannot place it between 10 % and 30 % |
| B | Per-day regression on T_main and T_pilot separately, pooled across days with dT ~ 0 (GS190 08-05, Jet A 2022-07-01) and days with dT up to 100 K (2026-10) with the main-only anchor (GS190 08-12) | main vs pilot attribution | 3 + 15 days | dT is collinear with T_avg (r 0.94 median), VIF 17-50, so only the cross-day contrast and the main-only day carry information; nominally detects a pilot coefficient of about 0.4 times the main coefficient only if pooled over 6+ days with era controls [Low] |
| C | Slope sd and rise vs pressure at hot only (2 MPa vs 1 MPa pairs, phi matched) | whether the pressure exponent at hot is 0.55 | 38 cases, 5 days | c = 0.54 +- 0.06; resolves exponent differences > 0.12. Neutral for the mechanism, so a null (not mechanism-informative) |
| D | HEFA vs Jet A slope contrast | fuel property effect | 3 vs 7 days | MDE 0.17 ln/100 K (50 % of slope): rules out a property effect of more than half the slope, i.e. only grossly different fuels |
| E | T3 sensitivity from pilot-only (0.003 per K in ln NOx) applied to pilot-and-main | whether T3 drift (3-47 K per day) fakes a fuel-T slope | 33 | 3-47 K x 0.003 = 1-14 % in ln NOx against a 60 % rise (the fuel-T rise of ln slope 0.30 per 100 K over 200 K): T3 can explain at most about a quarter of the rise on the worst day and a few percent on the sweep days. [Medium] |
| F | T x phi interaction from the 4 cold and 3 hot phi-sweep days | whether the slope depends on stoichiometry (F13: 0.048, 0.042, 0.077 across phi bands) | 7 days, 63 cases | slope ratios resolvable at 20-30 % (se 0.02-0.03 ln per 100 K within day) |

## Not possible with this data

- Slope at 2 MPa and any pressure-by-temperature interaction (no cold 2 MPa case; all 16 at 578-591 K).
- Pilot-only replicated at flat T3 on a second fuel or day (the Jet A pilot-only days are T3 sweeps) and any pilot-only slope with a day-level sd.
- A main-only replicate on Jet A or HEFA (one GS190 day, n 5).
- Separation of primary and secondary pilot circuits (r 0.95-1.00 within day; HEFA 11-12 gives 0.0011 +- 0.0005 vs 0.0012 +- 0.0005, indistinguishable).
- A property-resolved fuel comparison (viscosity and distillation not tabulated; era confound makes cross-era ratios carry the 4.6-5 % one-sided metering step).
- Instability or acoustic mechanisms (only a 100 Hz P4 record; T168).
- An independent swing in film flow or air flow versus fuel temperature (film flow constant to 1 % on the sweep days and r -0.99 with T_fuel).

## Confidence summary

- [Verified, computed] counts, ranges, per-day and pooled regressions, pressure exponent, NO2 and UHC slopes, correlations.
- [Medium] pilot-only share 0.05-0.10 per 100 K (one flat-T3 day), T3 sensitivity 0.003 per K, power figures (assume a stable day sd at 3 days).
- [Low] NO2 kinetic reading, attribution power in analysis B, spray scaling with pressure.
- Not verified: the HEFA and Jet A property differences (certificates pending) and the Walther viscosity values in F51.
