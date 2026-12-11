# Spec: combustor reactor network, Stage A (architect, 2026-12-07; plan unit U4)

Status: **draft for the user's sign-off on section 8**; the coder may start on sections 3-6 as soon as D18 is
answered, using the stated defaults for everything else (each default is tagged and lands in `run.json`).
Implements D1 (per-case run at logged conditions), D2 (three fuelled injector sections, one PSR bank each,
shared recirculation PSR), D6 (carbon-balance basis), D9 (Stage A topology with citations per element),
D10 (global parameters, hold-out), D18 (film is nitrogen). Supersedes the Stage A sketch in
`docs/paper_sections/04_crn_swirl_injector_proposal.md` section 2 where the two differ (section 3 says where).
Sampling train is U5 (`docs/hardware/sampling_train.md`), attached at the sampling-plane state this spec outputs.

## 1. Goal and definition of done

For every test case in `data/processed/cases.csv` (657 cases, 256 with FTIR), from the logged conditions only,
predict the gas state at the sampling plane (x = 0.506 m from the injector face): T, p = P4, mass flow, and the
mole fractions of CO2, H2O, O2, N2, CO, NO, NO2, N2O, and a C1-equivalent unburned-hydrocarbon sum. The state is
handed to the sampling-train chain (U5). Done means: the whole FTIR matrix runs with no hand-set per-case value
in under 10 minutes on the laptop; element and mass balances close to solver tolerance; the three equivalence
tests in section 6 pass; and before any calibration NOx is within a factor 2 of measured on the Jet A
pilot-and-main cases, with the figure `model_vs_measured.png` showing it.

## 2. Facts the network is built on (source and tag on every line)

### 2.1 Geometry (`docs/hardware/combustor_geometry.md`, user from memory of the drawings; confirm before the paper)

| Segment | x from injector face [in] | Cross-section [in] | Volume [L] | Wetted wall area [m2] | Film |
|---|---|---|---|---|---|
| Window section | 0 to 4.17 | 5.57 x 3.91 | 1.488 | 0.0201 | set 1 slots at x = 0 |
| Contraction (frustum) | 4.17 to 7.14 | to 3.91 x 2.93 | 0.795 | 0.0122 | |
| Straight to slot set 2 | 7.14 to 8.61 | 3.91 x 2.93 | 0.276 | 0.0052 | set 2 slots at x = 8.61 |
| Straight to the probe | 8.61 to 19.91 | 3.91 x 2.93 | 2.121 | 0.0397 | |
| Total | 0 to 19.91 (0.506 m) | | 4.681 | 0.0772 | |

Volumes and areas are derived from the user's dimensions (frustum volume h (A1 + A2 + sqrt(A1 A2))/3; wall area
= perimeter x length, mean perimeter for the frustum) [derived, this spec]. Slot sets: set 1 has two slots
0.1 x 5.57 in and two 0.1 x 3.91 in (1.896 in2); set 2 two 3.91 x 0.1 in and two 2.93 x 0.1 in (1.368 in2).
Murdock GT2026's 380 mm x 180 mm is the cameras' field of view, not the window; the 4.17 in window section is
accurate and there is no liner (user, 2026-12-08, T37).

### 2.2 Air split (from the sheet, verified by computation this session)

The sheet's `phi_pilot`, `phi_main`, `phi_total` and `pilot_fuel_split` imply one fixed air split for every
case and every injector config: pilot air (primary + secondary together) a_p = 0.13622 of the main air, main
a_m = 0.86378, a_p + a_m = 1 to 1e-16 over all 256 FTIR cases and all 7 configs [Verified:
a_p = pilot_fuel_split x phi_total / phi_pilot, computed in this session]. This number is derived from the
sponsor's discharge coefficients (D2): the model uses it internally; the paper reports zone equivalence
ratios and fuel splits only. The split of pilot air between the primary and the secondary pilot section is
**not** in the sheet: decision D19 (section 8), default below.

### 2.3 Fuel circuits (sheet columns, SI copies in cases.csv)

Three circuits with their own flow, pressure and temperature per case: `mdot_fuel_main_kg_s`,
`mdot_fuel_pilot_primary_kg_s`, `mdot_fuel_pilot_secondary_kg_s`, `t_fuel_{main,pilot_primary,pilot_secondary}_k`.
The sheet's split columns reproduce the flows to 1e-12 [Verified]. Ranges (FTIR cases): pilot fuel share
29-100 % (100 % = pilot-only, main fuel zero), primary share of pilot fuel 16-52 %, fuel temperatures
288-609 K, phi_pilot 0.75-2.21, phi_main 0-0.50, phi_total 0.26-0.61, P4 4.8-20.2 bar, T3 608-786 K,
main air 0.40-1.20 kg/s. Pilot-only cases are the ones with `mdot_fuel_main_kg_s` = 0; the main section then
carries air only (the quench stream).

### 2.4 Film: two separately metered nitrogen streams

Set 1 (`mdot_film_kg_s`, manifold T `combustor_film_manifold_temperature_k` 505-649 K) is 31-34 % of the main
air mass; set 2 (`mdot_film_down_kg_s`, manifold T 482-633 K) is 14-15 % [Verified: sheet ratio columns].
The two sets are metered separately (venturis VN-FC1, VN-FC2 in the sheet); their measured ratio 0.69 : 0.31
differs from the slot-area ratio 0.58 : 0.42, so the **metered flows govern**, and the area rule of
`combustor_geometry.md` applies within a set only (correction to that note, this spec). The slot inlet
temperature is taken as the manifold temperature (the only measurement available; D18 asked for the slot
temperature, this is the answer unless the user has a better one).

### 2.5 Film composition and mix-out, measured kinetics-free (finding F1, `scripts/film_balance_check.py`)

Complete combustion of the metered fuel with the metered air, and three hypotheses for the two film streams,
compared with the FTIR major species (median of measured / predicted per fuel; figure
`docs/figures/film_balance_check.png`):

| Film hypothesis | CO2 Jet A | O2 Jet A | CO2 GS190 | O2 GS190 | CO2 HEFA | O2 HEFA |
|---|---|---|---|---|---|---|
| nitrogen, fully mixed | 1.000 | 1.040 | 1.012 | 1.041 | 0.966 | 1.083 |
| air, fully mixed | 0.990 | 0.564 | 1.001 | 0.550 | 0.956 | 0.584 |
| no film at the probe | 0.678 | 0.703 | 0.686 | 0.704 | 0.658 | 0.739 |

The film is oxygen-free and fully mixed at the probe: beta (fraction of the metered film N2 present in the
sample, solved per case from CO2) is 1.00 +/- 0.09 for Jet A and 0.96 +/- 0.04 for GS190; HEFA and the
unmapped 2026 days sit at 1.11-1.12 (H/C per fuel from the kaysert metadata Fuels tab, legacy script values;
the HEFA offset is the H/C or the fuel assignment, U3 resolves it with the lot certificates, D7; T28 for the
2026 fuel). The sheet's `carbon_balance_pct` correlates with beta at
-0.96, so the sheet already treats the film as fully mixed N2 [Verified]. Consequences for the network:
(i) D18(a) stands on the data alone; (ii) the probe sees the fully mixed stream, so the film-mixing parameter
is bounded by beta, not free (section 5); (iii) the exhaust O2 (5.4-10.9 % wet) is N2-diluted and U3 must not
back out phi from O2 with an air-only formula.

Film kinematics at the slots [derived this session from the sheet, P4, manifold T and T4 adiabatic as the core
temperature, rough]: set 1 slot velocity 25-36 m/s against a core of 19-27 m/s, mass-velocity ratio
m = rho_c U_c / (rho_m U_m) = 3.5-3.8; set 2: 15-22 m/s against 37-51 m/s, m = 0.9. Both sit inside the
Ballal & Lefebvre 1973 correlation range (`docs/literature/crn_architecture_citations.md` A), and x/s at the
probe is 199 (set 1) and 113 (set 2), far past the near-slot region, consistent with full mix-out. Bulk
residence time injector face to probe at the adiabatic flame temperature: 12-17 ms (upper bound on velocity,
lower bound on time).

### 2.6 Mechanism and fuel representation

