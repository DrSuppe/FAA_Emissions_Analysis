# Quorum A, theorist 3 (combustion chemistry): what the joint exhaust signature says about where the extra NO forms

Inputs read: paper sections 4-5 (`docs/paper_ideal/main.tex`), t181, t184, t186, the 12-16 chemistry plenum note, findings F55-F61.
New work: 0-D Cantera runs (`quorumA_chem0d.py`, parts A, B, C, E, F; ~6 min wall total; mechanism `mechanisms/A2NOx_detailed.yaml`,
HyChem A2 + Glarborg 2018 N chemistry, 201 species, **has NNH and HONO**, unlike the network's skeletal file) and one
data cut (UHC slope and the CO/NOx ratio by phi band, same selection and day-offset estimator as t181, 1000 day-bootstraps).
The 0-D numbers are adiabatic and uncalibrated: **signs and orders of magnitude only** [Medium on signs, Low on sizes].

**Bottom line.** No single candidate gives all the measured signs. The NO increment needs a hot source with main fuel near
stoichiometric: pockets in the main bank, or main fuel reacting at the pilot interface. A longer or hotter bulk post-flame
zone is too slow by a factor of 10 or more. The CO fall at the lean end, the UHC fall there, and the indicative N2O fall
need a second change: less lean flame-front gas is quenched before burnout. The NO2/NOx fall does not tell where the NO
forms. It follows from the arithmetic of HO2-limited conversion in cool layers. The combination "near-stoichiometric NO
source plus better burnout" is the only one that fits every sign. Its two parts can share one physical cause: hotter fuel
evaporates sooner, so less fuel burns late and cold.

## 1. Chemistry per observable (equations; recall marked)

- **Thermal NO**: N2 + O -> NO + N (k1, E/R 38,400 K, paper Sec. sensible bound), N + O2, N + OH. With equilibrium O the
  effective activation temperature is about 38,400 + ~29,000 = ~67,000 K [High, recalled; O2 dissociation half-enthalpy
  ~249 kJ/mol, unverified]. So d ln NO / dT = 67,000/T^2, which is 2 % per K at 1840 K.
- **NO2** (cool layers): HO2 + NO -> NO2 + OH forms it. H + NO2 -> NO + OH and O + NO2 -> NO + O2 reconvert it in hot gas
  [Verified for this mechanism, part E: at the start of a CO-rich quench layer near 1260 K, HO2 + NO gives +0.65 of the NO2
  rate and H + NO2 gives -0.28]. HO2 comes from H + O2 + M (favoured at high pressure and lower temperature), and the H comes
  from CO + OH -> CO2 + H. **NO2 formation is therefore paced by CO and hydrocarbon oxidation inside the cool layer**, so
  d[NO2]/dt ~ k[HO2][NO] with [HO2] set by the fuel and CO supply.
- **N2O**: forms by N2 + O + M (lean, high pressure, flame front), NNH + O, and NCO + NO / NH + NO (prompt, near-stoichiometric
  and rich). It is destroyed by H + N2O -> N2 + OH, O + N2O, and N2O (+M) -> N2 + O (+M); in CO-rich layers the mechanism also
  uses CO + N2O -> CO2 + N2 (-0.60 of the N2O rate in part E) [Verified for this mechanism; rate data Glarborg et al. 2018,
  PECS 67:31, doi:10.1016/j.pecs.2018.01.002, recalled, unverified as to section].
- **CO burnout**: CO + OH -> CO2 + H, frozen below about 1100-1200 K [High, recalled].

## 2. 0-D results (1 MPa, T3 758 K, Jet A surrogate POSF10325 vapour) [Verified: computed, `quorumA_chem0d.py`]

| Calc | Result |
|---|---|
| A. Equilibrium NO2/NOx, 10 % O2, 1 MPa | 0.93 (600 K), 0.40 (800), 0.105 (1000), 0.035 (1200), 0.012 (1500), 0.005 (1800 K) |
| B. Hot phi 0.49 gas mixed with N2 at 450 K, 3 ms. CO-rich core (PSR 0.25 ms, CO 5260 ppm) vs burnt-out core (+5 ms, CO 19 ppm) | At T_mix 1250-1280 K: NO2/NOx **0.33 (CO-rich) vs 0.048 (burnt-out)**. At 1030-1050 K: 0.83 vs 0.18 |
| B. Same layer with NO raised 130 -> 240 ppm (+85 %) | CO-rich: NO2 +50 % (23.5 -> 35.2), ratio 0.33 -> 0.27. Burnt-out: NO2 +94 %, ratio flat (0.048 -> 0.050) |
| C. Lean premixed PSR, 1 ms: N2O at the exit | 5.6 / 5.5 / 4.7 / 3.9 / 3.2 ppm at phi 0.40 / 0.45 / 0.50 / 0.55 / 0.60; 1.0 ppm at phi 1.0 |
| C. Same gas after 3 ms post-flame (quasi-steady, independent of the PSR time) | N2O 0.44 / 0.56 / 0.70 / 0.83 ppm at phi 0.45 / 0.50 / 0.55 / 0.60 (1734-2010 K); 0.70 at phi 1.0 |
| C. N2O/CO of frozen flame-front gas (PSR 1 ms exit minus burnt-out state) | 0.0020-0.0025 ppm/ppm at phi 0.40-0.50 (0.0006-0.0011 at 0.3 ms) |
| C. Post-flame thermal NO at phi 0.50, 1830 K | 18.4 -> 20.5 ppm in 3 ms = **0.7 ppm/ms** |
| C. Fuel 366 -> 589 K in a phi 0.49 PSR | T +15.5 K, NO +11 %, CO -3 %, N2O -2 % |

Readings:
1. **NO2/NOx is not a location marker** [Medium]. With CO present in the cool layer, NO2 rises less than NO, so the ratio falls.
   It falls further when the layer's CO and HO2 supply falls. The measured pattern (NO +80 %, NO2 +29 %, d ln NO2 / d ln NO ~0.5,
   CO -19 % per 100 K) is what HO2-limited conversion gives for any added NO. This agrees with the network: sensible heat alone
   gives 60 % of the NO2/NOx fall (F60).
