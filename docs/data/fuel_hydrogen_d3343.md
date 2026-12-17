# Fuel H/C by ASTM D3343 (T151, corrected T159 2026-12-16)

Script: `scripts/fuel_hydrogen_d3343.py` (run `.venv/bin/python scripts/fuel_hydrogen_d3343.py [C0]`).

## 1. Equation and source [Verified]

Source: ASTM D 3343-95 (Reapproved 2000), "Standard Test Method for Estimation of Hydrogen Content of Aviation Fuels", file `references/D3343.PDF`, read in full (4 pages). This is the 1995/2000 edition, not D3343-22; later editions may differ [unverified], and the T151 note's "D3343-22" and abstract link (d3343-05r15) were not this text.

Eq. 1 (section 3.1, p. 1), inch-pound units, as printed:

%H = 0.063 17 G - 0.041 089 A + 0.000 072 135 AV + 0.000 056 84 GV - 0.000 496 0 GA + 10.56

G = API gravity [deg API], A = aromatics [vol %, D1319], V = mean of the D86 10/50/90 % recovered temperatures [deg F]; %H = mass percent. **Constant 10.56** (section 3.1; also in Fig. 1 on p. 3). Eq. 2 (p. 2, SI): %H = (9201.2 + 14.49 T - 70.22 A)/D + 0.026 52 A + 0.000 129 8 AT - 0.013 47 T + 2.003, T = mean(T10,T50,T90) [deg C], D = density [kg/m3 at 15 C]. Section 3.2: Eq. 1 is a least-squares fit, Eq. 2 a unit conversion of it.

Worked examples (section 6, p. 2): Eq. 1 with G=44, A=12, V=400 gives 13.93; Eq. 2 with D=805.9, A=12, T=205 gives 13.94. The script reproduces 13.931 and Eq. 2 gives 13.937 [Verified by computation].

Applicability and precision:
- Scope (1.2): liquid hydrocarbon fuels meeting D910, JP-4/5/6/7, Jet A/A-1/B specs. Note 2: justified only for a well-defined fuel class; individual estimates can be off by large amounts.
- Training data (4.1, Table 1; 331 fuels, 247 aviation, 84 pure/near-pure/HTF; 7.2): aromatics 14.1 +/- 21.6 vol %, density 783 +/- 54 kg/m3 (49.1 +/- 12.4 API), volatility 178 +/- 53 C (352 +/- 96 F), H 14.1 +/- 1.3 wt %. Most accurate within 1 SD of the means, usable to 2 SD. All our fuels (API 41-56, A 0-18, V 365-432 F) lie inside 1 SD.
- Precision (7.1, 95 %): repeatability 0.03 wt % H, reproducibility 0.10 wt % H (of the calculation from measured inputs). Standard error of estimate (7.2): 0.20 wt % all fuels, **0.16 wt % aviation fuels**. Note 3: individual estimates may err beyond this.

### What was wrong in T151
Two errors, now fixed in the script: (1) the web-search text had the 0.000056849 term as V alone; the standard has **G V** (0.00005684 G V). (2) C0 was set to 11.56 from memory to compensate; the standard's constant is **10.56** (the web form was right). With the missing G, 10.56 gave H about 1.2 wt % low; adding 1 wt % of fudge hid it. Fig. 1 on p. 3 prints F1 with 0.041039 A, a typo vs 0.041089 in Eq. 1 (the example (3) fits 0.041089); Fig. 2 prints "GA" in F2 where Eq. 1 has GV (OCR/typo, the example fits GV). Eq. 1 coefficients used. The standard's own example (3) prints 13.9311 while evaluation gives 13.9312 (rounding); fine.

## 2. Results (Eq. 1 as printed, C0 = 10.56; H/C = (H/1.008)/(C/12.011), C = 100 - H - S)

