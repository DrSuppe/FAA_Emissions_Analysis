# Four-reviewer read of the draft (Overleaf main.tex @ cda6b1b, 2026-12-14): synthesis

Reviews: r1 experimental (Sonnet), r2 modeling (Opus), r3 editor/fuels (Sonnet), r4 insight (Opus), all in this folder. They read the live
text, which still describes the pre-Stage-B model (8 % of the NOx fuel-temperature slope, [U6]/[U7]/[T42] placeholders), so part of what
they ask for already exists in the analysis repo and only has to reach the paper.

## Verdicts
| | Turbo Expo | Straight to journal |
|---|---|---|
| r1 experimental | major revision | no: data-reduction memo plus a model that misses the main claim |
| r2 modeling | major revision (experimental half alone would pass) | no: needs flow inputs from PIV/CFD, model-error term, leave-one-day-out, per-zone NO budget, paraffinic surrogate |
| r3 editor/fuels | major revision | would not send to review; ~35 % writing, 35 % analysis, 30 % new experiments |
| r4 insight | minor revision IF placeholders filled and the slope shown within test day | no: needs a test of the mechanism, which the network cannot give |

Consensus: the data set and the reduction are the paper's strength (262 cases, film-aware carbon balance, metered-vs-carbon-balance probe
check, matched-pair pressure exponents). The weakness is that the paper neither explains its headline effect nor states its uncertainty at
the test-day level, and the model section as written argues against the paper.

## Must-fix for the conference draft (ranked; "have" = already answered in the analysis repo)
1. Fuel-temperature NOx slope with a day-level uncertainty (r1, r4). **Have:** F25 day bootstrap, Jet A 12 days; per-era slopes; the knee question (below) is new.
2. Model section rewritten for the model that exists (r1, r2, r4): Stage B (levels, CO, lean branch; 31 % of the slope) quoted, E1 as the
   mechanism result with kappa_d = (5.7 +/- 1.8)e-4 per K, the paired day-bootstrap gain (+35 points, 95 % CI 26-48) and its cost (r_m, pilot-only 2.4x). **Have:** F18, F23, F25, D36 = A. The draft must *state* the mechanism (r2, r4: it currently declines to attribute the rise).
3. Fill or cut [U6]/[U7]/[T42] (all four). **Have:** calibration numbers in F18/F25; sampling-train numbers in docs/hardware/sampling_train.md (partly still open with the user).
4. Model-vs-measurement figure vs text (r2, r4): legend counts 77/27/44/28 vs text 57/19/38/19, points beyond the factor-2 lines, lean cases
   possibly plotted as hold-outs. Regenerate the figure from the Stage B run and make the counts match (T116).
5. Profile band statement "within one unit of the minimum" (r2): wrong for a mean objective. **Have:** D35 (delta chi2 = 1 = delta J 1/(2 N)).
6. Film mixing and the O2 channel (r1, r3): assumptions and the sensor facts. **Have:** proposed text in docs/paper_ideal/main.tex (2026-12-14), F27.
7. Closure drift (r1, r4): report per era with the +/-3 % phi systematic and say what is known (F19, F24, F26 downgraded, F27). Within-day slopes
   (r4) answer the "era confound" objection: E1 59 % vs Stage B 27 % within day (F25).
8. Fuel properties (r3): Table 2 holds provisional H/C, M, LHV only; add aromatics, distillation, density from the COAs (docs/data/fuel_purchases.md
   has the 2024/2025 Jet A COAs); HEFA and GS190 certificates are still open with the user (T5 history).
9. Abstract 370-450 words against the 200-word template limit (r1, r3, r4); the abstract's "pressure exponent rises with phi" is not supported
   by the pairs (0.29 +/- 0.68) (r1).
10. Mechanics: duplicated "Combustor" subsection under Diagnostics, one sentence repeated verbatim, "High- Pressure" title break, film set 2
    at 219 mm in Table 1 vs "8.61 in" in the model text, keywords list soot/LII, conclusion "every bound is parametric, not structural" vs the
    body calling the pilot-only CO excess structural, empty Acknowledgments, schematic figure not referenced (r3, r4).

## Insights the reviewers added (new to us)
- **The response may be a knee, not a line** (r4): Jet A NOx at phi 0.5 rises steeply to ~480 K and flattens; HEFA at 589 K sits below its 478 K
  line. Flash boiling at the fuel's saturation temperature at chamber pressure would give exactly that, and lighter paraffinic cuts would reach it
  earlier, which fits their smaller slopes. **Test with data in hand:** plot NOx against fuel superheat (T_fuel - T_sat(P4)) per fuel and see
  whether the three fuels collapse (T115). This is also an alternative to E1 that the paper must mention.
- **Heat only the main circuit, pilot cold, then the reverse** (r2, r4): the rig meters and heats each circuit separately; half a day of tests
  would settle where the NOx rise lives. Regress NOx on pilot and main circuit temperatures separately with the existing data first (T115).
- **Sensible-heat arithmetic belongs in the paper** (r1, r4): +15-30 K of flame temperature gives +15-20 % NO; measured +67-100 %; so thermal NO
  from the fuel's enthalpy explains a fifth at most. We have this reasoning in the findings; it is not in the draft.
- **Combustion dynamics as a covariate** (r4): Hodge 2025 found fuel heating suppresses an instability on this injector; if cold cases oscillate
  and hot ones do not, NOx shifts for that reason alone. The pressure-fluctuation amplitude per case exists in the TDMS.
- **The main zone cannot reach stoichiometric in the network** (r2): with the pilot at phi ~1.08 and the main at ~0.40 and S <= 0.5 over three
  nodes, the richest main bin is ~0.75. That is the structural reason Stage B misses the slope and probably the pressure exponent; E1 is the
  minimal fix, and a smoother mixing distribution (8-12 nodes) is the journal-level one (T44 quench mixer family).
- **Results to pull forward** (r4): CO is set by the cold nitrogen film (limits transfer to an engine); HEFA emits more CO than Jet A (against
  the usual SAF story); pilot-only NO2/NOx 0.35 vs 0.08 with the main on, unexplained.

## Journal path (what the four agree on)
Split data and model into two papers (already the plan, D-history). The data paper needs: a day-blocked fuel-temperature design with the
circuits heated separately, a sampling-line test and probe traverse, an independent O2 or second analyzer, a full uncertainty budget, fuel
certificates for all three fuels, and the closure drift settled. The model paper needs: recirculation inputs from the PIV/CFD, an explicit
model-error term, leave-one-day-out validation, a per-zone NO budget by pathway, a paraffinic surrogate, and a competing network layout on the
same objective.

## Decisions for the user
- Which of items 1-10 go into the 12-21 draft; my proposal: all of 1-7, 9, 10 (they are writing from existing results), 8 as far as the COAs reach.
- Whether to run T115 now (data in hand, a day of analysis) and whether the main-only heating test is feasible before the final paper (2027-03).
