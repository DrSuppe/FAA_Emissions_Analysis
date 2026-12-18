import sys, json
sys.path.insert(0, "/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/docs/analysis/reviewer_2026-12-15")
sys.path.insert(0, "/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/src")
import zone_budget_runs as z
if __name__ == "__main__":
    import multiprocessing as mp, pandas as pd
    from pathlib import Path
    out = Path(__file__).parent
    th = json.load(open(z.REPO / "data/processed/calibration/2026-12-14_stageb_e1_rmfix/fit.json"))["theta"]
    th["r_m"] = 0.08186438
    jobs = [("E1rmfix", c, "crn_stage_b_lowfloor_rmfix.yaml", th) for c in (244.0, 237.0, 245.0)]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(z.worker, jobs, chunksize=1)
    el = pd.concat([r[0] for r in res], ignore_index=True); el.to_csv(out / "elements_rmfix.csv", index=False)
    cs = pd.DataFrame([r[1] for r in res]); cs.to_csv(out / "cases_rmfix.csv", index=False)
    print(cs.round(4).to_string())
    print(el.groupby(["case", "zone"]).share_NO.sum().unstack().round(4).to_string())
