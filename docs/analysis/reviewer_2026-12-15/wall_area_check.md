# T133 wall-area check: where does 0.0201 m2 come from

## Answer
0.0201 m2 is a unit-conversion error in the original geometry table, not a pane area. It is a config input, no formula in code.

- Source: `docs/specs/crn_stage_a.md` section 2.1 (table lines 24-31) lists "wetted wall area = perimeter x length" for the window section as 0.0201 m2. Config copies it: `configs/crn_stage_b.yaml:18` `window_wall_area_m2: 0.0201` (same in crn_stage_a, crn_stage_b_lowfloor*, diagnostics/t65_*.yaml). Read in `network_config.py:91`.
- Reproduction [Verified, computed]: perimeter 2 x (5.57 + 3.91) in = 18.96 in, times 4.17 in = 79.06 in2. 79.06 x 0.0254 x 0.01 = 0.02008 m2 = 0.0201. The correct in2 -> m2 factor is 0.0254^2 = 6.452e-4, giving 0.0510 m2. So one factor 0.0254 was replaced by 0.01 (a factor 1/2.54 = 0.394 too small). [High] (exact match for the window; mechanism inferred, not documented).
- Same error in the duct segments [Verified, computed], ratio spec/correct: F1 0.0122 vs 0.0313 (0.39), F2 0.0052 vs 0.0130 (0.40), F3 0.0397 vs 0.0997 (0.40). F1 uses mean perimeter of the frustum. F2/F3 ratios are a bit scattered (0.390-0.401), so the older table probably used slightly different dimensions [Medium]. Total 0.0772 vs correct about 0.195 m2.
- Not a window pane: one pane 141.5 x 99.3 mm = 0.0141 m2, two panes 0.028 m2, neither is 0.0201 [Verified arithmetic]. The "two quartz panes" guess in heat_loss_proposal section 1 is ruled out.

## Correct values under the stated geometry
- Window side walls: 0.0510 m2 [Verified arithmetic]. Plus injector face 0.0141 m2 minus injector opening (opening not computed here) gives up to about 0.065 m2.
- Which surface is "intended" is a physics choice: the spec table says "wetted wall = perimeter x length", i.e. side walls only, 0.051 m2.

## How cells get areas
- Flame-zone reactors (PP/PS, M bins, R): `window_wall_area_m2 x volume / window_volume` (`network.py:641-642`, R at `:685-688`, isolated-PSR check `:497`).
- W film cells: segment W gets (1 - f) x window area (`network.py:258`), then per cell `seg.wall_area_m2 / n_cells` (`network.py:282`), same for F1-F3 from config `wall_area_m2` (`network_config.py:83`). Cell walls enter at `:674`, `:803-806`, `:967`.
- So every area scales linearly with the single config numbers; no per-cell geometry.

## Does q rescale?
Yes, to the extent that heat flux is Q = q h_ref A (T - T_wall) per reactor: only q x A enters, so multiplying A by 2.54 and q by 1/2.54 (2.0 -> 0.79) leaves every case identical [High, from `network.py:803-806` Wall(A, U) form; no other consumer of U seen]. Caveats: (1) window and duct areas are both off by the same factor, so one q rescale fixes both; (2) q = 2 was reasoned physically as U = 200 W/m2K (heat_loss_proposal section 1, Dittus-Boelter 166 W/m2K), so with the corrected area the physical U becomes 79 W/m2K, which would then disagree with that estimate by 2.5x; and q has acted as a NOx-level proxy, so the fitted value was never a pure physical U. (3) Corrected areas need the T_wall and radiation treatment decided together.

## Other places using the number
Config copies: crn_stage_a, crn_stage_b, crn_stage_b_lowfloor, crn_stage_b_lowfloor_rmfix, diagnostics/t65_{baseline,adiabatic_duct,entrain_slow,entrain_fast,mech_detailed,single_stream}.yaml; spec tables `docs/specs/crn_stage_a.md:27-31`; `docs/specs/heat_loss_proposal.md` section 1 and line ~181. Archived copies under `docs/analysis/stageb_phase1_verifier_2026-12-11/` (frozen, leave alone). Not checked: other docs outside docs/specs, docs/hardware.

## Recommendation
Do not change the area alone: it would shift every fitted result, since q = 2 is calibrated against 0.0201. Leave it for the heat-loss implementation, where area, U and wall temperature are redefined together (area x 2.54 with q x 0.394 is an exact no-op if a fix is wanted earlier), and correct the "two panes" remark in the proposal now.
