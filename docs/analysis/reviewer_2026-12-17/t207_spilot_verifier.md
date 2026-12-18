# T207 verifier: separate pilot unmixedness fit (2026-12-15_stageb_e1_spilot)

Scripts: `t207_spilot_gate.py` (gate metrics, CAL-table recoveries, slope-ratio bootstrap; output `t207_gate_output.txt`) and
`t207_spilot_runs.py` (16 forward case-runs at the fitted theta, 2 workers, 10 cells, fit tolerances, no failures; outputs
`t207_spilot_runs.csv`, `t207_zone_elements.csv`, log `t207_spilot_runs.log`). Comparison: 2026-12-14_stageb_e1_rmfix (paper
two-mode fit, shared pilot), 2026-12-11_stageb (baseline); their forward numbers are from `../reviewer_2026-12-16/t184_*.csv` and
`../reviewer_2026-12-15/t148_pilot_channel.md`. Plumbing check: the forward runs reproduce the fit's CAL table to 5 digits
(case 244: 12.4132 vs 12.41322 g/kg). No commits, no fits. [Verified: read and computed]

## Verdict: adopt for the attribution question, not as the paper's headline fit. No rerun.

- The converged basin passes the J and parameter test: starts 0, 1, 2 lie within 1.2e-4 in J (band 1/(2 n_resid) = 0.0048)
  and within 0.11 sigma in every parameter. Start 3 is a separate, much worse basin (J 2.054, kappa_d = 0, S_589 at the upper
  bound), the same pattern as the paper fit (its starts 2 and 3 at J 3.10 and 2.11). The automatic "starts disagree" flag comes from
  start 3 plus r_m on start 0 at 0.110 sigma (limit 0.1).
- No quantised J steps: the gaps between the lowest J values per start are 1e-5 to 5e-4, irregular. Cliff probe clean (null).
- Identify stage passes (condition 22.8, collinearity 4.3; at the optimum 22.4 and 3.5).
- **Fails the letter of the bound rule: S_589 = 0.00213 at its 0.002 lower bound** (at_low). S_589 is not identified (sigma 0.11,
  weakest singular vector 99.8 % S_589, column norm 5.7 vs 20-91 for the others). The main bank's effective S at 588 K is 0.0031,
  i.e. on the softplus floor, so widening the box cannot change the outputs much; in the trace, S_589 0.002 -> 0.008 at fixed other
  parameters costs dJ +8e-4, well inside the band. Report S_589 as a one-sided limit (< ~0.01), not a value. A rerun would not
  change the answer below.
- Why not the headline: J is 1.0881 vs 1.0670 for the paper fit (dJ +0.021, 4.4 bands; delta chi2 about 2.2 on the D35 convention)
  despite r_m and S_pilot free. The Jet A calibration set prefers the shared, temperature-dependent pilot; the GS190 main-only
  series prefers no pilot channel. The two models bracket the attribution.

## Parameters

| parameter | box | separate pilot (this fit) | two-mode, shared pilot (paper) | baseline |
|---|---|---|---|---|
| S_366 | 0.02-0.6 | 0.166 +/- 0.015 | 0.157 +/- 0.007 | 0.155 +/- 0.007 |
| S_589 (main; also pilot when shared) | 0.002-0.6 | **0.0021 (at bound, sigma 0.11)** | 0.036 +/- 0.037 | 0.092 +/- 0.012 |
| S_pilot (constant) | 0.02-0.6 | 0.145 +/- 0.030 | (= S law) | (= S law) |
| L_e [m] | 0.1-2 | 0.713 +/- 0.043 | 0.696 +/- 0.031 | 0.714 +/- 0.037 |
| r_m | 0-0.3 | 0.097 +/- 0.015 (free) | 0.0819 (held) | 0.082 +/- 0.009 |
| kappa_d [1/K] | 0-3e-3 | 5.76e-4 +/- 1.8e-4 | 4.90e-4 +/- 1.9e-4 | 0 |
| f(589 K) = kappa_d x 223 K | | 0.128 | 0.109 | 0 |
| J (10 cells, n_cal 52, n_resid 104) | | 1.0881 | 1.0670 | 1.1244 |

Reading (task 2): with the pilot temperature dependence switched off, S_pilot settles at 0.145, near the cold value of the main law
(0.166), so the pilot keeps its cold-day unmixedness at all fuel temperatures and responds only through sensible heat. The slope moves
onto the main bank by two routes: the main S law steepens to the floor (S_589 0.036 -> 0.002) and kappa_d grows 18 % (f(589 K)
0.109 -> 0.128, half a sigma). That does not replace the pilot channel: the model's fuel-temperature response drops (below).

## Recoveries (task 3; model_final.csv absent, so CAL table at 10 cells plus forward runs)

**Jet A matched band, as run** (pilot_and_main, phi 0.47-0.51, 1 MPa, nearest level within 25 K, plain case means; 21 cold / 4 hot
cases, same cases for all models):

