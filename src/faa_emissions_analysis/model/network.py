"""Stage A combustor reactor network in Cantera (spec docs/specs/crn_stage_a.md, sections 3 and 6).

Topology: three fuelled sections (pilot primary, pilot secondary, main), each a bank of PSRs on a Gauss-Hermite
quadrature in equivalence ratio; a shared recirculation PSR R; a PFR chain (cascade of PSRs) with N2 film
entrainment; heat loss through Cantera Walls. All mass-flow-controller settings are solved in closed form
(`solve_mass_flows`) before the network is built, so every reactor has in = out and the cyclic network is
integrated straight to steady state with `ReactorNet.advance_to_steady_state` (no outer iteration).

D39 switches (spec docs/specs/crn_stage_b.md 2.5, 2.6), both off by default (config defaults.e1_shape, defaults.pilot_unmixedness):
  e1_shape linear (default): f = kappa_d softplus_eps(T_fuel_main - 366 K)   [stoich_fraction]
  e1_shape saturating:       f = f_max (1 - exp(-softplus_eps(T_fuel_main - 366 K)/tau_d)), eps = 5 K as for the linear form
                             (f <= 1 cap in both; kappa_d unused here, f_max and tau_d unused in the linear form)
  pilot_unmixedness separate:  S of pilot_primary and pilot_secondary = FreeParameters.S_pilot (constant in T_fuel); main keeps
                        S = softplus_floor(S0 + S1 (T_fuel - t_ref)).
"""

from __future__ import annotations

import math
import time
from dataclasses import replace
from typing import Any, Mapping

import numpy as np
from scipy.special import log_ndtr, ndtr, ndtri

from .case_inputs import air_composition, section_air_flows
from .network_config import resolve_mechanism
from .network_types import (
    CaseInputs,
    CombustorNetworkConfig,
    FreeParameters,
    GasState,
    NetworkResult,
    ReactorState,
)

SECTION_KEYS = {"pilot_primary": "PP", "pilot_secondary": "PS", "main": "M"}
PHI_FLOOR = 0.05  # spec 3.1: nodes below this are clipped
W_EXT_FLOOR = 1.0e-8  # minimum air mass fraction of every node of the split quadrature (see split_quadrature)
TRACKED = ("CO2", "H2O", "O2", "N2", "CO", "NO", "NO2", "N2O")
M_NO2 = 46.0055  # g/mol
PRESSURE_K_REL = 1.0e-2  # pressure-controller gain: a 1 % pressure error changes the flow by 100 % of the edge flow
RTOL, ATOL = 1.0e-9, 1.0e-15
STEADY_RESIDUAL = 0.0  # advance_to_steady_state residual threshold (0 = Cantera default, 10 rtol)

_GAS_CACHE: dict[str, Any] = {}


def get_gas(mechanism: str, slot: str = ""):
    """Process-wide cached Solution (loading the mechanism is the expensive part); reactors clone it."""
    import cantera as ct

    path = resolve_mechanism(mechanism)
    key = path + "#" + slot
    if key not in _GAS_CACHE:
        _GAS_CACHE[key] = ct.Solution(path)
    return _GAS_CACHE[key]


# ----------------------------------------------------------------------------------------------------------
# Quadrature and closed-form flows (pure Python, no Cantera)
# ----------------------------------------------------------------------------------------------------------
def gauss_hermite(n_bins: int) -> tuple[np.ndarray, np.ndarray]:
    """Standard-normal Gauss-Hermite nodes z (descending) and weights (sum 1); n=3: z = sqrt3, 0, -sqrt3; w = 1/6, 2/3, 1/6."""
    z, w = np.polynomial.hermite_e.hermegauss(n_bins)
    w = w / w.sum()
    order = np.argsort(-z)
    z, w = z[order], w[order]
    z = np.where(np.abs(z) < 1e-14, 0.0, z)
    return z, w


def bank_bins(phi_mean: float, s: float, n_bins: int, fuel: float, air: float, far: float) -> list[dict[str, float]]:
    """Bins of one section (spec 3.1, ruling 13.2). The quadrature weights go on AIR mass: air_k = w_k air,
    fuel_k = w_k phi_k air FAR_st, so every bin sits exactly at its node phi and the air total is exact. The fuel
    total is conserved to rounding (sum w_k phi_k = phi_mean for the symmetric rule); if the phi floor clipped a
    node the fuel is rescaled to the section total."""
    if fuel <= 0.0:
        return [{"w": 1.0, "phi": 0.0, "fuel": 0.0, "air": air}]
    z, w = gauss_hermite(n_bins)
    phi_k = np.maximum(phi_mean * (1.0 + s * z), PHI_FLOOR)
    fuel_k = w * phi_k * air * far
    if np.any(phi_mean * (1.0 + s * z) < PHI_FLOOR):
        fuel_k = fuel_k * (fuel / fuel_k.sum())
    return [
        {"w": float(w[k]), "phi": float(phi_k[k]), "fuel": float(fuel_k[k]), "air": float(w[k] * air)}
        for k in range(len(w))
    ]


def effective_s(s_raw: float, floor: Mapping[str, Any]) -> float:
    """Unmixedness S after the floor (spec crn_stage_b.md 1.4). hard: max(S, 0), Stage A. softplus:
    eps log(1 + exp(S/eps)) written overflow-safe as max(S, 0) + eps log1p(exp(-|S|/eps)); it is smooth, positive,
    and within eps exp(-|S|/eps) of max(S, 0) away from 0 (value eps log 2 at S = 0)."""
    if floor["kind"] == "hard":
        return max(s_raw, 0.0)
    eps = float(floor["eps"])
    return max(s_raw, 0.0) + eps * math.log1p(math.exp(-abs(s_raw) / eps))


def split_quadrature(phi_mean: float, s: float, phi_ext: float, n_burning: int) -> dict[str, np.ndarray | float]:
    """Extinction-split quadrature of the Gaussian phi ~ N(phi_mean, (S phi_mean)^2) cut at phi_ext (spec 1.3).

    Burning panel (z > z_ext, z_ext = (phi_ext/phi_mean - 1)/S): n_burning Gauss-Legendre nodes in probability
    space, i.e. the node probabilities are uniform-rule points on the upper tail [Phi(z_ext), 1], so every node is
    interior; panel mass 1 - Phi(z_ext). Extinguished panel: one node at the truncated-normal conditional mean
    z = -phi_n(z_ext)/Phi(z_ext) (inverse Mills ratio), mass Phi(z_ext). All weights are smooth in
    (S, phi_mean, phi_ext). Returns z/phi/w of the burning nodes (descending z) and of the extinguished node."""
    s = max(float(s), 1.0e-9)
    z_ext = float(np.clip((phi_ext / phi_mean - 1.0) / s, -37.0, 37.0))
    p_ext = float(ndtr(z_ext))  # Gaussian mass below the cut
    p_burn = float(ndtr(-z_ext))  # = 1 - p_ext, accurate in the tail
    # Mass floor on EVERY node: w = (1 - m W) p + W with m = n_burning + 1 nodes. A node whose panel mass is 1e-22 to
    # 1e-39 (lean tail with large |z_ext|, or the burning panel when the whole bank is below the cut, case 65) makes
    # Cantera's march fail (negative reactor mass, density < 0) or crawl (135 s instead of 9 s, case 62). The map is
    # affine in the panel masses, so it is as smooth as they are, the weights still sum to 1, and the bias is at most
    # m W = 6e-8 of the air.
    n_nodes = n_burning + 1
    scale = 1.0 - n_nodes * W_EXT_FLOOR
    w_ext = scale * p_ext + W_EXT_FLOOR
    w_burn = scale * p_burn
    xg, wg = np.polynomial.legendre.leggauss(n_burning)
    x, wl = 0.5 * (xg + 1.0), 0.5 * wg  # nodes/weights on [0, 1]
    z_b = -ndtri(p_burn * (1.0 - x))  # upper-tail probability p_burn (1 - x) -> z above the cut
    order = np.argsort(-z_b)
    z_b, w_b = z_b[order], (w_burn * wl + W_EXT_FLOOR)[order]
    lam = math.exp(-0.5 * z_ext * z_ext - 0.5 * math.log(2.0 * math.pi) - float(log_ndtr(z_ext)))
    z_e = -lam
    return {
        "z_ext": z_ext, "w_ext": w_ext,
        "z_b": z_b, "w_b": w_b, "phi_b": phi_mean * (1.0 + s * z_b),
        "z_e": z_e, "phi_e": phi_mean * (1.0 + s * z_e),
    }


