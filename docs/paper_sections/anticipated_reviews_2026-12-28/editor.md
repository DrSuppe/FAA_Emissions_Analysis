# Anticipated editorial review: GT2027-203162

Role: associate editor / review-committee member, Combustion, Fuels and Emissions track.
Source read: `papers/2027_TurboExpo_Kayser_Emissions/main.tex` (545 lines, full). This is a simulated review written to anticipate reviewer reactions. It is not a real review.

## Summary

The paper reports FTIR exhaust emissions from Jet A, HEFA-SPK and GS190 in a piloted, partially premixed liquid swirl injector at about 1 MPa (262 cases, 21 test days). Heating the fuel from 366 to 589 K raises Jet A EI_NOx by 44 to 48 % at matched phi, roughly two to three times what the fuel's sensible heat explains, and lowers CO. A Cantera reactor network calibrated on Jet A is then used to test whether a near-stoichiometric share of main fuel that grows with fuel temperature explains the rest; it recovers 40 to 58 % of the slope. No fuel difference is resolved.

## Recommendation

**Major revision.** The data are valuable and carefully qualified, but the manuscript reads as an internal analysis log rather than a conference paper: the contribution is buried, Secs. 4 and 5.7 are not readable by a non-modeller, the network is self-described as provisional (including a wall-area unit error found after calibration), and the text has many grammar errors and internal number inconsistencies that a reviewer will see on the first read.

## Comments (ranked)

**1. The model rests on a disclosed post-calibration unit error and is called "provisional" throughout.**
Location: Sec. 4.3 (last lines), Table 5 "Wall areas" row, Sec. 5.7 first sentence, Conclusion para 2, abstract ("provisionally calibrated").
Concern: The configured wall areas are 2.54 times smaller than the geometric ones ("a unit slip found after calibration"), the geometric-area refit's "multistart check is incomplete", and two of four random starts of the two-mode fit reached "a decidedly worse local minimum". A reviewer will ask why a conference paper presents a model its authors call unfinished. The conclusion also contradicts Table 5: Table 5 says the geometric refit moves kappa_d by only 4 %, while the conclusion says the 31 % result "is heavily depended on the wall area correction".
Severity: must fix.
Action: Recalibrate on the geometric areas and finish the multistart before submission, then drop "provisional". If that is impossible, report the corrected-area numbers as primary. Resolve the conclusion/Table 5 contradiction either way.

**2. Contribution and novelty statement are weak and buried.**
Location: Introduction, end of para 1 ("We are not aware of any comparison...") and para 5.
Concern: The novelty claim is one negative sentence in the SAF paragraph. The three questions in para 5 are good but are not stated as contributions. The fuel comparison, which is in the title, ends in a null result. A reviewer will not see quickly what is new compared with the programme's own 2022 report and 2023 presentation, which already proposed the mechanism and reported the main-flame dominance.
Severity: must fix.
Action: End the introduction with 3 to 4 numbered contributions, each tied to one result. For example: (i) a day-adjusted Jet A NOx response with its shape and uncertainty; (ii) the sensible-heat bound; (iii) a reactor-network test of the near-stoichiometric hypothesis with a held-out main-only series; (iv) a bound on fuel differences. Say explicitly what this paper adds beyond refs. ascent67annual2022 and ascent67presentation2023. Consider a title that matches the actual weight (the Jet A fuel-temperature effect and its mechanism test), since fuel type is a null.

**3. Secs. 4 and 5.7 are not readable for a non-modeller.**
Location: Sec. 4 (all), Sec. 5.7, Tables 5 and 6.
Concern: The reader meets the baseline, two-mode, r_m-free, separate-pilot, shared-law, frozen, paired-gain and 10/20-cell variants with little orientation. Sentences such as "The share's contribution holds in both fits, whereas the pilot's contribution does not" (abstract), "so the refit keeps between 27--39 % of that network's gain", and "The 71 % of the rise matches well to about 70 % of the slope above 427 K, leaving 0.7 g/kg, and does not determine the element size below 427 K" need the reader to track several runs at once. Table 6 has 11 rows of mixed metrics and Table 5 reads like a response-to-reviewers log. A combustion experimentalist will skip the section and lose the main finding.
Severity: must fix.
Action: Open Sec. 5.7 with a 3-sentence plain-language statement of the test and its outcome. Limit the paper to two named networks (baseline, two-mode) and move the separate-pilot and r_m-free variants to one robustness paragraph. Cut Table 6 to the 4 to 5 rows that carry the conclusion. Fold Table 5 into a short "Limitations" paragraph. Add a parity plot of model against measurement (`Figures/model_meas.pdf` exists but is not used).

