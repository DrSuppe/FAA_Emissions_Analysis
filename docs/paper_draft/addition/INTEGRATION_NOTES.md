# Integration notes for WP9 (architect, 2026-12-15)
- Base text: docs/paper_ideal/main.tex (535 lines + WP2 mechanical edits), i.e. the user's Overleaf text with two added passages.
- Apply, in this order: reduction_section.md (with its ARCHITECT RULINGS), model_section.md, fuel_table.md (replace Table 2), abstract.md
  (replace the abstract; re-check its CO/NOx numbers against docs/figures/paper/model_meas_counts.md: Stage B gives CO within factor 2 on
  84-100 % of the CAL, hold-out-temperature, HEFA and GS190 sets, NOx 100 % there, pilot-only NOx 56 %, CO 0 %).
- Model skill numbers in the text: CAL has 52 cases (not 57; the five 20 bar cases are the pressure hold-out), H-T 19, H-HEFA 38, H-GS190 19,
  H-PO 16, H-LEAN 43, H-P20 5 (docs/figures/paper/model_meas_counts.md). Replace the old 68-100 % CO and 38 % pilot-only NOx statements.
- The figure docs/paper_ideal/Figures/model_meas.pdf is the rebuilt Stage B one; its sets must match the text.
- Keep the "% src:" comment lines from the addition files under each inserted block.
