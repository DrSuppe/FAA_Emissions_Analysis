# T134: verification of Codex's five mathematical claims (section 3 of codex_2026-12-15_on_pre_response_text.md)

Verifier pass, read-only, 2026-12-15. Scripts: /tmp/t134.py, /tmp/t134b.py (not kept; every number below is reproducible
from the files named). Data: `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`, `data/processed/cases.csv`,
`data/processed/calibration/2026-12-13_stageb_e1_lowS/{fit.json, model_final.csv, profiles_full/S_589_*.json}`,
pairs re-built with `scripts/run_pressure_exponent.py` (`load`, `pair_table`). Paper line numbers refer to
`docs/paper_ideal/main.tex` as of this check (the file was being edited concurrently; quote the sentence, not the line).

| # | Claim | Verdict |
|---|---|---|
| 1 | CB EI not exactly invariant to film N2 with the ambient-CO2 term | CONFIRMED (0.26-0.38 % at this rig) |
| 2 | 99.5 % / 2.9 % / 15 outside 0.85-1.15 are incompatible | REFUTED as maths, CONFIRMED as a labelling error |
| 3 | S bounds allow negative node phi | PARTLY (current fit fine; profile edge and the old Morris space clip) |
| 4 | pilot crosses phi = 1 at global phi ~0.45 | CONFIRMED (0.4515), already in the paper |
| 5 | phi tolerance can move n by ~0.07 | CONFIRMED as bound; actual mismatch biases n low by ~0.02 |

## 1. Carbon-balance invariance

Code: `reduction/emission_index.py::_ei_core`, Z = (2 - x_CO - ... + x_NO2)/s, P0 = (2Z - H)/(4(1 + h - c Z/2)),
EI_f proportional to (1 + c P0)/s with c = x_CO2,a = 412 ppm.

Derivation (wet basis, complete combustion, per mole fuel C, A mol air containing c A mol CO2, F mol added N2):
x_C = (1 + cA)/(A + F + H/4), so Z = (4A + 4F + H)/(2(1 + cA)) and
P0 = (A(4 - cH) + 4F)/(4 - cH - 4cF) = A + F(1 + O(c)). The true EI needs the factor (1 + cA) (ambient carbon comes
with the air only); the code uses (1 + cP0), so the film is credited with ambient CO2 it does not carry:
bias = cF/(1 + cA) to first order. Codex's algebra is right.

Reproduced with the code's own `emission_index_cb` on a synthetic wet composition:

| case | P0 | EI bias |
|---|---|---|
| A = 14, F = 0, H/C 1.9 | 14.000 | 0 (exact) |
| A = 14, F = 7 (Codex example) | 21.062 | **+0.289 %** |
| rig, film N2 = 0.47 x air mass (0.486 mol/mol), phi 0.37 | | +0.383 % |
| rig, phi 0.45 | | +0.314 % |
| rig, phi 0.55 | | +0.257 % |

So the measured CB EI is biased high by about 0.3 % (0.26-0.38 % over the phi range), and the bias falls with phi
(slope about -0.7 % per unit phi, negligible against the measured d ln EI/d phi of about 3.8). Not checked here:
Codex's "order of magnitude above the humidity sensitivity".

Second finding (not raised by Codex): the network's EI (`model/network.py::emission_indices`) has no ambient-CO2 term,
EI_i = X_i/(X_CO2 + X_CO + X_UHC) x n_C/MW_fuel x M_i, with dry, CO2-free air. That is exactly dilution-invariant, but it
is not "the same carbon-balance expression" as Eq. 3. Measured and modelled EI differ in basis by the same ~0.3 %.
Negligible against the 5 % sigma floor, but the sentence is literally wrong.

Paper changes:
- "The carbon-balance emission index is unaffected by the film." ->
  "The carbon-balance emission index is unaffected by the film to within 0.4~\%: Eq.~(3) assigns ambient CO\textsubscript{2} to the film nitrogen as if it were air, which raises EI by 0.26 to 0.38~\% over the tested $\phi$ range."
- Contributions paragraph "reduced on the carbon-balance basis, which is invariant to dilution" -> "... which is insensitive to dilution (0.4~\% at the film flow of this rig)".
- Model EI sentence ("with the same carbon-balance expression ... the film dilution cancels from both") ->
  "Model emission indices are formed from the merged sampling-plane composition on the carbon-balance basis. The model air carries no CO\textsubscript{2}, so the ambient term of Eq.~(3) is omitted, and the film dilution cancels; the two bases differ by the 0.3~\% film term above."