Jet A: `mechanisms/A2NOx_skeletal.yaml` (HyChem A2 POSF10325 + Glarborg NOx, 71 species, 538 reactions;
provenance in `mechanisms/MECHANISM_PROVENANCE.md`). The fuel enters as the lumped gas species at the circuit's
fuel temperature; the latent heat of vaporisation is not represented in Stage A. Magnitude: ~250-300 kJ/kg
against an LHV of ~43 MJ/kg is 0.6-0.7 % of the heat release, of order 15 K on the flame temperature
[Medium: order-of-magnitude from standard kerosene properties; Stage B adds the evaporator]. HEFA and GS190
need a paraffinic surrogate (D7, open); the hold-out fuel-transfer test (D10) cannot run until D7 is closed.

## 3. Network

```
   pilot-primary fuel T_fpp     pilot-secondary fuel T_fps        main fuel T_fm      (pilot-only: main = air only)
   + air a_pp . a_p . m_air     + air a_ps . a_p . m_air           + air a_m . m_air    air at T3, p = P4
            |                          |                                |
     [PP1 PP2 PP3]              [PS1 PS2 PS3]                     [M1 M2 M3]          PSR banks, 3-point Gauss-Hermite
            |   \                 |      \                            |     \         in phi; S = S0 + S1 (T_f - T_ref)
            | r  \_______________|___ r __\______________ r __________|      |         loss q on every reactor
            |                    v                                            |
            |<------ [R] shared recirculation PSR (IRZ + CRZ) -------------->|         r of every bank's outflow -> R;
            |                    |  (R outflow returns to PP and PS inlets)             R outflow back to the two pilot
            v                    v                                            v         banks, split by their inlet mass
   (1-r) of every bank  ----->  [X] adiabatic mixer (no volume)
                                 |
   N2 set 1 at T_man1 ---e1(x)-> [F1] PFR, window section + contraction, x = 0 to 7.14 in, loss q
                                 |
                                [F2] PFR, 7.14 to 8.61 in, loss q
                                 |
   N2 set 2 at T_man2 ---e2(x)-> [F3] PFR, 8.61 to 19.91 in, loss q
                                 |
                          sampling-plane state -> U5 sampling train
```

Changes relative to the 04 sketch: the main section is a bank like the pilot sections (D2); the pilot is split
into its two fuel circuits (D2); the film is nitrogen in two streams at two stations (D18); the "burnout PFR"
and "film PFR" become one PFR chain following the geometry, with distributed N2 entrainment; the mixer has no
volume. Element count: 9 bank PSRs + R + 3 PFR segments (as PSR cascades, section 3.4) = 13 reactor objects.

### 3.1 Banks (unmixedness)

Each fuelled section is a Gaussian distribution of local equivalence ratio with mean phi_sec and relative
standard deviation S, discretised by 3-point Gauss-Hermite quadrature: nodes phi_sec (1 + sqrt(3) S), phi_sec,
phi_sec (1 - sqrt(3) S), fuel-mass weights 1/6, 2/3, 1/6 [Verified: standard Gauss-Hermite nodes and weights
for a Gaussian; the bins are exact for any polynomial of degree 5 in phi]. The section's fuel is divided by
the weights and the air follows so that each bin has its node phi; nodes below phi = 0.05 are clipped and the
air rebalanced so that section totals are conserved. `n_bins = 1` collapses the bank to one PSR at phi_sec
(needed for the equivalence test, section 6). The same law S = S0 + S1 (T_f - T_ref), T_ref = 366 K, with
one global (S0, S1) for all three sections and all fuels: the injector does not know the fuel (skeptic O1).
S is the Rizk & Mongia unmixedness parameter in spirit (`crn_architecture_citations.md` B, PSR bank row).

Section mean phi: phi_pilot from the sheet for both pilot sections under the D19 default (pilot air split
in proportion to pilot fuel flow, so phi_pp = phi_ps = phi_pilot, and the two sections differ only in fuel
temperature); phi_main from the sheet. If D19 delivers a hardware air split a_pp : a_ps, the section phis
follow from it and the sheet's phi_pilot is the fuel-weighted mean, reported as a check.

### 3.2 Recirculation PSR R and the recycle (amended 2026-12-07 after the first run, section 11)

R is fed by a fraction r_p of each pilot bank's outflow and a fraction r_m of each main bank's outflow;
R's outflow returns to the two pilot banks' inlets in proportion to their fresh inlet mass flows (the inner
recirculation zone sits between the pilot and main flow paths and feeds the pilot flame root; Murdock GT2026
Fig. 2, Philo 2021, `comrad_library.md`). Two numbers per operating mode, from PIV reverse mass flux when the
rig team supplies it (T35), else the tagged defaults r_p = 0.5, r_m = 0.05 [Guess]. The original single r
applied to every bank returned 0.3 of the whole network's flow, three times the pilot's own flow, as cool lean
products into the pilot banks and cooled them to 1770-2040 K (section 11); it is kept as the variant
`recycle: uniform` for the record only. All mass-flow-controller settings are
solved in closed form from the inlet flows and r before the network is built (linear balance per reactor), so
every reactor's mass is constant in time and the cyclic network is integrated to steady state directly
(`ReactorNet.advance_to_steady_state`); no outer iteration. Swithenbank 1973 for the zoning and the
recirculation exchange; Novosselov 2006 for the centre/dome recirculation PSRs (citations doc B).

### 3.3 Volumes and residence times

Each PSR has a fixed volume; its residence time tau = rho V / mdot follows from its own state per case
(no per-case residence-time inputs). Flame-zone volumes V_PP, V_PS, V_M, V_R share the window-section volume
(1.488 L) by the fractions `flame_zone_split` (default R 0.40, M 0.40, PP 0.10, PS 0.10 [Guess], to be replaced
by OH* / PIV extents, T35). The PFR chain takes the geometric volumes of section 2.1 downstream of the
flame zone: F1 = contraction (0.795 L) plus whatever share of the window section the flame zone does not use
(default: none), F2 = 0.276 L, F3 = 2.121 L. Invariant: V_PP + V_PS + V_M + V_R + V_F1 + V_F2 + V_F3 = 4.681 L.

### 3.4 PFR chain with distributed nitrogen entrainment

Each PFR segment is a cascade of `n_cells` equal-volume PSRs in series (default 20; convergence check 10 vs 40
in the tests) at p = P4. The film stream of a set enters the cells of its segment(s) according to the
entrained fraction e(x) = 1 - exp(-(x - x_slot) / L_mix), the increment per cell going into that cell as a
nitrogen stream at the manifold temperature; whatever is not entrained by the end of the chain (x = 0.506 m)
is added in the last cell so that the sampling-plane composition is fully mixed (beta = 1 by the measurement,
section 2.5) and the model's own `beta_model` = e(x_probe) before that forced addition is reported per case.
One global L_mix for both sets (default 0.05 m [Guess]); it is bounded above by the measured beta (beta >= 0.98
at set 2 needs L_mix <= 0.07 m) and enters the Morris screening (U6) as a bounded nuisance, not a free
parameter calibrated on CO. Film physics citation: Ballal & Lefebvre 1973 (citations doc A); CRN use of a
film stream is our assumption (citations doc B, film-air row: no CRN precedent found).

### 3.5 Heat loss

Every reactor (bank PSRs, R, PFR cells) gets a Cantera `Wall` to a reservoir at the wall temperature of its
segment with heat-transfer coefficient q x h_ref and the segment's wetted area apportioned by volume
(section 2.1). h_ref = 100 W/m2/K [Guess; sets the scale only], q dimensionless and global, q = 0 adiabatic.
Wall temperatures: window section 900 K (quartz) [Guess], metal sections 600 K (water-cooled) [Guess]; both
in the config and the Morris screening. Measured check available later: the sheet's cooling-water heat
rejection (sentinel values present, U3 cleans it) bounds q x h_ref x A x dT for the water-cooled sections.

### 3.6 Inlet streams

Air: `mdot_air_kg_s` at `t3_k`, composition DRY air 0.2095 O2 / 0.7905 N2 (facility compressed air, dew point
below -40 C; user 2026-12-08, T45; reduction.md 10.1). The humidity branch below stays available but defaults
off: water vapour from `tamb_k`, `relhum_pct`, `patm_inhg` (ambient saturation pressure by the Magnus formula [High: Alduchov & Eskridge 1996, J. Appl.
Meteorol. 35, 601-609, from recall; verify the coefficients before the paper]; the median case carries ~1 % water by mole, which matters for the H2O channel,
not for NOx). Fuel per circuit at its own temperature. Film: N2 at the manifold temperatures. Pressure: P4
everywhere in the combustor (D1); P3 - P4 is the liner drop and is not modelled.

