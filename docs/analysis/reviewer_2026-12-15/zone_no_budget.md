# Per-zone NO budget and the model's phi slope (reviewer response WP7)

Answers reviewer r2 item 2 / section 4 (`docs/paper_sections/paper_review_2026-12-14_r2_modeling.md`) and replaces the
"forthcoming" per-zone budget. Analyst run 2026-12-15, 8 case evaluations on 2 workers.

**Bottom line.** In both models, 84-89 % of the exit NOx is formed in the pilot zone (Stage B at all three fuel
temperatures; E1 at 363 and 478 K). The recirculation zone adds 7-15 %. The lean main bins make essentially none (<1 %),
and neither does the post-flame duct (1 %) [Verified: runs below]. r2's structural argument holds, and it is actually
stronger than r2 stated. The richest Stage B main bin is at phi 0.46, not 0.75, and it gets *leaner* as the fuel heats,
because the fitted unmixedness falls. So Stage B can raise NOx with fuel temperature only through the pilot. E1's
near-stoichiometric bin adds 13 % of the exit NOx at 588 K, which closes about half the gap to the measured rise.

## Files (all in this folder)
- `zone_budget_runs.py`: runs (Stage B and E1 at theta*, 10 cells, fit tolerances). Adapted from `scripts/zone_no_budget.py`
  (written for Stage A). The adaptation covers the theta mapping, r_m override, E1 bin flag and N-fixation pathways.
- `zone_budget_elements.csv` (every reactor/cell), `zone_budget_zones.csv` (per zone), `zone_budget_flamezone.csv`,
  `zone_budget_cases.csv` (per case, closure), `zone_budget_plot.py` -> `zone_no_budget.png`
- `phi_slope.py` -> `phi_slope.csv`, `phi_slope.png` (no runs; reads both `model_final.csv`)
- theta: Stage B `data/processed/calibration/2026-12-11_stageb/fit.json` (configs/crn_stage_b.yaml, kappa_d = 0);
  E1 `data/processed/calibration/2026-12-13_stageb_e1_lowS/fit.json` (configs/crn_stage_b_lowfloor.yaml). q = 2.0 fixed.

## Cases
| case | date | config | T_fuel main / pilot [K] | p4 [bar] | phi metered | phi pilot / main | meas EI NOx | Stage B | E1 |
|---|---|---|---|---|---|---|---|---|---|
| 244 | 2022-07-01 | 3 | 363 / 371 | 9.56 | 0.471 | 1.044 / 0.380 | 12.75 | 12.77 | 12.25 |
| 237 | 2022-06-28 | 3 | 478 / 476 | 9.70 | 0.473 | 1.048 / 0.383 | 17.74 | 16.12 | 17.33 |
| 245 | 2022-07-01 | 3 | 588 / 585 | 9.51 | 0.469 | 1.030 / 0.380 | 19.84 | 15.03 | 17.11 |
| 478 (pilot only) | 2025-10-29 | 7 | – / 363 | 5.04 | 0.291 | 2.13 / 0 | 4.80 | 10.44 | 13.67 |

All three pilot-and-main cases come from one configuration and one campaign at matched phi (0.469-0.473); 243 (366 K)
was skipped because its measured NOx/CO (9.9 / 9.3 g/kg) is an outlier against its day neighbours. The budget
reproduces `run_case` exactly (X_NO exit identical; sum of shares = 1.000), and the 10-cell EIs match the 20-cell
`model_final.csv` within 0.1 g/kg for case 244 [Verified: zone_budget_cases.csv].

## Method
- NO formed in an element = NO molar flow out − NO molar flow in (incl. recycle and entrainment inflows). The shares are
  of the NO (or NOx = NO + NO2) molar flow at the sampling plane and sum to 1. Elements: pilot nodes PP1-3/PS1-3, main
  nodes M1-3 (burning panel of the extinction-split quadrature), M4 (extinguished panel), M5 = E1 bin D, R, and the PFR
  chain split into the core stream ("post-flame core") and the nitrogen film stream.
- NOx shares are the headline numbers, because the cold film and the cold main panel only convert NO to NO2, and
  EI_NOx counts both. On an NO-only basis the film shows −8 to −15 % and the pilot shows correspondingly more.
