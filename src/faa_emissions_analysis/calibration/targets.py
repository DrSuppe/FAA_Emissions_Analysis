"""Measured targets, levels, modes, replicate groups, sigma_ln and the calibration / hold-out sets (spec calibration.md 2-3).

Measured EI come from the U3 run folder (carbon-balance basis); cases.csv supplies the operating conditions. The sheet's
own EI columns (``ei_nox_g_kg`` etc. inside cases.csv) are dropped before the join: invariant 2.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping

import numpy as np
import pandas as pd

from faa_emissions_analysis._yaml import load_yaml

REPO = Path(__file__).resolve().parents[3]
OFF = "off_level"
SET_NAMES = ("CAL", "H-T", "H-HEFA", "H-GS190", "H-PO", "H-ERA", "H-LEAN", "H-P20")
P20_MIN_PA = 15.0e5  # `holdout_pressure: true` (spec crn_stage_b.md 5, D32 F2): CAL cases with P4 above this (the 20 bar Jet A cases) leave CAL


def load_cal_config(path: str | Path | None = None) -> dict:
    return load_yaml(Path(path) if path else REPO / "configs" / "calibration.yaml")


def level_of(t_k: float, levels=(366.0, 478.0, 589.0), tol: float = 30.0) -> str:
    """Nearest level centre within +/- tol, else 'off_level'."""
    if not np.isfinite(t_k):
        return OFF
    c = min(levels, key=lambda x: abs(x - t_k))
    return str(int(round(c))) if abs(c - t_k) <= tol else OFF


def _groups(df: pd.DataFrame, dphi: float, dt: float, dp_pa: float) -> np.ndarray:
    """Greedy complete-linkage replicate groups within (test_date, fuel, mode): a case joins a group only if it is
    within every tolerance of ALL members; cases are visited sorted by (phi, T_fuel, case) so the result is deterministic."""
    gid = np.full(len(df), -1, dtype=int)
    nxt = 0
    key = df[["test_date", "fuel", "mode"]].astype(str).agg("|".join, axis=1).to_numpy()
    for k in sorted(set(key)):
        idx = np.where(key == k)[0]
        idx = idx[np.lexsort((df.case.to_numpy()[idx], df.t_fuel_k.to_numpy()[idx], df.phi_metered.to_numpy()[idx]))]
        members: list[list[int]] = []
        for i in idx:
            for g in members:
                if all(
                    abs(df.phi_metered.iat[i] - df.phi_metered.iat[j]) <= dphi
                    and abs(df.t_fuel_k.iat[i] - df.t_fuel_k.iat[j]) <= dt
                    and abs(df.p4_pa.iat[i] - df.p4_pa.iat[j]) <= dp_pa
                    for j in g
                ):
                    g.append(i)
                    break
            else:
                members.append([i])
        for g in members:
            gid[g] = nxt
            nxt += 1
    return gid


def build_targets(cases: pd.DataFrame, u3: pd.DataFrame, cfg: Mapping) -> pd.DataFrame:
    """One row per FTIR case: conditions, level, mode, replicate group and the measured EI (U3)."""
    c = cases.copy()
    c["case"] = c["case"].astype(float)
    u_ids = set(u3["case"].astype(float))
    if "has_ftir" in c:
        c = c[c.has_ftir.astype(bool)]
    no_ftir = sorted(u_ids - set(c["case"]))  # U3 cases not flagged has_ftir in cases.csv (kept out, decision open: T63)
    u = u3[["case", "ei_nox_g_kg", "ei_co_g_kg", "phi_metered"]].copy()
    u["case"] = u["case"].astype(float)
    u = u.rename(columns={"ei_nox_g_kg": "ei_nox_meas", "ei_co_g_kg": "ei_co_meas"})
    c = c.drop(columns=[x for x in ("ei_nox_g_kg", "ei_co_g_kg", "phi_metered") if x in c])
    t = c[["case", "test_date", "fuel", "config", "p4_pa", "t_fuel_avg_k", "mdot_fuel_main_kg_s"]].merge(u, on="case", how="inner")
    t = t.rename(columns={"t_fuel_avg_k": "t_fuel_k"})
    t["mode"] = np.where(t.mdot_fuel_main_kg_s > 0.0, "pilot_and_main", "pilot_only")
    t["level"] = [level_of(x, cfg["levels_k"], cfg["level_tol_k"]) for x in t.t_fuel_k]
    t["era"] = t.test_date.astype(str).str[:4]
    bad = t[t[["ei_nox_meas", "ei_co_meas", "phi_metered", "t_fuel_k"]].isna().any(axis=1)]
    drops = {
        "u3_cases_without_has_ftir": [float(x) for x in no_ftir],
        "has_ftir_without_t_fuel": sorted(float(x) for x in bad[bad.t_fuel_k.isna()].case),
        "has_ftir_other_missing": sorted(float(x) for x in bad[bad.t_fuel_k.notna()].case),
    }
    t = t.dropna(subset=["ei_nox_meas", "ei_co_meas", "phi_metered", "t_fuel_k"]).reset_index(drop=True)
    r = cfg["replicate"]
    t["rep_group"] = _groups(t, r["dphi"], r["dt_fuel_k"], r["dp4_bar"] * 1e5)
    out = t.drop(columns=["mdot_fuel_main_kg_s"]).sort_values("case").reset_index(drop=True)
    out.attrs["drops"] = drops
    return out


def load_targets(cfg: Mapping, repo: Path = REPO) -> tuple[pd.DataFrame, dict]:
    u3_dir = repo / cfg["u3_run"]
    cases = pd.read_csv(repo / cfg["cases"])
    u3 = pd.read_csv(u3_dir / "emissions_cases.csv")
    meta = json.loads((u3_dir / "run.json").read_text()) if (u3_dir / "run.json").exists() else {}
    return build_targets(cases, u3, cfg), {"u3_run": str(cfg["u3_run"]), "u3_code_hash": meta.get("code_hash"), "u3_config_hash": meta.get("config_hash")}


def sigma_ln(t: pd.DataFrame, floors: Mapping[str, float]) -> dict[str, float]:
    """Pooled within-group std of ln EI over replicate groups of >= 2 cases, floored (spec 2)."""
    out = {}
    for key, col in (("nox", "ei_nox_meas"), ("co", "ei_co_meas")):
        ss, dof = 0.0, 0
        for _, g in t.groupby("rep_group"):
            if len(g) >= 2:
                x = np.log(g[col].to_numpy(float))
                ss += float(((x - x.mean()) ** 2).sum())
                dof += len(g) - 1
        pooled = float(np.sqrt(ss / dof)) if dof else 0.0
        out[key] = max(pooled, float(floors[key]))
        out[f"{key}_pooled"] = pooled
    out["n_groups_ge2"] = int(sum(len(g) >= 2 for _, g in t.groupby("rep_group")))
    return out


def sigma_model_of(cfg: Mapping) -> dict[str, float]:
    """Model-form term per observable from the config block `sigma_model` (ln units, default 0.0; spec 2b)."""
    sm = cfg.get("sigma_model") or {}
    return {"nox": float(sm.get("nox", 0.0)), "co": float(sm.get("co", 0.0))}


def sigma_fit(sigma: Mapping[str, float], sigma_model: Mapping[str, float]) -> dict[str, float]:
    """Fit weight sigma_fit = sqrt(sigma_ln^2 + sigma_model^2) per observable (spec 2b). With sigma_model = 0 it returns
    sigma_ln unchanged (bit-identical, no sqrt round trip)."""
    return {k: (float(sigma[k]) if not sigma_model[k] else float(np.sqrt(sigma[k] ** 2 + sigma_model[k] ** 2))) for k in ("nox", "co")}


def era_pairs(t: pd.DataFrame, m: Mapping) -> pd.DataFrame:
    """H-ERA: each Jet A pilot_and_main 2026 case matched to the nearest 2025 case within the era_match tolerances."""
    jp = t[(t.fuel == "Jet A") & (t["mode"] == "pilot_and_main")]
    a, b = jp[jp.era == "2026"], jp[jp.era == "2025"]
    rows = []
    for _, x in a.iterrows():
        d = b[(abs(b.phi_metered - x.phi_metered) <= m["dphi"]) & (abs(b.t_fuel_k - x.t_fuel_k) <= m["dt_fuel_k"]) & (abs(b.p4_pa - x.p4_pa) <= m["dp4_bar"] * 1e5)]
        if len(d):
            j = (abs(d.phi_metered - x.phi_metered) / m["dphi"] + abs(d.t_fuel_k - x.t_fuel_k) / m["dt_fuel_k"]).idxmin()
            rows.append({"case_2026": x.case, "case_2025": d.loc[j, "case"]})
    return pd.DataFrame(rows, columns=["case_2026", "case_2025"])


def extra_set_cases(t: pd.DataFrame, cfg: Mapping) -> dict[str, np.ndarray]:
    """D37 (B): the sets named in `cal_extra_sets` (only H-PO), as case ids, for scoring them as their own set although they are in CAL."""
    return {n: t[(t.fuel == "Jet A") & (t["mode"] == "pilot_only")].case.to_numpy() for n in (cfg.get("cal_extra_sets") or [])}


def co_excluded_cases(t: pd.DataFrame, cfg: Mapping) -> np.ndarray:
    """D37 (B): cases added to CAL via `cal_extra_sets` whose species list in `cal_extra_sets_species` lacks 'co' (e.g. {"H-PO": ["nox"]}:
    pilot-only CO is a structural over-prediction, crn 13.4, so only its NOx residual enters the objective). Default: none."""
    out = []
    for name, species in (cfg.get("cal_extra_sets_species") or {}).items():
        if name not in (cfg.get("cal_extra_sets") or []):
            raise ValueError(f"cal_extra_sets_species names {name!r}, which is not in cal_extra_sets")
        if "co" not in [str(x).lower() for x in species]:
            out.append(t[(t.fuel == "Jet A") & (t["mode"] == "pilot_only")].case.to_numpy())  # H-PO is the only supported extra set
    return np.concatenate(out) if out else np.array([])


def lean_mask(t: pd.DataFrame, cal_phi_min: float | None) -> pd.Series:
    """Lean cases (spec 3b): pilot_and_main with phi_metered strictly below cal_phi_min; all False when no floor is set."""
    if cal_phi_min is None:
        return pd.Series(False, index=t.index)
    return (t["mode"] == "pilot_and_main") & (t.phi_metered < float(cal_phi_min))


def make_sets(t: pd.DataFrame, cfg: Mapping) -> dict[str, np.ndarray]:
    """Case-id arrays for CAL and the hold-out sets (spec 3). Disjointness is asserted for all but H-ERA, which is an
    era check on matched Jet A pairs and so overlaps CAL by construction."""
    pm0 = t["mode"] == "pilot_and_main"
    lean = lean_mask(t, cfg.get("cal_phi_min"))
    pm = pm0 & ~lean  # with a floor (spec 3b) lean cases leave CAL, H-T, H-HEFA, H-GS190
    jet = t.fuel == "Jet A"
    s = {
        "CAL": t[jet & pm & t.level.isin(["366", "589"])].case.to_numpy(),
        "H-T": t[jet & pm & (t.level == "478")].case.to_numpy(),
        "H-HEFA": t[(t.fuel == "HEFA") & pm].case.to_numpy(),
        "H-GS190": t[(t.fuel == "GS190") & pm].case.to_numpy(),
        "H-PO": t[jet & (t["mode"] == "pilot_only")].case.to_numpy(),
    }
    if cfg.get("cal_phi_min") is not None:
        s["H-LEAN"] = t[lean].case.to_numpy()
    if cfg.get("holdout_pressure"):  # D32 F2: the pressure exponent is a prediction, so the 20 bar cases are not fitted
        hp = np.isin(t.case.to_numpy(), s["CAL"]) & (t.p4_pa.to_numpy() > P20_MIN_PA)
        s["H-P20"] = t[hp].case.to_numpy()
        s["CAL"] = np.setdiff1d(s["CAL"], s["H-P20"])
    if cfg.get("cal_exclude_days"):  # T125 / D39 item 4 (leave-one-day-out): CAL cases on these test_date days leave CAL and form H-DAY, scored in the final stage
        days = {str(d)[:10] for d in cfg["cal_exclude_days"]}
        hd = np.isin(t.case.to_numpy(), s["CAL"]) & t.test_date.astype(str).str[:10].isin(days).to_numpy()
        s["H-DAY"] = t[hd].case.to_numpy()
        s["CAL"] = np.setdiff1d(s["CAL"], s["H-DAY"])
    for extra in (cfg.get("cal_extra_sets") or []):  # D37 (B): named hold-out sets moved into CAL (e.g. ["H-PO"]); absent = unchanged
        if extra not in ("H-PO",):
            raise ValueError(f"cal_extra_sets: only 'H-PO' is supported, got {extra!r}")
        ids = s.pop(extra)
        if cfg.get("cal_exclude_days"):  # T142: an excluded day must not re-enter CAL through an extra set (its cases then belong to no set)
            ids = ids[~t.set_index("case").loc[ids, "test_date"].astype(str).str[:10].isin(days).to_numpy()]
        s["CAL"] = np.concatenate([s["CAL"], ids])
    ep = era_pairs(t, cfg["era_match"])
    s["H-ERA"] = np.unique(np.concatenate([ep.case_2026.to_numpy(), ep.case_2025.to_numpy()])) if len(ep) else np.array([])
    assert_disjoint({k: v for k, v in s.items() if k != "H-ERA"})
    return s


def assert_disjoint(sets: Mapping[str, np.ndarray]) -> None:
    names = list(sets)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            both = set(sets[a]) & set(sets[b])
            assert not both, f"sets {a} and {b} overlap: {sorted(both)[:5]}"


@dataclass(frozen=True)
class Fold:
    name: str
    train: np.ndarray
    test: np.ndarray


def make_folds(t: pd.DataFrame, cal_phi_min: float | None = None) -> list[Fold]:
    """D10 folds on pilot_and_main cases: leave-one-fuel-out over {Jet A, HEFA, GS190}; leave-one-level-out over
    {366, 478, 589} K for Jet A; with `cal_phi_min` set, lean cases are excluded. Fuel folds train on the other fuels' on-level cases; level folds on the other two levels."""
    pm = t[(t["mode"] == "pilot_and_main") & ~lean_mask(t, cal_phi_min)]  # lean cases are in neither train nor test (spec 3b)
    on = pm[pm.level != OFF]
    folds = []
    for f in ("HEFA", "GS190", "Jet A"):
        tr, te = on[on.fuel != f].case.to_numpy(), pm[pm.fuel == f].case.to_numpy()
        folds.append(Fold(f"leave_out=fuel:{f}", tr, te))
    jet = pm[pm.fuel == "Jet A"]
    for lv in ("366", "478", "589"):
        tr = jet[(jet.level != lv) & (jet.level != OFF)].case.to_numpy()
        folds.append(Fold(f"leave_out=level:{lv}", tr, jet[jet.level == lv].case.to_numpy()))
    for f in folds:
        assert not set(f.train) & set(f.test), f"fold {f.name}: train and test overlap"
    return folds
