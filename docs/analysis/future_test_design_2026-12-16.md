# Future test design: HEFA + synthetic aromatic kerosene (SAK) series, circuit-selective heating, tolerances and day budget (T156)

Date 2026-12-15 (file dated for the 2026-12-16 board). Author: test-design specialist (T156). Status: proposal for the user and the
test team; no model run, numbers from stored outputs and `data/processed/cases.csv` (quick cuts marked as such).
Confidence ladder: [Verified] = cited file or shown computation; [High]/[Medium]/[Low] = reasoned; [Guess] = unverified.

## 0. Answer in brief

- **Matrix:** four fuels (HEFA neat, HEFA + SAK at about 8 and about 20 vol % aromatics, Jet A reference) x six fuel temperatures
  (366, 420, 450, 480, 530, 589 K) at phi 0.49 and 1 MPa, plus phi 0.37 and 0.45 at 366 and 589 K, plus two end-of-day repeats:
  12 points per fuel. Circuit-selective legs (main-only, pilot-only; 420/450/480/589 K; phi 0.49; T3 held) on Jet A and HEFA,
  and a 2 MPa pair (366 and 589 K) on both. 72 points in total, all with high-rate pressure logging.
- **Tolerances:** phi +/- 0.003 for an uncorrected comparison, T3 +/- 2 K (not correctable), p4 +/- 0.03 MPa (or +/- 0.1 MPa if the exponent
  is used to correct), fuel temperature +/- 5 K below 480 K and +/- 15 K above. T3 is the binding one. Phi and p4 are the flexible
  conditions that can be shared with other rig users (table in Sec. 2).
- **Days:** the past rate is 9 reduced cases per day (median, 21 days; IQR 5-13). The 2026 sweep days reached 26-34. That gives
  **6 days at about 12 points per day, or 3 days at the 2026 rate**. A single day per fuel cannot resolve the aromatics question on the
  slope, because the day-to-day slope scatter (about 0.02 g/kg/K) is as large as the Jet A - HEFA difference (0.017). Either run two
  fuels on the same day or give each blend two days (Sec. 3).
