"""Quorum A chemistry: 0-D checks (A: equilibrium NO2/NOx; B: quench-layer NO2 vs CO and NO;
C: N2O in lean PSRs at 1 MPa; D: toy pilot+main network, signature per candidate).
Mechanism: mechanisms/A2NOx_detailed.yaml (HyChem A2 + Glarborg 2018 N, 201 sp, has NNH, HONO).
Illustrative only: no calibration, adiabatic, no film geometry. Run: .venv/bin/python <this>."""
import warnings, sys, numpy as np, cantera as ct
warnings.filterwarnings("ignore"); ct.suppress_thermo_warnings()
MECH = "mechanisms/A2NOx_detailed.yaml"; FUEL = "POSF10325"; P = 1.0e6; T3 = 758.0
AIR = "O2:0.2095, N2:0.7905"
gas = ct.Solution(MECH)
def ppm(g, sp): return 1e6 * g[sp].X[0]
def reactants(phi, Tf):
    """Fuel vapour at Tf mixed adiabatically with air at T3 at equivalence ratio phi (mass-weighted Quantities)."""
    g = ct.Solution(MECH); g.TPX = T3, P, AIR; a = ct.Quantity(g, mass=1.0)
    gf = ct.Solution(MECH); gf.TPX = Tf, P, f"{FUEL}:1"
    g2 = ct.Solution(MECH); g2.TP = 1000, P; g2.set_equivalence_ratio(phi, f"{FUEL}:1", AIR)
    far = g2[FUEL].Y[0] / (1 - g2[FUEL].Y[0]); f = ct.Quantity(gf, mass=far)
    return a + f
def psr(q_in, tau):
    """Adiabatic PSR, steady state, residence time tau [s]; returns Solution of the outlet."""
    g = ct.Solution(MECH); g.TPY = q_in.T, P, q_in.Y; inlet = ct.Reservoir(g)
    g.equilibrate("HP"); r = ct.IdealGasReactor(g, energy="on"); r.volume = 1.0
    mdot = r.mass / tau; mfc = ct.MassFlowController(inlet, r, mdot=mdot)
    ex = ct.Reservoir(g); ct.PressureController(r, ex, primary=mfc, K=1e-5)
    net = ct.ReactorNet([r]); net.advance_to_steady_state()
    out = ct.Solution(MECH); out.TPY = r.thermo.T, P, r.thermo.Y; return out
def pfr(gin, t_end, record=None):
    """Constant-pressure Lagrangian plug flow for t_end [s]."""
    g = ct.Solution(MECH); g.TPY = gin.T, P, gin.Y
    r = ct.IdealGasConstPressureReactor(g); net = ct.ReactorNet([r]); net.advance(t_end)
    out = ct.Solution(MECH); out.TPY = r.thermo.T, P, r.thermo.Y; return out
def mix(parts):
    """parts: list of (Solution, mass); adiabatic isobaric mix."""
    qs = []
    for s, m in parts:
        g = ct.Solution(MECH); g.TPY = s.T, P, s.Y; qs.append(ct.Quantity(g, mass=m))
    q = qs[0]
    for x in qs[1:]: q = q + x
    out = ct.Solution(MECH); out.TPY = q.T, P, q.Y; return out
def nox_line(g, tag):
    no, no2, n2o, co = ppm(g, "NO"), ppm(g, "NO2"), ppm(g, "N2O"), ppm(g, "CO")
    return f"{tag:38s} T {g.T:7.1f}  NO {no:7.2f}  NO2 {no2:6.2f}  NO2/NOx {no2/(no+no2):.3f}  N2O {n2o:6.3f}  CO {co:8.1f}"

part = sys.argv[1] if len(sys.argv) > 1 else "ABCD"
if "A" in part:
    print("== A. Equilibrium NO2/(NO+NO2) at 1 MPa, O2 = 10 % (lean products), NO + 1/2 O2 = NO2")
    g = ct.Solution(MECH)
    for T in [600, 800, 1000, 1200, 1500, 1800]:
        g.TPX = T, P, "NO:1"; gno = g.gibbs_mole
        g.TPX = T, P, "NO2:1"; gno2 = g.gibbs_mole
        g.TPX = T, P, "O2:1"; go2 = g.gibbs_mole
        dG0 = gno2 - gno - 0.5 * go2  # at P; convert to standard state ratio using partial pressure in atm-bar
        Kp = np.exp(-dG0 / (ct.gas_constant * T))  # referenced to P (1 MPa) as standard
        r = Kp * np.sqrt(0.10)  # X_NO2/X_NO with X_O2 = 0.10 at total P
        print(f"  T {T:5d} K  X_NO2/X_NO {r:9.3g}  NO2/NOx {r/(1+r):.3f}")
