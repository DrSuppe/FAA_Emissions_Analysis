# T230 data-consistency checks (2026-12-20)

Paper text checked: `docs/paper_ideal/main.tex` and `supplement.tex` (read-only; line numbers as of 2026-12-20 and may drift while the Editor works, so match on the strings).
Data: reduction `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv` (262 cases, the `u3_run` of `configs/calibration.yaml`), conditions `data/processed/cases.csv` (rebuilt 2026-12-12 09:48), case sets `docs/analysis/reviewer_2026-12-15/case_manifest.csv`.

Scripts:
- (a) `PYTHONPATH=src MPLBACKEND=Agg .venv/bin/python scripts/run_pressure_exponent.py --out /tmp/t230_pexp` (the script that made `data/processed/analysis/2026-12-09_pexp`, which both pressure figures read; rerun to /tmp, stored folder untouched)
- (b) `.venv/bin/python scripts/checks/t230_table4_common.py`
- (c)-(e) `.venv/bin/python scripts/checks/t230_case_checks.py`

## (a) Pressure pairs — paper WRONG (stale inventory) [Verified]

The stored pexp folder (2026-12-09) predates the 2026-12-12 rebuild of cases.csv. Rerun on current data:

| | stored 12-09 (paper) | current data |
|---|---|---|
| matched high-P cases | 12 of 16 (unmatched 64, 65, 309, 311) | **14 of 16** (unmatched 64, 65) |
| Jet A n | 0.572 ± 0.028, 9 cases, 2 days, rule spread 0.045 | unchanged |
| GS190 n | 0.431 ± 0.060, 3 cases | **0.428 ± 0.046, 5 cases** (309↔295, 311↔297), 1 day |
| 2 MPa case leaner | 10 of 12 | **12 of 14** |
| max / median abs dphi (partner-averaged) | 0.011 / 0.003 | unchanged |
| regression, all P at 589 K | N 36, n 0.475 ± 0.086, T3 0.352 ± 0.285 /100 K | **N 38, n 0.453 ± 0.081, T3 0.393 ± 0.268** |
| regression with phi x lnP | n 0.607 ± 0.080 | **n 0.555 ± 0.077** |
| CO pairs | GS190 -0.37 ± 0.21 (N 3), all -0.97 | GS190 -0.46 ± 0.14 (N 5), all -0.93 |

Why 309/311 now match [Medium]: 295 and 297 (GS190, 2022-08-16, 589 K) now carry measured T_fuel 582/586 K and enter the 589 K level. Their pre-rebuild values are not on disk to confirm.
The referee's 0.426 differs from our 0.428 in the third decimal. Both round to 0.43, and 0.428 comes from the repo's own script.

Fig. 6 (`pressure_exponent_right.pdf`) and Supplement `pressure_exponent.pdf` both read `2026-12-09_pexp` (`scripts/paper_figures/fig_compact.py` pexp/pexp_right). **They change** once regenerated: GS190 gets 5 points instead of 3 (legend N=5), its band narrows from ±0.060 to ±0.046, and its dashed line moves by -0.003. The Jet A trace is unchanged. To regenerate: rerun the script into a new dated folder, repoint fig_compact.py, then rebuild both figures. Not done here because it writes paper figures.

Replacements:
- main.tex l.393: `Of the 16 cases near 2~MPa, 12 have such a match.` -> `Of the 16 cases near 2~MPa, 14 have such a match.`
- main.tex l.393: `$0.43 \pm 0.06$ for GS190 (3 cases on 1 day)` -> `$0.43 \pm 0.05$ for GS190 (5 cases on 1 day)`
- main.tex l.393: `A regression over the 36 cases at 589~K gives $n = 0.48 \pm 0.09$, or $0.61 \pm 0.08$ at $\phi = 0.45$` -> `A regression over the 38 cases at 589~K gives $n = 0.45 \pm 0.08$, or $0.56 \pm 0.08$ at $\phi = 0.45$` (0.555 → 0.56 by rounding half up)
- main.tex l.393: `The higher $T_3$ is worth 0.05--0.10 in $n$` -> `The higher $T_3$ is worth 0.06--0.11 in $n$` (0.393 x 0.10-0.20 / 0.7)
- supplement.tex l.669: `in 10 of the 12 matched cases` -> `in 12 of the 14 matched cases`
- supplement.tex l.673: `$0.35 \pm 0.29$ per 100~K` -> `$0.39 \pm 0.27$ per 100~K`; `would account for 0.05--0.10 of the pair exponent. This is the size of the gap to the regression value of 0.48.` -> `would account for 0.06--0.11 of the pair exponent. This is most of the gap to the regression value of 0.45.`
- Not recomputed [Medium]: the dphi correction at supplement l.669 ("raises n by about 0.02 for both fuels") needs redoing with the two new GS190 pairs.

## (b) Table 4 / Supplement S8 two-mode column — paper IMPRECISE (mixed populations) [Verified]

`residuals_final.csv`, ln(EI_NOx,model / EI_NOx,meas), sets split on ';'. The two-mode run adds GS190 295 and 297, lean case 5 and era case 623.

| set | baseline (own = common) | two-mode own (printed) | two-mode on common cases |
|---|---|---|---|
| GS190 | n 19, -0.30 / 0.32 | n 21, -0.21 / 0.23 | **-0.22 / 0.24** |
| Lean | n 43, -0.53 / 0.65 | n 44, -0.38 / 0.47 | **-0.39 / 0.48** |
| Era | n 71, +0.01 / 0.16 | n 72, +0.045 / 0.141 | +0.04 / 0.14 (unchanged) |

