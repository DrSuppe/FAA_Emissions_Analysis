# WP44 editor report (2026-12-20)

main.tex: before md5 184f5c89dab3af2a54930a22caaa8dc2 (522 lines by wc), after e3210e614ecc1c583a00f5a1c3fbe642 (522 lines; only paragraph lines changed, layout kept).
Build: `latexmk -pdf` rc 0, "Output written on main.pdf (13 pages)", 0 "undefined" in main.log. Supplement rebuilt: 15 pages (unchanged), 0 undefined.
Abstract: 188 words by `sed 's/\\[a-zA-Z]*//g; s/[{}$%]//g' | wc -w` (same count gives 234 for the old abstract). Note: on this LaTeX source the 199-word plain-text draft counts 186, because "Jet~A" counts as one word.

| Item | main.tex line | Old -> new | Source of each number |
|---|---|---|---|
| T229 abstract | 120 | 234-word abstract -> the 199-word draft (pass synthesis, end), typeset with NO\textsubscript{x}, ~, \%, $\pm$ | all numbers from the draft, each in the body (l.342-346, 362, 374, 393, 440-454) |
| T224a abstract | 120 | "raises NOx by 44 to 48 %" -> "... in day-adjusted fits" (fits within 200 words) | l.344 (fits with a separate offset per test day) |
| T219 H1 abstract | 120 | "at the lean end 35 to 45 %" -> "an observed 35 to 45 %" | l.374 |
| T220-5 abstract | 120 | draft's "holds under either pilot treatment" -> "holds in both fits" | l.454 |
| T220-7 | 120 | draft already "For NOx the baseline network is no better than a two-variable regression"; body l.407 already "for NOx"; no other regression claim lacks it | - |
| T223 intro | 171 | "This paper contributes in three ways ... reported as a bound." -> architect's three-question paragraph, with "between 366 and 589 K" and "In a reactor network calibrated on Jet A" added so the questions stand alone, plus one so-what sentence ("The answers bear on how much NOx a fuel-cooled engine adds as its fuel runs hotter."), "stated as a bound" | 366/589 K from l.342; no new numbers |
| T218a | 297 | "follows Ref.~\cite{lefebvre...}" -> "Refs.~\cite{lefebvre...,ballalProposedMethodCalculating1973}" | references.bib l.858 (Cranfield SME No. 4, read in full per cite_needed_2026-12-18.md) |
| T224f | 330 | appended: "Of its four starts, the two from earlier optima reached this minimum and the two random starts ended in worse local minima, so the profile band is local and provisional (Supplement Sec. S3)." | supplement.tex l.307-310 (two starts from earlier optima at objective 1.067; random starts 2.1 and 3.1) |
| T220-6 | 342 | "44 % of the mixed-model slope." -> "... of 0.038 (Supplement Table S6)." | supplement.tex l.477-478 (mixed model 0.038, day sd 0.017 (44 %)) |
| T220-5 | 374 | "indistinguishable from the both-circuits slope" -> "numerically close to the both-circuits slope" | - |
| T220-2 | 374 | deleted ", or about $0.7f$ because the main fuel is about 70 % of the total,"; added "That factor is carried over from the 11 paired cases of Supplement Table S10. The lean pair in the same table gives 0.99, which would leave a larger remainder." | supplement.tex l.731 (sensible heat only: paired CO 0.88 over 11 cases, lean pair 0.99); 0.883 already in body |
| T220-4 Sec. 5.4 | 381 | added "The HEFA-SPK CO excess is about 1.5 standard errors, not statistically resolved." | main l.261 |
| T220-8 Fig. 7b | 433 | added "Grey open squares are GS190 cases with both circuits heated at the same $\phi$ on two other days. The two above 427 K give the both-circuits reference slope." | scripts/paper_figures/fig_compact.py l.217-225 (grey = `both_heated` series); t145_gs190_series.csv: cases 266, 272, 295, 2022-08-05 and 08-16, phi 0.519-0.524; (21.97-20.54)/(588.7-486.0) = 0.0139 |
| T224c + T220-5 | 450 | "There the measured rise is 2.41 g/kg, a slope of ... This is not distinguishable from the both-circuits slope (0.0139, two cases on two other days), so above 427 K no pilot contribution can be resolved, as the programme concluded" -> Codex wording: "Above 427 K the measured rise is 2.41 g/kg. The four-point slope, 0.0136 +/- 0.0008 (formal fit error), is numerically close to the both-circuits estimate of 0.0139 from two cases on two other days. This comparison cannot resolve a pilot contribution to the slope, in line with the programme's conclusion that the main flame carries most of the rise [ascent67presentation2023]." | 2.41, 0.0136, 0.0008, 0.0139 were already in l.450 and agree with the csv above; programme conclusion from l.167 |
| T219 M8 | 454 | added "Its pilot-only NOx is not evaluated here." after the S3.7 pointer | supplement.tex l.393 ("The refit's pilot-only NOx and lean CO were not evaluated.") |
| T220-5 + T225 | 454 | "holds under either pilot treatment." -> "holds in both fits, but shrinks to about a quarter when the unmixedness at 589 K is held at its baseline value (Table 5)." | Table 5 first row l.467: f(589 K) 0.03; fitted f 0.11 at l.442; 0.03/0.11 = 0.27 |
| T224e | 456 | "add NO (paired ratios 1.32 to 1.40 against 1.49 measured)" -> "raise the paired NOx ratio above the baseline's 1.26, to between 1.32 and 1.40 against 1.49 in the measured bin means" | supplement.tex l.727-738 (baseline 1.26, elements 1.32-1.40, measured 1.49), l.718 and l.745 (measured values are unpaired bin means) |
| T220-5 Table 5 | 478 | "holds under either treatment" -> "holds in both fits" | - |
| T224a conclusion | 489 | "by 44 to 48 % (68 % for a straight line)" -> "by 44 to 48 % in fits with a separate offset for each test day (68 % for a straight line with the same offsets)" | l.344 |
| T219 H1 conclusion | 489 | "At the lean end it falls by 35 to 45 % ... main stream." -> "At the lean end the observed fall is 35 to 45 % over 366 to 589 K, and about 20 to 45 % would transfer to another day. This exceeds ... main stream, though the margin vanishes at a 20 % fall." | l.374 |
| T220-5 conclusion | 491 | "about 2 g/kg under either pilot treatment" -> "about 2 g/kg in both fits" | - |
| T224c conclusion | 491 | "whose evaluated part starts at 427 K where the Jet A response is flattening," -> "(four GS190 points on one day above 427 K, where the Jet A response is flattening, against a two-point both-circuits slope)," | l.433, l.450 |
| T220-4 conclusion | 493 | added "The HEFA-SPK CO excess is about 1.5 standard errors, not statistically resolved." | l.261 |
| T218c (PROPOSAL, user must confirm) | 498 | appended "The authors thank Colin T. McDonald and John J. Philo for the earlier fuel-temperature analyses on this rig, on which parts of this work build." | architect's proposal |

