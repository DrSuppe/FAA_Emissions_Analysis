# Findings log (GT2027 paper and the model), with evidence pointers

One entry per thing we learned, in the order it was found. Each entry names the evidence (result folder,
figure, table, or data pointer) so it can be written up later. Status: **quotable** (verified, converged),
**provisional** (true as a mechanism, numbers to be re-run), or **data question** (needs the test team).

| # | Date | Finding | Evidence | Status |
|---|---|---|---|---|
| F1 | 2026-12-07 | The film purge is oxygen-free and fully mixed at the sampling plane. Complete combustion of the metered fuel and air with both metered film streams as N2 predicts the FTIR majors: median measured/predicted CO2 1.000, O2 1.04, H2O 1.02 (Jet A, 96 cases); GS190 1.012 / 1.04. As air the O2 ratio would be 0.56; with no film at the probe the CO2 ratio would be 0.68. The per-case film-N2 fraction beta from CO2 is 1.00 +/- 0.09 (Jet A), 0.96 +/- 0.04 (GS190); HEFA and the unmapped 2026 days give 1.11-1.12, which is the H/C value or the fuel assignment, to settle in U3 with the certificates. The sheet's carbon_balance_pct correlates with beta at -0.96, so the facility reduction already assumes mixed N2 film. H2O has a cluster of condensed-water cases (measured ~1.7-2 % against 4-5 % predicted) that U3 must flag. | `scripts/film_balance_check.py` -> `data/processed/film_balance/{film_balance,summary}.csv`, `docs/figures/film_balance_check.png`; cases.csv @ 6cdf8e2 sheet columns; H/C per fuel from kaysert metadata/FAA_TestMetadata.xlsx Fuels tab (Jet A 1.8995, HEFA 2.1624, GS190 2.1528, legacy script values; unmapped 1.95 [Guess]) | quotable for the N2/mixed conclusion (hypothesis separation is 40-45 % against a few % residual); provisional for beta per fuel until D7/T28 |