def bank_bins_split(phi_mean: float, s: float, n_burning: int, fuel: float, air: float, far: float, phi_ext: float):
    """Bins of a section under the extinction-split scheme: n_burning burning bins (descending phi) followed by the
    extinguished bin (branch 'extinguished', started from the non-reacting inflow in build_network). Weights go on
    air as in `bank_bins` (air total exact); fuel is rescaled to the section total (asserted to 1e-12)."""
    if fuel <= 0.0:
        return [{"w": 1.0, "phi": 0.0, "fuel": 0.0, "air": air}]
    q = split_quadrature(phi_mean, s, phi_ext, n_burning)
    w = np.concatenate([q["w_b"], [q["w_ext"]]])
    phi_k = np.maximum(np.concatenate([q["phi_b"], [q["phi_e"]]]), PHI_FLOOR)
    fuel_k = w * phi_k * air * far
    fuel_k = fuel_k * (fuel / fuel_k.sum())
    assert abs(fuel_k.sum() - fuel) <= 1e-12 * fuel and abs(w.sum() - 1.0) <= 1e-12
    out = []
    for k in range(len(w)):
        out.append({"w": float(w[k]), "phi": float(phi_k[k]), "fuel": float(fuel_k[k]), "air": float(w[k] * air),
                    "branch": "extinguished" if k == len(w) - 1 else "burning"})
    return out


E1_FALSIFY_T_K, E1_FALSIFY_F = 589.0, 0.6  # spec 2.3: f(589 K) > 0.6 makes E1 physically implausible (fallback E2); reported, never clipped


def stoich_fraction(kappa_d: float, t_fuel_main: float, sm: Mapping[str, Any], shape: str = "linear",
                    f_max: float = 0.0, tau_d: float = 100.0) -> float:
    """E1 fraction f = kappa_d softplus_eps(T_fuel_main - T_ref) of the main fuel burnt in the stoichiometric bin D
    (spec crn_stage_b.md 2.4; eps = sm['eps_k'] = 5 K, T_ref = 366 K). 0 when E1 is off or kappa_d = 0.
    Physical cap f <= 1 only; the spec's falsification test f(589 K) > 0.6 is `e1_falsified`, not a clip."""
    if not sm["enabled"]:
        return 0.0
    sp = effective_s(t_fuel_main - float(sm["t_ref_k"]), {"kind": "softplus", "eps": sm["eps_k"]})  # softplus_eps(T - T_ref) [K]
    if shape == "saturating":  # D39, spec 2.5: f = f_max (1 - exp(-softplus_eps(T - T_ref)/tau_d)); same smoothing at the threshold
        if f_max <= 0.0:
            return 0.0
        return min(1.0, float(f_max) * -math.expm1(-sp / float(tau_d)))
    if kappa_d <= 0.0:
        return 0.0
    return min(1.0, float(kappa_d) * sp)


def e1_falsified(kappa_d: float, sm: Mapping[str, Any], shape: str = "linear", f_max: float = 0.0, tau_d: float = 100.0) -> bool:
    """Spec 2.3 falsifier: f(589 K) > 0.6 (E1 implausible; the E2 fallback takes over)."""
    return stoich_fraction(kappa_d, E1_FALSIFY_T_K, sm, shape, f_max, tau_d) > E1_FALSIFY_F


_EXT_CACHE: dict[tuple, float] = {}


def psr_eval(gas, cs, ctx: Mapping[str, Any], phi: float) -> dict[str, Any]:
    """Isolated-PSR probe of one bin (spec 1.3, 1.6): time march from the HP equilibrium of the bin's own inflow.

    ctx: p4, y_air, y_fuel, t3, t_fuel, far, v (m3 per kg/s of fresh), c (recycle per fresh), r_state (T, Y of R),
    wall (area per unit volume, T_wall, U), rtol, atol. Returns the residual g = T_out - (T_in + T_eq)/2 (> 0 =
    burning branch; smooth on each branch), the final state and the unreacted-mix / equilibrium temperatures."""
    p4, far, c = ctx["p4"], ctx["far"], ctx["c"]
    t_r, y_r = ctx["r_state"]
    wall, v = ctx["wall"], ctx["v"]
    f = phi * far / (1.0 + phi * far)
    _mix_hp(gas, p4, [(1.0 - f, ctx["t3"], ctx["y_air"]), (f, ctx["t_fuel"], ctx["y_fuel"]), (c, t_r, y_r)])
    t_in, y_in = gas.T, gas.Y.copy()
    _equilibrate_hp(gas)
    t_eq, y_eq = gas.T, gas.Y.copy()
    net_wall = (wall[0] * v, wall[1]) if wall[0] > 0.0 else None
    try:
        cs.solve(gas, p4, v, (1.0 + c, t_in, y_in), net_wall, wall[2], ctx["y_air"], init=(t_eq, y_eq),
                 rtol=ctx["rtol"], atol=ctx["atol"])
    except Exception:  # noqa: BLE001 - Cantera failure to converge = no burning solution found
        return {"g": -(0.5 * (t_eq - t_in)), "T": t_in, "Y": y_in, "t_in": t_in, "t_eq": t_eq}
    t_out = float(cs.reac.phase.T)
    return {"g": t_out - 0.5 * (t_in + t_eq), "T": t_out, "Y": cs.reac.phase.Y.copy(), "t_in": t_in, "t_eq": t_eq}


def make_psr_stream(gas, ctx: Mapping[str, Any]):
    return _CellStream(gas, ctx["p4"], ctx["y_air"], with_wall=ctx["wall"][0] > 0.0 and ctx["wall"][2] > 0.0)


def extinction_limit(gas, ctx: Mapping[str, Any], phi_hi: float, tol: float) -> float:
    """phi_ext: the lowest bin phi at which an isolated PSR still has a burning solution (spec 1.3, 1.6).

    Bisection to `tol` between PHI_FLOOR and `phi_hi` on the sign of the PSR residual g (see `psr_eval`); the result
    is interpolated linearly in g between the last two brackets (lo extinguished, hi burning), so it moves smoothly
    with the inputs instead of in steps of `tol`. Cached per process on every input."""
    t_r, y_r = ctx["r_state"]
    key = (id(gas), round(ctx["p4"], 3), ctx["t3"], ctx["t_fuel"], ctx["far"], ctx["v"], ctx["c"], t_r, y_r.tobytes(),
           tuple(ctx["y_air"]), phi_hi, ctx["wall"], tol, ctx["rtol"], ctx["atol"])
    if key in _EXT_CACHE:
        return _EXT_CACHE[key]
    cs = make_psr_stream(gas, ctx)
    lo, hi = PHI_FLOOR, max(phi_hi, 2.0 * PHI_FLOOR)
    glo = psr_eval(gas, cs, ctx, lo)["g"]
    if glo > 0.0:
        res = lo
    else:
        ghi = psr_eval(gas, cs, ctx, hi)["g"]
        if ghi <= 0.0:
            res = hi
        else:
            while hi - lo > tol:
                mid = 0.5 * (lo + hi)
                gm = psr_eval(gas, cs, ctx, mid)["g"]
                if gm > 0.0:
                    hi, ghi = mid, gm
                else:
                    lo, glo = mid, gm
            res = lo + (hi - lo) * (-glo) / (ghi - glo)
    _EXT_CACHE[key] = res
    return res


def default_recycle(cfg: CombustorNetworkConfig, mode: str) -> tuple[float, float]:
    """(r_p, r_m) for the mode: split recycle (default) or the uniform single r (first-run definition)."""
    d = cfg.defaults
    if d.recycle == "uniform":
        r = d.recirculation_fraction[mode]
        return r, r
    sp = d.recirculation_split[mode]
    return sp["r_p"], sp["r_m"]


def default_r_back_main(cfg: CombustorNetworkConfig, mode: str) -> float:
    """Fraction of R's outflow returned to the main banks (spec 14.1); 0 for `recycle: uniform` (first-run record)."""
    d = cfg.defaults
    if d.recycle == "uniform":
        return 0.0
    return float(d.recirculation_split[mode].get("r_back_main", 0.5))


def _chain_segments(cfg: CombustorNetworkConfig):
    """PFR segments; with flame_zone_fraction_of_window < 1 the rest of the window section comes first as cells "W"."""
    from .network_types import PfrSegmentConfig

    geo, f = cfg.geometry, cfg.defaults.flame_zone_fraction_of_window
    segs = list(geo.segments)
    if f < 1.0:
        x_c = segs[0].x0_m
        segs.insert(
            0,
            PfrSegmentConfig("W", f * x_c, x_c, (1.0 - f) * geo.window_volume_m3, (1.0 - f) * geo.window_wall_area_m2,
                             geo.window_wall_temperature_k, segs[0].n_cells),
        )
    return segs


