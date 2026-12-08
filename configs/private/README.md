# configs/private/ (git-ignored)

Injector effective areas and discharge coefficients (sponsor data, T4) live here only, never in the repo or the paper.
The model reads `configs/private/injector_acd.yaml` when present; otherwise it uses the sheet-implied pilot air share (0.1362) from `configs/crn_stage_a.yaml`.
