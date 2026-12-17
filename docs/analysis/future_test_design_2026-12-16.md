# Future test design: HEFA + synthetic aromatic kerosene (SAK) series, circuit-selective heating, tolerances and day budget (T156, revised T161)

Date 2026-12-15, revised 2026-12-16 with the test team's answers (T161). Author: test-design specialist (T156). Status: proposal for the user and the
test team; no model run, numbers from stored outputs and `data/processed/cases.csv` (quick cuts marked as such).
Confidence ladder: [Verified] = cited file or shown computation; [High]/[Medium]/[Low] = reasoned; [Guess] = unverified.

**What changed in this revision.** The test team's constraints are: (a) the fuel cannot be changed within a test day, (b) pure SAK and pure HEFA are on hand
and the target SAK loadings are 5 to 20 %, (c) the T3 conditions are in the test summary sheet, (d) heaters heat and cool under control but every
temperature change costs test time. Consequence: **no same-day fuel contrast exists**, so every fuel comparison is a day-to-day comparison. The design now
(i) puts Jet A on the first and last day as a reference, (ii) repeats HEFA on a second day to measure day-to-day repeatability inside one campaign,
(iii) uses few fuel-temperature levels per day, visited in one heating direction, and (iv) puts the pilot-versus-main question on single days, where the
contrast is within-day and the day effect cancels. The earlier options (a) two fuels per day and the fuel-change questions are withdrawn.

## 0. Answer in brief

- **Matrix (9 test days, one fuel per day, about 8-12 points each, 90 points):** Jet A reference (D1), HEFA neat (D2), HEFA + 20 % SAK (D3), HEFA + 5 % SAK (D4),
  HEFA + 10 % SAK (D5), HEFA neat repeat (D6), Jet A reference repeat (D7), then Jet A circuit-selective (D8) and HEFA circuit-selective (D9). Every
  fuel day uses the same fuel-temperature levels in heating order (366, 420, 480, 589 K, plus 450 K on the four reference days), phi 0.49 at every level and
  phi 0.45 and 0.37 at the two end levels; 2 MPa at the end levels on the reference days only (full table in Sec. 1.2-1.4). A 15 % blend is optional (+1 day).
- **What the new science changes [Medium: design reasoning].** The fuel-temperature response is a concave flattening whose transition is unresolved (F49, F50): the
  break sits at 400 K on one Jet A sweep day and 443 K on the other with nothing logged explaining it, and a smooth saturating or quadratic form fits as well
  as a hinge. So the design no longer chases a knee temperature. It places levels to define initial slope and curvature, and compares fuels by the
  366 -> 589 K rise and the initial slope on identical levels. The shape cannot separate atomisation from volatility (F51: linear in 1/T, which is both ln viscosity and
  ln vapour pressure); only the blend carrier (HEFA vs Jet A) at matched temperatures and the injector pressure-drop variation (X11 b) can, and the second is a rig question (Sec. 5).
- **Why Jet A bookends and HEFA repeats.** The fuels never shared a campaign (F48): the cross-campaign metering step is 4.6-5 % in phi, 0.10-0.12 in ln NOx, and the HEFA/Jet A NOx
  ratio is 0.978 in the same era against 0.91 across eras. A same-campaign Jet A and HEFA pair removes that step. Without a same-day contrast the day-to-day scatter is the noise floor; the
  repeat days measure it, and no blend ranking is read until D6 and D7 are in (Sec. 3).
- **Tolerances (unchanged):** phi +/- 0.003 for an uncorrected comparison (+/- 0.013 if corrected with the phi slope), T3 +/- 2 K around **758 K** (not correctable), p4 +/- 0.03 MPa
  (+/- 0.1 MPa if corrected with the exponent), fuel temperature +/- 5 K below 480 K and +/- 15 K above. T3 is the binding one (Sec. 2).
