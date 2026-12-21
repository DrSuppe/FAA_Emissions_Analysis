# Changes to weave into Overleaf, 2026-12-21 (against d766c42)

Base: Overleaf main.tex at commit d766c42 ("hamburg version pre submission", md5 7304d8eb). Kept from d766c42: ConfDate "June 20–25, 2027", ConfCity "Calgary, Alberta, Canada", Table 5 position, and your rewording where numbers and qualifiers survive (fuel-ranking sentences, leave-one-day-out sentence, screened-elements sentence, "minimizes"). Diff: `diff_for_overleaf_2026-12-21.diff` (17 hunks). Main compiles to 14 pages (see the end), supplement 15, zero undefined references.

## Re-applied from our version (dropped or garbled in d766c42)

Front matter
- `pdfauthor` with the full author list; `pdftitle` = the final title.
- Title: "High-Pressure Swirl-Stabilized" (d766c42 has "High- Pressure Swirl Stabilized").
- `\hypersetup{hidelinks}` after the metadata block: ASME asks for no colour font, so citations, refs and URLs now print black (checked by rendering: no coloured pixels on any text-only page).
- Abstract replaced by our 199-word version (d766c42: 213; ASME limit 200).

Introduction (from the external factual review)
- Novelty claim now: earlier studies on this rig reported fuel heating effects on gaseous emissions for GS190 (McDonald 2021) and on soot in Jet A and HEFA-SPK flames (Murdock 2026); the Jet A vs HEFA-SPK NOx and CO responses have not been compared at matched phi. Note: this moves the Murdock reference up in the numbering (asmeconf numbers by order of citation; it was first cited in the next paragraph), which LaTeX handles.

Sec. 2.2 (fuels)
- Table 1 caption starts "Reference fuel properties. Section 2.2 lists the H/C ratios and net heating values used for data reduction." (factual review).
- Reduction inputs: HEFA-SPK LHV per campaign, 44.02 (2025) or 44.108 MJ/kg (2026), not 44.064; effect "less than 0.1 %" on phi and "less than 0.001 percentage points" on efficiency; typos (the the, HEFA-SKP, Jet-A) gone.
- Table 2 footnote: four of the five n/a cases (one 2020 day) use the main-line temperature, 291-292 K; one is in the 92-case slope set.

Sec. 3 (fuel comparison)
- "flag removal where estimable".
- "The slope ordering does not survive. Without the flagged cases HEFA-SPK keeps two days and its slope rises to 0.048--0.051 g/kg/K, above Jet A."

Sec. 4 (network)
- Eq. 2 prose: duplicated "with T_fm the main-circuit fuel temperature, fuel" removed again.
- Fig. 2 caption: "the three main bins are the burning nodes of the quadrature, which also carries an extinguished node".
- Sec. 4.3: inputs sentence in grammatical form; wall temperatures "are assumed values, 900 and 600 K; no wall temperature was measured" (d766c42 said "determined from measurements").
- Sec. 4.4: restart sentence "the two random starts ended at higher objectives" (d766c42 has "decibily worse"); "two-mode".

Sec. 5 (results)
- Sec. 5.1: HEFA-SPK slope "hinges on four cases of one day and does not survive removal of the flagged cases".
- Sec. 5.3: "the slope with only the main circuit heated ... close to the both-circuits slope"; "the remaining CO reduction of 26 to 38 % relative to the sensible-heat-only prediction"; typos "form" -> "from", "mcuh" -> "much".
- Sec. 5.4: HEFA-SPK CO excess "about 1.5 standard errors, not statistically resolved" (d766c42 said "standard deviations").
- Fig. 6 caption: "Marker and colour indicate the fuel. The horizontal line (solid Jet A, dotted GS190) gives the fuel mean and the band the formal uncertainty." (d766c42 says "dashed"; the figure is dotted.)
- Table 4 caption: "Two-mode gives NOx bias and RMS of the two-mode network with r_m held, on the baseline's cases."
- Fig. 7b caption: grey open squares are both-circuits GS190 cases on two other days; the two above 427 K give the reference slope.
- Table 5: "Share negligible below 366 K & By construction (Eq. 2) ..." as three cells again.

Acknowledgments
- ASCENT disclaimer: "Any opinions, findings, conclusions or recommendations expressed in this material are those of the authors and do not necessarily reflect the views of the FAA."

Already in d766c42, nothing to do: Table 2 GS190 day uncertainty 0.024, slope range 0.036 to 0.044, the lean two-mode bias, "other elements 1.28 at most", 92 CO cases, the ten-of-eleven LOO numbers (your wording).

## Upload to Overleaf
- `references.bib` again: page ranges added for bulzan2010gt (1195-1207), lobo2012est (10805-10811), corporan2011ef (955-966), undavalli2022gt (V03BT04A012), sher2008pecs (vol. 34, 417-439), plus the completed author lists. BibTeX still warns "empty pages" for mcdonaldEffectFuelTemperature2021, lu2020gt, heNOxEmissionsPerformance2015, lavoie1970cst, lyons1982aiaaj, fric1993jpp.
- `supplement.tex` (not in the Overleaf project).
- Figures: the Overleaf copies of Figs. 3-7 and the supplement pressure figure now match the table below.

