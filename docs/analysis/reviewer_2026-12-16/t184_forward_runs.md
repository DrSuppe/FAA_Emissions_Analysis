# T184 Forward runs: sensible heat only, and the zone budget with N2O (2026-12-16)

Plenum items 7 and 8 (`../mechanism_plenum_2026-12-16.md`, run list in `../mechanism_plenum_2026-12-16_chemistry.md`).
Forward evaluations only, no fits: 102 case-runs on 2 workers (54 as-run + 33 paired counterfactual + 15 budget),
~25 s each, 10 cells, fit tolerances, no failures. No commits.

**Bottom line.**
1. Sensible heat alone (fitted baseline network, S frozen, no near-stoichiometric bin) gives about 30 % of the measured CO
   fall, about 20 % of the NOx rise and about 60 % of the NO2/NOx fall. Its N2O *rises* slightly, while the measured N2O
   falls [Verified: runs]. So CO still discriminates (sensible heat leaves ~70 % unexplained), and the model confirms that
   sensible heat is not the sole cause.
2. No network variant makes N2O fall with fuel temperature. This holds for the baseline, the two-mode r_m-held fit, its
   phi_D 0.9 and 0.85 versions, and sensible-only. All give +0.02 to +0.04 ppm from 366 to 589 K, against a measured
   -0.14 to -0.19 ppm [Verified: runs].
3. The near-stoichiometric pocket element adds N2O (net formed in bin D rises from 0.1 % to 5 % of the plane N2O at
   phi_D 1.0, and to 9 % at 0.85). Lowering phi_D makes the N2O sign worse, not better. **Verdict: in its current form the
   pocket element fails the N2O test** [High within this mechanism and network; Medium as a physical statement, see caveats].

## Files (this folder)
- `t184_zone_budget_n2o.py`: copy of `../reviewer_2026-12-15/zone_budget_runs.py` (original untouched). It adds the
  variants, per-element N2O flows, net N2O production by reaction group, an NNH fixation group, plane N2O, a light
  (run_case-only) mode and a fuel-temperature override. Outputs: `t184_zone_elements.csv`, `t184_zone_cases.csv`.
- `t184_sensible_runs.py` -> `t184_sensible_runs.csv`: 18 matched-band cases as run, for 3 variants.
- `t184_counterfactual_runs.py` -> `t184_counterfactual_runs.csv`: the 11 cold cases re-run at 589 K (all three fuel
  circuits), everything else held.
- `t184_analysis.py` -> `t184_rise_table.csv` (set means), `t184_paired_rise.csv` (paired), `t184_zone_n2o.csv`,
  `t184_zone_xn2o.csv`, `t184_pathway_split.csv`. Logs: `t184_*.log`.

## Variants
| tag | network config | theta | change |
|---|---|---|---|
| Baseline | crn_stage_b.yaml | 2026-12-11_stageb (S_366 0.155, S_589 0.092, L_e 0.714, r_m 0.0819) | none, kappa_d = 0 |
| Two-mode (r_m held) | crn_stage_b_lowfloor_rmfix.yaml | 2026-12-14_stageb_e1_rmfix (S_589 0.036, kappa_d 4.9e-4 /K) | none; phi_D 1.0 |
| Two-mode phi_D 0.90 / 0.85 | same | same | `defaults.stoich_main.phi_d` = 0.90 / 0.85 (forward, kappa_d not refit, so f(589 K) = 0.109 is unchanged and bin D gets more air) |
| Sensible only | crn_stage_b.yaml | baseline with S_589 := S_366 = 0.155, kappa_d = 0 | the only T_fuel effect is the fuel enthalpy (main and pilot) |

Cases: Jet A, pilot_and_main, 0.5-1.5 MPa, phi_metered 0.47-0.51 (the matched band). Cold level is T_fuel,main within
10 K of 366 K: cases 28, 29, 243, 244, 429, 452, 555, 558, 561, 631, 633, 635. The near-replicates on 2026-10-15 and
2026-10-22 were thinned to 3 per day, and 243 was excluded from the means as an outlier (as in the 12-15 budget). Hot
level is within 30 K of 589 K: 48, 49, 246, 471, plus the budget case 245 (phi 0.469). The 237 case is at 478 K.

## A. Rise from 366 to 589 K
**Paired (primary).** This compares each cold case as run with the same case at 589 K. It removes the case-mix
difference between the cold and hot sets, which have different days, phi and CO levels.

