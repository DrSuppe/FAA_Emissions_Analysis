# T165: sensible-enthalpy appendix (answers Codex round 7, item 4)

Insertion passages for docs/paper_ideal/main.tex (anchors checked against the version of 2026-12-15). Each block: ANCHOR
(exact existing text, on one line), ACTION, TEXT (LaTeX-ready), then `% src:` lines the integrator keeps as comments.
Every number comes from `docs/analysis/reviewer_2026-12-15/t165_sensible_heat.py` -> `t165_results.json` (key `paper`
unless noted). Inputs are the paper's Table tab:fuels (Jet A H/C 1.89, net heat 43.243 MJ/kg). The earlier t115 run used
the legacy 1.900 / 43.18 MJ/kg; the script runs both (key `t115_legacy`) and no number moves by more than rounding.

Notes for the integrator (not paper text):
- The appendix is 17 non-comment LaTeX lines (long paragraph lines), about a column of print.
- Sec. 5 keeps its numbers unchanged. Only one pointer sentence is added (Block 2).
- The Baulch rate (3.0e-10 exp(-38400/T) cm3/molecule/s) is [Verified] in docs/literature/citations_2026-12-15.md. The
  Zeldovich 1946 volume/pages are still [unverified] there; the bib entry must be checked before submission.
- cp of liquid Jet A 2.0-2.6 kJ/kg K has no source in the repo [Medium]. A sourced value (e.g. CRC Handbook of Aviation
  Fuel Properties) would firm it up; T165 did not search for one.

---

## Block 1 (new appendix, after the pressure-exponent appendix)

ANCHOR: `this, an exponent measured at 366~K, is stated in Sec.~\ref{sec:results_pressure}.`
ACTION: insert after (before `\end{document}`)
TEXT:

