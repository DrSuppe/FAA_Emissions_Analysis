# T170: does a viscosity or atomisation variable straighten EI_NOx(T_fuel)?

Verdict: partly, and not in a way that separates viscosity from volatility. Linear or quadratic in nu, nu^0.25, nu^0.4 or in a Walther ln nu all stay strongly curved (quadratic term |t| 8 to 47). The concavity disappears only in x = 1/T (an Andrade form, ln nu = A + B/T), and there it vanishes on 10-22 (p 0.50), on both sweep days pooled (p 0.97) and on the full set (p 0.15), but not on 10-15 alone (p 0.005). That same x = 1/T is also ln p_v of a Clausius-Clapeyron vapour pressure, so a log-vapour-pressure reading fits identically; only a response linear in p_v itself curves the wrong way (as expected). Files: `t170_viscosity_collapse.py`, `t170_output.txt`, `t170_transform_fits.csv`, `t170_viscosity_sensitivity.csv`, `t170_viscosity_collapse.png`.

## Set and viscosity input
Same set as t169 (Jet A, pilot_and_main, 1 MPa, phi_metered 0.47-0.51, x from t_fuel_avg_k; n = 27, 34, 61 pooled, 89 full set), day offsets as dummies, AICc as in t169 (k counts offsets and sigma, here no nonlinear parameter).
Viscosity: no high-temperature Jet A correlation is recorded in docs/literature or docs/data (grep: only own certificates, 5.0-5.9 mm2/s at -20 C for the Jet A lots [Verified, fuel_folder_inventory.md], plus a mislabelled HEFA table). So I built a Walther/ASTM D341 form, log10 log10(nu+0.7) = A - B log10 T, through nu(-20 C) = 5.5 (own certificates) and nu(40 C) = 1.3 mm2/s [unverified: recalled typical Jet A value; CRC Report 635 (2004) or the Edwards POSF 4658 Jet A viscosity data would verify it and replace this whole curve]. This gives nu = 1.62 (300 K), 0.82 (350), 0.56 (400), 0.44 (450), 0.39 (500), 0.36 mm2/s (550). Sensitivity with nu(40 C) = 1.1 and 1.5 is in `t170_viscosity_sensitivity.csv`; the conclusions below do not change. Above about 450 K the fuel is at or above its atmospheric boiling range (T10 about 180 C = 453 K, own certificate), so the liquid-viscosity values there are an extrapolation, and the flat tail of Walther (floor from the +0.7) is itself an assumption [Medium]. The Andrade row (1/T) does not depend on the anchors at all: any two-point Andrade ln nu is linear in 1/T, so that result is anchor-free.

## Table (RMS g/kg; AICc; quad t = t-statistic of the quadratic term after standardising x; p two-sided)
| x | set | RMS lin | AICc lin | RMS quad | AICc quad | quad t (p) |
|---|---|---|---|---|---|---|
| T (t169 quad) | 10-15 | 0.399 | -42.6 | 0.161 | -88.8 | -11.1 (6e-11) |
| | 10-22 | 0.571 | -31.4 | 0.100 | -146.9 | -31.2 (6e-25) |
| | both | 0.636 | -46.5 | 0.162 | -210.8 | -28.6 (2e-35) |
| | full | 0.919 | 10.5 | 0.549 | -78.7 | -11.9 (4e-19) |
| ln nu (Walther) | 10-15 | 0.557 | -24.5 | 0.168 | -86.5 | +15.5 |
| | 10-22 | 0.629 | -24.7 | 0.074 | -167.9 | +47.1 |
| | both | 0.612 | -51.1 | 0.169 | -206.1 | +26.4 |
| | full | 0.759 | -23.8 | 0.551 | -77.9 | +8.4 |
| nu | 10-15 | 0.986 | 6.3 | 0.230 | -69.6 | +20.4 |
| | 10-22 | 1.266 | 22.9 | 0.335 | -65.1 | +20.3 |
| | both | 1.189 | 29.8 | 0.348 | -117.8 | +24.7 |
| | full | 1.234 | 62.9 | 0.621 | -56.6 | +15.2 |
| nu^0.25 | 10-15 | 0.678 | -13.9 | 0.176 | -83.9 | +18.2 |
| | 10-22 | 0.796 | -8.7 | 0.111 | -140.0 | +39.5 |
| | both | 0.768 | -23.4 | 0.189 | -192.4 | +29.8 |
| | full | 0.875 | 1.6 | 0.552 | -77.7 | +10.9 |
| nu^0.4 | both | 0.859 | -9.8 | 0.209 | -180.0 | +30.1 |
| 1/T (Andrade ln nu, also ln p_v) | 10-15 | 0.194 | -81.6 | 0.163 | -88.0 | +3.1 (0.005) |
| | 10-22 | 0.162 | -117.0 | 0.161 | -114.9 | +0.7 (0.50) |
| | both | 0.205 | -184.9 | 0.205 | -182.6 | +0.03 (0.97) |
| | full | 0.594 | -67.4 | 0.586 | -67.2 | -1.5 (0.15) |
| p_v = exp(-B/T), B = 3000 | both | 1.850 | 83.8 | 1.041 | 16.0 | -11.1 |
| p_v, B = 5100 [unverified] | both | 2.423 | 116.7 | 1.750 | 79.3 | -7.2 |
| p_v, B = 7000 | both | 2.681 | 129.0 | 2.110 | 102.2 | -5.9 |

