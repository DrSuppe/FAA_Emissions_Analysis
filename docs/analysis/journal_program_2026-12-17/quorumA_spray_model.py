"""Quorum A, theorist 2: minimal spray/mixing models for EI_NOx(T_fuel). Arithmetic only, no network runs.
Run: .venv/bin/python docs/analysis/journal_program_2026-12-17/quorumA_spray_model.py
Every recalled constant is tagged [unverified]; operating point from data/processed/cases.csv (89-case Jet A band).
Revision 2026-12-17 (after Codex review, program_review_2026-12-17_codex.md sec. 4): (1) f integrates the partial mass loss
1 - max(1 - K tau/D^2, 0)^(3/2) over the initial mass distribution (was: mass in fully evaporated drops only); fits use that
link; (2) R1 sensitivities include the residence penalty tau ~ 1/U_A (d ln(tau/t_v)/d ln U = 1.18); (3) size estimate 2 with
a nonzero floor (pilot NO share); estimate 1 with a pilot deduction; (4) EI labels NO2-equivalent (46 g/mol)."""
import numpy as np, pandas as pd, cantera as ct
from scipy.optimize import brentq
from scipy.special import gamma
from pathlib import Path
R = 8.314; ROOT = Path(__file__).resolve().parents[3]
out = {}
# ---------------- operating point (Jet A, 1 MPa, phi 0.47-0.51) ----------------
P, T3, dPL = 0.987e6, 758.0, 0.033          # P4, T3, liner dP/P (cases.csv means)
mair, mfm = 0.590, 0.0142                     # total air, main fuel [kg/s]
a_pil = 0.1362                                # pilot air share (paper)
rhoA = P / (287.0 * T3); UA = np.sqrt(2 * dPL * P / rhoA)
ALR = mair * (1 - a_pil) / mfm
print(f"rho_A {rhoA:.2f} kg/m3, U_A {UA:.0f} m/s (from liner dP), main ALR {ALR:.1f}")
# ---------------- Jet A properties vs T ----------------
rho15 = 813.6                                  # COA [Verified, fuel_table.md]
rhoL = lambda T: rho15 - 0.70 * (T - 288.15)   # slope [Medium, generic kerosene]
def nu_walther(T, n1=5.87, T1=253.15, n2=1.3, T2=313.15):   # mm2/s; nu(40C)=1.3 [unverified]
    y = lambda n: np.log10(np.log10(n + 0.7)); B = (y(n1) - y(n2)) / (np.log10(T2) - np.log10(T1))
    A = y(n1) + B * np.log10(T1); return 10 ** (10 ** (A - B * np.log10(T))) - 0.7
def nu_andrade(T, n1=5.87, T1=253.15, n2=1.3, T2=313.15):
    b = np.log(n1 / n2) / (1 / T1 - 1 / T2); return n2 * np.exp(b * (1 / T - 1 / T2))
Tc, sig0, Ts0 = 680.0, 0.0255, 293.15          # pseudo-critical T, sigma(20C) [unverified; GS190 26 mN/m is the only measured]
sigma = lambda T, Tc=Tc: sig0 * np.clip((Tc - T) / (Tc - Ts0), 1e-6, None) ** 1.2   # Eotvos/Guggenheim-type [unverified exponent]
hfg, MWf, Tb = 275e3, 0.160, 493.5             # h_v [Medium, t115], MW [unverified], T50 at 1 atm [Verified COA]
Bcc = hfg * MWf / R
pv = lambda T: 101325 * np.exp(-Bcc * (1 / T - 1 / Tb))
cpl, cpg = 2.4e3, 1.15e3                       # [Medium]
kg = lambda T: 0.0241 * (T / 273.0) ** 0.8     # air conductivity [Medium]
print(f"Clausius-Clapeyron B = {Bcc:.0f} K; T_sat(T50) at P: {1/(1/Tb - np.log(P/101325)/Bcc):.0f} K")
# ---------------- (b) airblast SMD: El-Shanawany & Lefebvre 1980 prefilming form [unverified] ----------------
Dh, Dp = 0.010, 0.030                          # hydraulic / prefilmer diameter [Guess]
def smd(T, rhoA=rhoA, UA=UA, visc=nu_walther, split=False):
    mu = visc(T) * 1e-6 * rhoL(T)
    t_s = 0.33 * (sigma(T) / (rhoA * UA**2 * Dp)) ** 0.6 * (rhoL(T) / rhoA) ** 0.1
    t_v = 0.068 * (mu**2 / (sigma(T) * rhoL(T) * Dp)) ** 0.5
    d = Dh * (1 + 1 / ALR) * (t_s + t_v); return (d, t_v / (t_s + t_v)) if split else d