def _film_inflows(cfg: CombustorNetworkConfig, inputs: CaseInputs, l_mix: float) -> tuple[list[dict], dict]:
    """Cell list of the PFR chain with the film increments e(x) = 1 - exp(-(x - x_slot)/L_mix) (spec 3.4)."""
    geo = cfg.geometry
    film_mdot = {"set1": inputs.mdot_film_kg_s, "set2": inputs.mdot_film_down_kg_s}

    def e(film, x: float) -> float:
        return 1.0 - math.exp(-max(x - film.x_slot_m, 0.0) / l_mix)

    cells: list[dict] = []
    first_cell_of: dict[str, tuple[str, int]] = {}
    for seg in _chain_segments(cfg):
        dx = (seg.x1_m - seg.x0_m) / seg.n_cells
        for j in range(seg.n_cells):
            cells.append(
                {
                    "name": f"{seg.name}_{j + 1:02d}",
                    "segment": seg.name,
                    "volume": seg.volume_m3 / seg.n_cells,
                    "wall_area": seg.wall_area_m2 / seg.n_cells,
                    "wall_T": seg.wall_temperature_k,
                    "xa": seg.x0_m + j * dx,
                    "xb": seg.x0_m + (j + 1) * dx,
                    "film": {f.name: 0.0 for f in cfg.films},
                }
            )
    beta: dict[str, float] = {}
    for f in cfg.films:
        m = film_mdot[f.name]
        beta[f.name] = e(f, geo.x_probe_m)
        first_seg = cfg.geometry.segments[0].name
        member = [c for c in cells if c["segment"] in f.segments or (c["segment"] == "W" and first_seg in f.segments)]
        for i, c in enumerate(member):
            xa = f.x_slot_m if i == 0 else c["xa"]  # entrainment upstream of the first member cell goes into it
            c["film"][f.name] += m * (e(f, c["xb"]) - e(f, xa))
    for f in cfg.films:  # forced addition: the unentrained remainder goes into the last cell (full mix-out)
        cells[-1]["film"][f.name] += film_mdot[f.name] * (1.0 - beta[f.name])
    tot = sum(film_mdot.values())
    beta["total"] = sum(film_mdot[f.name] * beta[f.name] for f in cfg.films) / tot if tot > 0 else float("nan")
    return cells, beta


def solve_mass_flows(
    inputs: CaseInputs,
    cfg: CombustorNetworkConfig,
    r: float | tuple[float, ...] | None = None,
    params: FreeParameters | None = None,
    r_state: tuple[float, np.ndarray] | None = None,
) -> dict[str, Any]:
    """Closed-form controller settings: every reactor satisfies in = out by construction.

    Fresh flow f_i of every bank bin; P and M are the total fresh pilot and main flows. R takes fraction r_p of
    each pilot bank's outflow and r_m of each main bank's outflow. R's outflow m_R returns the fraction b =
    r_back_main to the three main-bank inlets (IRZ path, spec 14.1) and 1 - b to the pilot-bank inlets (CRZ path),
    each in proportion to the bank's fresh flow. Bank outflows are pilot P + (1 - b) m_R and main M + b m_R, so
    R in = r_p (P + (1 - b) m_R) + r_m (M + b m_R) = m_R, i.e.
    m_R = (r_p P + r_m M) / (1 - r_p (1 - b) - r_m b)   (denominator > 0 for r_p, r_m < 1).
    b = 0 recovers m_R = (r_p P + r_m M) / (1 - r_p) (the merged Stage A). The remainder of every bank outflow
    goes to the PFR chain, whose inflow is therefore F = P + M (plus the films).
    `r` is None (config), a float (uniform r), (r_p, r_m) or (r_p, r_m, r_back_main).
    `r_state` = (T, Y) of the recirculation PSR used for the extinction limits of the extinction-split scheme
    (None = HP equilibrium of the whole fresh stream, pass 0; spec crn_stage_b.md 1.3).
    """
    r_back = default_r_back_main(cfg, inputs.mode)
    if r is None:
        r_p, r_m = default_recycle(cfg, inputs.mode)
    elif isinstance(r, (tuple, list)):
        r_p, r_m = float(r[0]), float(r[1])
        if len(r) > 2:
            r_back = float(r[2])
    else:
        r_p = r_m = float(r)
        r_back = 0.0
    if not (0.0 <= r_p < 1.0 and 0.0 <= r_m < 1.0):
        raise ValueError("recirculation fractions must be in [0, 1)")
    if not 0.0 <= r_back <= 1.0:
        raise ValueError("r_back_main must be in [0, 1]")
    params = params or FreeParameters()
    d, geo = cfg.defaults, cfg.geometry
    split = d.flame_zone_split
    if abs(sum(split.values()) - 1.0) > 1e-12:
        raise ValueError("flame_zone_split must sum to 1")
    fuel = {
        "pilot_primary": inputs.mdot_fuel_pilot_primary_kg_s,
        "pilot_secondary": inputs.mdot_fuel_pilot_secondary_kg_s,
        "main": inputs.mdot_fuel_main_kg_s,
    }
    t_fuel = {
        "pilot_primary": inputs.t_fuel_pilot_primary_k,
        "pilot_secondary": inputs.t_fuel_pilot_secondary_k,
        "main": inputs.t_fuel_main_k,
    }
    air = section_air_flows(cfg, inputs.mdot_air_kg_s, fuel)
    sections: dict[str, dict] = {}
    split_names = set(d.quadrature["sections"]) if d.quadrature["scheme"] == "extinction_split" else set()
    for sc in cfg.sections:
        if fuel[sc.name] <= 0.0 and air[sc.name] <= 0.0:
            continue  # a section with no fresh flow (e.g. zero pilot-secondary fuel) gets no bank and no recycle
        phi_mean = (fuel[sc.name] / air[sc.name]) / inputs.far_stoich if air[sc.name] > 0 else 0.0
        if d.s_floor["kind"] == "hard":
            s_val = max(params.S0 + params.S1 * (t_fuel[sc.name] - d.t_ref_k), 0.0)  # Stage A, bit-identical
        else:
            s_val = effective_s(params.S0 + params.S1 * (t_fuel[sc.name] - d.t_ref_k), d.s_floor)
        if d.pilot_unmixedness == "separate" and sc.name != "main":  # D39, spec 2.6: constant S_pilot on the pilot sections
            if params.S_pilot is None:
                raise ValueError("pilot_unmixedness: separate needs FreeParameters.S_pilot")
            s_val = float(params.S_pilot)
        ext_info: dict[str, float] = {}
        f_d, bin_d = 0.0, None
        if sc.name == "main" and fuel[sc.name] > 0.0:  # E1 (spec 2.4): bin D carries f of the main fuel at phi_d
            f_d = stoich_fraction(params.kappa_d, t_fuel[sc.name], d.stoich_main, d.e1_shape, params.f_max, params.tau_d)
        if f_d > 0.0:
            fuel_d = f_d * fuel[sc.name]
            air_d = fuel_d / (float(d.stoich_main["phi_d"]) * inputs.far_stoich)
            if air_d >= air[sc.name]:
                raise ValueError("E1: the stoichiometric bin D needs more air than the main section has (f too large)")
            bin_d = {"w": air_d / air[sc.name], "phi": float(d.stoich_main["phi_d"]), "fuel": fuel_d, "air": air_d,
                     "branch": "burning", "stoich": True}
            sec_fuel, sec_air = fuel[sc.name] - fuel_d, air[sc.name] - air_d  # the rest of the main bank
            phi_rest = (sec_fuel / sec_air) / inputs.far_stoich
        else:
            sec_fuel, sec_air, phi_rest = fuel[sc.name], air[sc.name], phi_mean
        if sc.name in split_names and fuel[sc.name] > 0.0:
            phi_ext, psr_ctx = _section_phi_ext(inputs, cfg, params, sc.name, fuel, air, t_fuel, r_p, r_m, r_back, r_state, phi_rest)
            bins = bank_bins_split(phi_rest, s_val, int(d.quadrature["n_burning"]), sec_fuel, sec_air,
                                   inputs.far_stoich, phi_ext)
            z_ext = float(np.clip((phi_ext / phi_rest - 1.0) / max(s_val, 1.0e-9), -37.0, 37.0))
            ext_info = {"phi_ext": phi_ext, "z_ext": z_ext, "w_ext": float(ndtr(z_ext)), "psr_ctx": psr_ctx}
        else:
            bins = bank_bins(phi_rest, s_val, sc.n_bins, sec_fuel, sec_air, inputs.far_stoich)
        if bin_d is not None:
            bins = bins + [bin_d]
        sections[sc.name] = {**ext_info, "f_stoich": f_d,
            "fuel": fuel[sc.name],
            "air": air[sc.name],
            "fuel_T": t_fuel[sc.name],
            "phi_mean": phi_mean,
            "S": s_val,
            "bins": bins,
        }
    total_fresh = 0.0
    for sec in sections.values():
        for b in sec["bins"]:
            b["fresh"] = b["fuel"] + b["air"]
            total_fresh += b["fresh"]
    pilot = [n for n in ("pilot_primary", "pilot_secondary") if n in sections]
    pilot_fresh = sum(b["fresh"] for n in pilot for b in sections[n]["bins"])
    main_fresh = total_fresh - pilot_fresh
    m_r = (r_p * pilot_fresh + r_m * main_fresh) / (1.0 - (r_p * (1.0 - r_back) + r_m * r_back))
    if r_back > 0.0 and main_fresh <= 0.0:
        raise ValueError("r_back_main > 0 needs a main bank with fresh flow")
    frac_w = d.flame_zone_fraction_of_window
    for name, sec in sections.items():
        sec_fresh = sum(b["fresh"] for b in sec["bins"])
        if name in pilot:
            sec_rec = m_r * (1.0 - r_back) * sec_fresh / pilot_fresh
        else:
            sec_rec = m_r * r_back * sec_fresh / main_fresh
        sec["rec_in"] = sec_rec
        key = SECTION_KEYS[name]
        sec["volume"] = split[key] * frac_w * geo.window_volume_m3
        if sec["volume"] <= 0.0:
            raise ValueError(f"section {name} needs a positive flame-zone volume")
        for b in sec["bins"]:
            b["rec_in"] = sec_rec * b["fresh"] / sec_fresh
            b["out"] = b["fresh"] + b["rec_in"]
            b["to_R"] = (r_p if name in pilot else r_m) * b["out"]
            b["to_chain"] = b["out"] - b["to_R"]
            b["volume"] = sec["volume"] * b["fresh"] / sec_fresh
    if m_r == 0.0 and split["R"] != 0.0:
        raise ValueError("zero recirculation leaves the recirculation PSR without flow; set flame_zone_split R to 0")
    cells, beta = _film_inflows(cfg, inputs, d.l_mix_m)
    flow = sum(b["to_chain"] for sec in sections.values() for b in sec["bins"])
    for c in cells:
        c["in_prev"] = flow
        c["film_in"] = sum(c["film"].values())
        flow = flow + c["film_in"]
        c["out"] = flow
    return {
        "r_p": r_p,
        "r_m": r_m,
        "r_back_main": r_back,
        "sections": sections,
        "m_R": m_r,
        "R_volume": split["R"] * frac_w * geo.window_volume_m3 if m_r > 0.0 else 0.0,
        "cells": cells,
        "beta": beta,
        "mdot_total": flow,
        "mdot_expected": inputs.mdot_air_kg_s
        + sum(fuel.values())
        + inputs.mdot_film_kg_s
        + inputs.mdot_film_down_kg_s,
    }


