# Changes to weave into Overleaf, 2026-12-21 final, self-contained paper (against 860c4f4)

Base: your Overleaf main.tex at 860c4f4 ("Hamburg 20:50 version"). Diff:
`diff_for_overleaf_2026-12-21e.diff` (20 hunks, 860c4f4 -> docs/paper_ideal/main.tex, tag paper-13pp-wp51-2026-12-21). If you already merged diff d: `delta_since_diff_d_2026-12-21.diff` holds only the supplement removal (below), apply it on top. (`delta_since_diff_c_2026-12-21.diff` is the step from c to d.)
This supersedes the 2026-12-21b diff, which was never merged: everything from that note is still in
here (your 25e8618 wording kept, the WP49 items below), plus the 22:00 round at the end.
Build: main 13 pages, supplement 15, zero undefined references,
REFERENCES starts on p. 12 with no float after it.

Base: your Overleaf main.tex at 25e8618 ("Hamburg version half read - 18:30"). Diff:
`diff_for_overleaf_2026-12-21b.diff` (20 hunks, 25e8618 -> docs/paper_ideal/main.tex, tag paper-13pp-wp49-2026-12-21).
Build: main 13 pages, supplement 15 pages, zero undefined references, Table 6 and the Conclusion
on p. 11-12, REFERENCES starts on p. 12 with no float after it.

Your wording in the first half is kept everywhere. The three facts you confirmed (10 m sample line,
pilot-share sentence deleted, McDonald 2021 no longer cited) and the 207-word abstract stand.

## Carried over from the earlier diff (not yet in 25e8618)
- Front matter: pdfauthor (full author list), pdftitle, title "High-Pressure Swirl-Stabilized",
  `\hypersetup{hidelinks}` (ASME: links print black).
- Abstract: only "varies by 44 % from day to day" -> "with a day-to-day standard deviation of
  0.017" (0.017/0.041 is 41 %, so the 44 % was inconsistent). Your text otherwise.
- Sec. 2.1 film sentence: your sentence with the exact stations 106, 181, 219 and 506 mm instead
  of "about 100, 180, 220, 500" (these are the geometry values; the caption no longer lists them).
- Sec. 2.2: reduction inputs with the HEFA-SPK LHV per campaign (44.02 / 44.108 MJ/kg), "shift phi
  by less than 0.1 %". Table 2 footnote on the four substituted fuel temperatures (291-292 K).
- Sec. 3: NOx is the sum of NO and NO2 converted with the molar mass of NO2 (46.0 g/mol, ARP1533).
  "flag removal where estimable". The HEFA-SPK CO excess sentence: "standard errors" (your
  "standard deviations" was the wrong statistic for a ratio of means).
- Intro typo: "Test in this test article show" -> "Tests ...".
- Supplement pointers renumbered to the current supplement (S3, S4, S5, S9, S10, S11 and the
  subsection-level S3.2, S4.1, S4.4, S4.5). supplement.tex must be uploaded with this diff.
- Fig. 2 caption: your version. Fig. 3 caption: your version. Fig. 7 `[t]`, Table 5 `[t]`,
  `\FloatBarrier` before the Acknowledgments.
- Acknowledgments: the FAA disclaimer sentence, the McDonald and Philo thanks and the AI-use
  disclosure are still proposals (T237): keep or strike.

## This round (your questions)
1. Growth law (Sec. 4.1). "The growth law of Eq. (entrain) is our assumption." is now: "In those
   film-cooling models the film grows by entraining the core flow, and its effectiveness decays as
   a power of the distance from the slot [Stollery and El-Ehwany 1965]. Eq. (entrain) is our
   one-parameter simplification of that growth, and it caps the entrained fraction at one."
   No published source gives the exponential form itself; the film-cooling literature gives power
   laws, so the sentence says simplification. New bib entry stolleryNoteUseBoundarylayer1965
   (IJHMT 8(1) 55-65, DOI Crossref-verified).
2. References trimmed to 13 pages. Eight changes, each where another cited reference carries the
   same claim: Slabaugh 2014 dropped (Meyer 2017 stays for the facility), Lavoie 1970 and
   Zeldovich 1946 dropped (Baulch 2005 carries the Zeldovich rate), Lyons 1982 dropped (Fric 1993
   stays), Zhang 2019 dropped (Philo 2021 stays for the PIV), Bulzan 2010 and Corporan 2011 dropped
   (Lobo 2012, Undavalli 2022, Griebel 2025 stay), McLean 2025 replaced by Murdock 2026 on "alters
   the soot field". The bib entries are kept, so any of them comes back by re-adding its \cite.
   Alternative if you prefer to keep them: about 25 lines of body text would have to go instead.