- **If days are cut:** D1 + D2 (the same-campaign fuel pair), then D8 (within-day, decisive for the circuit question), then D3 + D6 (largest SAK signal and the repeatability it needs) (Sec. 4).

## 1. Questions and the minimal matrix

### 1.1 What a HEFA + SAK series answers

| # | question | what the series measures | discriminating prediction | source of the question |
|---|---|---|---|---|
| Q1 | Does the NOx slope scale with aromatics? | Slope dEI_NOx/dT_fuel at phi 0.49 for HEFA neat, HEFA + 5 / 10 / 20 % SAK and Jet A (16.7 vol % aromatics) | Aromatics-driven: HEFA+SAK-high reaches Jet A's 0.041 g/kg/K. Carrier-driven (the paraffinic base sets volatility and viscosity): blends stay near HEFA's 0.024 | F13, F38; paper results (slopes 0.041 / 0.024 / 0.026) |
| Q2 | Is the flattening of the fuel-temperature response (the 'knee', 400-450 K) set by aromatics or by the carrier's volatility/viscosity? | Initial slope and curvature per fuel on identical levels (the break is not a fixed temperature, F49, F50) | If the curvature changes with aromatics at a fixed paraffinic carrier, aromatics (e.g. sooting/radiation or spray-chemistry coupling) matter; if it stays at HEFA's or tracks the D86 curve, a physical property does | F29 (break 449 K, 68 % 409-458 K; HEFA ~456 K [Low]); X6 |
| Q3 | CO ordering HEFA vs Jet A | ln EI_CO at matched phi and level per fuel day (fuels are on different days, so day effects enter) | In the existing matched band (phi 0.47-0.51, 1 MPa), quick cut of cases.csv: CO medians at <= 400 K HEFA 3.16 / Jet A 3.23 g/kg (n 15 / 46), above 470 K 2.77 / 2.28 (n 9 / 24). The ordering HEFA > Jet A shows only in the hot bin, from different days [Low]. Same-day fuel contrasts settle it | quick cut, this note |
| Q4 | The lean end | phi 0.37 at 366 and 589 K, 1 MPa only | At 1 MPa the measured Jet A lean rise is 4.4 g/kg on 4 hot cases over 2 days; the two-mode network gives +0.3 (F44). Does the lean rise also scale with aromatics? | F38, F44 |
| Q5 | Pilot vs main (circuit) | Main-only and pilot-only heating at phi 0.49 across the knee, T3 held | GS190 says the main carries the whole effect above ~430 K (main-only slope 0.0136 = both-heated 0.0139, F42). The series tests this for Jet A and HEFA and **below** the knee, where GS190 has only the T3-confounded first step | F41, F42, F43; X1 |
| Q6 | Dynamics | High-rate pressure on every point | Hodge et al. 2025 report an 825 Hz instability at low fuel temperature [unverified here, as cited in X2]. If the knee coincides with the instability disappearing, part of the effect is dynamics | X2, F31 |
| Q7 | Pressure exponent at 366 K and for HEFA | 2 MPa at 366 and 589 K, 1 MPa partners in the same day | Exponent lower at 589 than at 366 K if the extra NO forms in near-stoichiometric pockets, higher if post-flame (paper conclusion) | X3; paper pressure section |

**Why these loadings.** Jet A has 16.7 vol % aromatics and HEFA 0.1 % (paper fuel table, main.tex line 224) [Verified]. The test team has pure HEFA and pure SAK on hand and
wants SAK loadings between 5 and 20 %. The blends are therefore **HEFA + 5, 10 and 20 % SAK** by volume (optionally 15 %). The aromatics content of each blend is the loading times the
aromatics fraction of the SAK, and that fraction is not known to me [Guess: if the SAK is nearly all aromatics, 20 % SAK gives about 20 vol % aromatics, just above Jet A's 16.7 %; the
test team must supply it]. With 5, 10 and 20 % the series brackets Jet A on the high side only if the SAK is close to pure aromatics. Each blend must be characterised like the
existing fuels: aromatics (vol %), D86 distillation, density, viscosity at two temperatures, H/C or hydrogen content. Without them Q1/Q2 cannot separate aromatics from volatility [High].
A SAK blend at the aromatics of Jet A but with HEFA's carrier is what makes the separation possible [High: design logic]. Blend by volume or mass is a test-team choice; the
property sheet should state which.