[Verified: `t170_transform_fits.csv`; all rows computed by the script, seed-free OLS.] The T quadratic reproduces the t169 numbers.

## Reading
1. Concavity vs transform. In every viscosity-type variable the quadratic term stays huge, with the opposite sign to the T case (the curvature is merely transferred, because nu(T) is itself strongly convex and flat above about 450 K, so y(nu) hooks). The best nu-type transform on linear fits is ln nu with RMS 0.61 vs 0.64 for T on the pooled sweep days, i.e. almost no gain, and nu or nu^0.25-0.4 (Lefebvre SMD range) are worse than T. So the shape does not collapse onto a viscosity or SMD proxy built from this Walther curve. [High for the statement about this curve; Medium that a better-sourced viscosity would behave the same, since the sensitivity to nu(40 C) was small.]
2. Where concavity does vanish: x = 1/T. Linear in 1/T has RMS 0.16 (10-22), 0.20 (pooled), 0.59 (full), against quadratic-in-T 0.10, 0.16, 0.55; the quadratic term in 1/T is insignificant on three of four sets. AICc still prefers quadratic-in-T by 26 (pooled) and 30 (10-22) points, so 1/T is not a complete description, it just removes the visible bend. So the data are close to y = a + b/T, a one-parameter-shape Arrhenius form. [High: computed.]
3. Vapour pressure. Linear in p_v = exp(-B/T) is rejected at every B tried (RMS 1.0 to 2.7, AICc >= 16 vs -185 for 1/T), and curves the wrong way, as the question predicted (p_v accelerates with T). But ln p_v = -B/T is exactly the 1/T variable, so a response proportional to ln p_v is equally supported. The same holds for viscosity: only Andrade ln nu, not Walther ln nu or nu. [High]
4. Discrimination. The shape alone does not separate an atomisation (viscosity) reading from a volatility reading. What it excludes is a response linear in nu, SMD (nu^0.25 to 0.4) or p_v; what it allows is any log-Arrhenius dependence, which viscosity (Andrade), vapour pressure (log) and chemical rate laws all share. The distinction would need a variable that moves nu and p_v differently (a fuel with different volatility at the same nu, or a pressure-drop/Weber-number change at constant T). [High on the logic, Medium on the data]

## Text for the paper
The fuel-temperature response of EI_NOx is steep at 300-350 K and flattens above about 400-450 K. We tested whether this shape collapses onto a liquid-viscosity or Sauter-mean-diameter proxy. With a Jet A viscosity curve fitted through our certificate value at -20 C and a typical 40 C value, EI_NOx remains strongly curved when plotted against viscosity, its logarithm or viscosity to the power 0.25 to 0.4, and no proxy fits better than fuel temperature itself. The curvature vanishes only against 1/T, which is the Andrade form of the viscosity and equally the form of the logarithm of the vapour pressure, so the shape cannot tell an atomisation effect from a volatility effect. A response linear in vapour pressure curves the opposite way and is rejected. Resolving the mechanism needs measurements that vary viscosity and volatility independently.
