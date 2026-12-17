# D41 mechanism plenum, specialist 2: NOx chemistry and reactor-network tests (2026-12-16)

Question: with the data in hand (no optical diagnostics, no new rig time), which model runs and exhaust checks
discriminate between (i) a near-stoichiometric main-fuel share growing with T_fuel, (ii) NO formation shifting
into the pilot zone, (iii) a residence-time / flame-position change, (iv) sensible heat only.
Read-only analysis; no fits started. One new data computation (section 1, inline script on
`emissions_cases.csv` + `cases.csv`, Jet A, pilot_and_main, p4 < 12 bar).

**Bottom line.** The exhaust already carries a signature the model has never been scored against: as the fuel
heats, NO roughly doubles, CO falls, **FTIR N2O falls** (0.75 -> 0.57 ppm at phi 0.47-0.51, 1.15 -> 0.86 ppm lean)
and absolute NO2 barely moves, so NO2/NOx falls. Read together [Medium], this says heating makes the *lean main gas
burn out better* (less cool, partially burnt gas: CO and N2O down) while extra NO comes from a hot zone. The
two-mode element as implemented does the opposite to the lean remainder (it leans it out: lean CO +59 %), so the
cheapest decisive test is to compute N2O and the CO/NO joint response for every network variant, starting from
outputs already on disk. Hypothesis (iv) is already out as the sole cause (magnitude, Appendix sensible bound, and
shape: Zeldovich is convex in T_ad, the data are concave). (ii) in its "pilot fuel temperature" form is out on the
GS190 main-only series (F43); only a "main fuel feeds the pilot zone" variant survives and has a CO cost to check.

## 1. Exhaust signature (new computation, [Verified: computed today], interpretation tagged)

Jet A, pilot_and_main, 1 MPa, phi 0.47-0.51 (92 cases), bin means:

| T_fuel bin [K] | n | EI NOx | NO2/NOx | N2O [ppm] | N2O/NOx | NH3 [ppm] | EI CO |
|---|---|---|---|---|---|---|---|
| 290-340 | 17 | 11.0 | 0.095 | 0.75 | 0.0051 | 0.06 | 3.55 |
| 340-390 | 26 | 14.2 | 0.083 | 0.71 | 0.0038 | 0.04 | 3.35 |
| 390-440 | 20 | 17.1 | 0.074 | 0.64 | 0.0027 | 0.02 | 2.62 |
| 440-500 | 17 | 19.4 | 0.071 | 0.61 | 0.0023 | -0.01 | 2.39 |
| 500-560 | 7 | 20.8 | 0.069 | 0.58 | 0.0020 | -0.01 | 2.20 |
| 560-620 | 5 | 21.1 | 0.066 | 0.57 | 0.0021 | 0.21 | 2.09 |

Within-day slopes per 100 K (days with > 100 K span and >= 5 cases):

| day | n | d(NO2/NOx) | d ln NOx | d ln CO | d ln N2O | d ln CO / d ln NOx |
|---|---|---|---|---|---|---|
| 2025-10-22 | 7 | -0.019 | +0.37 | -0.35 | -0.19 | -0.97 |
| 2025-10-29 | 6 | +0.009 | +0.03 | +0.03 | -0.01 | (no response that day) |
| 2026-10-15 | 27 | -0.016 | +0.37 | -0.27 | -0.15 | -0.74 |
| 2026-10-22 | 34 | -0.011 | +0.26 | -0.18 | -0.10 | -0.70 |

Lean (phi < 0.42): 330-420 K (8) vs 540-620 K (12): NO2/NOx 0.254 -> 0.246, N2O 1.15 -> 0.86 ppm, CO 26.6 -> 15.2 g/kg.

Reading and caveats:
- Absolute NO2 (ratio x NOx) rises only ~30 % while NOx doubles [Verified: arithmetic on the bin means]: the added
  NOx is almost all NO, made in hot gas and not converted on the way (consistent with any hot-zone source; it
  weakly disfavours a source in cool mixing layers) [Medium]. NO2 is changed in the sampling line, which the model
  does not represent (F30), so the trend, not the level, is the observable [Medium].
- N2O falls with heating at both phi levels and on 3 of 4 days (the fourth shows no NOx response either)
  [Verified: computed]. Ambient air carries about 0.33 ppm N2O [High, recalled, unverified: NOAA global mean],
  so the combustor excess is ~0.25-0.4 ppm and falls by roughly 30-45 % [Medium]; the FTIR N2O detection limit
  and the ambient term must be checked before quoting [Guess on the limit]. N2O is stable in a heated line, so it
  is a cleaner pathway observable than NO2 [High, recalled].
- N2O is formed mainly in lean, moderate-temperature reaction zones (N2 + O + M) and destroyed by H and O at high
  temperature [High, recalled, unverified: Glarborg et al. 2018, PECS 67, doi:10.1016/j.pecs.2018.01.002, N2O
  section]. A fall together with CO points to less cool/partially burnt lean main gas, not more [Medium].