**Reading the series with one fuel per day.** A fuel is a day, so every fuel contrast carries the day effect. Jet A day-bootstrap sd of the slope is 0.0052 on 12 days (F38), implying a
single-day slope sd of about 0.018 g/kg/K [Medium: equal day weights assumed], while the whole Jet A - HEFA slope difference is 0.017. If the blends move the slope linearly with
loading, the expected differences from HEFA are about 0.005 (5 %), 0.010 (10 %), 0.020 (20 %), taking 0.017 per 16.7 % [Low: linear interpolation, aromatics fraction of SAK unknown]. At a
day sd of 0.018 none of these is separable from day scatter; at 0.008 only the 20 % blend is, by about two sigma [Medium: arithmetic on the sd; 0.008 is an assumption]. The
within-campaign day sd is unknown, since existing days came from different campaigns, and the HEFA repeat (D2 vs D6) and Jet A repeat (D1 vs D7) measure exactly that. Compare
fuels on the 366 -> 589 K rise in ln EI and on the initial slope over identical levels, never on a break temperature (F49, F50).

### 1.2 Test points (one fuel per day, 1 MPa unless stated)

**Rule for the levels.** Heating one direction only (366 -> 420 -> 480 -> 589 K, all circuits together) costs three heater steps. Phi and p4 changes cost flow adjustments, not heater
time, so the phi and p4 variations are done at a level before the heaters move on. The levels are chosen for a concave, saturating curve whose transition is unresolved (F49, F50): 366 K
is the cold anchor shared with all existing data, 420 and 450 K sit in the steep part and the range where the two sweep days disagree about the break (400 and 443 K), 480 K starts the
flat part and 589 K ends it. On the reference days the 450 K level is added; the blend days omit it so that blend days stay short, and fuels are compared on the common four levels.
Randomised level order (earlier recommendation) is dropped: it would mean cooling steps and extra transitions. The drift confound is instead handled by the bookend days and a return to 366 K on the reference days.

| step | level (K) | points | applies to | what is set |
|---|---|---|---|---|
| 1 | 366 (cold) | phi 0.49; phi 0.45; phi 0.37; 2 MPa at phi 0.49 | all fuel days (2 MPa on reference days D1, D2, D6, D7 only) | phi 0.49 first, then the phi variations, then p4 |
| 2 | 420 | phi 0.49 | all fuel days | |
| 3 | 450 | phi 0.49 | reference days D1, D2, D6, D7 only | adds one point in the unresolved transition |
| 4 | 480 | phi 0.49 | all fuel days | |
| 5 | 589 (hot) | phi 0.49; phi 0.45; phi 0.37; 2 MPa at phi 0.49 | all fuel days (2 MPa on reference days only) | same order as step 1 |
| 6 | 366 (return) | phi 0.49 | reference days D1, D2, D6, D7 only, if the cool-down is acceptable | drift and hysteresis check, one cooling step |

Points per day: **reference days 12** (4 + 1 + 1 + 1 + 4 + 1), **blend days 8** (3 + 1 + 1 + 3). Phi 0.45 is the pilot's stoichiometric crossing at global phi 0.4515 (pilot share 0.3007,
phi_pilot = 2.21 phi; findings line 47, main.tex 613), where d ln EI/d phi changes from 6.3 to 2.8; phi 0.37 is the lean end (F38, F44) [Verified: cited]. The phi tolerance is
in Sec. 2; the phi and p4 setpoints are the ones of the earlier design.

### 1.3 Day matrix