Other files
- supplement.tex l.291: Table S3 film row now cites Ballal and Lefebvre (SME No. 4) beside the textbook; the CITE-NEEDED comment line (l.292) removed.
- references.bib: comment above the Ballal entries updated (Cranfield report cited, JHT brief stays uncited, so bibtex does not print it).

Checked, no change needed
- T220-3: kept 57 % (92 cases) as the headline; l.444 already names "58 % on the 89 cases common to all fits (Supplement Table S5)" once, and l.454 compares the separate-pilot 40 % on the same 89 cases. Consistent; no edit.
- T220-4 Sec. 3: l.261 already carries the wording.
- T220-6: the 44 % first appears in the body at l.342, already named as share of the mixed-model slope; the clause now gives the 0.038 and Table S6. 2 MPa case untouched.
- T218b: the McDonald internal draft ("Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature") is not pointed to anywhere in main.tex or supplement.tex and has no references.bib entry (grep for "Emission Sensitivity", "unpublished", "manuscript": no hits). Nothing to remove.
- T215: text l.346 and Fig. 4 caption l.358 both say "near 400 and 443 K".
- T224f displaced nothing: the 10-cell objective values in l.330 were kept since the paper stays at 13 pages.

Not done
- None of the requested items is open. Table 5 row "Lean-end CO" (l.468) still reads "measured -35 to -45 %" without the transferable range; it points to Sec. 5.3, so I left it.
