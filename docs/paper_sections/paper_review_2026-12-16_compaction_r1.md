# Compaction advice, Reviewer 1 (experimental emissions), 2026-12-16

Basis: full read of main.tex body (sections, floats and all prose paragraphs; appendices skimmed by heading and opening text). Line counts below are non-comment tex lines, which are paragraph-sized and uneven. I calibrated the page estimate to the actual 25 pages: roughly 129k characters of prose plus 20 floats gives 25 pages, so one page of prose is about 7.5k characters, or about 38 of the long tex lines, not 55. Where it matters I give both.

## 1. The result, from the bench

Heating Jet A from 366 to 589 K at matched equivalence ratio raises NOx by 48 to 69 %, a mean slope of 0.041 +/- 0.007 g/kg/K that is steeper below 400 to 450 K than above and is far larger than the sensible-heat estimate (15 to 19 %), while CO falls by about 19 % per 100 K; the pressure exponent is 0.5 to 0.6 and HEFA-SPK and GS190 sit inside the budget of Jet A. The reactor network reproduces levels but only 57 % of the slope after a main-fuel near-stoichiometric share is added, and it does not beat a two-variable regression on NOx, so the mechanism is a candidate, not a finding.

## 2. Keep list (a reader must be able to check the experimental claims)

Figures: fig:comrad (shrink to half column), fig:knee (both panels, this is the slope and the flattening), fig:ei_tfuel (NOx and CO vs fuel temperature, both modes), fig:ei_phi (the fuel comparison and the phi dependence), fig:pressure_exponent (the pair-based exponent). fig:crn only if the model stays in the paper at all; make it a column-width figure.
Tables: tab:unc_budget (the one table that makes every comparison checkable, keep whole), tab:fuels (trim the rows the reduction does not use: viscosity, flash point, sulfur, surface tension go to the supplement, keep density, H/C, molar mass, heating value, aromatics), tab:matrix (small, it is the sample size), tab:holdout (shrink to calibration, HEFA, GS190, lean, 2 MPa, pilot-only and the regression columns).
Paragraphs:
- Intro: "A second change concerns the fuel", the three-gaps paragraph, and the contributions paragraph. Keep, tighten.
- Experiment: the injector/operating-modes paragraphs, the film purge paragraph (the film is a third of the exhaust, a reader will ask), the Diagnostics probe/line/FTIR paragraphs (ARP1256, 191 C line, MKS FTIR), the "The data set comprises 262 steady cases" paragraph with the circuits-heated-together caveat.
- Data Reduction: "The FTIR reports wet mole fractions", the film hypothesis test ("The film purge adds nitrogen equal to 0.47..."), "The carbon-balance emission index is insensitive to the film", the metered-versus-carbon closure paragraph ("The emission index can also be formed from the metered flows" with the 2022/2025 CO2 step), "The uncertainty of the results has four parts", "Table unc_budget collects these terms". This is the closure step the experimental claims rest on.
- Results 4.1: "NOx increases with fuel temperature when the equivalence ratio is fixed" (slope, day bootstrap, HEFA/GS190), "The response is concave" (0.072 below 350 K, 0.53 of the rise by 450 K), "The slope is robust to how the days are weighted" (as a two-sentence summary), "CO decreases with fuel temperature", the sensible-heat paragraph ("Heating the fuel from 366 to 589 K raises the adiabatic flame temperature").
- 4.3 the pooled-fit and CO-vs-phi paragraphs and the efficiency paragraph; 4.4 pressure scaling, first paragraph (three days, always 589 K), pair exponent and the LDI comparison.
- Conclusion: the NOx, CO, fuel-comparison and pressure paragraphs; the model paragraph at half length.

## 3. Move list and cut list