- Pathways: net N-atom fixation from N2 per element, = −2 × Σ(rate of progress × ΔN2) × V over reaction groups of the
  skeletal mechanism (`mechanisms/A2NOx_skeletal.yaml`, 71 species, 538 reactions): **thermal** (N + NO ⇌ N2 + O),
  **prompt** (CH/CH2/C + N2 → HCN/NCN, NCN + M, CN/H2CN + N), **N2O** (every reaction linking N2 and N2O), **sink**
  (reburn: NHi/NCO/CN + NO → N2). NNH is not in the mechanism, so the NNH route cannot be resolved. NO2 conversion is
  shown as NO2 formed. The values are expressed as a fraction of exit NO. Fixation counts N atoms leaving N2, so it is
  gross, not net NO (some fixed N ends as HCN/NH3 or is reburnt).
- Local phi: the bin's nominal quadrature phi (`phi_bin`, fresh fuel and air) and the elemental phi of the reactor
  contents (`phi_local`, Cantera `equivalence_ratio()`, which includes the recycled R products).

## 1. Budget (NOx share of exit; Jet A, ~9.5 bar, phi 0.47)
| zone | B 363 K | B 478 K | B 588 K | E1 363 K | E1 478 K | E1 588 K |
|---|---|---|---|---|---|---|
| pilot (PP+PS) | 0.842 | 0.838 | 0.864 | 0.883 | 0.831 | 0.793 |
| main lean bins (burning panel) | 0.007 | 0.005 | 0.003 | 0.008 | 0.001 | −0.003 |
| main extinguished panel | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| main near-stoich bin D (E1) | – | – | – | 0.002 | 0.068 | **0.128** |
| recirculation R | 0.141 | 0.146 | 0.124 | 0.097 | 0.090 | 0.071 |
| post-flame core (PFR) | 0.011 | 0.010 | 0.010 | 0.011 | 0.010 | 0.010 |
| film stream | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| model EI NOx [g/kg] | 12.77 | 16.12 | 15.03 | 12.25 | 17.33 | 17.11 |

In absolute terms (share × EI) from 363 to 588 K: measured +7.1 g/kg. Stage B gives +2.3 g/kg, of which the pilot is
+2.2. E1 gives +4.9 g/kg, of which the pilot is +2.8 and bin D +2.2 [Verified: arithmetic on the table]. Case 237 is
from a different day than 244/245, so the 478 K column is not strictly monotone (Stage B 16.1 > 15.0).

Pilot-only case 478 (both models, NOx shares): R +1.40/+1.41, pilot −0.61/−0.61, post-flame core +0.21/+0.20. Here the
pilot nodes are rich (phi_bin 1.54-2.75). They fix N promptly (+0.58-0.63) but reburn the recycled NO, so the NO is made
where the rich pilot products burn out in R (phi_local 1.0-1.06, 2430-2450 K). E1 is inert here (no main fuel), and the
difference between the two models comes only from their different S and L_e. Both over-predict this case 2-3x. That
over-prediction is a separate pilot-only issue that the budget exposes, and it is not part of r2's point.

### Flame-zone reactors (Stage B at 363 and 588 K, E1 at 588 K; full table in zone_budget_flamezone.csv)
| element | B363 phi_bin | T [K] | tau [ms] | NOx-share | B588 phi_bin | T | share | E1 588 phi_bin | T | tau | share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PP1 / PS1 (rich node) | 1.33 / 1.33 | 2502 / 2494 | 2.3 / 1.2 | 0.04 / 0.07 | 1.20 / 1.21 | 2510 / 2504 | 0.07 / 0.10 | 1.07 / 1.09 | 2441 / 2446 | 2.4 / 1.2 | 0.07 / 0.09 |
| PP2 / PS2 (centre, w = 2/3) | 1.05 | 2438 / 2431 | 2.4 / 1.2 | 0.34 / 0.47 | 1.04 | 2442 / 2435 | 0.29 / 0.39 | 1.04 | 2425 / 2417 | 2.4 / 1.2 | 0.24 / 0.33 |
| PP3 / PS3 (lean node) | 0.77 | 2239 / 2232 | 2.7 / 1.4 | 0.02 / 0.03 | 0.87 / 0.86 | 2331 / 2317 | 0.04 / 0.05 | 1.01 / 0.98 | 2407 / 2385 | 2.4 / 1.2 | 0.06 / 0.07 |
| M1 (richest main) | **0.457** | 1782 | 0.6 | 0.008 | **0.425** | 1737 | 0.003 | **0.357** | 1613 | 0.6 | −0.002 |
| M2, M3 | 0.39, 0.33 | 1659, 1539 | 0.6-0.7 | ~0 | 0.38, 0.34 | 1661, 1580 | ~0 | 0.35, 0.34 | 1601, 1589 | 0.6 | ~0 |
| M4 extinguished (weight) | 0.27 (6 %) | 916 | 1.1 | 0 | 0.27 (0.3 %) | 927 | 0 | 0.28 (0 %) | 934 | 1.1 | 0 |
| D (E1, f = 0.128) | – | | | | – | | | 1.00 | 2451 | 0.4 | 0.128 |
| R | (0.73 local) | 2192 | 3.0 | 0.14 | (0.73) | 2196 | 0.12 | (0.70) | 2159 | 2.7 | 0.07 |

