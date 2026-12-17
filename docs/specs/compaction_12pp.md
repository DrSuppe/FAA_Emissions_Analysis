# Compaction spec: the Turbo Expo paper to 12 pages (D42, T174)

Owner: architect (CEO session). Inputs: docs/paper_sections/paper_review_2026-12-16_compaction_r{1,2,4}.md. Source text:
docs/paper_ideal/main.tex @ 433e0cd (1197 lines, 25 pages), frozen copy docs/paper_ideal/main_long_2026-12-16.tex (tag paper-long-25pp-2026-12-16).

## Goal
A 12-page ASME submission (appendices count, references count) that tells one story and stands on its own, plus a supplementary document
that holds everything moved out, so nothing is lost and the journal version has its seed. The user's sentences are compressed, not rewritten;
no new claims; every number in both documents traces to the same source comment.

## The story (what the reader comes away with)
Heating Jet A from 366 to 589 K at matched phi raises EI_NOx by 48-69 % (slope 0.041 +/- 0.007 g/kg/K) along a concave curve that is steep
below about 400 K and flattens above, while CO falls 19 % per 100 K; the fuel's sensible heat supplies at most two fifths of the rise. A
reactor network calibrated on the data puts most NO in the pilot zone and reproduces 31 % of the slope; a near-stoichiometric main-fuel share
raises that to 57 % and reproduces 71 % of the main-only series, but part of the gain comes through a pilot channel the same series shows is
too strong, so the mechanism is consistent with the data, not demonstrated. Differences between the fuels, including the CO ordering, lie
inside the cross-campaign uncertainty.

## Invariants (what every stage must keep in the paper body)
1. The uncertainty budget table (cut to the rows that carry the claims) and the closure-step paragraph (one-sided systematic, dates, metering ruling, O2 as diagnostic: one full statement each).
2. The Jet A slope with its budget, the flattening paragraph with the stable quantities (0.072 g/kg/K, half to 0.7 by 450 K, transition not resolved), the CO fall, the pressure exponent as 0.5-0.6.
3. The hold-out table with its regression column (the "no predictive skill" test must stay checkable).
4. The main-only result WITH its caveats (four points one day, frozen not blind, starts at 427 K, pilot channel appears too strong).
5. The calibration-dependence facts (r_m held after the pilot-only result, the phi cut set after earlier failures, the paired bootstrap holds both models fixed, S_589 not identified, the wall-area slip in one sentence): as a table row block, not prose.
6. The fuel comparison stated as a bound (same-era NOx within 2 %, CO ordering inside the budget), with the fuels-never-shared-a-campaign fact.
7. The abstract <= 200 words; the title unchanged; no internal IDs; "% src:" comments on their own lines; no prose behind a comment.

## Target shape (from r4, adjusted)
Sections and prose word targets: Introduction 550 (three contributions); Experiment 600; Data reduction and uncertainty 700; Reactor network
900 (one shared unmixedness law, film sets CO, Eq. f(T) softplus with its phi = 1 assumption, Jet A mechanism for all fuels, wall-area slip one
sentence); Results 3,050: Jet A response 900, sensible-heat bound 250, fuel type / phi / pilot-only 400, pressure 250, where NO and CO form 450,
hypothesis test 800; Conclusion 300. Total about 6,100 words (budget about 5,800 at 12 pages with 6 figures and 5 tables: trim pilot-only, then
pressure, if over).
Figures (6): comrad (half column), crn (with the bin drawn dashed), knee (top row only), ei_phi, zone_no + main_only as one two-panel figure, pressure_exponent (optional seventh; drop first if over).
Tables (5): fuels (6 rows), matrix, unc_budget (5 rows), holdout (fewer columns, regression column kept), limits merged with alternatives and the calibration-dependence rows.
No appendices in the paper.

## Supplement
docs/paper_ideal/supplement.tex, same template, title "Supplementary Material for GT2027-203162: Data Reduction, Uncertainty, Reactor-Network
Details and Extended Results". S1 data reduction and the closure step in full (film test, cross-era ratios, O2 history); S2 uncertainty budget
in full with the assumed bounds; S3 the network elements and precedent table, the fit grid and objectives, the parameter table, the set
bookkeeping; S4 extended results: slope robustness, the per-day break analysis and the saturating fits, the viscosity test, the lean branch and
lean CO, the pilot-only series, the 478 K fractions, the probe NO2 paragraph, model-vs-measured figure; S5 the sensible-enthalpy derivation;
S6 the pressure-exponent derivation; S7 the alternatives in full. Every moved block keeps its source comments. The paper cites the supplement by
section where a claim's detail lives.

## Stages (each compiles, each is a commit the user can inspect)
Stage 1 (lossless move): create supplement.tex; move the appendices and the r2/r4 move list verbatim; leave one pointer sentence per move.
Stage 2 (repetition): the pilot arithmetic once (next to the zone figure), O2 and metering disclaimers once each, the paraffinic slopes twice,
the "three recovery figures" sentence and the 9 / 16.3 g/kg rises out, the Conclusion's repeats out. Expected: about 17-18 pages.
Stage 3 (figures and tables): merge zone_no + main_only; knee top row only; tables cut to the listed rows; limits + alternatives + dependence as one table.
Stage 4 (prose to targets): compress each section to its word target by shortening the user's sentences and dropping subordinate detail that the
supplement now holds; no new sentences except pointers. Compile; count words per section; iterate until 12 pages.
Stage 5 (consistency): every number in the paper appears identically in the supplement where repeated; abstract <= 200; no undefined refs;
the three placeholders remain visible for the user.

## Acceptance
12 pages or fewer in the ASME template with references; the invariants above present; supplement compiles; a reviewer quorum reads both.

## Open decisions (user)
- T179: does GT2027 accept supplementary material for review? If not, the supplement is still the journal seed; the paper must then carry the
  caveats itself (it does by the invariants).
- Which of pilot-only and pressure to trim first if over budget (default: pilot-only).