```latex
\section{Sensible-Enthalpy Bound on the Fuel-Temperature NO\textsubscript{x} Response}
\label{app:sensible}
% src: docs/analysis/reviewer_2026-12-15/t165_sensible_heat.py, t165_results.json; all arithmetic [Verified: computed]
This appendix derives the estimate quoted in Sec.~\ref{sec:results_model}. Heating the liquid fuel from $T_{f,1}$ to $T_{f,2}$ adds $c_{p,l}(T_{f,2}-T_{f,1})$ per kg of fuel. Per kg of mixture at fuel-air ratio $f=\phi\,FAR_{st}$ ($FAR_{st}=0.0684$ for Jet~A) this is
\begin{equation}
\Delta h_m = \frac{f\,c_{p,l}\,(T_{f,2}-T_{f,1})}{1+f}.
\label{eq:dhmix}
\end{equation}
% cp,l = 2.0-2.6 kJ/kg/K: typical liquid kerosene values, no source in the repo [Medium]
With $c_{p,l}$ = 2.0 to 2.6~kJ\,kg$^{-1}$\,K$^{-1}$, the fuel gains 0.36 to 0.47~MJ/kg from 300 to 480~K and 0.45 to 0.58~MJ/kg from 366 to 589~K. At $\phi=1$ that is 23 to 30 and 28 to 37~kJ per kg of mixture, and at $\phi=0.5$ about half.

The flame temperature follows from an adiabatic, constant-pressure equilibrium calculation (Cantera, GRI-Mech~3.0 thermochemistry) at 1~MPa with air at 758~K. The fuel enters as its C and H atoms, with the liquid enthalpy fixed by the net heat of combustion. At $\phi=1$, $T_\mathrm{ad}$ = 2547 to 2552~K rises by 10 to 13~K (300 to 480~K) and 12 to 16~K (366 to 589~K). Without dissociation, $\Delta h_m/c_p$ would give 16 to 26~K. Dissociation takes up about 40~\% of the added heat. At $\phi=0.5$ ($T_\mathrm{ad}\approx1862$~K) the rise is 9 to 11 and 11 to 14~K, close to the frozen value.
% frozen dT = dh_mix / cp(products, composition fixed): 15.9-20.6 K (300-480) and 19.7-25.6 K (366-589) at phi 1 [Verified: computed]

Thermal NO forms at the rate $w=2k_1[\mathrm{O}][\mathrm{N_2}]$ with $k_1=3.0\times10^{-10}\exp(-T_a/T)$~cm$^3$\,molecule$^{-1}$\,s$^{-1}$, $T_a$ = 38,400~K~\cite{zeldovich1946acta, lavoie1970cst, baulch2005jpcrd}. With O atoms in equilibrium with O$_2$ ($\mathrm{O_2}\rightleftharpoons2\mathrm{O}$, dissociation enthalpy $\Delta H_d$) and ideal-gas concentrations $[i]=x_ip/(R_uT)$ at fixed $p$, the van~'t~Hoff relation gives
\begin{equation}
\frac{d\ln w}{dT} = \frac{T_a + \Delta H_d/(2R_u)}{T^2} - \frac{2}{T} + \frac{1}{2}\frac{d\ln x_\mathrm{O_2}}{dT}.
\label{eq:dlnw}
\end{equation}
% Delta H_d/(2 R_u) = 30,800 K from gri30 thermo at 2400-2500 K [Verified: computed]
Here $\Delta H_d/(2R_u)\approx$ 30,800~K, so the O atoms almost double the activation temperature. The last term is the rise of equilibrium O$_2$ with temperature, which matters only near stoichiometric. Equation~(\ref{eq:dlnw}) gives 0.0129 and 0.0118~K$^{-1}$ at 2400 and 2500~K for $\phi=1$, and 0.0189~K$^{-1}$ at 1860~K for $\phi=0.5$, within 0.3~\% of a direct numerical derivative of the equilibrium rate.
% analytic vs central difference: 0.012916/0.012880, 0.011814/0.011767, 0.018860/0.018852 [Verified: computed]

Integrating the rate between the two flame states, a stoichiometric flame forms 12 to 16~\% more thermal NO from 300 to 480~K and 15 to 19~\% more from 366 to 589~K. The measured Jet~A NO\textsubscript{x} rises by 65 to 87~\% and 48 to 69~\% (day-adjusted linear and two-segment fits, and the single day with the widest span). The ratio of the percentage rises is 0.14 to 0.24 and 0.21 to 0.40, and in logarithms 0.18 to 0.29 and 0.26 to 0.45.
% measured: t115 functions on the same matched-phi set, 92 cases, 12 days; break 449 K [Verified: computed]

Four assumptions set the size of this bound. A higher $c_{p,l}$ near 550~K, up to 3.0~kJ\,kg$^{-1}$\,K$^{-1}$, would raise the 366 to 589~K prediction to 23~\%. The fuel stays a subcooled liquid at 1~MPa, so the heat of vaporisation is paid at both temperatures and drops out. Super-equilibrium O atoms in the flame front raise the NO level but are less sensitive to temperature than the equilibrium O atoms used here, so equilibrium is the steeper case. Residence time and the volume of hot gas are set by the air flow, which does not change, so they cancel in the ratio. Finally, the bound applies the flame's sensitivity to all of the exhaust NO. In the network about 85~\% of it forms in the pilot zone, conditional on the flow-field inputs, and the pilot fuel is heated together with the main fuel, so the added heat does reach the zone that forms most NO. A lean flame is more sensitive (22 to 29~\% at $\phi=0.5$ over 366 to 589~K), but it still stays below the smallest measured rise and forms little thermal NO to begin with.
% cp 3.0 case: dT_ad 18.2 K, ratio 1.225 (key cp3000_phi1_366_589); cp rise to ~3.0 near 550 K is [unverified] recall
% subcooled: t115_superheat.md sec. 2, bulk below T_sat,50 at p4; only light ends near saturation at 589 K [Medium: D86 proxy for bubble point]
% super-equilibrium O less T-sensitive than equilibrium O [Medium: reasoned, O from chain branching has lower effective activation; no source checked]
% residence time cancels: air flow fixed, density change of 0.6 % from a 16 K rise [High]
% 85 % pilot share: Sec. results_model, network-conditional [as in paper]; circuits move together: t115 sec. 3 (within-day r 0.94-0.98) [Verified: computed]
% lean: phi 0.5 ratio 1.22-1.29 (366-589), 1.18-1.23 (300-480) [Verified: computed]; "little thermal NO" at 1860 K [Medium]
```

---

## Block 2 (pointer in Sec. 5, where the fifth-to-two-fifths claim is made)

ANCHOR: `So over 366 to 589~K the fuel's sensible heat accounts for a fifth to two fifths of the effect, and the rest has to come from where and how the fuel burns.`
ACTION: insert after
TEXT:

```latex
Appendix~\ref{app:sensible} derives these numbers and states the assumptions behind them.
```