| day | fuel | circuits | levels in order (K) | phi / p4 points | points | what the day decides |
|---|---|---|---|---|---|---|
| D1 | Jet A (reference, first) | all together | 366, 420, 450, 480, 589, 366 | phi 0.49 at each level; phi 0.45 and 0.37 and 2 MPa at 366 and 589 | 12 | Jet A baseline of this campaign; adjacent in time to the span check (T167); with D7 the Jet A day-to-day sd |
| D2 | HEFA neat | all together | 366, 420, 450, 480, 589, 366 | same as D1 | 12 | HEFA vs Jet A in one campaign (removes the F48 era step); Q1 slope contrast, Q3 CO ordering, Q4 lean, Q7 exponent |
| D3 | HEFA + 20 % SAK | all together | 366, 420, 480, 589 | phi 0.49 at each level; phi 0.45 and 0.37 at 366 and 589 | 8 | largest aromatics signal (Q1, Q2) read against D2 and D6 |
| D4 | HEFA + 5 % SAK | all together | 366, 420, 480, 589 | same as D3 | 8 | low end of the loading trend |
| D5 | HEFA + 10 % SAK | all together | 366, 420, 480, 589 | same as D3 | 8 | middle of the trend (a 15 % day may replace or add to it) |
| D6 | HEFA neat (repeat) | all together | 366, 420, 450, 480, 589, 366 | same as D1 | 12 | HEFA day-to-day repeatability; sets whether D3-D5 can be ranked |
| D7 | Jet A (repeat, last) | all together | 366, 420, 450, 480, 589, 366 | same as D1 | 12 | Jet A day-to-day repeatability and campaign drift (D1 vs D7), closing the span check |
| D8 | Jet A | selective, see below | pilots 450 / 589, main 589 / 480 / 450 / 420 | phi 0.49, 1 MPa, T3 held | 9 | Q5: pilot vs main below and above the unresolved transition, within day |
| D9 | HEFA neat | selective, as D8 | as D8 | as D8 | 9 | Q5 for the paraffinic fuel; lowest priority |

Total 90 points on 9 days (4 x 12 + 3 x 8 + 2 x 9 = 90; the reference days carry 48, the blends 24, the selective legs 18). Fuel order is interleaved on purpose: Jet A, HEFA, then the blends in the
order 20, 5, 10 so that a campaign drift is not aliased with SAK loading, then the repeats. High-rate pressure (>= 5 kHz, time-aligned with each emissions window, X2) on every point:
it costs no test points, only the instrument and the alignment.