# ---------------- (a) d2-law with wet-bulb surface and heat-up transfer number ----------------
def wetbulb(Tinf, P=P):
    def g(Ts):
        X = min(pv(Ts) / P, 0.999); Y = X * MWf / (X * MWf + (1 - X) * 0.029)
        return Y / (1 - Y) - cpg * (Tinf - Ts) / hfg
    return brentq(g, 300, min(Tinf - 1, 1 / (1 / Tb - np.log(P / 101325) / Bcc) - 0.1))
def Kevap(T0, Tinf, P=P, preheat=True):
    Ts = wetbulb(Tinf, P); Tf = Ts + (Tinf - Ts) / 3          # 1/3 rule
    den = hfg + (cpl * (Ts - T0) if preheat else 0.0)
    BT = cpg * (Tinf - Ts) / max(den, 0.05 * hfg)             # floor = superheat cap
    return 8 * kg(Tf) * np.log(1 + BT) / (rhoL(min(T0, Ts)) * cpg), Ts, BT
for Ti in (T3, 1800.0):
    for p in (P, 2 * P):
        print(f"wet-bulb T_s(Tinf {Ti:.0f} K, {p/1e6:.1f} MPa) = {wetbulb(Ti, p):.0f} K")
TT = np.array([300, 366, 400, 450, 478, 520, 589.0])
rows = []
for T in TT:
    d, vs = smd(T, split=True); K758 = Kevap(T, T3)[0]; Kh, Ts, BT = Kevap(T, 1800.0)
    rows.append(dict(T=T, nu=nu_walther(T), nu_andrade=nu_andrade(T), sigma_mN=1e3 * sigma(T), rhoL=rhoL(T),
                     SMD_um=d * 1e6, visc_share=vs, K758_mm2s=K758 * 1e6, Khot_mm2s=Kh * 1e6, BT_hot=BT,
                     tv758_ms=d**2 / K758 * 1e3, tvhot_ms=d**2 / Kh * 1e3, pv_kPa=pv(T) / 1e3))
tab = pd.DataFrame(rows); print(tab.round(3).to_string(index=False)); out["props"] = tab
# ---------------- (c) fraction of main fuel vaporised within the flame-zone clock ----------------
# Rosin-Rammler mass CDF Q(D) = 1 - exp[-(D/X)^q], SMD = X / Gamma(1 - 1/q); D_crit = sqrt(K tau)
q = 2.5                                          # [Medium, typical airblast 2-4]
# Corrected (rev. 2026-12-17): a drop of initial size D keeps the mass share (1 - K tau/D^2)^(3/2) at time tau (d2 law), so
# f = int_0^inf [1 - max(1 - x/u^2, 0)^(3/2)] dQ(u),  u = D/X,  x = K tau / X^2.  f depends only on z = ln x.
from scipy.integrate import quad
def _F_exact(z, q=q):
    x = np.exp(z); uc = np.sqrt(x); pdf = lambda u: q * u**(q - 1) * np.exp(-u**q)
    tail = quad(lambda u: (1 - (1 - x / u**2) ** 1.5) * pdf(u), uc, np.inf, limit=200)[0]
    return 1 - np.exp(-uc**q) + tail
_zg = np.linspace(-16, 8, 961); _Fg = np.array([_F_exact(z) for z in _zg])
Fspray = lambda z: np.interp(z, _zg, _Fg, left=0.0, right=1.0)            # corrected mass fraction vaporised
Fcount = lambda z: 1 - np.exp(-np.exp(0.5 * z) ** q)                     # superseded: complete drops only
def frac(T, lever, tau, count_only=False):
    d = smd(T) if lever in ("atom", "both") else smd(366.0)
    K = Kevap(T, 1800.0)[0] if lever in ("evap", "both") else Kevap(366.0, 1800.0)[0]
    X = d * gamma(1 - 1 / q); z = np.log(K * tau / X**2)
    return Fcount(z) if count_only else float(Fspray(z))