if "B" in part:
    print("== B. Quench layer: lean hot gas (phi 0.49, uniform) mixed with N2 at 450 K to T_mix, 3 ms; NO spiked to 130 or 240 ppm")
    q = reactants(0.49, 366.0)
    hot_short = psr(q, 0.25e-3)   # partially burnt (CO-rich) core gas
    hot_long = pfr(hot_short, 5e-3)  # burnt-out core gas
    print(nox_line(hot_short, "  hot gas, PSR 0.25 ms"), "\n" + nox_line(hot_long, "  hot gas, + 5 ms PFR"))
    n2 = ct.Solution(MECH); n2.TPX = 450, P, "N2:1"
    for lab, h in [("CO-rich", hot_short), ("burnt-out", hot_long)]:
        for no_target in [130.0, 240.0]:
            X = h.X.copy(); i = h.species_index("NO"); X[i] = no_target * 1e-6; hh = ct.Solution(MECH); hh.TPX = h.T, P, X
            for mfilm in [0.3, 0.8, 1.6]:
                m = mix([(hh, 1.0), (n2, mfilm)]); o = pfr(m, 3e-3)
                print(nox_line(o, f"  {lab:9s} NO0 {no_target:.0f} film {mfilm:.1f} Tmix {m.T:.0f}"))
if "C" in part:
    print("== C. N2O in lean premixed PSR at 1 MPa (T3 758 K, Tfuel 366 K), then 3 ms adiabatic PFR")
    for phi in [0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 1.00]:
        q = reactants(phi, 366.0)
        for tau in [0.3e-3, 1e-3]:
            try:
                o = psr(q, tau); o2 = pfr(o, 3e-3)
                print(nox_line(o, f"  phi {phi:.2f} PSR {tau*1e3:.1f} ms"), "|", f"after 3 ms N2O {ppm(o2,'N2O'):.3f} NO {ppm(o2,'NO'):.1f} CO {ppm(o2,'CO'):.0f}")
            except Exception as e:
                print(f"  phi {phi:.2f} tau {tau}: fail {e}")
    print("  fuel temperature at phi 0.40 and 0.49, PSR 1 ms:")
    for phi in [0.40, 0.49]:
        for Tf in [366.0, 589.0]:
            o = psr(reactants(phi, Tf), 1e-3); print(nox_line(o, f"  phi {phi:.2f} Tf {Tf:.0f}"))

def far_st():
    g = ct.Solution(MECH); g.TP = 1000, P; g.set_equivalence_ratio(1.0, f"{FUEL}:1", AIR)
    y = g[FUEL].Y[0]; return y / (1 - y)
def stream(fuel_mass, air_mass, Tf):
    """Reactant Solution for given fuel and air masses."""
    g = ct.Solution(MECH); g.TPX = T3, P, AIR; a = ct.Quantity(g, mass=air_mass)
    gf = ct.Solution(MECH); gf.TPX = Tf, P, f"{FUEL}:1"; q = a + ct.Quantity(gf, mass=fuel_mass)
    out = ct.Solution(MECH); out.TPY = q.T, P, q.Y; return out