3. Softplus (Sec. 4.2). Now: "The function eps ln[1 + exp(x/eps)] is the softplus, a smooth version
   of max(0, x), here with x = T_fm - 366 K. A few eps above 366 K the share therefore grows
   linearly as kappa_d (T_fm - 366 K), and below 366 K it goes smoothly to zero."
4. Pre-vaporised fuel (Sec. 4.3). Now: "The fuel enters every reactor pre-vaporised at its circuit
   temperature and without its latent heat, as in other reactor networks of liquid-fuelled
   combustors [Villette et al. 2024]. That latent heat is of the order of 15 K on the flame
   temperature and is omitted at both fuel temperatures. Droplet heat-up and evaporation, and the
   liquid fuel seen at times in fuel PLIF of this chamber, are therefore not represented. The
   network describes where the main fuel burns only through the unmixedness S and the
   near-stoichiometric share." Villette et al. 2024 (Aerospace 11, 22, DOI verified) feed kerosene
   to a Cantera aero-engine network as gas. Your PLIF observation is unpublished (T250): keep the
   clause, add "(unpublished)", or drop it. The d-squared-law droplet-lifetime estimate stays out
   of the paper because its inputs are textbook-typical and uncited (numbers in T250).
5. Definitions (Sec. 4). End of the Sec. 4 intro: "The baseline network is the network of Sec. 4.1
   with the four free parameters of Sec. 4.3, S366, S589, Le and rm, and no main fuel near
   stoichiometric. The two-mode network is the same network plus the near-stoichiometric bin of
   Sec. 4.2, with kappa_d free and rm held at the baseline value." (two new labels,
   sec:network_structure and sec:inputs). Sec. 4.4, before the objectives: "The grid is the number
   of plug-flow reactors per duct segment, 10 during the fit and 20 in the final evaluation
   (Supplement Sec. S3.6)."
6. Table 5 sparsened: no cell above three lines. The removed detail (original-area +59 % vs the
   +55 % corrected-area case, the lean-branch CO median 1.03 to 1.27, the wall-area refit details
   0.1 % / 10 % / 4 %) now sits in Supplement Table S8 (lean-end row extended, new "Wall areas"
   row, caption type list gains "calibration").
7. Sec. 5.7 compacted: new Table 6 (tab:mechanism) with the three networks (baseline, two-mode
   shared pilot law, two-mode separate pilot unmixedness) and 12 rows: slope recovered with
   intervals, paired gain, share f at 589 K, unmixedness at 589 K, HEFA-SPK and GS190 recovery,
   478 K bias and 2-sigma share, pilot-only median, lean-end NOx, zone budget, main-only rise,
   main-only slope, both-circuits slope ratio. Prose keeps the argument and every qualifier
   (provisional calibration, "not a hold-out success", "frozen-model test on held-out cases, not a
   blind test", S589 unidentified, "The network does not show that this is what happens in the
   flame"). Numbers: every number of the old section is in the new prose or the table (10.9 and
   12.8 % appear as the fractions 0.109 and 0.128). Verified by an independent agent, number
   multiset and cell by cell.

## Codex second read (gpt-6.3-astra, read-only) and what it changed
Codex reviewed the diff after the agent verifier. Its findings were checked against the code and
the analysis records before being applied:
- Grid: the duct cells are stirred reactors in series, not plug-flow reactors (network_types.py);
  sentence corrected. The separate-pilot network was evaluated on the 10-cell fit grid (analysis
  record t207); the Table 6 caption says so.
- Table 6: the paired gain of 27 points is 58 minus 31 on the 89 common cases, so the Jet A row now
  leads with 58 (44-83) on 89 cases and gives 57 (43-79) on the 92-case set second (record t211).
  Caption says HEFA-SPK and GS190 recoveries are relative to their own slopes. Zone budget now in
  two decimals from the NOx-basis record (t210): 2.22 / 0 / 0.03, 3.04 / 1.85 / -0.06, 0.86 / 2.20 /
  -0.01. Main-only four-point regression slopes filled for all three networks, 0.0010 / 0.0096 /
  0.0111 (record t207; the earlier 0.0097 was the endpoint estimate 1.71/176). Both-circuits ratio
  row 1.0 / 1.9 / 1.3 with the slopes 0.0139 / 0.0265 / 0.0175. Lean row names the group means 369
  and 577 K. "not evaluated" is now "not reported" where no record shows the run.
- Table 5: wall-area cell again gives the 10 % / 4 % refit differences; lean-end cell keeps the
  +55 % corrected-area case and the 1.27 CO median; bootstrap cell says what is resampled.
