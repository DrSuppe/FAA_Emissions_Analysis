# T140 rebased at 1 MPa

Script `t140_rebase_1mpa.py`: t140_lean_end.py join and window (Jet A, pilot_and_main, ei_nox > 0, nearest of 366 / 589 K within 25 K, plain case means), plus P4 0.5-1.5 MPa (cases.csv p4_pa). Baseline 2026-12-11_stageb, two-mode 2026-12-14_stageb_e1_rmfix, measured emissions 2026-12-08_0f94eda. [Verified: computed]

| band | P4 | cold n / hot n | measured cold -> hot | baseline | two-mode | rise meas / base / two | hot ratio base / two |
|---|---|---|---|---|---|---|---|
| phi 0.47-0.51 | all | 21 / 5 | 14.43 -> 21.07 | 15.04 -> 17.38 | 15.11 -> 20.11 | 6.64 / 2.33 / 5.00 | 0.825 / 0.955 |
| phi 0.47-0.51 | 1 MPa | 21 / 4 | 14.43 -> 18.81 | 15.04 -> 17.08 | 15.11 -> 19.80 | 4.38 / 2.04 / 4.69 | 0.908 / 1.053 |
| phi 0.35-0.40 | all | 5 / 8 | 8.22 -> 16.12 | 7.01 -> 7.21 | 7.11 -> 8.87 | 7.90 / 0.20 / 1.76 | 0.447 / 0.550 |
| phi 0.35-0.40 | 1 MPa | 5 / 4 | 8.22 -> 12.61 | 7.01 -> 5.86 | 7.11 -> 7.43 | 4.39 / -1.14 / 0.32 | 0.465 / 0.589 |

Dropped at 1 MPa: phi 0.49 hot group case 256 (2022-07-06, P4 1.89 MPa, 30.1 g/kg); lean hot group cases 60, 61 (2021-05-13) and 259, 260 (2022-07-06), all about 1.9-2.0 MPa. The lean row in the paper was already at 1 MPa (t149) and matches. The 1 MPa hot level at phi 0.49 is 4 cases on 3 days (mean 575 K), so the measured rise 4.38 g/kg carries day offsets; the day-offset smooth fits give 6.4-7.0 g/kg (t172). The two-mode level-mean rise (4.69) exceeds the measured one at 1 MPa, against 75 % recovery before the rebase.