- The joint sensitivity d ln CO / d ln NOx ~ -0.7 to -1.0 is a single target vector every variant must hit at
  phi 0.49, and at the lean end where NOx x1.5 and CO -42 % (paper Sec. lean).

## 2. What each hypothesis implies (pathway, exhaust, rejection)

Network pathway split today (zone_no_budget.md, pilot zone): thermal 0.79-0.84, prompt 0.21-0.40 (falls with
T_fuel as the rich pilot node leans out), N2O route a net sink (-0.08 to -0.14), reburn -0.05 to -0.08; R and
post-flame almost purely thermal; lean main bins fix N only via N2O (0.03-0.05 of exit NO) [Verified: file].
The skeletal mechanism has no NNH route, so NNH cannot be resolved; NNH matters most in short-residence,
near-stoichiometric flame fronts [Medium, recalled: Bozzelli and Dean 1995, Int J Chem Kinet 27, unverified].

| | Parameterisation (existing code) | Increment pathway expected | Exhaust signature expected | Observable it must reproduce | Rejected if |
|---|---|---|---|---|---|
| (i) near-stoich main share | f = kappa_d softplus(T_fm - 366 K) (linear) or f_max(1 - exp(-sp/tau_d)) (`e1_shape: saturating`); phi_D 1.0 (`stoich_main.phi_d`) | thermal + prompt in bin D (2450 K, 0.4 ms); missing NNH biases f upward [Medium] | NO up; remainder leaned -> lean CO up (+59 % as run), N2O flat/up [Medium, to compute]; n falls (stoich PSR n 0.14-0.17, spec 2.3) | concave shape (needs action below 366 K), main-only 71 %, CO -42 % lean, N2O fall, n 0.5-0.6 | no variant gives lean CO and N2O falling with the NOx rise; f(589) > 0.6; phi_D 0.85-0.9 needs f beyond 0.6 |
| (ii) pilot-zone shift | (a) `pilot_unmixedness: separate` (S_pilot, queued); (b) main fuel diverted into pilot banks via `a_pilot` override as a function of T_fm (spec 2.3 emulation) | pilot thermal up, prompt down (rich node leans) | (a) needs pilot fuel temperature as driver; (b) CO rose 5.9 -> 26 g/kg in the 2.3 emulation [Low: bistable bins, D21 theta] | main-only series: full slope with pilot cold (F43) | (a) already contradicted by F43 [Verified]; (b) if CO rises or n drops |
| (iii) residence time / flame position | per-level overrides of `r_back_main` (b), `flame_zone_fraction_of_window`, `flame_zone_split` at 589 K vs 366 K (T86-style); r_m only within Philo 2023 limits (IRZ size insensitive, spec 2.1) | thermal, linear in tau (R and post-flame), N2O destroyed | NO up, CO down, N2O down, NO2/NOx down, n up [Medium] | joint CO/NO vector, lean CO fall, n 0.5-0.6 | needed b / flame-zone values outside literature brackets, or NOx rise only via r_m (contradicts Philo) |
| (iv) sensible heat only | baseline theta, kappa_d = 0, S_589 := S_366 (S frozen) | thermal, exp(-T_a/T_ad) | NO +15-29 % (Appendix bound), CO down, N2O slightly down | measured +48-69 % | already rejected as sole cause (Appendix) [Verified: paper]; shape: convex, data concave (F50/F51) [High on logic] |

## 3. Ranked runs and checks (cheapest first)

Runtimes: a full calibration chain took 12.5 h (hpo: 22:50 12-15 -> 11:19 12-16) [Verified: queue.log]. Forward
cost about 4-6 s per case per worker, x1.5 for panels (spec sec. 8) [Medium], so ~90 matched-band cases on 8
workers is a few minutes [Guess from that rate]. Scripts to adapt: `docs/analysis/reviewer_2026-12-15/zone_budget_runs.py`
(per-zone, pathways), `t148_pilot_channel.py` and `t145_runs.py` (counterfactual T_fuel per circuit).