**Selective days D8, D9 (heater order chosen to minimise transitions; phi 0.49, 1 MPa, T3 held).** The four cells of the circuit factorial are visited so that the main (large
flow) heater goes up once and then down in steps, and the pilots (small flow) only change twice:
1. both cold (366 / 366 K), 1 point.
2. pilot-only, pilots 450 then 589 K, main at 366 K: 2 points (tests F43: the networks' pilot channel is about twice too strong and GS190 implies a pilot contribution of ~0 above ~430 K).
3. both hot (589 / 589 K): 1 point.
4. pilots cooled to 366 K with the main left at 589 K: main-only 589 K, then the main cooled in steps to 480, 450, 420 K: 4 points.
5. both cold repeated (366 / 366 K): 1 point.
The heated-to-unheated gap is at least 100 K at every leg point (F41, F42). Why: no Jet A or HEFA main-only series exists. The only one is GS190, cases 284-288 (2022-08-12, phi 0.52,
main 366 / 427 / 477 / 532 / 603 K, pilots 310-350 K) [Verified: F41, cases.csv], and its first step was confounded by a T3 rise from 752 to 767 K, which with 0.0035-0.009 ln per K accounts for
a quarter to two thirds of the 0.19 ln step [Medium]. The step that would carry the below-knee information is unusable, so T3 must be held to +/- 2 K and 420 and 450 K must be included.
Cooling the main heater in steps (step 4) is the transition most likely to be slow; if the test team says it is, reverse step 4 and accept one more heating step (Sec. 5).

### 1.4 Totals

| item | days | points |
|---|---|---|
| reference days (Jet A x 2, HEFA x 2) | 4 | 48 |
| blend days (5, 10, 20 % SAK) | 3 | 24 |
| selective days (Jet A, HEFA) | 2 | 18 |
| **total** | **9** | **90** |

Optional: a 15 % blend day (+8, +1 day), or the 2 MPa pair also on the blend days (+2 per day) if Q1 shows a large aromatics effect.

## 2. Tolerances: how far a point may deviate from its setpoint

Two criteria. (a) The deviation moves ln EI_NOx by less than the replicate scatter, sigma_ln = 0.017 (paper reduction section,
fit.json nox_pooled 0.01723) [Verified]. (b) It moves ln EI_NOx by less than 10 % of the effect measured. The effect is the Jet A
366 -> 589 K rise, 48-69 % (abstract), i.e. 0.39-0.53 in ln; 10 % of the lower end is **0.040** [Verified: arithmetic].
For the above-knee segment alone the effect is about ln(20.5/18.4) = 0.11 (quick-cut medians at 440-470 and 520-560 K). 10 % of that
(0.011) is below sigma_ln, so there criterion (a) binds and replicates matter more than tolerances.

Sensitivities used (ln EI_NOx per unit):
- phi: d ln EI/d phi = 5.1 +/- 0.4 at 366 K, 3.7 +/- 0.4 at 589 K. On the pilot-lean side (phi < 0.45) 6.3 +/- 1.3 at 366 K and 5.7 +/- 0.5 at
  589 K; on the rich side 2.8 at 366 K (zone_no_budget.md table, lines 129-134) [Verified]. Worst case 6.3.
- T3: three estimates. (i) Regression at 589 K: 0.35 +/- 0.29 per 100 K = 0.0035 per K (main.tex appendix line 1091) [Verified, but
  not distinguishable from zero]. (ii) Standardised 1 MPa regression: coefficient 0.06 per sd, with sd(T3) = 7 K, gives 0.0086 per K
  (main.tex line 540) [Verified: arithmetic]. (iii) Zeldovich: d ln NO/d T3 = (E/R)/T_f^2 x dT_f/dT3, with E/R = 38,370 K (as used in F29,
  [unverified source]), dT_f/dT3 ~ 0.8-0.9, T_f 1880 K (mean flame) to 2450 K (stoichiometric pockets): 0.006-0.009 per K [Medium].
  Use **0.009 per K** (conservative, (ii) and (iii) agree).
- p4: exponent n = 0.57 (Jet A pairs; realistic range 0.5-0.6, uncertainty 0.05-0.10; main.tex pressure section) [Verified], so
  d ln EI = 0.57 d ln p4. Measured only at 589 K.
- Fuel temperature: below the knee 0.058 g/kg/K at EI ~15 g/kg gives 0.0039 per K. Above it 0.015 at ~19.5 g/kg gives 0.0008 per K
  (F29 slopes; EI from quick-cut medians 13.2 at 366 K, 17.1 at 400-440 K, 19.3 at 470-520 K, cases.csv) [Medium].
- Pilot fuel temperature in the legs: the pilot's share above ~430 K is ~0 for GS190 (F42). ASCENT gives "~2 g/kg" for the whole
  pilot heating (F41), i.e. <= 0.009 g/kg/K, about 0.0006 per K in ln [Low: one fuel, one presentation].
- Film flow: the carbon-balance EI is insensitive to the film as a diluent to within 0.4 % (main.tex line 304) [Verified]. Its effect on
  NOx through combustion was never varied [Low]. CO is set by the film in the model (L_e dominates CO), so CO is more film-sensitive
  than NOx [Medium].

| condition | tolerance for < 1 sigma replicate (0.017) | tolerance for < 10 % of the effect (0.040) | correctable afterwards? | source |
|---|---|---|---|---|
| phi (global, metered) | +/- 0.003 (lean side, 6.3); +/- 0.0033 at 366 K (5.1); +/- 0.0046 at 589 K (3.7) | +/- 0.006 (6.3); +/- 0.008 (5.1) | Yes, with phi as a covariate (in-band slope known to +/- 0.4-1.3): residual = dphi x 1.3 stays < 0.017 up to **+/- 0.013**. Never let a point cross phi 0.45, where the slope changes from 6.3 to 2.8 | zone_no_budget.md Q3 table; paper replicate rule |dphi| <= 0.01 |
| T3 | **+/- 2 K** (0.009/K); +/- 5 K if (i) is right | +/- 4.4 K; +/- 11 K with (i) | No: the coefficient is not identified (0.35 +/- 0.29 per 100 K). Hold it; this is the binding condition | main.tex lines 540, 1091; Zeldovich [Medium]; case 284 |
| p4 | +/- 3.0 % = +/- 0.03 MPa at 1 MPa | +/- 7 % = +/- 0.07 MPa | Yes with n = 0.57 +/- 0.1: residual 0.1 x dp/p < 0.017 up to **+/- 17 %**; at 366 K n is unmeasured (X3), so keep +/- 0.05 MPa there | main.tex pressure section; replicate rule |dP4| <= 0.03 MPa |
| fuel temperature (level setpoint) | +/- 4.4 K below 480 K; +/- 21 K above | +/- 10 K below; (above: a sigma limit, see text) | Partly: the logged value is used in the fit. The setpoint matters for knee placement: +/- 5 K below 480 K, +/- 15 K above | F29 slopes; quick-cut EI |
| unheated circuit in the legs (at 366 K) | +/- 28 K (pilot, from ~2 g/kg) | larger | Yes, logged | F41, F42 [Low] |
| circuit coupling in the legs | heated-to-unheated difference >= 100 K at every leg point (F41 used > 40 K as "decoupled"; within-day regressions failed at corr 0.91-0.999, F42) | | No | F41, F42 |
| film flow ratio (set 1 ~32.8 %, set 2 ~14.7 % of air, medians cases.csv) | not quantified; hold +/- 1 percentage point and log it | | No measured NOx sensitivity [Low] | main.tex line 304; quick cut |
| pilot fuel split / pilot air share | same setting as the existing data (pilot fuel share 0.30); no numeric tolerance available | | No: it moves the pilot crossing (phi 0.45) | findings line 47; paper sensitivity ranking (a_pilot second) |
| CO (for reference) | d ln CO/d phi = -21.7 at 366 K gives +/- 0.003 in phi for sigma_ln,CO = 0.059 | | | zone_no_budget.md; replicate sd 0.059 |

**What can be shared with other rig users.** Phi and p4 are flexible: a point within +/- 0.013 in phi and +/- 10 % in p4 of the
setpoint (on the same side of phi 0.45) can be corrected to the setpoint with residual error below sigma_ln. The ladder levels at 366,
480 and 589 K are also flexible (+/- 15 K above 480 K). **Not flexible:** T3 (+/- 2 K), the pilot split, the film ratios, the fuel,
and the circuit temperatures in the selective legs. So another user's point at, say, phi 0.47-0.51, 0.95-1.05 MPa and the same T3,
split and film can stand in for block A. A point at a different T3 or split cannot. Agreeing a common T3 and split with the other users
is therefore the single most useful step for sharing [High].

**T3 set point (new).** The test summary sheet is not readable from this session (/Volumes/kaysert gives permission denied), so the nominal T3 is taken from `data/processed/cases.csv`
[Verified: computed 2026-12-16]. In the matched band (phi 0.46-0.52, 2025-26, Jet A and HEFA, n 120) T3 has median 758 K (Jet A 758.1, HEFA 757.5 K); 112 of 120 cases lie within 748-768 K and 63
at 757.5-762.5 K; the per-day medians run 755-764 K. At 1 MPa (115 of 120 cases) that is the one nominal condition used, so the design setpoint is **T3 = 758 K +/- 2 K**. The earlier
Jet A days sit up to 6 K higher (2025-10-22 763.7 K, 2025-10-29 762.5 K), so a T3 of 758 K also puts the new days next to the 2026 sweeps (757.7-758.7 K). The sheet should confirm the nominal
value, and, because the T3 at 2 MPa is not in the existing data, the T3 for the 2 MPa points (Sec. 5). Phi 0.30-0.52 and p4 0.5-1.0 MPa also occur in the earlier days; the design uses the 1 MPa band only.


## 3. Day budget

Historical rate [Verified: cases.csv, reduced cases with EI_NOx]: 256 cases on 21 days, median **9 per day** (IQR 5-13, mean 12.2). The three 2026 days (continuous fuel-temperature
sweeps) gave 34, 26 and 33 points. Every one of the 39 test dates in cases.csv ran **one fuel only**, and the test team confirms that a fuel cannot be changed within a day.
The design is therefore built on **one fuel per day, 8-12 points** (the historical mean to the 2026 rate, with each point a heater-stable level), 9 days, 90 points.

| scenario | days | points | comment |
|---|---|---|---|
| minimum (priority 1-2, Sec. 4) | 3 | 33 | D1, D2, D8 |
| core (priority 1-4) | 5 | 53 | D1, D2, D8, D3, D6 |
| full as designed | 9 | 90 | |
| plus a 15 % blend | 10 | 98 | |

**The day-effect problem, restated for one fuel per day.** The within-day precision from replicate scatter is good: 6 levels, sigma 0.27 g/kg (0.017 x 16 g/kg), Sum (T - Tbar)^2 = 31,500 K^2 give
a slope se of 0.0015 [Verified: arithmetic]. The day, not the points, limits any fuel contrast: single-day slope sd about 0.018 [Medium], and quick per-day slopes in the matched band
agree (Jet A 0.047, 0.006, 0.053, 0.041; HEFA 0.023, 0.050; quick cuts with no flag filter [Low]). F49 adds that the same fuel gave breaks of 400 and 443 K a week apart with logged T3, phi,
air, split and film within a few percent. Three consequences for the design.
- **Within-day contrasts are the strong ones.** The circuit factorial (D8, D9), the phi variation and the 2 MPa pair are within-day, so the day effect cancels. These are the results to
  rely on.
- **Across-fuel contrasts need repeats.** HEFA twice (D2, D6) and Jet A twice (D1, D7), in one campaign, give the first estimate of the day-to-day sd under common conditions. Decision rule
  [Medium: design reasoning]: if the repeat pairs differ in slope by less than about 0.008, the 20 % blend (expected +0.020) and the loading trend across 5, 10, 20 % can be read; if
  they differ by about 0.018 or more, the blend days give only a trend that is below 1 sigma and the SAK question stays open, which is itself a finding.
- **Compare at identical levels and with the carbon-balance closure logged every day.** The F48 metering step was a campaign step (the era); within one campaign a closure check on each day
  (CO2, O2 closure, the F26 signature) is what shows that a day's offset is the rig rather than the fuel.
**Span check.** The NO, NO2, CO and CO2 span check at exhaust levels (T167, a January rig task) should be done just before D1 and repeated after D7, so that the Jet A bookend days also bracket the
instrument calibration. A different calibration between fuels would otherwise be a fuel effect (F48) [High: follows from the 4.6-5 % one-sided step].

## 4. If days are cut (priority order)

1. **D1 Jet A and D2 HEFA (2 days, 24 points).** The same-campaign fuel pair, first and cheapest: it replaces the cross-campaign comparison that F48 shows is biased, gives the CO ordering and the lean end
   and the 2 MPa pairs on both fuels. The Jet A day is needed even though Jet A is not new, because the day effect makes an older Jet A day unusable as a comparator.
2. **D8 Jet A selective (1 day, 9 points).** The decisive circuit experiment named in rounds 5 and 6, within-day, so it does not depend on the repeatability the cut days would have given.
3. **D3 HEFA + 20 % SAK and D6 HEFA repeat (2 days, 20 points).** The largest expected aromatics signal, read against two HEFA days. Without D6 the blend contrast cannot be separated from day scatter.
4. **D7 Jet A repeat (1 day, 12 points).** Closes the Jet A bookend and drift; the second most useful repeatability estimate.
5. **D5 (10 %) and D4 (5 %).** Fill the loading trend. If only one, take 10 %.
6. **D9 HEFA selective.** Lowest priority; F42 and the model question are answered on Jet A first.
At 4 days: D1, D2, D8 and D3, accepting that D3 is then read against one HEFA day at about one sigma. At 5 days: add D6 (D1, D2, D8, D3, D6, 53 points). The high-rate pressure
log (X2) goes on every point of every day kept.

## 5. Open questions for the user / test team
Answered by the test team (2026-12-16): fuel changes within a day are not possible; pure SAK and pure HEFA are available, target SAK loadings 5-20 %; T3 conditions are in the test summary sheet;
heater changes cost test time. Remaining:
- **SAK properties.** What aromatics fraction, D86, density, viscosity and H/C does the pure SAK have? Without the aromatics fraction the vol % aromatics of the 5, 10 and 20 % blends cannot
  be stated, and Q1 cannot be tied to Jet A's 16.7 %. Are the blends made by volume or mass, and can the lab measure each blend rather than compute it?
- **Heater times.** How long (minutes) does one heating step of 366 -> 420, 420 -> 480, 480 -> 589 K take to stabilise, and how long does the return to 366 K and the stepwise cool-down of the
  main take? That decides whether the 12-point reference day is feasible, whether the return-to-366 K step is kept, and whether the selective day should cool the main or heat it.
- **Heating order.** Are the circuit heaters able to run independently (main 589 K, pilots 366 K), and is cooling controlled equally on both circuits?
- **Fuel change between days.** Flush and line-purge procedure between HEFA, a blend and Jet A: how many days apart do blend days need so that the previous fuel is gone from lines and heaters?
  Can the fuel be changed overnight, so that every day is a full day of one fuel?
- **Set points.** The nominal T3 (758 K from cases.csv) and pilot split (0.30), film ratio (set 1 about 32.8 %, set 2 about 14.7 %, quick cut) from the sheet; the T3 achievable at 2 MPa; and whether other users share the days
  at the same T3, split and film (Sec. 2).
- **Injector pressure drop (X11 b).** Can the injector pressure drop be varied at fixed fuel temperature, phi 0.49 and p4 1 MPa (for example by an alternative injector or a changed
  pilot/main fuel split), at 366 and 480 K? It is the only measurement of this design that separates atomisation from volatility on one fuel (the shape alone cannot, F51); if yes it
  adds about 4 points to a Jet A day.
- **Days and order.** How many test days are available, and is the Jet A-first, Jet A-last bookend with a span check before D1 and after D7 acceptable?
- **Closure.** Can the FTIR and O2 closure (CO2, O2) be checked at the start of each day, to catch a day-level metering step as in F26?

## Sources
F13, F25, F29, F38, F41-F44 (docs/findings.md); F48-F51 (T166, T168-T170 in docs/analysis/reviewer_2026-12-16/); X11 and the test-team constraints (docs/paper_tracking/future_testing.md);
docs/analysis/reviewer_2026-12-15/zone_no_budget.md (phi-slope table); docs/paper_ideal/main.tex (abstract line 120, fuel table line 224, film line 304, reduction lines
321-324, results line 540, pressure section line 621 and appendix lines 1087-1091, phi crossing line 613); round 5 and round 6 review syntheses (docs/paper_sections/);
data/processed/cases.csv (quick cuts in this note, computed 2026-12-15 and 2026-12-16).
