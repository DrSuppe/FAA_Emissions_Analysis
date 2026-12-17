"""ASTM D3343-95 (Reapproved 2000) hydrogen estimate, inch-pound form, Eq. 1 (section 3.1, p. 1) for the fuel table (T151/T159).
%H = 0.06317 G - 0.041089 A + 0.000072135 A V + 0.00005684 G V - 0.0004960 G A + 10.56
G = API gravity, A = aromatics vol %, V = mean(T10,T50,T90) in deg F (D86).
Source: references/D3343.PDF read in full 2026-12-16 [Verified]. Worked example 6.1 (G=44, A=12, V=400 -> 13.93) is reproduced
to 0.002 by this function; SI Eq. 2 example 6.2 (13.94) also reproduces.
HISTORY: the first T151 version had C0 = 11.56 and a V-only term (0.000056849 V, missing the factor G). The two errors
nearly cancel for typical fuels (G*0.0000568*V ~ +0.9..1.0 wt % vs the V-only ~0.02), so 11.56 was a fudge for the missing G.
Run: .venv/bin/python scripts/fuel_hydrogen_d3343.py
"""
MH, MC, MS = 1.008, 12.011, 32.06
C0 = 10.56

def d3343(G, A, Tc):
    V = sum(Tc)/3*9/5 + 32
    return 0.06317*G - 0.041089*A + 0.000072135*A*V + 0.00005684*G*V - 0.0004960*G*A + C0, V

def api(rho15):  # kg/m3 at 15 C -> API (SG60/60 ~ rho15/999.016)
    sg = rho15/999.016
    return 141.5/sg - 131.5

def row(name, G, A, T, S=0.0, H0=None):
    H, V = d3343(G, A, T)
    out = []
    for h in (H, H-0.2, H+0.2):
        C = 100 - h - S
        out.append((h, C, (h/MH)/(C/MC)))
    (h, C, y), (_, _, ylo), (_, _, yhi) = out
    nc = 1.0; 
    print(f"{name:34s} G={G:5.1f} A={A:5.1f} V={V:6.1f}F H={h:6.3f} C={C:6.2f} H/C={y:.3f} [{ylo:.3f},{yhi:.3f}] CH{y:.2f}" + (f"  (measured H {H0})" if H0 else ""))
    return y

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1: C0 = float(sys.argv[1])
    print("C0 =", C0)
    print("API check 817.4 ->", round(api(817.4),2), " 813.6 ->", round(api(813.6),2), " 813.0 ->", round(api(813.0),2))
    rows = {}
    rows['A 2023 AmSpec'] = row("Jet A 2023-05 AmSpec", 41.4, 17.2, (179.2,214.9,261.0), S=0.0252)
    rows['A 2024'] = row("Jet A 2024-03 COA A (API from rho)", api(813.0), 16.5, (176.0,214.1,259.8), S=0.0112)
    rows['A 2025'] = row("Jet A 2025-10 COA B", 42.2, 16.7, (179.6,220.3,264.5), S=0.0)
    rows['A 2026'] = row("Jet A 2026-06 Intertek [Low]", 41.8, 17.8, (178.8,221.4,267.0), S=0.0)
    rows['HEFA'] = row("HEFA Dixie+SwRI (A=0.1)", 56.4, 0.1, (158.9,194.4,250.6), S=0.00112, H0=15.36)
    for T in [(187,196,205),(160,190,205)]:
        row(f"GS190 bracket T={T} (A=0)", 56.1, 0.0, T, H0=15.3)
    # legacy / consequence
    import math
    def dlnphi(dy, y=1.9):  # exact: FARst ~ (MC+y MH)/(1+y/4)
        f = lambda y: (MC+y*MH)/(1+y/4)
        return -math.log(f(y+dy)/f(y))   # phi ~ 1/FARst
    def dlnEI(dy, y=1.9):
        return -math.log((MC+(y+dy)*MH)/(MC+y*MH))
    for y in (1.88, 1.8756):
        dy = y-1.900
        print(f"H/C {y} vs 1.900: dphi {100*dlnphi(dy):+.3f} %  dEI_cb {100*dlnEI(dy):+.3f} %")
    print("+/-0.03 in H/C: dphi", round(100*dlnphi(0.03),2), "% dEI", round(100*dlnEI(0.03),2), "%")
    print("legacy 1.900 -> H wt%:", round(100*1.9*MH/(MC+1.9*MH),3))
