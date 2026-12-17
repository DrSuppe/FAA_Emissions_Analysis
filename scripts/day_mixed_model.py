"""T198: linear mixed model (day random intercept + fuel-T slope) for EI_NOx, the noise ceiling and the MDEs.

Spec: docs/specs/journal_statistics.md sec. 4 (model) and sec. 5 (power). Stored data only, no model runs, seed 0.
Run:  .venv/bin/python scripts/day_mixed_model.py [--u3 data/processed/emissions/2026-12-08_0f94eda]
                                                  [--out docs/analysis/journal_program_2026-12-17/lmm]

Model (per set, per response y in {ln EI_NOx, EI_NOx g/kg}), day j, case i:
    y_ij = b0 + b1 dphi + b2 dT + b3 dphi dT + u0_j + u1_j dT + e_ij
    dphi = phi_metered - 0.49,  dT = (T_fuel_avg - 450 K) / 100 K
    (u0_j, u1_j) ~ N(0, G), G = L L^T (full 2x2: tau0, tau1, rho),   e_ij ~ N(0, s^2)
Marginal per day: V_j = Z_j G Z_j^T + s^2 I, Z_j = [1, dT].
REML log-likelihood (Harville 1977, JASA 72:320; Pinheiro & Bates 2000, Mixed-Effects Models in S, sec. 2.2 [unverified page]):
    l_R(theta) = -1/2 [ sum_j log|V_j| + log|A| + sum_j r_j^T V_j^-1 r_j + (n - p) log 2 pi ],
    A = sum_j X_j^T V_j^-1 X_j,  beta_hat = A^-1 sum_j X_j^T V_j^-1 y_j (GLS, beta profiled out),  r = y - X beta_hat.
(The constant +1/2 log|X^T X| is omitted; it does not depend on theta.) theta = (log s, log L11, L21, log L22) is
optimised with L-BFGS-B from several starts. Fixed-effect se = sqrt(diag A^-1) (model-based, no small-sample correction);
the day-jackknife se from the leave-one-day-out refits is reported beside it (sec. 3 I3 formula).

Sets: slope = Jet A pilot_and_main, 0.5-1.5 MPa, phi_metered 0.47-0.51, days with >= 2 cases (join of t169 lines 11-14);
      cal   = the 52 in_cal cases of docs/analysis/reviewer_2026-12-15/case_manifest.csv (EI from the same U3 run).
"""
from pathlib import Path
import argparse, json
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import t as tdist, multivariate_normal, multivariate_t

R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
PHI0, T0, TS = 0.49, 450.0, 100.0
NAMES = ["b0", "b1_phi", "b2_T", "b3_phixT"]


# ---------------------------------------------------------------- REML core
def unpack(th, diag=False):
    s = np.exp(th[0]); l11 = np.exp(th[1]); l21 = 0.0 if diag else th[2]; l22 = np.exp(th[3])
    L = np.array([[l11, 0.0], [l21, l22]]); return s, L @ L.T


def blocks(X, Z, y, day):
    """days grouped by size so each group is one batched (k, m, m) Cholesky"""
    ds = np.unique(day); size = np.array([(day == d).sum() for d in ds]); B = []
    for m in np.unique(size):
        idx = [np.where(day == d)[0] for d in ds[size == m]]
        B.append((np.stack([X[i] for i in idx]), np.stack([Z[i] for i in idx]), np.stack([y[i] for i in idx])))
    return B


