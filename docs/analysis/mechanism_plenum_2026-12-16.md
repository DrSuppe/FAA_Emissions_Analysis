# D41 mechanism plenum, synthesis: how far can the fuel-temperature NOx mechanism be pinned down now? (2026-12-16)

Inputs: specialist notes `mechanism_plenum_2026-12-16_{spray,chemistry,statistics}.md`; findings F43, F47, F49-F52, F55;
`docs/paper_ideal/main.tex` (mechanism paragraph, discussion); `docs/paper_tracking/future_testing.md` X11;
`docs/specs/heat_loss_proposal.md` (areafix). Read-only synthesis, no new computation. Tags are carried over from the notes.

**Bottom line.** With the data in hand the mechanism can be *narrowed*, not determined. Two candidates are already out as sole
causes (sensible heat; pilot-fuel heating), one is weakened (fuel placement by momentum), and the survivors are a main-side,
hot-zone NO source driven by a log-Arrhenius fuel property (viscosity or volatility, indistinguishable by shape). The exhaust
carries a signature never scored against the model (N2O and NO2/NOx falling, CO falling at d ln CO / d ln NOx ~ -0.7 to -1.0),
and scoring every network variant against it is the cheapest decisive step. Atomisation vs volatility needs new data (X11).
The paper's "consistent with, not demonstrated" wording stays; three data-only steps before 12-21 can sharpen it.

## Situation
- Jet A, pilot-and-main, 1 MPa, phi 0.47-0.51: NOx rises 0.041 g/kg/K pooled, concave and flattening; initial slope
  0.072 g/kg/K, two thirds to three quarters of the fitted 366 -> 589 K rise done by ~450-478 K, transition a 400-450 K band,
  no identified plateau (F49, F50, F52) [Medium].
- CO falls at the measured rate in both networks at phi 0.49 (F47a); at the lean end neither network gets CO right (baseline flat,
  two-mode wrong sign, +59 %) (F47b) [Verified: computed].
- GS190 main-only heating with cold pilots reproduces the whole both-heated slope above ~430 K (0.0136 vs 0.0139) (F43) [Medium: one day, n 5].
- Shape is linear in 1/T: excludes responses linear in nu, SMD or p_v, allows any log-Arrhenius lever (F51) [High logic, Medium data].
- N2O falls 0.75 -> 0.57 ppm, NO2/NOx 0.095 -> 0.066 with absolute NO2 up only ~30 % while NOx doubles (F55) [Verified: computed, to harden].

## Complication
- Within a day, fuel temperature is collinear with T_main - T_pilot (r 0.94-0.99), T3 (0.6), film flow (0.8, 0.99 on the 2026-10
  sweeps) and P4 (0.5); only phi and day offsets vary independently (statistics note) [Verified: computed]. Regression attribution
  to circuits or operating variables is therefore not available; the information sits in three single-day contrasts (pilot-only at
  flat T3, GS190 main-only, hot-only pressure pairs).
- No 2 MPa cold case, so the pressure-exponent test that would split pocket NO from post-flame NO (main.tex, pressure section) cannot be run.
- No FTIR case falls on a PLIF/Mie day; no rig time before the draft; the queue is full (a calibration chain takes ~12.5 h) and
  `_rmfix_s589fix` waits behind both LOO chains.
- Fuel comparisons have an MDE of ~50 % of the slope (3 HEFA vs 7 Jet A days) and an era confound (F48) [Medium].

## Candidate mechanisms

Two layers: where the extra NO forms (A-D) and which fuel property drives it (P1-P3). A full statement needs one of each.