def _fresh_equilibrium(inputs: CaseInputs, cfg: CombustorNetworkConfig, gas, y_air, y_fuel, y_n2) -> tuple[float, np.ndarray]:
    """(T, Y) of the HP equilibrium of the whole fresh stream: pass-0 state of R (continuous in theta)."""
    p4 = inputs.p4_pa
    streams = [(inputs.mdot_air_kg_s, inputs.t3_k, y_air), (inputs.mdot_film_kg_s, inputs.t_film_k, y_n2),
               (inputs.mdot_film_down_kg_s, inputs.t_film_down_k, y_n2)]
    for name in ("pilot_primary", "pilot_secondary", "main"):
        m = {"pilot_primary": inputs.mdot_fuel_pilot_primary_kg_s, "pilot_secondary": inputs.mdot_fuel_pilot_secondary_kg_s,
             "main": inputs.mdot_fuel_main_kg_s}[name]
        t = {"pilot_primary": inputs.t_fuel_pilot_primary_k, "pilot_secondary": inputs.t_fuel_pilot_secondary_k,
             "main": inputs.t_fuel_main_k}[name]
        if m > 0.0:
            streams.append((m, t, y_fuel))
    _mix_hp(gas, p4, [s for s in streams if s[0] > 0.0])
    _equilibrate_hp(gas)
    return float(gas.T), gas.Y.copy()


def _section_phi_ext(inputs, cfg, params, name, fuel, air, t_fuel, r_p, r_m, r_back, r_state, phi_mean) -> float:
    """Extinction limit of one section's bins. Per unit fresh flow every bin of a section has the same volume
    v = V_sec/fresh_sec and recycle ratio c = rec_sec/fresh_sec; both depend only on section totals (the fresh air
    is exact and the fuel conserved), so they are known before the bins (closed form of `solve_mass_flows`)."""
    d, geo = cfg.defaults, cfg.geometry
    gas = get_gas(cfg.mechanism)
    p4 = inputs.p4_pa
    gas.TPX = 300.0, p4, dict(air_composition(inputs.x_water))
    y_air = gas.Y.copy()
    y_fuel = np.zeros(gas.n_species)
    y_fuel[gas.species_index(cfg.fuel_species)] = 1.0
    gas.TPX = 300.0, p4, {"N2": 1.0}
    y_n2 = gas.Y.copy()
    tot = {n: fuel[n] + air[n] for n in fuel if fuel[n] > 0.0 or air[n] > 0.0}
    pilot = [n for n in ("pilot_primary", "pilot_secondary") if n in tot]
    pilot_fresh = sum(tot[n] for n in pilot)
    main_fresh = tot.get("main", 0.0)
    m_r = (r_p * pilot_fresh + r_m * main_fresh) / (1.0 - (r_p * (1.0 - r_back) + r_m * r_back))
    if name in pilot:
        c = m_r * (1.0 - r_back) / pilot_fresh
    else:
        c = m_r * r_back / main_fresh
    frac_w = d.flame_zone_fraction_of_window
    v = d.flame_zone_split[SECTION_KEYS[name]] * frac_w * geo.window_volume_m3 / tot[name]
    rs = r_state if r_state is not None else _fresh_equilibrium(inputs, cfg, gas, y_air, y_fuel, y_n2)
    u_wall = params.q * d.h_ref_w_m2_k
    wall = (geo.window_wall_area_m2 / geo.window_volume_m3, geo.window_wall_temperature_k, u_wall)
    phi_hi = min(1.0, max(2.0 * phi_mean, 0.3))
    ctx = {"p4": p4, "y_air": y_air, "y_fuel": y_fuel, "t3": inputs.t3_k, "t_fuel": t_fuel[name], "far": inputs.far_stoich,
           "v": v, "c": c, "r_state": rs, "wall": wall, "rtol": d.solver_rtol, "atol": d.solver_atol}
    return extinction_limit(gas, ctx, phi_hi, float(d.quadrature["phi_ext_tol"])), ctx


def total_volume(flows: Mapping[str, Any]) -> float:
    v = flows["R_volume"] + sum(sec["volume"] for sec in flows["sections"].values())
    return v + sum(c["volume"] for c in flows["cells"])


# ----------------------------------------------------------------------------------------------------------
# Cantera network
# ----------------------------------------------------------------------------------------------------------
def _equilibrate_hp(gas) -> None:
    """HP equilibrium for the initial guess only; silences Cantera's UserWarning "Temperature ... outside valid range
    of 300 K to 2000 K" locally (cosmetic, spec crn 14.4.4; the state, hence every result, is unchanged)."""
    import warnings

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="ChemEquil::equilibrate")
        gas.equilibrate("HP")


def _mix_hp(gas, p: float, streams: list[tuple[float, float, np.ndarray]]) -> None:
    """Set *gas* to the adiabatic constant-p mix of (mdot, T, Y) streams."""
    mtot = sum(m for m, _, _ in streams)
    y = np.zeros(gas.n_species)
    h = 0.0
    for m, t, yi in streams:
        gas.TPY = t, p, yi
        h += m * gas.enthalpy_mass
        y += m * yi
    gas.HPY = h / mtot, p, y / mtot