def reml(th, B, diag=False, full=False):
    """negative REML log-likelihood; with full=True also beta, A^-1."""
    s, G = unpack(th, diag)
    p = B[0][0].shape[2]; A = np.zeros((p, p)); c = np.zeros(p); logdet = 0.0; n = 0; Cs = []
    for X, Z, y in B:
        V = Z @ G @ Z.transpose(0, 2, 1) + s**2 * np.eye(y.shape[1])
        C = np.linalg.cholesky(V); Cs.append(C)                       # V = C C^T per day
        logdet += 2 * np.log(np.diagonal(C, axis1=1, axis2=2)).sum()
        WX = np.linalg.solve(C, X); Wy = np.linalg.solve(C, y[..., None])[..., 0]   # whitened
        A += np.einsum("kmi,kmj->ij", WX, WX); c += np.einsum("kmi,km->i", WX, Wy); n += y.size
    cA = cho_factor(A, lower=True); beta = cho_solve(cA, c); q = 0.0
    for (X, Z, y), C in zip(B, Cs):
        w = np.linalg.solve(C, (y - X @ beta)[..., None])[..., 0]; q += float((w**2).sum())
    nll = 0.5 * (logdet + 2 * np.log(np.diag(cA[0])).sum() + q + (n - p) * np.log(2 * np.pi))
    if not full: return nll
    return nll, beta, cho_solve(cA, np.eye(p))


def fit(X, Z, y, day, diag=False, nstart=6):
    B = blocks(X, Z, y, day)
    r = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]; s0 = np.log(r.std() + 1e-9)
    bnd = [(-12, 5), (-12, 5), (-50, 50), (-12, 5)]
    best = None
    for a, b, c in [(0, 0, 0), (-1, -1, 0), (1, 1, 0), (0, -3, 0), (-0.5, 0.5, 0.3), (-0.5, 0.5, -0.3)][:nstart]:
        st = np.array([s0, s0 + a, c * np.exp(s0), s0 + b])
        o = minimize(reml, st, args=(B, diag), method="L-BFGS-B", bounds=bnd)
        if best is None or o.fun < best.fun: best = o
    nll, beta, Ainv = reml(best.x, B, diag, full=True)
    s, G = unpack(best.x, diag); t0, t1 = np.sqrt(G[0, 0]), np.sqrt(G[1, 1])
    return dict(theta=best.x, beta=beta, Ainv=Ainv, se=np.sqrt(np.diag(Ainv)), s=s, G=G, tau0=t0, tau1=t1,
                rho=float(G[0, 1] / (t0 * t1)) if t0 * t1 > 1e-12 else 0.0, reml_ll=-nll, converged=bool(best.success),
                at_bound=[bool(abs(v - lo) < 1e-3 or abs(v - hi) < 1e-3) for v, (lo, hi) in zip(best.x, bnd)])


def design(d):
    dp = d.phi.values - PHI0; dT = (d["T"].values - T0) / TS
    X = np.column_stack([np.ones(len(d)), dp, dT, dp * dT]); Z = np.column_stack([np.ones(len(d)), dT])
    return X, Z


# ---------------------------------------------------------------- data
def load(u3):
    em = pd.read_csv(R / u3 / "emissions_cases.csv", usecols=["case", "mode", "ei_nox_g_kg", "phi_metered"])
    cs = pd.read_csv(R / "data/processed/cases.csv", usecols=["case", "test_date", "fuel", "t_fuel_avg_k", "p4_pa"])
    d = cs.merge(em, on="case")
    d = d[(d["mode"] == "pilot_and_main") & d.p4_pa.between(.5e6, 1.5e6) & (d.fuel == "Jet A")
          & d.phi_metered.between(.47, .51)].dropna(subset=["ei_nox_g_kg", "t_fuel_avg_k"]).copy()
    d["test_date"] = d.test_date.astype(str)
    slope = d[d.groupby("test_date").case.transform("count") >= 2]
    man = pd.read_csv(R / "docs/analysis/reviewer_2026-12-15/case_manifest.csv")
    cal = man[man.in_cal == True][["case", "test_date", "t_fuel_avg_k", "phi_metered", "ei_nox_g_kg"]]
    chk = cal.merge(em[["case", "ei_nox_g_kg"]], on="case", suffixes=("", "_u3"))
    assert len(chk) == 52 and np.allclose(chk.ei_nox_g_kg, chk.ei_nox_g_kg_u3), "manifest EI != U3 EI"
    out = {}
    for k, s in [("slope", slope), ("cal", cal)]:
        s = s.rename(columns={"t_fuel_avg_k": "T", "phi_metered": "phi", "ei_nox_g_kg": "ei"}).reset_index(drop=True)
        s["day"] = pd.factorize(s.test_date, sort=True)[0]; out[k] = s
    return out