| Mechanism | NOx shape | CO | N2O | NO2/NOx | Pressure n (589 vs 366 K) | Fuel contrast | Evidence for / against | Status |
|---|---|---|---|---|---|---|---|---|
| A. Near-stoich main share grows (pockets) | concave only if the share saturates (`e1_shape: saturating`) | lean CO up as built (remainder leaned) | flat/up [Medium, to compute] | falls (hot-zone NO) | falls | none specific | for: main-only 71 % recovery, slope 31 -> 57 %; against: lean CO wrong sign, N2O fall unexplained as built | open, weakened in current form |
| B1. Pilot zone, driven by pilot fuel T | any | - | - | - | - | - | against: main-only series, full slope with pilots cold (F43); pilot-only flat-T3 slope ~1/6-1/3 of pm | out as main cause |
| B2. Main fuel diverted to pilot zone | concave possible | up (5.9 -> 26 g/kg in emulation) [Low] | ? | ? | ? | - | against: measured CO falls | weak, untested |
| C. Residence time / flame position / anchoring (main flame moves into hot pilot products) | concave if position saturates | down | down | down | rises | - | for: CO, N2O, NO2/NOx all fall together [Medium]; needs settings inside literature brackets | open, favoured by exhaust |
| D. Sensible heat only | convex (Zeldovich in T_ad) | down slightly | down slightly | ~flat | unchanged | volatility-neutral | against: +15-29 % bound vs +48-69 % measured; wrong curvature | out as sole cause |
| P1. Atomisation (viscosity, airblast mu-term) | linear in ln nu, i.e. 1/T | down | - | - | transition T fixed with P | HEFA shift ~5-10 K | for: F51 shape; pilot flow number falls with T [Low-Medium] | open |
| P2. Volatility / evaporation | linear in ln p_v, i.e. 1/T; saturates when t_evap << t_res | should saturate with NOx | - | - | transition T moves up with P | HEFA shift ~20-26 K | for: within-day HEFA slope needs ~40 K shift [Low]; against: CO shows no knee (F29) [Low-Medium] | open |
| P3. Placement by momentum/density | linear-convex (1/rho_L) | - | - | flat/up if fuel reaches quenched zones | - | - | against: main dP pure density, +10 %/100 K; curvature wrong [Medium] | weakened |

Artefact check: T3 drift (3-47 K/day) can fake at most ~1/4 of the rise on the worst day, a few percent on the sweep days (statistics E) [Medium].

## Discriminating analyses, ranked by (value for the paper) x (feasibility before 12-21)

### Tier 1: data-only scripts (minutes each, no queue)
1. **Harden the exhaust signature (T181).** Day-offset regressions with day bootstrap for N2O, NO2/NOx, absolute NO2 and
   d ln CO / d ln NOx; subtract ambient N2O (~0.33 ppm [unverified]); check the FTIR N2O detection limit; check that sample-line
   temperatures do not co-vary with T_fuel; repeat on HEFA/GS190. *Decides:* whether N2O and NO2/NOx are quotable observables. If the
   N2O fall is below detection, drop it. Value high (new result, sets every model target), feasibility high.
2. **Pilot-only flat-T3 slope ratio.** HEFA 2025-11-12 (n 9, T3 627-635 K) vs pm same fuel and era, plus the T3-adjusted pooled
   fit (n 38). *Decides:* "pilot share < 1/3" as a second, independent line against B1 [Medium: one day, no day-level sd].
   Value high (it is the only Jet A-independent pilot isolation), feasibility high.
3. **phi x T interaction on the phi-sweep days** (4 cold, 3 hot days, 63 cases). *Decides:* whether the slope depends on
   stoichiometry (F13 hints 0.048 / 0.042 / 0.077 across bands); a slope rising toward lean favours C over A. Resolves ratios to
   20-30 %. Value medium-high, feasibility high.
4. **Curvature test extended to density and momentum** (add 1/rho_L and q^0.5 to `t170_transform_fits.csv`). *Decides:* if they fit
   worse than T with the quadratic term still large, P3 is weakened by data as well as logic. Value medium (one sentence), feasibility very high.
5. **HEFA shift test** (joint Jet A/HEFA/GS190 fit: shared shape, free T-shift and amplitude, day bootstrap). *Decides:* whether
   the shift interval contains 5-10 K (P1), 20-26 K (P2) or neither. Expect an inconclusive interval at 3 days [Medium]; report it
   only as a lean. Value medium, feasibility medium (needs care with phi for GS190).

### Tier 2: forward model evaluations, no fit (minutes to ~1 h on spare workers)
6. **Model NO2/NOx and CO-NO scoring from stored `model_final.csv`** (2026-12-11_stageb, 12-14_e1_rmfix, 12-15_e1_hpo, `_sat` when
   done). No runs at all. *Decides:* which variant hits the joint CO/NO vector at phi 0.49 and at the lean end; a wrong lean sign
   rejects that variant for that regime. Highest value per cost of anything in this list.
7. **Sensible-heat-only forward run** (baseline theta, kappa_d 0, S_589 := S_366; ~10 min). *Decides:* how much of the CO and N2O
   fall is "free"; if it reproduces the CO slope, CO stops discriminating. Confirms D < 48 % with the model, not only the bound.
