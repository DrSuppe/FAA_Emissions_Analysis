"""Condensed-water rule and legacy re-wetting (spec section 3.3).

Port of the MATLAB ``+faa/waterCorrection.m`` (kaysert package) and of the water block of
``+faa/computeEmissions.m``. All quantities are mole fractions. Relations (legacy script
COMRAD_EmissionsRedux.m lines 157-185, stoichiometry CH_y + air -> CO2 + (y/2) H2O):

    x_H2O,prod = (x_CO2 - x_CO2,amb) HC / 2                                (1)
    x_CO2,new  = x_CO2,old (1 - (x_H2O,new - x_H2O,old))                   (2)

iterated from the measured values until |x_CO2,new - x_CO2,old| < 1e-12 (max 1000 passes). Outputs:
x_H2O,est, x_CO2,est and factor = x_CO2,est / x_CO2,meas, applied to every species mean and std except H2O.
Ambient humidity is zero (dried facility air). Auto rule (computeEmissions.m): ratio = x_H2O,meas /
[(HC/2)(x_CO2 - x_CO2,amb)] < 0.25 and x_CO2 > 0.5 % -> condensing. When corrected, the reported
H2O = 100 x_H2O,est and its std = 0.5 x CO2 std (legacy estimate).

Modes: ``legacy`` (apply the correction when the rule or the per-day override says so) and ``flag``
(detect and flag only, values uncorrected).
"""
from __future__ import annotations


def water_check(
    x_co2: float,
    x_h2o: float,
    hc: float,
    x_co2_amb: float = 412e-6,
    ratio_limit: float = 0.25,
    co2_min: float = 0.005,
) -> tuple[float, float, bool]:
    """Return (expected x_H2O, measured/expected, condensing flag). Inputs are mole fractions (not %)."""
    expected = (hc / 2.0) * (x_co2 - x_co2_amb)
    ratio = x_h2o / expected if expected > 0 else float("nan")
    flag = bool(x_co2 > co2_min and ratio == ratio and ratio < ratio_limit)
    return expected, ratio, flag


def rewet(x_co2_meas: float, x_h2o_meas: float, hc: float, x_co2_amb: float = 412e-6) -> tuple[float, float, float, int]:
    """Port of waterCorrection.m: returns (factor, x_H2O_est, x_CO2_est, n_iter); equations (1), (2) in the module doc."""
    x_co2, x_h2o = x_co2_meas, x_h2o_meas
    delta, n = 1.0, 0
    while delta > 1e-12 and n < 1000:
        x_h2o_new = (x_co2 - x_co2_amb) / 2.0 * hc
        x_co2_new = x_co2 * (1.0 - (x_h2o_new - x_h2o))
        delta = abs(x_co2_new - x_co2)
        x_co2, x_h2o = x_co2_new, x_h2o_new
        n += 1
    return x_co2 / x_co2_meas, x_h2o, x_co2, n