## Figure files to upload (final versions, 2026-12-20 regeneration; verify by md5 or size after upload)
| Paper figure | File | md5 (first 8) | bytes |
|---|---|---|---|
| Fig. 3 | Figures/t115_knee_jetA.png | 0a29b7d3 | 145011 |
| Fig. 4 | Figures/t164c_knee_compact.pdf | a67a7331 | 21976 |
| Fig. 5 | Figures/ei_phi_compact.pdf | f5e8f9a1 | 41225 |
| Fig. 6 | Figures/pressure_exponent_right.pdf | fe5dd179 | 19761 |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | 2dbc4e1d | 81077 |
| Supplement pressure figure | Figures/pressure_exponent.pdf | 5db76435 | 37808 |
Figs. 1 (COMRAD_schematic.pdf, e37aa2b8) and 2 (crn.pdf, a462ea47) are unchanged. The Overleaf copies of Figs. 3-7 before upload: ac9bb312, 89dfaa9f, 862b9e86, 3e4e3cf1, 8e1ea32f.

## Page count
The main paper is 14 pages: references [35]-[38] (about nine lines) spill onto page 14. It stays 14 with the committed references.bib, so the overflow comes from the d766c42 text and the longer novelty sentence, not from the bib fields. Nothing has been cut yet.

## Added 2026-12-21 (after the Hamburg push d766c42)
- Fig. 4 (sweep-day breaks) moved to the supplement as Fig. S6 (T226, applied because the Hamburg text overflowed to 14 pages); the text keeps the result and points to Supplement Fig. S6; Fig. 3's caption pointer updated. Main is 13 pages again, the supplement 16.
- Acknowledgments: PROPOSAL, confirm or strike: the AI-use disclosure sentence (ASME AI policy): "Large language models (Claude, Anthropic; Codex, OpenAI) were used to review and edit the authors' text between 2026-12-10 and 2026-12-21; the authors verified every change and are responsible for the content."
- Figures regenerated for the ASME 6 pt minimum lettering (Figs. 2, 3, 5, 7); upload again:

| Paper figure | File | md5 (first 8) | bytes |
|---|---|---|---|
| Fig. 2 | Figures/crn.pdf | 0ccf4486 | 33541 |
| Fig. 3 | Figures/t115_knee_jetA.png | 1954c054 | 142852 |
| Fig. 4 (now S6) | Figures/t164c_knee_compact.pdf | a67a7331 | 21976 |
| Fig. 5 | Figures/ei_phi_compact.pdf | 372352fa | 40953 |
| Fig. 6 | Figures/pressure_exponent_right.pdf | fe5dd179 | 19761 |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | 888cc83f | 69205 |
| Supplement | Figures/pressure_exponent.pdf | 5db76435 | 37808 |
- Upload with main.tex: references.bib (author lists completed, pages added), supplement.tex (Fig. S6, Table S2b, S6 phi correction).

## WP47 captions (2026-12-21)
Count: `sed 's/\\[a-zA-Z]*//g; s/[{}$%]//g' | wc -w` on the caption text. No number or qualifier was changed. Each moved item now sits in the body, and an item the body already stated was deleted from the caption.
Build: 13 pages, 0 undefined references, abstract 199 words. diff_for_overleaf_2026-12-21.diff regenerated.

| Caption | Old | New | Where the moved content sits |
|---|---|---|---|
| Fig. 1 COMRAD | 8 | 8 | unchanged |
| Fig. 2 reactor network | 101 | 30 | Station list: Sec. 2.1 film paragraph, "At nominal stations from the injector face (Fig. 2), film set 1 is at 0 mm ...", which replaces "One set is at the injector plane and the other is downstream of the contraction". Quadrature nodes: Sec. 4.1, "In Fig. 2 the three main bins are the burning nodes of the quadrature ...". The S_0/S_1/r_back,main key stays in the caption |
| Fig. 3 Jet A vs fuel temperature | 62 | 38 | Sec. 5.1 shape paragraph: "(Fig. 3, with the two sweep days alone in Supplement Fig. S6). The two-segment fit in Fig. 3 is one of several descriptive fits." |
| Fig. 4 EI vs phi | 44 | 36 | nothing moved (shortened to a key) |
| Fig. 5 pressure exponent | 42 | 32 | nothing moved (shortened to a key) |
| Fig. 6 zones / main-only | 193 | 50 | Sec. 5.6 zone paragraph: "(Fig. 6a, where the two-mode network holds r_m at the baseline value). The pilot-only case is shown for the baseline only ... In that case one zone contributes a negative share ...". Sec. 5.7 main-only paragraph: "(the two grey squares above 427 K in Fig. 6b, at the same phi)" and "... per circuit and with GS190 on the Jet A mechanism, the baseline ...". Deleted because the body already states them: pilot fuel 310 to 345 K, the 15 K inlet-air confound, "four points from a single day" and "the pilot channel appears too strong" |
| Table 1 fuels | 39 | 39 | unchanged (within 40 by this count) |
| Table 2 uncertainty budget | 20 | 20 | unchanged |
| Table 3 test matrix | 11 | 11 | unchanged |
| Table 4 hold-out | 78 | 64 | Column definitions kept. The S8 shares go to Sec. 5.6: "The full table, including the era set, CO and the shares within 2 sigma_ln and within a factor of two, is Supplement Table S8." |
| Table 5 limits | 70 | 40 | Sec. 5.7 first paragraph: "Further limits are listed in Supplement Table S7, the alternatives in full in Supplement Table S9 and the screened elements in Supplement Table S10." The status list (open, screened, partly addressed) is dropped from the caption because the Type column prints it |