- Sec. 4: two-mode definition names the free-rm and separate-pilot variants as exceptions; "no main
  fuel near stoichiometric" is now "no dedicated near-stoichiometric main-fuel bin"; pre-vaporised
  sentence attributes to Villette et al. only what their network does (fuel fed as gas) and states
  the neglected vaporisation energy; softplus "approaches ... decays towards zero"; the pilot-only
  clause now says the bin carries no fuel because the main circuit is off.
- Sec. 4.1 film sentence (yours, factual): the code applies one entrainment law from the first slot
  and adds the second slot's nitrogen to the same film, so "a third from the second" had no
  counterpart in the model. Now: "the film has entrained only about half of the core flow by the
  probe. The second slot adds its nitrogen to the same film."
- Sec. 3 sentence that the merge had garbled ("Without the slope ordering where ...") restored to
  your form: "What does not survive is the slope ordering: without the flagged cases HEFA-SPK keeps
  two days and its slope rises to 0.048-0.051, above Jet A."
- Sec. 5.7: "fitted pilot unmixedness, 0.145, is close to the cold shared-law value" (Supplement
  S3.7) instead of "settles at the cold pilot value"; "about a quarter" replaced by the measured
  statement (share falls to 0.03, recovery to 35 %, free-rm fit); bracket "about 40 and 57 %"; the
  duplicated pilot-alone sentence (already in Sec. 5.3 and Table 5) removed.
