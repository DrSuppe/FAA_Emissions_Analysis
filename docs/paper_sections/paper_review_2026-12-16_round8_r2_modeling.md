# GT2027-203162, round 8: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1176 lines, all, source comments included) and main.pdf (24 pp., built 2026-12-15 20:39, one minute after the tex), against my round-7 report. [Medium] marks my own arithmetic on the paper's rounded numbers. [unverified] marks what I recall and did not re-check.

**Bottom line.** Round 7's main gap is closed. The paper now says the pilot channel is shared and too strong, that the 31 % base is uncertain, that the increment is mostly the bin, and that the 71 % is a plateau match with a κ_d range of 35-85 %. The uncertainty budget is the most useful addition of this round. But the new attribution sentence has an arithmetic error, and the budget has three internal inconsistencies. All are text fixes.

## 1. Conference verdict: accept (minor revision)
Nothing blocks. Before camera-ready, fix the 2.6 / 2.0 / 0.9 sentence (Sec. 3) and the knee entry in the budget table (Sec. 4). The rest is polish.

## 2. Journal verdict (JEGTP): major revision, closer to minor on writing. Combustion and Flame: not yet
- **Writing:** the items in Secs. 3-5. State that the CO-slope match is partly built into the calibration (Sec. 5.1). Name the lean-end CO rise of the two-mode network (+59 % against -42 % measured) as evidence against a φ-independent f.
- **Data in hand:** the zone split of the *difference* between the networks, including recirculation and the lean main bank. Within-day break intervals from a day-block or residual bootstrap. The κ_d far points, to replace the interim band. Day-clustered covariance for the r_m-held fit. Whether the GS190 NOx cross-era ratio supports the metering step (Sec. 4).
- **New compute (unchanged, none done):** a decoupled pilot/main S refit with saturating forms. The wall-area refit with q = 1, 4, reporting L_e and CO. S_589 held with r_m held. Leave-one-day-out. Budget cases with NNH chemistry. New: f(T, φ_main), i.e. a share that depends on equivalence ratio as well as fuel temperature (Sec. 6).
- **New experiment:** the 2×2 circuit factorial (each circuit hot or cold), the exponent at 366 K, fuel PLIF, a span check of NO and CO through the sampling line, and high-rate pressure on one sweep day.

## 3. Is the attribution now right? Nearly, but the gain does not add up
The direction is now right, the base is stated as uncertain, and the Conclusion carries it. The numbers in the new sentence (Intro and Sec. 5.5) do not close:
- The networks' rises on the budget cases are 2.3 (baseline) and 4.8 (two-mode), so the gain is **2.5 g/kg, not 2.6**. The 2.6 is the two-mode *pilot* rise. Reusing it is probably where the slip came from [Medium].
- The components 2.0 (bin) + 0.9 (stronger pilot, 2.6 - 1.7) = 2.9 exceed the gain. So the non-pilot, non-bin zones *fall* by about 0.4: the baseline's 0.6 of recirculation and main shrinks to about 0.2 [Medium]. That is physical: fuel moved into the bin leaves the lean bank leaner. But "of the 2.6 gained, 2.0 is the bin and 0.9 a stronger pilot" is arithmetically false, and the Intro's "+2.0 of 2.6, the rest a stronger pilot rise" repeats it.
- **Suggested wording:** "Of the 2.5 g/kg gained, the bin adds 2.0 and the pilot 0.9, while the recirculation and lean main zones lose about 0.4." Read the exact numbers from Fig. zone_no before printing them.
- The 0.9 of pilot gain rests on S_589 = 0.036, which is not identified. The Conclusion says this, but Sec. 5.5 should say it at the same place as the 0.9.
- **"The element alone reproduces 71 %"** is really the two-mode network with the pilots cold. That run still includes main-bank S narrowing to the unidentified S_589 (the baseline gets 0.20 g/kg from that channel alone). Write "the two-mode network with the pilots unheated". Alternatively, give the bin's own share of the 1.71 g/kg, which is one number from the run.

## 4. Is the budget now right? Mostly. Four fixes
1. **The knee is not "resolved, ±5 K".** The ±5 K is the spread of break locations over data subsets. The day bootstrap gives 409-458 K (68 %), and the two sweep days break at 400 and 444 K. The text rightly calls it a flattening and not a threshold, and the table contradicts that. Write "flattening resolved; break location 400-458 K". The within-day 68 % intervals (397-403, 438-446 K) are case resamples on one day each. With a smooth saturation fitting about as well, they are too narrow to read as a location uncertainty [Medium].
2. **"A gain error cancels in slopes"** is true for relative slopes only. In g/kg/K it scales them by 5 %, and the table correctly carries gain* 0.002 in the Jet A slope. Write "cancels in ratios and logarithmic slopes".
3. **The cross-era check is only partly consistent with the step.** In φ-equivalents I get HEFA NOx 3.1 %, HEFA CO 3.2 % and GS190 CO 3.8 %, but GS190 NOx only about 0.8 % (ln(1.02/1.00)/4.9/0.49) [Medium]. "3 to 3.6 %" leaves out the one ratio that does not fit. Say so: the GS190 NOx contradicts the step, or another configuration change offsets it.
4. **Quoted intervals vs the budget.** The Abstract and Sec. 5.1 give the Jet A slope as ±0.005, the budget combines it to ±0.007. Quote ±0.007, or write "±0.005 (day bootstrap)" in both places. The fuel-table caption uses H/C ±0.03 (φ 0.3 %), the table ±0.04 (φ about 0.4 %). Pick one. Sec. 3.1 uses dlnEI/dφ = 4.9 and App. D uses 3.8 (within-day). Say which applies where.
Otherwise the budget is sound. The analyzer-gain bounds are labelled as bounds, the one-sided metering term dominates any cross-era level as it should, and the conclusion that the fuel differences are not resolved is the correct and honest reading. The Jet A slope at ±0.007 against 0.041 survives easily.

