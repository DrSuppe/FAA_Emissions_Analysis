# r_m attribution of the pilot-only NOx rise (T93 item 4)

Cases: 38 pilot-only hold-out cases; network configs/crn_stage_b_lowfloor.yaml, 10 cells; no refit.
E1 theta* = {'S_366': 0.16006664007830085, 'S_589': 0.013974113417224708, 'L_e': 0.7197389812528836, 'r_m': 0.09474859215252394, 'kappa_d': 0.0005731133025671372}; Stage B theta = {'S_366': 0.1553886630695425, 'S_589': 0.09186689795248981, 'L_e': 0.7140846555604888, 'r_m': 0.08186438088891908}.

share_of_rise = (median E1 ratio - median variant ratio) / (median E1 ratio - median all->StageB ratio): the fraction of the
pilot-only over-prediction removed by returning that one parameter to its Stage B value. Measured EI from the U3 run (emissions_cases.csv).
Stage B's own final stage (20 cells, network crn_stage_b.yaml, eps 0.01) reported H-PO median 1.538 (holdout.csv); the difference to the all->StageB
row here (10 cells, lowfloor eps 0.002) is at most ~2.6 % (verifier 2026-12-13).

## all 38 pilot-only cases

                        n  failed  median_nox  gm_nox  median_co   wall_s  share_of_rise
variant                                                                                 
E1                     38       0       2.739   2.739      5.784  411.658          0.000
r_m->StageB            38       0       2.038   2.038      7.244  412.838          0.989
S_366->StageB          38       0       2.735   2.735      5.798  422.070          0.004
L_e->StageB            38       0       2.738   2.738      5.827  394.257          0.001
S_589->StageB          38       0       2.743   2.743      5.768  390.357         -0.007
all->StageB            38       0       2.030   2.030      7.345  390.749          1.000
all->StageB,kappa_d=0  38       0       2.030   2.030      7.345  379.236          1.000

## H-PO set (Jet A pilot-only, n = 16)

                        n  failed  median_nox  gm_nox  median_co   wall_s  share_of_rise
variant                                                                                 
E1                     16       0       2.389   2.377      5.538  163.417          0.000
r_m->StageB            16       0       1.582   1.544      6.140  169.470          0.994
S_366->StageB          16       0       2.378   2.367      5.551  156.898          0.013
L_e->StageB            16       0       2.388   2.377      5.581  159.585          0.000
S_589->StageB          16       0       2.351   2.343      5.553  158.197          0.046
all->StageB            16       0       1.577   1.540      6.220  158.662          1.000
all->StageB,kappa_d=0  16       0       1.577   1.540      6.220  156.811          1.000