| Fuel / lot | G | A | V [F] | H [wt %] | C [wt %] | H/C | range for +/-0.16 wt % H (SE aviation) | Confidence of inputs |
|---|---|---|---|---|---|---|---|---|
| Jet A 2023-05 (AmSpec) | 41.4 | 17.2 | 425.1 | 13.643 | 86.33 | 1.883 | 1.855-1.911 | Medium (scan) |
| Jet A 2024-03 (COA A) | 42.4 (from 813.0 kg/m3) | 16.5 | 421.9 | 13.731 | 86.26 | 1.897 | 1.869-1.925 | Medium |
| Jet A 2025-10 (COA B) | 42.2 | 16.7 | 430.6 | 13.742 | 86.26 | 1.898 | 1.870-1.926 | Medium |
| Jet A 2026-06 (Intertek) | 41.8 | 17.8 | 432.3 | 13.682 | 86.32 | 1.889 | 1.861-1.917 | Low (T90 digit illegible) |
| HEFA (A = 0.1, area %) | 56.4 | 0.1 | 394.3 | 15.383 | 84.62 | 2.166 | 2.138-2.194 | Verified inputs |
| GS190 (V bracket 365-385 F) | 56.1 | 0 | 365-385 | 15.27-15.33 | 84.67-84.73 | 2.147-2.158 | - | no T10/T50/T90 on sheet |

- Ranges from the script use +/-0.2 wt % (SE all fuels): Jet A 2023 1.851-1.915. 1 wt % H is about 0.175 in H/C here, so +/-0.16 wt % is +/-0.028 and +/-0.20 is +/-0.035 in H/C.
- Validation against certified H: HEFA 15.383 vs 15.36 (D7171) = +0.02; GS190 15.27-15.33 vs 15.3 = within +/-0.03. Both inside the SE of 0.16. The T151 conclusion that "D3343 under-predicts paraffinic fuels by 0.2 wt %" was an artefact of the wrong G term and is withdrawn; HEFA 2.166 vs measured 2.162, GS190 2.147-2.158 vs 2.153.
- The user's own 2023 value H 13.64 is reproduced (13.643).
- Sulfur subtraction as before (2023 0.0252 wt %, 2024 0.0112, others 0), effect on H/C below 0.001.

## 3. Comparison with the paper's current values

| Fuel | Paper | D3343 (Eq. 1, 10.56) | diff |
|---|---|---|---|
| Jet A (legacy NJFCP A2, H = 13.75-13.77 wt %) | 1.900 | 1.883 (2023), 1.897 (2024), 1.898 (2025), 1.889 (2026) | -0.017 to -0.002 |
| Jet A, table value 1.89 +/- 0.04 | 1.89 | lot mean 1.892 | +0.002 |
| HEFA | 2.162 (D7171) | 2.166 | +0.004 |
| GS190 | 2.153 (Shell) | 2.147-2.158 | within 0.006 |

**The paper's Jet A 1.89 +/- 0.04 stands**: the four lots span 1.883-1.898 (mean 1.892), and the standard's own SE of 0.16 wt % (aviation) to 0.20 wt % (all) is +/-0.028 to +/-0.035 in H/C, so +/-0.04 is a slightly conservative rounding of it. The lots are not distinguishable (spread 0.015). Legacy 1.900 is also inside the band.

## 4. Consequence (script, exact derivation of docs/paper_draft/addition/fuel_table.md section 6)

phi ~ 1/FAR_st, FAR_st ~ (M_C + y M_H)/(1 + y/4); carbon-balance EI_f ~ 1/(M_C + y M_H).

| Change in H/C | d phi | d EI (carbon balance) |
|---|---|---|
| 1.900 to 1.880 (user value) | -0.20 % | **+0.15 %** (higher H/C lowers EI; sign opposite to the guess in the brief) |
| 1.900 to 1.887 (script, 2023) | -0.13 % | +0.10 % |
| +/-0.03 (stated uncertainty) | +/-0.29 % | -/+0.22 % |

All well below replicate scatter; the choice does not change any conclusion.

## 5. Recommendation

1. Jet A: use D3343 (Eq. 1, ASTM D3343-95(2000)) with the lot mean 1.89 +/- 0.04 (or per-lot values 1.883-1.898). Constant 10.56 and GV term confirmed [Verified].
2. HEFA and GS190: the estimate now agrees with the measured values (2.166 vs 2.162; 2.15 vs 2.153), so measured values can stay and D3343 serves as a consistency check (supersedes the T151 advice, which rested on the wrong constant).
3. Footnote: "Estimated by ASTM D3343 (Eq. 1) from the certificate's API gravity, aromatics and D86 T10/T50/T90; standard error of estimate 0.16 wt % H (aviation fuels), i.e. +/-0.03 in H/C; paper rounds to +/-0.04. HEFA and GS190 use the measured hydrogen content, D3343 agrees within 0.01."
4. Edition caveat: the file is the 1995 (R2000) edition; if the paper cites a later edition, confirm Eq. 1 is unchanged.
