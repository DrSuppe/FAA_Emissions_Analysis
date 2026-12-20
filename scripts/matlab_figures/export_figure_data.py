"""Export the plotted arrays of the paper's data figures (Figs 3-7, supplement closure/matrix/ei_tfuel/model_meas) to tidy CSVs.

Run (repo root, ~1-2 min, numpy only, no model runs):  .venv/bin/python scripts/matlab_figures/export_figure_data.py
Writes data/processed/matlab_figures/<figure>_<panel>.csv and README.md. The MATLAB scripts scripts/matlab_figures/fig_*.m read these.
Data selection is imported from the Python figure scripts where they expose functions, otherwise copied (marked "copied from").
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/processed/matlab_figures"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "scripts/paper_figures"))
sys.path.insert(0, str(ROOT / "src"))
import _style as S  # noqa: E402

EMISSIONS = S.find_data_root() / "data/processed/emissions" / S.RUN
LEVELS = ["366", "478", "589"]


def w(df: pd.DataFrame, name: str) -> None:
    df.to_csv(OUT / f"{name}.csv", index=False, float_format="%.9g")
    print(f"{name}.csv  {len(df)} rows")


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def fuel_cols(d):
    d = d.copy()
    d["date"] = d["test_date"].dt.strftime("%Y-%m-%d") if "test_date" in d and hasattr(d["test_date"], "dt") else d.get("test_date")
    return d


# ---------------------------------------------------------------- Fig 3: t115 knee (imported from the analysis script)
def fig_t115():
    t = load_module(ROOT / "docs/analysis/reviewer_2026-12-15/t115_superheat.py", "t115")
    d = t.load()
    s = d[d.fuel == "Jet A"]
    T = s.t_fuel_avg_k.to_numpy(float)
    days = s.test_date.to_numpy()
    Dd = t.day_dummies(days)
    k = {}
    for ycol in ("ei_nox_g_kg", "ei_co_g_kg"):
        k[ycol] = t.knee_block(s, ycol, True, boot=True)  # same call as main(): Jet A, day fixed effects, day bootstrap
    pts = pd.DataFrame({"test_date": days, "t_fuel_avg_k": T})
    tt = np.linspace(T.min(), T.max(), 200)
    curves = pd.DataFrame({"t_fuel_avg_k": tt})
    for ycol, tag in (("ei_nox_g_kg", "nox"), ("ei_co_g_kg", "co")):
        yv = s[ycol].to_numpy(float)
        tb = k[ycol]["tb"]
        Xh = np.column_stack([Dd, np.minimum(T - tb, 0), np.maximum(T - tb, 0)])
        bh, _ = t.ols(Xh, yv)
        off = Dd @ bh[:-2]
        pts[f"{tag}_day_adjusted"] = yv - off + off.mean()
        curves[f"{tag}_two_segment"] = off.mean() + bh[-2] * np.minimum(tt - tb, 0) + bh[-1] * np.maximum(tt - tb, 0)
        bl, _ = t.ols(np.column_stack([Dd, T]), yv)
        curves[f"{tag}_linear"] = (Dd @ bl[:-1]).mean() + bl[-1] * tt
    pts["n_cases_note"] = len(s)
    w(pts.drop(columns="n_cases_note"), "t115_knee_jetA_points")
    w(curves, "t115_knee_jetA_curves")
    # The published Fig. 3 histogram comes from main()'s seeded RNG stream, where knee_block runs for every fuel before
    # Jet A NOx dayFE. Calling it for Jet A alone (above) draws from an earlier stream position and gives different draws,
    # so replay main()'s knee loop in order (as scripts/paper_figures/fig_t115_knee.py does; seed 0, B = 2000).
    t.RNG = np.random.default_rng(0)  # the k calls above already advanced the module's global stream
    tbs = None
    for f in t.BANDS:
        sf = d[d.fuel == f]
        for ycol in ("ei_nox_g_kg", "ei_co_g_kg"):
            for fe in (False, True):
                if fe and sf.test_date.nunique() < 2:
                    continue
                kk = t.knee_block(sf, ycol, fe, boot=(sf.test_date.nunique() >= 3))
                if (f, ycol, fe) == ("Jet A", "ei_nox_g_kg", True):
                    assert kk["tb"] == k["ei_nox_g_kg"]["tb"]
                    tbs = np.array(kk["_tbs"])
                    break
            if tbs is not None:
                break
        if tbs is not None:
            break
    w(pd.DataFrame({"break_k": tbs}), "t115_knee_jetA_breakboot")
    w(pd.DataFrame({"tb_nox_k": [k["ei_nox_g_kg"]["tb"]], "n": [len(s)], "n_days": [s.test_date.nunique()]}), "t115_knee_jetA_meta")


# ---------------------------------------------------------------- Fig 4: t164c (selection and bootstrap copied from t164_co_lean_knee.py)
def fig_t164c():
    BAND = {"GS190": (0.51, 0.56)}
    DEF = (0.47, 0.51)
    B, SEED = 2000, 0
    T = "t_fuel_avg_k"
    em = pd.read_csv(EMISSIONS / "emissions_cases.csv", usecols=["case", "ei_nox_g_kg", "ei_co_g_kg", "phi_metered"])
    cs = pd.read_csv(S.find_data_root() / "data/processed/cases.csv", usecols=["case", "test_date", "fuel", "config", T, "p4_pa"])
    d = cs.merge(em, on="case")
    # 'mode' comes from the baseline calibration's model_final.csv, as in the original t164_co_lean_knee.py (left merge:
    # cases without a model run drop out, e.g. case 623 at 308 K; that keeps the 2026-10-22 sweep at 33 points and the break at 444 K)
    mf = pd.read_csv(ROOT / "data/processed/calibration/2026-12-11_stageb/model_final.csv", usecols=["case", "mode"])
    d = d.merge(mf, on="case", how="left")
    d = d[d["mode"] == "pilot_and_main"].copy()
    d["test_date"] = d.test_date.astype(str)
    d = d[d.p4_pa.between(0.5e6, 1.5e6)]
    lo = d.fuel.map(lambda f: BAND.get(f, DEF)[0])
    hi = d.fuel.map(lambda f: BAND.get(f, DEF)[1])
    band = d[(d.phi_metered >= lo) & (d.phi_metered <= hi)].dropna(subset=[T, "ei_co_g_kg"]).copy()
    sw = band[(band.fuel == "Jet A") & band.test_date.isin(["2026-10-15", "2026-10-22"])].dropna(subset=["ei_nox_g_kg"]).copy()

    def ols(X, y):
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        r = y - X @ b
        return b, float(r @ r)

    def aicc(rss, n, k):
        return n * np.log(rss / n) + 2 * k + 2 * k * (k + 1) / max(n - k - 1, 1)

    GRID = np.arange(330., 571., 1.)

    def dd_(days):
        u = np.unique(days)
        return (np.asarray(days)[:, None] == u[None, :]).astype(float)

    def hinge(Tv, y, days, fe, ms=4):
        best = None
        B0 = dd_(days) if fe else np.ones((len(y), 1))
        for tb in GRID:
            if (Tv < tb).sum() < ms or (Tv >= tb).sum() < ms:
                continue
            X = np.column_stack([B0, np.minimum(Tv - tb, 0), np.maximum(Tv - tb, 0)])
            b, rss = ols(X, y)
            if best is None or rss < best["rss"]:
                best = dict(rss=rss, tb=float(tb))
        return best

    rng = np.random.default_rng(SEED)
    kres, tbinfo = {}, {}

    def block(g, name, fe):
        Tv, y, dy = g[T].to_numpy(), g.ei_nox_g_kg.to_numpy(), g.test_date.to_numpy()
        n = len(y)
        H = hinge(Tv, y, dy, fe)
        tbs = []
        for _ in range(B):
            if fe:
                idx = np.concatenate([rng.choice(np.flatnonzero(dy == u), (dy == u).sum()) for u in np.unique(dy)])
            else:
                idx = rng.integers(0, n, n)
            Hb = hinge(Tv[idx], y[idx], dy[idx], fe)
            if Hb is None:
                continue
            tbs.append(Hb["tb"])
            # the original also fits linear and records dAICc here; no rng draws, so the stream is unchanged
        tbs = np.array(tbs)
        kres[name] = tbs
        tbinfo[name] = (H["tb"], np.percentile(tbs, 16), np.percentile(tbs, 84))

    for dd in ["2026-10-15", "2026-10-22"]:
        block(sw[sw.test_date == dd], dd, False)
    block(sw, "pooled_dayFE", True)
    rows = []
    for nm in ["2026-10-15", "2026-10-22"]:
        g = sw[sw.test_date == nm]
        tb, p16, p84 = tbinfo[nm]
        xs = np.linspace(g[T].min(), g[T].max(), 200)
        bl_ = np.linalg.lstsq(np.column_stack([np.ones(len(g)), g[T]]), g.ei_nox_g_kg, rcond=None)[0]
        Xh = np.column_stack([np.ones(len(g)), np.minimum(g[T] - tb, 0), np.maximum(g[T] - tb, 0)])
        bh = np.linalg.lstsq(Xh, g.ei_nox_g_kg, rcond=None)[0]
        w(g[["case", "test_date", T, "ei_nox_g_kg"]], f"t164c_knee_points_{nm}")
        w(pd.DataFrame({T: xs, "linear": bl_[0] + bl_[1] * xs, "two_segment": bh[0] + bh[1] * np.minimum(xs - tb, 0) + bh[2] * np.maximum(xs - tb, 0)}),
          f"t164c_knee_curves_{nm}")
        rows.append(dict(day=nm, tb_k=tb, tb_p16=p16, tb_p84=p84))
    w(pd.DataFrame(rows), "t164c_knee_breaks")
    w(pd.DataFrame({k: pd.Series(v) for k, v in kres.items()}), "t164c_knee_breakboot")


# ---------------------------------------------------------------- Fig 5: ei_phi
def fig_ei_phi():
    d = S.load_measured(EMISSIONS)
    d = d.dropna(subset=["t_fuel_avg_k", "phi_metered", "ei_nox_g_kg", "ei_co_g_kg"])
    d = d[d.fuel.isin(S.FUELS) & (d["mode"] == "pilot_and_main") & d.level.isin(LEVELS)].copy()
    d["in_p4_band"] = S.in_p4_band(d).astype(int)
    w(d[["case", "fuel", "level", "phi_metered", "ei_nox_g_kg", "ei_co_g_kg", "p4_pa", "in_p4_band"]].rename(columns={"level": "level_k"}), "ei_phi_points")
    rows = []
    for lv in LEVELS:
        for f in S.FUELS:
            s = d[(d.level == lv) & (d.fuel == f)]
            s = s[S.in_p4_band(s)]
            if len(s) >= 4:
                ft = S.ols(s.phi_metered, s.ei_nox_g_kg)
                rows.append(dict(level_k=lv, fuel=f, n=ft["n"], slope=ft["slope"], intercept=ft["intercept"], x_min=ft["x_min"], x_max=ft["x_max"]))
    w(pd.DataFrame(rows), "ei_phi_fits")


# ---------------------------------------------------------------- Fig 6: pressure exponent
def fig_pexp():
    rp = load_module(ROOT / "scripts/run_pressure_exponent.py", "rpe")
    pe = rp.pe
    d = rp.load()
    _, pn = rp.pair_table(d, "ei_nox_g_kg", pe.SIGMA_LN_NOX)
    pf = pe.per_fuel(pn)
    cfgs = sorted(set(pn.config_hi))
    mk = dict(zip(cfgs, "osD^vP*X"))
    pn = pn.copy()
    pn["marker_matlab"] = [mk[c] for c in pn.config_hi]
    cols = ["fuel", "config_hi", "marker_matlab", "p_lo", "p_hi", "ei_lo", "ei_hi", "phi", "n", "sigma_n"]
    w(pn[cols], "pressure_exponent_pairs")
    w(pf[["fuel", "n_pairs", "n_wmean", "quoted_unc"]], "pressure_exponent_fuel")


# ---------------------------------------------------------------- Fig 7: zone budget + GS190 main-only heating
def fig_zone():
    A = ROOT / "docs/analysis/reviewer_2026-12-15"
    SJ = A / "d37a_zone"  # elements_rmfix.csv / cases_rmfix.csv, copied into the repo from the 2026-12-15 job folder
    el = pd.concat([pd.read_csv(A / "zone_budget_elements.csv").query("tag=='StageB'"), pd.read_csv(SJ / "elements_rmfix.csv")])
    cs = pd.concat([pd.read_csv(A / "zone_budget_cases.csv").query("tag=='StageB'"), pd.read_csv(SJ / "cases_rmfix.csv")])
    el = el.merge(cs[["tag", "case", "NO_exit", "NO2_exit"]], on=["tag", "case"])
    el["share_NOx"] = (el.NO_formed + el.NO2_formed) / (el.NO_exit + el.NO2_exit)
    zt = el.groupby(["tag", "case", "zone"]).agg(share_NOx=("share_NOx", "sum")).reset_index()
    order = [(c, t) for c in (244.0, 237.0, 245.0) for t in ("StageB", "E1rmfix")] + [(478.0, "StageB")]
    zones = ["pilot", "main_burning", "main_unburnt", "main_D", "recirculation", "post_flame_core", "film_stream"]
    rows, pos = [], 0.0
    for i, (c, t) in enumerate(order):
        r = cs[(cs.case == c) & (cs.tag == t)].iloc[0]
        lab = "pilot only" if c == 478.0 else f"{r.t_fuel_main:.0f} K"
        rows.append({"bar": i + 1, "x": pos, "case": int(c), "network": "baseline" if t == "StageB" else "two-mode", "label_t": lab,
                     **{z: float(zt[(zt.case == c) & (zt.tag == t) & (zt.zone == z)].share_NOx.sum()) for z in zones}})
        pos += 1.0 if t == "StageB" else 1.6
    w(pd.DataFrame(rows), "zone_mainonly_a_zoneshares")
    g = pd.read_csv(A / "t145_gs190_series.csv")
    m = pd.read_csv(A / "t145_model_runs.csv").pivot(index="case", columns="model", values="EI_NOx")
    ts = g[g.series.str.startswith("main")].copy()
    ts["baseline_frozen"] = ts.case.map(m["baseline"])
    ts["two_mode_frozen"] = ts.case.map(m["two_mode"])
    w(ts[["case", "t_main_k", "ei_nox", "ei_nox_std", "baseline_frozen", "two_mode_frozen"]], "zone_mainonly_b_mainonly")
    w(g[g.series.str.startswith("both")][["case", "t_main_k", "ei_nox"]], "zone_mainonly_b_bothheated")


# ---------------------------------------------------------------- supplement
def fig_closure():
    d = S.load_measured(EMISSIONS)
    d = d[d.fuel.isin(S.FUELS)]
    days = sorted(d.test_date.unique())
    pos = {pd.Timestamp(t): i for i, t in enumerate(days)}
    gaps = [i for i in range(1, len(days)) if (days[i] - days[i - 1]) / np.timedelta64(1, "D") > 180]
    rows = []
    for t in days:
        for f in S.FUELS:
            s = d[(d.test_date == t) & (d.fuel == f)]
            if s.empty:
                continue
            b, r = s.beta_n2.dropna(), s.ei_nox_ratio_metered_cb.dropna()
            rows.append({"test_date": pd.Timestamp(t).strftime("%Y-%m-%d"), "day_index": pos[pd.Timestamp(t)] + 1, "fuel": f, "n": len(s),
                         "beta_median": b.median(), "beta_p16": b.quantile(0.16), "beta_p84": b.quantile(0.84),
                         "ratio_nox_median": r.median(), "ratio_nox_p16": r.quantile(0.16), "ratio_nox_p84": r.quantile(0.84)})
    w(pd.DataFrame(rows), "closure_days")
    w(pd.DataFrame({"gap_before_day_index": [g + 1 for g in gaps]}), "closure_gaps")
    w(pd.DataFrame({"day_index": range(1, len(days) + 1), "label": [pd.Timestamp(t).strftime("%y-%m-%d") for t in days]}), "closure_daylabels")
    w(pd.DataFrame({"fuel": S.FUELS, "n": [int((d.fuel == f).sum()) for f in S.FUELS]}), "closure_counts")


def fig_matrix():
    d = S.load_measured(EMISSIONS).dropna(subset=["t_fuel_avg_k", "phi_metered"])
    d = d[d.fuel.isin(S.FUELS)]
    w(d[["case", "fuel", "mode", "t_fuel_avg_k", "phi_metered"]], "matrix_points")


def fig_ei_tfuel():
    tf = load_module(ROOT / "scripts/paper_figures/fig_ei_tfuel.py", "fei")
    d = tf.select(S.load_measured(EMISSIONS))
    d = d.copy()
    d["in_p4_band"] = S.in_p4_band(d).astype(int)
    w(d[["case", "fuel", "mode", "t_fuel_avg_k", "phi_metered", "p4_pa", "in_p4_band", "ei_nox_g_kg", "ei_co_g_kg", "ei_uhc_g_kg"]], "ei_tfuel_points")
    rows = []
    for col, _ in tf.SPECIES:
        if col == "ei_uhc_g_kg":
            continue
        for f in S.FUELS:
            for m in S.MODE_MARKERS:
                s = d[(d.fuel == f) & (d["mode"] == m)].dropna(subset=[col])
                if m == "pilot_and_main" and f != "Jet A":
                    s = s[S.in_p4_band(s)]
                if len(s) >= 5:
                    ft = S.ols(s.t_fuel_avg_k, s[col])
                    rows.append({"species": col, "fuel": f, "mode": m, "n": ft["n"], "slope": ft["slope"], "intercept": ft["intercept"], "x_min": ft["x_min"], "x_max": ft["x_max"]})
    w(pd.DataFrame(rows), "ei_tfuel_fits")
    w(pd.DataFrame({"day_boot_sd_jetA_pm_nox": [tf.DAY_BOOT_SD]}), "ei_tfuel_meta")


def fig_model_meas():
    mm = load_module(ROOT / "scripts/paper_figures/fig_model_meas.py", "fmm")
    cal = mm.default_calibration()
    res = pd.read_csv(cal / "residuals_final.csv")
    fit = json.loads((cal / "fit.json").read_text())
    res["set_label"] = res["set"].map(mm.plot_label)
    w(res[["ei_nox_meas", "EI_NOx_model", "ei_co_meas", "EI_CO_model", "set_label"]], "model_meas_points")
    w(pd.DataFrame({"sigma_ln_nox": [fit["sigma_ln"]["nox"]], "sigma_ln_co": [fit["sigma_ln"]["co"]]}), "model_meas_sigma")


README = """# data/processed/matlab_figures
Written by scripts/matlab_figures/export_figure_data.py; read by scripts/matlab_figures/fig_*.m. Header row in every file.
Units: EI in g/kg fuel, temperature in K, pressure p4_pa in Pa (p_lo, p_hi in bar), phi dimensionless. Not committed (data/processed is untracked).