# ---------------------------------------------------------------- verification on simulated data
def simulate(X, Z, day, beta, s, G, rng):
    u = rng.multivariate_normal(np.zeros(2), G, size=day.max() + 1)
    return X @ beta + (Z * u[day]).sum(1) + s * rng.standard_normal(len(day))


def selftest(rng, reps=200, ndays=60, m=8):
    """Known-variance recovery: ndays synthetic days x m cases, design like the slope set; reps replicates.
    Compared on the variance scale (s^2, tau0^2, tau1^2, cov01), which REML targets; sds are Jensen-biased low.
    Pass: |mean estimate - truth| < 3 Monte-Carlo se for every component."""
    beta = np.array([2.5, 4.9, 0.25, -0.5]); s, t0, t1, rho = 0.03, 0.10, 0.05, 0.4
    G = np.array([[t0**2, rho * t0 * t1], [rho * t0 * t1, t1**2]])
    day = np.repeat(np.arange(ndays), m)
    T = rng.uniform(300, 580, len(day)); phi = rng.uniform(.47, .51, len(day))
    X, Z = design(pd.DataFrame(dict(T=T, phi=phi)))
    est = []
    for _ in range(reps):
        f = fit(X, Z, simulate(X, Z, day, beta, s, G, rng), day, nstart=2)
        est.append([f["s"]**2, f["G"][0, 0], f["G"][1, 1], f["G"][0, 1], f["beta"][2]])
    est = np.array(est); mean, mcse = est.mean(0), est.std(0, ddof=1) / np.sqrt(reps)
    truth = np.array([s**2, t0**2, t1**2, rho * t0 * t1, beta[2]])
    z = (mean - truth) / mcse
    # block log density vs scipy on one day (sec. 6 acceptance, verifier check)
    f = fit(X, Z, simulate(X, Z, day, beta, s, G, rng), day)
    i = day == 0; V = Z[i] @ f["G"] @ Z[i].T + f["s"]**2 * np.eye(i.sum())
    y0 = X[i] @ f["beta"] + 0.01
    cf = cho_factor(V, lower=True); r = y0 - X[i] @ f["beta"]
    mine = -0.5 * (2 * np.log(np.diag(cf[0])).sum() + r @ cho_solve(cf, r) + i.sum() * np.log(2 * np.pi))
    ref = multivariate_normal(X[i] @ f["beta"], V).logpdf(y0)
    return dict(reps=reps, ndays=ndays, cases_per_day=m, names=["s2", "tau0_2", "tau1_2", "cov01", "b2"],
                truth=truth.tolist(), mean_est=mean.tolist(), mc_se=mcse.tolist(), z=z.tolist(),
                sd_single_fit=est.std(0, ddof=1).tolist(), passed=bool(np.all(np.abs(z) < 3)),
                logdens_check=dict(mine=float(mine), scipy=float(ref), passed=bool(abs(mine - ref) < 1e-8)))


# ---------------------------------------------------------------- LOO scores
def loo(d, yname, diag=False, nu=4.0):
    X, Z = design(d); y = d[yname].values; day = d.day.values; rows = []; b2 = []
    for k in np.unique(day):
        tr = day != k; f = fit(X[tr], Z[tr], y[tr], pd.factorize(day[tr], sort=True)[0], diag=diag)
        b2.append(f["beta"][2]); i = ~tr; m = i.sum()
        V = Z[i] @ f["G"] @ Z[i].T + f["s"]**2 * np.eye(m); mu = X[i] @ f["beta"]
        Vb = V + X[i] @ f["Ainv"] @ X[i].T                     # + fixed-effect estimation uncertainty
        lg = multivariate_normal(mu, V).logpdf(y[i]); lgb = multivariate_normal(mu, Vb).logpdf(y[i])
        lt = multivariate_t(mu, V * (nu - 2) / nu, df=nu).logpdf(y[i])   # scale set so covariance = V
        rows.append(dict(response=yname, test_date=d.test_date[i].iloc[0], n_cases=int(m),
                         T_range_K=float(np.ptp(d["T"][i])), lpd_gauss=lg, lpd_gauss_with_beta_unc=lgb,
                         lpd_t4=lt, lpd_gauss_per_case=lg / m, lpd_t4_per_case=lt / m,
                         mean_resid=float((y[i] - mu).mean()), b2_without_day=f["beta"][2]))
    G = len(b2); b2 = np.array(b2)
    se_jk = float(np.sqrt((G - 1) / G * ((b2 - b2.mean())**2).sum()))
    return rows, se_jk


