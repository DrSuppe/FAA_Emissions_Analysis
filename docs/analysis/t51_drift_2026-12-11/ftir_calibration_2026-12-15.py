"""T155: 2026-12-15 CO2/O2/N2 bottle through the FTIR, three recipes. Run: .venv/bin/python <this file>.
PRN copies in $T (crank slow). Plateau = pressure < 1.0 atm AND CO2 > 1.5 (bottle flowing; 1.09 atm = bypass/zero gas), spectra aligned on LAB number."""
import re, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T = "/Users/timkayser/.claude/jobs/c4ca384d/tmp/"; OUT = "docs/analysis/t51_drift_2026-12-11/"
CERT = {"CO2": 2.00, "O2": 22.1}
R = {"FAA_HFC": ("20261215_CalGas_CO2_O2_N2", dict(CO2="CO2% 191C", H2O="H2O% 191C", CO="CO ppm 191C (1of2)", NO="NO 191C", NO2="NO2 Low 191C (1of2)")),
     "AFRL_LNGAP": ("20261215_CalGas_CO2_O2_N2_AFRL_LNGAP", dict(CO2="CO2% 191C", H2O="H2O% (25) 191C", CO="CO (500) 191C (1of3)", NO="NO (350,3000) 191C", NO2="NO2 (150) 191C (1of2)")),
     "Diesel_R4": ("20261215_CalGas_CO2_O2_N2_DIESEL_R4_EXTENDED", dict(CO2="CO2% (20) 191C (1of2) R4", CO2low="CO2 low% (4) 191C (2of2)", H2O="H2O% (25) 191C", CO="CO (500) 191C (1of3)", NO="NO (350,3000) 191C", NO2="NO2 (150) 191C (1of2)"))}
COM = dict(O2="O2 (%)", T="Temp (C)", p="Pressure (Atm)", SNR="SNR 2500", sB="sBeam @ 2500", Bad="Bad Scan counter")
res, S = [], {}
for name, (f, m) in R.items():
    d = pd.read_csv(T + f + ".prn", sep="\t", dtype=str, index_col=False)
    d["n"] = d.iloc[:, 0].map(lambda s: int(re.search(r"_(\d+)\.LAB", s, re.I).group(1)) if re.search(r"_(\d+)\.LAB", s, re.I) else -1)
    d["ts"] = pd.to_datetime(d.iloc[:, 1] + " " + d.iloc[:, 2], format="%m/%d/%Y %H:%M:%S.%f")
    d = d[d.n > 0].drop_duplicates("n").set_index("n")
    v = pd.DataFrame({k: pd.to_numeric(d[c], errors="coerce") for k, c in {**m, **COM}.items()}); v["ts"] = d.ts; S[name] = v
    co2 = v.CO2.where(v.p < 1.0)  # bottle flowing
    pl = v[(v.p < 1.0) & (v.CO2 > 1.5)]
    # O2 sensor settles slowly: 'settled' = last 150 spectra of the flow window
    first, last = pl.index.min(), pl.index.max(); fl = v.loc[first:last]
    fl = fl[fl.p < 1.0]; st = fl.iloc[-150:]; full = fl[fl.CO2 > 1.5]
    for lab, w in (("plateau (CO2>1.5)", full), ("settled (last 150 of flow)", st)):
        for gas in ("CO2", "O2"):
            x = w[gas]; res.append(dict(recipe=name, window=lab, gas=gas, n=len(x), mean=x.mean(), sd=x.std(), sem=x.std() / np.sqrt(len(x)), ratio=x.mean() / CERT[gas],
                                        first=w.index.min(), last=w.index.max()))
        if "CO2low" in w: res.append(dict(recipe=name, window=lab, gas="CO2low(4)", n=len(w), mean=w.CO2low.mean(), sd=w.CO2low.std(), ratio=w.CO2low.mean() / 2.0))
        for g in ("H2O", "CO", "NO", "NO2", "T", "p", "SNR", "sB"):
            res.append(dict(recipe=name, window=lab, gas=g, n=len(w), mean=w[g].mean(), sd=w[g].std()))
    # background (before flow) offsets
    bg = v.loc[:first - 1]; bg = bg[bg.p > 1.0]
    res.append(dict(recipe=name, window="pre-flow zero", gas="CO2", n=len(bg), mean=bg.CO2.mean(), sd=bg.CO2.std()))
    res.append(dict(recipe=name, window="pre-flow zero", gas="O2", n=len(bg), mean=bg.O2.mean(), sd=bg.O2.std()))
    aft = v.loc[last + 1:]; aft = aft[aft.p > 1.0]
    res.append(dict(recipe=name, window="post-flow", gas="CO2", n=len(aft), mean=aft.CO2.mean(), sd=aft.CO2.std()))
    res.append(dict(recipe=name, window="post-flow", gas="O2", n=len(aft), mean=aft.O2.mean(), sd=aft.O2.std()))
r = pd.DataFrame(res); r.to_csv(OUT + "ftir_calibration_2026-12-15.csv", index=False)
pd.set_option("display.width", 250); print(r.round(4).to_string())
# per-spectrum recipe agreement on the settled window
a = S["FAA_HFC"]; b = S["Diesel_R4"]; c = S["AFRL_LNGAP"]
i = a.index.intersection(b.index).intersection(c.index); w = [k for k in i if a.p[k] < 1.0 and a.CO2[k] > 1.5]
print("n common", len(w), "ratio R4/HFC", b.CO2[w].mean() / a.CO2[w].mean(), "LNGAP/HFC", c.CO2[w].mean() / a.CO2[w].mean(), "corr HFC-R4", np.corrcoef(a.CO2[w], b.CO2[w])[0, 1])
# first/last CO2 trend in the plateau
for k, v in S.items():
    pl = v[(v.p < 1.0) & (v.CO2 > 1.5)]; z = np.polyfit(np.arange(len(pl)), pl.CO2, 1); print(k, "CO2 slope %/100 spectra", z[0] * 100, "O2 slope last 300", np.polyfit(np.arange(300), pl.O2.iloc[-300:], 1)[0] * 100)
fig, ax = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
for k, v in S.items():
    ax[0].plot(v.index, v.CO2, lw=.8, label=k); ax[1].plot(v.index, v.O2, lw=.8, label=k)
ax[0].axhline(2.0, c="k", ls=":"); ax[1].axhline(22.1, c="k", ls=":")
ax[0].set_ylabel("CO2 (%)"); ax[1].set_ylabel("O2 (%)"); ax[1].set_xlabel("spectrum (LAB number)"); ax[0].legend(); fig.tight_layout(); fig.savefig(OUT + "ftir_calibration_2026-12-15.png", dpi=120)