2. **N2O has two regimes** [Medium]. Burnt-out post-flame gas holds a quasi-steady N2O that *rises* with temperature, about
   +0.26 in ln per 100 K of gas temperature (part C). So every candidate that only heats the gas raises N2O, which is why
   every network variant does. Lean flame-front gas carries ~5 ppm N2O together with ~2000-2800 ppm CO. A parcel frozen in
   that state (quenched by the film or a cold wall) adds N2O and CO in a fixed ratio of 0.001-0.0025 ppm/ppm. The measured
   between-case dN2O/dCO is 0.0027 [0.0020, 0.0050] at fixed day and fuel temperature (t186). **The covariance that made N2O
   "indicative only" is the expected chemistry of a varying frozen flame-front fraction**, and t186 did not exclude a common
   cause [Medium. Still not proof: a 0.27 % spectral leak of CO into the N2O retrieval gives the same slope].
3. **A hotter or longer bulk post-flame zone cannot make the increment** [Medium]. At 0.7 ppm/ms, +59 ppm wet needs about 85 ms
   of extra residence (the duct holds a few ms) or about +35 K on the whole core per doubling of a source that is only a few
   ppm (35 K = T^2 ln2 / 67,000). Sensible heat gives 12-16 K (paper). Toy network: post-flame 3 -> 10 ms adds +0.016 in ln NOx.

## 3. Toy network signatures (part F; pilot phi 1.07 on 13.6 % of the air, main 0.40, global 0.49; cool N2 layer; cold share c of the main stream burnt only in a 0.15 ms PSR and sent to the layer)

Changes from 366 to 589 K fuel, each candidate on top of sensible heat (ln changes; N2O in ppm):

| Toy case | d ln NOx | d ln NO2 | d NO2/NOx | d ln CO | dN2O | dlnCO/dlnNOx | lean (phi 0.40): d ln NOx / d ln CO / dN2O |
|---|---|---|---|---|---|---|---|
| sensible only | +0.11 | -0.11 | -0.031 | -0.15 | +0.033 | -1.3 | +0.11 / **+0.07** / -0.32 |
| pockets f 0.11 at phi 1 | +0.40 | +0.09 | -0.041 | -0.20 | **+0.052** | -0.51 | +0.34 / **+0.12** / -0.57 |
| main fuel in pilot zone, h 0.05 / 0.10 | +0.54 / +0.22 | +0.21 / -0.02 | -0.044 / -0.033 | -0.26 / -0.24 | +0.066 / +0.043 | -0.47 / -1.1 | +0.46 / **-0.13** NOx at h 0.10 (pilot zone pushed lean) |
| pilot products preheat main, g 0.5 | +0.13 | -0.14 | -0.037 | -0.18 | +0.043 | -1.4 | +0.12 / +0.06 / -0.64 |
| post-flame 3 -> 10 ms | +0.13 | -0.10 | -0.032 | -0.15 | +0.034 | -1.2 | +0.11 / +0.06 / -0.68 |
| burnout c 0.015 -> 0.0075 | +0.11 | **-0.16** | -0.037 | **-0.73** | +0.009 | -6.5 | +0.11 / **-0.59** / -0.29 |
| pockets + burnout | +0.40 | +0.03 | -0.047 | -0.77 | +0.019 | -2.0 | +0.34 / **-0.55** / -0.56 |
| **measured (Jet A, per 100 K; x ~2.2 for 366 -> 589 K)** | +0.30 | +0.15 | -0.012 | -0.23 | -0.084 | -0.79 | +0.20 / -0.25 / -0.10 (t181 lean, 4 days) |

