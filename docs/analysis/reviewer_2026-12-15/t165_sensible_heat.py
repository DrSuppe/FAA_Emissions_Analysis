"""T165: sensible-enthalpy bound on the fuel-temperature NOx response (paper appendix numbers).

Reproduces every number in docs/paper_draft/addition/sensible_heat_appendix.md.
Run:  .venv/bin/python docs/analysis/reviewer_2026-12-15/t165_sensible_heat.py
Writes t165_results.json next to this file. Cantera is used for TP/HP equilibrium only (no reactor network).

Steps (appendix numbering):
 (1) enthalpy balance  dh_mix = f cp (T_hot - T_cold) / (1 + f),  f = phi FAR_st          [Verified: arithmetic]
 (2) HP equilibrium flame temperature, cold vs hot fuel, gri30.yaml thermo (GRI-Mech 3.0) [Verified: computed]
 (3) thermal-NO sensitivity  d ln w / dT,  w = 2 k1 [O]_eq [N2],
     k1 = 3.0e-10 exp(-38400/T) cm3 molecule-1 s-1 (Baulch et al. 2005, O + N2 -> NO + N)  [Verified: citations_2026-12-15.md]
     analytic: E/R/T^2 + dH_diss/(2 R T^2) - 2/T + (1/2) d ln x_O2/dT
     (ideal gas at fixed p: [i] = x_i p/(R T); [O]_eq = (Kp x_O2 p p0)^(1/2)/(R T); van 't Hoff for Kp of O2 = 2 O;
      the last term is the change of the equilibrium O2 mole fraction with T, large only near stoichiometric)
 (4) predicted ratio w_hot/w_cold vs measured Jet A ratio (day-FE linear and two-segment, 2026-10-22 alone),
     measured values recomputed with the t115 functions on the same matched-phi case set.
Inputs: Jet A H/C 1.89 and net heat 43.243 MJ/kg from the paper's Table tab:fuels (main.tex). The t115 run used the
legacy H/C 1.900 and 43.18 MJ/kg; both are computed here to show the difference.
cp of liquid Jet A 2.0-2.6 kJ/kg K [Medium: typical kerosene values, no source in the repo].
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import cantera as ct

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))

AIR = {"O2": 0.2095, "N2": 0.7808, "AR": 0.0093}
P4, T3 = 1.0e6, 758.0
MC, MH = 12.011, 1.008
E_R = 38400.0       # K, Baulch et al. 2005 activation temperature
A_K1 = 3.0e-10 * 6.02214076e23 * 1e-6   # cm3/molecule/s -> m3/kmol/s (=1.81e11); cancels in every ratio
CPS = (2.0e3, 2.6e3)
INTERVALS = ((300.0, 480.0), (366.0, 589.0))
gas = ct.Solution("gri30.yaml")


def setup(hc, lhv):
    m_unit = MC + hc * MH
    gas.TPX = 298.15, ct.one_atm, "CO2:1"; h_co2 = gas.enthalpy_mole
    gas.TPX = 298.15, ct.one_atm, "H2O:1"; h_h2o = gas.enthalpy_mole
    h_f298 = lhv + (h_co2 + hc / 2 * h_h2o) / m_unit          # liquid fuel enthalpy, J/kg, from LHV
    gas.TPX = T3, P4, AIR
    h_air, mw_air, cp_air = gas.enthalpy_mass, gas.mean_molecular_weight, gas.cp_mass
    far_st = m_unit / ((1 + hc / 4) / AIR["O2"] * mw_air)
    return dict(hc=hc, lhv=lhv, m_unit=m_unit, h_f298=h_f298, h_air=h_air, mw_air=mw_air, far_st=far_st)


def elements(s, phi):
    f = phi * s["far_st"]
    n_unit, n_air = f / s["m_unit"], 1 / s["mw_air"]
    return f, {"C": n_unit, "H": s["hc"] * n_unit, **{k: v * n_air for k, v in AIR.items()}}


def rate(T):
    """w = 2 k1 [O][N2] at the current gas state, kmol/m3/s."""
    c = gas.concentrations
    return 2 * A_K1 * np.exp(-E_R / T) * c[gas.species_index("O")] * c[gas.species_index("N2")]


def flame(s, phi, tf, cp):
    f, X = elements(s, phi)
    h = (s["h_air"] + f * (s["h_f298"] + cp * (tf - 298.15))) / (1 + f)
    gas.TPX = 2000.0, P4, X
    gas.equilibrate("TP")
    gas.HP = h, P4
    gas.equilibrate("HP")
    return gas.T, rate(gas.T), gas.cp_mass


def sens_fd(s, phi, T, dT=5.0):
    """d ln w/dT along TP-equilibrium states at fixed phi and p (central difference)."""
    _, X = elements(s, phi)
    out, lx = [], []
    for t in (T - dT, T + dT):
        gas.TPX = t, P4, X
        gas.equilibrate("TP")
        out.append(np.log(rate(t)))
        lx.append(np.log(gas["O2"].X[0]))
    gas.TPX = T, P4, X
    gas.equilibrate("TP")
    xo2 = gas["O2"].X[0]
    return (out[1] - out[0]) / (2 * dT), float(xo2), 0.5 * (lx[1] - lx[0]) / (2 * dT)


def sens_analytic(T):
    """E/R/T^2 + dH_diss/(2 R T^2) - 2/T (frozen mole fractions); dH_diss = 2 h_O - h_O2 at T (gri30 thermo)."""
    gas.TPX = T, P4, "O:1"; hO = gas.enthalpy_mole
    gas.TPX = T, P4, "O2:1"; hO2 = gas.enthalpy_mole
    dH = 2 * hO - hO2                                      # J/kmol
    t_o = dH / (2 * ct.gas_constant)                        # K, effective activation of [O]_eq
    return E_R / T**2, t_o / T**2, -2.0 / T, (E_R + t_o) / T**2 - 2.0 / T, t_o


def measured():
    """Jet A measured NOx ratios, same definitions as t115 main() (matched phi, day fixed effects)."""
    import t115_superheat as t
    d = t.load()
    sj = d[d.fuel == "Jet A"]
    T, y, days = sj.t_fuel_avg_k.to_numpy(float), sj.ei_nox_g_kg.to_numpy(float), sj.test_date.to_numpy()
    D = t.day_dummies(days)
    b, _ = t.ols(np.column_stack([D, T]), y)
    ref = float(np.mean(D @ b[:-1]))
    lin = lambda x: ref + b[-1] * x
    H = t.fit_hinge(T, y, days, True, t.GRID)
    bh, _ = t.ols(np.column_stack([D, np.minimum(T - H["tb"], 0), np.maximum(T - H["tb"], 0)]), y)
    rh = float(np.mean(D @ bh[:-2]))
    hin = lambda x: rh + bh[-2] * min(x - H["tb"], 0) + bh[-1] * max(x - H["tb"], 0)
    s22 = sj[sj.test_date == "2026-10-22"]
    p = np.polyfit(s22.t_fuel_avg_k, s22.ei_nox_g_kg, 1)
    m = {}
    for a, c in INTERVALS:
        k = f"{a:.0f}-{c:.0f}"
        m[k] = dict(linear=lin(c) / lin(a), two_segment=hin(c) / hin(a),
                    day_2026_10_22=float(np.polyval(p, c) / np.polyval(p, a)))
    return dict(n=len(sj), n_days=int(len(np.unique(days))), break_K=H["tb"], ratios=m)


def run(hc, lhv):
    s = setup(hc, lhv)
    res = dict(inputs=dict(hc=hc, lhv_MJkg=lhv / 1e6, far_st=s["far_st"], h_f298_MJkg=s["h_f298"] / 1e6), cases=[])
    for phi in (1.0, 0.5):
        f = phi * s["far_st"]
        for a, c in INTERVALS:
            for cp in CPS:
                Tc, wc, cpc = flame(s, phi, a, cp)
                Th, wh, _ = flame(s, phi, c, cp)
                dh_fuel = cp * (c - a)
                dh_mix = f * dh_fuel / (1 + f)
                gas.TPX = Tc, P4, gas.X  # frozen cp of the cold-fuel products
                res["cases"].append(dict(
                    phi=phi, interval=f"{a:.0f}-{c:.0f}", cp=cp, f=f,
                    dh_fuel_kJkg=dh_fuel / 1e3, dh_mix_kJkg=dh_mix / 1e3,
                    T_ad_cold=Tc, T_ad_hot=Th, dT_ad=Th - Tc,
                    dT_frozen=dh_mix / flame_frozen_cp(s, phi, a, cp),
                    ratio_w=wh / wc, ratio_k1_only=float(np.exp(E_R * (Th - Tc) / (Tc * Th)))))
    return res, s


def flame_frozen_cp(s, phi, tf, cp):
    flame(s, phi, tf, cp)
    return gas.cp_mass   # frozen (composition-fixed) cp of the equilibrium products, J/kg/K


def main():
    res = {}
    res["paper"], s = run(1.89, 43.243e6)
    res["t115_legacy"], _ = run(1.900, 43.18e6)
    sens = {}
    for phi, Ts in ((1.0, (2400.0, 2500.0)), (0.5, (1860.0,))):
        for T in Ts:
            fd, xo2, o2t = sens_fd(s, phi, T)
            ek, eo, ec, tot, t_o = sens_analytic(T)
            sens[f"phi{phi}|{T:.0f}K"] = dict(fd=fd, analytic_frozen_x=tot, analytic_with_xO2=tot + o2t,
                                              k1_term=ek, O_term=eo, conc_term=ec, xO2_term=o2t,
                                              T_O_eff=t_o, x_O2_eq=xo2)
    res["sensitivity_per_K"] = sens
    # assumption check: liquid cp rising to ~3.0 kJ/kg K near 550 K [unverified], stoichiometric, 366-589 K
    Tc, wc, _ = flame(s, 1.0, 366.0, 3.0e3)
    Th, wh, _ = flame(s, 1.0, 589.0, 3.0e3)
    res["cp3000_phi1_366_589"] = dict(dT_ad=Th - Tc, ratio_w=wh / wc)
    res["measured_jetA"] = measured()
    # explained fraction: (predicted % rise) / (measured % rise), and in log terms
    fr = {}
    for iv in ("300-480", "366-589"):
        pr = [c["ratio_w"] for c in res["paper"]["cases"] if c["phi"] == 1.0 and c["interval"] == iv]
        ms = res["measured_jetA"]["ratios"][iv]
        mvals = [ms["linear"], ms["two_segment"], ms["day_2026_10_22"]]
        fr[iv] = dict(pred_pct=[100 * (min(pr) - 1), 100 * (max(pr) - 1)],
                      meas_pct=[100 * (min(mvals) - 1), 100 * (max(mvals) - 1)],
                      frac_pct_min=(min(pr) - 1) / (max(mvals) - 1), frac_pct_max=(max(pr) - 1) / (min(mvals) - 1),
                      frac_log_min=np.log(min(pr)) / np.log(max(mvals)), frac_log_max=np.log(max(pr)) / np.log(min(mvals)))
    res["explained_fraction"] = fr
    (OUT / "t165_results.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
