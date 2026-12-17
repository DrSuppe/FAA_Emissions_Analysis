"""Premise -> rule -> conclusion table for the fuel-temperature NOx argument (quorumA_logic.md Sec. 1-3).
Premises/auxiliaries are booleans read from premises.yaml. Each mechanism has an exclusion rule (function of premises); the table
prints survivors. Flip a premise to see which conclusions change:
  .venv/bin/python scripts/mechanism_truth_table.py
  .venv/bin/python scripts/mechanism_truth_table.py --flip P12 --hefa-shift 22
  .venv/bin/python scripts/mechanism_truth_table.py --flip P5 --flip AN
Exclusion is Modus Tollens on a prediction; an auxiliary is named in each rule so Duhem-Quine can point at it (a failed
prediction refutes mechanism AND auxiliaries). Mechanisms without a rule are 'open' (untested), never silently 'survive'."""
import argparse, yaml
from pathlib import Path
YAML=Path(__file__).resolve().parents[1]/"docs/analysis/journal_program_2026-12-17/premises.yaml"
# name: (description, rule(v)->reason string if excluded else None, derivation)
def M(v,hefa=None):
    ex={}
    ex["M0 artefact (drift)"]=("D0", "P0: slope survives T3/phi/P4/closure controls" if v["P0"] else None)
    ex["M1 sensible heat only"]=("D1", "A1+P4+P1: rise >= 44 % exceeds the <= 29 % bound" if v["A1"] and v["P4"] and v["P1"]
        else ("A1+L2+P2: convex prediction vs concave data" if v["A1"] and v["P2"] else None))
    ex["M2 pilot zone, pilot fuel T"]=("D2", "A3+P9: main-only heating gives the full slope above ~430 K" if v["A3"] and v["P9"] else None)
    ex["M3 main fuel diverted into pilot zone"]=("D3", None)   # open: its CO prediction is network-only
    ex["M4 near-stoich pockets, rest unchanged (as built)"]=("D4",
        "A2+P14+P5: leaner remainder raises lean CO, measured falls" if v["A2"] and v["P14"] and v["P5"]
        else ("AN+P7: network N2O rises, measured falls" if v["AN"] and v["P7"] else None))
    ex["M4' pockets + better burnout"]=("D5", "needs CO falling (P5)" if not v["P5"] else ("needs NO2/NOx falling (P6)" if not v["P6"] else None))
    ex["M5 flame position / residence"]=("D6", "needs CO falling (P5)" if not v["P5"] else ("needs NO2/NOx falling (P6)" if not v["P6"] else None))
    ex["M6 dynamics change (825 Hz)"]=("D7", None)               # silent: no fast pressure record
    ex["Q1 atomisation (ln nu ~ 1/T)"]=("D8", ("P12+shift: HEFA shift %g K too large for 5-10 K"%hefa) if v["P12"] and hefa is not None and hefa>15 else None)
    ex["Q2 volatility (ln p_v ~ 1/T)"]=("D8", ("P12+shift: HEFA shift %g K too small for 20-26 K"%hefa) if v["P12"] and hefa is not None and hefa<=15 else None)
    ex["Q3 placement by density/momentum"]=("D8", "P2+P3: not linear, and density/momentum fit 15-37 AICc worse" if v["P2"] and v["P3"] else None)
    return ex
OPEN={"M3 main fuel diverted into pilot zone":"untested (CO prediction from network only)",
      "M6 dynamics change (825 Hz)":"silent (no fast pressure record)"}
def load():
    y=yaml.safe_load(YAML.read_text()); v={k:d["value"] for k,d in {**y["premises"],**y["auxiliaries"]}.items()}; return y,v
def status(v,hefa):
    out={}
    for k,(d,r) in M(v,hefa).items(): out[k]=("EXCLUDED",r,d) if r else (("OPEN",OPEN[k],d) if k in OPEN else ("SURVIVES","no contradiction",d))
    return out
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--flip",action="append",default=[],help="premise/aux id to invert, repeatable")
    ap.add_argument("--hefa-shift",type=float,default=None,help="HEFA-vs-Jet A shift in K (used only when P12 is true)"); a=ap.parse_args()
    y,v0=load(); v=dict(v0)
    for f in a.flip:
        if f not in v: raise SystemExit(f"unknown id {f}")
        v[f]=not v[f]
    meta={**y["premises"],**y["auxiliaries"]}
    print("Premises (value, confidence)"+("   [* = flipped]" if a.flip else ""))
    for k in v: print(f"  {k:4s} {str(v[k]):5s}{'*' if v[k]!=v0[k] else ' '} [{meta[k]['conf']}] {meta[k]['text']}")
    base=status(v0,None); cur=status(v,a.hefa_shift)
    print("\nMechanisms")
    for k,(s,r,d) in cur.items():
        chg="" if s==base[k][0] else f"   <-- was {base[k][0]}"
        print(f"  {s:8s} {k:52s} {r}{chg}")
    print("\nSurvivors (incl. open):",", ".join(k.split()[0] for k,(s,_,_) in cur.items() if s!="EXCLUDED"))
    print("Excluded:",", ".join(k.split()[0] for k,(s,_,_) in cur.items() if s=="EXCLUDED") or "none")
main()