Toy caveats: the base NO2/NOx is 0.16 against 0.08 measured, and the base CO is 280 ppm against 66, so the cool layer is too
strong. N2O at the matched band rises in every toy case. Burnout only cuts the rise, because the toy's frozen share is small
and its core N2O follows the quasi-steady rise with temperature. The lean toy over-reacts: its main runs at phi 0.30, near the
PSR limit. **Use the signs, not the sizes** [Low on sizes].

## 4. Signature table (signs; measured row first) and verdict

| Candidate | NO | NO2/NOx | CO | N2O | CO-NO coupling | Lean branch (CO, UHC, NO2) | Verdict |
|---|---|---|---|---|---|---|---|
| **Measured** | up +0.31 ln/100 K | down (NO2 up, sub-proportional) | down -0.23 | down -0.08 ppm (indicative) | -0.79 matched; steeper toward lean (below) | CO down (-42 %), UHC down (ln -0.31 [-0.68, -0.09]/100 K), NO2 up +2.7 ppm | |
| Sensible heat only | up, x0.2-0.4 too small | down (right) | down, x0.3 | **up** (quasi-steady N2O rises with T) | -1.25 to -1.3 | CO flat/up | excluded as sole (magnitude, paper) [High] |
| (a) Near-stoich pockets in the main bank | up (thermal, prompt, NNH at ~2450 K) | down (right) | down at the matched band (network -0.81, right) | **up** (pocket gas 0.7 vs 0.44-0.56 ppm; bin D a source, F60) | right at the matched band | **CO up** (the leaner remainder: network +59 %, toy +0.12), UHC should rise | **excluded as sole cause** by lean CO (data-only) [Medium]; N2O also against it (indicative) |
| (b) Upstream flame shift, main fuel reacting at the pilot interface | up, but **non-monotone in the pilot-zone phi** (falls once the zone goes lean of 1) | down | down (pilot CO burns out earlier) | up (small) | about right at matched | NOx response should weaken or reverse where the pilot runs lean (global phi < ~0.45); CO: no burnout term | **survives at the matched band; strained at the lean end** [Low-Medium] |
| (b') Flame shift as preheating of the main by pilot products only | barely (+0.02 ln over sensible) | down | down | up | -1.4 | as sensible | **excluded on magnitude** [Medium] |
| (c) Hotter or longer bulk post-flame residence | ~0.7 ppm/ms: needs ~85 ms or +35 K per doubling | down | down | up (quasi-steady rises with T) | n/a | as sensible | **excluded on magnitude** [Medium]. A hot *recirculation-zone* residence merges with (b) |
| (d) Less late, cold burning (better burnout) | none of its own | down (NO2 falls: less HO2) | strongly down | **down** (frozen flame-front N2O removed; N2O/CO 0.001-0.0025 vs 0.0027 measured) | CO without NO (-6.5 alone) | CO down, UHC down (right); NO2 down (**wrong**: measured up) | **excluded as sole cause; required as a co-mechanism** for lean CO and UHC, and (indicative) for N2O [Medium] |
| (a) + (d) | up | down | down | down if the frozen share is large enough | tunable, right sign everywhere | CO and UHC down; NO2 up if the pocket NO dominates | **survives** [Medium] |
| (b) + (d) | up at matched | down | down | down | right at matched | NOx must stay up where the pilot runs lean | **survives, weaker** [Low-Medium] |

Needing the N2O channel (so only indicative): at the matched band the network's pockets already reach the CO/NOx ratio
(-0.81), so there the burnout co-mechanism is required **only by N2O**. At the lean end it is required by CO and UHC as well,
which are data-only, but rest on 4 days. The exclusion of (a) as the sole cause therefore rests on lean CO, not on N2O.

## 5. The critical point: CO down with NOx up, and what separates "(a) + (d)" from "(b)"

Pockets alone give the right sign at the matched band (sensible-heat CO burnout plus burnout of the pocket's CO in the core).
They fail where the main bank is near its lean limit: taking fuel into a phi-1 bin leans the remainder and increases the
partially burnt gas, so CO and UHC rise. Both signs come out right when a NO source (a or b) adds hot near-stoichiometric
burning **and** less lean flame-front gas is quenched before CO + OH and H + N2O finish. One cause can drive both: earlier
evaporation of the hotter fuel enriches some vapour near the spray (NO) and removes late droplets that burn in the cool
film (CO, UHC, N2O) [Medium as a hypothesis; spray physics not tested here].

Exhaust discriminators between (a)+(d) and (b) (data cut, Jet A, within-day slopes per 100 K) [Verified: computed]:

| phi band (days) | d ln NOx | d ln CO | dlnCO/dlnNOx | d NO2/NOx |
|---|---|---|---|---|
| < 0.40 (4) | +0.21 | -0.27 | -1.3 | -0.035 |
| 0.40-0.44 (4) | +0.26 | -0.38 | -1.5 | -0.033 |
| 0.47-0.51 (9) | +0.30 | -0.23 | -0.79 | -0.012 |
| 0.51-0.60 (2) | +0.44 | -0.11 | -0.24 | +0.020 |

1. **Slope of CO/NOx against phi.** The coupling steepens toward lean (from -0.24 to -1.5) mainly because the CO response grows,
   while the NOx response persists at +0.21-0.26. This fits (a)+(d): two terms with different phi scalings, one burnout term
   growing toward the lean limit and one NO source roughly fixed in ln. Under (b) the steepening should instead come from the
   NOx response collapsing where the pilot zone runs lean. [Low-Medium: lean bins have 4 days, the rich bin 2. Note that F59's
   interaction model reports the ln NOx slope growing toward lean, the opposite of these bins. The estimators differ (77 cases,
   phi x T term), so this needs reconciling before either is quoted.]
2. **UHC.** It is flat at the matched band (+0.2 ppm/100 K [-0.3, +1.3], level 3 ppm, near the floor) and falls at the lean end
   (ln -0.31 [-0.68, -0.09]). So burnout at the lean end includes unburnt fuel (droplet or cold-parcel burnout), not only
   CO + OH. Pockets alone predict lean UHC rising. (b) predicts no UHC change.
3. **NO2 at the lean end.** Burnout alone lowers absolute NO2 (less HO2). The measured lean NO2 rises (+2.7 ppm [1.7, 8.7]),
   so a NO source still acts at phi < 0.42. That is a direct argument against "burnout only" at the lean end, and mildly against
   (b), whose source should fade there.
4. **N2O** separates burnout (down) from every NO-forming candidate (up) most cleanly. It awaits a validated low-range reading.

## 6. One measurement that would settle it

**Spatially resolved OH-PLIF with fuel-PLIF through the window section at 366 and 589 K, at a matched phi of about 0.49 and
at phi of about 0.40.** (b) predicts the main reaction zone moving toward the pilot interface. (a) predicts a fixed location
with more near-stoichiometric fuel structure. (d) predicts less late fuel signal near the walls and film. This is the paper's
proposed fuel-PLIF with OH added, which turns a mixing test into a location test. The cheapest exhaust-only alternative is
N2O by an independent low-range method (a span gas at 0.5-1 ppm through the probe, or a dedicated N2O analyser) together with CO
and UHC at the lean end. It would confirm or reject the burnout part, but would not separate (a) from (b). A cold-fuel pressure
exponent would split (a) (n falls) from residence-type sources (n rises), as the paper notes.

## 7. Paragraph a journal paper could carry

The exhaust species constrain where the additional NO forms. The NO2 share of NOx falls because NO2 formation in the cooler
mixing layers is limited by the HO2 produced there from CO oxidation: in a 0-D quench calculation at 1 MPa, adding 85 % more
NO to a CO-rich layer raised NO2 by only 50 %, and removing the CO cut the NO2 share from 0.33 to 0.05. The falling share
therefore tells nothing about location. A hotter or longer post-flame zone is too slow: lean post-flame gas near 1830 K adds
about 0.7 ppm NO per millisecond, against the measured 59 ppm per 100 K of fuel heating. The increment needs main fuel that
burns close to stoichiometric, in pockets or at the interface with the pilot products. Such a source alone cannot also
lower CO and unburnt hydrocarbons at the lean end, where it leans the rest of the main fuel. The concurrent falls of CO, UHC
and, indicatively, N2O point to a second change: less lean flame-front gas, which carries about 5 ppm N2O with 2000-2800 ppm CO,
is quenched before it burns out. That gas gives N2O and CO in about the ratio measured between cases (0.002-0.003 ppm per
ppm). Both changes are consistent with earlier evaporation of the heated fuel. Spatially resolved OH and fuel imaging would
separate a shift of the main flame toward the pilot from near-stoichiometric pockets within the main flame.

## Caveats
- 0-D toy: adiabatic, no geometry, the cool layer too strong (NO2/NOx 0.16, CO 280 ppm). The pilot-zone case (b) depends on the
  assumed pilot phi of 1.07 (non-monotone).
- Part D in the script is superseded (it scaled the cold share with f). Quote part F only.
- The N2O instrument limit is still undocumented. Ambient N2O ~0.337 ppm is [unverified]. Literature on N2O and NO2 routes is
  recalled [unverified]: Glarborg et al. 2018 (above); Correa 1992, Combust. Sci. Technol. 87:329 (lean premixed N2O route at
  high pressure); Hori et al. 1992, Combust. Flame (NO2 via HO2 in mixing layers).