| file | columns |
|---|---|
| t115_knee_jetA_points | test_date, t_fuel_avg_k [K], nox_day_adjusted, co_day_adjusted [g/kg] (day offsets removed, as in the original) |
| t115_knee_jetA_curves | t_fuel_avg_k, nox_two_segment, nox_linear, co_two_segment, co_linear (CO two-segment is computed but not drawn) |
| t115_knee_jetA_breakboot | break_k: day-bootstrap draws of the NOx break temperature |
| t115_knee_jetA_meta | tb_nox_k, n, n_days |
| t164c_knee_points_<day> | case, test_date, t_fuel_avg_k, ei_nox_g_kg (Jet A, phi 0.47-0.51, 1 MPa, sweep day) |
| t164c_knee_curves_<day> | t_fuel_avg_k, linear, two_segment |
| t164c_knee_breaks | day, tb_k, tb_p16, tb_p84 (68 % bootstrap band) |
| t164c_knee_breakboot | one column per set (two days, pooled_dayFE): bootstrap break draws, K (columns may have NaN padding) |
| ei_phi_points | case, fuel, level_k, phi_metered, ei_nox_g_kg, ei_co_g_kg, p4_pa, in_p4_band (1 filled, 0 hollow) |
| ei_phi_fits | level_k, fuel, n, slope, intercept (NOx vs phi, g/kg per unit phi), x_min, x_max |
| pressure_exponent_pairs | fuel, config_hi, marker_matlab, p_lo, p_hi [bar], ei_lo, ei_hi [g/kg], phi (pair mean), n (exponent), sigma_n |
| pressure_exponent_fuel | fuel (incl. ALL), n_pairs, n_wmean, quoted_unc |
| zone_mainonly_a_zoneshares | bar, x, case, network, label_t, then one share column per zone (NOx formed in zone / NOx at sampling plane) |
| zone_mainonly_b_mainonly | case, t_main_k, ei_nox, ei_nox_std [g/kg], baseline_frozen, two_mode_frozen [g/kg] |
| zone_mainonly_b_bothheated | case, t_main_k, ei_nox |
| closure_days | test_date, day_index, fuel, n, beta_median/p16/p84, ratio_nox_median/p16/p84 |
| closure_gaps / closure_daylabels / closure_counts | era gap positions, x tick labels, n per fuel |
| matrix_points | case, fuel, mode, t_fuel_avg_k, phi_metered |
| ei_tfuel_points / ei_tfuel_fits / ei_tfuel_meta | selected cases with in_p4_band flag; OLS lines per species, fuel, mode; Jet A day-bootstrap sd of the NOx slope |
| model_meas_points / model_meas_sigma | measured and model EI NOx, CO [g/kg], set_label; sigma_ln for the 2 sigma band |

Limits: fit lines, break bootstraps and zone shares are exported as computed by the Python scripts (no refit in MATLAB). Fig 7a reads
_src/*.csv (copies from the 2026-12-15 session job folder d37a_zone) for the two-mode r_m-held rows; no model run is made anywhere.
"""


if __name__ == "__main__":
    for f in (fig_t115, fig_t164c, fig_ei_phi, fig_pexp, fig_zone, fig_closure, fig_matrix, fig_ei_tfuel, fig_model_meas):
        f()
    (OUT / "README.md").write_text(README)