def build_network(
    inputs: CaseInputs,
    cfg: CombustorNetworkConfig,
    params: FreeParameters,
    r: float | tuple[float, float] | None = None,
    chain: bool = True,
    r_state: tuple[float, np.ndarray] | None = None,
    warm_bins: Mapping[str, tuple[float, np.ndarray]] | None = None,
):
    """Return (ReactorNet, registry). With chain=False the PFR cells are left out and the bank outflows go to a
    pressure-holding outlet (the staged solve of `run_case` then marches the chain, see `march_chain`). The registry holds reactors, flow devices, inlet streams and the closed-form flows.

    Continuation start (spec crn_stage_b.md 1.6), pass >= 1 of the extinction-split scheme: `r_state` also sets the
    initial state of R, and `warm_bins` (reactor name -> (T, Y) of the previous pass) the initial state of every bin
    above the cut that was burning there; a burning-panel bin without a burning previous state starts at the
    isolated-PSR burning state at its own inflow. Bins below the cut start from the non-reacting inflow."""
    import cantera as ct

    d = cfg.defaults
    flows = solve_mass_flows(inputs, cfg, r, params, r_state=r_state)
    r = (flows["r_p"], flows["r_m"])
    gas = get_gas(cfg.mechanism)
    p4 = inputs.p4_pa
    ns = gas.n_species
    fuel_idx = gas.species_index(cfg.fuel_species)

    def y_of(x: Mapping[str, float]) -> np.ndarray:
        gas.TPX = 300.0, p4, dict(x)
        return gas.Y.copy()

    y_air = y_of(air_composition(inputs.x_water))
    y_fuel = np.zeros(ns)
    y_fuel[fuel_idx] = 1.0
    y_n2 = y_of({"N2": 1.0})

    def reservoir(t: float, y: np.ndarray):
        gas.TPY = t, p4, y
        return ct.Reservoir(gas, clone=True)

    res_air = reservoir(inputs.t3_k, y_air)
    reactors: dict[str, Any] = {}
    devices: dict[str, Any] = {}
    keep: list[Any] = [res_air]
    inlets: list[tuple[float, float, np.ndarray]] = []
    walls: list[Any] = []
    wall_res: dict[float, Any] = {}
    u_wall = params.q * d.h_ref_w_m2_k

    def add_wall(reac, area: float, t_wall: float) -> None:
        if u_wall <= 0.0 or area <= 0.0:
            return
        if t_wall not in wall_res:
            wall_res[t_wall] = reservoir(t_wall, y_air)
        walls.append(ct.Wall(reac, wall_res[t_wall], A=area, U=u_wall))

    def make_reactor(name: str, volume: float, t: float, y: np.ndarray):
        gas.TPY = t, p4, y
        reac = ct.IdealGasReactor(gas, volume=volume, clone=True, name=name)
        reactors[name] = reac
        return reac

    # initial guess for every reactor: HP equilibrium of its own fresh inflow (burning branch)
    streams_all: list[tuple[float, float, np.ndarray]] = [(inputs.mdot_air_kg_s, inputs.t3_k, y_air)]
    streams_all += [
        (inputs.mdot_film_kg_s, inputs.t_film_k, y_n2),
        (inputs.mdot_film_down_kg_s, inputs.t_film_down_k, y_n2),
    ]
    sections = flows["sections"]
    bin_reactors: list[tuple[str, dict, Any]] = []
    burn_thresh: dict[str, float] = {}
    psr_cs: dict[str, Any] = {}
    for name, sec in sections.items():
        key = SECTION_KEYS[name]
        res_fuel = reservoir(sec["fuel_T"], y_fuel)
        keep.append(res_fuel)
        if sec["fuel"] > 0.0:
            streams_all.append((sec["fuel"], sec["fuel_T"], y_fuel))
            inlets.append((sec["fuel"], sec["fuel_T"], y_fuel))
        for k, b in enumerate(sec["bins"]):
            st = [(b["air"], inputs.t3_k, y_air)]
            if b["fuel"] > 0.0:
                st.append((b["fuel"], sec["fuel_T"], y_fuel))
            _mix_hp(gas, p4, st)
            if b.get("branch") != "extinguished":  # extinguished panel starts from the non-reacting mixed inflow
                t_mix = gas.T
                _equilibrate_hp(gas)
                if "branch" in b:
                    burn_thresh[f"{key}{k + 1}"] = 0.5 * (t_mix + gas.T)
                if r_state is not None and "branch" in b:  # continuation start
                    prev = (warm_bins or {}).get(f"{key}{k + 1}")
                    if prev is not None and prev[0] > burn_thresh[f"{key}{k + 1}"]:
                        gas.TPY = prev[0], p4, prev[1]
                    else:
                        ctx = sec["psr_ctx"]
                        if name not in psr_cs:
                            psr_cs[name] = make_psr_stream(gas, ctx)
                        ev = psr_eval(gas, psr_cs[name], ctx, b["phi"])
                        if ev["g"] > 0.0:  # burning state of the isolated PSR at the bin's own inflow
                            gas.TPY = ev["T"], p4, ev["Y"]
                        else:  # no burning solution found: fall back to the equilibrium guess
                            _mix_hp(gas, p4, st)
                            _equilibrate_hp(gas)
            reac = ct.IdealGasReactor(gas, volume=b["volume"], clone=True, name=f"{key}{k + 1}")
            reactors[f"{key}{k + 1}"] = reac
            ct.MassFlowController(res_air, reac, mdot=b["air"])
            if b["fuel"] > 0.0:
                ct.MassFlowController(res_fuel, reac, mdot=b["fuel"])
            frac = b["volume"] / geo_window(cfg)
            add_wall(reac, cfg.geometry.window_wall_area_m2 * frac, cfg.geometry.window_wall_temperature_k)
            bin_reactors.append((f"{key}{k + 1}", b, reac))
    inlets.append((inputs.mdot_air_kg_s, inputs.t3_k, y_air))
    inlets.append((inputs.mdot_film_kg_s, inputs.t_film_k, y_n2))
    inlets.append((inputs.mdot_film_down_kg_s, inputs.t_film_down_k, y_n2))

    # equilibrium of the whole fresh stream: initial guess for R and the PFR cells
    _mix_hp(gas, p4, [s for s in streams_all if s[0] > 0.0])
    _equilibrate_hp(gas)
    y_eq, t_eq = gas.Y.copy(), gas.T
    res_a = reservoir(300.0, y_air)  # dummy endpoints for the "primary" mass-flow controller of each pressure controller
    res_b = reservoir(300.0, y_air)
    keep += [res_a, res_b]

    def pressure_edge(up, down, mdot: float, name: str):
        primary = ct.MassFlowController(res_a, res_b, mdot=mdot)
        keep.append(primary)
        pc = ct.PressureController(up, down, primary=primary, K=PRESSURE_K_REL * mdot / p4)
        devices[name] = pc
        return pc

    def mass_edge(up, down, mdot: float, name: str):
        if mdot <= 0.0:
            return None
        mfc = ct.MassFlowController(up, down, mdot=mdot)
        devices[name] = mfc
        return mfc

    # cells
    cell_reactors = []
    for c in (flows["cells"] if chain else []):
        reac = make_reactor(c["name"], c["volume"], t_eq, y_eq)
        add_wall(reac, c["wall_area"], c["wall_T"])
        cell_reactors.append(reac)
    # banks -> first cell (or the chain-inlet reservoir when the chain is marched separately)
    first = cell_reactors[0] if chain else reservoir(300.0, y_air)
    keep.append(first) if not chain else None
    for i, (name, b, reac) in enumerate(bin_reactors):
        if b["to_chain"] > 0.0:
            pressure_edge(reac, first, b["to_chain"], f"{name}>chain")
    # recirculation reactor
    if flows["m_R"] > 0.0:
        reac_r = make_reactor("R", flows["R_volume"], *(r_state if r_state is not None else (t_eq, y_eq)))
        add_wall(
            reac_r,
            cfg.geometry.window_wall_area_m2 * flows["R_volume"] / cfg.geometry.window_volume_m3,
            cfg.geometry.window_wall_temperature_k,
        )
        back_bins = [(n, b, rc) for n, b, rc in bin_reactors if b["rec_in"] > 0.0]
        for i, (name, b, reac) in enumerate(bin_reactors):
            mass_edge(reac, reac_r, b["to_R"], f"{name}>R")
        # R's pressure controller needs authority: with the split scheme attach it to the bin with the largest recycle
        # flow (a bank of negligible weight cannot hold R's pressure); legacy banks keep the first bin (bit-identity)
        lead = max(range(len(back_bins)), key=lambda j: back_bins[j][1]["rec_in"]) if any("branch" in bb for _, bb, _ in back_bins) else 0
        for i, (name, b, reac) in enumerate(back_bins):
            if i == lead:
                pressure_edge(reac_r, reac, b["rec_in"], f"R>{name}")
            else:
                mass_edge(reac_r, reac, b["rec_in"], f"R>{name}")
    # films into the cells, chain edges
    res_film = {
        "set1": reservoir(inputs.t_film_k, y_n2),
        "set2": reservoir(inputs.t_film_down_k, y_n2),
    }
    keep += list(res_film.values())
    for c, reac in zip(flows["cells"] if chain else [], cell_reactors):
        for fname, m in c["film"].items():
            if m > 0.0:
                mass_edge(res_film[fname], reac, m, f"{fname}>{c['name']}")
    for i in range(len(cell_reactors) - 1):
        pressure_edge(cell_reactors[i], cell_reactors[i + 1], flows["cells"][i]["out"], f"{flows['cells'][i]['name']}>next")
    if chain:
        res_out = reservoir(300.0, y_air)
        keep.append(res_out)
        devices["out"] = pressure_edge(cell_reactors[-1], res_out, flows["cells"][-1]["out"], "out")

    net = ct.ReactorNet(list(reactors.values()))
    net.rtol, net.atol = cfg.defaults.solver_rtol, cfg.defaults.solver_atol  # the net built here: the bank solve when staged=True, the whole coupled chain when staged=False
    registry = {
        "reactors": reactors,
        "devices": devices,
        "inlets": inlets,
        "flows": flows,
        "keep": keep + walls,
        "gas": gas,
        "r": r,
        "film_reservoirs": res_film,
        "y_air": y_air,
        "y_n2": y_n2,
        "bin_names": [n for n, _, _ in bin_reactors],
        "wall_u": u_wall,
        "burn_thresh": burn_thresh,
    }
    return net, registry


