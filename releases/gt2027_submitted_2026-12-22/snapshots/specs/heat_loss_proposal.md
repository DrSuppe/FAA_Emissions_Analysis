# Heat loss through windows and walls: scoping (T128 / D38)

Status: scoping, 2026-12-15. Read-only analysis, with no code change and no model run. The numbers come from the
stored Stage B / E1 zone-budget runs (`docs/analysis/reviewer_2026-12-15/zone_budget_elements.csv`, q = 2,
10 cells), from `data/processed/cases.csv`, and from one Cantera HP-equilibrium check. Case 244 is the typical case
(Jet A, config 3, p4 9.56 bar, phi 0.47, T_fuel 363 K).

**Bottom line.**
- Replacing the flame zone's convective loss with gas radiation adds about 1-2 kW to the pilot zone. That lowers the
  pilot temperature by about 3-7 K (up to about 15 K if the pilot flame is sooty).
- This lowers exit NOx by about 2-9 % before a refit. r_m and S absorb a level shift like that in the refit.
- The loss barely moves with fuel temperature. It is not part of the fuel-temperature effect.
- Recommendation: next batch, not before the 12-21 draft.

## 1. How the network treats heat loss today

- **Mechanism.** Every reactor that loses heat has a Cantera `Wall` to a reservoir at a fixed wall temperature:
  Q = U A (T_gas - T_wall), with U = q * h_ref and h_ref = 100 W/m2K (`configs/crn_stage_b.yaml`, "[Guess] sets
  the scale of q only"). The code is `network.py:580-587` (`add_wall`), `:497` (the isolated-PSR ignition check),
  and `:803-806` / `:967` (`_CellStream`, the two-stream march). There is no radiation term (Cantera's `Wall.emissivity`
  is left at 0).
- **Which reactors get a wall, and how much area.**
  - Flame-zone reactors (pilot PP/PS, main M bins, R) each get `window_wall_area_m2` (0.0201 m2) times their volume
    share of the window section (1.488e-3 m3). The wall is at `window_wall_temperature_k` = 900 K [Guess].
  - Post-flame window cells W share (1 - f) x 0.0201 m2 at 900 K. Duct segments F1 / F2 / F3 have 0.0122 / 0.0052 /
    0.0397 m2 at 600 K [Guess].
  - In the two-stream film model the wall sits on the film stream only. The core is adiabatic (1792 K flat in
    case 244).
- **What q = 2 means.** U = 200 W/m2K. The value comes from Dittus-Boelter in the window duct, about 166 W/m2K
  (q of about 1.7) [Medium], plus about 85 W/m2K equivalent for gas radiation (emissivity about 0.2) [Low],
  shaded down because the N2 film shields the walls (crn_stage_b.md section 3).
  - So q is a lumped convection-plus-radiation coefficient that is linear in T, applied everywhere at the same U.
  - The D27/U9 fits put q at its 3.0 bound. Stage B fixes it at 2.0. The fit_drift report shows that NOx falls about
    12-13 % going from q 3 to 8, so q has been acting as a NOx-level proxy.
- **Magnitude at q = 2, case 244** (computed as U A (T - T_wall) from the stored element temperatures [Verified:
  arithmetic on zone_budget_elements.csv]):

| segment | Q [kW] |
|---|---|
| pilot PP+PS (6 reactors, 2232-2502 K) | 0.73 |
| R (2192 K) | 0.83 |
| main bins | 0.34 |
| W film cells | ~0 |
| F1 / F2 / F3 film (contraction and duct) | 1.12 / 0.56 / 4.57 |
| **total** | **8.2** |

  The thermal input is 814 kW (246 kW of it pilot), so the total loss is about 1 % of the input. Flame-zone
  reactors lose 1.9 kW and the duct 6.3 kW. Cases 237 and 245 agree to within 0.3 kW.

- **Inconsistency to flag.** 0.0201 m2 is less than the geometric side-wall area of the window section,
  2 x (141.5 + 99.3) mm x 106 mm = 0.051 m2, plus the 0.014 m2 injector face. Possibly it counts only the two quartz
  panes, but that is [unverified]: the config tags the geometry "from memory, confirm before the paper".

## 2. Physical losses by segment

### 2.1 Radiation from the flame zone (through and into the quartz windows)
- **Why radiation dominates there.** The set-1 N2 film is 0.196 kg/s, a third of the air flow, at about 594 K. It
  enters at the injector plane on all four walls, so over the 106 mm window section the near-wall layer is cool N2.
  The model's own W film cells stay at 811-980 K.
  - Convection from the flame gas to the window is therefore largely blocked [Medium].
  - Radiation passes through N2, which is transparent. So the model's direct convective wall on the pilot and R
    reactors is the wrong mechanism. The right one is gas (and soot) radiation.
- **Gas emissivity.** Products at phi of about 1 and 10 bar have X_H2O 0.12 and X_CO2 0.11 [Verified: Cantera
  equilibrium, A2NOx mechanism]. That is about 1.1 atm partial pressure each. The mean beam length is
  L_m = 3.4-3.6 V/A, about 0.065 m, so pL is about 7 atm cm each.
  - Hottel/Leckner charts give eps_g of about 0.10-0.20 at 2200-2400 K, including the pressure correction [Medium:
    chart values recalled, not read off the source].
  - Lefebvre's liner formula, eps_g = 1 - exp(-290 P L (q_far l_b)^0.5 T^-1.5) with P in kPa, gives 0.15 for a
    non-luminous flame (L = 1) and 0.25 for the kerosene luminosity factor of about 1.8. Inputs: P 955 kPa, q_far
    0.07, l_b 0.064 m, T 2400 K [Medium: arithmetic Verified, correlation form recalled and unverified].
  - Working range: eps 0.1-0.2 for a non-luminous flame.
- **Soot.** Soot emissivity is eps_s = 1 - exp(-3.72 C0 f_v T L / C2), with C0 about 7 [unverified, Modest].
  - f_v = 0.1 ppm gives 0.03. f_v = 1 ppm gives 0.24.
  - f_v in the pilot is unknown. The pilot runs at phi about 1.04 from a liquid spray, so a luminous pilot is
    plausible [Guess].
  - The PIV/chemiluminescence images or the smoke number would settle it.
- **Transmission band and view factor.**
  - Fused silica transmits about 0.2-3.5 um [Medium: vendor data recalled]. That passes the H2O 1.4/1.9/2.7 um bands
    and most of the soot continuum (about 85 % of a 2400 K blackbody lies below 3.5 um). It blocks CO2 4.3 um and
    H2O 6.3 um.
  - What quartz absorbs heats the window. The window re-emits only (1000/2400)^4, about 3 %, back.
  - So for the gas energy balance, the band changes only where the heat ends up (outside the rig, or in the quartz
    and frame). It does not change how much the gas loses [Medium].
  - The view factor from the flame zone to its enclosure is 1. The share that reaches the quartz panes, rather than
    the metal frame, matters only for the window temperature.
- **Order of magnitude.** Q = eps sigma (T^4 - T_w^4) A, with the enclosure area (side walls plus injector face,
  0.065 m2) shared by volume like today's wall area [Verified arithmetic, inputs as tagged]:

| zone | today (convective, q = 2) | radiation, eps 0.1 | radiation, eps 0.2 | sooty, eps about 0.4 [Guess] |
|---|---|---|---|---|
| pilot PP+PS | 0.73 kW | 1.5 kW | 3.0 kW | about 6 kW |
| R | 0.83 kW | 1.3 kW | 2.7 kW | about 5 kW |
| whole window section (pilot, M, R, W) | about 1.9 kW | about 4-5 kW | about 8-10 kW | about 15-20 kW |

  The optically thin volumetric form, 4 sigma kappa_P V T^4, gives about 20 kW for the pilot alone. It is an upper
  bound only: kappa L is about 1, and the pilot also sees hot R and M gas around it [Low].

### 2.2 Convection to the water-cooled walls (contraction F1, duct F2/F3)
- Dittus-Boelter (Nu = 0.023 Re^0.8 Pr^0.4; Incropera) in the 0.117 m duct gives h of about 166 W/m2K at 1700 K
  [Medium, crn_stage_b.md section 3].
- The film stream there is 800-1250 K against a metal wall at 600 K [Guess; water at 306-370 K is behind the
  metal]. The model gives 6.3 kW. A hotter wall (700-800 K) would roughly halve that. An unfilmed core-to-wall
  path would add 5-10 kW.
- This loss sits downstream of the flame zone. It moves the sample temperature and CO burnout, not NO formation
  (the post-flame duct makes about 1 % of the NOx, F28).

### 2.3 Measured heat removed by the water
- `cooling_water_heat_rejection_btu_s` equals the total flow x cp x (T_exit,dump - T_in) exactly (case 244:
  0.250 kg/s, dT 62.9 K, 65.7 kW) [Verified: computed]. There is one total flow and three exit temperatures. No
  per-circuit flow is recorded.
- Case 244 exit temperature rises: contraction 12.8 K, downstream optical 19.6 K, exhaust dump 62.9 K. The dump
  exit is warmer than the other two in 84-91 % of clean rows, but optical exceeds contraction in only 55 %. That is
  consistent with contraction and optical in parallel, merging before the dump, but the plumbing is unknown.
- Combustor walls only (contraction plus downstream optical):
  - about 11 kW with three equal parallel flows
  - about 13-20 kW if the full flow passes through both, then the dump [Low: plumbing assumed]
  - against the model's F1-F3 loss of 6.3 kW
- **Missing data.**
  - The per-circuit water flows, or the plumbing map (series or parallel).
  - Whether the window section (0-106 mm) is water-cooled at all. No circuit is named for it. Window radiation
    leaves through the quartz or into the frame and is probably not in any water reading.
  - So the water data can bound the duct loss but not the flame-zone loss that matters for NOx.
- The coolant heat fraction is flat in T_f within a day (dq/d100 K = +0.0006, +0.0014, -0.0019; crn_stage_b.md
  section 3).

## 3. Expected effect on temperature and NOx

- **Effective heat capacity.** HP equilibrium at 1 MPa, 758 K air, Jet A surrogate gives cp_eff = dh/dT_ad =
  2.08 kJ/kgK at phi 0.9 and 2.35 at phi 1.05, against a frozen cp of 1.45 [Verified: Cantera, A2NOx mechanism].
  Dissociation buffers the temperature drop by about 35 %.
- **Pilot zone.** The pilot through-flow is 0.146 kg/s.
  - The extra loss (radiation minus today's convection) is +0.8 to +2.3 kW, so dT_pilot is -2.5 to -7 K at
    cp_eff 2.2.
  - Sooty (eps about 0.4): about -15 K [Guess].
- **R.** Through-flow 0.12 kg/s, lean (local phi 0.73), cp_eff about 1.6-1.8 [Medium]. The extra loss is +0.5 to
  +1.9 kW, so dT_R is -2.5 to -10 K.
- **Thermal-NO sensitivity.** From t115_superheat.md section 4:
  - The k1 [O]_eq term gives d ln NO / dT of about 0.011 /K at 2544 K (ln 1.15 / 12.2 K). Scaled by (2544/2420)^2
    to the pilot temperature, that is about 0.012 /K.
  - The 38 000 K term alone gives 0.0059 /K at 2544 K, about 0.0065 /K at 2420 K.
  - Range used: 0.006-0.012 /K. In a 2.4 ms PSR the O atoms are super-equilibrium and less T-sensitive, so the low
    end is plausible [Medium].
- **NOx change before refit.** Pilot (85 % share): 0.85 x (0.006-0.012) x (2.5-7 K) = -1.3 to -7 %. R (14 %
  share, about 0.008-0.016 /K at 2190 K): -0.3 to -2 %. Total: **about -2 to -9 %**, and about -15 % if the pilot
  is sooty.
  - Cross-check: the model's own q 3 -> 8 step adds about 1.8 kW to the pilot and 2.1 kW to R, and it gave -12 to
    -13 % NOx (fit_drift report). That matches the upper end of this estimate [Medium].
- **Does it move with fuel temperature?** Hardly.
  - Gas radiation scales about as T^4. The pilot is 20-30 K hotter at 588 K fuel (2412 -> 2430 K, Stage B), which
    changes the pilot loss by 4 x 25 / 2420, about 4 % of 1.5-3 kW, or 0.1 kW. That is under 0.5 K.
  - The only plausible T_f-dependent path is soot: hotter fuel atomises and evaporates faster, so the flame is less
    luminous and loses less heat.
  - Even at its maximum (eps_soot 0.2 -> 0, about 3 kW less pilot loss, about +9 K) that is at most +10 % NOx,
    against the measured +48-87 % [Guess on the soot change].
  - The measured coolant fraction is flat in T_f, although it does not see the windows.
  - So heat loss is at most a minor part of the fuel-temperature effect. Its main effect is a NOx level shift,
    which r_m (the NOx-level lever) and S absorb on refit [Medium].

## 4. Implementation plan (for the next batch)

- **Config** (`crn_stage_b.yaml` geometry and defaults), replacing the single `h_ref` x q:
  - `wall_loss: {window: {u_w_m2_k, emissivity, t_wall_k, area_m2}, segments: {F1: {...}, F2: {...}, F3: {...}}}`
  - plus `flame_zone_convective: false`. The film blocks convection, so flame-zone reactors get radiation only.
  - A missing block means today's behaviour, bit-identical. FreeParameters.q becomes a multiplier on the segment U
    values (q_wall). A new `eps_g` (or q_rad) scales the window emissivity, fixed in the fit, with sensitivity
    runs.
- **Code.**
  - Cantera 3.2 `Wall` already supports `emissivity` (Q = U A dT + eps sigma A (T1^4 - T2^4)) [Verified:
    attribute present].
  - Every wall is a Cantera Wall, so the change is about 4 call sites in `network.py`: `add_wall`, the PSR ignition
    ctx at `:497`, and `_CellStream` / `:806`. Config parsing goes in `network_config.py` / `network_types.py`.
  - Note: a grey-wall Cantera `emissivity` applies eps sigma (T_gas^4 - T_wall^4) with the given area. That is the
    grey-gas enclosure form of section 2.1, with eps = eps_g x 0.5(1 + eps_w) [Lefebvre form, unverified].
  - `network.py` is 1174 lines, above the soft threshold. The wall setup could move to its own module while in
    there.
- **What must be refit.**
  - The pilot and R temperatures shift by -3 to -10 K. That moves the NOx level, which r_m sets, and the
    ignition/extinction balance, which S_366, S_589 and kappa_d set.
  - So the Stage B / E1 fit has to be rerun: 5 free parameters, about 5 h, plus the restart check under the
    fit-result gating rule.
  - Treat the window T_wall and the area discrepancy (0.0201 vs 0.065 m2) as Morris inputs, or confirm them from
    the drawings first.
- **Verification.**
  - eps = 0 and the legacy U are bit-identical to today.
  - A single-reactor energy-balance test: the wall heat_rate equals the enthalpy defect.
  - A single-case sweep over eps 0 / 0.1 / 0.2 / 0.4 on case 244 / 245 / 478, to check the predicted pilot dT and
    NOx change against section 3.
  - After the refit: compare the r_m / S shifts and the NOx T_f slope (expected to be unchanged within the noise).
  - A verifier subagent, then the codex review.
- **Cost.** Code plus tests is about half a day. Physics inputs (window area, which walls are quartz, film-cooled
  T_wall) need a drawing check. The fit is about 5 h of compute plus the restart check, verifier and paper-number
  update.
- **Verdict: next batch.** It is not a one-day change with a safe margin, because the refit and gating dominate,
  not the code. The expected result is also a 2-9 % NOx level shift that the refit absorbs, not a change in the
  fuel-temperature story.
- **For the draft (optional):** one sentence, saying that radiation from the flame zone is lumped into the
  calibrated wall coefficient q, and that q = 1 / 4 sensitivity runs bracket it.

## 5. Literature

- Lefebvre, A. H., Ballal, D. R. (2010). Gas Turbine Combustion: Alternative Fuels and Emissions, 3rd ed., CRC
  Press, chapter 9 (heat transfer). Used for the liner gas-emissivity formula with luminosity factor and the
  0.5(1 + eps_w) wall factor. [unverified: form recalled; check the chapter and the equation numbers before use]
- Modest, M. F. (2013). Radiative Heat Transfer, 3rd ed., Academic Press. Used for the soot emissivity form and the
  Planck-mean and mean-beam-length concepts. [unverified]
- Hottel, H. C., Sarofim, A. F. (1967). Radiative Transfer, McGraw-Hill / Leckner, B. (1972), Combust. Flame 19:33,
  doi:10.1016/S0010-2180(72)80084-4. Used for the H2O/CO2 emissivity charts. [unverified]
- Incropera, F. P., DeWitt, D. P. et al. Fundamentals of Heat and Mass Transfer. Used for Dittus-Boelter (already
  used in crn_stage_b.md section 3). [unverified edition and page]
- In-repo [Verified]:
  - `docs/specs/crn_stage_b.md` section 3 (q = 2 rationale, coolant flatness)
  - `docs/analysis/fit_drift_2026-12-10/REPORT.md` (coolant formula, q -> NOx)
  - `docs/analysis/reviewer_2026-12-15/zone_no_budget.md` and `zone_budget_elements.csv`
  - `t115_superheat.md` section 4 (d ln NO / dT)
  - `docs/hardware/combustor_geometry.md` (film flows)

## 6. Implementation (D38 option A, area fix only; 2026-12-16)

Scope: only the wall areas are corrected (F34, `docs/analysis/reviewer_2026-12-15/wall_area_check.md`). No radiation term and no code change.
q stays fixed at 2.0 (U = 200 W/m2K, Dittus-Boelter 166 W/m2K plus radiation), because the proposal fixes q in Stage B and gives no free-q bounds. On the real area this
is a 2.54x larger loss than before, so every result shifts and the fits are repeated. The exact no-op alternative (q = 0.787 on the new areas) was not used.

| key | before | after |
|---|---|---|
| `geometry.window_wall_area_m2` | 0.0201 | 0.0510 |
| segment F1 `wall_area_m2` | 0.0122 | 0.0313 |
| segment F2 `wall_area_m2` | 0.0052 | 0.0130 |
| segment F3 `wall_area_m2` | 0.0397 | 0.0997 |

Values from the check's "correct values" section (in2 x 0.0254^2); the window value is the side-wall area only (injector face not added).

| network config | calibration config | run name |
|---|---|---|
| `configs/crn_stage_b_lowfloor_rmfix_areafix.yaml` (from `..._rmfix`) | `configs/calibration_stageb_e1_rmfix_areafix.yaml` (free S_366, S_589, L_e, kappa_d; r_m held) | `2026-12-16_stageb_e1_rmfix_areafix` |
| `configs/crn_stage_b_lowfloor_areafix.yaml` (from `crn_stage_b_lowfloor.yaml`) | `configs/calibration_stageb_areafix.yaml` (from `calibration_stageb_e1_lowS.yaml`: free S_366, S_589, L_e, r_m, kappa_d) | `2026-12-16_stageb_areafix` |

Queue: `scripts/queue_d38.sh` waits for the `queue_d39b: chain ended` log line, then runs both through `scripts/run_calibration_chain.sh` (skips a run whose `fit.json` exists; the chain's gate is the restart check).