zc = brentq(lambda z: Fcount(z) - 0.43, -10, 5)
print(f"check: count-only Q = 0.43 at z {zc:.3f}; corrected f at the same clock = {Fspray(zc):.3f} (Codex 0.811)")
Tg = np.linspace(300, 589, 300); xi = 1 / Tg
def shape_metrics(y):
    i366, i450, i589 = (np.abs(Tg - v).argmin() for v in (366, 450, 589))
    F450 = (y[i450] - y[i366]) / (y[i589] - y[i366])
    c = np.polyfit((xi - xi.mean()) / xi.std(), y, 2); lin = np.polyfit(xi, y, 1)
    resid = y - np.polyval(lin, xi)
    return F450, c[0] / (y[i589] - y[i366]), np.abs(resid).max() / (y[i589] - y[i366])
print("\nTargets: F450 (fraction of 366->589 rise done by 450 K) 0.53 (0.48-0.65) [F50]; 1/T-linear gives "
      f"{(1/366-1/450)/(1/366-1/589):.3f}; straight T 0.38")
res = []
for lever in ("atom", "evap", "both"):
    tau_old = brentq(lambda t: frac(366.0, lever, t, True) - 0.43, 1e-8, 1.0)
    for f366 in (0.43, 0.21):   # 0.43 = old anchor (CO/NO, h = 1); 0.21 = floor-corrected upper value (sec. 4 below)
        tau = brentq(lambda t: frac(366.0, lever, t) - f366, 1e-9, 1.0)
        f = np.array([frac(T, lever, tau) for T in Tg]); F450, curv, nonlin = shape_metrics(f)
        i450 = np.abs(Tg - 450).argmin()
        res.append(dict(lever=lever, tau_ms=tau * 1e3, tau_countonly_ms=tau_old * 1e3, f300=f[0], f366=f366, f450=f[i450],
                        f589=f[-1], f366_at_old_tau=frac(366.0, lever, tau_old), F450=F450,
                        quad_in_invT_rel=curv, max_dev_from_1overT_line=nonlin))
# pure-property comparators (response linear in the log of the property)
for name, g in (("ln nu Andrade", np.log(nu_andrade(Tg))), ("ln nu Walther", np.log(nu_walther(Tg))),
                ("ln sigma", np.log(sigma(Tg))), ("ln p_v", np.log(pv(Tg))), ("p_v", pv(Tg)),
                ("ln SMD (both terms)", np.log([smd(T) for T in Tg])),
                ("ln K_hot (preheat)", np.log([Kevap(T, 1800.0)[0] for T in Tg]))):
    F450, curv, nonlin = shape_metrics(-g if name != "p_v" and "K_" not in name and name != "ln p_v" else g)
    res.append(dict(lever=name, F450=F450, quad_in_invT_rel=curv, max_dev_from_1overT_line=nonlin))
res = pd.DataFrame(res); print(res.round(3).to_string(index=False)); out["levers"] = res
# ---------------- pressure and air-velocity sensitivity of the lever (discriminators) ----------------
def dln(fun, T1=366.0, T2=478.0): return (np.log(fun(T2)) - np.log(fun(T1))) / (T2 - T1)
for f366 in (0.43, 0.21):
    t6 = brentq(lambda t: frac(366.0, "both", t) - f366, 1e-9, 1.0); t6o = brentq(lambda t: frac(366.0, "both", t, True) - f366, 1e-9, 1.0)
    print(f"clock for f(366) = {f366}: {t6*1e3:.3f} ms at SMD {smd(366)*1e6:.1f} um, {t6*(25e-6/smd(366))**2*1e3:.2f} ms at 25 um "
          f"[Guess]; count-only (superseded) {t6o*1e3:.3f} / {t6o*(25e-6/smd(366))**2*1e3:.2f} ms")
# fit-based test: EI = day offset + b * Phi(c0 + c1 * g(T)) on the two sweep days, per lever g
from scipy.optimize import least_squares
from scipy.stats import norm
dd = pd.read_csv(ROOT / "data/processed/cases.csv")
mm = (dd.fuel == "Jet A") & dd.p4_pa.between(0.9e6, 1.05e6) & dd.phi_total.between(0.47, 0.51) & (dd.mdot_fuel_main_kg_s > 0) \
    & dd.test_date.isin(["2026-10-15", "2026-10-22"]) & dd.ei_nox_g_kg.notna()