**4. Writing quality: grammar errors and garbled sentences reach the reviewer.**
Location: throughout. Examples quoted from the source:
- Sec. 5.1: "CThe day-adjusted 95 % confidence interval"
- Sec. 4.2: "is the softplus funtion"; "Several $\varepsilon$ above 366 K, the share therefore approaches"
- Sec. 3.1: "The O2 senors are notably less accurate"
- Sec. 5.7: "The share grows marginaly but the slope recovery falls detectably(Table"; "or other specially resolved fuel methods" (spatially); "The levels and CO are therefore not reported from the two-mode network but only from the reported from the baseline network"; "so the shared pilot channel seem to be too strong"; "That implies that, the two fits bracket"
- Conclusion: "This result is heavily depended on the wall area correction"; "The baseline does not manage to reproduce and of the rise"; "fuel heating composes part of the main fuel burn near stoichiometric"; "HEFA-SPK and GS190 both ran congruent with Jet A"; "The negligible construction part below 366 K ... is unexplained"
- Sec. 5.2: "With the Zeldovich rate ... and equilibrium oxygen atoms almost double the activation temperature, with a range of thermal-NO rate increases by 0.012 - 0.013 per kelvin at 2400 - 2500 K" (not a sentence)
- Sec. 4.3: "These values represent a flame zone where 40 % of the window volume is split. ... The sectioning ... is shown by $r_p = b = 0.5$." (meaning unclear)
- Sec. 2.4 diagnostics: "about $\approx$10 m"; Sec. 5.3: "both-circuits slope Sec.~5.7" (missing parentheses); Sec. 4: "It addresses which part of the combustor governs the measured NOx on the one hand."
- Mixed spelling: "Jet-A"/"Jet A", "programme"/"program", "vapour", "atomisation" next to "modeled", "vaporization".
Severity: must fix.
Action: Full copy-edit by a co-author who did not draft the text, in one English variety (ASME uses American).

**5. Internal number inconsistencies.**
Location: Sec. 2.2 versus Table 1; Sec. 5.1; Table 2 versus Sec. 5.1; Sec. 5.2.
Concern: (a) Net heating values are 43.18 / 44.064 / 44.00 MJ/kg in the text but 43.243 / 44.108 / 44.00 in Table 1, and H/C 1.900 in the text against 1.89 in the table. The reader cannot tell which values are used. (b) Sec. 5.1 says the 589 K level mean comes from "four cases", but Table 2 lists 25 Jet A P+M cases at 589 K. The band restriction that explains this is not stated where the number appears. (c) Sec. 5.2 gives three different sensible-heat shares (30 to 40 %, "about a quarter" in the network, "half to two thirds" lean) and the abstract quotes only one. (d) The slope appears as 0.041 (pooled), 0.038 (mixed model and flags removed) and 0.044 (straight line with day offsets), and the 44 % day-to-day ratio uses 0.038 while the headline uses 0.041.
Severity: must fix.
Action: Reconcile the property values and state which go into the reduction. Give the in-band case count next to every level mean. Give one headline slope and one sensible-heat share, and put the alternatives in a single robustness sentence.

**6. Abstract claims versus body.**
Location: Abstract.
Concern: The abstract is a list of 17 numbers without a motivating sentence or a takeaway. "A stoichiometric thermal-NO estimate attributes between 30 - 40 %" mixes "between" with a dash. "Day-to-day standard deviation of 0.017" has no unit. "It returns a pressure exponent of 0.29" does not say this is the network, not the data. "The share's contribution holds in both fits, whereas the pilot's contribution does not" is uninterpretable without Sec. 5.7. The "lean end ... exceeds what the fitted near-stoichiometric share could remove" claim leaves out the body's caveats (one test day of pairs; the margin vanishes at a 20 % fall). The counted length is 205 tokens of source, at or above the template's "200 words or less" comment.
Severity: must fix.
Action: Rewrite to about 180 words: motivation (1 sentence), setup (1), the three or four headline results with units, the model outcome in one plain sentence, and one implication for fuel-cooled engines. Carry the lean-CO caveat or drop that claim from the abstract.

