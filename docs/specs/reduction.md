# Spec: emissions reduction from the FTIR files (architect, 2026-12-07; plan unit U3)

Status: **draft, ready for a coder** except where section 9 says otherwise. Implements D6 (both emission-index
bases, compared per case), D11 (flag same-condition cases with different sample-venturi pressure), D14 wording
(gaseous carbon closes, soot below resolution), D16 (provenance chain), D18 (nitrogen film in every balance).
Does not implement D17 (transients); section 8 reserves the hook. The existing reductions are the facility
sheet (`references/FAA_TestSummary.xlsx` Results, 256 cases, legacy MATLAB `COMRAD_EmissionsRedux.m`) and the
kaysert package `+faa` (`/Volumes/kaysert/Projects/EMISSIONS/FAA`, 166 cases, PerTest table); this unit ports
the algorithm to Python, validates against both, and adds what neither has: the metered basis, the
nitrogen-aware balances, the dry basis, steadiness statistics and the line-test groups.

## 1. Goal and definition of done

One table, one row per FTIR case (256), computed from the raw PRN files and `data/processed/cases.csv` only:
window statistics of every FTIR channel, wet and dry mole fractions, emission indices on the carbon-balance
basis and on the metered basis with their difference, the film-nitrogen share beta and the carbon-balance
fuel-air ratio against the metered one, quality flags, and a line-test group id. Done means: all 256 cases
reduce in under two minutes from the kaysert PRN copies; the validation table shows agreement with PerTest to
1e-6 relative on every shared mean in legacy mode and with the sheet within the legacy spread; the two
figures of section 7 exist; the README reads the result.

## 2. Inputs and their provenance

| Input | Where | Notes |
|---|---|---|
| PRN files, one per day | `/Volumes/kaysert/Projects/EMISSIONS/FAA/Emissions_PRNs/` (27 files to 2026-10-12); 2026-10-15/19/22 only on `/Volumes/crank/data/FAA-HFC/<day>/` (READ-ONLY, copy to kaysert `Emissions_PRNs/` first, T30 style) | tab-separated; row = one processed spectrum; first field `<prefix>_<NNNN>.LAB`; file names can carry the wrong year, the date in the first data row is authoritative |
| Windows | `cases.csv` `emissions_k1`, `emissions_k2` (spectrum numbers NNNN, not row numbers) | legacy convention: first occurrence of a repeated NNNN kept, NNNN = 0 discarded; row index and NNNN drift by hundreds over a day |
| Channels | the `+faa/speciesMap.m` header list (CO2 %, CO ppm and %, H2O %, O2 %, NO, NO2 low/high, CH4, C2H6, C2H4, C2H2, C3H6, C3H8, Diesel, CH2O, NH3, N2O, HNCO, FIDeq THC, NMHC, cell T [C], cell P [atm], SNR 2500, bad scans) | "value" columns only; the FTIR's running average/stdev columns are dropped |
| Rig conditions | `cases.csv` (SI copies) | air, three fuel flows and temperatures, two film flows and manifold T, P4, T3, ambient T, RH, Patm, LHV |
| Fuel properties | kaysert `metadata/FAA_TestMetadata.xlsx` Fuels tab: H/C Jet A 1.8995, HEFA 2.1624, GS190 2.1528 (legacy script carbon counts and molar masses, "verify vs datasheet"); LHV | provisional until the certificates (D7); the 2026 days use the Jet A values and a flag until T28 |
| Ambient CO2 | 412 ppm (legacy constant) | configurable |

Rule that overrides everything: `/Volumes/crank/data/FAA-HFC` is read-only; outputs go to `data/processed/`.

## 3. Algorithm, per case

1. **Parse** the day's PRN once (cached as parquet under `data/processed/cache/prn/<stem>.parquet`, keyed by
   file size and mtime): canonical channel names from the species map, NNNN index, timestamp per row.
2. **Window** rows with NNNN in [k1, k2]: `n_window`, `n_valid` (CO2 not NaN), `t_start`, `t_end` (wall
   clock from the PRN), mean and sample std of every channel. Steadiness: least-squares slope of CO2, NOx and
   CO over the window expressed as (slope x window length) / mean, and the first-half minus second-half mean
   difference in units of the std; `drift_flag` when the CO2 relative trend exceeds 2 % or NOx exceeds 5 %
   [Guess thresholds; the distribution over the 256 cases sets them, report the histogram in the README].