- Conclusion: day-to-day scatter "0.017 g/kg/K, 44 % of the mixed-model slope" (consistent with
  the abstract's 0.017); share "about 11 to 13 % at 589 K" (the separate-pilot fit gives 12.8 %).
Not applied (your call): Codex's grammar suggestions for first-half sentences other than the
garbled one, and its note that the Table 2 footnote on substituted temperatures should say which
analyses use them.

## Upload to Overleaf
- main.tex: apply the diff. references.bib: upload (two new entries, nothing removed).
  supplement.tex: upload (S4 row, S8 rows, must go with the diff).
- Figures (ASME 6 pt lettering versions; Overleaf still holds the older files):

| Paper figure | File | ideal md5 (first 8) | Overleaf | action |
|---|---|---|---|---|
| Fig. 2 | Figures/crn.pdf | 0ccf4486 | a462ea47 | upload |
| Fig. 3 | Figures/t115_knee_jetA.png | 1954c054 | 0a29b7d3 | upload |
| Fig. 4 | Figures/t164c_knee_compact.pdf | a67a7331 | same | none |
| Fig. 5 | Figures/ei_phi_compact.pdf | 372352fa | f5e8f9a1 | upload |
| Fig. 6 | Figures/pressure_exponent_right.pdf | fe5dd179 | same | none |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | 888cc83f | 2dbc4e1d | upload |

## Still yours to decide (board)
T237 acknowledgment sentences, T250 PLIF clause, T251 Murdock 2026 "fully vaporized above 450 K"
versus this paper's "subcooled at 1 MPa, flashing unlikely" (Sec. 5.1 and Supplement Sec. S5).


## 22:00 round (your six points on the 20:50 version)
- Your Sec. 5.1 to 5.4 rework is kept word for word, except typos (their, They, difference, "consistent
  with") and four accuracy slips in the sentences you asked me to check:
  l.345: "They rise to 35-60 %" -> "They are 35-60 % for the exponential" (two different fits, not a
  rise); "Relative to the baselines own value" -> "the straight line's own value" (baseline means the
  network elsewhere). l.347: the 0.072 slope between 300 and 350 K is the saturating exponential's
  value, which your sentence had dropped, and "Calculating a day adjusted 95 % interval" was a
  fragment: now "the saturating exponential gives a mean slope ... with a day-bootstrap 95 % interval
  of 0.065-0.092". l.370: "15-19 % more thermal NO compared to the Zeldovich mechanism" -> "more
  thermal NO" (the 15-19 % is the Zeldovich estimate itself); "oxygen atoms almost double the
  activation temperature, the thermal-NO rate increases" was a broken sentence, "atoms, which almost
  double" restored. Activation temperature checked: 38,400 K is the Baulch 2005 rate's T_a
  (Supplement Sec. S5, Eq. for d ln w/dT; the O-atom equilibrium adds about 30,800 K, together
  giving 0.012-0.013 per kelvin at 2400-2500 K). Correct as written.
- Flagged cases defined where they first appear (Sec. 2.4): the flag classes (drift, condensed water,
  low signal-to-noise, fewer than 30 valid spectra, film-nitrogen share outside 0.85-1.15, Supplement
  Sec. S1.1.3), that flagged cases stay in the data set and are removed only in the robustness
  checks of Sec. 5.
- Secs. 5.5 to 6 in your style: 15 sentences got a named subject instead of a bare "it", "this" or
  "they" ("The NOx level is set mainly by the recirculation", "The matched pairs give n = 0.57",
  "The modelled CO gets worse ...", "This frozen-model test separates ..."). No number, qualifier,
  citation or count changed. Full list in docs/paper_tracking/todo.md row T255.
- Sec. 5.5: "and with 0.4-0.8." had lost its source when McDonald 2021 was removed (it was "0.4-0.8
  from earlier work on this rig [McDonald]"); the clause is deleted, the sentence ends at the
  flame-tube comparison.
- Figures: assessment and three options in board row T256 (nothing regenerated yet).

## Since diff c (23:10): back to 13 pages, no content lost
- Tables 3 and 4 set in footnotesize like Tables 5 and 6. Table 4 and Table 6 captions tightened (same content).
- Table 6: the "Unmixedness at 589 K" row removed, both facts are in the prose (S589 = 0.036 not identified; main unmixedness at the lower range edge).
- Fig. 3 caption: the pointer sentence to Fig. 4 dropped (the body says "Figs. 3 and 4").
- Sec. 5.7: the sentence listing Supplement Tables S8, S10, S11 moved into the Table 5 caption ("Full lists: ...").
- Sher 2008 citation dropped ("Flash boiling is therefore unlikely" stands on the saturation argument in the same sentence pair); ninth reference change in total, bib entry kept.
- Sec. 5.5: "and with 0.4-0.8" clause deleted (it was McDonald 2021's exponent).

## Figures (T256 option b, regenerated, same dimensions): upload all six
Lettering 8 pt for ticks and labels, 7.5 pt legends, 7 pt minimum annotations, lines and markers 1.3 times. Fig. 3: short panel titles (NOx, CO, NOx break), test-day key below the panels in two rows. Fig. 5: slope values out of the data, one unit note in the empty 366 K CO panel. Fig. 7: legend 7.5 pt, bar edges, 1.5 pt lines, x axis to 715 K for the labels. Fig. 6: thicker error bars, right margin for the last tick. Figure sizes and all data unchanged (checked by MediaBox and md5 of the inputs).

| Paper figure | File | ideal md5 (first 8) | action |
|---|---|---|---|
| Fig. 2 | Figures/crn.pdf | 0ccf4486 | upload (unchanged tonight, Overleaf still has a462ea47) |
| Fig. 3 | Figures/t115_knee_jetA.png | 1d8aca70 | upload |
| Fig. 4 | Figures/t164c_knee_compact.pdf | 305a19a9 | upload |
| Fig. 5 | Figures/ei_phi_compact.pdf | dfb3e3ca | upload |
| Fig. 6 | Figures/pressure_exponent_right.pdf | 04271361 | upload |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | c2a77e1d | upload |

## Supplement dropped (D49, option 1): the paper is self-contained
All 40 pointers to the supplement are gone, with the smallest edit each time:
- 33 parentheticals "(Supplement Table S8)" and the like simply deleted; each sentence still rests on a table, figure, citation or number in the paper (checked one by one by an independent agent).
- 3 pointer sentences deleted (full fuel table, "Supplement Fig. S3 shows ...", "The full table ... is Supplement Table S9"); the Table 5 caption's "Full lists" clause and the Sec. 4.3 wall-area pointer sentence deleted.
- "(Table 4, full in Supplement Table S9)" -> "(Table 4)"; "(Table 6, common cases in Supplement Table S6)" -> "(Table 6)".
- Sec. 4.1 "each have a precedent in the literature" now cites Novosselov 2006 and Fichet 2010 (reactor-network papers, both already in references.bib) instead of the supplement table.
- Sec. 5.1 viscosity sentence states the result in one line: proxies fit no better than fuel temperature (not shown), a 1/T shape cannot tell atomisation from volatility.
- Sec. 3: "that Supplement Eq. (S3) assigns to it" -> the ambient-CO2 term of the carbon balance; the fragment sentence there is now complete ("accounts for 0.24 to 0.52 % of this").
- Sec. 4.3 screening ranking marked "(not shown)".
- Nomenclature: the unused EI_f entry removed.
- One new sentence at the end of Sec. 4.4: "The reduction equations, the full uncertainty budget, the fitted parameters with their profile bands and the hold-out tables in full are available from the authors." Swap in a repository DOI later if you publish the code.
Nothing to upload for the supplement. supplement.tex stays in the code repo as internal documentation. Build: 13 pages, 0 undefined references, REFERENCES on p. 12 with no float after it.
