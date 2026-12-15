"""Leave-one-day-out summary (T125, D39 item 4). Usage: python scripts/loo_summary.py --tag rmfix [--base-run <folder>]
Per excluded day: held-out NOx and CO bias (mean ln(model/measured)) and RMS ln error from <run>/model_final.csv joined to the measured EI
(U3 carbon balance, calibration targets); the same cases in the full-CAL base run (in-sample) for contrast; the refit theta and its spread
(mean, sd, min, max, and sd as percent of |mean|) across the refits. Writes docs/analysis/loo_<tag>.md."""
import argparse, json, sys
from pathlib import Path
import numpy as np, pandas as pd, yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from faa_emissions_analysis.calibration.targets import load_targets  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MAIN = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
BASE_RUN = {"rmfix": "data/processed/calibration/2026-12-14_stageb_e1_rmfix", "baseline": "data/processed/calibration/2026-12-11_stageb"}


def path(rel: str) -> Path:
    p = REPO / rel
    return p if p.exists() else MAIN / rel


def stats(model: pd.DataFrame, tgt: pd.DataFrame, ids) -> dict:
    m = model[model.case.isin(ids)].merge(tgt[["case", "ei_nox_meas", "ei_co_meas"]], on="case")
    out = {"n": len(m)}
    for k, mc, tc in (("nox", "EI_NOx_model", "ei_nox_meas"), ("co", "EI_CO_model", "ei_co_meas")):
        r = np.log(m[mc].astype(float) / m[tc].astype(float)).replace([np.inf, -np.inf], np.nan).dropna()
        out[f"{k}_n"] = len(r); out[f"{k}_bias"] = r.mean() if len(r) else np.nan; out[f"{k}_rms"] = float(np.sqrt((r ** 2).mean())) if len(r) else np.nan
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--base-run", default=None)
    a = ap.parse_args()
    root = path(f"data/processed/calibration/loo_{a.tag}")
    base = a.base_run or BASE_RUN[a.tag]
    cfg0 = yaml.safe_load(next((REPO / "configs/loo").glob(f"{a.tag}_*.yaml")).read_text())
    tgt, _ = load_targets(cfg0, repo=MAIN)
    bm = pd.read_csv(path(base + "/model_final.csv"), usecols=["case", "EI_NOx_model", "EI_CO_model"])
    rows, thetas, missing = [], [], []
    for cf in sorted((REPO / "configs/loo").glob(f"{a.tag}_*.yaml")):
        day = cf.stem[len(a.tag) + 1:]
        d = root / day
        if not (d / "model_final.csv").exists():
            missing.append(day); continue
        cfg = yaml.safe_load(cf.read_text())
        from faa_emissions_analysis.calibration.targets import make_sets
        ids = make_sets(tgt, cfg)["H-DAY"]
        mf = pd.read_csv(d / "model_final.csv", usecols=["case", "EI_NOx_model", "EI_CO_model"])
        fit = json.loads((d / "fit.json").read_text())
        s, b = stats(mf, tgt, ids), stats(bm, tgt, ids)
        rows.append({"day": day, **s, **{f"base_{k}": v for k, v in b.items()}})
        thetas.append({"day": day, **fit["theta"], "J": fit["J"], "n_eval": fit["n_eval"]})
    if not rows:
        raise SystemExit(f"no finished runs in {root}")
    r, th = pd.DataFrame(rows), pd.DataFrame(thetas)
    names = [c for c in th.columns if c not in ("day", "J", "n_eval")]
    bth = json.loads((path(base + "/fit.json")).read_text())["theta"]
    f = lambda x: f"{x:+.3f}"
    L = [f"# Leave-one-day-out validation, tag `{a.tag}` (T125, D39 item 4)", "",
         f"Base run `{base}` (full CAL, 52 cases). Each refit drops one calibration test day from CAL (config key `cal_exclude_days`, held-out set H-DAY), warm-started at the base theta*, one start. "
         "Bias = mean ln(model/measured), RMS = sqrt(mean ln(model/measured)^2), both at the 20-cell final run, measured EI = U3 carbon-balance basis. "
         "`base` columns are the same cases scored by the full-CAL fit (in-sample), so refit minus base is the cost of not having seen the day.", "",
         "## Held-out day scores", "",
         "| day | n | NOx bias | NOx RMS | CO bias | CO RMS | base NOx bias | base NOx RMS | base CO bias | base CO RMS |", "|---|---|---|---|---|---|---|---|---|---|"]
    for _, x in r.iterrows():
        L.append(f"| {x.day} | {int(x.n)} | {f(x.nox_bias)} | {x.nox_rms:.3f} | {f(x.co_bias)} | {x.co_rms:.3f} | {f(x.base_nox_bias)} | {x.base_nox_rms:.3f} | {f(x.base_co_bias)} | {x.base_co_rms:.3f} |")
    w = r.n
    pool = lambda c, sq: float(np.sqrt((r[c] ** 2 * w).sum() / w.sum())) if sq else float((r[c] * w).sum() / w.sum())
    L.append(f"| **all (case-weighted)** | {int(w.sum())} | {f(pool('nox_bias', 0))} | {pool('nox_rms', 1):.3f} | {f(pool('co_bias', 0))} | {pool('co_rms', 1):.3f} | {f(pool('base_nox_bias', 0))} | {pool('base_nox_rms', 1):.3f} | {f(pool('base_co_bias', 0))} | {pool('base_co_rms', 1):.3f} |")
    L += ["", "Cases where the model failed or EI is non-positive are dropped from the ln error (per-day counts in `n`, `*_n` of the script output).", "",
          "## Refit theta per excluded day", "", "| day | " + " | ".join(names) + " | J | n_eval |", "|---|" + "---|" * (len(names) + 2)]
    for _, x in th.iterrows():
        L.append(f"| {x.day} | " + " | ".join(f"{x[n]:.5g}" for n in names) + f" | {x.J:.4f} | {int(x.n_eval)} |")
    L.append("| base theta* | " + " | ".join(f"{bth[n]:.5g}" for n in names) + " | | |")
    L += ["", f"## Spread across the {len(th)} refits", "", "| parameter | base | mean | sd | min | max | sd / |mean| (%) |", "|---|---|---|---|---|---|---|"]
    for n in names:
        v = th[n]
        L.append(f"| {n} | {bth[n]:.5g} | {v.mean():.5g} | {v.std(ddof=1) if len(v) > 1 else float('nan'):.3g} | {v.min():.5g} | {v.max():.5g} | {100 * v.std(ddof=1) / abs(v.mean()) if len(v) > 1 and v.mean() else float('nan'):.1f} |")
    if missing:
        L += ["", f"Not yet finished (no model_final.csv): {', '.join(missing)}."]
    out = REPO / "docs/analysis" / f"loo_{a.tag}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
