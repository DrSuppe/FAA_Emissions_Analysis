# CRN architecture citations and film-air mix-out (literature scout, 2026-12-07)

Tags: [Read] = I read the text; [Record] = DOI/record confirmed in Crossref this session, content not read; [Recall] = unverified. Sibling-project notes are cited as "sibling" and inherit their tags.

## A. Does 0.61 m mix the film air with the core?

**Short answer.** Not decidable from literature alone; no published correlation gives a core/film mix-out length for a slot film in a confined channel. The defensible route is three steps, each with a citable piece, plus a measurement check that is already in our plan.

**Step 1: film still wall-attached? (slot-film effectiveness).** Ballal & Lefebvre (Cranfield Rept SME 4, 1973, [Read], TU Delft repository copy) give eta = (T_m - T_aw)/(T_m - T_c) for a 2D tangential slot, valid in the near-slot region x/s < 50 (their statement). For finite lip thickness t, 0.5<m<1.3: eta = 1.10 m^0.65 (mu_c/mu_m)^0.15 (x/s)^-0.2 (t/s)^-0.2; for 1.3<m<4: eta = 1.28 (mu_c/mu_m)^0.15 (x/s)^-0.2 (t/s)^-0.2 (exponents on m and the 1.3-4 prefactor are OCR-read from a scan; re-check against the page image before coding). m = rho_c U_c /(rho_m U_m) is the mass-velocity ratio. Their stated design targets: m about 2.0 primary zone, 1.4 dilution zone. Beyond x/s of about 50 the wall-jet/boundary-layer forms of Stollery-El-Ehwany (1965) and Kacker-Whitelaw (1968) apply [Record; content not read]. Hartnett (1961), Seban-Back (1962), Pai-Whitelaw (1971) are the earlier data sets [Record]. Goldstein 1971 is the review [Record].

**Step 2: how fast does the film layer dilute into the core?** The film is a 2D wall jet in co-flow; its decay is set by m (or the momentum-flux ratio I = rho_c U_c^2 / rho_m U_m^2) and x/s, i.e. the same variables as Step 1. Eta falling toward the mixed value means film fluid is being entrained into the core stream. No source I found converts eta(x) to a core-averaged unmixedness. Bridge (my inference, [Guess]): treat the film as the S/H -> 0 limit of Holdeman's slot/jet rows and read the unmixedness curves U(x/H) (Holdeman, Liscinsky, Bain 1997, [Record]; sibling [Read] for equations and U definition) as an upper bound on how fast a confined stream equilibrates: optimum jets reach low U within roughly x/H of 1 to 2 (read from figures by the sibling, not digitised). Wall films are slower than optimum jets because they carry no cross-stream momentum, so this is optimistic. For the companion rig: x/H = 0.61/0.18 = 3.4 if the 180 mm side is the relevant height, 1.6 if 380 mm (geometry from the companion paper as given to me; not checked).

**Step 3: carbon-balance test (kinetics-free).** The probe's film share beta (D6) from the carbon balance against metered FAR is a direct measurement of whether the probe sees the full film flow. beta near the metered film fraction means mixed or fully sampled; beta well below it means a stratified stream or a probe tip outside the film layer. This is stronger than any correlation and should be the reported evidence.

**Inputs needed.** Film slot height s (and lip thickness t), film air mass flow and area (gives U_c, rho_c), core velocity U_m and density at the film station, mu_c/mu_m, injection angle, probe location (centreline vs wall offset), probe-to-injection distance (0.61 m given), channel height. We have x only. The contraction upstream of the exit accelerates the flow and adds mixing; I know no correlation for it [Low].

**Caveats.** Slot correlations are for adiabatic wall, no combustion, no free-stream swirl; our liner film follows a swirl-stabilised flame. Holdeman data are non-reacting jets, J of order 5 to 105 (sibling). Dilution jets: Holdeman 1993 PECS review [Record] (sibling notes C = (S/H) sqrt(J) rule, optimum C of 2.5 single side).

## B. Network elements and citations

