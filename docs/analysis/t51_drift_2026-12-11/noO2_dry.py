"""Skeptic part 2: dry facility air (U3 convention): H2O/C and H2O-wet ratios per era; pilot-only by day; NO2 share on condensing days."""
import numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
d = pd.read_csv("skeptic_cases.csv", parse_dates=["test_date"])
X, MA, MN2, MC, MH = 0.2095, 28.965, 28.0134, 12.0107, 1.00797
hc = d.hc_used; mfu = MC+hc*MH; nc = d.m_fuel/mfu; nh = hc*nc; na = d.m_air/MA; nn = d.m_film/MN2
N = nc + nh/2 + (X*na-nc-nh/4) + (1-X)*na + nn; xc, xh = nc/N, (nh/2)/N
c = d.co2_pct_wet/100 + d.co_ppm_wet.fillna(0)/1e6 + d.uhc_ppm_wet.fillna(0)/1e6; h = d.h2o_pct_wet/100
d["Cd"] = (c/(1-h))/(xc/(1-xh)); d["Hw"] = h/xh; d["HoC"] = (h/c)/(xh/xc)
d["no2_share"] = d.no2_ppm_wet/(d.no_ppm_wet+d.no2_ppm_wet)
ok = ~d.cond
dd = d.groupby(["test_date","era3"]).agg(Cd=("Cd","median"), Cw=("C_wet","median")).reset_index()
dn = d[ok].groupby(["test_date","era3"]).agg(Hw=("Hw","median"), HoC=("HoC","median"), u3=("h2o_ratio_meas_expected","median")).reset_index()
dd = dd.merge(dn, how="left"); print(dd.round(3).to_string())
s = dd.groupby("era3")[["Cd","Hw","HoC","u3"]].agg(["median","mean","std","count"]).round(3); print(s.to_string())
a, b = dd[dd.era3=="2022"], dd[dd.era3=="2025-26"]
for k in ["Cd","Hw","HoC"]:
    x, y = a[k].dropna(), b[k].dropna(); se = np.sqrt(x.var()/len(x)+y.var()/len(y))
    print(f"{k}: step 2025-26/2022 (means) = {y.mean()/x.mean():.3f}, Welch t = {(y.mean()-x.mean())/se:+.1f}, 95% CI of difference +/- {2*se:.3f}")
# pure-CO2-span hypothesis predicts HoC step = 1/Cd step; meter/sampling predict HoC step = 1 (Hw step = Cd step)
print("pred HoC step if CO2 span: %.3f ; if meter/sampling: 1.000" % (a.Cd.mean()/b.Cd.mean()))
print("\npilot-only cases by day:"); print(d[d.era3=="2025-26"].groupby(["test_date","pilot_only"]).agg(n=("case","size"), Cd=("Cd","median"), phi=("phi_met","median"), phx=("phi_ex_ratio","median")).round(3).to_string())
print("\nNO2 share and EI_cb on 2025 days:"); print(d[d.era3=="2025-26"].groupby("test_date").agg(no2=("no2_share","median"), cond=("cond","mean"), nox_ratio=("ei_nox_ratio_metered_cb","median")).round(3).to_string())
print("\nexpected metered/cb bias from condensation (1-h_exp)/(1-h_meas)-1 on cond days:", ((1-d.h2o_expected_pct/100)/(1-d.h2o_pct_wet/100)-1)[d.cond & (d.era3=="2025-26")].describe().round(3).to_dict())
