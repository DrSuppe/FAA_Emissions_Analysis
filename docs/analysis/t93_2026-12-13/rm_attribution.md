# r_m attribution of the pilot-only NOx rise (T93 item 4)

Cases: 38 pilot-only hold-out cases; network configs/crn_stage_b_lowfloor.yaml, 10 cells; no refit.
E1 theta* = {'S_366': 0.16006664007830085, 'S_589': 0.013974113417224708, 'L_e': 0.7197389812528836, 'r_m': 0.09474859215252394, 'kappa_d': 0.0005731133025671372}; Stage B theta = {'S_366': 0.1553886630695425, 'S_589': 0.09186689795248981, 'L_e': 0.7140846555604888, 'r_m': 0.08186438088891908}.

share_of_rise = (median E1 ratio - median variant ratio) / (median E1 ratio - median all->StageB ratio): the fraction of the
pilot-only over-prediction removed by returning that one parameter to its Stage B value.

                n  failed  median_nox  gm_nox  median_co   wall_s  share_of_rise
variant                                                                         
E1             38       0       2.746   2.746      5.743  402.959          0.000
r_m->StageB    38       0       2.053   2.053      7.144  427.169          0.995
S_366->StageB  38       0       2.739   2.739      5.757  405.973          0.010
L_e->StageB    38       0       2.746   2.746      5.784  394.452          0.001
S_589->StageB  38       0       2.749   2.749      5.754  401.016         -0.004
all->StageB    38       0       2.049   2.049      7.218  408.644          1.000