def geo_window(cfg: CombustorNetworkConfig) -> float:
    return cfg.geometry.window_volume_m3


# ----------------------------------------------------------------------------------------------------------
# Post-processing
# ----------------------------------------------------------------------------------------------------------
def _tracked_x(reac, gas) -> dict[str, float]:
    ph = reac.phase
    xs = ph.X
    x = {sp: float(xs[ph.species_index(sp)]) for sp in TRACKED}
    names = ph.species_names
    c_atoms = np.array([ph.n_atoms(sp, "C") for sp in names], dtype=float)
    mask = np.array([sp not in ("CO2", "CO") for sp in names], dtype=float)
    x["UHC"] = float(np.sum(xs * c_atoms * mask))
    return x


def sampling_plane_state(result: NetworkResult) -> GasState:
    return result.sampling_plane


def _flow_sums(reac) -> tuple[float, float]:
    mdot_in = sum(dev.mass_flow_rate for dev in reac.inlets)
    mdot_out = sum(dev.mass_flow_rate for dev in reac.outlets)
    return mdot_in, mdot_out


def march_chain(inputs: CaseInputs, cfg: CombustorNetworkConfig, params: FreeParameters, reg: dict) -> dict[str, Any]:
    """Solve the PFR cascade cell by cell (feed-forward, so exactly equivalent to one coupled network).

    Cell j sees: the previous cell's steady outflow (or, for cell 1, the enthalpy/species mix of the bank
    outflows that go to the chain), plus its film increments at the manifold temperatures. Each cell is a
    one-reactor net with a pressure controller on its outlet, a Wall at its segment wall temperature, and the
    same closed-form flows as the coupled build.
    """
    import cantera as ct

    gas, flows, reactors = reg["gas"], reg["flows"], reg["reactors"]
    p4, ns = inputs.p4_pa, gas.n_species
    u_wall, d = reg["wall_u"], cfg.defaults
    streams = []
    for name in reg["bin_names"]:
        b = next(bb for sec_name, sec in flows["sections"].items() for k, bb in enumerate(sec["bins"]) if f"{SECTION_KEYS[sec_name]}{k + 1}" == name)
        ph = reactors[name].phase
        streams.append((b["to_chain"], float(ph.T), ph.Y.copy()))
    streams = [s for s in streams if s[0] > 0.0]
    _mix_hp(gas, p4, streams)
    t_in, y_in, m_in = gas.T, gas.Y.copy(), sum(s[0] for s in streams)
    film_T = {"set1": inputs.t_film_k, "set2": inputs.t_film_down_k}
    states, worst, last = [], 0.0, None
    keep = []
    for c in flows["cells"]:
        st = [(m_in, t_in, y_in)] + [(m, film_T[f], reg["y_n2"]) for f, m in c["film"].items() if m > 0.0]
        _mix_hp(gas, p4, st)
        t_mix, y_mix = gas.T, gas.Y.copy()
        up = ct.Reservoir(gas, clone=True)
        reac = ct.IdealGasReactor(gas, volume=c["volume"], clone=True, name=c["name"])
        mdot = c["out"]
        ct.MassFlowController(up, reac, mdot=mdot)
        gas.TPY = 300.0, p4, reg["y_air"]
        sink = ct.Reservoir(gas, clone=True)
        a_, b_ = ct.Reservoir(gas, clone=True), ct.Reservoir(gas, clone=True)
        prim = ct.MassFlowController(a_, b_, mdot=mdot)
        out = ct.PressureController(reac, sink, primary=prim, K=PRESSURE_K_REL * mdot / p4)
        if u_wall > 0.0 and c["wall_area"] > 0.0:
            gas.TPY = c["wall_T"], p4, reg["y_air"]
            wres = ct.Reservoir(gas, clone=True)
            keep.append((wres, ct.Wall(reac, wres, A=c["wall_area"], U=u_wall)))
        net = ct.ReactorNet([reac])
        net.rtol, net.atol = RTOL, ATOL
        net.advance_to_steady_state(residual_threshold=STEADY_RESIDUAL)
        ph = reac.phase
        m_o = out.mass_flow_rate
        worst = max(worst, abs(mdot - m_o) / mdot)  # diagnostic; the closed-form flow is what is carried on
        states.append(
            ReactorState(c["name"], float(ph.T), float(ph.P), float(reac.volume), float(reac.mass / mdot), float(mdot), _tracked_x(reac, gas))
        )
        t_in, y_in, m_in = float(ph.T), ph.Y.copy(), mdot
        last = (reac, out)
        keep.append((net, sink, a_, b_, prim, up))
    return {"states": states, "worst": worst, "last": last, "mdot_out": flows["cells"][-1]["out"]}


class _CellStream:
    """One reusable single-reactor PSR cell (T61): the reservoirs, controllers, optional Wall and ReactorNet are built
    once per stream and re-used for every cell by resetting the thermodynamic state and the scalar coefficients.
    Cloning Solution objects per cell (3 sink reservoirs + upstream + reactor + wall reservoir, ~18 ms each) was ~50 %
    of the two-stream march; the integration itself is unchanged, so every number is identical to a fresh build."""

    def __init__(self, gas, p4, y_air, with_wall=False):
        import cantera as ct

        self.ct = ct
        gas.TPY = 300.0, p4, y_air
        self.up = ct.Reservoir(gas, clone=True)
        self.reac = ct.IdealGasReactor(gas, volume=1.0e-3, clone=True)
        self.mfc = ct.MassFlowController(self.up, self.reac, mdot=1.0)
        self.sink, self.a_, self.b_ = (ct.Reservoir(gas, clone=True) for _ in range(3))
        self.prim = ct.MassFlowController(self.a_, self.b_, mdot=1.0)
        self.out = ct.PressureController(self.reac, self.sink, primary=self.prim, K=1.0)
        self.wres = self.wall = None
        if with_wall:  # area is set per cell (0 = adiabatic cell)
            self.wres = ct.Reservoir(gas, clone=True)
            self.wall = ct.Wall(self.reac, self.wres, A=0.0, U=0.0)
        self.net = ct.ReactorNet([self.reac])
        self.net.rtol, self.net.atol = RTOL, ATOL

    def solve(self, gas, p4, volume, stream, wall, u_wall, y_air, init=None, rtol=RTOL, atol=ATOL):
        m, t, y = stream
        use_wall = wall is not None and u_wall > 0.0 and wall[0] > 0.0
        self.up.phase.TPY = t, p4, y
        self.up.syncState()
        self.reac.phase.TPY = (t, p4, y) if init is None else (init[0], p4, init[1])  # init: burning-branch start
        self.reac.volume = volume
        self.reac.syncState()
        self.mfc.mass_flow_coeff = m
        self.prim.mass_flow_coeff = m
        self.out.pressure_coeff = PRESSURE_K_REL * m / p4
        for res in (self.sink, self.a_, self.b_):
            res.phase.TPY = 300.0, p4, y_air
            res.syncState()
        if use_wall:
            self.wres.phase.TPY = wall[1], p4, y_air
            self.wres.syncState()
            self.wall.area = wall[0]
            self.wall.heat_transfer_coeff = u_wall
        elif self.wall is not None:
            self.wall.area = 0.0
        self.net = self.ct.ReactorNet([self.reac])  # fresh integrator per cell: no solver history carried over
        self.net.rtol, self.net.atol = rtol, atol
        self.net.advance_to_steady_state(residual_threshold=STEADY_RESIDUAL)


