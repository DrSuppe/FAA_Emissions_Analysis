# U8. NOx pressure exponent: measured at 589 K, predicted elsewhere (D25 = B, 2026-12-09)

Status: **spec, architect 2026-12-09**; part 1 implemented 2026-12-09, branch pexp-part1; part 2 waits for the D21 re-fit's theta* (run 2026-12-09_d21).
Scout record: `docs/analysis/pressure_exponent_scout_2026-12-09.md`, `scripts/pressure_exponent_scout.py` (F10). This spec
turns the scout into pipeline code with tests, a figure for the paper, and the model extension.

## 1. Goal and definition of done

The paper states the pressure exponent n of NOx, EI_NOx ~ P^n at fixed phi, T3, T_fuel and reference velocity, (i) as
measured from the 10-vs-20 bar day pairs at fuel temperature 589 K for Jet A and GS190, with uncertainty and limits, and
(ii) as predicted by the calibrated network over phi, fuel temperature and fuel at 5, 10 and 20 bar, shown to reproduce
(i) where the data exist. Done when `pressure_exponent.csv`, `pressure_exponent_model.csv`, the figure and the Results
paragraph exist, each number traceable to a run folder, and a verifier has recomputed n from the pair table by hand.

## 2. Definitions (invariants)

- Pair: one high-pressure (P4 > 15 bar) pilot-and-main case with a valid carbon-balance EI and one low-pressure case
  (P4 8-11 bar) of the same fuel with |dphi_metered| <= 0.015, |dT_fuel| <= 20 K, |dT3| <= 40 K, nearest in
  (dphi/0.015 + dT_fuel/20 + dT3/40). **Ruling 2026-12-09 (after the part 1 hand-back):** a single-partner rule
  makes the Jet A exponent depend on the tie-break (0.54 with file order, 0.57 with the metric, 0.60 with config
  first), so the canonical estimate uses ALL eligible low-pressure partners of each high-pressure case:
  n_i = [ln EI_hi - mean_j ln EI_lo,j] / mean_j ln(P_hi/P_lo,j) over the k_i partners (k_i reported), sigma_n,i =
  sigma_ln sqrt(1 + 1/k_i) / ln(P_hi/P_lo). The single-partner variants are kept as a method-sensitivity table
  (`method_sensitivity.csv`: n per fuel under all-partners, nearest-by-metric, nearest-by-file-order, config-first)
  and the paper quotes the all-partners value with the formal uncertainty AND the method spread. Measured EI from
  the U3 run named in `configs/calibration.yaml` (`u3_run`), never the sheet.
- n_pair = ln(EI_hi/EI_lo) / ln(P_hi/P_lo); sigma_n = sqrt(2) sigma_ln / ln(P_hi/P_lo) with sigma_ln the replicate
  scatter of the observable (NOx 0.05, CO 0.10; calibration.md 2). Per fuel: inverse-variance weighted mean, its standard error, and the sample standard deviation of the n_i;
  the quoted uncertainty is the larger of the standard error and sd/sqrt(N).
- Pooled regression on the 589 K pilot-and-main cases of Jet A and GS190: ln EI = a + n ln(P/10 bar) + b (phi - 0.45)
  + c (T3 - 760 K)/100 + d_fuel, and the same with an (phi - 0.45) ln(P/10) interaction; report n, its standard error,
  the interaction and the residual standard deviation. The two forms are both reported; the paper quotes the pair
  result as the primary number and the regression as the consistency check.
- Model exponent: n_model(phi, T_fuel, fuel) = [ln EI(20 bar) - ln EI(10 bar)] / ln 2 from the network at theta* of
  the D21 re-fit, with the per-case inputs of a reference case scaled so that mdot_air/P4 is constant (as in the
  experiment: reference velocity held), T3 as measured on the reference case (the T3 shift of 10-20 K between the
  10 and 20 bar days is NOT reproduced; its effect is quantified separately by one run with T3 + 15 K). Also at 5 bar
  for the trend. Pathway split: NO formed through the thermal (Zeldovich), N2O and prompt (HCN/NCN) routes, read from
  the network's reaction-path accounting at each pressure (crn_stage_a.md; if the network does not expose it, the
  coder reports which rates are available and the architect decides; no new chemistry is added).

## 3. Part 1 (coder now, light compute): measured exponent

- `src/faa_emissions_analysis/analysis/pressure_exponent.py`: `make_pairs(targets, cases, tol) -> DataFrame`,
  `pair_exponents(pairs, sigma) -> DataFrame`, `per_fuel(pairs) -> DataFrame`, `pooled_regression(df, interaction)`
  (numpy least squares, no statsmodels), `inventory(cases) -> DataFrame`.