| Element | Represents | Founding reference(s) | Later use on swirl/aero combustors | Tag |
|---|---|---|---|---|
| Overall PSR then PFR | Flame zone then burnout | Bragg 1953, ARC 16170 (no DOI) | Novosselov 2006 restates it | [Recall]; sibling saw only secondary text (Novosselov thesis p.5-6) |
| Zoning; recirculation PSR with recycle | Well-stirred volumes exchanging with through-flow; zone breakdown | Swithenbank, Poll, Vincent, Wright 1973, Proc. Combust. Inst. 14, 10.1016/s0082-0784(73)80059-1 | Novosselov 2006 (centre/dome recirculation PSRs); Innocenti 2018 (turbulent-diffusion exchange for the corner zone) | [Record] founding; Innocenti and Novosselov [Read] by sibling |
| PSR bank over phi (unmixedness) | Parallel phi-bins for unmixed pilot/primary | Fletcher & Heywood 1971, AIAA 71-123, 10.2514/6.1971-123; Heywood 1971 AIAA 71-712, 10.2514/6.1971-712 | Rizk & Mongia 1993 (unmixedness parameter), 10.1115/1.2906750; Nicol/Tonouchi/Pratt 5-bin Gaussian with finite-rate mixing (not located) | [Record] F&H, R&M; Nicol/Tonouchi [Recall]; whether F&H introduce phi bins I could not confirm |
| Finite-rate mixing between bins | PaSR/IEM macromixing | Tonouchi & Pratt (Western States Section, not located) | Gkantonas 2020, 10.2514/6.2020-2087; Bedick 2026 (sibling) | founding [Recall]; Gkantonas [Record] |
| Mixer (MIX) with wall air | Jet/film air entering the stream | Rubins & Pratt 1991 (ALF-502; via Novosselov) | Novosselov 2006 | [Recall] primary; secondary seen in search snippet of GT2006-90282 |
| Burnout PFR | Post-flame CO burnout | Bragg 1953; Novosselov 2006 10.1115/gt2006-90282 | Fichet 2010, 10.1016/j.fuel.2010.02.010 (flame/recirc/post-flame/dilution) | Novosselov [Read] (abstract here, thesis by sibling); Fichet [Record] |
| CFD-derived zoning | Residence-time/clustered reactors from CFD | Fichet 2010; Novosselov 2006 (31 elements guided by CFD, abstract [Read]) | Innocenti 2018, 10.1016/j.fuel.2017.11.097 (Jet A-1 lean-burn spray swirl, 5-22 bar); Stagni 2013, 10.1021/ie403272f; Cuoci 2013, 10.1021/ef3016987; John 2026, 10.1016/j.combustflame.2026.115199 | Innocenti [Read] sibling; others [Record] |
| Pilot/main staging | Separate pilot and main flames | Novosselov 2006 (pilot 35% to 200% of neutral; pilot-main interaction changes NOx) [Read: abstract] | Lebedev 2009, 10.1016/j.proci.2008.05.015; Starik 2014, 10.1504/ijsa.2014.062867 (diffusion combustors, not pilot/main) | Novosselov verified; Lebedev, Starik [Record]; Park not located |
| Film-air PFR | Late boundary-layer stream | Ballal & Lefebvre 1973 [Read]; Stollery & El-Ehwany 1965, 10.1016/0017-9310(65)90097-9 (sibling DOI) | None in a CRN [gap, sibling and this search] | Film physics [Read]; CRN use is our assumption |
| High-pressure validation | Reactor data at pressure | Rutar & Malte 2002 JEGTP, 10.1115/1.1492829 (JSR NOx at pressure) | Innocenti 2018 (5-22 bar), John 2026 | [Record]; Innocenti [Read] |

Of 10 rows, 7 have a verified founding citation (4 with content read by me or the sibling: CFD zoning, pilot/main, burnout via Novosselov, film air; 3 record-only: recirculation/zoning, PSR bank, high-pressure validation). 3 rest on unverified founding works: Bragg PSR+PFR, finite-rate mixing (Tonouchi-Pratt), MIX with wall air (Rubins-Pratt).

## C. Could not verify (do not cite as read)
- Bragg 1953, ARC 16170: no copy; cite as "as reported by Novosselov 2006".
- Rubins & Pratt 1991: full reference not located.
- Tonouchi & Pratt; Nicol et al. 1997 and Pratt's unmixedness work: not located.
- Park (pilot/main CRN): not located by two searches.
- Frassoldati 2005 (300-reactor convergence claim): only via Perpignan 2019.
- Swithenbank 1970 AFOSR 70-2110 (dissipation criterion).
- Ballal & Lefebvre 1973 exponents: OCR; the clean-slot "previous paper" (Ballal & Lefebvre, effectiveness prediction) not read.
- Whether Fletcher & Heywood use a phi distribution; only their title and DOI are confirmed.
