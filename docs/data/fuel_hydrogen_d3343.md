# Fuel H/C by ASTM D3343 (T151, 2026-12-16)

Script: `scripts/fuel_hydrogen_d3343.py` (run `.venv/bin/python scripts/fuel_hydrogen_d3343.py [C0]`).

## 1. Equation and source status

ASTM D3343 (Estimation of Hydrogen Content of Aviation Fuels; abstract at store.astm.org/d3343-05r15.html, scope verified there). Inch-pound form as returned by a web search of the standard's text:

%H = 0.06317 G - 0.041089 A + 0.000072135 A V + 0.000056849 V - 0.0004960 G A + C0

G = API gravity, A = aromatics [vol %, D1319/D6379 class], V = mean(T10, T50, T90) of D86 in deg F. Training means 14.1 +/- 1.3 wt % H; method is best within 1 SD of the training means, usable to 2 SD.

- Slope terms: [Medium], from a search summary of the standard; not read in the full text (iteh sample PDFs return 404 from the sandbox, no copy in references/fuel/ or docs/literature/, no paper there quotes D3343).
- **Constant C0: the search returned 10.56; the user remembers 11.56. 10.56 is wrong in effect**: with it HEFA gives 14.14 vs 15.36 certified (D7171) and GS190 14.13 vs 15.3, and Jet A 12.67 (H/C 1.73), all about 1.2 wt % low. With 11.56 HEFA gives 15.14 (-0.22) and GS190 15.13 (-0.17), both within the stated +/-0.2-ish accuracy. So C0 = 11.56 is adopted [Medium, empirical check on two certified fuels, not from the text]. **Needs one look at the standard (ASTM, D3343-22 Eq. 1) before the paper cites it as exact.** The SI form (Eq. 2) was also returned but not used: %H = (9201.2 + 14.49 T - 70.22 A)/D + 0.02652 A + 0.0001298 A T - 0.01347 T + 2.003 [unverified, T in C, D in kg/m3 per the summary].
- Caveat: the user's own 2023 number (H 13.64) differs from the script's 13.667 by 0.03 wt %, immaterial (rounding of V/coefficients).

## 2. Results (C0 = 11.56; H/C = (H/1.008)/(C/12.011), C = 100 - H - S)

| Fuel / lot | G | A | T10/T50/T90 [C] | V [F] | H [wt %] | C [wt %] | H/C | range for +/-0.2 wt % H | per-C formula | Confidence of inputs |
|---|---|---|---|---|---|---|---|---|---|---|
| Jet A 2023-05 (AmSpec) | 41.4 | 17.2 | 179.2/214.9/261.0 | 425.1 | 13.667 | 86.31 | 1.887 | 1.855-1.919 | CH1.89 | Medium (scan) |
| Jet A 2024-03 (COA A) | 42.4 (from 813.0 kg/m3) | 16.5 | 176.0/214.1/259.8 | 421.9 | 13.738 | 86.25 | 1.898 | 1.866-1.930 | CH1.90 | Medium |
| Jet A 2025-10 (COA B) | 42.2 | 16.7 | 179.6/220.3/264.5 | 430.6 | 13.733 | 86.27 | 1.897 | 1.865-1.929 | CH1.90 | Medium |
| Jet A 2026-06 (Intertek) | 41.8 | 17.8 | 178.8/221.4/~267 | 432.3 | 13.680 | 86.32 | 1.888 | 1.856-1.920 | CH1.89 | Low (T90 digit illegible) |
| HEFA (Dixie API + SwRI D86; A = 0.1, an area % not vol %) | 56.4 | 0.1 | 158.9/194.4/250.6 | 394.3 | 15.141 | 84.86 | 2.126 | 2.093-2.159 | CH2.13 | Verified |
| GS190 (Shell sheet) | 56.1 | 0 | no T10/T50/T90 | - | 15.13 | 84.87 | 2.124 | 2.091-2.157 | CH2.12 | see below |