- `scripts/run_pressure_exponent.py --out data/processed/analysis/<date>_pexp` writes `inventory.csv`, `pairs_nox.csv`,
  `pairs_co.csv`, `per_fuel.csv`, `regression.json`, `README.md` (numbers and the limits paragraph), and the figure
  `pressure_exponent.png`: left, ln EI_NOx vs ln P for the pairs (lines per pair, colour fuel, marker config); right,
  n per pair vs phi with error bars and the per-fuel means. Style as `scripts/paper_figures` (same fonts, width).
- Tests on a toy table: a planted exponent 0.5 is recovered exactly by the pair and the regression paths; the pairing
  prefers same config and nearest day; a case outside the tolerances is unmatched and listed.
- Acceptance: reproduces the scout within rounding (Jet A 0.54 +/- 0.03 with 9 pairs at |dT3| <= 40 K, GS190 0.43
  +/- 0.06 with 3 pairs; pooled 0.48 +/- 0.09, interaction form 0.61 +/- 0.08, interaction 3.1 +/- 0.8).

## 4. Part 2 (after the D21 fit): model exponent

- `scripts/run_pressure_sweep.py --fit data/processed/calibration/<run>/fit.json --out <folder>`: reference cases =
  one nominal case per (fuel, T_fuel level) from CAL/hold-outs at 10 bar with phi 0.45-0.50; sweep phi
  {0.42, 0.46, 0.50, 0.55, 0.60} x P {5, 10, 20 bar} x T_fuel {366, 478, 589 K} x fuel {Jet A, GS190, HEFA (flagged:
  Jet A mechanism)}, 20 cells, final-stage tolerances; about 135 network runs, 8 workers, roughly 1-2 h. Output
  `pressure_exponent_model.csv` (n_model per phi/T_fuel/fuel, 10-20 bar and 5-10 bar), the pathway split per point, the
  T3 + 15 K sensitivity, and a comparison table against the measured pairs at 589 K (model n at the pair's phi vs
  measured n). Figure: n_model vs phi, one panel per fuel temperature, measured pairs overlaid at 589 K.
- Per-zone NO budget (D26 = B, 2026-12-09): for every sweep point, the NO (and NO2) mass flow leaving each network
  element (pilot banks PP/PS, recirculation R, main bank M, PFR chain) and the net NO formed inside it, so the paper can
  say which zone carries the pressure sensitivity (Correa 1993: the exponent rises toward near-stoichiometric gas) and
  whether fuel heating moves NO formation between pilot and main. Output `zone_budget.csv` (point, element, NO_in,
  NO_out, NO_formed, share of total); the network already exposes element outflows (crn_stage_a.md 3); if the
  per-element NO formation is not exposed, the coder reports it and the architect decides (no new chemistry).
- Acceptance: at 589 K the model n lies within the measured scatter for Jet A and GS190, or the discrepancy is stated
  as a model limit (it is a hold-out-style check: the fit used the 20 bar cases but never n explicitly).

## 5. Paper

Prior art on this rig (docs/literature/mcdonald_prior_work.md): McDonald et al. AIAA 2021-3480 report a NOx pressure
exponent of 0.4-0.8 (GS190, 10 vs 20 bar at 584 K), and the journal draft about 0.5 for Jet A. U8 therefore does not
claim the first measurement; its contribution is (a) a matched-pair exponent with a stated uncertainty and the
day/T3 confounds made explicit (Jet A 0.54 +/- 0.03, GS190 0.43 +/- 0.06, scout F10), (b) the phi dependence, and
(c) the calibrated network's extension over fuel temperature and fuel with the pathway attribution. The text cites
McDonald for the earlier range and states the improvement in those terms.

Introduction gains a hedged 'what this data set adds' paragraph from docs/literature/positioning_sources.md (gaps 1-3,
to the authors' knowledge, cited). Results subsection "Pressure scaling of NOx" (one figure, one table row per fuel; the
measured n(phi) and the zone budget are the interpretive thread of the Results, D26 = B) and one sentence in the abstract
only if D20's data-only rule is met (the pair result is data). Claims at 366/478 K and for HEFA are labelled model
predictions. Literature values for comparison come from the D26 survey (T76), cited, never recalled.

## 6. Open decisions for the user

None at kickoff beyond D25. If the network has no pathway accounting (2 above), the architect decides between adding
a diagnostic (Stage B) or dropping the pathway split from the GT2027 draft.