Supplement (est. tex lines; about 38 lines per page of print):
- tab:slope_robust and its text (Sec. 4.1): 9 + 6 lines. Leave one sentence with the range 0.036 to 0.046.
- Viscosity/drop-size proxy paragraph, "We also tested whether the flattening collapses": 6 lines.
- Appendix Reduction Details (steady windows, carbon-balance equations, flags) and Closure History with fig:closure: about 45 lines. Keep Eq. EIf and P0 in the body (about 6 lines) because the nomenclature uses them.
- Appendix Model Details (quadrature, tab:crn_elements, screening, profile bands, numerical closure): about 60 lines.
- Sec. 3 Model: Inputs and Parameters, heat-loss paragraph, Calibration and Hold-Out Design details, tab:params: about 55 lines. Keep a 12-line summary (four parameters, calibrated at 366 and 589 K on 52 cases, hold-out sets defined).
- Results 4.5: fig:zone_no and its paragraphs (about 20 lines), fig:main_only with its paragraph (about 14), tab:limits (about 17), tab:alternatives (about 15), lean-branch details and fig:model_meas (about 25), the two-mode bullet list detail (about 18), the diesel/lean-flame analogy paragraph (5).
- Appendix Pilot-Only CO, Sensible-Enthalpy Bound: about 20 and 25 lines. The bound result already sits in the body paragraph; keep a two-line pointer.
- Sec. 2.2 fuel-table footnotes, Sec. 2.1 chamber geometry and hole sizes, matrix figure fig:matrix (the table already says this): about 12 lines plus one float.
Cut outright (repetition): the abstract's "% src" comments are harmless but the Conclusion restates the slope, flattening, 57 % and exponent a third time (cut about 12 lines); the Intro roadmap sentence; the "pilot-only" paragraph (Sec. 4.2) that repeats the film argument; the repeated "star-share" statement of the two-mode result in 4.5 versus the Conclusion; the paragraph on calibration dependencies that duplicates tab:limits (about 8 lines); the second explanation of the day bootstrap in Sec. 3 (reduction) versus 4.1.

## 4. Merge

- Sec. 3 and Sec. 4: put Data Reduction and Reactor-Network into one "Reduction and model" section? No. I would instead merge Experiment Description and Data Reduction into one section "Experiment and Data Reduction", with uncertainty last.
- Merge 4.1 and 4.2 (pilot-only is one paragraph) and fold 4.3 (phi sweeps, fuels) and 4.4 (pressure) into one "Other dependencies" subsection.
- Reactor network: fold the model section into Results 4.5 as a "Mechanism test" subsection, with a short method opening. This removes about 40 lines of section scaffolding and the roadmap text.

## 5. Estimated pages after my list

Prose after cuts is about 52k characters (about 6.9 pages: intro 4k, experiment and reduction 11k, model 5k, results 25k, conclusion 3k, short appendix 4k). Floats kept: about 3.2 pages (ten items, three of them full width). Title, abstract, nomenclature about 0.8 page, references about 1.3 pages (reference length not checked, assumption). Total about 12.2 pages. So the list gets to the limit within half a page; one more lever is trimming the nomenclature to the symbols used in the body (about 0.2 page) and tab:holdout to six rows.

## 6. Risks of over-cutting

1. Losing the closure step. The metered-versus-carbon 2022/2025 CO2 shift, the 0.47 film nitrogen test and the one span check are what make the absolute levels and the fuel comparison defensible. A reviewer who cannot see them will assume the film or the span could explain the fuel differences. Keep them, even terse.
2. Presenting the slope without its limits. If the day-bootstrap, the 60 of 89 cases from two days, and the HEFA/GS190 three-day caveat go to the supplement, the paper reads as a clean 0.041 and the "fuel comparison is inside the budget" claim looks like an omission. The budget table plus two sentences must stay in the main text.
3. Making the model look like a result. Cutting tab:limits, the regression comparison and the GS190 and lean failures while keeping "57 %" turns an honest candidate-mechanism test into an overclaim. The regression-beats-network sentence and the 2 MPa low exponent must stay with the 57 %.
