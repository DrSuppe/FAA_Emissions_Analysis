# D40 closure debate, round 2: the case for UNEVEN PROBE SAMPLING (advocate C), 2026-12-16

Role: advocate, argued as strongly as the data allow; section 6 gives the weakest point. Read-only. Inputs: findings F19/F26/F27/F46/F48, `closure_debate_2026-12-16.md` and `_case_analyzer.md` (round 1), `t51_drift_2026-12-11/{film_bias_era,probe_report}.md`, `docs/hardware/{sampling_train,combustor_geometry}.md`, `data/processed/{cases.csv, emissions/2026-12-08_0f94eda/emissions_cases.csv, film_balance/film_balance.csv}`. Arithmetic and case tables were run in `.venv/bin/python` (throwaway scripts in /tmp, not saved). Ratios are measured/predicted unless stated. `ratio` below is phi_cb/phi_metered (= dry carbon ratio, condensation-immune), non-condensing cases only.

Terms: **f_film** = film N2 mass share of the sample (metered: 0.313, set 1 + set 2 over all flows). **k** = f_film in the sample relative to the area-mixed value (k = 1 is the fully mixed sample, the 2022 state per F1). **Dry carbon ratio** = carbon seen as CO2+CO+UHC per carbon metered; it falls with any carbon-free dilution.

## 1. The case in one paragraph
The user's reading of C is the right one, but it must be stated precisely: a five-hole probe (0.015 in = 0.38 mm holes; photos show 0.3-0.4 mm) samples a strip of the channel and weights each hole equally (choked holes). Any change in which regions the holes see changes the sample composition. Two kinds of non-uniformity exist at the plane 11.3 in behind film set 2: the N2 film near the walls (no O2, no carbon) and the core, which is not necessarily uniform in local phi. **Film-only weighting cannot be the whole story** (it moves O2 the wrong way, F26), but **weighting toward the lean/air-rich part of the core** reproduces both observed signs, and it is arithmetically indistinguishable from a metered phi over-read in CO2, O2 and H2O (section 3). So C survives the O2 test that killed the pure-film version, at the price of one more ingredient.

## 2. Mixing arithmetic (film N2 share of the sample)
Model: fuel CH1.9, dry air 0.2095 O2 / 0.7905 N2, film N2 = 0.47 of the air mass (cases.csv median 0.47, std 0.007), complete combustion, mole-basis per mole of air. Sample = core products + k x film N2.
- Film share by mass is 0.313 at k = 1. Required for dry CO2 x0.954: **k = 1.145 at phi 0.3, 0.4 and 0.5 alike** [Verified, computed]. That is f_film 0.313 -> 0.343, **+0.030 absolute, +14.5 % relative** (film_bias_era iii got +0.032 absolute for pure N2; same number).
- Under film-only weighting every non-N2 species scales by the same factor, 0.954: dry CO2, dry O2 and wet H2O (0.955-0.956 at all three phi), CO and NOx in ppm too.
- **Invariant to dilution** (ratios of non-N2 species): CO2/O2, CO2/H2O, CO/CO2, NOx/CO2, and therefore every carbon-balance emission index (EI = species/total carbon, F19 consequence 5). **Not invariant**: any absolute mole fraction or ppm, the carbon closure (-4.6 %), phi_cb, anything referenced to the metered flow.
- Observed 2022 -> 2025-26 (all fuels): CO2 x0.956, O2 x1.048, so **CO2/O2 moved by -8.8 %**. A pure film excess keeps CO2/O2 at exactly 1.000. This is the point where "the film's signature" fails: **F46's rising O2 is not the film's signature.** The film gives O2 x0.954, the observation is 1.048, a gap of 9.4 %. O2 is only added by air-derived oxygen, i.e. a leaner / air-rich sample, a metered phi over-read, or an O2 channel offset (F27).
- Combined film + air-rich weighting: write CO2 = -a - b, O2 = -a + 0.96 b (slope 0.96 at phi 0.5, from section 3). Solving -a - b = -4.6 and -a + 0.96 b = +4.8 gives **a = -0.2 %, b = 4.8 %**. The data want essentially **no film excess** (|a| below about 1 % even if the O2 channel is off by 1.5 points, [Medium], because the O2 channel is the weak one, F27). Corollary: of the two things "uneven sampling" could mean, the film part is bounded to roughly 20 % of the step at most; the air-rich part carries it.

