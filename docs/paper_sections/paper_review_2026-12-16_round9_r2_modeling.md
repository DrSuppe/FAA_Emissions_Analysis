# GT2027-203162, round 9: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1179 lines, all, source comments included) and main.pdf (built 20:55, one minute after the tex), against my round-8 report. [Medium] marks my own arithmetic on the paper's numbers. [unverified] marks what I recall and did not re-check.

**Bottom line.** All round-8 conference items are fixed. The attribution now closes exactly, the budget table agrees with the text, and the knee is no longer sold as a threshold. What is left is a set of small inconsistencies. Most of them sit where the old knee language survives in the model section ("saturates", "75 % by 478 K"). One new number, 75 % of the rise by 478 K, contradicts the new 0.53 by 450 K.

## 1. Conference verdict: accept
Nothing blocks. Fix items 4a and 4b below before camera-ready. The rest is polish. The abstract is 180 words, so there is room for one clause.

## 2. Journal verdict (JEGTP): minor-to-major revision. Combustion and Flame: still not yet
- **Writing:** items 3 and 4. Cite c_p,l and the super-equilibrium-O claim, or label them as assumptions (carried over from round 8). Say what carries the model's CO fall, the S narrowing or the film.
- **Data in hand:** the bin's own share of the 1.71 g/kg main-only rise (one number from the existing run). The κ_d far points. Day-clustered covariance for the r_m-held fit. Why the baseline film zone carries +0.68 g/kg of the rise (4c).
- **New compute (unchanged, none done):** a decoupled pilot/main S refit with a concave f(T) that depends on φ_main, on the corrected wall area (q = 1, 4), reporting L_e and CO. Leave-one-day-out. NNH chemistry on the budget cases.
- **New experiment:** the 2×2 circuit factorial, the exponent at 366 K, fuel PLIF, a span check of NO and CO through the line, and high-rate pressure on one sweep day.