**7. Citation adequacy: own prior paper and obvious prior work are missing.**
Location: Introduction, Sec. 4, Sec. 5.7.
Concern:
- The group's own AIAA paper on the same rig and topic, McDonald, Philo, Shahin, Gejji, Slabaugh, Lucht, "Effect of Fuel Temperature on Emissions and Structure of a Swirl-Stabilized Flame", AIAA Propulsion and Energy 2021 Forum, is in `references.bib` and the acknowledgments thank McDonald, but it is not cited. The introduction instead relies on a project report and a presentation (grey literature). A reviewer who knows the 2021 paper will see this as a novelty problem. (Confidence it exists: high, since it is in the authors' own bib.)
- On fuel/air non-uniformity and NOx, Lyons (1982, AIAA J., "Fuel/Air Nonuniformity -- Effect on Nitric Oxide Emissions") is the classic source for the unmixedness argument and is in the bib but uncited. (High.)
- On correlations and the pressure exponent, Rizk and Mongia (1993, J. Propulsion and Power, "Semianalytical Correlations for NOx, CO, and UHC Emissions") is in the bib but uncited. (High.)
- SAF emissions: AAFEX (Bulzan et al., ASME GT2010) and Corporan et al. (2011, Energy & Fuels) are in the bib but uncited. Colket et al., "Overview of the National Jet Fuels Combustion Program", AIAA Journal 55(4), 2017 is the obvious fuel-effects reference for HEFA-SPK and Fischer-Tropsch fuels. (High that it exists; verify volume and pages.)
- Reactor networks: only Novosselov 2006, Fichet 2010 and Villette 2024 are cited. Rutar and Malte (2002, J. Eng. Gas Turbines Power, NOx formation in high-pressure jet-stirred reactors relevant to lean-premixed turbines) fits the PSR NOx discussion. (Medium-high; verify the exact title.)
- Fuel-property effects on emissions: Lefebvre (1984, J. Aircraft, "Fuel effects on gas turbine combustion -- liner temperature, pattern factor, and pollutant emissions"). (Medium-high; verify.)
Severity: must fix (McDonald 2021); should fix (the rest).
Action: Cite McDonald 2021 and state the difference from it. Cite Lyons 1982 where non-uniformity is invoked (Sec. 4.2, Sec. 5.7). Add 2 to 3 SAF and reactor-network references. Replace grey-literature citations with archival ones where an archival version exists.

**8. Length and structure (13 pages).**
Location: whole paper.
Concern: [Medium confidence] Most Turbo Expo combustion papers run about 8 to 12 pages. Check the current track author instructions for a hard limit; I do not have one confirmed. The length here comes mostly from repeated caveats, three to four variants of each fit, and two dense limitation and mechanism tables, not from extra content. The data-reduction section (Sec. 3) mixes the film balance, the campaign carbon-closure step and the fuel comparison (third paragraph of Sec. 3.1 is a results paragraph).
Severity: should fix.
Action: Aim for about 11 pages. Move the fuel-comparison paragraph from Sec. 3.1 to Sec. 5.4. Merge Secs. 5.1 to 5.3 into one "Measured response" section and use the space saved for a parity plot. Consider moving the screening and refit variants to a data supplement.

**9. Key equations and data are "available from the authors".**
Location: Sec. 3.1, Sec. 4.4 last sentence.
Concern: The EI carbon-balance equation is not shown (only cited to ARP1533). "The reduction equations, the complete uncertainty budget, the fitted parameters together with their profile bands, and the full hold-out tables can be obtained from the authors" will be read as a reproducibility gap. Network parameters r_p, b, zone volumes and a_pilot appear only in text.
Severity: should fix.
Action: Give the EI equation and the phi definition as numbered equations. Put the full input and parameter set of the network in one compact table. Deposit the case table and network inputs in a public repository (for example Purdue PURR or Zenodo) and cite it.

**10. Conclusions are stated at the wrong strength in places.**
Location: Conclusion; Sec. 5.2 last sentence; Sec. 5.5; Table 3.
Concern: Some statements are too strong: "The remainder must come from where and how the fuel burns" (Sec. 5.2) excludes T3, flow-field and pilot effects that the paper itself cannot separate. The pressure exponent is called "resolved" (Table 3) from 9 Jet A cases on 2 days with a one-sided T3 confound of 0.06 to 0.11. Other statements are hedged so heavily that the conclusion has no clear takeaway; the second conclusion paragraph ends on three qualifications. The conclusion also brings in a new claim (wall-area dependence) not argued in the body.
Severity: should fix.
Action: Rewrite the conclusion as 4 to 5 numbered findings, each with its strength stated once (measured and resolved / consistent with / not resolved). Call the pressure exponent "apparent, 0.5 to 0.6 at 589 K, two days" in Table 3. Soften "must".

