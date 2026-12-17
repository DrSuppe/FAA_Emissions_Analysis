# Compaction review, Reviewer 2 (combustion modelling), 2026-12-16

Scope: the reactor-network part of docs/paper_ideal/main.tex (Sec. model, Sec. results_model, Appendices model, lean, pressure, sensible) and the repetitions around it. Line estimates are printed column lines (cl), about 110 cl per ASME page, from the character count of the source with markup, so they run maybe 10-15 % high.

## 1. The result, from the modelling side

A four-parameter reactor network calibrated on Jet A reproduces levels about as well as a two-variable regression, puts about 85 % of the NOx in the pilot (conditional on assumed recirculation inputs), and in its baseline form can only reproduce 31 % of the Jet A fuel-temperature slope, because its lean main bank can never get hot. Adding one temperature-dependent near-stoichiometric main-fuel share raises that to 57 % and reproduces 71 % of the one main-only-heated series, but part of the gain comes through a pilot channel that the same series says is too strong, so the hypothesis survives a test without being demonstrated.

## 2. Keep list (the minimum for an honest, checkable mechanism test)

Network description (about 45 cl, down from roughly 215 cl in Sec. model):
- Fig. crn, caption cut to one line plus a station table moved to the supplement. Draw the near-stoichiometric bin dashed on the same figure (see item 4).
- Pilot/main PSR banks with Gaussian unmixedness, and the fact that ONE S law (S_366, S_589) is shared by every section and fuel. The pilot-channel critique later depends on this, so it cannot leave.
- The recirculation PSR with r_p, r_m, b, and that r_p, b, flame-zone share and a_pilot are assumed and outrank the free parameters for NOx. One sentence with the ranges.
- The nitrogen film with Eq. entrain, the statement that the film sets CO (ten times too low without it), and that full merge at the probe is imposed while e_C is only 0.51/0.33 there.
- Eq. fd with the phi = 1 assumption and that the element is zero below 366 K and in pilot-only mode.
- Chemistry in two sentences: HyChem A2 + Glarborg, prevaporised, all fuels on the Jet A mechanism, so the fuel hold-outs test injector and stoichiometry only.
- Heat loss: q = 2 fixed, and the wall-area unit slip (effective h about 79 instead of 166) in one sentence. A disclosed defect must stay in the paper itself.

Calibration facts (about 25 cl plus Table params):
- 52 Jet A cases, 11 days, only 8 at 589 K; four free parameters; Huber objective with sigma_model = 0.2 as a stated convention.
- Table params, both columns, including "S_589 not identified" and the interim kappa_d profile band.
- Delta chi^2 = 7.1 on the final grid, on the independent-case scale, with the day-bootstrap gain (27 points, 20-40) named as the robust evidence.
- The calibration-dependence list, as a table (item 3).

Hold-out results: Table holdout in full. It is the honesty table: it carries the regression baseline and the two-mode NOx column, and the regression column is what makes "the network adds no predictive skill" checkable. One paragraph of prose (about 20 cl) naming the failures: GS190 CO 1.6x, lean NOx 0.60, 2 MPa NOx 36 % low, pilot-only CO 6.7x.

Zone budget: Fig. zone_no and one paragraph (about 15 cl): 85 % pilot, 10-15 % recirculation, prompt about a quarter, no NNH route, three cases only. The pilot/bin decomposition goes here and only here.

Main-only test: Fig. main_only and one paragraph (about 25 cl): 427-603 K, measured +2.41, baseline 8 %, two-mode 71 % (0.85 in log), frozen not blind, four points on one day with one drift-flagged case, starts in the flat part so it does not size the element below 450 K, and the 1.9x over-strong pilot channel. Cut the full-range 5.50/1.47/3.49 figures and the 366 K day-offset comparison to the supplement.

Sensible-heat bound: the result only (stoichiometric T_ad +12-16 K, 15-19 % thermal NO against 48-69 % measured), 4 cl. Pressure: model n = 0.29 against 0.57 and the instantaneous-mixer cause, 4 cl.

Limits table (Table limits) rows to keep: test days behind the comparison (60 of 89 from two 2026 days); total misfit not significant when grouped by day; S_589 freedom (held at baseline, f = 0.03 and 35 %); lean-end CO response (+59 % against -42 %), merged with the lean-branch CO median row; GS190 CO within a factor of two. Drop the era-share row (supplement) and the paraffinic-slopes row (already in Table unc_budget).

Alternatives (Table alternatives): keep all four, cells cut to one line each. Removing any of them turns "not demonstrated" into rhetoric.

## 3. Move to the supplement, and cut outright