S = dd[mm]; Tf = S.t_fuel_avg_k.values; y = S.ei_nox_g_kg.values; day = (S.test_date == "2026-10-22").values.astype(float)
levers = {"1/T (Andrade mu, ln p_v)": lambda T: -1 / T * 1e3, "ln sigma": lambda T: -np.log(sigma(T)),
          "ln SMD airblast": lambda T: -np.log([smd(t) for t in T]), "ln K_hot preheat": lambda T: np.log([Kevap(t, 1800.0)[0] for t in T]),
          "ln 1/t_v both": lambda T: np.log([Kevap(t, 1800.0)[0] / smd(t)**2 for t in T]), "T linear": lambda T: T / 100}
fits = []
LINKS = {"spray": lambda u: Fspray(u), "probit": lambda u: norm.cdf(u)}   # spray = corrected integral, u = ln(K tau/X^2)
for (lname, F_), (name, g) in [(L, G_) for L in LINKS.items() for G_ in levers.items()]:
    G = g(Tf); Gs = (G - G.mean()) / G.std()
    lin = np.linalg.lstsq(np.c_[np.ones_like(y), day, Gs], y, rcond=None); rl = y - np.c_[np.ones_like(y), day, Gs] @ lin[0]
    best = None
    for c0 in (-2, -1, 0, 1, 2):
        for c1 in (0.3, 1, 3):
            z0 = c0 if lname == "probit" else c0 - 1.0
            r = least_squares(lambda p: p[0] + p[1] * day + p[2] * F_(p[3] + p[4] * Gs) - y, [10, 0, 10, z0, c1])
            if best is None or r.cost < best.cost: best = r
    n = len(y); rss = 2 * best.cost; k = 6
    aicc = n * np.log(rss / n) + 2 * k + 2 * k * (k + 1) / (n - k - 1)
    aicl = n * np.log((rl**2).sum() / n) + 2 * 4 + 2 * 4 * 5 / (n - 5)
    G2 = (g(np.array([366.0, 589.0])) - G.mean()) / G.std(); fr = F_(best.x[3] + best.x[4] * G2)
    fits.append(dict(link=lname, lever=name, rms_lin=np.sqrt((rl**2).mean()), aicc_lin=aicl, rms_cdf=np.sqrt(rss / n), aicc_cdf=aicc,
                     f366=fr[0], f589=fr[1], b_gkg=best.x[2]))
fits = pd.DataFrame(fits); print(fits.round(3).to_string(index=False)); out["fits"] = fits
fits.to_csv(Path(__file__).with_name("quorumA_spray_fits.csv"), index=False)
s_lev = {}
for p in (P, 2 * P):
    rA = p / (287 * T3)
    s_atom = 2 * dln(lambda T: smd(T, rhoA=rA)); s_evap = -dln(lambda T: Kevap(T, 1800.0, p)[0])
    print(f"P {p/1e6:.0f} MPa: d ln t_v/dT atomisation {s_atom*100:+.3f} %/K, evaporation {s_evap*100:+.3f} %/K; "
          f"SMD(366) {smd(366, rhoA=rA)*1e6:.1f} um, viscous share {smd(366, rhoA=rA, split=True)[1]:.2f}")
    if p == P: s_lev = {"atomisation": s_atom, "evaporation": s_evap, "both": s_atom + s_evap}
e = np.log(smd(366.0, UA=1.1 * UA) / smd(366.0)) / np.log(1.1)
s_visc = 2 * dln(lambda T: smd(T, visc=nu_andrade)) - 2 * dln(lambda T: smd(T, visc=lambda t: nu_andrade(366.0) + 0 * t))
s_lev["viscous term only"] = s_visc
eU = -1.0 - 2 * e     # d ln(tau/t_v)/d ln U_A with tau ~ 1/U_A, t_v ~ SMD^2, K fixed (corrected, rev. 2026-12-17)
print(f"d ln SMD / d ln U_A at 366 K = {e:.2f}; d ln(tau/t_v)/d ln U_A = {eU:.2f} (residence penalty included)")
for k_, s_ in s_lev.items():
    print(f"R1 {k_:18s}: |d ln t_v/dT| {abs(s_)*100:.2f} %/K -> R = (dNOx/dT)/(dNOx/d ln U_A) = {abs(s_)/eU*100:.2f} %/K; "
          f"+10 % U_A = {np.log(1.1)*eU/abs(s_):.0f} K of heating (superseded, no residence penalty: {np.log(1.1)*(-2*e)/abs(s_):.0f} K)")