- Alternative (cleaner): apply the ambient correction to the air stream only, i.e. replace (1 + cP0) by (1 + c(P0 - F_film)) with F_film from the metered film flow. Codex's preferred fix; a reduction-code change, so architect's call.

## 2. Closure statistics

Recomputed:

| quantity (column) | n | mean | sd | range | outside 0.85-1.15 |
|---|---|---|---|---|---|
| facility sheet carbon balance (`carbon_balance_pct_sheet`) | 256 | 99.49 % | 2.91 % | 89.0-109.3 % | **0** |
| film-N2 share beta (`beta_n2`) | 261 | 1.041 | 0.088 | 0.773-1.374 | **15** (6 low, 9 high; 8 of the 9 high are 1.150-1.160) |
| metered/CB EI ratio (`ei_nox_ratio_metered_cb`) | 261 | 0.978 | 0.028 | 0.876-1.071 | 0 |

`flags.py` sets `carbon_closure_out = out_cb OR out_beta`; all 15 flags come from beta. So 99.5 % and 2.9 % describe the
sheet carbon balance (256 cases), and the 15 describe beta (261 cases). Mutually consistent; Codex's bound
(sd >= 3.48 %) applies only if one quantity were meant, which it was not. But the paper text invites exactly that reading:
the case-flag sentence calls beta "a carbon closure". The current main.tex no longer contains 99.5 / 2.9 (they survive in
`sections/reduction.tex` and `main_pre_2026-12-14.tex`, F7); the flag sentence is still there.

Paper change (appendix case flags):
- "15 have a carbon closure outside 0.85 to 1.15" ->
  "15 have a film-nitrogen share $\beta$ outside 0.85 to 1.15 (the facility carbon balance lies within 89 to 109~\% for all 256 cases that carry it)".
- If 99.5 % / 2.9 % return anywhere: "the facility carbon balance averages 99.5~\% (standard deviation 2.9~\%, 256 cases)".

## 3. Unmixedness nodes

Code (`model/network.py`): S per section = S_366 + (S_589 - S_366)(T_fuel,section - 366)/223, through `effective_s`
(softplus floor eps 0.002, so S > 0 always; Stage A `hard` floor max(S, 0)). Pilot sections: 3-node Gauss-Hermite
`bank_bins`, phi_k = max(phi(1 + S z), PHI_FLOOR = 0.05), fuel rescaled to the section total when a node is clipped.
Main: `split_quadrature`, burning nodes above phi_ext (always positive), one extinguished node at the truncated-normal
mean phi(1 - S lambda), clipped at 0.05 and fuel rescaled (`bank_bins_split`). No error is raised; a negative node is
silently clipped and the fuel moved to the other nodes (effective S reduced).

Bounds (current fit, `calibration_stageb_e1_lowS.yaml`): S_366 0.02-0.6, S_589 0.002-0.6. Model fuel temperatures
288-605 K (main), 298-595 K (pilot), so S is extrapolated slightly outside the 366-589 K anchors.

| point | S_366 | S_589 | J | S over 288-605 K | 1 - sqrt3 S_max |
|---|---|---|---|---|---|
| fit | 0.160 | 0.014 | 1.052 | 0.004-0.211 | +0.63 |
| profile S_589 = 0.40 | 0.370 | 0.401 | 2.16 | 0.36-0.40 | +0.30 |
| profile S_589 = 0.50 | 0.394 | 0.500 | 2.13 | 0.36-0.51 | +0.12 |
| profile S_589 = 0.60 | 0.395 | 0.600 | 2.06 | 0.32-**0.615** | **-0.065** |

- Fit and its interval (S_589 0.014 +/- 0.073): no node near zero. Unaffected.
- Last profile point: S > 1/sqrt3 for pilot fuel above ~564 K, so the lean pilot node is clipped to phi 0.05. Main
  extinguished node stays positive there: phi_ext/phi_main = 0.25-0.32 / 0.3-0.5 >= ~0.55, giving phi_e/phi >= ~0.2 at
  S = 0.6 (it turns negative only for phi_ext/phi < ~0.3). That point is ΔJ ≈ +1 above the minimum and does not set any
  quoted interval. Its J is that of a clipped (narrower) distribution.
