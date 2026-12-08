"""Emission indices on the carbon-balance basis and on the metered basis (spec sections 3.5, 3.6).

Carbon-balance basis, port of the MATLAB ``+faa/emissionIndexFactor.m`` (SAE ARP1533 form; equation
numbers not verified against the standard text). All inputs are mole fractions (ppm x 1e-6, % / 100):

    Z   = (2 - x_CO - (2 - y_UHC/2) x_UHC + x_NO2) / (x_CO2 + x_CO + x_UHC)
    P0  = (2 Z - H/C) / (4 (1 + x_H2O,amb - x_CO2,amb Z / 2))
    EIf = 1e-6/(x_CO2 + x_CO + x_UHC) * 1000/(M_C + H/C M_H) * (1 + x_CO2,amb P0)   [per ppm]
    EI_i = ppm_i M_i EIf = x_i M_i /(x_CO2 + x_CO + x_UHC) * 1000/(M_C + H/C M_H) * (1 + x_CO2,amb P0)  [g/kg]
    eta_B = (1 - 10.109 EI_CO/(1000 LHV) - EI_UHC/1000) * 100

Legacy mode: x_H2O,amb = 0 and the MATLAB constants. Humid mode: x_H2O,amb from RH, T_amb, p_amb (Magnus).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

M_AIR, M_N2, X_O2_AIR = 28.965, 28.0134, 0.2095


@dataclass(frozen=True)
class EIConstants:
    """Legacy constants (MATLAB script values; do not change silently, spec invariant 2)."""

    m_c: float = 12.0107
    m_h: float = 1.00797
    y_uhc: float = 4.0
    m_no: float = 30.006
    m_no2: float = 46.0055
    m_co: float = 28.01
    m_ch4: float = 16.04
    lhv_co: float = 10.109  # MJ/kg


LEGACY = EIConstants()
UHC_WEIGHTS = {"ch4_ppm": 1.1, "c2h6_ppm": 2.0, "c2h4_ppm": 1.9, "c2h2_ppm": 2.4, "c3h6_ppm": 2.85, "diesel_ppm": 1.35}


def uhc_fid_equivalent(ppm: dict) -> float:
    """FID-equivalent UHC [ppm as CH4] = 1.1 CH4 + 2.0 C2H6 + 1.9 C2H4 + 2.4 C2H2 + 2.85 C3H6 + 1.35 Diesel.

    Weights are carried from the legacy script, [unverified]. Missing species count as 0.
    """
    return float(sum(w * (ppm.get(k, 0.0) if ppm.get(k, 0.0) == ppm.get(k, 0.0) else 0.0) for k, w in UHC_WEIGHTS.items()))


def humid_ambient_h2o(rh_pct: float, t_amb_k: float, p_amb_pa: float) -> float:
    """Ambient water mole fraction from RH [%], T [K], p [Pa]: es = 6.1094 hPa exp(17.625 T/(243.04 + T)), T in C."""
    t_c = t_amb_k - 273.15
    es_hpa = 6.1094 * np.exp(17.625 * t_c / (243.04 + t_c))
    return float(rh_pct / 100.0 * es_hpa / (p_amb_pa / 100.0))


@dataclass
class EIResult:
    z: float
    p0: float
    eif: float  # per ppm [g/kg/ppm per unit molar mass], as in the MATLAB file
    ei_co: float
    ei_no: float
    ei_no2: float
    ei_nox: float
    ei_uhc: float
    eta_b: float
    std: dict = field(default_factory=dict)


def _ei_core(x_co2, x_co, x_uhc, x_no, x_no2, hc, lhv, x_co2_amb, x_h2o_amb, c: EIConstants) -> dict:
    s = x_co2 + x_co + x_uhc
    z = (2.0 - x_co - (2.0 - c.y_uhc / 2.0) * x_uhc + x_no2) / s
    p0 = (2.0 * z - hc) / (4.0 * (1.0 + x_h2o_amb - x_co2_amb * z / 2.0))
    eif = 1e-6 / s * 1000.0 / (c.m_c + hc * c.m_h) * (1.0 + x_co2_amb * p0)
    ppm = lambda x: x * 1e6  # noqa: E731
    ei_co = ppm(x_co) * c.m_co * eif
    ei_no = ppm(x_no) * c.m_no * eif
    ei_no2 = ppm(x_no2) * c.m_no2 * eif
    ei_nox = (ppm(x_no) + ppm(x_no2)) * c.m_no2 * eif
    ei_uhc = ppm(x_uhc) * c.m_ch4 * eif
    eta = (1.0 - c.lhv_co * ei_co / (1000.0 * lhv) - ei_uhc / 1000.0) * 100.0
    return {"z": z, "p0": p0, "eif": eif, "ei_co": ei_co, "ei_no": ei_no, "ei_no2": ei_no2, "ei_nox": ei_nox,
            "ei_uhc": ei_uhc, "eta_b": eta}


def emission_index_cb(
    x_co2: float, x_co: float, x_uhc: float, x_no: float, x_no2: float, hc: float, lhv: float,
    x_co2_amb: float = 412e-6, x_h2o_amb: float = 0.0, const: EIConstants = LEGACY,
    stds: dict | None = None,
) -> EIResult:
    """Carbon-balance EI [g/kg fuel] (formulas in the module docstring). Dilution-invariant by construction.

    ``stds``: optional window stds (mole fractions) keyed co2, co, uhc, no, no2; propagated to the EIs by
    first-order quadrature with a numerical Jacobian (covariances ignored).
    """
    args = dict(x_co2=x_co2, x_co=x_co, x_uhc=x_uhc, x_no=x_no, x_no2=x_no2)
    base = _ei_core(**args, hc=hc, lhv=lhv, x_co2_amb=x_co2_amb, x_h2o_amb=x_h2o_amb, c=const)
    std: dict = {}
    if stds:
        keys = {"co2": "x_co2", "co": "x_co", "uhc": "x_uhc", "no": "x_no", "no2": "x_no2"}
        var = {k: 0.0 for k in ("ei_co", "ei_no", "ei_no2", "ei_nox", "ei_uhc", "eta_b")}
        for short, arg in keys.items():
            sd = stds.get(short)
            if sd is None or not np.isfinite(sd) or sd == 0:
                continue
            h = max(abs(args[arg]) * 1e-6, 1e-12)
            pert = dict(args)
            pert[arg] = args[arg] + h
            up = _ei_core(**pert, hc=hc, lhv=lhv, x_co2_amb=x_co2_amb, x_h2o_amb=x_h2o_amb, c=const)
            for k in var:
                var[k] += ((up[k] - base[k]) / h * sd) ** 2
        std = {k: float(np.sqrt(v)) for k, v in var.items()}
    return EIResult(**base, std=std)


@dataclass(frozen=True)
class Rig:
    """Metered flows [kg/s]: dry air, total fuel (three streams summed), total film N2 (two streams)."""

    mdot_air: float
    mdot_fuel: float
    mdot_film: float
    x_h2o_amb: float = 0.0


def exhaust_moles(rig: Rig, hc: float, x_co2: float, x_co: float, x_uhc: float, c: EIConstants = LEGACY) -> float:
    """Exhaust molar flow N_exh [kmol/s] from the metered streams (spec 3.6).

    Fuel as CH_hc; carbon split into CO2/CO/UHC (as CH4, y_UHC = 4) by the measured ratios; remaining H to
    H2O; O2 consumed = n_CO2 + n_CO/2 + n_H2O/2; unreacted air O2 and N2 pass through; humidity of the
    air (water on a dry-air basis) and both film streams (as N2) added; ambient CO2 neglected.
    """
    n_c = rig.mdot_fuel / (c.m_c + hc * c.m_h)
    n_h = hc * n_c
    s = x_co2 + x_co + x_uhc
    n_co2, n_co, n_uhc = n_c * x_co2 / s, n_c * x_co / s, n_c * x_uhc / s
    n_h2o_prod = (n_h - c.y_uhc * n_uhc) / 2.0
    consumed = n_co2 + n_co / 2.0 + n_h2o_prod / 2.0
    n_air = rig.mdot_air / M_AIR
    n_w = n_air * rig.x_h2o_amb / (1.0 - rig.x_h2o_amb)
    n_o2 = X_O2_AIR * n_air - consumed
    n_n2 = (1.0 - X_O2_AIR) * n_air + rig.mdot_film / M_N2
    return float(n_co2 + n_co + n_uhc + n_h2o_prod + n_w + n_o2 + n_n2)


def emission_index_metered(
    x: dict, rig: Rig, hc: float, x_co2: float, x_co: float, x_uhc: float, molar_mass: dict,
    c: EIConstants = LEGACY,
) -> dict:
    """Metered-basis EI_i = x_i M_i N_exh / m_fuel x 1000 [g/kg] for each species in *x* (mole fractions).

    ``molar_mass`` maps the same keys to g/mol. Ratio to the carbon-balance EI is the probe
    representativeness check (1 for a fully mixed sample with correct metering).
    """
    n_exh = exhaust_moles(rig, hc, x_co2, x_co, x_uhc, c)
    # N_exh is in kmol/s (kg/s over g/mol), so x M N / m_fuel is kg/kg; x1000 gives g/kg
    return {k: x[k] * molar_mass[k] * n_exh / rig.mdot_fuel * 1000.0 for k in x}
