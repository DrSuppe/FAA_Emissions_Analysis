# Integration notes for WP9 (architect, 2026-12-15)
- Base text: docs/paper_ideal/main.tex (535 lines + WP2 mechanical edits), i.e. the user's Overleaf text with two added passages.
- Apply, in this order: reduction_section.md (with its ARCHITECT RULINGS), model_section.md, fuel_table.md (replace Table 2), abstract.md
  (replace the abstract; re-check its CO/NOx numbers against docs/figures/paper/model_meas_counts.md: Stage B gives CO within factor 2 on
  84-100 % of the CAL, hold-out-temperature, HEFA and GS190 sets, NOx 100 % there, pilot-only NOx 56 %, CO 0 %).
- Model skill numbers in the text: CAL has 52 cases (not 57; the five 20 bar cases are the pressure hold-out), H-T 19, H-HEFA 38, H-GS190 19,
  H-PO 16, H-LEAN 43, H-P20 5 (docs/figures/paper/model_meas_counts.md). Replace the old 68-100 % CO and 38 % pilot-only NOx statements.
- The figure docs/paper_ideal/Figures/model_meas.pdf is the rebuilt Stage B one; its sets must match the text.
- Keep the "% src:" comment lines from the addition files under each inserted block.
- Literature (WP6, docs/literature/reviewer_citations_2026-12-14.md and .bib): in the Introduction replace "poorly documented" by the narrower
  statement ("to our knowledge, measured gaseous emissions of paraffinic fuels as a function of fuel temperature at engine pressure have not
  been reported") and cite the engine/rig data that exist (Bulzan 2010 AAFEX, Lobo 2012, Corporan 2011, Undavalli 2022, Griebel 2024) plus
  Lu 2020 (CFD, fuel temperature 350 -> 550 K: NO +48 %, CO -5 %). In the mechanism discussion cite Lyons 1982 and Fric 1993 (unmixedness
  raises NOx below phi 0.7) and, as an analogy only, Mueller/Boehman/Martin 2009 and Siebers/Higgins 2001. Copy the needed .bib entries into
  docs/paper_ideal/references_overleaf.bib (new keys only; existing keys as listed in the .md).
- Per-zone budget (WP7): the paper's "forthcoming per-zone NO budget" is now docs/analysis/reviewer_2026-12-15/zone_no_budget.md; use its
  "Q4 paper sentences" in the model results (after the hold-out skill statement) and add the stacked-bar figure zone_no_budget.png as a
  figure (copy to docs/paper_ideal/Figures/); the phi-slope paragraph (model knee too sharp at the pilot's stoichiometric crossing; missing
  hot-fuel NOx where the pilot is lean) goes into the equivalence-ratio-sweep results subsection. Numbers: F28.
- model_section.md (WP1): 24 blocks anchored to the current main.tex (re-check anchors after any further edit). Rulings: (1) Philo 2023
  flame-position wording: keep "inward toward the inner recirculation zone" only, no upstream/downstream claim, until the paper is checked
  (docs/literature/comrad_library.md says downstream and inward); (2) items marked TO ADD / TO CHECK stay as plain-words placeholders
  "(to be inserted)" in the text, listed at the end of the integration report; (3) S_589 stays "not identified, at most about 0.10" (the
  running profile will refine it); (4) the abstract block 24 is superseded by abstract.md, but carry its model sentence's numbers into the
  abstract if they disagree.
- Knee (WP3, F29): in the Results the fuel-temperature statement becomes "the rise slows above about 450 K" with the two slopes and the day
  bootstrap of the break; one sentence that the fuel is 100-190 K below its saturation range at chamber pressure, so flash boiling does
  not explain the bend; the circuit-inseparability sentence from reduction_section.md block (e) stands (F29 confirms it); the three
  sensible-heat sentences from t115_superheat.md go into the mechanism discussion (the k1 citation stays as "(citation to be inserted)"
  until verified). Note for the model text: the two-mode share f is linear in fuel temperature in the fitted model while the measured
  response saturates; say that a saturating f is the natural refinement, not tested here.
- 2026-12-15, after T122 (appendix cuts) lands: replace every "at most about 0.10" / "<= 0.10" for S_589 by "at most 0.043 at one sigma, with
  the lower side at the box limit" (F32); add one sentence in the mechanism paragraph on the r_m-held refit once its final stage and the
  verifier are in (F32 provisional: kappa_d 4.9e-4 with r_m at 0.082, S_589 interior 0.036-0.040).
- Citations (T130, docs/literature/citations_2026-12-15.md): the Zeldovich "(citation to be inserted)" becomes \cite{zeldovich1946acta, lavoie1970cst, baulch2005jpcrd} with the activation temperature 38,400 K (Baulch 2005); add doi 10.2514/6.1971-123 to fletcherModelNitricOxide1971; copy the two new entries from docs/literature/reviewer_citations_2026-12-14.bib into docs/paper_ideal/references.bib.
- Fuel table (T129, docs/data/fuel_folder_inventory.md): HEFA viscosity at -20 C 3.801 mm2/s (Dixie COA, labels mis-printed; note it), HEFA flash point 55 C
  is calculated (ASTM D7215 from the D86 points), not measured: mark it; Jet A H/C 1.90 and M 158.6 are the NJFCP A2 reference-fuel values
  (Xu et al. 2015, cite) stated as the assumption with the phi sensitivity (< 1 % for +/-0.09); 2026 COA values only where [Medium] or better.
- Heat loss (D38 scoping, docs/specs/heat_loss_proposal.md): one sentence in the model inputs: flame-zone radiation through the windows is lumped
  into the calibrated wall coefficient q (q = 2 means a lumped 200 W/m2K), and the q = 1 and q = 4 sensitivity runs bracket it; an explicit
  window radiation term is left for the journal version.
- Wall area (F34): wherever the text says q = 2 corresponds to about 200 W/m2K, change to: the configured wall areas are 2.54 times smaller than
  the geometric ones (a unit slip found after calibration), so the calibrated q = 2 corresponds to about 79 W/m2K on the real area; only the
  product q x A enters, no result changes; the correction is applied with the heat-loss refinement.
- Next editor pass (after the T127 merge is not needed for this): add the T139 robustness table (t139_slope_robustness.md) to the results
  or Appendix A with the 5-line reading, and replace the lean-end sentence by the T140 paragraph (two-mode recovers a quarter of the
  lean-end rise, hot lean ratio 0.45 -> 0.50; at phi 0.49 the hot ratio goes 0.83 -> 0.96). Numbers: F38.
