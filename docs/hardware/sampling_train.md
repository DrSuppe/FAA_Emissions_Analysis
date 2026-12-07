# Sampling train and probe (user description, 2026-12-07; numbers to be confirmed against drawings)

Status: hardware description from the user, recorded verbatim in substance. Lengths are approximate (~).
Anything the model needs beyond this (bores of the heated vessel tubes, venturi throat, FTIR cell volume)
is an open item in `docs/data_request.md` item 4.

| Element | Description | Model treatment |
|---|---|---|
| Probe | Water-cooled blunt body with 5 sampling holes, downstream of the injector at P4 (combustor pressure); 19.91 in (0.506 m) from the injector face, 11.3 in (0.287 m) downstream of the second film slots (see combustor_geometry.md). Coolant: ambient-temperature water, flow set by 1000 psi upstream pressure through a 0.035 in cavitating venturi. | Quench: five parallel passages at near-coolant wall temperature; residence time from passage volume and sample flow. |
| Probe tubes | Five 1/8 in tubes from the holes, running ~1.2 m inside a heated vessel. | Five parallel PFRs (or one equivalent), wall at vessel temperature (setpoint to confirm). |
| Ganged line | The five tubes join into one 1/4 in tube, heat tape at 191 C outside, ~1.2 m. | PFR, wall 191 C. |
| Sensors | Pressure transducer and thermocouple at the end of the ganged line. | Model check point: predicted vs measured T and p. |
| Metering venturi | Sample mass flow set by venting part of the gas through a needle valve, which changes the venturi upstream pressure. | Choked-flow restriction; measured upstream p gives the sample mass flow, hence every residence time upstream. |
| PTFE line | 191 C heated PTFE, ~25 ft (7.6 m), to the FTIR. | PFR at 191 C, low pressure; NO2 uptake in PTFE not modelled (D4). |
| FTIR | Cell temperature and pressure: to confirm. | Observation point. |

Consequence for identifiability: the sample mass flow (hence line residence time) varies between cases through
the venturi upstream pressure. Cases at the same combustor condition but different venturi pressure form a
free, model-independent sample-line residence-time test (skeptic objection 1); the ingestion should flag them.

## T3 outcome: what the LNG repo holds (architect, 2026-12-07)

Checked `../LNG` (`docs/specs/sampling_line.md`, `docs/data/rig_geometry_baseline.md`,
`docs/data/requests/2026-10-26_sampling_line_data_request.md`, `configs/dualfuel_t56.yaml`): the LNG project
never received the probe-orifice diameter, the metering-venturi throat and Cd, the line bores or the FTIR cell
pressure and temperature. Its request items R1-R7 are still open and its config carries `[Guess]` placeholders
(orifice 1 mm, CFV throat 0.5 mm, cell 1 bar / 464 K). Nothing measured transfers from there. The two trains also
differ physically: LNG has three 1/8 in prong lines (~0.5 m) into one 1/4 in line and ~35 ft of 1/4 in line at
380 F (193 C); this rig has five 1/8 in tubes (~1.2 m) in a heated vessel, ~1.2 m of 1/4 in at 191 C and ~25 ft
of PTFE at 191 C. Only the instrument is shared (MKS MG2030).

What this leaves, and where each number comes from:

| Item | Source now | Status |
|---|---|---|
| FTIR cell T and p | per-spectrum headers of the FTIR files (reduced per case in the facility code, inventory note line 82) and the TDMS channels `p_ftir_pa`, `t_ftir_k` in cases.csv (U1b, 9 mirrored days) | measured, U3 reads it |
| Venturi upstream p and line T | TDMS channels `p_venturi_up_pa`, `t_line_up_k`, `t_line_down_k` (U1b) | measured, 9 days |
| Tube bores | standard wall thicknesses until the drawings: 1/8 in OD x 0.028 in wall = 0.069 in (1.75 mm) ID; 1/4 in OD x 0.035 in wall = 0.180 in (4.57 mm) ID [Medium: common stainless tube walls; drawings decide] | assumption, tagged |
| MG2030 cell | standard cell 191 C (matches the 191 C line setpoint), ~200 mL, 5.11 m path [Medium: recall of the MKS datasheet; verify from the manual before use] | recall, verify |
| Probe hole diameter, internal passage length and bore | nobody has it | **ask the user / drawings** |
| Metering-venturi throat diameter (or its flow-vs-pressure calibration) | nobody has it | **ask the user / drawings** |
| Heated-vessel setpoint | nobody has it | **ask the user** |

Sample mass flow follows from the venturi throat and the measured upstream pressure; without the throat the line
residence times stay relative (case-to-case ratios from `p_venturi_up_pa`), which is enough for the D17 step test
but not for an absolute line residence time.