# ---------------- (d) thermal consequence: Zeldovich initial rate, equilibrium O ----------------
gas = ct.Solution(str(ROOT / "mechanisms/A2NOx_skeletal.yaml"))
k1 = lambda T: 1.8e14 * np.exp(-38370 / T) * 1e-3   # N2+O->NO+N, m3/kmol/s [unverified, Hanson & Salimian 1984 via Turns]
def zone(phi, T0=T3, tau=2e-3):
    gas.set_equivalence_ratio(phi, "POSF10325", "O2:1, N2:3.76"); gas.TP = T0, P
    Y_f = gas["POSF10325"].Y[0]; gas.equilibrate("HP"); Tad = gas.T
    cO, cN2 = gas.concentrations[gas.species_index("O")], gas.concentrations[gas.species_index("N2")]
    dNO = 2 * k1(Tad) * cO * cN2 * tau                    # kmol/m3 formed in tau (initial-rate, no reverse)
    EI = dNO * 46.0 / (gas.density * Y_f) * 1e3          # g NO2-equiv per kg fuel
    return Tad, EI, gas["CO"].X[0]
for phi in (0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.00):
    Tad, EI1, xco = zone(phi, tau=1e-3); EI5 = zone(phi, tau=5e-3)[1]
    print(f"phi {phi:.2f}: T_ad {Tad:.0f} K, Zeldovich EI_NO2-equiv 1 ms {EI1:7.2f}, 5 ms {EI5:7.2f} g/kg, X_CO,eq {xco:.4f}")
dEI = 6.7; Etot = 0.0142 + 0.00603                      # rise 366->589 K, mid of 6.4-7.0 g/kg (F52); fuel flows
for phi_hot, tau in ((1.0, 1e-3), (0.8, 1e-3), (0.6, 3e-3)):
    gain = zone(phi_hot, tau=tau)[1] - zone(0.40, tau=5e-3)[1]
    print(f"needed delta f (main fuel) if the shifted fuel burns at phi {phi_hot} for {tau*1e3:.0f} ms instead of "
          f"phi 0.4: {dEI * Etot / (0.0142 * gain):.3f}; if the pilot carries 15-25 % of the rise (F59(1)): "
          f"{0.75 * dEI * Etot / (0.0142 * gain):.3f}-{0.85 * dEI * Etot / (0.0142 * gain):.3f}")
# ---------------- one-variable consistency: CO ~ (1-f), NO_hot ~ f ----------------
# d ln CO / d ln NOx = -[f/(1-f)] / h, h = share of NOx carried by hot main fuel
for h in (1.0, 0.7, 0.5):
    for r in (-0.7, -1.0):
        print(f"h {h}: d lnCO/d lnNOx {r} -> f = {(-r*h)/(1-r*h):.2f}")
# with a floor: N = a + b f, h = b f / N = 1 - (pilot NO share); pilot share 0.63-0.85 (F60 increment / F28 level)
for psh in (0.0, 0.63, 0.85):
    h = 1 - psh
    for r in (-0.73, -0.7, -1.0):
        print(f"floor {psh:.2f} (h {h:.2f}), e0 0: elasticity {r} -> f = {(-r*h)/(1-r*h):.3f}")
    Qc = np.exp(-0.0021 * 223)
    for Rn in (1.44, 1.48):
        rr_ = 1 + (Rn - 1) / h; f1_ = (1 - Qc) / (rr_ - Qc)
        print(f"  endpoints R {Rn}, Q {Qc:.3f}, floor share {psh:.2f} at 366 K: f_cold {f1_:.3f}, f_hot {rr_*f1_:.3f}, "
              f"delta f {(rr_-1)*f1_:.3f}")
