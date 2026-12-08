"""Condensed-water rule (spec section 3.3).

Expected x_H2O = (H/C / 2) (x_CO2 - x_CO2,amb) for complete combustion. When x_CO2 > 0.5 % and
measured / expected < 0.25 the legacy reduction re-wets the sample (``+faa/waterCorrection.m``).

NOT IMPLEMENTED: the re-wetting correction itself. The kaysert volume with ``waterCorrection.m`` was not
mounted when this module was written, and the correction is not invented here. The rule is therefore
flag-only: the case is flagged ``water_condensing`` and its values are left uncorrected.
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


def apply_rewetting(*_args, **_kwargs):
    """Placeholder for the port of waterCorrection.m; raises until the MATLAB source has been read."""
    raise NotImplementedError("waterCorrection.m was not available; water rule is flag-only (see module doc)")
