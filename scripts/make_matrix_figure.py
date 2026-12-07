"""Test-matrix figure: phi_total vs average fuel temperature for the FTIR cases (spec docs/specs/ingestion.md, U2).

Standalone (matplotlib + csv only, not imported by the dashboard server):
    python3 scripts/make_matrix_figure.py [--csv data/processed/cases.csv] [--out docs/figures/data/matrix_phi_vs_tfuel.png]
Colour = fuel, marker = test type. Only rows with has_ftir == True and both coordinates present are drawn.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FUEL_COLOURS = {"Jet A": "#1f77b4", "HEFA": "#2ca02c", "GS190": "#d95f02", "UNMAPPED": "#7f7f7f"}
MARKERS = {"Emissions": "o", "Ramp": "s", "LII": "^", "PIV": "v", "PLIF": "D", "Ignition": "P", "Mie": "X", "Cold-Flow": "*"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--csv", type=Path, default=ROOT / "data/processed/cases.csv")
    ap.add_argument("--out", type=Path, default=ROOT / "docs/figures/data/matrix_phi_vs_tfuel.png")
    a = ap.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["has_ftir"] == "True" and r["t_fuel_avg_k"] and r["phi_total"]]
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=150)
    for fuel in sorted({r["fuel"] for r in rows}):
        for ttype in sorted({r["test_type"] for r in rows if r["fuel"] == fuel}):
            pts = [(float(r["t_fuel_avg_k"]), float(r["phi_total"])) for r in rows if r["fuel"] == fuel and r["test_type"] == ttype]
            ax.scatter(*zip(*pts), s=34, marker=MARKERS.get(ttype, "o"), color=FUEL_COLOURS.get(fuel, "#7f7f7f"),
                       edgecolor="white", linewidth=0.5, alpha=0.9, label=f"{fuel}, {ttype} ({len(pts)})")
    ax.set_xlabel("average fuel temperature $T_{fuel}$ (K)")
    ax.set_ylabel(r"overall equivalence ratio $\phi_{total}$ (-)")
    ax.set_title(f"FTIR emissions cases: {len(rows)} cases")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, frameon=False)
    fig.tight_layout()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out)
    print(f"wrote {a.out} ({len(rows)} points)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