8. **Zone budget with plane N2O and pathway split** of the 366 -> 589 K increment (baseline, E1 rmfix, phi_D 0.9 and 0.85,
   sensible-only; ~20 evaluations). *Decides:* A in its current form is rejected if model N2O stays flat or rises while measured
   falls ~30 %; gives the promised phi_D sensitivity. A residence-time grid for C (b x flame-zone fraction, ~30-60 min) is the
   natural follow-up only if 6-8 leave C as the sole survivor.

### Tier 3: queued fits (12.5 h each; results only if the queue allows)
- **`_sat`** (running, ETA ~midnight 12-16): saturating share. *Decides* A's shape: rejected if f_max sits at 0.6 or tau_d at a bound;
  compare tau_d with data tau 170 K (96-248). Gate on the restart check before use.
- **`_spilot`** (separate pilot unmixedness, ETA ~noon 12-17 if it follows `_sat`): *Decides* whether the 57 % slope recovery was
  pilot-borne (recovery falls toward 31 %) or main-borne (kappa_d rises, pilot channel shrinks). The one fit that can still change the
  paper's attribution sentence before 12-21.
- **`_rmfix_s589fix`** (A without the S_589 pilot channel): same question as `_spilot` from the other side; behind both LOO chains,
  ETA days [Guess]. Recommend moving it ahead of LOO, else it misses the draft.
- **`areafix`** (both variants, heat-loss area correction): level calibration, not mechanism; the loss barely moves with T_fuel
  (heat_loss_proposal). Does not decide anything here; do not wait for it.

## What cannot be settled without new measurements
- **Atomisation vs volatility (P1 vs P2).** Same 1/T shape, same droplet-lifetime route. Needs viscosity and volatility varied
  independently: X11 (a) a fuel pair with different viscosity at the same volatility at 366/478 K, X11 (b) injector pressure drop at
  constant T_fuel (atomisation moves, volatility does not). The revised design (`future_test_design_2026-12-16.md`) adds the HEFA + SAK
  blends; it should add measured nu(T) and sigma(T) per fuel.
- **Pocket NO (A) vs post-flame NO (C) by pressure.** Needs a cold 2 MPa case (n at 366 K vs 589 K).
- **Placement vs pocket burning.** Needs Mie/PLIF paired with emissions at 366 and 589 K.
- **Pilot share below ~430 K** (the steep part of the curve). Needs circuit-selective heating across 366-450 K (plan Sec. 1.3);
  the main-only first step is confounded.
- **Main-only replicate on Jet A**, instability (100 Hz P4 only), surface tension (not measured).

## Recommendation
Situation: the shape, the circuit contrast and the exhaust signature narrow the field; no existing contrast separates the
property lever. Options: (1) stop at the current paper wording; (2) add the data-only hardening and model scoring, which can
change one or two sentences; (3) wait for the queued fits, of which only `_spilot` can land before 12-21. Repercussions: (1) leaves
the new N2O/NO2 result unused; (3) alone risks the draft. **Recommend (2) plus `_spilot` if it lands.**

The three things to do before the draft:
1. T181 hardening (item 1) together with the pilot-only flat-T3 ratio (item 2): both data-only, both quotable if they hold.
2. Score the stored network outputs against NO2/NOx and the CO-NO vector, and run the sensible-heat-only forward case (items 6, 7).
3. Move `_rmfix_s589fix` ahead of the LOO chains; take `_spilot` into the attribution sentence only after its restart check.

Paragraph the paper can honestly make today (consistent with "consistent with, not demonstrated"; numbers to update after T181):

> The fuel-temperature effect does not come from sensible heat alone: the bound on the adiabatic flame temperature allows a rise of
> 15 to 29 %, the measurement shows 48 to 69 %, and a thermal-NO response would steepen with temperature where the data flatten.
> Heating only the main fuel, with the pilots cold, reproduces the full slope above about 430 K, and heating the pilots alone with
> the main flame off gives a much weaker response, so the extra NO comes from the main side. As the fuel heats, CO and N2O fall and
> the added NOx is almost entirely NO, which points to main fuel burning out more completely and forming NO in hot gas rather than in
> cool mixing layers. The response is linear in the reciprocal fuel temperature, the form shared by viscosity and vapour pressure,
> so the data are consistent with a spray-driven shift of main fuel into hotter, closer-to-stoichiometric burning, but they cannot
> tell atomisation from evaporation, nor near-stoichiometric pockets from a change of flame position. Separating these needs the
> injector pressure drop or the fuel viscosity varied at fixed fuel temperature.

Caveats on the paragraph: the N2O sentence waits for T181 (detection limit, ambient term); the pilot-only clause rests on one flat-T3
day and a different flame (phi 0.29) [Medium]; drop either clause if its check fails.