## 3. Air-rich (lean) weighting: the version of C that works
Two zones of equal mass, mean metered phi 0.5, local phi 0.5(1 +/- s). Shift mass weight dw from the rich to the lean zone until dry CO2 = 0.954 [Verified, computed]:

| spread s | zone phi | dw needed | CO2 | O2 | 
|---|---|---|---|---|
| 0.2 | 0.40 / 0.60 | 0.113 | 0.954 | 1.044 |
| 0.3 | 0.35 / 0.65 | 0.075 | 0.954 | 1.044 |
| 0.5 | 0.25 / 0.75 | 0.045 | 0.954 | 1.044 |

Metered phi 4.6 % too high gives CO2 0.955 / O2 1.043 at phi 0.5 (judge's number, reproduced here: 1.018 / 1.028 / 1.043 at phi 0.3 / 0.4 / 0.5). **The two are the same observable**: a sample with an effective phi 4.6 % below the metered one looks identical to a metering error in CO2, O2 and H2O, because lean complete combustion is linear in phi for CO2 and H2O. This also matches round 1's "3.4 % air + 1.2 % N2" admixture, with no free air:N2 ratio: it needs only one parameter (weight), where the admixture needed two.

**One hole is enough.** With five equal-weight holes, removing or choking one hole whose local phi is phi_i moves the sample phi by (phi_mean - phi_i)/4. For -4.6 % (0.5 -> 0.477), **phi_i = 0.59, i.e. a hole that sees gas 18 % richer than the mean**. In film terms: removing one hole shifts f_film by (0.313 - f_i)/4, which gives +0.030 for f_i = 0.19. Both needs are modest contrasts, not exotic ones. [Medium: five-equal-holes model; real weights depend on local pressure and temperature, see 4.5]

## 4. Did hardware change between campaigns (sheet, docs)?
| item | 2020-22 | 2025-26 | source |
|---|---|---|---|
| film venturis fc1 / fc2 | 0.440 / 0.295 in | same | cases.csv, std 0 in each era |
| film set1 : set2 mass flow | 2.24 | 2.23 | medians of mdot_film_kg_s / _down_ |
| film/air mass | 0.4775 (sd 0.008) | 0.4707 (sd 0.007) | cases.csv |
| f_film at plane | 0.317 | 0.313 | cases.csv |
| emission (sample) venturi vn_em | 0.009 (2021), 0.021 and 0.017 in (2022) | 0.017 | cases.csv |
| probe position | 19.91 in from injector, nominal | no record | sampling_train.md, combustor_geometry.md |
| hole count / diameter | five holes, diameter nobody recorded | photos 2026-12-14: four visible open pinholes, 0.3-0.4 mm, deposit patch, no erosion | probe_report.md, film_bias_era iv |
| notes column | empty for all days | empty | cases.csv |

**The film flow did not change** (venturis fixed, ratio fixed to 1 %), so a bias from film flow itself is excluded. **Probe position and hole count are unrecorded**, not shown constant. Nothing in the sheet or in docs/ dates a probe removal, replacement or cleaning [Verified absence]. The photos show four holes where the sampling_train description says five: either one hole is hidden by the deposit or one is blocked. That is the single most interesting fact for C, and it cannot be dated.
**The sample draw rate does not matter**: the sample venturi changed 0.009 -> 0.021 -> 0.017 in (a 5x spread in throat area) with no systematic effect on the closure ratio: 2022-06-28..08-16 at 0.021 give 1.007-1.024, 2022-07-06 and 08-17 at 0.017 give 1.018 and 1.007, 2021 at 0.009 gives 0.98-1.04 (config 2, noisy) [Verified, computed from daily medians]. So an isokinetic-type draw-rate bias is not seen.
A caution on probe coverage: the photographed piece is about 1 in long with 0.3 in hole spacing, so the holes span roughly 0.9 in of a channel 2.93 in high [Medium: photo reading from the rulers]. The rake samples a strip, not wall to wall, so it is sensitive to how the profile sits in that strip.

## 5. Discriminating tests already possible in the data
All on non-condensing cases, day medians, `.venv` computations, 2026-12-16.

**5.1 Pilot-only vs pilot+main at matched phi (corrects a round-1 argument).** Round 1 (judge §0.5) compared pilot-only (phi about 0.3) with P+M (phi about 0.5) and read the partial recovery as against main-fuel-only. phi differs by 0.2 there, and the ratio itself depends on phi in 2025-26 (slope -0.10 +/- 0.01 per unit phi in 2026, -0.09 +/- 0.03 in 2025; opposite sign, +0.06 +/- 0.02, in 2022). At matched phi (<= 0.43), 2025-26, all fuels: **pilot-only 0.974 (n 18) vs P+M 0.973 (n 6)**, i.e. no recovery; at phi 0.43-0.48 P+M is 0.970 (n 6); at phi 0.5 it is 0.962 (n 99). 2022 P+M at the same phi is 1.015-1.020. So the deficit is **-4.1 % at phi <= 0.43, -4.9 % at 0.43-0.48, -5.7 % at 0.5 [small n, Medium-Low]**. Consequences: the pilot-only "recovery" is mostly the phi trend, which weakens the case against a main-coriolis error less than round 1 thought (it still predicts full recovery, which is not seen), and it shows the step does not depend on whether the main flame is lit. For C that is **neutral-to-unfavourable** (section 6.2).
**5.2 phi dependence.** A film or air-rich weighting that is fixed in the geometry scales every species by one factor (film-only) or tracks phi (lean zone), and a metering error gives CO2 x0.955 at every phi: none of them predicts a strong phi slope, and none is seen (4 % to 6 %, within the Medium-Low n). The user's "scales with the film-to-core concentration contrast" test does not separate C from metering for CO2 because the film fraction is the same at all phi (f_film sd 0.0016-0.0036 inside a campaign, mass fraction fixed by design). The only phi-sensitive discriminator is O2 (metering and lean weighting: O2 step grows with phi, +1.8 / +2.8 / +4.3 % at 0.3 / 0.4 / 0.5; film excess: -4.6 % at all phi). Observed O2 step vs 2022 at low phi (pilot-only o2r 1.028-1.052 vs 1.038) is about 0 to +1.3 %, and +6.9 % at phi 0.5 (Jet A 2026): **consistent with the rising metering/lean signature and not with film excess** [Medium-Low; O2 channel reliability F27]. This is the best data-side evidence that the O2 growth is air-derived, and it is neutral between A/B/C-lean.
**5.3 film flow as a lever.** f_film varies by only 0.2-0.4 % of its value inside a campaign, so the predicted CO2 slope (about -1.5 per unit f_film) is below the noise: slopes -0.56 +/- 0.66 (2026), +3.3 +/- 1.7 (2025), -2.5 +/- 1.3 (2021). No leverage; a film-flow step in January is the real test.
**5.4 timing.** Step on 2025-09-30 with flat days after (F26). A hole blocked or a probe refitted is a jump; erosion or deposit build-up is a creep. The photos (deposit, no erosion) fit a one-off block. Within 2025-26 the creep is about -1 %/yr (F19), which also fits slow deposit growth over the holes. Not a discriminator.

## 6. Weakest points (my own list, most damaging first)
1. **The 2022 mean check cuts against large contrast.** The film-mix check was 1.000 +/- 0.02 in 2020-22 (F1/F26): the same probe saw the area-mixed composition to 2 %. For C to give -4.6 % afterwards, the profile at the strip must have changed (hole blocked, probe moved or refitted), and no record shows any such event. Everything C needs is an undocumented hardware change; metering needs one too, but only C leaves a physical object (the probe) that can still be inspected for it, and the inspection shows open holes and no erosion.
2. **A matched-phi pilot-only vs P+M deficit of exactly the same size (0.974 vs 0.973) is a coincidence under C.** The pilot-only and the pilot+main flames fill the exit with very different profiles; a profile-dependent sampling bias should differ between them. Equal deficits point to a cause that does not care about the flame: a metered flow, a DAQ constant, or an analyzer span (A, or round-1 C/D). Film geometry is flame-independent but its excess has the wrong O2 sign (a = -0.2 % above).
3. **The O2 test removes the film half of C** (section 2). What remains, "lean-region weighting", is not a prediction but an equivalence: in CO2, O2 and H2O it is the metering error. So C is not falsified by any data I have, but it also has no data that favours it over A/B: it wins only if the hardware-change prior is higher than for a transducer or a constant.
4. 2020-21 CO2 day swings of +/-3.5 % with O2 flat (round 1 fact g): lean weighting moves CO2 and O2 in opposite directions, film excess moves them together, so neither explains CO2-only swings.
5. Photos: four open holes, no erosion, deposit "upper hole least distinct": consistent with one hole degraded, but the dating is unknown, and the sampling_train description (five holes) is the user's recollection, not a drawing.

## 7. Confidence
| claim | tag |
|---|---|
| film excess k = 1.145 (+0.030 in f_film) reproduces -4.6 % CO2, and moves O2, H2O by the same -4.6 % | [Verified, computed] |
| film excess is at most about 20 % of the step (a = -0.2 %) | [Medium; rests on O2 channel, F27] |
| lean-weighting 0.954 / 1.044 equals the metering signature in CO2, O2, H2O | [Verified, computed] |
| one hole 18 % richer than the mean, removed, gives -4.6 % | [Medium; equal-weight five-hole model] |
| film flow, film venturis, sample venturi unchanged or irrelevant | [Verified, sheet] |
| probe position and hole count unchanged | [Guess]: no record either way |
| matched-phi pilot-only = P+M (0.974 vs 0.973) | [Medium-Low, n 18 vs 6] |
| C (any form) as sole cause | [Low-Medium], about 15-20 % of the posterior, next to round 1's 20 % for a probe-body in-leak; the two are the same family (probe-side physical change) |

## 8. January rig test (traverse or hole-by-hole) and what each outcome decides
Order is by cost and by how much each decides. Predictions: A/B = metering, C = sampling.
1. **Before the rig (bench, hours).** Measure each of the five holes with pin gauges; photograph the face; blow each hole separately at a fixed pressure and log flow (hole-to-hole conductance, a plugged or half-plugged hole shows as a conductance ratio); pressure-decay of the body at about 10 bar (round 1). C predicts unequal conductances; A/B predict five equal holes.
2. **Hole-by-hole sampling.** Valve each tube (they are five separate 1/8 in tubes, ~1.2 m, sampling_train.md) so one hole feeds the FTIR at a time, at 3 phi (0.3 pilot-only, 0.4, 0.5 P+M), 2 repeats. Reading: the spread of CO2, O2, H2O across the five holes. A spread above the repeat noise (sd about 0.005 in ratio) means C is live; the equal-weight mean of the five must still give about 0.96 against 1.018. If all five agree to 1-2 % at 0.96, sampling is cleared and the whole step sits in the metered flows or the analyzer. Also log per-hole line pressure (conductance).
3. **Traverse.** The probe at 3-5 positions across the 2.93 in height and across the 3.91 in width (or the strip rotated 90 deg), then one run at the old nominal 19.91 in and one at +/- 2 in downstream. Reading: CO2 and O2 profile and the closure of the area-weighted mean to the metered value. A profile that gives CO2 m/p near 1.02 at some position and 0.93 at the wall strip says C; a flat 0.96 at every position says metering.
3b. **Film lever.** Repeat one setpoint at film x0.5, x1.0, x1.5 (the film venturis are fixed, change the supply pressure). C-film predicts CO2 and O2 fall together with film (both by 1.5 per unit f_film); a metering error stays at 0.96 in CO2 and does not move.
4. **Metering cross-check in the same session** (shared with the other cases): span bottle through the probe tip (7.99 % O2, 6.03 % CO2 type) and a gravimetric fuel check, so that a clean traverse is not left standing as "no cause found".
5. **Record**: probe serial, hole count, insertion depth, rotation, deposit state on every run (notes column of the sheet), because the lack of these records is the reason this debate exists.

Decision table:
| result | verdict |
|---|---|
| hole spread >= 3 % or traverse closes to 1.0 only at some positions | C (record which hole, which region); metering error not excluded but not needed |
| five holes agree, flat profile, film lever has no effect, bottle through the probe reads right | metering (A/B), and the carbon-balance EIs are untouched |
| holes agree, bottle through the probe reads wrong by 4-5 % | analyzer path (round-1 case) |

## 9. Handover note for the judge
- Add to the round-1 scorecard: pilot-only vs P+M must be compared at matched phi (0.974 vs 0.973, n small); the judge's §0.5 partly mixes a phi trend with a flame difference.
- C's strongest form is not film N2 but air-rich weighting; film-only is dead on O2 (a = -0.2 %).
- The decisive January measurement is hole-by-hole plus a film lever; the bench step (conductance of the five holes) is free and should come first.