| # | Test | Change needed | Cost | Discriminates | Reject / support rule |
|---|---|---|---|---|---|
| 1 | N2O / NO2 / CO-NO table hardened: day-offset regression with day bootstrap, ambient N2O subtracted, FTIR detection limit checked, HEFA/GS190 repeated | script only | minutes | all (sets the targets) | if the N2O fall is below the detection limit, drop N2O as observable |
| 2 | Model NO2/NOx and d ln CO / d ln NOx from `model_final.csv` of 2026-12-11_stageb, 2026-12-14_stageb_e1_rmfix, 2026-12-15_stageb_e1_hpo (and _sat when done) on the matched band and lean set | none (X_NO, X_NO2, CO stored) | minutes, no runs | (i) vs baseline | a variant whose CO/NO vector has the wrong sign at the lean end is rejected for that regime |
| 3 | Sensible-heat-only run (iv): baseline theta, kappa_d 0, S_589 := S_366 | `fixed: {S_589: <S_366>}` in a copy of calibration_stageb.yaml or a theta override in zone_budget_runs.py | ~10 min (matched band + lean + 3 budget cases) | (iv); also tells how much of the CO and N2O fall is free | if it reproduces the CO slope, CO stops discriminating; NOx rise < 48 % confirms (iv) is not sole |
| 4 | Plane N2O and the pathway split of the 366 -> 589 K increment for baseline, E1 rmfix, E1 phi_D 0.9 and 0.85 (spec 2.4 promised sensitivity, not yet run), sensible-only | extend zone_budget_runs.py to write X_N2O at the plane and increment fixation per pathway; `stoich_main.phi_d` in the crn yaml | ~20 evaluations, ~15 min | (i) vs (iii)/(iv) via N2O; NNH gap | (i) rejected in current form if plane N2O rises or stays flat with heating while measured falls ~30 % |
| 5 | Lean-end CO decomposition of the two-mode network (35 cases at 1 MPa): which zone makes the +59 %; then f scaled by phi_main/phi_ref | zone CO budget (script); 5-line change in `network.stoich_fraction` for the phi scaling | ~10 min forward | (i) | if no form of f gives lean CO falling, the pocket share cannot carry the CO fall: CO needs (iii)/(iv) |
| 6 | (iii) per-level grid at 589 K with kappa_d 0: b in {0.5, 0.7, 0.9}, flame_zone_fraction_of_window {0.4, 0.6, 0.8}; score NOx rise, CO, lean CO, N2O, and n from the 2 MPa pair 63/49 | crn yaml copies (config only) | ~9 variants x ~15 cases, ~30-60 min [Guess] | (iii) vs (i) | (iii) survives only if one setting inside the literature brackets hits the NOx rise and the CO/N2O falls; n must move up |
| 7 | Shape: E1 with `stoich_main.t_ref_k` 300 K, kappa_d rescaled to keep f(589 K), forward on the sweep days 2026-10-15/10-22 including the 17 cases below 340 K | config only | minutes | (i) shape | if the initial slope 0.072 g/kg/K (F50) is still missed, the 366 K threshold is not the issue |
| 8 | (ii-b) main fuel into the pilot zone: a_pilot override rising with T_fm on the GS190 main-only series (pilots cold), fraction needed for +2.41 g/kg, CO response | per-case a_pilot override in t148_pilot_channel.py | ~10 min | (ii) vs (i) | rejected if CO rises (2.3 emulation suggests it does [Low]) |
| 9 | Queued fit `_sat` (running since 11:19 12-16, ETA ~midnight 12-16) | none | 12.5 h | (i) shape | reject saturating (i) if f_max at 0.6 or tau_d at a bound; compare tau_d with data tau 170 K (96-248) |
| 10 | Queued fit `_spilot` (ETA ~noon 12-17 if it follows _sat) | none | 12.5 h | (ii) vs (i) | if Jet A slope recovery falls toward 31 % with S_pilot free, the 57 % was pilot-borne; if kappa_d rises and the pilot channel shrinks, (i) gains |
| 11 | Queued fit `_rmfix_s589fix` | none, but **it waits for "queue_d39: all done", i.e. behind both LOO chains** | 12.5 h + LOO time [Guess: days] | (i) without the S_589 pilot channel | recommend moving it ahead of LOO (LOO tests calibration robustness, not mechanism), else it may miss the 2026-12-21 draft |
| 12 | NNH: rerun the three budget cases with a nitrogen mechanism that includes NNH, if one is in `mechanisms/` | mechanism swap in the crn yaml | forward only, slower per case [Guess] | size of the missing route in bin D and pilot | if NNH adds > 10 % in bin D, kappa_d is biased high [Medium] |

Not runnable without new code and a fit (journal): D-bin products fed into the main reactants (staged pocket,
would let (i) lower lean CO), and the E5 quench mixer (spec 2.3), which is where n 0.5-0.6 and the NO2 split live.
A pressure-exponent trend with T_fuel would split (i) (n falls) from (iii) (n rises), but the 2 MPa data are hot
only (paper, lean branch), so it is a model prediction, not a test, unless a cold 2 MPa case exists [Guess: check
the case list].

## 4. Exhaust observables to check (summary)
1. N2O ppm and N2O/NOx vs T_fuel (falls ~25 % at phi 0.49, ~25 % lean) [Verified: computed]: the new pathway observable.
2. NO2/NOx falling, absolute NO2 nearly flat: added NOx is NO from a hot zone [Medium].
3. d ln CO / d ln NOx ~ -0.7 to -1.0 per day at phi 0.49; lean CO -42 % with NOx x1.5.
4. NH3 ~ 0 throughout (no fuel-N or rich-zone slip signal) [Verified: computed, near noise].
5. Pressure exponent 0.5-0.6 at hot fuel only; each variant's n from the 63/49 pair.