## 5. New problems
1. **The CO-slope match (-0.0021 vs -0.0021 ± 0.0004) is partly built in.** L_e and S_366/S_589 are fitted to the CO levels at 366 and 589 K. So the slope between those levels is as implicit as the NOx slope, which the paper already says for NOx ("not fitted directly, but not independent"). Add the same clause. Also say what carries the model's CO fall: the S narrowing, or the film? The real out-of-sample CO tests are the lean end and the 478 K level. Both networks fail the lean end.
2. **Lean-end CO is a cost of the element, not just a miss.** The baseline gives -1 %, the two-mode +59 %, the measurement -42 %. Making f independent of φ_main moves lean-bank fuel into the bin, so the leaner bank makes more CO. That is direct evidence that the element's form is wrong at the lean end. It belongs in Table limits as a structural item, next to "lean CO median 1.03 to 1.27".
3. **Sensible-heat appendix: checks out.** I reproduced 0.45-0.58 MJ/kg, 28-37 kJ/kg of mixture, the -2/T term and the 15-19 % to within rounding [Medium]. Two remarks. First, c_p,l = 2.0-2.6 is uncited, and the paper's own 3.0 case gives 23 %, which moves "two fifths" toward one half. Quote the upper end as "up to about half" or cite a c_p,l(T) source. Second, "super-equilibrium O is less temperature-sensitive" is uncited reasoning. Cite it [the Miller-Bowman / Correa line of argument, unverified] or call it an assumption.
4. **Residue from round 7.** Sec. 3.1 still says "0.973 from October 2025 on", while App. B dates the dry step to 2025-09-30. l. 463 still says q × A moves "the emission indices hardly at all", but in this network CO is set by the film warm-up, so write "NOx hardly; CO through L_e, to be checked in the refit". The paraffinic 106 / 101 % bullet still does not say these include the shared pilot channel. The H/C source note still says the D3343 constant is "under confirmation (T159)". The source notes at l. 318 and l. 364 are stale (not printed).
5. The Abstract is 198 words, so any addition needs a matching cut.

## 6. Status of my round-7 items
| Item | Status |
|---|---|
| Headline consequence (31 % base uncertain, increment mostly bin) | **Done in substance**, arithmetic wrong (Sec. 3) |
| Main-only result in the Abstract | Done |
| 1.9× sentence | Done (0.0265 vs 0.0139) |
| "No pilot contribution resolved above about 430 K" | Done |
| 71 % as a plateau match, element 0.0097 vs 0.0136 | Done; "element alone" wording (Sec. 3) |
| κ_d range on the 71 % | Done (35-85 %) |
| "Same parameter count" not strict | Done |
| Fuel slopes include the pilot channel | Open |
| Why the regression wins on the lean branch | Partly ("a source that does not need a near-stoichiometric pilot") |
| ±5 % metering in the model comparisons | Done (0.10-0.12 in ln NOx) |
| Closure dates consistent | Partly (Sec. 5 item 4) |
| H/C D3343 confirmation | Open (source note); ±0.03/±0.04 mismatch is new |
| Wall area / q = 1, 4 / CO wording | Open, disclosed |
| Table pilot row r ≥ 0.91 | Done |
| κ_d band interim; day-clustered covariance; journal compute | Open, honestly labelled |

## 7. What it makes me think of (paths opened)
- **The knee moves 45 K between days.** A threshold in a fuel property (viscosity, a fraction near its boiling point, flash) would sit at a fixed T_fuel. A break that moves with the day points to a coupling with the operating point. Candidates: the 825 Hz instability, whose suppression depends on φ and T3; the pilot-to-main temperature difference on that day; or a φ difference between the days. Regress the break location on the day's φ, T3 and circuit ΔT. With two days this is suggestive only, but it is the cheapest discriminator in hand between Table alternatives 1 and 3.
- **f(T, φ_main).** The lean-end CO rise and the lean NOx deficit both say a share that ignores φ is wrong there. A share that grows with main-bank φ (pockets need local fuel), or a bin at φ < 1, could fix lean CO and the knee together. One extra parameter, testable against the lean branch that is already a hold-out.
- **CO as a second interventional observable.** The main-only series also has CO. If the CO fall comes with main heating alone, the film-freeze picture says the main bank sets the CO source. That would be a second, independent circuit attribution at no cost [unverified whether that CO was reduced].

## 8. Three most valuable remaining improvements
1. **Fix the attribution arithmetic** (an hour). Read the zone-by-zone difference between the networks from Fig. zone_no: bin +2.0, pilot +0.9, recirculation and main about -0.4, total +2.5. Correct the Intro, Sec. 5.5 and Conclusion. Replace "element alone" with the bin's own share of the 1.71 g/kg main-only rise.
2. **Make the budget consistent with the text** (an hour). Knee: "flattening resolved, break 400-458 K". Gain cancels in relative slopes only. Report the GS190 NOx exception to the step check. Quote ±0.007 for the slope. Settle H/C at ±0.04. Add the "CO slope partly built in" clause and the lean-CO cost row.
3. **Journal compute: decoupled pilot S plus a saturating f that depends on φ_main**, on the corrected wall area, reporting L_e and CO. This one refit tests the pilot channel, the knee and the lean-end CO together. With it, the network would carry the mechanism argument rather than just be consistent with it.