## 3. Is the flattening rewrite right? Yes in Sec. 5.1. The model section still leans on a located bend
The results text is now honest. It is concave and steep at first, with the initial slope and the fraction done by 450 K quoted. The break moves with the day and the range, the logged covariates do not explain 400 vs 443 K, and a quadratic beats both the hinge and the exponential. That is the right reading, and it answers my round-8 path (regress the break on the day's φ, T3 and circuit ΔT). Four residues remain:
- **"Place the transition between about 400 and 450 K"** (Sec. 5.1, Abstract "flattens above 400-450 K", Conclusion "steep below about 400 K"). If a quadratic wins, the slope falls continuously and there is no transition to place. Write "the slope falls continuously; fitted breaks land at 400 to 450 K depending on day and range". Also give the linear reference for the 0.53: a straight line would have 84/223 = 0.38 done by 450 K [Medium]. That number is what makes the concavity a result.
- **"Saturates" in the model section** (478 K bullet, twice; "a saturating share is the natural refinement"; Table alternatives row 1 and the dynamics row). The new analysis says saturation is not identified (asymptote 20-28 g/kg, an extrapolation). Write "concave" or "flattening", and "a concave share" as the refinement.
- **The 71 % main-only argument uses 450 K as a located edge** ("closest to the data in the flatter part above about 450 K", "does not confirm the element's size below 450 K"). That is acceptable as "above about 430-450 K", because the series starts at 427 K anyway. Tie it to the data range, not to a knee.
- **The element is inactive where the data are steepest.** f = 0 below 366 K, and the quoted initial slope (0.072) is at 300-350 K. The 92-case slope set reaches down to about 300 K. Say that the network's 57 % includes a range where the element cannot act, or quote the model slope over 366-589 K as well.

## 4. New problems
a. **75 % by 478 K vs 0.53 by 450 K** (478 K bullet vs Sec. 5.1). Together these imply 22 % of the rise in 450-478 K (0.8 %/K), faster than the 0.63 %/K average over 366-450 K. That is convex, not concave [Medium]. The 75 % is probably from level means on other days (no source comment). Recompute it on the same fit as the 0.53, or drop it and use the 0.53 against the linear 0.38.
b. **The film zone in the baseline budget.** The source comment gives the baseline rise as pilot +1.67, film +0.68, other -0.10. So the film carries 30 % of the baseline's rise. Sec. 5.5 says the lean main stream and the duct "contribute almost nothing". Either the film's share-weighted term is a bookkeeping artefact (NO formed upstream and credited where it is mixed), or the film forms NO. Say which. In the gain split the film loses 0.24, so it matters there too.
c. **Gain sentence wording.** It is now exact (2.01 + 0.92 - 0.24 - 0.11 = 2.58) [Medium, from the source CSV numbers]. But: (i) "film and lean main zones" omits recirculation, which the source includes in the -0.11. (ii) A reader takes 4.8 - 2.3 = 2.5, not 2.6; write 4.83 and 2.25 once, or say "2.6 (unrounded 2.58)". (iii) 2.6 is used both for the two-mode pilot rise and for the gain in adjacent clauses. Rename one ("the gain of 2.6 g/kg").
d. **Sensible-heat range.** The paper's own c_p,l = 3.0 case gives 23 % against the smallest measured 48 %, a ratio of 0.48 [Medium]. "A fifth to two fifths" therefore understates the upper end. Write "a fifth to about half", or cite a c_p,l(T) source that excludes 3.0. Carried from round 8, still open, and it is in the Abstract.
e. Minor: the GS190 main-only "both-circuits slope 0.0139" rests on two cases on two days and has no interval, yet the conclusion "indistinguishable" depends on it. Add "(no interval)".

## 5. Status of my round-8 items
| Item | Status |
|---|---|
| Attribution arithmetic (bin 2.0, pilot 0.9, rest -0.3) | **Done**, exact; wording residue 4c |
| "Element alone" wording | Done ("pilots unheated"); bin's own share of 1.71 not given |
| 0.9 rests on unidentified S_589, stated in place | Done |
| Knee in budget | Done ("flattening resolved, location not"); residue Sec. 3 |
| Gain cancels in relative slopes only | Done |
| GS190 NOx 0.8 % exception | Done |
| ±0.007 everywhere; H/C ±0.04; 4.9 vs 3.8 | Done |
| CO-slope "not independent" clause | Done; what carries the CO fall: open |
| Lean-CO cost row in Table limits | Done |
| c_p,l uncited; super-equilibrium O uncited | Open (4d) |
| Sensible heat as local sensitivity | Done |
| Closure date 2025-09-30; q×A CO wording; paraffinic slopes include pilot | Done |
| Calibration-dependence paragraph | Done, good |
| Journal compute (decoupled S, f(T, φ_main), wall area, LODO) | Open, disclosed |

## 6. What it makes me think of (paths opened)
- **A concave, day-dependent response with no covariate explanation** points to a hidden state of the rig, not of the fuel. A fuel property would put the bend at a fixed T_fuel. Candidates: injector wall or fuel-line wetted-surface temperature (thermal soak history within the day), coking or deposit state, or the instability amplitude. The run order within each sweep day (up or down in temperature, time since light-off) is in the logs and costs nothing to check [unverified that it differs between the days].
- **A quadratic winning suggests a two-process sum.** One process is linear (sensible heat, about a fifth) and one decays (spray or dynamics). Fit "linear thermal bound + exponential" with the thermal slope fixed from App. E. If that fits as well as the quadratic, the paper gets a decomposition with one fewer free parameter.
- **Lean-end CO as a discriminator.** The two-mode network raises lean CO by 59 % where the measurement falls by 42 %. Any f(T, φ_main) refit should be scored first on that number, because it is the cleanest out-of-sample failure of the element.

## 7. Three most valuable remaining improvements
1. **Purge the located-knee residue** (an hour). Fix the 75 %/0.53 conflict, replace "saturates" with "concave", give the linear 0.38 reference, and state that f = 0 below 366 K, where the data are steepest.
2. **Explain the film's +0.68 g/kg in the baseline budget** and name recirculation in the gain sentence (an hour, from existing CSVs). The per-zone budget is the paper's stated value of the network, so its bookkeeping has to hold up.
3. **Journal: one refit, a decoupled pilot S plus a concave f(T, φ_main) on the corrected wall area**, scored on the main-only series, the 478 K set and the lean-end CO response. This is still the single computation that would turn "consistent with" into a mechanism argument.