- Codex's S0 = 0.5, S1 = 0.002 /K example is the older (S0, S1) space (`calibration_d27.yaml`: S0 0-0.5, S1 -8e-3..2e-3),
  used by the Morris screening (paper: "run on an earlier version of the network with S_0, S_1 ..."). There S reaches
  ~0.96 at 596 K and negative values are hard-floored to 0; the clip compresses S's range, so S's elementary effects in the
  screening are understated over part of the space. The ranking conclusion (inputs above free parameters) is not
  overturned by that direction of bias, but the handling must be stated.

Paper sentence to add (model section, after the quadrature):
"Nodes with $\phi$ below 0.05 are clipped to 0.05 and the section fuel is restored by rescaling, so $S$ above $1/\sqrt{3}$ acts as a narrower distribution. The fitted $S$ stays below 0.22 over the tested fuel temperatures, and only the last profile point ($S_{589} = 0.6$) and part of the screening range of the earlier ($S_0$, $S_1$) version reach the clip."
Optional code fix (architect): cap S below 1/sqrt3 in the pilot GH rule, or bound S_366, S_589 at 0.55 so the extrapolation to 605 K stays admissible.

## 4. Pilot phi

Pilot fuel share (FTIR cases with main fuel, 261): median 0.3007, IQR 0.298-0.304 (a few pilot-only-like rows up to 1.0;
per-fuel pooled mass shares GS190 0.300, Jet A 0.330, HEFA 0.423 are pulled by those). With a_pilot = 0.1362:
phi_pilot = 2.21 phi, phi_main = 0.81 phi; the pilot reaches phi = 1 at global **phi = 0.4515**. Codex's table reproduces to
+/-0.007.

Data and model both change there (`zone_no_budget.md` sec. 3, within-day d ln EI/d phi): measured 6.3 (lean pilot) vs 2.8
(rich) at 366 K, 5.7 vs 0.8 at 589 K; network 9.5-14.0 vs 1.4-1.8. The paper already carries this (results, "The response
to equivalence ratio also tests the model ... steep while the metered pilot equivalence ratio is below one and flat once
it is above one"), so Codex's "overlooked" is out of date against main.tex. Missing: the global phi of the crossing, and the
link to the pressure pairs, which span phi 0.37-0.52 across the knee (Jet A pair n rises from 0.48 at phi 0.37 to 0.66 at 0.50).

Paper change: append to that sentence "(global $\phi \approx 0.45$ at the nominal pilot fuel share of 0.30 and air share of 0.136)". Optionally note in the pressure section that the pairs straddle this crossing.

## 5. Pressure pairs

Tolerance (`analysis/pressure_exponent.TOL`, paper App.): |dphi| <= 0.015, |dT_fuel| <= 20 K, |dT3| <= 40 K, 2 MPa case vs the
mean of all matching 1 MPa cases. 14 matched 2 MPa cases (9 Jet A, 5 GS190); means n = 0.569 and 0.426 reproduce 0.57 / 0.43.

Sensitivity, Jet A 589 K ~1 MPa pilot-and-main, within-day (3 days, 14 cases): dEI/dphi = 59.6 g/kg, d ln EI/d phi = 3.76
(Codex's 55 g/kg is close; 55/16.3 = 3.4).
- Worst case at the tolerance: dn = 3.76 x 0.015 / ln 2 = **0.081** (Codex 0.071). At the lean-pilot slope (5.7) 0.12. Inside
  the upper end of 0.05-0.10 only marginally; it is a bound, not the realised error.
- Realised mismatches (phi_hi - phi_lo-mean): |dphi| median 0.0027, max 0.0110; signed mean -0.0030 (Jet A), -0.0044
  (GS190); 12 of 14 negative. The 2 MPa case is systematically slightly leaner, so the pairs bias n **low** by
  3.76 x 0.0030/0.69 = **0.016** (Jet A) and 0.024 (GS190); largest single pair 0.06. Corrected n about 0.585 and 0.45.
  Inside the stated 0.05-0.10, but signed and correctable.

Paper changes (pressure appendix, after the tolerance sentence):
"In practice the pairs match to $|\Delta\phi| \le 0.011$ (median 0.003). The 2~MPa case is the leaner one in 12 of 14 pairs, and correcting each pair with the measured within-day slope ($d\ln EI/d\phi = 3.8$) raises $n$ by 0.02 for both fuels (0.59 Jet~A, 0.45 GS190)."
Either report corrected values or keep 0.57/0.43 and state the +0.02 phi correction next to the T3 term (which acts in the
opposite direction, -0.05 to -0.10).
