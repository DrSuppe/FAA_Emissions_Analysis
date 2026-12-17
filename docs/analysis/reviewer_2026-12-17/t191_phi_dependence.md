# T191: does the ln EI_NOx fuel-temperature slope depend on phi? (t183 item 2 vs quorumA band slopes)

Script `t191_phi_dependence.py` (stored data, seed 0, 2000 day bootstraps, day-offset dummies, pilot_and_main 0.5-1.5 MPa). CSVs: `t191_band_slopes.csv`, `t191_interaction.csv`, `t191_interaction_variants.csv`, `t191_drop_one_day.csv`, `t191_day_structure.csv`, `t191_lean_inventory.csv`. All numbers [Verified: computed].
Units: slopes per 100 K; d per 0.1 phi per 100 K.

## 1. Both reproduced
- t183: all 77 sweep-group cases, 9 days: d = -0.089, day-bootstrap [-0.130, -0.035] (t183: [-0.127, -0.033]). T slope 0.147 (phi 0.38) to 0.039 (phi 0.50); Jet A only (42, 6 days): d = -0.070 [-0.121, -0.018], slope 0.279 to 0.195.
- Chemist cut (not saved as a script; redone, Jet A, days with >=2 cases in the band, within-day pooled ln EI_NOx on T): <0.40: 0.206 (4 days); 0.40-0.44: 0.245 (4); 0.47-0.51: 0.289 [0.213, 0.356] (9); 0.51-0.60: 0.409 (2). The note's 0.21 / 0.26 / 0.30 / 0.44 are reproduced to 0.01-0.03; the small gap is probably ln NOx in ppm versus ln EI. The 4-day lean intervals are erratic (upper ends 0.39 and 1.94, one day carries 54-74 % of the T variance), so only their lower ends (0.18) mean anything.

## 2. Why they disagree
Not a sign error in either; the two measure different things.

1. **What identifies the slope.** The t183 sweep groups are, by construction, fixed-T levels (within-group T range < 30 K). A T slope exists there only across levels on the same day, and d comes from the fall of the *phi* slope with T level (Jet A: 0.49-0.62 per 0.1 phi at 290-480 K, 0.36 and 0.40 at 568 and 585 K, `t183_2_phi_slopes_by_level.csv`), largely a between-day comparison, hence era and rig confounded. The chemist's bands use within-day T variation directly (mean within-day T range 78-131 K per band).
2. **The rich end.** The sweep set has almost no T information near phi 0.50: the 0.47-0.51 band restricted to it is 4 cases on 2 days (slope 2.9, within-day T range 2.6 K, meaningless). So the interaction model's 0.039 (all) or 0.195 (Jet A) at phi 0.50 is extrapolated from the fit, while the matched band measures 0.289 [0.213, 0.356] on 89 cases. The 2026 sweep days carry 54 % of the T variance of the full Jet A set (10-22: 35 %, 10-15: 19 %), all at phi 0.50-0.51.
3. **The lean end agrees.** Jet A-only model at 0.38: 0.279; direct lean bands 0.21-0.25. The mismatch is entirely at phi 0.50 (0.195 vs 0.289).
4. **Same data, different d.** Adding the cases t183 leaves out (all 12 Jet A days, 138 cases, phi 0.36-0.60): d = 0.003 [-0.058, 0.072]; with a T^2 term (concavity, q = -0.11) d = -0.047 [-0.083, +0.014]. Restricted to phi < 0.47 (36 cases, 6 days = the t183 days) d = -0.100 [-0.194, -0.030]: the negative d lives in the lean sweep days. Days with a T range >= 100 K only (116 cases, 8 days): d = +0.025 [-0.072, +0.114]. The chemist set minus the sweep cases: d = -0.09 with interval [-1.1, +1.6] (undetermined).
5. **Leverage.** Dropping any one day changes d from -0.054 to -0.085 in the t183 Jet A set and -0.020 to +0.021 in the full set, so no single day drives either. The hot lean level in this cut is 8 cases on 2 days (2021-05-12: 4 cases at 565-569 K; 2022-07-01: 4 at 582-588 K), not the 6 cases / 3 days I was told (F47); I did not find that cut. Those two days carry the hot phi-slope drop that gives d, and they are the only hot-lean information. The phi-slope fall can also be saturation (T curve concave, q < 0) rather than a phi dependence of the T slope; the T^2 term shrinks d by about half.
6. Minor: t183 text says "0.036 per 0.1 phi" for the change of the T slope, but its own numbers (0.147 to 0.039 over 0.12 phi) give 0.09 per 0.1 phi, which is d. The "0.04 per 100 K for each 0.1 decrease" sentence in t183 section 2 is therefore wrong by a factor 2.5.

## 3. What is robust

| estimate | set | value per 0.1 phi per 100 K | interval |
|---|---|---|---|
| d, interaction | 77 sweep cases, 9 days | -0.089 | [-0.130, -0.035] |
| d | Jet A sweep, 42, 6 days | -0.070 | [-0.121, -0.018] |
| d | all 12 Jet A days, 138 | +0.003 | [-0.058, +0.072] |
| d, + T^2 | all 12 Jet A days | -0.047 | [-0.083, +0.014] |
| d | phi < 0.47 only (36) | -0.100 | [-0.194, -0.030] |
| d | days with T range >= 100 K | +0.025 | [-0.072, +0.114] |
| band T slope, lean 0.37-0.44 | 8 days | 0.21-0.25 | lower ends 0.18 |
| band T slope, 0.47-0.51 | 9 days | 0.289 | [0.213, 0.356] |

Reading: the ln NOx slope does not clearly grow toward lean. Direct band slopes are flat to slightly smaller at lean (0.21-0.25 vs 0.29); the interaction term is negative only on the 6-9 sweep days and consistent with zero on the full Jet A set. Defensible interval for the change of the T slope per 0.1 phi decrease: about -0.07 to +0.13 (union of the full-set and quadratic intervals, i.e. d in [-0.13, +0.07]). Verdict: **undetermined, with a possible modest growth toward lean; "about 0.09" is the upper end, not the estimate.** [Medium]. This also means the quorumA note's "NOx response persists at +0.21-0.26 at lean" and F59's "growth toward lean" are compatible: both sit inside the same wide interval.

## 4. Sec. 5.3 sentence
Replace "the slope grows toward lean by about 0.09 per 0.1 phi per 100 K" with:

"Whether the fuel-temperature slope of ln EI_NOx depends on equivalence ratio is not resolved: within days it is 0.21-0.25 per 100 K at phi 0.37-0.44 and 0.29 at phi 0.47-0.51, and an interaction term fitted on all twelve Jet A days is 0.00 per 0.1 phi per 100 K with a 95 % interval of -0.06 to +0.07 (-0.08 to +0.01 with a curvature term). The six phi-sweep days alone suggest a steeper slope at lean (-0.09 [-0.13, -0.04]), but their fuel-temperature information comes mainly from comparing levels on different days."