## 4. Per-case inputs

From `data/processed/cases.csv`, one row per case, all SI: `p4_pa`, `t3_k`, `mdot_air_kg_s`, the three fuel
flows and temperatures, `mdot_film_kg_s`, `mdot_film_down_kg_s`, the two manifold temperatures, `tamb_k`,
`relhum_pct`, `patm_inhg`, `fuel`, `config`, `test_date`, `case`. Derived in `case_inputs.py`: a_p (constant,
section 2.2, held in the config, asserted against the sheet's phi per case to 1e-6), phi per section, mode
(pilot-only if main fuel = 0), the air water fraction. Nothing else is read per case. Cases with `fuel` =
UNMAPPED run with the Jet A mechanism and are flagged in the output until T28 is answered.

## 5. Parameters

| Parameter | Class | Value or source | Pinned by | Sharing |
|---|---|---|---|---|
| a_p, a_m | hardware | 0.13622 / 0.86378 [Verified, sheet] | sheet | global, not published |
| a_pp : a_ps | hardware | D19; default proportional to pilot fuel flow | user | global |
| geometry volumes, areas | hardware | section 2.1 [derived from user] | drawings | global |
| fuel flows, T_f, P4, T3, air, film flows and T | logged | sheet per case | metering | per case |
| flame_zone_split (V_PP, V_PS, V_M, V_R) | flow-field | default 0.1/0.1/0.4/0.4 [Guess] | OH*, PIV (T35) | global |
| r_p, r_m | flow-field | defaults 0.5 / 0.05 [Guess], scan in section 11 | PIV reverse flux (T35) | per mode |
| L_mix | flow-field | default 0.05 m [Guess], bounded <= 0.07 m by beta | carbon balance | global |
| T_wall per segment, h_ref | hardware | [Guess] values in config | drawings, water-side heat | global |
| S0, S1 | free | prior S0 in [0, 0.5], S1 sign from the OH* wing shift | NOx phi-slope and NOx vs T_f | global |
| q | free | prior [0, 3] | NOx level; water-side heat rejection | global |

Free: **3** (S0, S1, q); the 04 sketch had k_f as a fourth, now bounded by the measurement (section 3.4).
Flow-field inputs are swept in U6 Morris with the free ones; any flow-field default that ranks above a free
parameter in the Morris table is reported as such in the paper.

## 6. Files, interfaces, invariants, tests

### 6.1 Files (all new; nothing in `model/stages.py`, `types.py`, `config.py` changes)

- `src/faa_emissions_analysis/model/network_types.py`: frozen dataclasses `SectionConfig(name, air_fraction,
  n_bins)`, `FilmStreamConfig(name, x_slot_m, segments)`, `PfrSegmentConfig(name, x0_m, x1_m, volume_m3,
  wall_area_m2, wall_temperature_k, n_cells)`, `CombustorGeometry`, `NetworkDefaults` (flame_zone_split, r per
  mode, L_mix, h_ref, T_ref), `FreeParameters(S0, S1, q)`, `CaseInputs`, `GasState(T_k, p_pa, mdot_kg_s, X)`,
  `ReactorState(name, T_k, p_pa, volume_m3, tau_s, mdot_kg_s, X)`, `NetworkResult(case, states, sampling_plane,
  beta_model, closure)`.
- `src/faa_emissions_analysis/model/network_config.py`: YAML -> `CombustorNetworkConfig`, round trip, every
  [Guess] field carries its tag in a `tags` map that `run.json` lists.
- `src/faa_emissions_analysis/model/case_inputs.py`: cases.csv row -> `CaseInputs` (section 4), humidity,
  mode, section phis; asserts a_p against the sheet.
- `src/faa_emissions_analysis/model/network.py`: `solve_mass_flows(inputs, cfg, r) -> dict` (closed-form
  controller settings), `build_network(inputs, cfg, params) -> (ReactorNet, registry)`, `run_case(inputs, cfg,
  params) -> NetworkResult`, `sampling_plane_state(result) -> GasState`. Cantera only; `IdealGasReactor`,
  `MassFlowController`, `PressureController` on the chain outlet, `Wall` for heat loss, `Reservoir` inlets.
- `configs/crn_stage_a.yaml`: geometry (section 2.1), a_p, sections, film streams, segments, defaults, tags.
- `scripts/run_crn_cases.py --cases data/processed/cases.csv [--ftir-only] [--cases-list ...] --config
  configs/crn_stage_a.yaml [--S0 --S1 --q] --out data/processed/crn_stage_a/<date>_<hash>/ [--workers N]`:
  one process per case; writes `model_cases.csv` (per case: inputs echoed, every reactor's T, tau, and the
  sampling-plane wet mole fractions, EI NOx and EI CO on the carbon-balance basis (D6), beta_model, closure
  residuals, wall-clock), `run.json` (args, code hash, config hash, tag list), `README.md` (reading of the
  result, worst closure, run time), `model_vs_measured.png` (EI NOx and EI CO measured vs model, colour by fuel,
  marker by mode, factor-2 band).
- `tests/test_network.py`; `docs/module_map.md` entries; `docs/findings.md` row for the first forward run.

### 6.2 Invariants

1. Mass: every reactor's inflow equals its outflow at steady state to 1e-8 relative; the sampling-plane mass
   flow equals air + fuel + both films to 1e-10.
2. Elements: C, H, O, N atom flows at the sampling plane equal the inlet atom flows to 1e-8 relative.
3. Volumes: the sum over all reactors equals the geometric 4.681 L to 1e-12 (section 3.3).
4. Nitrogen film: the film streams carry N2 only; no O2 and no carbon enters through them.
5. Composition at the sampling plane is fully mixed (forced addition in the last cell, section 3.4), and
   beta_model is reported separately; with L_mix <= 0.07 m, beta_model >= 0.98 for set 2.
6. With `n_bins = 1`, r = 0, q = 0 and the three sections merged into one inlet, the network reproduces one
   adiabatic PSR of the same volume and inlet to 1e-6 in T and in every tracked mole fraction.
7. As the flame-zone volume is scaled up by 1e3, the bank states approach HP equilibrium (T within 2 K).
8. Determinism: the same inputs and config give the same `model_cases.csv` bit for bit (fixed solver
   tolerances, no wall-clock-dependent branches).
9. No per-case hand-set value: `run_crn_cases.py` reads only `cases.csv` and the config.

### 6.3 Acceptance tests (`tests/test_network.py`, synthetic inputs, mechanism `A2NOx_skeletal.yaml`)

Gauss-Hermite nodes and weights against the literal values; `solve_mass_flows` closes every reactor balance for
r in {0, 0.3, 0.6}; invariants 1-4, 6, 7 on one synthetic pilot-and-main case; PFR cascade convergence: the
sampling-plane CO and NO change by < 2 % between 20 and 40 cells; config round trip with the tags; pilot-only
mode (main fuel zero) runs; humidity branch: dry vs 65 % RH changes the H2O channel and not the N2 balance;
run-time: one case in < 5 s on the laptop.

### 6.4 First forward run (the coder's hand-back, no calibration)

All 256 FTIR cases at the defaults, S0 = 0.2, S1 = 0, q = 1 [Guess, starting point]; the README states the
NOx and CO ratios model/measured per fuel and mode, the worst closure, run time, and beta_model. Pass band
for hand-back: NOx within a factor 2 on Jet A pilot-and-main; if it fails, the hand-back reports which
default (volumes, r, q) moves it, and the architect decides. No fitting in this unit (U6 does that).

## 7. Citations per element (D9 condition; tags from `docs/literature/crn_architecture_citations.md`)

| Element | Citation(s) | Tag |
|---|---|---|
| PSR flame zone then PFR burnout | Bragg 1953 as reported by Novosselov 2006 (10.1115/gt2006-90282) | [Recall] founding, Novosselov [Read] |
| Zoning, shared recirculation PSR with recycle | Swithenbank et al. 1973 (10.1016/s0082-0784(73)80059-1); Novosselov 2006; Innocenti 2018 (10.1016/j.fuel.2017.11.097) | [Record]; Innocenti [Read] |
| Banks of PSRs over phi (unmixedness S) | Fletcher & Heywood 1971 (10.2514/6.1971-123); Rizk & Mongia 1993 (10.1115/1.2906750) | [Record] |
| Pilot and main staging as separate sections | Novosselov 2006; Murdock GT2026 (injector description, concentric swirl, bluff body) | [Read] |
| Recycle fed to the pilot root (IRZ) | Philo et al. 2021 (10.1016/j.proci.2020.06.066), IRZ role in stabilisation | [Verified record] |
| PFR chain as PSR cascade | standard discretisation; Fichet 2010 (10.1016/j.fuel.2010.02.010) for the post-flame PFR | [Record] |
| Film stream entrainment e(x) | Ballal & Lefebvre 1973 (slot-film effectiveness, x/s range); no CRN precedent | [Read] physics; CRN use is ours |
| Heat loss via walls | Novosselov 2006 (heat loss in PSR elements) | [Read: abstract] |
| High-pressure NOx validation of PSR elements | Rutar & Malte 2002 (10.1115/1.1492829) | [Record] |

The paper cites only [Read] or [Verified record] entries as read; [Recall] entries are cited through the
secondary source that was read.

## 8. Decisions for the user (answer in one go)

1. **D18 (film is nitrogen):** the data confirm it (section 2.5). Yes closes it. Slot temperature = manifold
   temperature unless you have a better number.
2. **D19 (pilot primary : secondary air split):** (a) default, proportional to the pilot fuel flows (both pilot
   sections at phi_pilot, differing only in fuel temperature); (b) a hardware split from the injector drawings
   or the rig team (the model then has two pilot phis and the sheet's phi_pilot becomes a check). (a) runs now;
   (b) when the number arrives. Recommendation: (a) for the December draft [Medium: with the fuel temperatures
   of the two circuits differing by up to 100 K, the two banks still differ through S(T_f)].
3. **Flame-zone volumes and r (T35):** do quantitative PIV fields exist at the pilot-and-main and pilot-only
   nominal points (zero-axial-velocity surface, reverse mass flux, jet extents)? If yes, who holds them; if no,
   the defaults stand and the Morris table reports their rank.
4. **Optical-access check:** Murdock's 380 x 180 mm against the 4.17 in window section (section 2.1).
5. **Fuel surrogates (D7):** HEFA and GS190 mechanism choice once the certificates are in; until then the
   fuel-transfer hold-out does not run.

## 9. Roles and budget

Architect (this session) owns sections 1-8 and updates them as the unit evolves. One coder (Sonnet, worktree,
~25 turns) implements 6.1-6.3 and runs 6.4; no design decisions, anything unclear goes back here. Verifier
(Opus, did not write the code): invariants 1-9 by measurement, the Gauss-Hermite bins and the mass-flow
closure by hand, the physics of 3.4-3.6; `codex-review` second opinion; no merge without the pass.
Environment: the project has no interpreter with Cantera yet (checked 2026-12-07: system python3 and the
anaconda base lack it; pyproject requires cantera>=3.1); the coder's first step is a project venv with
`pip install -e .` and the mechanism import check from `MECHANISM_PROVENANCE.md` (T36).

## 10. Rulings after the coder hand-back (architect, 2026-12-07; branch worktree-agent-a0fdec02dd2912d4b @ 1446873)

1. Staged solve accepted: banks + R as one cyclic ReactorNet, then the PFR cells marched one by one; the chain
   is feed-forward, so this is exact. `staged=False` keeps the coupled net for the equivalence test.
2. Pressure holding by a PressureController on every reactor's main outflow, tied to a dummy mass-flow
   controller carrying the closed-form flow: accepted (corrections vanish at steady state).
3. Invariant 2 relaxed to 1e-6 relative for C and H (measured 4e-7, set by the 1e-8 drift of the mass-fraction
   sum after `advance_to_steady_state`); O and N at 1e-8 stand.
4. Invariant 3 uses the unrounded derived volumes (4.681039 L); the table in 2.1 is the rounded display.
5. Invariant 8 (determinism) relaxed to 1e-6 relative across processes (measured 5e-9; same class of
   run-to-run spread as the LNG project's DET-1).
6. a_p carried at full precision 0.1362229102 (the sheet-implied value); the 2.2 rounding was display only.
7. Section phi from the mechanism's own stoichiometry (FAR_st 0.0679 for POSF10325); the sheet's phi is echoed
   and used only for the a_p check. Mass flows drive the network.
8. Bin air proportional to w_k / phi_k, renormalised so section fuel and air totals are conserved (bin phi then
   differs slightly from the node at S > 0): accepted; the node is the target, conservation wins.
9. Bin volumes and the R-to-bin recycle in proportion to each bin's fresh mass flow: accepted.
10. Film set 1 entrainment before the PFR start (88 % by x = 0.106 m) lumped into the first PFR cell because the
    flame zone takes the whole window section: accepted for the first run; the scan in section 11 adds
    `flame_zone_fraction_of_window` < 1 so that part of the window section becomes PFR cells with e1(x).
11. "One case < 5 s" not met (11 s at 20 cells, 7 s at 2 cells per segment); the test asserts < 15 s. The cell
    count for production runs is set by the convergence test (section 6.3), not by the default.
12. Runner flags `--fuel`, `--limit`, `--note`: accepted.
13. All non-Jet-A fuels run on the Jet A mechanism with a flag until D7 (unchanged).

## 11. First forward run and its diagnosis (architect, 2026-12-07)

Run: 96 Jet A FTIR cases, S0 = 0.2, S1 = 0, q = 1, defaults; 397 s on 8 workers; closure as in section 10.
Result: pilot-and-main NOx model/measured median 0.124 (range 0.012-0.56), CO 0.0097; pilot-only NOx 0.61,
CO 2.2. Outside the factor-2 band.

Diagnosis (median case 230, P4 9.9 bar, T3 757 K, phi_pilot 1.07): the pilot bins sit at 2040 / 1909 / 1767 K
with tau 1.2-2.1 ms, against an adiabatic flame temperature above 2400 K for phi near 1 at this T3. The cause is
the recycle as specified: r = 0.3 of every bank's outflow (0.18 kg/s of 1680 K lean products from R) returned
to a pilot whose fresh flow is 0.085 kg/s, so the pilot reactors were two-thirds recycled lean products and
burned far lean. The PFR chain then runs at 1360-1450 K (after the lumped film-1 nitrogen), where neither NO
forms nor, at 9 ms, CO survives; the main bank's lean bin (phi 0.25) does not ignite (747 K). Heat loss at q = 1
is negligible here (window wall 0.02 m2 x 100 W/m2/K x 1300 K = 2.6 kW against ~700 kW heat release).

Amendment (section 3.2): recycle split into r_p (pilot) and r_m (main). Scan before any calibration, on 12
Jet A pilot-and-main cases spread over phi_total and T_fuel, 2 cells per PFR segment, 8 workers
(`scripts/scan_stage_a.py`, output `data/processed/crn_stage_a/scan_<hash>/scan.csv` + README):
baseline (r_p 0.5, r_m 0.05, S0 0.2, q 1); r_p 0.2; r_p 0.8; r_m 0; r_m 0.2; S0 0.05; S0 0.4; q 0; q 3;
flame_zone_split PP 0.2 / PS 0.2 / M 0.3 / R 0.3; L_mix 0.15 m; flame_zone_fraction_of_window 0.5;
recycle uniform r 0.3 (the first-run definition, for the record). Report per variant: median and range of
NOx and CO model/measured, median pilot-bin and R temperatures, run time. The architect reads the scan and
sets the defaults for the hand-back run; U6 Morris then does the formal screening.

## 12. Scan result and the quench stream (architect, 2026-12-07; coder commit 1709947)

Scan (12 Jet A pilot-and-main cases, phi_total 0.37-0.52, T_fuel 338-588 K, 2 cells per segment, 341 s):

| variant | NOx model/meas median (min-max) | CO median (min-max) | pilot-bin max T | T_R | T_sample |
|---|---|---|---|---|---|
| baseline r_p 0.5, r_m 0.05, S0 0.2, q 1 | 1.17 (0.51-1.71) | 0.107 (0.05-0.37) | 2502 | 2284 | 1430 |
| r_p 0.2 / 0.8 | 0.86 / 1.43 | 0.106 / 0.11 | 2502 / 2463 | 2053 / 2375 | 1430 |
| r_m 0 / 0.2 | 0.83 / 0.22 | 0.11 / 0.09 | 2525 / 2254 | 2497 / 1948 | 1430 |
| S0 0.05 / 0.4 | 1.25 / 1.20 | 0.065 / 0.11 | 2440 / 2525 | 2284 | 1430 |
| q 0 / 3 | 1.25 / 1.03 | 0.10 / 0.12 | 2510 / 2487 | 2296 / 2260 | 1436 / 1418 |
| zones PP .2 PS .2 M .3 R .3 | 1.35 | 0.11 | 2503 | 2284 | 1430 |
| L_mix 0.15 m | 1.18 | 0.051 | 2502 | 2284 | 1430 |
| flame fraction of window 0.5 | 0.89 | 0.026 | 2501 | 2291 | 1431 |
| uniform r 0.3 (first run) | 0.105 | 0.085 | 2172 | 1773 | 1431 |

Reading. NOx is fixed by the split recycle: the pilot burns at 2440-2525 K and the recirculation zone at
2050-2500 K; r_m is the strongest lever (lean main products into the pilot root kill NOx), then r_p, then the
zone split; S0 and q move NOx by 10-20 % only. Baseline is inside the factor-2 band at the median with the
leanest cases at 0.5: acceptance for NOx met; U6 calibrates S0, S1, q, and r_p, r_m stay flow-field inputs
unless PIV (T35) pins them.

CO is 10x low in every variant and the sampling-plane temperature is 1430 K in every variant: the chain mixes
the film nitrogen into the core cell by cell, so the whole flow sits at 1430 K for 9 ms and oxidises its CO.
Slower entrainment (L_mix 0.15 m) and an earlier PFR start make it worse. The structure cannot produce the
measured CO because it has no cold stream: in the rig the film is a wall layer at 500-650 K that entrains
rich-pilot and main products, and the CO that enters it freezes until the layer has warmed, which happens only
near the probe. Measured CO (median 74 ppm, up to 800 ppm) therefore reflects quenching in the film layer, not
bulk kinetics at the mixed temperature.

Ruling: add a two-stream film model and make it the default (`film_model: two_stream`; the present cascade
stays as `film_model: distributed`).

- Two parallel plug-flow streams along the same x grid and cells: core C (the mixer outflow) and film F.
  F starts at the set-1 slots as pure N2 at the set-1 manifold temperature; at x = 8.61 in the set-2 N2 is
  added to F at its manifold temperature.
- F entrains core gas: by station x the film has taken the fraction e_C(x) = 1 - exp(-(x - x_slot) / L_e) of
  the core mass flow present at the slot; per cell, the increment is transferred from C to F at the core cell's
  state. One-way (the wall layer grows into the core; no film gas returns to the core), reacting in both
  streams (each cell an IdealGasReactor with its own Wall: the film cells carry the segment's wetted wall
  area, the core cells none).
- At the sampling plane C and F merge adiabatically (beta = 1 by the measurement, section 2.5); the reported
  `beta_model` becomes the fraction of core gas that has entered the film, and `T_film_probe`, `T_core_probe`
  are reported.
- L_e is the fourth global parameter (free, pinned by CO; prior [0.1, 2] m; default 0.5 m [Guess]), i.e. the
  mixing-rate parameter k_f of the 04 proposal in length form; the earlier L_mix bound from beta does not
  apply to it because the merge at the probe is forced. Free parameters: S0, S1, q, L_e = 4, as in D9.
- Citations: wall-film entrainment Ballal & Lefebvre 1973 (section 7); quench/film elements in CRNs
  Novosselov 2006 (MIX with wall air), Fichet 2010 (dilution zone); the one-way growth law is our assumption.
- Tests: with L_e -> infinity (no entrainment) the merged state equals the adiabatic mix of the bank outflow
  and the cold N2 (element balance, enthalpy balance to 1e-8); with L_e -> 0 the two-stream model reproduces
  the distributed model with L_mix -> 0 to 1e-4 in every sampling-plane mole fraction; mass, element and
  enthalpy closure across both streams; config round trip.
- Scan to run after the implementation, same 12 cases, 2 cells: L_e in {0.1, 0.25, 0.5, 1, 2} m at the
  baseline, reporting NOx and CO ratios, T_film_probe and T_core_probe. The CO ratio should cross 1 inside
  the range; if it does not, report and stop (the architect decides whether the film layer needs heat loss to
  the liner or a two-way exchange).

Cell count ruling: production `n_cells` = 20 per segment (20 vs 40: CO 0.7 %, NO 2.1 %); the convergence test
asserts < 3 % at 10 vs 20; scans use 2-5 cells and say so.

### 12.1 L_e scan and defaults (architect, 2026-12-07; coder commit 5b3dd57, 68 tests green)

| L_e [m] | NOx model/meas median (min-max) | CO median (min-max) | T_film_probe | T_core_probe | beta_model |
|---|---|---|---|---|---|
| 0.1 | 1.17 (0.51-1.71) | 0.145 (0.07-0.80) | 1429 | 1776 | 0.99 |
| 0.25 | 1.18 | 0.55 (0.24-4.6) | 1395 | 1776 | 0.87 |
| 0.5 | 1.19 | 3.0 (2.3-6.1) | 1308 | 1776 | 0.64 |
| 1.0 | 1.19 | 6.1 (1.0-11) | 1165 | 1776 | 0.40 |
| 2.0 | 1.20 | 2.9 (0.4-6.7) | 1004 | 1776 | 0.22 |

NOx is independent of L_e (it is made upstream); CO crosses the measured level between 0.25 and 0.5 m and is
non-monotonic beyond 1 m (a very slow film entrains little CO at all). Log-linear interpolation of the medians
gives the crossing at L_e = 0.34 m. Ruling: default `l_e_m` = 0.35 (tag: "from the 2026-12-07 scan, U6
calibrates"); production cells 20 per segment (20 vs 40: CO 0.4 %, NO 0.1 %), the convergence test at 10 vs 20
asserts NO < 3 %, CO < 5 % (measured 0.2 %, 3.8 %). Coder choices accepted: entrained increment taken at the
core cell-inlet state; cell volume split by volumetric flow; set-2 N2 into the first F3 film cell; instant
adiabatic merge; the coupled `staged=False` path keeps the distributed model (test path only). Enthalpy closure
asserted at 1e-7 (measured below it, value not recorded; verifier to measure). Hand-back run (6.4) at these
defaults on the 96 Jet A cases, then the verifier.

## 13. Verifier report and rulings (architect, 2026-12-07; verifier on fd53760)

Verdict FAIL for merge, physics sound. Verified by measurement: recycle closed form to 2.6e-16; volumes to
3.7e-16; film reservoirs N2 only at the manifold temperatures; per-reactor mass 5.6e-9; equivalence 3.1e-9;
equilibrium limit 0.001-0.135 K; determinism 1e-11 in T; enthalpy closure at q = 0 and L_e 0.35 of 2.9e-9; the
two-stream film follows section 12 on every element; NO is made entirely in the pilot banks and R (1530-2580
ppm, R 2360 ppm; main bins 0-23 ppm; the chain adds none); at q = 0 the sampling-plane T is within 1 K of the
equilibrium of everything including the film. Codex produced no output in 25 min (no out-of-family opinion).

Blocking, one cause: `march_two_stream` hands each cell's measured PressureController outflow (m + K(p - p4),
residual up to 5.4e-9 per cell) to the next cell; the residuals sum over 120 cells to the 1.1e-8 sampling-plane
mass error and the 1.7e-8 / 1.1e-8 O and N errors. Ruling 13.1: carry the closed-form flow from cell to cell;
tolerances stay as ruled (sampling-plane mass 1e-10, O/N 1e-8); the tests must run the invariant at 20 cells.

Ruling 13.2 (bins): ruling 10.8 is reversed. Weights go on AIR mass: air_k = w_k x air_section, fuel_k = w_k x
phi_k x air_section x FAR_st, which gives the nodes exactly and conserves the air total exactly; the fuel
total is then conserved only to first order in S (Σ w_k phi_k = phi_mean for the symmetric 3-point rule, so it
is exact for Gauss-Hermite) and is asserted to 1e-12. Rationale: with weights on fuel every bin phi was
scaled by (1/3)/(1 - 3 S^2) + 2/3 (+4.5 % at S = 0.2, +31 % at 0.4), confounding S with the mean phi in U6.

Ruling 13.3: `ct.Solution` parsed once per process, not per case; dead code in `march_chain` removed; film
streams looked up by name (`set1`, `set2`), not by list position.

Ruling 13.4 (pilot-only CO, 48x high; measured on case 445): the pilot at phi 1.96 makes 7-11 % CO and the
volumeless mixer quenches it with 95 % of the main air at T3 to 1000 K, where it freezes. This is the
structure, not a bug; Stage A ships with it and the paper reports pilot-only CO as a bound conditional on the
quench representation (section 5 claims). Stage B trigger (iii) now reads: pilot-only CO; candidate fix a
finite-volume quench mixer (the main air entrained into the pilot products over a length, same law as the
film). Task T44.

Ruling 13.5 (run time): 17 min for 256 cases at 20 cells is accepted for the hand-back; U6 runs at the cell
count the convergence test allows and in parallel.

After the fixes: tests green at 20 cells for invariants 1-2, hand-back run (6.4) repeated on the 96 Jet A cases,
verifier re-measures invariants 1 and 2 only, then merge (T40).

### 13.6 Closure floor, measured (coder, 2026-12-08; nothing committed, HEAD 03f4752)

Renormalising every bank, R, mixer and cell state (Y / sum Y, closed-form flows kept, closure computed on the
raw flows) changes the element closure by < 1 % (case 18: O 1.45e-8 -> 1.44e-8). The residue sits in the
flame-zone banks: after `advance_to_steady_state` each reactor's mass-fraction sum is off by 2.3-3.1e-8 (pilot
bins), 0.7-1.6e-8 (main bins), 2.4e-8 (R); the flow-weighted mean, 1.4e-8, equals the O and N error, and the
same absolute drift on the fuel-carbon share gives the 4e-7 on C and H. It is one solver floor, not a model
error; NO and CO at the probe are unchanged to five digits by the renormalisation. Options: (a) rule the
tolerance for O and N to 2e-8 (C/H stay 1e-6) and have the verifier re-measure and pass; (b) have the coder
try a final `net.advance` with tighter tolerances after the steady-state solve to pull the drift down, then
re-verify. Decision with the user (T40).

### 13.7 Merge ruling (2026-12-08)

User decision (T40): an element closure below what the FTIR can resolve is acceptable, with the error it buys
tracked. Tolerance for O and N set to 2e-8; C and H stay 1e-6; every run writes the per-case closure columns
(`closure_element_*_rel`, `closure_mass_*`) and the README reports the worst values, so the floor is carried as
a stated model uncertainty (relative 1e-8 on exhaust composition, 1e-6 on the fuel-carbon species; negligible
against the FTIR's ~1e-2). Verifier second pass on 03f4752: PASS under these tolerances (cases 18 / 45 / 228:
plane mass 4e-16, O 1.45e-8 / 9.2e-9 / 1.13e-8, N 8.8e-9 / 5.7e-9 / 6.9e-9, C/H 3.5-4.4e-7; bin phi = node to
2e-16; 26 network tests green). Two non-blocking test gaps to close after the merge: the 20-cell test asserts
O/N at 1e-8 (should be 2e-8) and does not assert the per-reactor mass. Merged into codex/init.

## 14. Recirculation return split and zone volumes from the literature (architect, 2026-12-08; scout T46)

Source: `docs/literature/comrad_flowfield_inputs.md` (Philo et al. 2023 Fuel 354:129142 [Read]; Hodge 2025;
McDonald 2021; Murdock GT2026). No reverse mass flux, no Dj in mm, no swirl number exists in the user's library;
Philo 2021 PCI and the Philo thesis are not in Zotero (T49).

Two statements with model consequences [Read, Philo 2023 section 4.1]: "In the IRZ, combustion products from the
pilot flame mix with the reactants for the main flame, which pre-heats the main reactants and helps ignite and
stabilize the main flame"; the CRZ "supplies high-temperature combustion products to the base of the pilot
flame". The spec's R returned only to the pilot banks (CRZ path); the IRZ path to the main reactants was
missing, which is why the lean main bin (phi 0.25) never ignites (verifier, section 13) and its fuel reaches the
mixer unburnt.

Ruling 14.1 (topology): R's outflow is split: fraction `r_back_main` to the three main-bank inlets in
proportion to their fresh mass flow (IRZ path), the remainder to the pilot banks as before (CRZ path).
Default r_back_main = 0.5 [Guess; Morris range 0-1]. Closed-form mass balance extended accordingly; the
equivalence test (r_p = r_m = 0) is unchanged; a new test checks that with r_back_main = 1 the pilot banks receive
no recycle and the main banks receive all of it.

Ruling 14.2 (volumes; scout's geometric brackets with Dj = 20-30 mm as the unknown): pilot + main flame
0.04-0.15 of the window section, IRZ 0.01-0.03, CRZ inside the window 0.02-0.14, so flame zone + recirculation
together 0.07-0.32 of the window and the rest is post-flame within the window with the film still entraining.
New defaults: `flame_zone_fraction_of_window` 0.4 [Guess], `flame_zone_split` PP 0.15, PS 0.15, M 0.30, R 0.40
of that (i.e. PP 0.06, PS 0.06, M 0.12, R 0.16 of the window). Morris ranges: fraction 0.2-0.8; R share 0.1-0.5;
V_PP <= V_M. The old defaults (fraction 1.0; 0.1/0.1/0.4/0.4) stay reachable for the record.

Ruling 14.3 (scan after the change, 12 Jet A pilot-and-main cases + the 9 pilot-only, 2 cells): new defaults;
r_back_main 0, 0.25, 0.75, 1.0; old volumes with the new topology; report NOx and CO ratios per mode, the main-bin
temperatures (does M3 ignite), T_R, beta. The architect sets the hand-back defaults from it and U6 takes the
ranges.

T49 (user): the pilot injector exit diameter Dj in mm (every published length is x/Dj), and whether Philo
2023's mean velocity fields (cases A-1 to E-2) can be obtained from the Slabaugh group: integrating the negative
axial velocity would give the reverse flux, i.e. r_p and r_m, directly.

### 14.4 U4b hand-back and rulings (coder branch worktree-agent-a000e463a6cffa781 @ 3e837e2, 81 tests)

Closed form with b = r_back_main: m_R = (r_p P + r_m M) / (1 - r_p (1 - b) - r_m b), reducing to the section-11
form at b = 0. Scan (12 pilot-and-main + 9 pilot-only of config 7, 2 cells): with the section-14.2 volumes,
pilot-and-main NOx 0.92-0.96 and CO 0.90-0.93 of measured at every b (CO range 0.43-14 with one outlier case);
with the old volumes 1.18-1.26 and 1.13-1.14. T_M3 rises 745 -> 987 K from b = 0 to 1 but never ignites (no
PSR at phi 0.25 should); its fuel burns out in the core within three cells (section 13), so "M3 ignites" is
dropped as a criterion. Pilot-only unchanged (NOx 0.45, CO 34-38x; T44). Rulings: 14.4.1 the section-14.2 volumes
and b = 0.5 stay the defaults; b, r_p, r_m and the volumes go to Morris (U6) with the ranges of
`calibration.md` section 4. 14.4.2 coder choices accepted: `recycle: uniform` and a float `r` imply b = 0; a YAML
without the key gets 0.5; `r_back_main` > 0 without main fresh flow raises. 14.4.3 the pilot-only set has two
injector configs (config 7: 9 cases; config 8: 7 cases); U6 carries `config` as a factor in every table and T54
asks the user what CONFIG 1-8 denotes. 14.4.4 silence the `equilibrate("HP")` warning above 2000 K by
initialising from a bounded guess (cosmetic; coder follow-up in U6's worktree).

Ruling 14.4.5 (verifier PASS on 3e837e2, 2026-12-08): closed form matched to 3e-16 on case 548 for three (r_p,
r_m, b) triples; b = 1 routes all of m_R to M1-M3; shipped config closes at 20 cells (plane mass 1e-16, reactor
5e-10, O 1.28e-8, N 7.9e-9, C/H 3.7e-7); 36 network tests green. Wording corrected per the verifier: the
section-14.4 ratios are medians (per-case NOx 0.35-1.38, CO 0.43-14.8); "M3 never ignites" holds for the new
volumes (5/12 with the old volumes at b = 0.5); the new volumes move pilot-only slightly (NOx 0.33 -> 0.45, CO
39-44x -> 34-38x). Pre-existing defect for U6's coder: `solve_mass_flows` divides by a pilot section's fresh flow,
so cases with zero pilot-secondary fuel (535, 540, 617, config 8, no FTIR) raise ZeroDivisionError; guard it
(a section with no fresh flow gets no recycle and no bank). Merged into codex/init.


## 15. Solver cost (T61)

Setup: the 20 cases of `calibration/2026-12-08_c1fc4e6/morris_subset.csv`, 10 cells per segment, S0 0.353, S1 -0.002, q 2.289, L_e 0.524, `configs/crn_stage_a.yaml`, one fresh process per case, OMP_NUM_THREADS=1, CPU = `time.process_time` (machine loaded, so wall times are not used). Raw per-case CSVs: t61_before.csv, t61_after.csv, t61_tol8.csv, t61_tol7.csv (job tmp dir, not in the repo).

**Refactor.** `_cell_steady` built about 7 Cantera objects per cell (upstream, 3 sink reservoirs, reactor, wall reservoir, `ReactorNet`; Solution clones about 18 ms each). `_CellStream` now builds them once per stream (core C, film F) and resets TPY, volume, flow and pressure coefficients and wall area per cell. A fresh `ReactorNet([reac])` is still created per cell (reusing the net via `reinitialize` carried solver history and gave larger differences). Equations and integration are unchanged.

**Result.** Median CPU per case 21.3 s before, 13.3 s after (median speed-up 1.61x, range 1.34-1.93x). Max relative difference before vs after over the 20 cases: EI_NOx 5.8e-10, EI_CO 2.2e-9, T_sample 3.6e-10, T_M3 0; the largest of any non-closure column is tau_F1_05_C at 3.9e-7 (the cell residence time mass/mdot, converged only to the steady-state tolerance). Acceptance criterion (architect, after the verifier's pass): 1e-8 relative on EI, T_sample, T_M3 and mole fractions, with an absolute floor of 1e-13 for trace species. The verifier measured that the old code itself differs between two fresh processes by 1e-10 to 1e-9, and that a 1e-12 relative perturbation of a cell inlet temperature moves outputs by the same order, so the before/after differences are integrator round-off (rtol 1e-9), not a model change. Species: X_* differ by at most 1.04e-8 relative; X_UHC of case 654 differs by 6.4e-15 absolute (trace value, below the floor). The `closure_*` diagnostics (values 1e-9 to 1e-11, round-off) change by up to 35 % relative and are excluded.

| case | CPU before [s] | CPU after [s] | speed-up |
|---|---|---|---|
| 65 | 20.2 | 13.3 | 1.52 |
| 34 | 22.5 | 14.5 | 1.56 |
| 47 | 21.5 | 13.4 | 1.60 |
| 50 | 19.5 | 11.3 | 1.73 |
| 428 | 20.9 | 12.5 | 1.68 |
| 628 | 22.2 | 13.8 | 1.61 |
| 569 | 20.4 | 12.2 | 1.67 |
| 624 | 21.4 | 14.5 | 1.47 |
| 563 | 21.1 | 12.8 | 1.64 |
| 654 | 20.1 | 10.5 | 1.93 |
| 621 | 21.7 | 14.4 | 1.51 |
| 18 | 21.2 | 12.6 | 1.69 |
| 527 | 23.2 | 13.3 | 1.74 |
| 596 | 20.5 | 13.9 | 1.48 |
| 593 | 22.1 | 13.7 | 1.61 |
| 494 | 21.3 | 13.1 | 1.63 |
| 445 | 24.9 | 18.6 | 1.34 |
| 478 | 21.4 | 14.0 | 1.53 |
| 577 | 20.9 | 12.8 | 1.63 |
| 581 | 20.5 | 12.8 | 1.60 |

**Tolerance study (bank solve only; per-cell solves keep 1e-9/1e-15).** New optional config block `solver: {rtol, atol}` (defaults 1e-9, 1e-15; defaults NOT changed). Differences are against the default-tolerance refactored run.

| rtol, atol | max abs d ln EI_NOx | max abs d ln EI_CO | max abs dT_sample [K] | T_M3 > 1200 K flips | median CPU [s] |
|---|---|---|---|---|---|
| 1e-9, 1e-15 (default) | 0.00e+00 | 0.00e+00 | 0.00e+00 | 0 | 13.3 |
| 1e-8, 1e-13 | 4.26e-08 | 1.46e-08 | 4.68e-07 | 0 | 10.6 |
| 1e-7, 1e-12 | 6.54e-08 | 2.74e-08 | 1.44e-06 | 0 | 8.8 |

Three of the 20 cases have T_M3 > 1200 K at the default; none flips. Loosening to 1e-7/1e-12 changes EI by less than 7e-8 (log) and T_sample by 1.4e-6 K and saves about a third of the CPU; the decision on the default is the architect's.

**Per-stage calibration tolerances.** `configs/calibration.yaml` `solver:` sets rtol/atol per stage (screening 1e-7/1e-12, fit 1e-7/1e-12, final 1e-9/1e-15; spec calibration.md section 6). `ModelRunner(stage=..., solver=...)` passes them as the config overrides `solver_rtol`/`solver_atol` (`calibration/overrides.py`); the used values are recorded in `fit.json`, `final_run.json` and the screening `run.json`. Outside the calibration the network default is unchanged. The `solver` block of the network config applies to the net built in `build_network`: the bank solve when staged=True, the whole coupled chain when staged=False.

## 16. Mechanism-vs-network diagnostic (T65; architect 2026-12-09; D21 decided B)

**Question.** The lean pilot-and-main branch (phi <= 0.41: model CO 3-11x the measurement, NOx 0.3-0.9x) and
pilot-only (CO 20-50x, NOx 0.2-0.7x) are structurally wrong (D21). Is the lever the skeletal mechanism or the
network's quench structure? The answer decides the Results 4 wording, the D21 fallback (D) and the Stage B scope (T44).

**Cases (17, fixed by the architect from `residuals_final.csv` of run 2026-12-08_c1fc4e6, spanning fuel, config
and fuel-temperature level).** Lean P+M: 65, 60, 260, 229, 45, 236, 313, 271, 527, 33. Nominal (phi 0.45-0.6, model
within a factor 2): 561, 245, 601, 429. Pilot-only: 445, 502, 576. Parameters fixed at theta* of the first fit for
every variant: S0 0.353, S1 -0.002 per K, q 2.289, L_e 0.524 m. Cells and tolerances: the same for every variant
(the `run_crn_cases.py` defaults; the coder records which), and the baseline is re-run under them, so each
comparison is like with like.

**Variants.** One config file each under `configs/diagnostics/t65_<name>.yaml`, differing from
`configs/crn_stage_a.yaml` only in the named keys (no code change anywhere in `src/`):

| # | name | change | tests |
|---|------|--------|-------|
| 0 | baseline | none | reference |
| 1 | mech_detailed | `mechanism: mechanisms/A2NOx_detailed.yaml`: the detailed HyChem A2 NOx model (201 species, 1589 reactions; A2NOx.txt + therm.txt from the Stanford site, URLs in `mechanisms/MECHANISM_PROVENANCE.md`), converted with `ck2yaml --permissive` as the skeletal one was; provenance appended (date, URLs, sha256 of the downloads, command, counts); fuel species stays `POSF10325` | mechanism |
| 2 | single_stream | `defaults.film_model: distributed`, `l_mix_m: 0.001` (the film N2 mixes into the core in its first cell: no separate cold film stream) | quench structure |
| 3 | adiabatic_duct | segments F1-F3 `wall_area_m2: 0.0` (window wall unchanged) | heat loss |
| 4 | entrain_fast | L_e 0.262 m (half: twice the entrainment rate) | film entrainment |
| 5 | entrain_slow | L_e 1.048 m (double) | film entrainment |

If one case of variant 1 runs longer than 30 min, stop that variant, record the wall time and report; do not
loosen tolerances to make it fit.

**Outputs** under `data/processed/diagnostics/<date>_t65/`: one run folder per variant (as `run_crn_cases.py`
writes it), `summary.csv` (case, variant, mode, phi_metered, t_fuel_k, ei_co_meas, EI_CO_model, co_ratio,
ei_nox_meas, EI_NOx_model, nox_ratio, wall_s), `summary.md` with the per-group medians (lean, nominal, pilot-only)
of co_ratio and nox_ratio per variant and each variant's CO change relative to the baseline per group, and
`lean_co_by_variant.png` (CO model/measured per case, one line per variant, log axis). Measured EI from the
U3 run named in `configs/calibration.yaml` (`u3_run`), never the sheet.

**Decision rule (fixed before the run).** (a) The mechanism is excluded as the lever if the lean-group median CO
moves by less than 20 % from variant 0 to 1 while the nominal group also stays within 20 %. (b) A network variant is
"the lever" if it brings the lean median CO ratio within a factor 1.5 of 1 without pushing the nominal median
outside a factor 1.5. (c) If no variant does, the missing structure (local extinction and strain near blow-off,
spec 13.4) is the candidate: D21 fallback (D) and T44 Stage B apply, and Results 4 states the lean branch as a
model limit.

**Exit temperature (iii).** `cases.csv` has `exit_temperature_k` at 340-400 K for all 17 cases, with the
quench-stage mass flows populated: it is the post-quench exhaust temperature and cannot check the combustor exit;
`t4_adiabatic_k` is computed, not measured. No usable measured combustor-exit or probe-inlet temperature exists in
the processed data. Open to the user: is there a probe-inlet or combustor-exit thermocouple among the raw TDMS
channels (`configs/tdms_channels.yaml` is the place to look first)?

**Records.** Results go into subsection 16.1 below (coder), a `docs/findings.md` row F9, and the T65 todo row.

### 16.1 Results (coder, 2026-12-09)

Run folder `data/processed/diagnostics/2026-12-09_t65/` (one run folder per variant, `summary.csv`, `summary.md`, `lean_co_by_variant.png`; not in git, `data/processed/` is ignored). All numbers below are from `summary.csv` / `summary.md` there. Measured EI from the U3 run `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`. Parameters theta*: S0 0.353, S1 -0.002 per K, q 2.289; L_e 0.524 m except entrain_fast 0.262 m and entrain_slow 1.048 m (command line `--L_e`).

Cells and tolerances (same for every variant, the `run_crn_cases.py` / config defaults, no override): 20 cells per PFR segment (F1, F2, F3), 3 bins per flame-zone section, solver rtol 1e-9, atol 1e-15 (`network.py` RTOL, ATOL and the config default). 17 cases, 8 workers, 0 failed cases in every variant. Wall time is the total for the 17 cases; the longest single case is in `summary.csv` (`wall_s`): baseline 33 s, mech_detailed 196 s (well below the 30 min limit, no variant stopped).

Medians of model/measured (groups: lean = 10 cases, nominal = 4, pilot-only = 3):

| variant | wall time [s] | lean CO | lean NOx | nominal CO | nominal NOx | pilot-only CO | pilot-only NOx | failed cases |
|---|---|---|---|---|---|---|---|---|
| baseline | 59 | 3.37 | 0.737 | 0.924 | 1.03 | 19.2 | 0.59 | 0 |
| mech_detailed | 387 | 3.56 | 0.722 | 0.958 | 1.02 | 19.3 | 0.482 | 0 |
| single_stream | 108 | 4.51 | 0.719 | 0.00345 | 1.02 | 96 | 0.405 | 0 |
| adiabatic_duct | 47 | 3.42 | 0.737 | 0.842 | 1.03 | 19.2 | 0.59 | 0 |
| entrain_fast | 45 | 5.25 | 0.734 | 0.0989 | 1.03 | 35.6 | 0.588 | 0 |
| entrain_slow | 44 | 0.875 | 0.739 | 1.79 | 1.04 | 10 | 0.591 | 0 |

CO change relative to baseline (median co_ratio of variant / median co_ratio of baseline - 1):

Detailed mechanism (variant 1): `mechanisms/A2NOx_detailed.yaml`, 201 species, 1589 reactions, provenance in `mechanisms/MECHANISM_PROVENANCE.md`.

Decision rule applied literally:

- (a) mechanism excluded if |lean CO change| < 20 % and |nominal CO change| < 20 %: lean +5.7%, nominal +3.7% -> MET.
- (b) single_stream: lean median CO ratio 4.51 (within factor 1.5 of 1: False); nominal median CO ratio 0.00345 (within factor 1.5: False) -> not a lever.
- (b) adiabatic_duct: lean median CO ratio 3.42 (within factor 1.5 of 1: False); nominal median CO ratio 0.842 (within factor 1.5: True) -> not a lever.
- (b) entrain_fast: lean median CO ratio 5.25 (within factor 1.5 of 1: False); nominal median CO ratio 0.0989 (within factor 1.5: False) -> not a lever.
- (b) entrain_slow: lean median CO ratio 0.875 (within factor 1.5 of 1: True); nominal median CO ratio 1.79 (within factor 1.5: False) -> not a lever.
- (c) applies if no variant qualifies under (b).

Reading of the rule: for (b) the nominal criterion was applied to the nominal-group median CO ratio (the rule says "the nominal median"; CO is the quantity the lean criterion uses). The nominal NOx medians (1.02-1.04 in all variants) are inside a factor 1.5 in every variant, so the result does not depend on that choice. **Outcome: (a) is met (mechanism excluded as the lever), no network variant meets (b), so (c) applies** (missing structure: local extinction and strain near blow-off, spec 13.4; D21 fallback (D); T44 Stage B). Closest to (b) on the lean group: entrain_slow (lean CO median 0.875) but it moves the nominal CO median to 1.79.

### 16.2 Architect reading (2026-12-09; medians recomputed independently from `summary.csv`, they agree with 16.1)

1. **The mechanism is not the lever.** The detailed 201-species model moves lean CO by +6 % and nominal CO by +4 %,
   both far inside the 20 % criterion; pilot-only NOx drops from 0.59 to 0.48 (the NNH path and the fuller N chemistry
   lower NOx further, so the skeletal set is not the reason pilot-only NOx is low either). The skeletal mechanism stays.
2. **The film entrainment length is the lever for lean CO, but one value cannot serve both regimes.** Doubling L_e to
   1.05 m brings the lean median CO ratio from 3.4 to 0.88 while the nominal median rises from 0.92 to 1.8 (per case
   0.9-2.9). Halving it does the opposite (lean 5.3, nominal 0.10). The lean cases themselves spread from 0.2 to 3.5
   at L_e 1.05 m, with the hot-fuel cases (T_fuel 585-590 K: cases 60, 260, 313, 33) still 1.5-3.5x high. So the
   lean branch needs a slower, and probably condition-dependent, quench than the nominal branch; a single L_e fitted
   on all cases is a compromise that degrades the regime the paper's claims rest on. This is the structural network
   limit D21 anticipated: branch (c).
3. **Heat loss and the single-stream picture are not the issue.** The adiabatic duct changes lean CO by 2 %; mixing
   the film in at once (single_stream) freezes CO completely in the nominal cases (ratio 0.003) and makes lean and
   pilot-only worse, which confirms that the two-stream film is the right structure and the open question is its rate.
4. **Lean NOx (0.72-0.74) and pilot-only NOx (0.4-0.6) do not respond to any film variant**, as Morris (F8) predicted:
   they sit with the recirculation inputs (r_m, flame-zone fraction, r_back_main) and the pilot air split, not with the
   fitted parameters. Pilot-only CO stays 10-96x in every variant: a quench-mixer problem (13.4, T44), not a film one.
5. **Consequences.** (i) D21: the fallback (D) is triggered by the rule in section 16; the user decides whether the
   re-fit excludes phi <= 0.41 (17 of the 77 CAL cases, all Jet A: 6 at 366 K, 11 at 589 K) or runs as (B) on all
   cases first. (ii) Results 4 wording: the lean branch is a model limit with a localized cause (film entrainment rate),
   not a chemistry deficiency; T65 is the evidence. (iii) T44 Stage B for the journal version: a condition-dependent
   entrainment rate (L_e as a function of the film-to-core momentum or velocity ratio, which changes with the main air
   flow and P4) is the first candidate, before the pilot-only quench mixer. (iv) T65 (iii), the exit-temperature check,
   remains open: the thermocouple in the data is post-quench (340-400 K); the user is asked whether a probe-inlet or
   combustor-exit thermocouple exists among the raw TDMS channels.