**11. Figure and table quality and captions.**
Location: Figs. 2 to 6, Tables 1 to 6.
Concern: Fig. 3 (`t115_knee_jetA.png`) is a raster image while the others are vector. Fig. 2 uses S_0, S_1 and r_back,main instead of the text symbols; the caption has to translate them, which is a sign the figure should be redrawn. Fig. 6(a) needs the text to explain why a zone share is negative and why the pilot-only bar shows the baseline only; this belongs in the caption. Fig. 1 caption is one line and does not label the film slots or sampling plane that Sec. 2.1 describes. Table 1 footnote "a" says "Weight percent taken from Ref." but marks both an aromatics value and a heat of combustion. Table 3 mixes units in one column (g/kg/K, % per 100 K, dimensionless, ln EI). Table 2 uses "HEFA" while the text uses "HEFA-SPK".
Severity: should fix.
Action: Export Fig. 3 as PDF. Relabel Fig. 2 with the paper's symbols. Make the Fig. 6 and Fig. 1 captions self-contained. Fix the Table 1 footnotes and the fuel labels. Give units per row in Table 3.

**12. Nomenclature is incomplete and partly unused.**
Location: Nomenclature.
Concern: Used but not defined: a_pilot, e_C, x, x_slot, epsilon, sigma_ln, sigma_model, J, n (pressure exponent), R (recirculation PSR), Delta chi^2. No abbreviation list for SAF, FTIR, PSR, CRN/network, PLIF, UHC, EI, P+M, GS190, COMRAD. Defined but never used in the text: phi_total and the pilot-to-total fuel ratio. Both phi and phi_total are listed. h is defined only to be set to zero. The subscript in kappa_d is not explained.
Severity: should fix.
Action: Add the missing symbols and an "Abbreviations" heading, and remove unused entries.

**13. Fuel-comparison framing in title and introduction versus result.**
Location: Title, Introduction para 5, Sec. 3.1 para 4, Conclusion para 3.
Concern: HEFA-SPK and GS190 never shared a campaign, the HEFA-SPK slope "does not survive removal of flagged cases", and both rest on three days. The paper is honest about this, but a reader expecting a SAF comparison from the title will be disappointed, and "The CO ordering of the fuels is therefore an observation, not a result" sits in the data-reduction section.
Severity: should fix.
Action: State the fuel comparison as a bound in the introduction and abstract up front (which the last sentence of the introduction begins to do). Consider "Effect of Fuel Temperature on NOx and CO in a High-Pressure Swirl Flame Burning Jet A and Paraffinic Fuels" or similar.

**14. Compliance items.**
Location: front matter, acknowledgments, preamble.
Concern: (a) ASCENT-funded papers normally carry the standard disclaimer that opinions, findings and conclusions are those of the authors and do not necessarily reflect the views of the FAA or other ASCENT sponsors [High confidence this is an ASCENT requirement; check the current ASCENT wording]. It is missing. (b) The class option `nofoot` removes the ASME footer; confirm with the current ASME conference template whether the footer must be present at review. (c) Verify ConfDate and ConfCity ("June 20-25, 2027", "Calgary") and the paper number against the ASME author portal; I cannot confirm them. (d) Units are mixed: "g/kg/K" and "g kg^-1 K^-1" both appear; percentages are written "44 to 48~\%", "30 - 40\%" and "71 - 81~\%"; ranges use "to", "-" and "--". siunitx is loaded but not used. (e) The nominal fuel temperatures 366/478/589 K are 200/400/600 F; one sentence saying so would explain the odd values. (f) The source header "This is a work in progress / I am still processing some data" and the "remvoe" comment are only in the .tex, but delete them if any source goes to ASME.
Severity: must fix (a); should fix (b to e); optional (f).
Action: Add the ASCENT disclaimer. Use siunitx consistently. Confirm the conference fields.

**15. Data-quality items a reviewer will probe.**
Location: Sec. 3.1 para 4 (carbon closure); Sec. 2.4 (test matrix).
Concern: A 3.4 to 5.3 % carbon-closure step between campaigns with "cause not established", flagged cases kept in the main fits, and FTIR analyzer gains with "no span on record" will draw questions about the absolute numbers. The authors handle it well (relative quantities cancel), but the reasoning is spread across Secs. 3.1, 3.2 and Table 3.
Severity: optional.
Action: Add one short paragraph that says which results depend on absolute levels and which are ratios within a day, and point to it from the abstract's uncertainty statement.

## Strengths

1. A large, multi-year dataset (262 cases, 21 days, three fuels, 291 to 605 K fuel temperature at about 1 MPa) in a well-characterized optically accessible rig. Few public data exist on heated-fuel emissions at pressure.
2. Unusually careful statistics for this field: day offsets, day-bootstrap intervals, mixed models, a replicate-scatter floor, an explicit uncertainty budget per comparison, and a regression baseline against which the network is honestly scored (Table 4 admits the regression matches or beats it for NOx).
3. A falsifiable mechanism test with a held-out main-only series, plus a simple sensible-heat bound that shows most of the NOx rise is not thermal-enthalpy driven. The paper also states clearly what would discriminate the mechanisms (fuel PLIF, the 366 K pressure exponent).