(PP/PS shares here are NO-basis from `share_NO`; the NOx-basis pilot total is in the zone table.)

### Pathways (N fixed from N2, fraction of exit NO)
- Pilot, all three pilot-and-main cases, both models: thermal 0.79-0.84, prompt 0.21-0.40 (falls with fuel temperature
  as the rich node leans out), N2O route −0.08 to −0.14 (a net sink: N2O formed from NO by NH + NO is returned to N2),
  reburn sink −0.05 to −0.08.
- R and post-flame core: almost purely thermal (R 0.07-0.15 thermal, prompt ≈ 0).
- Main lean bins: the N2O route is the only fixation (0.026-0.046 of exit NO), but it is offset by NO→NO2 and the
  bins' net NO is ≈ 0.
- E1 bin D at 588 K: thermal 0.061, prompt 0.095. At tau 0.4 ms a stoichiometric PSR is still in its flame-front
  regime, so prompt exceeds thermal there.
- So the NO is mostly thermal NO from near-stoichiometric pilot nodes at 2400-2500 K, with a sizeable prompt share
  [Verified for this mechanism; the prompt split depends on the skeletal mechanism's CH + N2 chemistry, Medium].
  Resolving NNH would need a mechanism with NNH (e.g. the full detailed parent); the effective-pathway split above
  would then need a 4th group.

## 2. Does r2's structural argument hold?
Yes [High: the numbers above].
- **Max local phi in the main bins at theta\*.** Stage B: nominal 0.457 / 0.443 / 0.425 at 363 / 478 / 588 K (elemental
  0.52 / 0.49 / 0.49 with recycle). That is far below r2's "≤ 0.75" bound, because the extinction-split quadrature puts
  the 3 burning nodes only on the burning panel and S_eff is 0.16 → 0.09. The richest main node *leans out* with fuel
  temperature (S falls), so its NO contribution falls from 0.8 % to 0.3 %. E1: the lean remainder is narrower still
  (S_eff 0.16 → 0.014, nodes 0.34-0.36 at 588 K), plus bin D at phi 1.0 carrying f = 0.13 % / 6.4 % / 12.8 % of the
  main fuel (0.05 % / 2.5 % / 4.9 % of the main air).
- **Where the T_fuel slope comes from in Stage B.** Only from the pilot. The pilot fuel is heated along with the main
  fuel (371 → 585 K), the S law narrows the pilot distribution, and the lean pilot node moves from 0.77 to 0.87
  (+90 K), which raises pilot NO by 2.2 g/kg. The main section is structurally incapable of contributing. Its nodes
  burn at 1540-1780 K with 0.6 ms residence, which is 5-15x too cold/short for thermal NO.
- **E1** gives the main fuel a near-stoichiometric home (2451 K, 0.4 ms). That adds 2.2 g/kg at 588 K and doubles the
  model's fuel-temperature rise, but it still reaches only ~70 % of the measured +7.1 g/kg at these three points. The
  fitted f(588 K) = 0.128 is also limited by the short D residence time. The spec (crn_stage_b.md 2.3) already
  estimated that the D residence time reduces D's NO by ~30 % relative to a pilot-τ PSR.
- **Pressure exponent link** [Medium]: 99 % of the NO is formed in sub-3 ms PSRs (pilot, R, D) and ~1 % in the duct,
  whose core is only ~1800 K after mixing with the lean main products. Kinetically limited PSR NO has a weak pressure
  dependence (stoichiometric PSR n ≈ 0.14-0.30 in crn_stage_b.md 2.3). The network has no long, hot post-flame
  residence where p-sensitive thermal NO accumulates, so the low model pressure exponent is a consequence of the same
  structure.

## 3. Model's own phi slope (no runs; model_final.csv; Jet A pilot-and-main, ~9.5 bar, 20-bar days excluded)
Within-day slope d ln EI / d phi_metered (pooled OLS, one intercept per test day; ± standard error). "Pilot lean/rich" =
metered pilot phi < 1 or ≥ 1. Figure: `phi_slope.png` (dashed line: pilot phi = 1).

| T_fuel | subset | n (days) | NOx meas | NOx Stage B | NOx E1 | CO meas | CO Stage B | CO E1 |
|---|---|---|---|---|---|---|---|---|
| 366 K | all | 36 (10) | 5.1 ± 0.4 | 4.8 ± 0.6 | 5.3 ± 0.6 | −21.7 ± 0.9 | −14.3 ± 0.8 | −14.2 ± 0.8 |
| 366 K | pilot lean | 9 (4) | 6.3 ± 1.3 | 9.5 ± 1.7 | 10.3 ± 1.8 | −22.0 ± 3.0 | −11.4 ± 3.1 | −10.7 ± 3.0 |
| 366 K | pilot rich | 27 (9) | 2.8 ± 0.5 | 1.4 ± 0.4 | 1.7 ± 0.4 | −17.7 ± 1.5 | −11.6 ± 1.2 | −11.8 ± 1.3 |
| 589 K | all | 14 (3) | 3.7 ± 0.4 | 8.9 ± 1.0 | 8.7 ± 0.7 | −18.9 ± 0.5 | −18.6 ± 1.2 | −21.5 ± 2.0 |
| 589 K | pilot lean | 8 (2) | 5.7 ± 0.5 | 14.0 ± 0.8 | 12.2 ± 0.6 | −20.5 ± 1.1 | −20.7 ± 2.0 | −28.9 ± 4.2 |
| 589 K | pilot rich | 6 (3) | 0.8 ± 0.5 | 1.8 ± 0.7 | 2.8 ± 0.7 | −17.5 ± 2.1 | −8.6 ± 1.0 | −9.7 ± 0.6 |

Reading [High for the direction, Medium for the 589 K magnitudes, which rest on 2-3 days]:
- Both data and model show a knee where the pilot crosses stoichiometric. NOx climbs steeply while the pilot is lean
  and flattens once it is rich. The model's knee is too sharp: it is 1.5x (366 K) to 2.5x (589 K) too steep on the lean
  side and too flat on the rich side at 366 K. This is the signature of the budget above. With ~85 % of the NO coming
  from pilot nodes near phi 1, the model's NOx tracks the pilot's approach to stoichiometric. The measured NOx has an
  additional source that does not depend on the pilot being near stoichiometric.
- At 589 K the model is 2x low at the lean end (phi 0.37: ~5 vs ~12 g/kg) and right at phi ≥ 0.47. So the hot-fuel
  NOx that the model is missing sits at low pilot phi, where only a main-side or pilot-independent source can supply
  it. E1's bin D raises the lean end only by ~1 g/kg there.
- CO: at 366 K the model's slope is too shallow (−14 vs −22). The model CO floors at ~2.3 g/kg above phi 0.5 while the
  measured CO keeps falling to 0.7 g/kg. At 589 K the overall CO slope matches (−18.6 vs −18.9), but the rich-pilot
  branch is half the measured slope.

## 4. Sentences for the paper
In the calibrated network, about 85 % of the NOx leaving the combustor is formed in the pilot zone and 10-15 % in the
recirculation zone, while the lean main stream and the downstream duct contribute almost nothing. The pilot NO is mostly
thermal NO from near-stoichiometric pockets at 2400-2500 K, with a prompt contribution of roughly a quarter. Because the
main stream never gets richer than about phi 0.46 in the model, and becomes more uniform as the fuel is heated, the
baseline network can only raise NOx with fuel temperature through the pilot, and it reproduces a third of the measured
rise. Letting a fuel-temperature-dependent fraction of the main fuel burn near stoichiometric moves 13 % of the exit NOx
into the main stream at 589 K and recovers about two thirds of the rise, which points to hot-fuel spray behaviour in the
main circuit rather than the pilot as the missing mechanism. The same budget explains the weak modelled pressure
dependence, since almost all NO is formed in short-residence flame zones and none in a long hot post-flame region.

## Confidence and limits
- Budget numbers: [Verified] for this network and mechanism (closure exact). Whether the real combustor partitions NO
  this way is a model statement, not a measurement [Medium].
- Three cases, one per temperature; 237 is a different day than 244/245. A sweep would add ~9 runs (not done, compute rule).
- Pathway split depends on the skeletal mechanism (no NNH; reduced CH chemistry) [Medium].
- Pilot-only case is at a different configuration and pressure (config 7, 5 bar) and is over-predicted 2-3x by both models.
