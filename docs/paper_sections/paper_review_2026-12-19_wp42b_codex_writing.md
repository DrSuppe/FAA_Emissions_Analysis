# Codex writing pass on the WP42b diff, 2026-12-19 (read-only, medium effort, diff plus main.tex as context)

## 1. Abstract

> At 589 K the Jet A NOₓ pressure exponent is 0.5 to 0.6.

**Fine.** The qualifier comes exactly where the reader needs it.

> In a reactor network, calibrated provisionally pending a wall-area correction, a temperature-dependent near-stoichiometric main-fuel share raises the reproduced Jet A slope from 31 to 57 % with a shared pilot unmixedness, about 40 % with a constant one, and reproduces 71 to 81 % of a main-only heating series.

**Rewrite.** The calibration aside interrupts an already demanding sentence, and “one” makes the reader look back.

> In a provisionally calibrated reactor network (wall-area correction pending), a temperature-dependent near-stoichiometric main-fuel share raises Jet A slope recovery from 31 to 57 % with shared pilot unmixedness or about 40 % with constant pilot unmixedness. The network reproduces 71 to 81 % of the main-only heating rise.

> The baseline network is no better than a two-variable regression for NOₓ, gives a pressure exponent of 0.29 and does not reproduce the lean CO fall.

**Rewrite.** A shorter final clause gives the two known misses more punch.

> For NOₓ the baseline network is no better than a two-variable regression. It gives a pressure exponent of 0.29 and misses the lean CO fall.

**Abstract as a whole.** It still tells one story. The measurements establish the effect, the network offers a possible explanation, and its misses justify the cautious ending. The new pressure qualification and explicit misses help that progression.

The source specifies a 200-word limit. The new material has little genuinely disposable content. “Calibrated provisionally pending” can be compressed, as can “does not reproduce,” but getting from about 211 to 200 words will probably require trimming elsewhere or using numerical range dashes consistently.

## 2. Probe representativeness

> Agreement in the mean composition does not by itself show that each species is uniform across the sampling plane.

**Fine.** It immediately qualifies the preceding inference, and “by itself” preserves the right degree of caution.

## 3. Fuel CO comparison

> Their slopes differ from Jet A by about one day-level standard deviation, the same-era NOₓ levels agree within 2 %, and the same-era CO ratios rest on three days each, the HEFA-SPK CO excess being about 1.5 standard errors and not statistically resolved.

**Rewrite.** The trailing “being” construction buries the statistical qualification under three preceding comparisons.

> Their slopes differ from Jet A by about one day-level standard deviation, and the same-era NOₓ levels agree within 2 %. The same-era CO ratios rest on three days each. The HEFA-SPK CO excess is about 1.5 standard errors and is not statistically resolved.

This also leads naturally into the existing sentence about the CO ordering.

## 4. Flagged cases removed

> With the flagged cases removed, 62 cases on eight days give 0.038 ± 0.008.

**Fine.** The preceding sentences establish the quantity and units, and the exclusion criterion comes first.

## 5. Table 4 caption

> Baseline network against measurement per set: bias = mean ln(EI_model/EI_meas), RMS = root-mean-square of the same, *n* = cases with NOₓ.

**Fine.** The definition fits the compact caption style, and the column makes clear that *n* is a count.

## 6. Mechanism test

> The baseline network, calibrated provisionally (Table 5), reproduces the levels but not the response to fuel heating.

**Fine.** The qualification is short enough here and precedes the numerical claims.

> For Jet A the network now gives 57 % (58 % on the 89 cases common to all fits, Supplement Table S5) of the measured slope (95 % interval 43–79 %).

**Rewrite.** The first parenthesis separates 57 % from what it measures and leaves the interval's attachment slightly ambiguous.

> For Jet A the network now gives 57 % of the measured slope (95 % interval 43–79 %) and 58 % on the 89 cases common to all fits (Supplement Table S5).

## 7. Conclusion

> No difference between the fuels, in fuel-temperature slope, NOₓ level or CO, is resolved within the uncertainty budget for this injector and these campaigns, while the Jet A slope, the flattening, the rise, the fall of CO and the Jet A pressure exponent of 0.5 to 0.6 exceed it.

**Rewrite.** The scope qualifier currently appears to modify the uncertainty budget, and “it” has a long way back to its antecedent.

> For this injector and these campaigns, no fuel difference in fuel-temperature slope, NOₓ level or CO is resolved within the uncertainty budget. The Jet A slope, the flattening, the rise, the fall of CO and the Jet A pressure exponent of 0.5 to 0.6 all exceed that budget.

## Rewrites I would actually make, ranked

1. **Abstract network sentence** — the biggest first-read obstacle.
2. **57 versus 58 %** — keeps each estimate beside its qualification.
3. **Fuel CO comparison** — gives the statistical caveat its own sentence.
4. **Conclusion** — makes the scope of the finding explicit.
5. **Abstract network misses** — saves a few words and sharpens the ending.

**Overall verdict:** The additions improve readability and scientific caution. The abstract remains coherent, and the main remaining issue is sentence load rather than terminology or tone.
Applied: all five ranked rewrites (abstract network sentence, 57 vs 58 %, fuel CO sentence split, conclusion scope sentence, abstract misses). Codex's '200-word limit' remark is not traced to a source in the repo; the abstract length is flagged to the user.
