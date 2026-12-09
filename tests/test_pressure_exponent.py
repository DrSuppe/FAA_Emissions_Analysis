"""Toy-table tests for src/faa_emissions_analysis/analysis/pressure_exponent.py (spec U8 part 1); no data files."""
import numpy as np
import pandas as pd

from faa_emissions_analysis.analysis import pressure_exponent as pe

N_TRUE = 0.5


def row(case, fuel, config, date, p_bar, phi=0.45, t3=760.0, tf=589.0, ei=None):
    ei = 10.0 * (p_bar / 10.0) ** N_TRUE if ei is None else ei  # planted P^0.5 at fixed phi/T3
    return dict(case=case, fuel=fuel, config=config, test_date=date, p_bar=p_bar, phi_metered=phi, t3_k=t3,
                t_fuel_avg_k=tf, ei_nox_g_kg=ei)


def toy():
    return pd.DataFrame([
        row(1, "Jet A", "A", "2022-01-10", 20.0),                      # target
        row(2, "Jet A", "A", "2022-01-12", 10.0, phi=0.452),           # same config, 2 days away
        row(3, "Jet A", "B", "2022-01-10", 10.0),                      # other config, same day, nearer in phi
        row(4, "Jet A", "A", "2022-01-20", 10.0),                      # same config, 10 days away
        row(5, "GS190", "A", "2022-02-01", 20.0),                      # target, no partner in tolerance
        row(6, "GS190", "A", "2022-02-02", 10.0, phi=0.50),            # dphi = 0.05 > 0.015
    ])


def targets_of(d):
    return d[d.p_bar > 15]


def test_pair_path_recovers_planted_exponent():
    d = toy()
    pairs = pe.make_pairs(targets_of(d), d)
    q = pe.pair_exponents(pairs, pe.SIGMA_LN_NOX)
    # case 2 has phi 0.452 but the same planted EI(P) only; EI independent of phi in the toy -> exact
    assert np.allclose(q.n, N_TRUE, atol=1e-12)
    assert np.allclose(q.sigma_n, 0.05 * np.sqrt(1 + 1 / q.k) / np.log(2))  # mean ln P ratio is ln 2
    f = pe.per_fuel(q)
    assert abs(f[f.fuel == "Jet A"].n_wmean.iloc[0] - N_TRUE) < 1e-12


def test_pairing_prefers_same_config_then_nearest_day():
    d = toy()
    p = pe.make_pairs(targets_of(d), d, rule="config_day_metric")
    assert p[p.case_hi == 1].case_lo.iloc[0] == "2"  # same config beats nearer-in-phi other config; 2 d beats 10 d
    d2 = d[d.case != 2]
    p2 = pe.make_pairs(targets_of(d2), d2, rule="file_order")
    assert p2[p2.case_hi == 1].case_lo.iloc[0] == "4"  # still same config (A, 10 d) over config B (0 d)
    d3 = d[~d.case.isin([2, 4])]
    p3 = pe.make_pairs(targets_of(d3), d3, rule="metric")
    assert p3[p3.case_hi == 1].case_lo.iloc[0] == "3"  # only the other config left


def test_out_of_tolerance_case_unmatched_and_listed():
    d = toy()
    p = pe.make_pairs(targets_of(d), d)
    r = p[p.case_hi == 5].iloc[0]
    assert not r.matched and pd.isna(r.get("case_lo"))
    assert 5 in set(p.case_hi)  # listed, not dropped
    assert 5 not in set(pe.pair_exponents(p, 0.05).case_hi)
    # tolerance edges: dT3 41 K and dT_fuel 21 K both reject
    d4 = pd.concat([d.iloc[[0]], pd.DataFrame([row(9, "Jet A", "A", "2022-01-10", 10.0, t3=801.0)])])
    assert not pe.make_pairs(targets_of(d4), d4).matched.iloc[0]
    d5 = pd.concat([d.iloc[[0]], pd.DataFrame([row(9, "Jet A", "A", "2022-01-10", 10.0, tf=610.0)])])
    assert not pe.make_pairs(targets_of(d5), d5).matched.iloc[0]


def test_regression_recovers_planted_exponent():
    rng = np.random.default_rng(0)
    rows = []
    for i, (fuel, p) in enumerate([(f, p) for f in ("Jet A", "GS190") for p in (10.0, 20.0) for _ in range(6)]):
        phi, t3 = rng.uniform(0.38, 0.5), rng.uniform(740, 780)
        ln = 2.7 + N_TRUE * np.log(p / 10) + 3.5 * (phi - 0.45) + 0.3 * (t3 - 760) / 100 + (0.1 if fuel == "Jet A" else 0)
        rows.append(row(i, fuel, "A", "2022-01-01", p, phi=phi, t3=t3, ei=float(np.exp(ln))))
    d = pd.DataFrame(rows)
    for inter in (False, True):
        g = pe.pooled_regression(d, inter)
        assert abs(g["coef"]["n"] - N_TRUE) < 1e-9 and g["resid_sd"] < 1e-9
    assert "phi_x_lnP" in pe.pooled_regression(d, True)["coef"]
    assert abs(pe.pooled_regression(d, False)["coef"]["b_phi"] - 3.5) < 1e-9


def test_all_partners_uses_mean_ln_ei_and_four_rules():
    d = pd.DataFrame([row(1, "Jet A", "A", "2022-01-10", 20.0, ei=30.0),
                      row(2, "Jet A", "A", "2022-01-11", 10.0, ei=10.0),
                      row(3, "Jet A", "A", "2022-01-12", 10.0, ei=14.0)])
    q = pe.pair_exponents(pe.make_pairs(targets_of(d), d), 0.05)
    assert q.k.iloc[0] == 2 and q.case_lo.iloc[0] == "2;3"
    assert np.isclose(q.n.iloc[0], (np.log(30.0) - (np.log(10.0) + np.log(14.0)) / 2) / np.log(2))
    assert np.isclose(q.sigma_n.iloc[0], 0.05 * np.sqrt(1.5) / np.log(2))
    assert len(pe.RULES) == 4
    for r in pe.RULES:  # every rule runs and matches the target
        assert pe.make_pairs(targets_of(d), d, rule=r).matched.all()