Move (estimated cl saved from the 12-page version):
- Appendix model: extinction-split quadrature, Morris screening detail, multi-start record, Huber/profile normalisation, numerical closure, Table crn_elements: about 140 cl. Keep 3 cl in the body: screening on an earlier network version; the all-starts-agree rule failed and was overridden on the profile; bands are conditional and assume independent cases.
- Appendix sensible (derivation): about 80 cl.
- Appendix pressure (pairing rules, model-exponent argument): about 45 cl.
- Appendix lean (pilot-only CO, detailed-mechanism check): about 16 cl, one sentence stays.
- Case-set bookkeeping in Sec. calibration ("The sets are defined on ...", 33 of 71, the 16 2 MPa cases): about 25 cl.
- Fit-grid versus final-grid objectives (1.124/1.067 versus 1.121/1.053): about 10 cl; quote the final grid only.
- The q-from-pipe-flow derivation beyond the one kept sentence: about 20 cl.
- Lean-branch level means (8.2 to 12.6 g/kg, model 7.0/5.9 and 7.1/7.4) and the phi 0.47-0.51 level means (4.7 versus 4.4): about 30 cl. Keep the slope-change crossing at pilot phi = 1 from Sec. results_phi in 3 cl.
- Lean CO fall with fuel temperature paragraph: about 30 cl; the cost stays in Table limits.
- The r_m-free fit and the 1/2 MPa split of the lean two-mode result: about 15 cl; keep "r_m free gave 64 % but pushed pilot-only NOx to 2.4x, so r_m is held".
- Probe-tip NO2 share paragraph: about 20 cl, one sentence stays (0.07 against 0.08).
- CO slope agreement paragraph: about 12 cl, 2 cl stay with the "not independent" caveat.
- Fig. model_meas: about half a page. Table holdout carries the same information.
- 478 K bullet: the 0.53/0.62/0.70 and 0.66/0.76/0.77 fractions duplicate Sec. results_pm; keep the bias move (-0.15 to -0.07) only. About 10 cl.

Cut outright (repetition, about 90 cl):
- The pilot arithmetic (+4.83 = +2.6 pilot + 2.0 bin; baseline +2.25, 1.7 pilot; gain 2.0 + 0.9 - 0.3) appears in the Introduction, Sec. results_model and the Conclusion. Keep it once, next to Fig. zone_no. Introduction and Conclusion say only "part of the gain is pilot-side, and the main-only series suggests the shared pilot channel is too strong". About 25 cl.
- The O2-sensor disclaimer appears three times in Sec. film plus Appendix closure: one sentence in Sec. film, nothing elsewhere. About 15 cl.
- The metering-step disclaimer appears in Sec. film, the budget paragraph, Sec. results_phi, the Conclusion and the abstract. Let Table unc_budget carry it with one paragraph; elsewhere cite the table. About 25 cl.
- The "three recovery figures" sentence becomes unnecessary once 68 % and the level means move out; keep 57 % (slope) and 71 % (main-only) only.
- The diesel/biodiesel analogy citations (they prove nothing and the text says so): 4 cl.
- The Conclusion's restatement of model limits (last two paragraphs) duplicates the merged table: about 20 cl.

Calibration dependence as a table: merge it into Table limits as one "Limits and calibration dependence" table with columns choice / made after seeing / what it could bias / independent check. Rows: 34 of 89 slope cases are calibration cases; r_m held after the pilot-only result; phi >= 0.42 cut after lean failures; day bootstrap holds both networks fixed; kappa_d band assumes independent cases; S_589 not identified; sigma_model = 0.2 is a convention; screening done on an earlier network; multi-start rule overridden; wall area configured 2.54x too small; no leave-one-day-out test. This absorbs scattered sentences in Sec. inputs, Sec. calibration, Sec. results_model and the Conclusion, and is more checkable than prose.

## 4. Two networks as one table plus one figure

Yes. The two-mode network is the baseline plus one bin, with kappa_d replacing r_m as the free parameter. One figure: Fig. crn with the bin drawn dashed and labelled "two-mode only", Eq. fd beside it. One table: Table params as now, with the final-grid objective and Delta chi^2 added as rows. The results then need Table holdout (both networks already in it) and one two-panel figure* that joins Fig. zone_no and Fig. main_only; both compare baseline and two-mode, so one float saves about a third of a page.

## 5. Page estimate

Today the model part is roughly 9 of 25 pages (text about 1150 cl, nine floats). After this list: about 300 cl of text (1.4 pages) and five floats (Fig. crn, merged results figure*, Table params, Table holdout*, merged limits table, compact alternatives table), about 2.5 pages, so about 4 pages [Medium: column-line estimate, not a compile]. That leaves about 8 pages for front matter, experiment, reduction, the measured results, the Conclusion and references (references alone are about 1.5 pages). The reduction section (about 250 cl plus Table unc_budget) and the slope/flattening section (about 200 cl plus two floats) must shrink by about half for 12 pages to hold. My cuts alone do not get there.

## 6. Three risks of over-cutting

1. Dropping the regression column of Table holdout, or moving it to the supplement. A modeller would then read the hold-outs as predictive skill and, on finding the regression in the supplement, conclude the paper buried its own null result. The column and the one-sentence verdict must stay.
2. Moving the calibration-dependence facts to the supplement: r_m held after seeing pilot-only, the post-hoc phi cut, the overridden multi-start rule, S_589 not identified, and the wall-area slip. Each is minor alone. Hidden together they read as a tuned model. In a table they cost about a third of a page and protect the whole mechanism section.
3. Shortening the main-only paragraph to "71 % against 8 %". Without four points on one day, frozen not blind, the start at 427 K in the flat part, the fact that it cannot separate near-stoichiometric pockets from the other main-side alternatives, and the 1.9x over-strong pilot channel, the 71 % reads as confirmation of the mechanism. A reviewer who checks the supplement will then call the abstract's "not demonstrated" inconsistent with the body. The same applies to the fuel hold-outs if the "Jet A mechanism, fuel-blind element" sentence goes.