def toy(Tf=366.0, f=0.0, g_shift=0.0, h=0.0, tau_pf=3e-3, c=0.015, tau_m=1e-3, phi=0.49, a_p=0.136, phi_p=1.07,
        e_layer=0.5, m_film=0.8, tau_cold=0.15e-3, verbose=False):
    """Toy pilot+main network. f: main-fuel share burnt at phi 1 (pocket); g_shift: share of pilot products
    mixed into the main reactants (main flame moved into the pilot-heated region); tau_pf: post-flame core time;
    c: share of the main stream burnt only in a short PSR (tau_cold) and sent to the cool layer (late/cold fraction).
    The cool layer = share e_layer of the core + cold parcel + N2 film (m_film per unit core mass in the layer, 450 K), 3 ms;
    it merges with the rest of the core at the probe (frozen)."""
    FS = far_st(); fp = a_p * FS * phi_p; fm = phi * FS - fp; am = 1 - a_p
    # h: share of the main stream (fuel + air) that reacts inside the pilot zone (main flame moved upstream into it)
    fh, ah = h * fm, h * am
    pil = psr(stream(fp + fh, a_p + ah, Tf), 1e-3); m_p = a_p + fp + fh + ah; fm, am = fm - fh, am - ah
    parts_core = []
    # pocket
    if f > 0:
        fd = f * fm; ad = fd / FS; pk = psr(stream(fd, ad, Tf), tau_m); parts_core.append((pk, fd + ad))
    else: fd = ad = 0.0
    # cold fraction: share c of the whole main stream, fixed in absolute terms (independent of f)
    fc, ac = c * fm, c * am
    fr, ar = fm - fd, am - ad
    cold = psr(stream(fc, ac, Tf), tau_cold) if c > 0 else None
    fr, ar = fr - fc, ar - ac
    mainr = stream(fr, ar, Tf)
    if g_shift > 0:
        mainr = mix([(mainr, fr + ar), (pil, g_shift * m_p)]); m_main = fr + ar + g_shift * m_p
    else: m_main = fr + ar
    mn = psr(ct.Quantity(mainr, mass=1.0) if False else mainr, tau_m)
    parts_core += [(mn, m_main), (pil, (1 - g_shift) * m_p)]
    core = pfr(mix(parts_core), tau_pf); m_core = sum(m for _, m in parts_core)
    n2 = ct.Solution(MECH); n2.TPX = 450, P, "N2:1"
    lay_parts = [(core, e_layer * m_core), (n2, m_film * e_layer * m_core)]
    if cold is not None: lay_parts.append((cold, fc + ac))
    lay0 = mix(lay_parts); lay = pfr(lay0, 3e-3)
    probe = mix([(lay, sum(m for _, m in lay_parts)), (core, (1 - e_layer) * m_core)])
    if verbose:
        for nm, s in [("pilot", pil), ("main", mn), ("core", core), ("layer0", lay0), ("layer", lay), ("probe", probe)]: print(nox_line(s, "    " + nm))
    # dry-air-normalised: report ppm at the probe and the N2-film-free 'per fuel' by ratio to CO2
    return probe
if "D0" in part:
    print("== D. Toy network (pilot phi 1.07, 13.6 % air; main phi 0.40; global 0.49): base and candidates")
    base = toy(verbose=True); print(nox_line(base, "  BASE 366 K"))
    def sig(tag, s):
        r = lambda sp: ppm(s, sp) / ppm(s, "CO2"); rb = lambda sp: ppm(base, sp) / ppm(base, "CO2")
        nox, noxb = r("NO") + r("NO2"), rb("NO") + rb("NO2")
        dno, dco = np.log(nox / noxb), np.log(r("CO") / rb("CO"))
        ratio = ppm(s, "NO2") / (ppm(s, "NO") + ppm(s, "NO2")); ratiob = ppm(base, "NO2") / (ppm(base, "NO") + ppm(base, "NO2"))
        print(f"  {tag:34s} dlnNOx {dno:+.3f}  dlnNO2 {np.log(r('NO2')/rb('NO2')):+.3f}  d(NO2/NOx) {ratio-ratiob:+.4f}  dlnCO {dco:+.3f}  "
              f"dlnN2O {np.log(r('N2O')/rb('N2O')):+.3f}  dlnCO/dlnNOx {dco/dno if abs(dno)>1e-3 else float('nan'):+.2f}")
    sig("sensible 366->589", toy(Tf=589.0))
    sig("pockets f 0.11 (+sensible)", toy(Tf=589.0, f=0.11))
    sig("pockets f 0.11, no cold-fraction change", toy(Tf=589.0, f=0.11))
    sig("flame shift g 0.5 (+sensible)", toy(Tf=589.0, g_shift=0.5))
    sig("post-flame 3->6 ms (+sensible)", toy(Tf=589.0, tau_pf=6e-3))
    sig("main PSR 1->2 ms (+sensible)", toy(Tf=589.0, tau_m=2e-3))
    sig("burnout c 0.04->0.02 (+sensible)", toy(Tf=589.0, c=0.02))
    sig("pockets f 0.11 + burnout c 0.02", toy(Tf=589.0, f=0.11, c=0.02))
    sig("flame shift g 0.5 + burnout c 0.02", toy(Tf=589.0, g_shift=0.5, c=0.02))
    print("  lean branch (phi 0.40, main phi 0.30):")
    base = toy(phi=0.40); print(nox_line(base, "  BASE lean 366 K"))
    sig("lean sensible", toy(phi=0.40, Tf=589.0))
    sig("lean pockets f 0.11", toy(phi=0.40, Tf=589.0, f=0.11))
    sig("lean flame shift g 0.5", toy(phi=0.40, Tf=589.0, g_shift=0.5))
    sig("lean burnout c 0.02", toy(phi=0.40, Tf=589.0, c=0.02))
    sig("lean pockets + burnout", toy(phi=0.40, Tf=589.0, f=0.11, c=0.02))
