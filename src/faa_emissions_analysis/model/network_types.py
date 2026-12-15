"""Dataclasses for the Stage A combustor reactor network (spec docs/specs/crn_stage_a.md, 6.1)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping


@dataclass(frozen=True)
class SectionConfig:
    """One fuelled injector section (a bank of PSRs).

    ``air_fraction`` is the fraction of the TOTAL air mass flow. ``None`` means "split the pilot air
    in proportion to the circuit's fuel flow" (decision D19 default); only the pilot sections may use it.
    """

    name: str
    air_fraction: float | None
    n_bins: int = 3


@dataclass(frozen=True)
class FilmStreamConfig:
    """One nitrogen film stream entering the PFR cells of the listed segments (spec 3.4)."""

    name: str
    x_slot_m: float
    segments: tuple[str, ...]


@dataclass(frozen=True)
class PfrSegmentConfig:
    """One PFR segment, discretised as ``n_cells`` equal-volume PSRs in series."""

    name: str
    x0_m: float
    x1_m: float
    volume_m3: float
    wall_area_m2: float
    wall_temperature_k: float
    n_cells: int = 20


@dataclass(frozen=True)
class CombustorGeometry:
    """Window section (flame zone) plus the PFR chain and the sampling-plane position."""

    window_volume_m3: float
    window_wall_area_m2: float
    window_wall_temperature_k: float
    x_probe_m: float
    segments: tuple[PfrSegmentConfig, ...]

    @property
    def total_volume_m3(self) -> float:
        return self.window_volume_m3 + sum(s.volume_m3 for s in self.segments)


@dataclass(frozen=True)
class NetworkDefaults:
    """Flow-field and heat-loss defaults (spec section 5); every [Guess] is tagged in the config."""

    flame_zone_split: Mapping[str, float]  # keys PP, PS, M, R; must sum to 1
    recirculation_fraction: Mapping[str, float]  # keys "pilot_and_main", "pilot_only"
    l_mix_m: float = 0.05
    h_ref_w_m2_k: float = 100.0
    t_ref_k: float = 366.0
    # amended recycle (spec 3.2): "split" uses r_p (pilot banks) and r_m (main bank) per mode; "uniform" uses the
    # single recirculation_fraction for every bank (first-run definition). r_back_main (spec 14.1, per mode, default
    # 0.5 [Guess]) = share of R's outflow returned to the main banks, the rest to the pilot banks
    recycle: str = "split"
    recirculation_split: Mapping[str, Mapping[str, float]] = field(
        default_factory=lambda: {
            "pilot_and_main": {"r_p": 0.5, "r_m": 0.05, "r_back_main": 0.5},
            "pilot_only": {"r_p": 0.5, "r_m": 0.05, "r_back_main": 0.5},
        }
    )
    flame_zone_fraction_of_window: float = 0.4  # spec 14.2 [Guess]
    # spec 12: "two_stream" (core + wall-film stream, one-way entrainment e_C(x), length l_e_m) or "distributed"
    film_model: str = "two_stream"
    l_e_m: float = 0.5
    # tolerances of the net built in build_network (T61): the flame-zone bank solve when staged=True, the whole coupled
    # chain when staged=False; the per-cell PSR solves of the march keep network.RTOL/ATOL
    solver_rtol: float = 1.0e-9
    solver_atol: float = 1.0e-15
    # Stage B phase 1 (spec crn_stage_b.md 1.3-1.4, 5). Defaults reproduce Stage A bit for bit.
    # quadrature: scheme gauss_hermite (legacy, n_bins of the section) | extinction_split (n_burning Gauss-Legendre
    # nodes above the bank's extinction limit plus one extinguished node); sections: the sections that use the scheme;
    # passes: 1 = recycle state of the fresh-stream HP equilibrium, 2 = recomputed from the pass-0 network R state
    quadrature: Mapping[str, object] = field(
        default_factory=lambda: {
            "scheme": "gauss_hermite", "n_burning": 5, "phi_ext_tol": 1.0e-4, "passes": 2, "sections": ("main",)
        }
    )
    # s_floor: kind hard = max(S, 0) (Stage A) | softplus = eps log(1 + exp(S/eps))
    s_floor: Mapping[str, object] = field(default_factory=lambda: {"kind": "hard", "eps": 0.01})
    # E1 two-mode main bank (spec crn_stage_b.md 2.4, 5): bin D at phi_d with fraction f of the main fuel; enabled False = off
    stoich_main: Mapping[str, object] = field(
        default_factory=lambda: {"enabled": False, "phi_d": 1.0, "t_ref_k": 366.0, "eps_k": 5.0}
    )
    # D39 (spec crn_stage_b.md 2.5, 2.6): e1_shape linear | saturating share f(T); pilot_unmixedness shared | separate (S_pilot)
    e1_shape: str = "linear"
    pilot_unmixedness: str = "shared"


@dataclass(frozen=True)
class FreeParameters:
    """The three free parameters (spec section 5): S = S0 + S1 (T_fuel - T_ref); q scales h_ref."""

    S0: float = 0.2
    S1: float = 0.0
    q: float = 1.0
    L_e: float | None = None  # None = config defaults.l_e_m (two-stream film model)
    f_max: float = 0.0  # D39 (spec 2.5): saturating share f = f_max (1 - exp(-(T - T_ref)/tau_d)); used only when e1_shape = saturating
    tau_d: float = 100.0  # D39: saturation scale [K]
    S_pilot: float | None = None  # D39 (spec 2.6): constant S of the pilot sections when pilot_unmixedness = separate
    kappa_d: float = 0.0  # E1 (spec crn_stage_b.md 2.4): f = kappa_d softplus_eps(T_fuel_main - T_ref) [1/K]; 0 = no stoichiometric bin D


@dataclass(frozen=True)
class CombustorNetworkConfig:
    mechanism: str
    fuel_species: str
    a_pilot: float
    sections: tuple[SectionConfig, ...]
    films: tuple[FilmStreamConfig, ...]
    geometry: CombustorGeometry
    defaults: NetworkDefaults
    tags: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class CaseInputs:
    """Everything the network reads for one case (spec section 4). All SI."""

    case: str
    test_date: str
    fuel: str
    config: str
    p4_pa: float
    t3_k: float
    mdot_air_kg_s: float
    mdot_fuel_main_kg_s: float
    mdot_fuel_pilot_primary_kg_s: float
    mdot_fuel_pilot_secondary_kg_s: float
    t_fuel_main_k: float
    t_fuel_pilot_primary_k: float
    t_fuel_pilot_secondary_k: float
    mdot_film_kg_s: float
    mdot_film_down_kg_s: float
    t_film_k: float
    t_film_down_k: float
    tamb_k: float
    relhum_pct: float
    patm_inhg: float
    x_water: float
    mode: str  # "pilot_and_main" or "pilot_only"
    far_stoich: float
    phi: Mapping[str, float]  # model section phis (mechanism stoichiometry): pilot_primary, pilot_secondary, main
    sheet_phi_pilot: float = float("nan")
    sheet_phi_main: float = float("nan")
    flags: tuple[str, ...] = ()


@dataclass(frozen=True)
class GasState:
    T_k: float
    p_pa: float
    mdot_kg_s: float
    X: Mapping[str, float]  # wet mole fractions of the tracked species plus "UHC" (C1-equivalent)


@dataclass(frozen=True)
class ReactorState:
    name: str
    T_k: float
    p_pa: float
    volume_m3: float
    tau_s: float
    mdot_kg_s: float
    X: Mapping[str, float]


@dataclass(frozen=True)
class NetworkResult:
    case: str
    states: tuple[ReactorState, ...]
    sampling_plane: GasState
    beta_model: Mapping[str, float]  # "total" (flow-weighted), "set1", "set2"
    closure: Mapping[str, float]
    wall_clock_s: float = 0.0
    ei: Mapping[str, float] = field(default_factory=dict)  # EI_NOx (as NO2), EI_CO on the carbon-balance basis
    error: str = ""  # non-empty = the network solve did not converge; ei is NaN and the case counts as failed
    extra: Mapping[str, float] = field(default_factory=dict)  # T_film_probe, T_core_probe (two-stream model)