| | EI_NOx | EI_CO | N2O [ppm] | NO2/NOx | d ln CO / d ln NOx |
|---|---|---|---|---|---|
| Measured, bin means 340-390 -> 560-620 K (chemistry note sec. 1, pooled) | **+49 %** | **-38 %** | **-0.14** | **-0.017** | -1.2 (bins), -0.79 [-1.45, -0.61] (within-day, t181) |
| Measured, t181 within-day slope x 2.22 (linear extrapolation, overstates a concave NOx rise) | +95 % | -40 % | -0.19 | -0.027 | -0.79 |
| Sensible only | +10.5 % | -11.7 % | **+0.018** | -0.010 | -1.25 |
| Baseline | +19 % | -31 % | **+0.028** | -0.020 | -2.2 |
| Two-mode (r_m held) | +38 % | -23 % | **+0.036** | -0.018 | -0.81 |

Fraction of the measured change (vs the bin means) given by each variant:

| | NOx rise | CO fall | N2O fall | NO2/NOx fall |
|---|---|---|---|---|
| Sensible only | 0.21 | 0.31 | wrong sign (-0.13) | 0.59 |
| Baseline | 0.39 | 0.83 | wrong sign (-0.20) | 1.2 |
| Two-mode | 0.77 | 0.59 | wrong sign (-0.26) | 1.04 |

**Set means and the same-day pair.** These come from `t184_rise_table.csv` and use the same cases for model and
measurement. They are confounded by case mix, so they are given for completeness. Hot-minus-cold set means:

| | EI_NOx | EI_CO | N2O [ppm] | NO2/NOx |
|---|---|---|---|---|
| Measured | +29 % | -0.59 g/kg | -0.095 | -0.007 |
| Sensible only | +2 % | +0.14 g/kg | -0.008 | -0.006 |
| Baseline | +9 % | -0.76 g/kg | +0.003 | -0.019 |
| Two-mode | +26 % | -0.47 g/kg | +0.007 | -0.016 |

On the 244 -> 245 same-day pair, all models give +0.017 to +0.031 ppm N2O against a measured -0.16 ppm.

Reading:
- Sensible heat explains about a third of the CO fall and a fifth of the NOx rise [Verified: paired runs]. The model's
  sensible NOx rise is +10.5 %. That is below the Appendix bound (+15-29 %), so the bound is conservative in the
  direction that matters [Medium: the bound is an adiabatic estimate and the network includes heat loss and mixing].
  The baseline gets most of its extra CO fall (0.31 -> 0.83) from the S narrowing, not from enthalpy.
- CO therefore stays discriminating. Sensible-only CO/NOx is -1.25, and the two-mode fit alone hits the measured -0.79
  [Verified: runs; the measured CI is -1.45 to -0.61].
- Sensible-only N2O is flat to slightly up (+3 %). The guess "N2O slightly down" in the run list is not borne out.

## B. Zone budget with N2O (cases 244 / 237 / 245: 363 / 478 / 588 K)
Plane N2O [ppm]. The model inlet air carries no N2O (dry air is O2/N2 only, `model/case_inputs.py` lines 14 and 41) [Verified], so compare the level with the measured excess (raw - ~0.34 ppm, ambient value recalled and unverified). Measured excess is about 0.44 -> 0.27 ppm and the model gives 0.51-0.58, so the model level is about 1.2-2x high. The trends are compared in ppm, where the ambient term cancels.

| | 244 (363 K) | 237 (478 K) | 245 (588 K) | 244 -> 245 |
|---|---|---|---|---|
| Measured raw | 0.78 | 0.66 (other day) | 0.62 | -0.16 |
| Baseline | 0.512 | 0.570 | 0.542 | +0.030 |
| Two-mode (phi_D 1.0) | 0.517 | 0.579 | 0.545 | +0.028 |
| Two-mode phi_D 0.90 | 0.517 | 0.578 | 0.543 | +0.026 |
| Two-mode phi_D 0.85 | 0.517 | 0.577 | 0.542 | +0.025 |
| Sensible only | 0.512 | 0.563 | 0.529 | +0.017 |

**Where N2O forms and is consumed.** N2O formed (out - in) per zone, as a multiple of plane N2O, for the two-mode fit
at 244 -> 245. The other variants are within ±0.4 of these values except for bin D.

| zone | net formed | main formation route | main consumption route | bin D, phi_D 1.0 / 0.9 / 0.85 at 588 K |
|---|---|---|---|---|
| lean main bins (burning panel) | +4.86 -> +4.82 | N2 + O + M (13.6 -> 9.3) | H + N2O (-5.7 -> -3.2), O + N2O (-2.3 -> -1.2) | |
| pilot | +0.21 -> +0.23 | NCO + NO (14-18), NH + NO (7-9), N2 + O + M (6-7) | H + N2O (-22) | |
| near-stoichiometric bin D | +0.001 -> +0.051 | N2 + O + M (3.7), NCO (1.1) | H + N2O (-4.6) | 0.051 / 0.077 / 0.092 |
| recirculation R | -0.32 -> -0.34 | N2 + O + M (+1.7) | O + N2O (-1.3), NH (-0.5) | |
| post-flame duct (core) | -3.80 -> -3.84 | none | N2O decomposition (-2.6), O and H (-1.4) | |
| film stream | +0.05 -> +0.07 | NCO + NO | none | |

