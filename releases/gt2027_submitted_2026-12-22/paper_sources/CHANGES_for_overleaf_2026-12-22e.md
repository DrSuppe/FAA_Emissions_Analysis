# Corrections to your final version a170a38 ("final version for draft submission"), 2026-12-22

Diff: `diff_for_overleaf_2026-12-22e.diff` (15 hunks against a170a38). Build after the diff: 13 pages, 0 undefined
references, REFERENCES on p. 12 with no float after it. Two independent Codex reads of a170a38 (proofreading and
consistency; provenance against the data and records) plus my own comparison with the earlier diffs. Everything here
is a typo, a broken sentence, a wrong number against a record, or a statement the two reads found false against the
paper's own tables. No restructuring. Figures: Figs. 4 and 6 at 0.9 column width and Fig. 3 at 0.95 text width
(needed for 13 pages; lettering stays above 7 pt).

## Typos and broken sentences in a170a38
"CThe day-adjusted" (Sec. 5.1), "O2 senors", "softplus funtion", "marginaly", "detectably(Table", "1.9 times of the
measured", "the shared pilot channel seem", "That implies that, the two fits", "near stoichiometric share's",
"held at the baseline value,  exhibits", "a drop in share itself", "about $\approx$10 m", "ranged between 713 to 786 K",
"between 30 - 40%", "both-circuits slope Sec. 5.7" (parentheses), "1.5 standard errors it cannot" (comma),
"held-out cases not a blind test" (comma), "does not test near-stoichiometric pockets from" (distinguish),
"This two mode network", "entrains, the fraction", "Stoichiometric lies" (Stoichiometry), "caveated by cold-to-hot",
"fuel temperatures range", and the pasted fragment "with a range of thermal-NO rate" in the Zeldovich sentence.

## Sentences in the new conclusion and Sec. 5.7 that had become false or unreadable
- "The baseline does not manage to reproduce and of the rise." -> "The baseline reproduces only 8 % of the rise."
  (Table 6: 0.20 of 2.41 g/kg).
- "This result is heavily depended on the wall area correction." -> "remains provisional because the corrected-area
  refit did not pass its multistart check." (the refit changed S366 by 10 % and kappa_d by 4 %; nothing shows a heavy
  dependence).
- "fuel heating composes part of the main fuel burn near stoichiometric" -> "makes part of the main fuel burn".
- "the main-only series captures most of the flatter slope" -> "the frozen network captures most of the measured
  main-only rise above 427 K"; "The negligible construction part below 366 K ... is unexplained" -> "The steep measured
  response below 366 K, where the modelled share is negligible by construction, remains unexplained."
- "The levels and CO are therefore not reported from the two-mode network but only from the reported from the
  baseline network." -> "The levels and CO are therefore reported from the baseline network, and the two-mode network
  is used only for the mechanism." (two-mode levels and CO are in Tables 4 to 6).
- "or other specially resolved fuel methods" -> "spatially resolved fuel measurements".
- "both ran congruent with Jet A but never in the same campaign with each other" -> "each ran in a campaign with Jet A
  but never in the same campaign as each other".
- "The choices of r_m and the lean cut do not affect the main-only series, the regression baseline, or the hold-out
  sets" -> those sets "did not enter the choices of r_m and the lean cut" (the predictions do depend on r_m).
- "That implies that, the two fits bracket the attribution" -> "The two fits therefore recover about 40 and 58 % of
  the measured slope" (two recoveries, not bounds).
- "The remaining exhaust species follow the NOx increase" -> "are consistent with" (CO, N2O and the NO2 share fall).
- "A second change is needed, namely more complete burnout." -> "Under these assumptions a second change ...".

## Record-checked corrections that were in the earlier diffs but are missing from a170a38
- Conference dates June 21-25, 2027 (ASME event page).
- Sec. 2.2: HEFA heating value 44.02 (2025) or 44.108 (2026), not 44.064; efficiency sensitivity "< 0.001 percentage
  points against the reference values of Table 1". Table 1: the GS190 heating value carried the "weight percent"
  footnote; it now has its own "assumed legacy value, no certificate".
- Sec. 2.2: "sparged with nitrogen" (McDonald 2021: at least 30 min); "the fuel lines are heated" (the residence time
  was the grammatical subject).
- Sec. 2.3: stand data logged at 100 Hz, not 1000 Hz (F31, McDonald 2021).
- Sec. 2.4: FTIR window "holds" 30 spectra.
- Sec. 3: flag removal "(not for GS190, whose windows all hold fewer than 30 spectra)".
- Sec. 4.1: unmixedness interpolated "in the fuel temperature of each section" (the code); "about ten times below the
  measured values" instead of "detection threshold" (the record is a model/measured CO ratio of 0.107).
- Sec. 4.3: "The flame-zone reactors and the film cells include a heat-loss wall" (the post-flame core cells have none
  in the code); one sentence that the network air carries the logged humidity while the reduction assumes dry air.
- Sec. 5.1: "drift-flagged and short-window cases removed, 62 cases"; the 0.072 slope attributed to the saturating
  exponential; UHC "stays small, with a median of 0.035 g/kg in the matched band" (the 0.03-0.08 range held 30 of 92
  cases).
- Sec. 5.3: "responds only 15 to 25 % as strongly".
- Sec. 5.5: "Sixteen cases near 2 MPa were recorded on three test days at the 589 K level, two Jet A days with
  different facility configuration codes and one GS190 day, and matched to 1 MPa cases from other days." (no 1 MPa
  case on those days; the CONFIG codes have no legend); "configuration code".
- Sec. 5.7: "reproduces the measured levels on the calibration set but not the response"; "screening reference of
  1.26 (the two-mode parameters with the bin switched off)"; "1.49 ..., a value that includes the one 2 MPa case in the
  hot bin".
- Abstract: "apparent" pressure exponent (the T3 bias is one-sided and 0.06-0.11 of 0.57).

## For 13 pages (content-neutral)
About fifteen sentences in Secs. 5.5 to 6 joined or trimmed of connective words (number and citation multisets
checked); Figs. 4 and 6 at 0.9 column width, Fig. 3 at 0.95 text width; the Fig. 3 caption's pointer sentence and the
Table 5 lean-row section pointer dropped.

## Not changed (your call, board rows)
T265 CRITICAL: 2021 "Jet A" days vs McDonald 2021's GS190; T266 hardware statements (probe 0.38 vs 0.89 mm, ARP1256,
slot size, one Coriolis meter per section, film direction, wall temperatures "from heat transfer calculations",
"The film carries no oxygen or carbon"); T261 CONFIG meaning; T251 Murdock vs subcooled; T267-T269 recomputes and
model-description detail (populations 204/207/92/89, era set in Table 4, bin sizing rule, "0.68 CO2 ratio" direction).