- **One day only:** Jet A circuit-selective heating across the knee with T3 held and high-rate pressure (the reviewers' decisive test),
  then HEFA + SAK-high if a fuel change is possible on the day (Sec. 4).

## 1. Questions and the minimal matrix

### 1.1 What a HEFA + SAK series answers

| # | question | what the series measures | discriminating prediction | source of the question |
|---|---|---|---|---|
| Q1 | Does the NOx slope scale with aromatics? | Slope dEI_NOx/dT_fuel at phi 0.49 for 0.1 / ~8 / 16.7 / ~20 vol % aromatics | Aromatics-driven: HEFA+SAK-high reaches Jet A's 0.041 g/kg/K. Carrier-driven (the paraffinic base sets volatility and viscosity): blends stay near HEFA's 0.024 | F13, F38; paper results (slopes 0.041 / 0.024 / 0.026) |
| Q2 | Is the knee near 450 K set by aromatics or by volatility/viscosity? | Break location of a two-segment fit per fuel, with levels placed around the knee | If the break moves with aromatics at a fixed paraffinic carrier, aromatics (e.g. sooting/radiation or spray-chemistry coupling) matter; if it stays at HEFA's (~456 K) or tracks the D86 curve, a physical property does | F29 (break 449 K, 68 % 409-458 K; HEFA ~456 K [Low]); X6 |
| Q3 | CO ordering HEFA vs Jet A | ln EI_CO at matched phi and level for all four fuels on the same days | In the existing matched band (phi 0.47-0.51, 1 MPa), quick cut of cases.csv: CO medians at <= 400 K HEFA 3.16 / Jet A 3.23 g/kg (n 15 / 46), above 470 K 2.77 / 2.28 (n 9 / 24). The ordering HEFA > Jet A shows only in the hot bin, from different days [Low]. Same-day fuel contrasts settle it | quick cut, this note |
| Q4 | The lean end | phi 0.37 at 366 and 589 K, 1 MPa only | At 1 MPa the measured Jet A lean rise is 4.4 g/kg on 4 hot cases over 2 days; the two-mode network gives +0.3 (F44). Does the lean rise also scale with aromatics? | F38, F44 |
| Q5 | Pilot vs main (circuit) | Main-only and pilot-only heating at phi 0.49 across the knee, T3 held | GS190 says the main carries the whole effect above ~430 K (main-only slope 0.0136 = both-heated 0.0139, F42). The series tests this for Jet A and HEFA and **below** the knee, where GS190 has only the T3-confounded first step | F41, F42, F43; X1 |
| Q6 | Dynamics | High-rate pressure on every point | Hodge et al. 2025 report an 825 Hz instability at low fuel temperature [unverified here, as cited in X2]. If the knee coincides with the instability disappearing, part of the effect is dynamics | X2, F31 |
| Q7 | Pressure exponent at 366 K and for HEFA | 2 MPa at 366 and 589 K, 1 MPa partners in the same day | Exponent lower at 589 than at 366 K if the extra NO forms in near-stoichiometric pockets, higher if post-flame (paper conclusion) | X3; paper pressure section |

The blends must be characterised like the existing fuels: aromatics (vol %), D86 distillation, density, viscosity at least at two
temperatures, H/C or hydrogen content. Without them Q1/Q2 cannot separate aromatics from volatility [High]. A SAK blend at the
same aromatics as Jet A but with HEFA's carrier is what makes the separation possible [High: design logic].

**Why these loadings.** Jet A has 16.7 vol % aromatics and HEFA 0.1 % (paper fuel table, main.tex line 224) [Verified]. About 8 vol %
is the minimum aromatics of a D7566 synthetic blend [Medium: recall of ASTM D7566, verify the edition]. About 20 % lies above Jet A
and below the 25 % maximum of D1655 [Medium: recall]. These two loadings bracket Jet A, and with the neat fuels they give four
aromatics levels (0.1, ~8, 16.7, ~20). Whether SAK is approved as a blend component at the loadings available is for the fuel
supplier [Guess].

### 1.2 Test points (per fuel, one block, 1 MPa)

| block | phi | T_fuel, all circuits (K) | points | rationale |
|---|---|---|---|---|
| A ladder | 0.49 | 366, 420, 450, 480, 530, 589 | 6 | Headline band (phi 0.47-0.51, F13). Levels around the knee (below) |
| B lean / crossing | 0.37 and 0.45 | 366, 589 | 4 | 0.37: lean end (F38, F44). 0.45: the pilot's stoichiometric crossing at global phi 0.4515 (pilot share 0.3007, phi_pilot = 2.21 phi; findings line 47, main.tex 613), where d ln EI/d phi changes from 6.3 to 2.8 |
| C repeats | 0.49 | 366, 589 at end of day | 2 | Return-to-baseline: measures drift and gives the same-day replicate scatter |
| | | | **12** | |

**Fuel-temperature levels.** The Jet A break is at 449 K, with 68 % interval 409-458 K and 95 % 363-524 K from the day bootstrap (F29).
It stays at 443-452 K in 8 of 9 subsets (F38). Levels at 420, 450 and 480 K put three points inside or next to the 68 % interval,
30 K apart, which is about two thirds of the interval width (49 K). That gives at least two points on each side of any break inside it
[Medium: design reasoning]. 530 and 589 K define the upper segment, whose slope (0.015) is the weak number (-0.004 to 0.031 across
subsets, F38), and 366 K is the cold anchor shared with all existing data. The existing matched Jet A data have only **one** case
between 440 and 470 K (quick cut, cases.csv, phi 0.47-0.51, 0.91-1.03 MPa) [Verified: computed], so the 450 K point is new information
even for Jet A.

**Order.** Randomise the ladder order within the day (or at least run it as up-down: 366 -> 589 -> 420 ...), because monotonic
sweeps confound fuel temperature with drift and with the warm-up of the rig. Exception: practical heater limits may force monotonic
heating. Then use the block-C repeats to estimate drift and state the confound [High: standard design practice].

### 1.3 Circuit-selective legs (Jet A and HEFA neat; phi 0.49, 1 MPa, T3 held)

| leg | main circuit (K) | pilots (K) | points |
|---|---|---|---|
| main-only | 420, 450, 480, 589 | 366 | 4 |
| pilot-only | 366 | 420, 450, 480, 589 | 4 |
| anchors | 366 / 589 both | 366 / 589 | shared with block A, plus one repeat of each (2) |
| 2 MPa | 366 and 589 (both circuits) | | 2 |
| per fuel | | | **12** |

Why: no Jet A or HEFA main-only series exists. The only one is GS190, cases 284-288 (2022-08-12, phi 0.52, main 366 / 427 / 477 / 532 /
603 K, pilots 310-350 K) [Verified: F41, cases.csv]. In that series the first step was confounded: from case 284 to 285, T3 rose
from 752 to 767 K, and NOx rose by 0.19 in ln (14.86 -> 17.95 g/kg) [Verified: cases.csv]. With the T3 sensitivity of Sec. 2
(0.0035-0.009 per K), 15 K of T3 accounts for 0.05-0.13 of that 0.19, a quarter to two thirds of the first step [Medium]. So the
step that would carry the below-knee information is unusable. The new legs must hold T3 to +/- 2 K and include 420 and 450 K.

The pilot-only leg tests F43 directly: the networks' pilot channel is about twice too strong, and the data imply a pilot contribution
of ~0 above ~430 K (GS190). Pilot-only heating at 420-589 K measures that contribution for Jet A, including below the knee.

### 1.4 Totals

| item | points |
|---|---|
| 4 fuels x 12 (blocks A-C) | 48 |
| circuit legs, repeats and 2 MPa pairs, Jet A and HEFA (2 x 12) | 24 |
| **total** | **72** |

Optional: the 2 MPa pair also on HEFA + SAK-high (+2) if Q1 shows a large aromatics effect.
**High-rate pressure** (>= 5 kHz, time-aligned with each emissions window, X2) on every point. It costs no test points, only the
instrument and the alignment.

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

## 3. Day budget

Historical rate [Verified: cases.csv, reduced cases with EI_NOx]: 256 cases on 21 days, median **9 per day** (IQR 5-13, mean 12.2).
The three 2026 days (continuous fuel-temperature sweeps) gave 34, 26 and 33. Every one of the 39 test dates in cases.csv ran
**one fuel only**: a fuel change within a day has never been done.

| scenario | points per day | days for the 72-point matrix |
|---|---|---|
| historical median | 9 | 8 |
| historical mean / planning value | 12 | **6** (one per fuel for A-C, plus one each for the Jet A and HEFA legs) |
| 2026 sweep rate | 26-34 | **3** |

**The day-effect problem.** The Jet A slope has day-bootstrap sd 0.0052 on 12 days (F38). That implies a single-day slope sd of about
0.0052 x sqrt(12) = 0.018 [Medium: assumes equal day weights]. Quick per-day slopes in the matched band confirm the spread: Jet A 0.047,
0.006, 0.053, 0.041 (2025-10-22, 2025-10-29, 2026-10-15, 2026-10-22), HEFA 0.023 and 0.050 (2025-11-10, 2026-10-19). These are quick cuts
with no flag or mode filter [Low]. The within-day precision from replicate scatter alone is much better: 6 levels, sigma 0.27 g/kg
(0.017 x 16 g/kg), Sum (T - Tbar)^2 = 31,500 K^2 give a slope se of 0.0015 [Verified: arithmetic]. So the day, not the points, limits
the fuel contrast. The aromatics question (Jet A - HEFA = 0.017 g/kg/K) cannot be answered with one day per fuel. Options:
- **(a) Two fuels per day** (a reference fuel plus one blend, each with a 4-level ladder 366/450/480/589). The fuel contrast is then
  within-day. Needs a quick fuel change on the rig (two supply tanks or a flush procedure); feasibility is a question for the test team [Guess].
- **(b) Two days per blend** in reversed order: 3 extra days (9 at 12/day, ~5 at the sweep rate).
- (c) Accept point estimates per fuel, as the paper does now for HEFA and GS190 (3 days each, no interval).
Recommendation: (a) if the rig allows it, otherwise (b). Decision for the user.

## 4. If only one day is available (priority order)

1. **Jet A circuit-selective heating with T3 held** (+/- 2 K), phi 0.49, 1 MPa: both-cold 366 K; main-only 420 / 450 / 480 / 589 K;
   pilot-only 450 / 589 K; both-hot 589 K; repeat of 366 K. 9 points. This is the decisive experiment named in rounds 5 and 6.
2. **High-rate pressure** on every point (no extra points).
3. **2 MPa pair** at 366 and 589 K (both circuits): 2 points (X3, the exponent at 366 K).
4. **Lean end** phi 0.37 at 366 and 589 K, 1 MPa: 2 points.
5. If a fuel change is possible: **HEFA + SAK-high** at 366 / 450 / 589 K, phi 0.49: 3 points, a same-day contrast against Jet A.
Total 16-18 points: feasible at the 2026 rate, too many at the historical median. At about 12 points, stop after item 4.

## 5. Open questions for the user / test team
- Can the fuel be changed within a day (decides option (a))?
- Which SAK product and loadings are available, and can the supplier give the D7566-type properties of each blend?
- What T3, pilot split and film settings do the other rig users run (decides how many points can be shared)?
- Can the heaters run non-monotonic level orders (randomisation)?

## Sources
F13, F25, F29, F38, F41-F44 (docs/findings.md); docs/analysis/reviewer_2026-12-15/zone_no_budget.md (phi-slope table);
docs/paper_ideal/main.tex (abstract line 120, fuel table line 224, film line 304, reduction lines 321-324, results line 540,
pressure section line 621 and appendix lines 1087-1091, phi crossing line 613); round 5 and round 6 review syntheses
(docs/paper_sections/); data/processed/cases.csv (quick cuts in this note, computed 2026-12-15).
