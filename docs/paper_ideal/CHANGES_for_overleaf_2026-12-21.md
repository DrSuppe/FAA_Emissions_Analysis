# Changes to weave into Overleaf, 2026-12-21 (against a314ea6)

Base: Overleaf main.tex at commit a314ea6 ("hamburg version after first upload", md5 a56ec3c5). Diff: `diff_for_overleaf_2026-12-21.diff` (19 hunks, a314ea6 -> docs/paper_ideal/main.tex). Main: 14 pages, supplement: 15 pages, zero undefined references in both.

Kept from a314ea6 (yours): the intro sentence "Previous studies on this rig examined how fuel heating affects soot formation ... We are not aware of any comparison ...", your Table 1 caption wording, ConfDate/ConfCity, and every earlier rewording of yours that kept numbers and qualifiers. Note: your intro sentence no longer cites McDonald 2021 for the GS190 gaseous series there. McDonald is still cited in the next paragraphs.

## Re-applied from our version (still missing or garbled in a314ea6)
- Front matter: `pdfauthor` (full author list), `pdftitle` (final title), title "High-Pressure Swirl-Stabilized", `\hypersetup{hidelinks}` so links print black (ASME: no colour font).
- Abstract: our 199-word version (a314ea6: 213; limit 200).
- Sec. 2.2: reduction inputs with HEFA-SPK LHV per campaign (44.02 / 44.108 MJ/kg), "less than 0.1 %" on phi and "0.001 percentage points" on efficiency. Table 2 footnote on the four substituted fuel temperatures (291-292 K).
- Sec. 3: "flag removal where estimable", and the slope-ordering sentence ("keeps two days", 0.048--0.051).
- Sec. 4: Eq. 2 prose without the duplicated T_fm clause; Sec. 4.3 inputs sentence with the wall temperatures "assumed values, 900 and 600 K; no wall temperature was measured"; restart sentence "ended at higher objectives"; "two-mode".
- Sec. 5: HEFA-SPK slope "four cases of one day"; Sec. 5.3 "slope", "the", "remaining CO reduction of 26 to 38 %", typos "from", "much"; Sec. 5.4 "about 1.5 standard errors, not statistically resolved"; Table 5 share row as three cells; WP46 numbers (Table 2 GS190 0.024, slope range 0.036-0.044, lean two-mode bias -0.39 on 43 cases, "1.28 at most", 92 CO cases, LOO ten of eleven on 49 cases).
- WP47 short captions and the body sentences that took the moved content (table below).
- Acknowledgments: ASCENT disclaimer sentence.

## Fig. 4 back in the paper (your decision)
- Fig. 4 (sweep-day breaks, `Figures/t164c_knee_compact.pdf`, `\label{fig:knee_days}`) is back in Sec. 5.1 right after Fig. 3, with its full 76-word caption. No WP47 short version of this caption exists: WP47's "Fig. 4 ... 36 words" was the EI-vs-phi figure in the 13-page numbering. Trim it if you want it shorter.
- Text: "(Figs. 3 and 4)" in the shape paragraph. Fig. 3 caption: "(the two sweep days alone are in Fig. 4)".
- supplement.tex: Fig. S6 and the "moved here from the paper" sentence are removed. It was the last supplement figure, so no other S-number shifts.
- Main figures are now 1-7: EI vs phi = Fig. 5, pressure exponent = Fig. 6, zones/main-only = Fig. 7.

## Float placement
- `\FloatBarrier` (placeins, already loaded in the preamble) is now right before `\section*{Acknowledgments}`.
- The zones/main-only `figure*` (Fig. 7) is back to `[t]`. a314ea6 had `[h]`, which LaTeX turns into `[ht]` for two-column floats. The limits `table*` (Table 5) is also `[t]` instead of `[h]`.
- Checked with pdftotext page by page. The last float (Fig. 7) is on p. 11. ACKNOWLEDGMENTS and REFERENCES start on p. 12. Pages 12-14 carry no float.

## Page count
14 pages. Fig. 4 takes about the space that brought the paper back to 13. References [36]-[38] (about 12 lines) spill onto p. 14. Nothing cut.

## references.bib
a314ea6 already took our five completed author lists and the pages for Bulzan, Lobo, Corporan and Sher (vol. 34). It lacks only the Undavalli article number `pages = {V03BT04A012}`. Our file = theirs + that one field. Upload it again.