if "E" in part:
    print("== E. N2O and NO2 rates of production at the start of a CO-rich quench layer (Tmix ~1250 K)")
    q = reactants(0.49, 366.0); h = psr(q, 0.25e-3); n2 = ct.Solution(MECH); n2.TPX = 450, P, "N2:1"
    m = mix([(h, 1.0), (n2, 0.8)]); r = ct.IdealGasConstPressureReactor(m); net = ct.ReactorNet([r]); net.advance(0.2e-3)
    s = r.thermo
    for sp in ["N2O", "NO2"]:
        k = s.species_index(sp); rop = s.net_rates_of_progress * (s.product_stoich_coeffs[k, :] - s.reactant_stoich_coeffs[k, :])
        idx = np.argsort(-np.abs(rop))[:5]; tot = np.sum(np.abs(rop))
        print(f"  {sp} at T {s.T:.0f}: " + "; ".join(f"{s.reaction(i).equation} {rop[i]/tot:+.2f}" for i in idx))

if "F" in part:
    print("== F. Toy network, cold share c absolute (base 0.015), h = main stream reacting in the pilot zone")
    for phi in [0.49, 0.40]:
        base = toy(phi=phi, verbose=(phi == 0.49)); print(nox_line(base, f"  BASE phi {phi} 366 K"))
        def sig(tag, s):
            r = lambda sp: ppm(s, sp) / ppm(s, "CO2"); rb = lambda sp: ppm(base, sp) / ppm(base, "CO2")
            nox, noxb = r("NO") + r("NO2"), rb("NO") + rb("NO2"); dno, dco = np.log(nox / noxb), np.log(r("CO") / rb("CO"))
            rat = lambda g: ppm(g, "NO2") / (ppm(g, "NO") + ppm(g, "NO2"))
            print(f"  {tag:30s} dlnNOx {dno:+.3f} dlnNO2 {np.log(r('NO2')/rb('NO2')):+.3f} d(NO2/NOx) {rat(s)-rat(base):+.4f} "
                  f"dlnCO {dco:+.3f} dN2O {ppm(s,'N2O')-ppm(base,'N2O'):+.3f} ppm dlnCO/dlnNOx {dco/dno:+.2f}")
        sig("sensible 366->589", toy(phi=phi, Tf=589.0))
        sig("pockets f 0.11", toy(phi=phi, Tf=589.0, f=0.11))
        sig("main-in-pilot-zone h 0.05", toy(phi=phi, Tf=589.0, h=0.05))
        sig("main-in-pilot-zone h 0.10", toy(phi=phi, Tf=589.0, h=0.10))
        sig("pilot products to main g 0.5", toy(phi=phi, Tf=589.0, g_shift=0.5))
        sig("post-flame 3->10 ms", toy(phi=phi, Tf=589.0, tau_pf=10e-3))
        sig("burnout c 0.015->0.0075", toy(phi=phi, Tf=589.0, c=0.0075))
        sig("pockets + burnout", toy(phi=phi, Tf=589.0, f=0.11, c=0.0075))
        sig("pilot-zone h0.10 + burnout", toy(phi=phi, Tf=589.0, h=0.10, c=0.0075))
