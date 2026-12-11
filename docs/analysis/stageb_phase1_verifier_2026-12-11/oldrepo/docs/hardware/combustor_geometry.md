# Combustor geometry from the injector plane to the emissions sampling plane (user, 2026-12-07)

All values are the user's, from memory of the drawings; confirm against drawings before they go into the paper.
Film cooling is a NITROGEN purge, not air, injected parallel to the bulk flow. The two slot sets are metered
separately in the sheet (`mdot_film_kg_s` for set 1, `mdot_film_down_kg_s` for set 2, ratio 0.69 : 0.31 against a
slot-area ratio of 0.58 : 0.42), so the metered flows govern per set and the slot-area split applies within a set
only (architect correction 2026-12-07; the data-side confirmation that the film is O2-free and fully mixed at the
probe is finding F1, `scripts/film_balance_check.py`). Consequence for the model: film dilution adds N2 only (no O2, no carbon), so the
carbon balance beta measures N2 dilution and the O2 channel is diluted too.

| Station (from injector face) | Length [in] | Cumulative [in] | Cross-section | Film slots |
|---|---|---|---|---|
| Injector plane, window section start | 0 | 0 | 5.57 x 3.91 (from slot lengths) | Film set 1: two slots 0.1 x 5.57 in, two slots 0.1 x 3.91 in, at the injector plane |
| Constant window section | 4.17 | 4.17 | 5.57 x 3.91 | |
| Vertical contraction (short sides slant inward) | 2.97 | 7.14 | to 3.91 x 2.93 | |
| Straight | 1.47 | 8.61 | 3.91 x 2.93 | Film set 2 at 8.61 in: two slots 3.91 x 0.1 in, two slots 2.93 x 0.1 in |
| Straight to the sampling plane | 11.3 | 19.91 | 3.91 x 2.93 | Probe at 19.91 in (0.506 m) |

Total injector face to sampling plane: 19.91 in = 0.506 m [derived from the user's numbers]. Mix-out length
for film set 2: 11.3 in = 0.287 m, channel hydraulic diameter ~ 3.35 in, so x/D_h ~ 3.4 and x/H (H = 2.93 in)
~ 3.9. Earlier note (docs/hardware/sampling_train.md) said "~24 in downstream of the film cooling"; this
table supersedes it. Slot flows are read from the sheet's two film mass-flow columns (set 1 `mdot_film_kg_s`, set 2 `mdot_film_down_kg_s`).