## Upload to Overleaf
- `references.bib` (above), `supplement.tex` (not in the Overleaf project).
- Figures:

| Paper figure | File | md5 (first 8) | bytes | Overleaf status |
|---|---|---|---|---|
| Fig. 2 | Figures/crn.pdf | 0ccf4486 | 33541 | upload (Overleaf a462ea47) |
| Fig. 3 | Figures/t115_knee_jetA.png | 1954c054 | 142852 | upload (Overleaf 0a29b7d3) |
| Fig. 4 | Figures/t164c_knee_compact.pdf | a67a7331 | 21976 | already up |
| Fig. 5 | Figures/ei_phi_compact.pdf | 372352fa | 40953 | upload (Overleaf f5e8f9a1) |
| Fig. 6 | Figures/pressure_exponent_right.pdf | fe5dd179 | 19761 | already up |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | 888cc83f | 69205 | upload (Overleaf 2dbc4e1d) |

## Acknowledgments: two proposals, confirm or strike
- "The authors thank Colin T. McDonald and John J. Philo for the earlier fuel-temperature analyses on this rig, on which parts of this work build."
- AI-use disclosure (ASME AI policy): "Large language models (Claude, Anthropic; Codex, OpenAI) were used to review and edit the authors' text between 2026-12-10 and 2026-12-21; the authors verified every change and are responsible for the content."

## WP47 captions (figure numbers from the 13-page build: its Figs. 4, 5, 6 are now Figs. 5, 6, 7)
Count: `sed 's/\\[a-zA-Z]*//g; s/[{}$%]//g' | wc -w` on the caption text. No number or qualifier was changed. Each moved item now sits in the body, and an item the body already stated was deleted from the caption.

| Caption | Old | New | Where the moved content sits |
|---|---|---|---|
| Fig. 1 COMRAD | 8 | 8 | unchanged |
| Fig. 2 reactor network | 101 | 30 | Station list: Sec. 2.1 film paragraph, "At nominal stations from the injector face (Fig. 2), film set 1 is at 0 mm ...", which replaces "One set is at the injector plane and the other is downstream of the contraction". Quadrature nodes: Sec. 4.1, "In Fig. 2 the three main bins are the burning nodes of the quadrature ...". The S_0/S_1/r_back,main key stays in the caption |
| Fig. 3 Jet A vs fuel temperature | 62 | 38 | Sec. 5.1 shape paragraph: "(Figs. 3 and 4). The two-segment fit in Fig. 3 is one of several descriptive fits." Caption keeps the pointer "(the two sweep days alone are in Fig. 4)". |
| Fig. 4 EI vs phi | 44 | 36 | nothing moved (shortened to a key) |
| Fig. 5 pressure exponent | 42 | 32 | nothing moved (shortened to a key) |
| Fig. 6 zones / main-only | 193 | 50 | Sec. 5.6 zone paragraph: "(Fig. 6a, where the two-mode network holds r_m at the baseline value). The pilot-only case is shown for the baseline only ... In that case one zone contributes a negative share ...". Sec. 5.7 main-only paragraph: "(the two grey squares above 427 K in Fig. 6b, at the same phi)" and "... per circuit and with GS190 on the Jet A mechanism, the baseline ...". Deleted because the body already states them: pilot fuel 310 to 345 K, the 15 K inlet-air confound, "four points from a single day" and "the pilot channel appears too strong" |
| Table 1 fuels | 39 | 39 | unchanged (within 40 by this count) |
| Table 2 uncertainty budget | 20 | 20 | unchanged |
| Table 3 test matrix | 11 | 11 | unchanged |
| Table 4 hold-out | 78 | 64 | Column definitions kept. The S8 shares go to Sec. 5.6: "The full table, including the era set, CO and the shares within 2 sigma_ln and within a factor of two, is Supplement Table S8." |
| Table 5 limits | 70 | 40 | Sec. 5.7 first paragraph: "Further limits are listed in Supplement Table S7, the alternatives in full in Supplement Table S9 and the screened elements in Supplement Table S10." The status list (open, screened, partly addressed) is dropped from the caption because the Type column prints it |

- Fig. 4 caption trimmed to 44 words (the "breaks move between days" statement is in the body).

- Sec. 3: "NOx is reported as NO2" spelled out: NOx is the sum of NO and NO2, converted to mass with the molar mass of NO2 (46.0 g/mol), the ARP1533 convention.