| | cold [g/kg] | hot | rise | recovery of measured rise | CO fall recovery |
|---|---|---|---|---|---|
| measured | 14.43 | 18.81 | 4.38 | | (-0.95 g/kg) |
| baseline | 15.04 | 17.08 | 2.04 | 0.47 | 0.95 |
| two-mode, shared pilot | 15.10 | 19.80 | 4.69 | 1.07 | 0.69 |
| separate pilot | 14.73 | 17.89 | 3.16 | 0.72 | 0.47 |

**Slope ratio** (OLS model slope / measured slope of EI_NOx vs fuel temperature, same 34 CAL cases on 9 days, day bootstrap B 2000):
baseline 0.40 (0.08-1.00), shared pilot 0.94 (0.43-1.84), separate pilot 0.59 (0.17-1.38). The separate pilot keeps **36 % (95 %
CI 24-49 %) of the shared network's gain over the baseline** (paired within the draws). The paper's 31 -> 57 % uses 92 cases incl.
hold-outs at 20 cells; mapping the 36 % onto it gives about 31 + 0.36 x 26 = **40 %** [Medium: extrapolated from the CAL subset; the
final stage and scripts/slope_bootstrap.py would give the exact figure].

**Paired cold -> 589 K** (cases 28, 429, 244 re-run with all fuel circuits at 589 K; mean of ratios):

| | EI_NOx | EI_CO |
|---|---|---|
| measured, bin means 366 -> 589 K | +49 % | -38 % |
| sensible heat only | +10.8 % | |
| baseline | +20.1 % | -37.2 % |
| two-mode, shared pilot | +39.6 % | -29.1 % |
| separate pilot | +25.9 % | -21.2 % |

Fraction of the measured NOx rise: 0.41 / 0.81 / 0.53 (baseline / shared / separate). The separate pilot keeps 30 % of the paired
gain over the baseline (5.8 of 19.5 points), consistent with the 36 % above. The CO fall weakens further (0.56 of measured).

**GS190 main-only series** (cases 285-288, 427-603 K; pilots as run, or set to the main fuel temperature):

| | rise, pilots as run [g/kg] | ln-ratio recovery | slope [g/kg/K] | rise, pilots heated | slope heated | pilot channel |
|---|---|---|---|---|---|---|
| measured | 2.41 | | 0.0136 (both heated 0.0139) | | | ~0 |
| baseline | 0.20 | 0.10 | 0.0010 | 2.44 | 0.0139 | 2.25 (92 %) |
| two-mode, shared pilot | 1.71 | 0.85 | 0.0096 | 4.65 | 0.0265 | 2.94 (63 %) |
| separate pilot | **1.96 (81 %)** | **0.96** | 0.0111 | 3.07 | 0.0175 | **1.11 (36 %)** |

The separate pilot cuts the pilot channel to 38 % of the shared network's and brings the heated slope from 1.9x to 1.26x the measured
one. The remaining 1.1 g/kg is pilot sensible heat; the data still show ~0 above ~430 K [Medium: one day, four points].

Lean-end CO sign and lean slope: not computable (lean band outside CAL, final stage not run).

## Zone budget 244 -> 245 (363 -> 588 K, same day; task 4)

Share of the modelled NO increase at the sampling plane, by zone where it forms:

| | modelled rise 244 -> 245 | bin D (near-stoich. share) | pilot zone | film + unburnt main | other |
|---|---|---|---|---|---|
| baseline | 12.77 -> 15.03 (+18 %) | 0 | 80 % | 26 % | -6 % |
| two-mode, shared pilot | 12.76 -> 17.59 (+38 %) | 36 % | 59 % | 10 % | -5 % |
| separate pilot | 12.41 -> 15.46 (+25 %) | **65 %** | **25 %** | 17 % | -7 % |

Measured on the same pair: 12.99 -> 20.20 g/kg (+56 %). Pilot zone temperature: shared 2388 -> 2435 K, separate 2381 -> 2388 K.

## Paper sentences (suggested; the user owns the wording)

Abstract / contributions: "In a reactor network a temperature-dependent near-stoichiometric main-fuel share raises the reproduced
Jet A slope from 31 to 57 %, but about two thirds of that gain runs through a pilot unmixedness that narrows with fuel temperature.
With the pilot held at a constant unmixedness the gain shrinks to about 40 %, and the network then reproduces 81 % of the rise when
only the main fuel is heated."

Results (attribution): "Most of the model's improvement comes from the pilot as long as both circuits share one unmixedness law.
When the pilot gets its own, temperature-independent unmixedness, the fit settles at the cold-day pilot value and the
near-stoichiometric share grows slightly (12.8 instead of 10.9 % of the main fuel at 589 K). Between 366 and 589 K about two thirds
of the modelled NO increase then forms in that share and a quarter in the pilot zone through fuel sensible heat alone, against
about one third and three fifths with the shared law. The separate pilot fits the Jet A calibration set slightly worse and recovers
only about half of the measured paired rise, but it matches the main-only series better (81 % of the rise, heated-pilot slope 1.3
times the measured one instead of 1.9 times). The data therefore bracket the pilot's role without fixing it: the near-stoichiometric
share accounts for a robust part of the slope, and how much of the rest belongs to the pilot is not settled."

Limitation to keep: "the main unmixedness at 589 K runs to the lower edge of its range and is not identified."