So about 5x the exit N2O is made in the lean main bins by the N2 + O + M route, and about 80 % of it is destroyed
in the hot post-flame duct (thermal decomposition and attack by O and H) [Verified for this mechanism and network].
Heating changes neither large term enough to turn the plane value down, so the bins lean out while the duct is not
hotter. Bin D is a net N2O *source* that grows with f. At lower phi_D it makes more N2O (cooler, 2338 K at 0.85) and
less NO. The rate-group columns are rates at the element state times the volume. They are exact for the PSRs and
approximate for the PFR cells, whose state is the cell outlet. The "net formed" column comes from flows and is exact
(shares sum to 1.000).

**Pathway split of the 244 -> 245 NOx increment** (net N fixed from N2, summed over all elements, / exit NOx molar increment; `t184_pathway_split.csv`)

| | NOx rise | thermal | prompt | N2O route | NNH | reburn sink | by zone: pilot / bin D / R |
|---|---|---|---|---|---|---|---|
| Baseline | +17.5 % | 1.27 | -0.21 | -0.02 | 0 (absent) | -0.03 | 0.99 / - / 0.03 |
| Two-mode | +37.7 % | 0.97 | +0.13 | -0.05 | 0 (absent) | -0.04 | 0.63 / 0.38 / 0.01 |
| Two-mode phi_D 0.90 | +35.7 % | 1.04 | +0.02 | -0.03 | 0 (absent) | -0.03 | 0.67 / 0.35 / 0.01 |
| Two-mode phi_D 0.85 | +33.5 % | 1.08 | -0.03 | -0.02 | 0 (absent) | -0.03 | 0.71 / 0.31 / 0.01 |
| Sensible only | +8.6 % | 1.16 | -0.15 | +0.01 | 0 (absent) | -0.02 | 0.90 / - / 0.08 |

- The increment is thermal NO in every variant. Prompt falls where the rich pilot node leans out (baseline, sensible),
  and in the two-mode fit bin D adds prompt +0.13 at phi_D 1.0. At 0.85 that prompt share disappears.
- **NNH cannot be resolved.** `A2NOx_skeletal.yaml` has no NNH species, so the group is empty by construction. NNH
  matters most in short, near-stoichiometric fronts like bin D, so the bin-D share may be understated [Medium,
  recalled]. Resolving it needs the detailed mechanism (plenum item 12, not run).
- phi_D sensitivity: at fixed kappa_d, lowering phi_D from 1.0 to 0.85 cuts bin D's increment share from 0.38 to 0.31
  and the NOx rise from +37.7 % to +33.5 %. A refit would need about 1.2x the kappa_d, i.e. f(589 K) about 0.13, which
  is still below the 0.6 falsification bound [Medium: linear scaling, not refit].

## Verdict on the pocket element's N2O sign
The pocket element (bin D) raises plane N2O. Its own net N2O formation grows with fuel temperature and is larger at
lower phi_D, and no variant's plane N2O falls. The measured fall (-0.14 to -0.19 ppm, 3 of 4 sweep days) is
therefore unreproduced. **Hypothesis (i) in its current form is rejected on N2O** under the plenum's own rule
[High within the model; Medium physically].

Caveats:
- The model's N2O chemistry is skeletal (19 N2O reactions, no NNH).
- The network has no sampling line, and N2O is assumed stable there [High, recalled].
- The FTIR N2O detection limit and interferences are still undocumented (t181).
- The measured fall would need a mechanism that cuts lean-main N2O formation (less cool, partially burnt main gas) or
  raises its post-flame destruction. This fits a residence-time or flame-position change, or main products being
  reheated, more than an extra stoichiometric pocket [Medium].

## Paper text (draft)
To test what sensible heating alone can explain, we froze the fitted unmixedness at its cold-fuel value and removed
the near-stoichiometric share, so that heating the fuel only raised the enthalpy of the mixture. From 366 to 589 K
this network raised NOx by about 10 % and lowered CO by about 12 %. That is about a fifth of the measured NOx rise and
a third of the measured CO fall. None of the network variants reproduced the measured fall in N2O: all of them
predicted a small rise of 0.02 to 0.04 ppm. In the model, N2O forms mainly in the lean main reaction zones and most of
it is destroyed in the hot post-flame region. A near-stoichiometric pocket adds N2O rather than removing it, and more
so at equivalence ratios of 0.85 to 0.9.