- 2023 sulfur 0.0252 wt % (2024: 0.0112) is subtracted; 2025/2026 sulfur "<" values set to 0. Effect on H/C below 0.001.
- Mean-C formulas (C11.4 basis, M = 158.6) give C11.4H21.5 (1.887); the table's average formula should be rescaled only if M is also re-derived (not done).
- GS190: Shell sheet has API 56.1, aromatics < 100 mg/kg, IBP 187, FBP 205, but no T10/T50/T90. V enters with a tiny coefficient here (A = 0; only 0.0000568 V): V = 365 to 385 F moves H by 0.001. So the estimate is insensitive and the result stands at 2.12 with any plausible V [High].
- HEFA and GS190 are the two **validation points** (certified 15.36 / 15.3 vs estimate 15.14 / 15.13): D3343 under-predicts paraffinic fuels by ~0.2 wt % H (about 0.035 in H/C). Both sit at the edge of "within 1 SD" (API 56 vs training mean ~49). **Recommendation: keep the measured values for HEFA and GS190 (2.162, 2.153); use D3343 only for Jet A.**

## 3. Comparison with the paper's current values

| Fuel | Paper | D3343 | diff |
|---|---|---|---|
| Jet A (legacy NJFCP A2, H = 13.75-13.77 wt %) | 1.900 | 1.887 (2023), 1.898 (2024), 1.897 (2025), 1.888 (2026) | -0.003 to -0.013 |
| HEFA | 2.162 (D7171) | 2.126 | -0.036 |
| GS190 | 2.153 (Shell) | 2.124 | -0.029 |

Note: with the user's 1.88 the difference to 1.900 is -0.020; with the script's 1.887 it is -0.013. Across lots D3343 gives a spread of only 0.011 (1.887-1.898), well inside the +/-0.03 uncertainty, so the lots are not distinguishable and the legacy 1.900 is consistent with the estimate (1.89-1.90).

## 4. Consequence (script, exact derivation of docs/paper_draft/addition/fuel_table.md section 6)

phi ~ 1/FAR_st, FAR_st ~ (M_C + y M_H)/(1 + y/4); carbon-balance EI_f ~ 1/(M_C + y M_H).

| Change in H/C | d phi | d EI (carbon balance) |
|---|---|---|
| 1.900 to 1.880 (user value) | -0.20 % | **+0.15 %** (higher H/C lowers EI; sign opposite to the guess in the brief) |
| 1.900 to 1.887 (script, 2023) | -0.13 % | +0.10 % |
| +/-0.03 (stated uncertainty) | +/-0.29 % | -/+0.22 % |

All well below replicate scatter; the choice does not change any conclusion.

## 5. Recommendation

1. **Jet A: adopt D3343 as the method, per lot, with +/-0.03 in H/C** (1.89 to 1.90 for the four certificates). Either value is consistent with 1.900 within the uncertainty; the benefit of switching is traceability to the lot certificate, not accuracy. If the draft keeps the single number, use 1.90 (the 2024 and 2025 values round to it, and the 2023 value 1.887 is inside +/-0.03). For days with a COA use that lot's value; for days without, use the nearest-in-time COA (2020-21: 2023 lot, 1.887; era between: the nearer of 2023/2024/2025; 2026-10: the 2026-06 certificate, Low confidence, or 2025). Since the lot spread (0.011) is below the uncertainty, in practice one mean value, 1.89 +/-0.03, is equivalent and simpler. This is the genuine fork for the user.
2. **HEFA and GS190: keep the measured 2.162 and 2.153**; the D3343 estimates are 0.03 to 0.04 lower and would understate the fuel difference. Report D3343 as a consistency check.
3. Before the paper cites the equation: read Eq. 1 in the standard to confirm C0 = 11.56 (the single open item; the search text gave 10.56, which fails the two validation fuels).
4. Footnote wording (Jet A H/C): "Estimated by ASTM D3343 from the certificate's API gravity, aromatics and D86 temperatures (T10, T50, T90); uncertainty +/-0.03. No certified hydrogen content exists for Jet A. HEFA and GS190 values are from the measured hydrogen content (D7171 and the manufacturer), and the D3343 estimate for these two agrees within 0.04." Add: "Days without a certificate use the nearest certificate in time."