3. **Condensed water** as the legacy rule: expected x_H2O = (H/C / 2)(x_CO2 - x_CO2,amb); ratio measured /
   expected below 0.25 with x_CO2 > 0.5 % triggers the legacy re-wetting (`waterCorrection`, factor f on every
   dry-affected channel, H2O replaced by the estimate); `water_mode` config on / off / auto, flag recorded.
   The F1 figure shows a cluster of such cases (measured H2O ~1.7-2 % against 4-5 % expected).
4. **UHC** as the legacy FID-equivalent sum 1.1 CH4 + 2.0 C2H6 + 1.9 C2H4 + 2.4 C2H2 + 2.85 C3H6 + 1.35 Diesel
   (weights [unverified] in the source; carried, flagged, not re-derived here).
5. **Emission index, carbon-balance basis** (SAE ARP1533 form as implemented in `+faa/emissionIndexFactor.m`;
   the equation structure is the legacy script's, "equation numbers not verified against the standard text"):
   Z = (2 - x_CO - (2 - y_UHC/2) x_UHC + x_NO2) / (x_CO2 + x_CO + x_UHC), y_UHC = 4;
   P0 = (2 Z - H/C) / (4 (1 + x_H2O,amb - x_CO2,amb Z / 2));
   EIf = 1e-6 / (x_CO2 + x_CO + x_UHC) x 1000 / (M_C + (H/C) M_H) x (1 + x_CO2,amb P0);
   EI_i = ppm_i x M_i x EIf, NOx as NO2 (M 46.0055), UHC as CH4 (16.04); std propagated from the window std.
   Computed twice: legacy mode (x_H2O,amb = 0, M_C 12.0107, M_H 1.00797, exactly the MATLAB constants, for
   the validation) and humid mode (x_H2O,amb from RH, T_amb, Patm by the Magnus formula); both kept, the
   difference reported. This basis is dilution-invariant by construction (everything is normalised by the
   exhaust carbon), so the nitrogen film does not enter it: that is why it is the reported basis (D6).
6. **Emission index, metered basis**: EI_i = x_i M_i N_exh / m_fuel with N_exh the exhaust molar flow from
   the metered streams: air (with humidity), three fuels (as CH_y), both film streams as N2, complete
   combustion plus the measured CO and UHC. Ratio EI_metered / EI_cb per species is the probe-representativeness
   check: it equals 1 when the probe samples the fully mixed stream and the metering is right.
7. **Nitrogen-aware balances**: beta_N2 from the measured CO2 as in `scripts/film_balance_check.py` (fraction
   of the metered film N2 in the sample); FAR_cb (fuel-air ratio of the sampled gas by carbon balance, with the
   diluent split into air and film N2 using the metered film-to-air ratio, so that FAR_cb refers to the
   combustion air alone); FAR_metered = m_fuel / m_air; phi_cb = FAR_cb / FAR_st(H/C); the O2-balance phi with
   and without the film N2 (the without-film value is reported only to show the error of an air-only formula).
8. **Dry basis**: x_dry = x_wet / (1 - x_H2O,wet) for every species, ppm and %; both bases in the table.
9. **Flags**: `water_condensing`, `drift_flag`, `snr_low` (SNR 2500 below the 5th percentile of the campaign
   [Guess rule]), `bad_scans` (> 0 in window), `short_window` (n_valid < 30), `carbon_closure_out` (sheet
   carbon balance or beta outside 0.85-1.15), `fuel_unmapped`.
10. **Line-test groups (D11)**: cases with the same fuel, config, mode, |phi_total diff| <= 0.01, |T_fuel_avg
    diff| <= 10 K, |P4 diff| <= 0.3 bar; a group id is assigned when >= 2 cases qualify, and `line_test_candidate`
    is set when their `p_venturi_up_pa` (U1b, 9 days) differ by more than 5 %. Thresholds [Guess], in config.
11. **Provenance (D16)**: every row carries the PRN file name, its SHA-256 (already in kaysert
    `docs/data_manifest.md` for 27 files; computed for the rest), k1, k2, the H/C and LHV used and their
    source, the code hash and the config hash.

## 4. Validation (part of the unit, not optional)

- Against kaysert PerTest (166 cases; `results/FAA_EmissionsResults.xlsx`): in legacy mode, CO2, O2, H2O, CO,
  NO, NO2, UHC window means and stds, EI_CO, EI_NO, EI_NO2, EI_NOx, EI_UHC, eta_B, Z, P0, EIf agree to 1e-6
  relative (same algorithm, same constants); any larger difference is a bug in the port or a documented
  difference in the water rule.
- Against the sheet's legacy columns (256 cases): within 5 % on every EI except the known NOx case of
  2020-11-13 (kaysert validation: 4.6 % max); the 2026 days have no PerTest reference and are validated against
  the sheet only.
- Table `validation.csv` (column, n, max relative error, worst case) in the result folder.

## 5. Files and interfaces

- `src/faa_emissions_analysis/reduction/prn.py` (parser + cache), `windows.py` (window statistics,
  steadiness), `water.py` (legacy condensed-water rule, port of `waterCorrection.m`), `emission_index.py`
  (both bases, legacy and humid modes, pure functions with the formulas in the docstrings and the MATLAB file
  named), `balances.py` (beta, FAR_cb, phi_cb, O2-balance phi, dry basis), `flags.py`, `groups.py`,
  `fuel_props.py` (H/C, LHV, FAR_st per fuel from a YAML copied from the metadata tab with its source line).
- `configs/reduction.yaml`: paths, ambient CO2, thresholds, water mode, fuel YAML path.
- `scripts/reduce_emissions.py --cases data/processed/cases.csv --config configs/reduction.yaml --out
  data/processed/emissions/<date>_<hash>/`: writes `emissions_cases.csv`, `validation.csv`, `run.json`,
  `README.md`, `carbon_closure.png` (beta and EI_metered/EI_cb per case by fuel), `ei_vs_phi.png` (EI NOx
  and EI CO vs phi_total, colour by fuel, marker by T_fuel level).
- `tests/test_reduction.py`: synthetic PRN with duplicate and missing NNNN, EIf against a literal evaluation
  of the MATLAB formula on one hand case, dilution invariance (adding N2 to a synthetic composition leaves
  every EI_cb unchanged to 1e-12 and scales the metered basis as predicted), dry/wet round trip, water rule on
  and off, group assignment on a 4-case toy table.

## 6. Invariants

1. EI_cb is invariant to N2 dilution (test); EI_metered / EI_cb = 1 for a synthetic fully mixed complete-
   combustion sample with the metered flows (test to 1e-10).
2. Legacy mode reproduces PerTest to 1e-6 relative (validation table); no silent constant changes.
3. Dry and wet fractions satisfy x_dry (1 - x_H2O) = x_wet for every species.
4. Determinism: two runs give identical CSVs; the cache does not change results (test with cache cleared).
5. The raw volume is never written; every output path is under `data/processed/`.

## 7. Figures and findings

`carbon_closure.png` and `ei_vs_phi.png` as above; a `docs/findings.md` row with the beta distribution per fuel
and the EI_metered / EI_cb ratio, which is the sentence the paper uses for probe representativeness (D6) and
for "gaseous carbon closes within FTIR uncertainty" (D14).

## 8. Hook for D17 (transients; not built in this unit)

The parser and the window statistics are per spectrum, so a later `U3b` can take the full-day PRN series and
the stand-log fuel-flow steps and fit per-species delay and spread (the line's residence-time distribution)
without touching this unit. The coder must keep the full-day parsed table accessible (the cache) and must not
restrict the parser to the windows.

## 9. Open items this unit depends on

- T28 (fuel for 2026-10-15/19/22): until answered, those 93 cases run with Jet A properties and `fuel_unmapped`.
- D7 (certificates): H/C and LHV provisional; the table re-runs in seconds when they arrive.
- T29 (steady window for the stand logs): this unit uses the FTIR window [k1, k2] for the FTIR channels only.
  Proposal for the TDMS side, to test once the TDMS pass is in: the PRN rows carry wall-clock timestamps, so the
  steady window for the stand logs is the same wall-clock interval shifted earlier by the line delay; on the
  92 cases that have both CropIntervals and [k1, k2] the two windows should coincide up to that delay, which
  calibrates the clock offset per day. Architect runs that check; the coder does not.
- The crank-only PRNs (2026-10-15/19/22) need a one-time copy to kaysert (user or architect, read-only on crank).

Roles: one coder (Sonnet, worktree, ~25 turns) on sections 3-5 against this spec; verifier (Opus) on the
invariants, the EI formulas against the MATLAB files by hand, and the validation table; `codex-review` second
opinion. No merge without the verifier's pass.

## 10. Rulings after the coder hand-back (architect, 2026-12-08; branch worktree-agent-a808897c35da6c229 @ d45a44e)

Synthetic build accepted (13 tests; EI factor against a literal MATLAB restatement to 1e-13; dilution invariance;
metered/carbon-balance identity on a mixed sample). The real run, the PerTest validation and the legacy water
correction wait for the kaysert mount. Coder choices 1-12 accepted with these rulings:

1. **Combustion air is dry.** The rig burns facility compressed air; the legacy reduction sets x_H2O,amb = 0
   ("dried air", `emissionIndexFactor.m` header) [Medium: facility practice; confirm with the user, T45]. The
   legacy (dry) mode is the REPORTED basis; the humid mode stays as a sensitivity column pair only
   (`*_humid`), computed from the ambient RH, which is the right input only if the air were ambient. The
   metered basis likewise uses dry air by default (`air.humid: false` in configs/reduction.yaml). The same
   applies to the Stage A model (crn_stage_a.md 3.6): air water fraction defaults to zero; the Magnus branch
   stays available (T45 decides).
2. **PerTest mapping** (`results/FAA_EmissionsResults.xlsx`, sheet PerTest, key `caseNo` = `case`): CO2_pct,
   CO2_pct_std, O2_pct, O2_pct_std, H2O_pct, H2O_pct_std, CO_ppm, CO_ppm_std, NO_ppm, NO_ppm_std, NO2_ppm,
   NO2_ppm_std, NOx_ppm, NOx_ppm_std, UHC_ppm, UHC_ppm_std, CH4_ppm, C2H6_ppm, C2H4_ppm, C2H2_ppm, C3H6_ppm,
   Diesel_ppm, CH2O_ppm, N2O_ppm, NH3_ppm, EI_CO, EI_CO_std, EI_NO, EI_NO_std, EI_NO2, EI_NO2_std, EI_NOx,
   EI_NOx_std, EI_UHC, EI_UHC_std, etaB_pct, Z, P0, EIfactor, T_cell_C, P_cell_atm, SNR_2500, BadScans,
   n_window, n_valid, H2O_ratio, waterCondensing, H2O_factor, HC, LHV_used_MJ_kg, Fuel, k1, k2. Compare the
   legacy-mode columns of this unit against them to 1e-6 relative (means, stds, EIs, eta_B, Z, P0, EIf) and the
   flags for equality; `pertest_map` in configs/reduction.yaml holds the pairs.
3. **Mode** = pilot_only when `mdot_fuel_pilot_primary_kg_s + mdot_fuel_pilot_secondary_kg_s` equals the total fuel
   (main fuel flow 0 within 1e-6 kg/s), else pilot_and_main; same rule as `model/case_inputs.py`. Group keys:
   fuel, config, mode.
4. PRN names: `<YYYYMMDD>_Test_001_FAA_HFC.prn` (case varies: `TEST`); the sheet's `ftir_prn_file` holds the stem
   and several stems carry the wrong year, so the parser's first-row date decides the day and the stem only
   finds the file. Prefix match accepted.
5. Water correction: port `waterCorrection.m` once readable; until then `flag` is the only mode and every
   flagged case carries `water_condensing = True` with uncorrected values (documented in the README).
6. Cache as pickle accepted (no pyarrow); keyed by size and mtime.
7. `pipeline.py` accepted.

## 11. Real-data hand-back (coder commit 209951c, 2026-12-08; verifier running)

Run `data/processed/emissions/2026-12-08_1de8862/`: 256 FTIR cases in ~40 s. PerTest reproduced on the 163
shared cases to 1.8e-14 relative on every mapped numeric column, 0 flag mismatches, after five port corrections
found by the validation (EI std = ppm_std x M x EIf; UHC formed per spectrum; the water factor multiplies every
mean and std except H2O; n_window counts spectrum numbers including skipped ones; PRN matched by first-row date)
and full-precision H/C from PerTest (1.8995216, 2.1623766, 2.1527886). Sheet agreement: species 0.65 %, EI 1.84 %
except the known 2020-11-13 NOx case (6.5 %, inherited by PerTest too) and H2O 11 % on a water-rule case.
Results: beta_N2 Jet A 1.04 +/- 0.09, HEFA 1.12 +/- 0.04, GS190 0.96 +/- 0.04; EI_metered / EI_cb (species-
independent, both bases linear in x_i) Jet A 0.973, HEFA 0.954, GS190 1.006; 4 water-condensing cases (Jet A);
flags: 22 drift, 13 low SNR, 20 carbon_closure_out; 37 line-test candidates in 25 groups, unusable until T42.

Rulings 11.1-11.3: (1) case selection becomes `emissions_k1` not null (adds PerTest cases 295, 297, 449 that have
a window but no sheet EI), with `sheet_has_ei` as a flag; the 256-case `has_ftir` stays the Data-tab definition.
(2) The HEFA beta of 1.12 is a question for the verifier (fuel property vs film flow vs day); it is not accepted
as a probe effect until the correlation test is read. (3) The run folder is named by the code hash at start
(1de8862) while the final code is 209951c: re-run after the verifier so the folder, run.json and the commit agree.

## 12. Verifier report and rulings (architect, 2026-12-08; verifier on 209951c)

Verdict FAIL on two provenance items, numerics pass: PerTest reproduced by an independent join to 9.4e-16 (EIf
6.6e-14) on all 163 cases; metered basis re-derived to 2e-16 (3e-6 only from molar-mass constants); beta, phi_cb,
the O2-balance phis, the dry basis and the water port (line by line against `waterCorrection.m`; the 4 flagged
cases equal PerTest) all confirmed; the reducer re-run at 209951c is bit-identical.

Blocking, both cheap: B1 the CLI README hard-codes "water rule: flag only" while the run applied the legacy
re-wetting; B2 the folder and every row carry the code hash of the pre-change commit (1de8862) because the run
was made from a dirty tree.

Rulings 12.1-12.7:
1. README text generated from the config and the flag counts (B1); the writer records `git describe --always
   --dirty` and refuses to run with uncommitted changes unless `--allow-dirty` is given, in which case the hash
   carries the `-dirty` suffix (B2). Commit first, then re-run, so folder, run.json and commit agree.
2. Case selection by window present (`emissions_k1` not null; ruling 11.1), with flags `sheet_has_ei` and
   `window_inverted` (k1 > k2, e.g. case 449; reduce on the swapped window and flag it).
3. **phi basis.** The sheet's `phi_total` divided by (m_fuel / m_air) / FAR_st(H/C) is constant within an era and
   differs between eras: 1.025 (2020-21), 1.000 (2022 to 2025-10), 0.940 (HEFA days), 0.963 (Jet A 2026)
   [verifier; back-calculated FAR_st 0.0666-0.0709]. The reduction therefore reports `phi_metered` =
   (m_fuel / m_air) / FAR_st(H/C of the fuel) as THE equivalence ratio, computed here, and echoes the sheet's
   `phi_total` for reference; `ei_vs_phi.png` and the line-test groups use `phi_metered`. The model (U4) already
   runs on mass flows. Data question T52: which FAR_st the sheet used per era.
4. **beta with all exhaust carbon** (CO2 + CO + UHC, as the ARP carbon balance), not CO2 alone: removes the 3.7 %
   bias on low-efficiency pilot-only cases; the CO2-only value stays as `beta_n2_co2only` for comparison with F1.
5. **Reading of beta.** beta is the sheet's carbon balance re-expressed (r = -0.95); it does not measure film
   mixing independently (the F1 conclusion that the film is O2-free and fully mixed stands on the O2 and CO2
   levels, not on beta's scatter). The per-fuel differences are an era drift of the carbon balance: 2020-22 days
   0.85-0.98, days from 2025-10-29 on 1.10-1.14 for Jet A and HEFA alike; the HEFA-specific residue is +0.02 to
   0.05 (carbon balance 96.7 vs 98.5 % for recent Jet A). The README gets a per-day table of beta and
   EI_metered/EI_cb, and the paper reports EI on the carbon-balance basis (D6) with the metered ratio per era as
   the probe-representativeness statement. Data question T51: fuel-meter density calibration per fuel and era,
   FTIR CO2 span checks per era.
6. **O2 excess.** The O2-balance phi with the film is 3-7 % below phi_metered on every era (F1: measured/predicted
   O2 1.03-1.11): the O2 channel reads high, or the film carries some O2, or the sampled stream is not fully mixed
   in O2. It does not enter the carbon-balance EI. Recorded as an open uncertainty (T53); U5/U6 do not use the O2
   channel as a constraint until it is understood.
7. Housekeeping: one ratio table in the README (identical by construction), the steadiness histogram the spec
   asked for (or state that describe() replaces it), flag the day 2025-10-22 beta spread (case 457 at 1.40,
   450/451 at 0.85) for a window check.

After the fixes: re-run from a clean commit, verifier re-checks B1, B2, 12.2-12.4 only, then merge (findings row
renumbered at merge).

Ruling 12.8 (2026-12-08): verifier second pass PASS on cc10a43 (B1, B2 fixed; selection 262 cases, phi_metered, beta with all carbon, PerTest 1.8e-14 on 166 cases). Merged into codex/init. Cosmetic follow-ups: groups.py docstring and the ei_vs_phi x-label still say phi_total.