def _cell_steady(gas, p4, volume, stream, wall, u_wall, name, y_air, cs=None):
    """One PSR cell fed by one (mdot, T, Y) stream with an optional (area, T_wall) Wall; returns its steady state.

    ``cs`` is the stream's reusable :class:`_CellStream` (built on first use)."""
    m, t, y = stream
    cs = cs if cs is not None else _CellStream(gas, p4, y_air, with_wall=wall is not None)
    cs.solve(gas, p4, volume, stream, wall, u_wall, y_air)
    reac = cs.reac
    gas.TPY = t, p4, y  # leave `gas` where a fresh build left it (the equilibrate warm start of later mixes)
    gas.TPY = 300.0, p4, y_air
    if cs.wall is not None and wall is not None and u_wall > 0.0 and wall[0] > 0.0:
        gas.TPY = wall[1], p4, y_air
    m_o = cs.out.mass_flow_rate
    ph = reac.phase
    state = ReactorState(name, float(ph.T), float(ph.P), float(volume), float(reac.mass / m), float(m), _tracked_x(reac, gas))
    return (float(m), float(ph.T), ph.Y.copy()), state, abs(m - m_o) / m  # carries the closed-form flow m (13.1)


def march_two_stream(inputs: CaseInputs, cfg: CombustorNetworkConfig, params: FreeParameters, reg: dict) -> dict[str, Any]:
    """Two parallel plug-flow streams on the same cells (spec 12): core C and wall film F.

    F starts as the set-1 N2; the set-2 N2 joins F at its slot cell. In each cell the film takes core gas
    one-way: by station x it has taken e_C(x) = 1 - exp(-(x - x_slot)/L_e) of the core flow at the slot (entrainment
    before the first chain cell is lumped into it). The increment is transferred at the core's cell-inlet state
    and mixes adiabatically with the film inflow; then both streams react in their own reactor (cell volume split
    by volumetric flow, i.e. equal residence time); only film cells carry the segment's Wall. At the probe C and F
    merge adiabatically.
    """
    import cantera as ct
    from types import SimpleNamespace

    gas, flows, reactors = reg["gas"], reg["flows"], reg["reactors"]
    p4 = inputs.p4_pa
    u_wall = reg["wall_u"]
    l_e = params.L_e if params.L_e is not None else cfg.defaults.l_e_m
    banks = []
    for name in reg["bin_names"]:
        b = next(bb for sn, sec in flows["sections"].items() for k, bb in enumerate(sec["bins"]) if f"{SECTION_KEYS[sn]}{k + 1}" == name)
        ph = reactors[name].phase
        if b["to_chain"] > 0.0:
            banks.append((b["to_chain"], float(ph.T), ph.Y.copy()))
    _mix_hp(gas, p4, banks)
    core = (sum(s[0] for s in banks), float(gas.T), gas.Y.copy())
    m0 = core[0]
    h_in = 0.0
    for m, t, y in banks:
        gas.TPY = t, p4, y
        h_in += m * gas.enthalpy_mass
    y_n2 = reg["y_n2"]
    film_t = {"set1": inputs.t_film_k, "set2": inputs.t_film_down_k}
    film_m = {"set1": inputs.mdot_film_kg_s, "set2": inputs.mdot_film_down_kg_s}
    add: dict[int, list] = {}
    cells = flows["cells"]
    for f in cfg.films:
        idx = 0 if f.x_slot_m <= 0.0 else next(i for i, c in enumerate(cells) if c["xa"] >= f.x_slot_m - 1e-9)
        if film_m[f.name] > 0.0:
            add.setdefault(idx, []).append((film_m[f.name], film_t[f.name], y_n2))
            gas.TPY = film_t[f.name], p4, y_n2
            h_in += film_m[f.name] * gas.enthalpy_mass
    x_slot = next(f for f in cfg.films if f.name == "set1").x_slot_m

    def e(x):
        return 1.0 - math.exp(-max(x - x_slot, 0.0) / l_e)

    film = None
    states, worst, taken = [], 0.0, 0.0
    streams_cs = {k: _CellStream(gas, p4, reg["y_air"], with_wall=(k == "F")) for k in "CF"}  # reused for every cell (T61)
    for i, c in enumerate(cells):
        xa = x_slot if i == 0 else c["xa"]
        dm = min(m0 * (e(c["xb"]) - e(xa)), core[0]) if core is not None else 0.0
        fin = ([film] if film is not None else []) + ([(dm, core[1], core[2])] if dm > 0.0 else []) + add.get(i, [])
        taken += dm
        if core is not None and core[0] - dm > 1e-14 * m0:
            c_in = (core[0] - dm, core[1], core[2])
        else:
            c_in = None
        f_in = None
        if fin:
            _mix_hp(gas, p4, fin)
            f_in = (sum(s[0] for s in fin), float(gas.T), gas.Y.copy())
        if c_in is not None and f_in is not None:
            rho = []
            for m, t, y in (c_in, f_in):
                gas.TPY = t, p4, y
                rho.append(m / gas.density_mass)
            v_c = c["volume"] * rho[0] / (rho[0] + rho[1])
            vols = (v_c, c["volume"] - v_c)
        else:
            vols = (c["volume"], c["volume"])
        core = film = None
        if c_in is not None:
            core, st, w = _cell_steady(gas, p4, vols[0], c_in, None, u_wall, c["name"] + "_C", reg["y_air"], streams_cs["C"])
            states.append(st)
            worst = max(worst, w)
        if f_in is not None:
            film, st, w = _cell_steady(gas, p4, vols[1], f_in, (c["wall_area"], c["wall_T"]), u_wall, c["name"] + "_F", reg["y_air"], streams_cs["F"])
            states.append(st)
            worst = max(worst, w)
    parts = [s for s in (core, film) if s is not None]
    _mix_hp(gas, p4, parts)
    m_tot = sum(s[0] for s in parts)
    out_gas = get_gas(cfg.mechanism, slot="out")
    out_gas.HPY = gas.enthalpy_mass, p4, gas.Y
    h_out = m_tot * out_gas.enthalpy_mass
    scale = m_tot * out_gas.cp_mass * out_gas.T
    shim = SimpleNamespace(phase=out_gas)
    return {
        "states": states,
        "worst": worst,
        "last": (shim, None),
        "mdot_out": m_tot,
        "beta": taken / m0 if m0 > 0 else float("nan"),
        "enthalpy_rel": abs(h_out - h_in) / scale,
        "extra": {
            "T_film_probe": film[1] if film is not None else float("nan"),
            "T_core_probe": core[1] if core is not None else float("nan"),
        },
    }