# ---------------------------------------------------------------- power (sec. 5)
def mde(sd, G):
    return float((tdist.ppf(.975, G - 1) + tdist.ppf(.8, G - 1)) * sd / np.sqrt(G))


def power_rows(setname, d, fl, fe):
    """fl: ln fit, fe: g/kg fit."""
    X, Z = design(d); day = d.day.values; out = []
    sweep = [k for k in np.unique(day) if np.ptp(d["T"][day == k]) >= 50.0]
    for resp, f, unit, scale in [("ln", fl, "ln per K", 1 / TS), ("g/kg", fe, "g/kg/K", 1 / TS)]:
        v = []                                   # per-day variance of the day's own OLS slope (own intercept)
        for k in sweep:
            dT = Z[day == k, 1]; v.append(f["tau1"]**2 + f["s"]**2 / ((dT - dT.mean())**2).sum())
        sd = float(np.sqrt(np.mean(v))) * scale; Gs = len(sweep)
        out.append(dict(set=setname, test="T slope bias, one model vs measured day slopes", response=resp, G_days=Gs,
                        sd_day=sd, unit=unit, MDE=mde(sd, Gs), note=f"sd_day^2 = tau1^2 + s^2/Sxx_d, mean over {Gs} days with T range >= 50 K"))
        out.append(dict(set=setname, test="T slope difference, two models, paired days (squared-error score)", response=resp,
                        G_days=Gs, sd_day=sd, unit=unit, MDE=2 * mde(sd, Gs),
                        note="model A at the mean slope, B off by delta; per-day score difference 2 eps delta - delta^2 -> MDE = 2 x one-model MDE; models held fixed (LOO refit scatter not included)"))
    vb = [float(np.ones(m) @ (Z[day == k] @ fl["G"] @ Z[day == k].T + fl["s"]**2 * np.eye(m)) @ np.ones(m) / m**2)
          for k in np.unique(day) for m in [(day == k).sum()]]
    sdb = float(np.sqrt(np.mean(vb)))
    for n in [2, 3, 4, 6, 8, 11]:
        out.append(dict(set=setname, test=f"bias in ln EI_NOx, held-out set of {n} days", response="ln", G_days=n,
                        sd_day=sdb, unit="ln", MDE=mde(sdb, n), note="sd of a day-mean ln residual from the fitted V_d, averaged over this set's days"))
    Gd = d.day.nunique(); se3 = fl["se"][3] * 0.1
    out.append(dict(set=setname, test="phi x T interaction d (per 0.1 phi per 100 K)", response="ln", G_days=Gd, sd_day=np.nan,
                    unit="ln per 0.1 phi per 100 K", MDE=float((tdist.ppf(.975, Gd - 1) + tdist.ppf(.8, Gd - 1)) * se3),
                    note=f"(t_.975 + t_.8, df G-1) x model-based se(b3) = {se3:.4f}; estimate {fl['beta'][3]*0.1:+.4f}"))
    return out


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--u3", default="data/processed/emissions/2026-12-08_0f94eda")
    ap.add_argument("--out", default="docs/analysis/journal_program_2026-12-17/lmm"); a = ap.parse_args()
    out = R / a.out; out.mkdir(parents=True, exist_ok=True); rng = np.random.default_rng(0)
    st = selftest(rng); print("selftest", json.dumps(st, indent=1))
    sets = load(a.u3); res = dict(selftest=st, spec="docs/specs/journal_statistics.md sec. 4-5", u3=a.u3,
                                  centring=dict(phi0=PHI0, T0_K=T0, T_scale_K=TS), sets={})
    loo_rows, pw = [], []
    for sn, d in sets.items():
        d["ln"] = np.log(d.ei); X, Z = design(d); res["sets"][sn] = {}
        fits = {}
        for yn in ["ln", "ei"]:
            ff = fit(X, Z, d[yn].values, d.day.values); fd = fit(X, Z, d[yn].values, d.day.values, diag=True)
            # declared rule: the full 2x2 G is primary unless it is singular (|rho| > 0.99, the u0-u1 correlation
            # not identified); then the diagonal G of spec sec. 4 is primary. Both are stored.
            singular = abs(ff["rho"]) > 0.99; f = fd if singular else ff
            rows, sejk = loo(d, yn, diag=singular); loo_rows += [dict(set=sn, **r) for r in rows]; fits[yn] = f
            # cross-check: OLS with day dummies (fixed day intercepts), slope b2
            D = pd.get_dummies(d.day).values.astype(float)
            bfe = np.linalg.lstsq(np.column_stack([D, X[:, 1:]]), d[yn].values, rcond=None)[0]
            bols = np.linalg.lstsq(np.column_stack([np.ones(len(d)), (d["T"] - T0) / TS]), d[yn].values, rcond=None)[0]
            res["sets"][sn][yn] = dict(
                n=int(len(d)), G_days=int(d.day.nunique()), days={k: int(v) for k, v in d.test_date.value_counts().sort_index().items()},
                primary="diag_G" if singular else "full_G", full_G_singular=bool(singular),
                beta=dict(zip(NAMES, f["beta"].tolist())), se=dict(zip(NAMES, f["se"].tolist())),
                b2_se_day_jackknife=sejk, tau0=f["tau0"], tau1=f["tau1"], rho=f["rho"], resid_sd=f["s"],
                reml_loglik=f["reml_ll"], converged=f["converged"], theta_at_bound=f["at_bound"],
                full_G_fit=dict(beta=dict(zip(NAMES, ff["beta"].tolist())), se_b2=ff["se"][2], tau0=ff["tau0"],
                                tau1=ff["tau1"], rho=ff["rho"], resid_sd=ff["s"], reml_loglik=ff["reml_ll"]),
                diag_G_fit=dict(beta=dict(zip(NAMES, fd["beta"].tolist())), se_b2=fd["se"][2], tau0=fd["tau0"],
                                tau1=fd["tau1"], resid_sd=fd["s"], reml_loglik=fd["reml_ll"]),
                crosscheck_b2_day_fixed_effects_ols=float(bfe[D.shape[1] + 1]), crosscheck_b2_pooled_ols_T_only=float(bols[1]))
            print(sn, yn, json.dumps(res["sets"][sn][yn], default=float)[:900])
        pw += power_rows(sn, d, fits["ln"], fits["ei"])
    res["slope_g_kg_K"] = {sn: dict(b2_per_K=res["sets"][sn]["ei"]["beta"]["b2_T"] / TS,
                                    se_model=res["sets"][sn]["ei"]["se"]["b2_T"] / TS,
                                    se_jackknife=res["sets"][sn]["ei"]["b2_se_day_jackknife"] / TS,
                                    tau1_per_K=res["sets"][sn]["ei"]["tau1"] / TS) for sn in sets}
    (out / "lmm.json").write_text(json.dumps(res, indent=1, default=float))
    pd.DataFrame(loo_rows).to_csv(out / "lmm_loo_scores.csv", index=False)
    pd.DataFrame(pw).to_csv(out / "power.csv", index=False)
    print(pd.DataFrame(pw).to_string())


if __name__ == "__main__":
    main()
