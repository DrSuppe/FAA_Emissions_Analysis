# CRN Stage A forward run

Hand-back run 2 (spec 6.4, after rulings 13.1-13.3): 96 Jet A FTIR cases, config defaults (r_p 0.5, r_m 0.05, two-stream film L_e 0.35 m, 20 cells per segment), S0=0.2 S1=0 q=1, no fitting.

- Cases run: 96 (0 failed); S0 = 0.2, S1 = 0.0, q = 1.0; workers = 8
- Total run time: 387.3 s (6.5 min); median wall-clock per case 31.3 s
- Worst mass closure: sampling plane 5.40e-16, per reactor 5.94e-09
- Worst element closure: C 3.75e-07, H 4.37e-07, O 1.45e-08, N 8.83e-09
- beta_model range (total): 0.7642 to 0.7642; set 2: 0.7642 to 0.7642
- T_film_probe range: 803 to 1482 K; T_core_probe range: 983 to 1977 K
- Enthalpy closure: not meaningful at q > 0 (walls remove heat); worst value recorded in column closure_enthalpy_rel = 2.58e-03; the q = 0 value is measured in a separate test
- Not converged: 0

## Median ratio model / measured (EI on the carbon-balance basis)

| fuel | mode | n | NOx model/measured median (min-max) | CO model/measured median (min-max) |
|---|---|---|---|---|
| Jet A | pilot_and_main | 87 | 1.25 (0.291-2.4) | 1.03 (0.219-9.23) |
| Jet A | pilot_only | 9 | 0.345 (0.113-0.507) | 49.1 (44.5-76.9) |

Jet A pilot-and-main NOx median ratio 1.25: inside a factor 2.

Non-Jet-A fuels run with the Jet A mechanism (HyChem POSF10325) as a proxy until D7 is closed; UNMAPPED days likewise (flag column).
No parameter was fitted.
