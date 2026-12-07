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
