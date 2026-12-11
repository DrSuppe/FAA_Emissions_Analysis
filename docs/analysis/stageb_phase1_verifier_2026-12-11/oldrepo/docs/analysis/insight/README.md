# Insight discussion, 2026-12-10 (T83): synthesis by the architect

Three agents wrote independently from the findings, decisions, specs and run folders: A (combustion scientist,
mechanisms), B (hostile journal reviewer), C (analysis planner). Their papers are in this folder. This page is the
synthesis; every number is from the findings (F#) or was recomputed by the architect today (marked arch.).

## 1. What the data say on their own [High unless noted]
- Heating Jet A raises EI_NOx by 0.042 +/- 0.002 g/kg/K at phi 0.47-0.51 (89 cases; F13, arch.), as strong a lever as
  +0.1 in phi (5.5 g/kg per 0.1, abstract_proposed_numbers.md); the paraffinic fuels show about half the slope (HEFA
  0.024, GS190 0.026 g/kg/K; F13). CO falls 20-24 % per 100 K (F13, arch.).
- NOx scales as P^0.57 (Jet A, 2 days) and P^0.43 (GS190, 1 day) at 589 K and constant reference velocity (F10);
  CO is not a power law and its pressure response is strongly negative (F10).
- The lean branch (phi < 0.42) is frozen CO, not unburnt fuel: UHC/CO 0.003-0.02 everywhere, NO2/NOx rises from
  0.06-0.09 to 0.20-0.45 and tracks CO (r = 0.88) (A, computed; [High]; NO-to-NO2 conversion in the sample line is
  an untested alternative for the NO2 signal).

## 2. What the network does and does not do [Verified from run 2026-12-09_d21]
- Reproduces NOx within a factor 2 on every pilot-and-main case and CO on 68-95 % (holdout.csv), and the CO
  fuel-temperature trend at nominal phi (73 % of the slope; F13).
- Misses the NOx fuel-temperature rise (8 % of the Jet A slope at phi 0.47-0.51; F13), underpredicts the pressure
  exponent (0.33 vs 0.57 Jet A and 0.43 GS190 on the same matched pairs; arch.), gets the lean-branch CO trend with
  fuel temperature backwards (model +0.21, measured -0.42 ln per 100 K; A), and its NOx is insensitive to all four
  fitted parameters (F12).

## 3. The common thread (hypothesis, [Medium]; A and B agree on the structure, differ on emphasis)
In the network NO forms only in the pilot banks and the recirculation reactor, at about 2500 K, close to equilibrium;
the main bins form 0-23 ppm (crn_stage_a.md 13). Near-equilibrium NO is nearly pressure-independent and does not
respond to the fitted parameters, and the one fuel-temperature lever (S1) acts on the main bins where no NO forms.
Every failure in section 2 follows from that one structure. The data, by contrast, behave as if NO formed in
near-stoichiometric gas whose amount depends on fuel temperature and pressure (spray penetration and evaporation
moving fuel between the pilot's zone and the main; Correa's exponent argument). That is a falsifiable claim, and the
network can test it.

## 4. The direct path (ranked by insight per hour; C's list, pruned by A and B)
1. Zone NO budget on ~20 existing cases at the current best fit (T84; 10 min of compute): per reactor NO/NO_eq,
   temperature, residence time; 8 pressure pairs plus a 366/589 K Jet A pair at fixed phi. If pilot NO is near
   equilibrium, sections 2 and 3 are one artefact and the claim in 3 stands as the paper's reading; if it is well
   below, the claim fails and the model needs a different diagnosis.
2. U9 (D28): fit the zone split and recirculation instead of q/S1 (overnight). Then a per-fuel-temperature-level fit
   of the same set (D29 option): if the fitted zone fraction trends with fuel temperature, the mechanism in 3 has a
   quantitative handle; PIV (T69) would be its measurement.
3. Measured-only analyses that need no model and strengthen the paper: cluster-bootstrapped fuel-temperature slopes
   per fuel and phi (by test day), NO2/NOx vs conditions and vs CO, CO vs efficiency on the lean branch per fuel, CO and
   NO2 pressure exponents (C items 1-4; each under an hour).
4. Re-run the T65 variants at the D27/U9 parameters (B: T65 ran at the unconverged first fit) before the lean-branch
   cause is stated in the paper (T85).

## 5. What the reviewer would reject, and the paper that survives (B)
Rejected: network attribution of the fuel-temperature effect (F13 now withdraws it); "n rises with phi" as a
headline (pair slope null at |dT3| <= 40 K, regression interaction 3.1 +/- 0.8, T3 confound); CO fuel effects stated
as chemistry; q or S1 as identified values; uniqueness beyond "to the authors' knowledge". Survives: a measurement
paper whose headline is the fuel-temperature NOx lever and its fuel dependence, with the network as a check that
reproduces CO and the NOx level but not the NOx response, and the zone budget as the explanation of why. The figure
that carries it: EI_NOx vs T_fuel at matched phi per fuel, coloured by test day, model overlaid.