f1, f2 = 0.43, 0.64
print(f"two-point (h=1): NOx ratio f2/f1 {f2/f1:.2f} (meas 1.45-1.48), CO ratio {(1-f2)/(1-f1):.2f} "
      f"(meas exp(-0.0021*223) = {np.exp(-0.0021*223):.2f}), NO2/NOx ratio pred {(1-f2)/(1-f1):.2f} (meas 0.066/0.095 = 0.69)")
# ---------------- existing-data check: ln(NO2/NOx) vs ln CO within day (sweep days) ----------------
d = pd.read_csv(ROOT / "data/processed/cases.csv")
m = (d.fuel == "Jet A") & d.p4_pa.between(0.9e6, 1.05e6) & d.phi_total.between(0.47, 0.51) & (d.mdot_fuel_main_kg_s > 0) \
    & d.test_date.isin(["2026-10-15", "2026-10-22"]) & (d.ei_co_g_kg > 0) & (d.ei_no2_g_kg > 0)
s = d[m].copy(); s["lr"] = np.log(s.ei_no2_g_kg / s.ei_nox_g_kg); s["lco"] = np.log(s.ei_co_g_kg); s["lnox"] = np.log(s.ei_nox_g_kg)
for c in ("lr", "lco", "lnox", "t_fuel_avg_k"): s[c + "_w"] = s[c] - s.groupby("test_date")[c].transform("mean")
b = np.polyfit(s.lco_w, s.lr_w, 1)[0]; rr = np.corrcoef(s.lco_w, s.lr_w)[0, 1]
bn = np.polyfit(s.lnox_w, s.lco_w, 1)[0]
print(f"sweep days n {len(s)}: within-day d ln(NO2/NOx)/d ln CO = {b:.2f} (r {rr:.2f}); predicted 1.0; "
      f"d lnCO/d lnNOx = {bn:.2f}")
out["levers"].to_csv(Path(__file__).with_name("quorumA_spray_levers.csv"), index=False)
out["props"].to_csv(Path(__file__).with_name("quorumA_spray_props.csv"), index=False)
# ---------------- joint NOx + CO fit with ONE burning fraction f(T) = Phi(c0 + c1 g(T)) ----------------
# NOx = a_d + b f ;  ln CO = c_d + ln(1 - f + e0)  (e0 >= 0: CO not carried by the late fraction)
S2 = S[S.ei_co_g_kg > 0]; Tf2 = S2.t_fuel_avg_k.values; y2 = S2.ei_nox_g_kg.values; lc = np.log(S2.ei_co_g_kg.values)
dy2 = (S2.test_date == "2026-10-22").values.astype(float)
sN, sC = 0.16, np.std(lc - np.polyval(np.polyfit(Tf2, lc, 2), Tf2))   # residual scales [computed]
print(f"\njoint fit n {len(y2)}; sigma_NOx {sN} g/kg, sigma_lnCO {sC:.3f}")
jr = []
for name, g in levers.items():
    G = g(Tf2); Gs = (G - G.mean()) / G.std(); best = None
    def res_(p):
        f = Fspray(p[5] + p[6] * Gs)     # corrected spray link (was probit)
        return np.r_[(p[0] + p[1] * dy2 + p[2] * f - y2) / sN, (p[3] + p[4] * dy2 + np.log(1 - f + np.exp(p[7])) - lc) / sC]
    for c0 in (-1.5, -0.5, 0.5, 1.5):
        for c1 in (0.3, 1.0, 3.0):
            for le in (-4, -1, 1):
                r = least_squares(res_, [10, 0, 15, 0, 0, c0 - 1.0, c1, le])
                if best is None or r.cost < best.cost: best = r
    G2 = (g(np.array([366.0, 478.0, 589.0])) - G.mean()) / G.std(); f3 = Fspray(best.x[5] + best.x[6] * G2)
    rr = best.fun; nN = len(y2)
    jr.append(dict(lever=name, chi2=2 * best.cost, rms_NOx=np.sqrt(np.mean((rr[:nN] * sN)**2)),
                   rms_lnCO=np.sqrt(np.mean((rr[nN:] * sC)**2)), f366=f3[0], f478=f3[1], f589=f3[2], e0=np.exp(best.x[7])))
jr = pd.DataFrame(jr); print(jr.round(3).to_string(index=False)); jr.to_csv(Path(__file__).with_name("quorumA_spray_jointfit.csv"), index=False)