All other sets have the same cases in both runs and are unchanged. The referee's values are reproduced.
- main.tex l.422 and supplement.tex l.606: `$-$0.21 / 0.23` -> `$-$0.22 / 0.24`
- main.tex l.424 and supplement.tex l.609: `$-$0.38 / 0.47` -> `$-$0.39 / 0.48`
- Suggested src comment addition: "two-mode column on the baseline's cases (two-mode run also scores GS190 295, 297, lean 5, era 623)".

## (c) "90 with a CO value" — paper WRONG [Verified]

All 92 Jet A slope cases (manifest `slope_set`, 12 days) have finite, positive EI_CO and CO ppm in the current reduction. No filter in the repo gives 90. population_recount.md (T138) already flagged this, and the 90 is a carry-over from an earlier reduction (round-4 review, 2026-12-15). Fig. 3 (`fig_ei_tfuel.py`) drops only NaN CO, so it plots all 92.
- The sentence now sits in supplement.tex l.436 (moved from the paper, D46): `89 in the network's case list (slope within 0.001) and 90 with a CO value.` -> `89 in the network's case list (slope within 0.001), and all 92 have a CO value.`

## (d) Fuel properties — table gives certificate values, reduction uses legacy values: IMPRECISE [Verified]

What the reduction used (`hc_used`, `lhv_used_mj_kg` in emissions_cases.csv; `configs/fuels.yaml`; `reduction/fuel_props.py`):

| fuel | campaign | n | H/C | LHV [MJ/kg] | LHV source |
|---|---|---|---|---|---|
| Jet A | 2020-2026, all | 166 | 1.8995 | 43.18 | fuels.yaml (legacy) |
| HEFA-SPK | 2025 | 39 | 2.1624 | 44.02 | test sheet |
| HEFA-SPK | 2026 | 27 | 2.1624 | 44.108 | test sheet |
| GS190 | 2022 | 30 | 2.1528 | 44.00 | fuels.yaml (legacy) |

Two more points:
- LHV is not unused. It enters only the combustion efficiency (`emission_index.py` l.81: eta = 1 - 10.109 EI_CO/(1000 LHV) - EI_UHC/1000), so main.tex l.194 "Only their $H/C$ enters the reduction" is slightly too strong.
- The effects are negligible [Verified: computed]. The H/C difference 1.8995 vs 1.89 shifts stoichiometric FAR and phi by 0.09 %. The LHV difference 43.18 vs 43.243 moves eta by under 0.001 percentage points at EI_CO = 30 g/kg.
- Supplement S1 footnote e, "Days without a certificate use the nearest certificate in time", is wrong for the reduction: one constant property set is used per fuel.

Proposed text:
- main.tex l.194: `Only their $H/C$ enters the reduction.` -> `Only their $H/C$ enters the emission indices, and the net heat of combustion enters only the combustion efficiency.`
- main.tex l.211 Table 1 footnote, append: ` The reduction uses the facility's legacy inputs, $H/C$ = 1.900 and 43.18~MJ/kg for Jet~A, 2.162 with 44.02 (2025) or 44.108~MJ/kg (2026) for HEFA-SPK, and 2.153 with 44.00~MJ/kg for GS190. These shift $\phi$ by less than 0.1~\% and the combustion efficiency by less than 0.001 percentage points against the tabulated values.`
- supplement.tex S1 footnote e: `Days without a certificate use the nearest certificate in time.` -> `The reduction itself uses one set of legacy values per fuel for all days (Jet~A $H/C$ 1.900, 43.18~MJ/kg; HEFA-SPK 2.162 with 44.02~MJ/kg in 2025 and 44.108~MJ/kg in 2026; GS190 2.153, 44.00~MJ/kg).`

## (e) Fuel temperatures — footnote IMPRECISE [Verified]

Of the 262 cases, 257 have a logged mass-flow-weighted T_fuel and 5 do not (t_fuel_avg_degf missing):
- Cases 5, 6, 7 and 8 (Jet A, 2020-11-13, P+M, phi 0.37-0.53) have a main-line T_fuel of 290.8-292.0 K, which cases.csv substitutes (`t_fuel_source = main_line`).
- Case 641 (Jet A, 2026-10-22) has no fuel temperature at all.

Where the substitutes enter:
- Case 7 is in the 92-case slope set.
- Case 5 is scored in the two-mode H-LEAN set, which is the 44th lean case in (b).
- Cases 6 and 8 are only in the two-mode run's case list (no hold-out set).
- None is a calibration or paired-set case, and the baseline run predates them.
- The 291 K lower bound of the range at main.tex l.214 holds without the substitutes (lowest logged value 291.1 K).

Replacement:
- main.tex l.242: `n/a: $T_{fuel}$ not logged.` -> `n/a: mass-flow-weighted $T_{fuel}$ not logged. For four of these five cases (one 2020 test day) the main-line temperature, 291--292~K, is used in the later analyses, and one of them is in the 92-case slope set.`

Aside, outside T230 [Verified]: the max t_fuel_main_k in the 262 cases is 604.9 K, against "the main circuit alone reached 603~K" at main.tex l.214. The 603 K may refer to the GS190 main-only series, so check which population is meant.
