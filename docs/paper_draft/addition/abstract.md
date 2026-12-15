# Abstract, 200-word version (WP2, 2026-12-15)

<!-- src: user's abstract in docs/paper_ideal/main.tex; cuts only, no rewording. Stage B numbers in docs/figures/paper/model_meas_counts.md -->
Word count (LaTeX markup stripped, $\pm$ counted as one word): 191. Template limit 200.

## Proposed abstract (LaTeX)

\begin{abstract}
Gaseous emissions of three fuels, Jet~A, HEFA-SPK, and the Shell gas-to-liquid solvent GS190, were measured in a piloted, partially premixed, liquid-fueled swirl combustor.
At about 1~MPa the NO\textsubscript{x} emission index rises by 5.5~$\pm$~0.2~g/kg per 0.1 in equivalence ratio (pooled).
At matched equivalence ratio it rises with fuel temperature by 0.040~$\pm$~0.002~g/kg per kelvin for Jet~A and 0.024~$\pm$~0.006~g/kg per kelvin for HEFA-SPK.
The CO emission index falls by about 15 to 20\% per 100~K of fuel heating.
GS190 emits less CO than Jet~A (median ratio 0.83), whereas HEFA-SPK does not (1.30).
Between 10 and 20~bar, at a fuel temperature of 589~K, the NO\textsubscript{x} pressure exponent is 0.57~$\pm$~0.03 for Jet~A and 0.43~$\pm$~0.06 for GS190 from matched pairs.
A physics-based chemical reactor network of the combustor and the sampling train is calibrated with four parameters.
Inside its regime (equivalence ratio of 0.42 or more, pilot-and-main operation), it reproduces NO\textsubscript{x} within a factor of two for every calibration and hold-out case, and CO for 89 to 95\% of the calibration, fuel-temperature, and HEFA-SPK hold-out cases.
\end{abstract}

## Sentences and clauses cut (all from the abstract in docs/paper_ideal/main.tex; nothing paraphrased)
1. "Samples were extracted per SAE ARP1256 ... at 1~Hz." (method detail, belongs in the body)
2. "The data set comprises 262 steady cases from 21 test days, ... equivalence ratios of 0.26 to 0.61." (in Test Matrix)
3. "Most pilot-and-main cases (203 of 262) lie at about 1~MPa; pilot-only cases run at 0.48 to 0.57~MPa."
4. "Combustion efficiency in pilot-and-main operation is 99.92\% ... 99.54\% at the median." (body, Results)
5. "The air temperature varied by only 7~K at 1~MPa, so its effect is not resolved." (body)
6. Clause cut from the pressure sentence: ", and it rises with equivalence ratio". The matched pairs give 0.29 +/- 0.68 for the phi dependence, so the claim is unsupported.
7. "These data do not constrain the exponent at 366 or 478~K or for HEFA-SPK, and, to the authors' knowledge, no independent study ... has been reported." (novelty claim and limits go to the body or conclusion)
8. Clause cut from the model sentence: ", implemented in Cantera with the HyChem~A2 skeletal Jet~A mechanism extended with NO\textsubscript{x} chemistry," (model internals, r3 review).
9. "The lean branch and pilot-only operation lie outside this regime, where the model overpredicts CO." (a caveat worth restoring if the limit allows; at 191 words about 9 remain)
10. "The NO\textsubscript{x} prediction depends most on the recirculation and flow-split inputs, and the film entrainment length governs CO."
11. "Referencing the measured indices to the combustor rather than to the analyzer permits direct comparison ..."
12. Keywords already trimmed (soot, LII) in main.tex.

Note on the cut "it": the user's sentence "Inside its regime ... it reproduces ..." keeps its antecedent through the retained model sentence. The CO and NOx counts in sentence 8 (89 to 95\%, every case) predate the Stage B refit and must be re-checked against docs/figures/paper/model_meas_counts.md before submission (Stage B: NOx 100\% within factor 2 on CAL, H-T, H-HEFA, H-GS190; CO 94, 100, 95, 84\%).