def run_case(
    inputs: CaseInputs,
    cfg: CombustorNetworkConfig,
    params: FreeParameters | None = None,
    r: float | tuple[float, float] | None = None,
    staged: bool = True,
) -> NetworkResult:
    """Build, integrate to steady state and extract the sampling-plane state, closure and emissions indices.

    staged=True (default): flame-zone network (banks + R, cyclic) first, then the feed-forward PFR chain cell by
    cell; staged=False integrates everything as one coupled ReactorNet (identical physics, much slower).
    """
    t0 = time.perf_counter()
    params = params or FreeParameters()
    net, reg = build_network(inputs, cfg, params, r, chain=not staged)
    converged, fail = True, ""
    try:
        net.advance_to_steady_state(residual_threshold=STEADY_RESIDUAL)
    except Exception as exc:  # noqa: BLE001 - Cantera raises CanteraError on failure to converge
        converged = False
        reg["error"] = str(exc)
        fail = f"{type(exc).__name__} in pass 1"
    qd = cfg.defaults.quadrature
    split_secs = [n for n in qd["sections"] if n in reg["flows"]["sections"] and "phi_ext" in reg["flows"]["sections"][n]]
    n_passes, phi_ext_hist = 1, [reg["flows"]["sections"][n]["phi_ext"] for n in split_secs]
    recovered_from = 0  # pass number whose result is returned because a later pass failed (0 = none)
    if qd["scheme"] == "extinction_split" and split_secs and "R" in reg["reactors"] and converged:
        # continuation passes (spec 1.6): R and the burning bins start from the previous pass; phi_ext is recomputed with
        # R's converged state; at least `passes` passes in all, then until phi_ext changes by < 1e-3 (cap 6)
        prev_phi = list(phi_ext_hist)
        t_r_prev = float(reg["reactors"]["R"].phase.T)
        while n_passes < 6:
            good = (net, reg, n_passes)  # the last converged pass: returned if the next pass fails (a cold retry would repeat pass 1's inputs)
            rr = reg["reactors"]["R"].phase
            warm = {nm: (float(rc.phase.T), rc.phase.Y.copy()) for nm, rc in reg["reactors"].items()}
            net, reg = build_network(inputs, cfg, params, r, chain=not staged, r_state=(float(rr.T), rr.Y.copy()), warm_bins=warm)
            converged, fail = True, ""
            try:
                net.advance_to_steady_state(residual_threshold=STEADY_RESIDUAL)
            except Exception as exc:  # noqa: BLE001
                converged = False
                reg["error"] = str(exc)
                fail = f"{type(exc).__name__} in pass {n_passes + 1}"
            n_passes += 1
            if not converged:
                net, reg, recovered_from = good  # earlier pass converged: its result stands, flagged in the closure record
                n_passes, converged, fail = recovered_from, True, ""
                break
            new_phi = [reg["flows"]["sections"][n]["phi_ext"] for n in split_secs]
            t_r_new = float(reg["reactors"]["R"].phase.T)
            done = (max(abs(a - b) for a, b in zip(new_phi, prev_phi)) < 1.0e-3 or abs(t_r_new - t_r_prev) < 2.0
                    or not converged)  # R within 2 K: a further pass only confirms (verifier, case 62)
            t_r_prev = t_r_new
            prev_phi = new_phi
            if done and n_passes >= int(qd["passes"]):
                break
        phi_ext_hist = prev_phi
    if not converged:
        # never let a half-integrated state become a result: the caller counts the case as failed (r_fail)
        nan = float("nan")
        return NetworkResult(
            case=inputs.case, states=(), sampling_plane=GasState(nan, inputs.p4_pa, nan, {}),
            beta_model={"total": nan, "set1": nan, "set2": nan}, closure={"converged": 0.0},
            wall_clock_s=time.perf_counter() - t0, ei={"EI_NOx": nan, "EI_CO": nan}, error=f"not converged: {fail}",
        )
    reactors, devices, gas = reg["reactors"], reg["devices"], reg["gas"]
    flows = reg["flows"]

    states: list[ReactorState] = []
    worst_reactor = 0.0
    for name, reac in reactors.items():
        m_in, m_out = _flow_sums(reac)
        worst_reactor = max(worst_reactor, abs(m_in - m_out) / max(m_in, 1e-300))
        tau = reac.mass / m_out if m_out > 0 else float("nan")
        states.append(
            ReactorState(name, float(reac.phase.T), float(reac.phase.P), float(reac.volume), float(tau), float(m_out), _tracked_x(reac, gas))
        )
    extra: dict[str, float] = {}
    beta_override = None
    if staged:
        two_stream = cfg.defaults.film_model == "two_stream"
        ch = march_two_stream(inputs, cfg, params, reg) if two_stream else march_chain(inputs, cfg, params, reg)
        if two_stream:
            extra = dict(ch["extra"])
            beta_override = ch["beta"]
        states += ch["states"]
        worst_reactor = max(worst_reactor, ch["worst"])
        last, mdot_out = ch["last"][0], float(ch["mdot_out"])
    else:
        last = reactors[flows["cells"][-1]["name"]]
        mdot_out = float(devices["out"].mass_flow_rate)
    sp = GasState(float(last.phase.T), float(last.phase.P), mdot_out, _tracked_x(last, gas))
    p_err = max(abs(rs.p_pa - inputs.p4_pa) / inputs.p4_pa for rs in states)

    # element closure: inlet vs sampling-plane elemental mass flows
    # Cantera integrates species mass fractions without renormalising (sum Y drifts ~1e-8), so rebuild the
    # sampling-plane state through the normalising setter before taking elemental fractions.
    gas.TPY = last.phase.T, last.phase.P, last.phase.Y
    ph = gas
    elem = {}
    for e in ("C", "H", "O", "N"):
        out_e = mdot_out * ph.elemental_mass_fraction(e)
        in_e = 0.0
        for m, t, y in reg["inlets"]:
            gas.TPY = t, inputs.p4_pa, y
            in_e += m * gas.elemental_mass_fraction(e)
        gas.TPY = last.phase.T, last.phase.P, last.phase.Y
        elem[e] = abs(out_e - in_e) / in_e if in_e > 0 else float("nan")
    closure = {
        "mass_sampling_rel": abs(mdot_out - flows["mdot_expected"]) / flows["mdot_expected"],
        "mass_reactor_worst_rel": worst_reactor,
        "element_C_rel": elem["C"],
        "element_H_rel": elem["H"],
        "element_O_rel": elem["O"],
        "element_N_rel": elem["N"],
        "converged": float(converged),
        "pressure_worst_rel": p_err,
    }
    if qd["scheme"] == "extinction_split" and split_secs:
        # burning-branch bins of the split sections that ended extinguished in the coupled solve (spec 1.6: must be 0)
        lost = 0
        for nm, thr in reg.get("burn_thresh", {}).items():
            if nm[0] == "M" and reactors[nm].phase.T < thr:
                lost += 1
        closure["n_burning_started_extinguished"] = float(lost)
        closure["passes_used"] = float(n_passes)
        closure["recovered_from_pass"] = float(recovered_from)
        closure["phi_ext_main"] = float(phi_ext_hist[0])
    if cfg.defaults.stoich_main["enabled"] and (params.f_max > 0.0 if cfg.defaults.e1_shape == "saturating" else params.kappa_d > 0.0):  # E1 report (spec 2.3/2.4); keys absent when E1 is off
        closure["e1_f_main"] = float(flows["sections"].get("main", {}).get("f_stoich", 0.0))
        closure["e1_f_589K"] = stoich_fraction(params.kappa_d, E1_FALSIFY_T_K, cfg.defaults.stoich_main, cfg.defaults.e1_shape, params.f_max, params.tau_d)
        closure["e1_falsified"] = float(e1_falsified(params.kappa_d, cfg.defaults.stoich_main, cfg.defaults.e1_shape, params.f_max, params.tau_d))
    if staged and cfg.defaults.film_model == "two_stream":
        closure["enthalpy_rel"] = ch["enthalpy_rel"]  # meaningful with q = 0 (walls remove heat otherwise)
    ei = emission_indices(sp.X, gas, cfg.fuel_species)
    beta = {"total": flows["beta"]["total"], "set1": flows["beta"]["set1"], "set2": flows["beta"]["set2"]}
    if beta_override is not None:  # two-stream: fraction of core gas that entered the film
        beta = {"total": beta_override, "set1": beta_override, "set2": beta_override}
    return NetworkResult(
        case=inputs.case,
        states=tuple(states),
        sampling_plane=sp,
        beta_model=beta,
        closure=closure,
        wall_clock_s=time.perf_counter() - t0,
        ei=ei,
        extra=extra,
    )


def emission_indices(x: Mapping[str, float], gas, fuel_species: str) -> dict[str, float]:
    """EI NOx (as NO2) and EI CO in g/kg fuel on the carbon-balance basis (D6):
    EI_i = X_i / (X_CO2 + X_CO + X_UHC) * (1000 n_C / MW_fuel) * MW_i, MW in g/mol; X wet."""
    x_c = x["CO2"] + x["CO"] + x["UHC"]
    i_f = gas.species_index(fuel_species)
    n_c = gas.n_atoms(fuel_species, "C")
    mol_c_per_kg = 1000.0 * n_c / gas.molecular_weights[i_f]
    mw_co = gas.molecular_weights[gas.species_index("CO")]
    return {
        "EI_NOx": (x["NO"] + x["NO2"]) / x_c * mol_c_per_kg * M_NO2,
        "EI_CO": x["CO"] / x_c * mol_c_per_kg * mw_co,
    }


__all__ = [
    "default_recycle",
    "bank_bins",
    "build_network",
    "bank_bins_split",
    "effective_s",
    "stoich_fraction",
    "e1_falsified",
    "emission_indices",
    "extinction_limit",
    "psr_eval",
    "gauss_hermite",
    "split_quadrature",
    "run_case",
    "sampling_plane_state",
    "solve_mass_flows",
    "total_volume",
    "replace",
]
