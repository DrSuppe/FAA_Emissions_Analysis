"""Nitrogen-aware balances and dry basis (spec sections 3.7, 3.8; decision D18).

Common model: fuel CH_hc, dry air (O2 0.2095, N2 0.7905, M 28.965), film streams as pure N2.
Mole fractions are wet, not percent.
"""
from __future__ import annotations

import numpy as np

M_AIR, M_N2, X_O2 = 28.965, 28.0134, 0.2095
# constants of scripts/film_balance_check.py, kept so beta reproduces that script (Finding F1)
M_C_FB, M_H_FB = 12.011, 1.008


def beta_n2(x_co2: float, m_fuel: float, m_air: float, m_film: float, hc: float,
            m_c: float = M_C_FB, m_h: float = M_H_FB) -> float:
    """Fraction of the metered film N2 present in the sampled gas, from the measured wet carbon.

    ``x_co2`` is the exhaust carbon mole fraction: pass CO2 + CO + UHC(C1) for the carbon balance (default in the
    pipeline) or CO2 alone for the F1 value.

    Same formula as ``beta_from_co2`` in scripts/film_balance_check.py: complete combustion without film gives
    total moles n_C + n_H/2 + (X_O2 n_air - n_C - n_H/4) + (1 - X_O2) n_air; the measured total is n_C / x_CO2;
    the excess over the film-free total, divided by the metered film moles, is beta (1 = fully mixed film).
    """
    n_c = m_fuel / (m_c + hc * m_h)
    n_h = hc * n_c
    n_air = m_air / M_AIR
    tot_no_film = n_c + n_h / 2 + (X_O2 * n_air - n_c - n_h / 4) + (1 - X_O2) * n_air
    return float((n_c / x_co2 - tot_no_film) / (m_film / M_N2))


def far_carbon_balance(x_co2: float, x_co: float, x_uhc: float, hc: float, film_to_air_moles: float,
                       m_c: float = 12.0107, m_h: float = 1.00797, y_uhc: float = 4.0) -> float:
    """Fuel-air mass ratio of the sampled gas by carbon balance, referred to the combustion air alone.

    Per mole of sample: carbon c = x_CO2 + x_CO + x_UHC from fuel CH_hc; H2O = (hc c - y_UHC x_UHC)/2;
    O2 consumed = x_CO2 + x_CO/2 + H2O/2. Combustion air n_a and film N2 r n_a (r = metered film-to-air mole
    ratio) fill the remainder: n_a (1 + r) = 1 - (c + H2O) + consumed. FAR_cb = c (M_C + hc M_H) / (n_a M_air).
    """
    c = x_co2 + x_co + x_uhc
    h2o = (hc * c - y_uhc * x_uhc) / 2.0
    consumed = x_co2 + x_co / 2.0 + h2o / 2.0
    n_a = (1.0 - (c + h2o) + consumed) / (1.0 + film_to_air_moles)
    return float(c * (m_c + hc * m_h) / (n_a * M_AIR))


def phi_o2_balance(x_o2: float, hc: float, film_to_air_moles: float, far_st: float,
                   m_c: float = 12.0107, m_h: float = 1.00797) -> float:
    """Equivalence ratio from the measured wet O2 assuming complete combustion, with film N2 ratio r.

    Unknowns per mole of sample: fuel f (CH_hc units) and combustion air n_a. O2 = X n_a - f (1 + hc/4) and
    1 = f hc/4 + (1 + r) n_a, so f = (X/(1+r) - x_O2) / (X hc/(4(1+r)) + 1 + hc/4). phi = f M_fu/(n_a M_air)/FAR_st.
    Call with r = 0 for the film-free (air-only) formula; its difference from r > 0 is the error of ignoring the film.
    """
    r = film_to_air_moles
    f = (X_O2 / (1 + r) - x_o2) / (X_O2 * hc / (4 * (1 + r)) + 1 + hc / 4)
    n_a = (1 - f * hc / 4) / (1 + r)
    return float(f * (m_c + hc * m_h) / (n_a * M_AIR) / far_st)


def dry_basis(wet: dict, x_h2o_wet: float) -> dict:
    """x_dry = x_wet / (1 - x_H2O,wet) for every entry (ppm or %); invariant: x_dry (1 - x_H2O) = x_wet."""
    d = 1.0 - x_h2o_wet
    return {k: (v / d if d > 0 else np.nan) for k, v in wet.items()}
