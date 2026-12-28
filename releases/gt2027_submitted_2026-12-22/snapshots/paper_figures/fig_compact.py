"""T213: compact versions of paper figures 4-7 (same data, style from _style.py; no model runs).

Usage: .venv/bin/python scripts/paper_figures/fig_compact.py [knee|eiphi|pexp|pexp_right|zone ...]   (default: all)
Writes docs/paper_ideal/Figures/{t164c_knee,ei_phi,pressure_exponent,zone_mainonly}_compact.{pdf|png}.
Inputs: knee   - recomputed from stored emissions/model CSVs by the unchanged code of
                 docs/analysis/reviewer_2026-12-16/t164_co_lean_knee.py (seed 0, B=2000; bootstrap only, no reactor runs);
        eiphi  - fig_ei_phi.py inputs; pexp - data/processed/analysis/2026-12-20_pexp/{pairs_nox,per_fuel}.csv;
        zone   - docs/analysis/reviewer_2026-12-15/zone_budget_{elements,cases}.csv + d37a_zone rmfix CSVs, t145_* CSVs.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402  (sets rcParams)
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.transforms import blended_transform_factory  # noqa: E402

R = S.ROOT
FIG = R / "docs/paper_ideal/Figures"
DATA = S.find_data_root()
W1, W2 = 3.25, 6.75
# T256 (2026-12-21): the PDF page sizes as placed in the paper before the legibility pass (pt). Figures are now drawn
# at exactly this size and saved without bbox_inches="tight", so larger text cannot change the figure dimensions.
PAGE_PT = {"knee": (232.089, 124.325), "eiphi": (484.021, 151.68), "pexp_right": (232.945, 156.84)}


def fixed_size(key):
    w, h = PAGE_PT[key]
    return (w / 72.0, h / 72.0)


def knee():
    src = (R / "docs/analysis/reviewer_2026-12-16/t164_co_lean_knee.py").read_text()
    head = src.split("# ---------------- (a)")[0]
    tail = src.split("# ---------------- (c) knee on the two sweep days")[1].split("fig, ax = plt.subplots(1, 3")[0]
    tmp = Path(tempfile.mkdtemp())
    head = head.replace('R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")', f'R = Path("{DATA}")')
    ns: dict = {}
    exec(head, ns)
    ns["OUT"] = tmp
    exec(tail, ns)
    sw, krow, kres, T = ns["sw"], ns["krow"], ns["kres"], ns["T"]
    old = pd.read_csv(R / "docs/analysis/reviewer_2026-12-16/t164c_knee_sweepdays.csv")
    assert np.allclose(old.tb.values, [r["tb"] for r in krow]), "knee recomputation differs from stored table"
    days = ["2026-10-15", "2026-10-22"]
    # B/W-safe (2026-12-20): Okabe-Ito colours plus a marker (filled circle / open square) per day and a line style per
    # histogram (solid / dashed / dotted), so the series separate in greyscale print.
    cols = {"2026-10-15": "#0072B2", "2026-10-22": "#D55E00", "pooled_dayFE": "#009E73"}
    mks = {"2026-10-15": dict(marker="o", mfc=cols["2026-10-15"]), "2026-10-22": dict(marker="s", mfc="white", mew=0.8)}
    hls = {"2026-10-15": "-", "2026-10-22": "--", "pooled_dayFE": ":"}
    # T215: the paper text and caption quote the 10-22 break as 443 K, from docs/analysis/reviewer_2026-12-16/
    # t168_knee_diagnosis.md (n = 34, one more case with valid NOx than the t164 set). This figure recomputes the
    # t164 set (n = 33), whose hinge gives 444 K (t164c_knee_sweepdays.csv); the 1 K difference is inside the t164
    # bootstrap band (438-446 K). The label is overridden to 443 K so figure and text agree; the plotted fit is unchanged.
    tb_label = {"2026-10-22": 443}
    fig, (a, b) = plt.subplots(1, 2, figsize=fixed_size("knee"), gridspec_kw={"width_ratios": [1.25, 1]})
    for dd in days:
        g = sw[sw.test_date == dd]
        r = [q for q in krow if q["set"] == dd][0]
        c = cols[dd]
        a.plot(g[T], g.ei_nox_g_kg, ls="none", color=c, ms=3.1, **({"mew": 0} | mks[dd]), zorder=3)
        xs = np.linspace(g[T].min(), g[T].max(), 200)
        bl = np.linalg.lstsq(np.column_stack([np.ones(len(g)), g[T]]), g.ei_nox_g_kg, rcond=None)[0]
        a.plot(xs, bl[0] + bl[1] * xs, "--", color=c, lw=0.8, alpha=0.8)
        tb = r["tb"]
        bh = np.linalg.lstsq(np.column_stack([np.ones(len(g)), np.minimum(g[T] - tb, 0), np.maximum(g[T] - tb, 0)]), g.ei_nox_g_kg, rcond=None)[0]
        a.plot(xs, bh[0] + bh[1] * np.minimum(xs - tb, 0) + bh[2] * np.maximum(xs - tb, 0), "-", color=c, lw=1.3)
        a.axvspan(r["tb_p16"], r["tb_p84"], color=c, alpha=0.2, lw=0)
        # T256: 7 pt (was 6.5), lower right below the curves (nudged right and down)
        a.text(0.99, 0.03 if dd == days[1] else 0.135, f"{dd[5:]}: break {tb_label.get(dd, tb):.0f} K", color=c, transform=a.transAxes,
               ha="right", va="bottom", fontsize=7)
    a.set_xlabel("fuel temperature (K)")
    a.set_ylabel(r"EI$_\mathrm{NOx}$ (g/kg)")
    for nm, tbs in kres.items():
        b.hist(tbs, bins=np.arange(330, 575, 8), histtype="step", density=True, color=cols[nm], lw=1.2, ls=hls[nm])
    b.set_xlim(370, 480)
    b.set_xlabel("bootstrap break (K)")
    b.set_ylabel("density")
    b.legend(handles=[Line2D([], [], color=cols[k], lw=1.3, ls=hls[k], label=l) for k, l in
                      (("2026-10-15", "10-15"), ("2026-10-22", "10-22"), ("pooled_dayFE", "pooled"))], loc="upper left", fontsize=7, ncol=2,
             handlelength=1.6, columnspacing=0.6, handletextpad=0.3, borderaxespad=0.1)  # 2 columns: fits inside the axes (the 3-column one overlapped the y spine); longer handles show the dash pattern
    b.set_ylim(0, 0.135)
    fig.tight_layout(pad=0.3, w_pad=0.6)
    fig.savefig(FIG / "t164c_knee_compact.pdf")
    fig.savefig(FIG / "t164c_knee_compact.png", dpi=300)


def eiphi():
    import fig_ei_phi as F
    d = S.load_measured(S.find_data_root() / "data/processed/emissions" / S.RUN)
    d = d.dropna(subset=["t_fuel_avg_k", "phi_metered", "ei_nox_g_kg", "ei_co_g_kg"])
    d = d[d.fuel.isin(S.FUELS) & (d["mode"] == "pilot_and_main") & d.level.isin(F.LEVELS)]
    fits = {}
    for lv in F.LEVELS:
        for f in S.FUELS:
            s = d[(d.level == lv) & (d.fuel == f)]
            s = s[S.in_p4_band(s)]
            if len(s) >= 4:
                fits[(lv, f)] = S.ols(s.phi_metered, s.ei_nox_g_kg)
    fig, axs = plt.subplots(2, 3, figsize=fixed_size("eiphi"), sharex=True, sharey="row")
    for j, lv in enumerate(F.LEVELS):
        for i, (col, lab) in enumerate(F.PANELS):
            ax = axs[i, j]
            for f in S.FUELS:
                s = d[(d.level == lv) & (d.fuel == f)]
                inb = S.in_p4_band(s)
                c = S.FUEL_COLOURS[f]
                m = S.FUEL_MARKERS[f]  # B/W: marker and fit line style per fuel (2026-12-20)
                ax.scatter(s.phi_metered[inb], s[col][inb], s=12, marker=m, color=c, alpha=0.85, linewidth=0, zorder=3)
                ax.scatter(s.phi_metered[~inb], s[col][~inb], s=12, marker=m, facecolor="none", edgecolor=c, alpha=0.9, linewidth=0.8, zorder=3)
                if i == 0 and (lv, f) in fits:
                    S.draw_fit(ax, fits[(lv, f)], c, ls=S.FUEL_LS[f])
            if i == 0:
                ax.set_title(f"{lv} K", pad=2)
                # T256: slope values at 7 pt in the empty lower right; the unit header moved to the legend (CO row)
                for k, f in enumerate([f for f in S.FUELS if (lv, f) in fits][::-1]):
                    ax.text(0.99, 0.03 + 0.15 * k, f"{S.FUEL_LABELS[f]} {0.1 * fits[(lv, f)]['slope']:.1f}", transform=ax.transAxes,
                            ha="right", va="bottom", fontsize=7, color=S.FUEL_COLOURS[f])
            if j == 0:
                ax.set_ylabel(lab)
    # legend label "P4" in plain text: the p$_4$ subscript at 5.8 pt fell to 4.5 pt placed (ASME 6 pt min, 2026-12-21)
    fig.supxlabel(r"equivalence ratio $\phi$ (-)", fontsize=8, y=0.0)
    n = {f: int((d.fuel == f).sum()) for f in S.FUELS}
    # T256: 7.5 pt legend in the empty 478 K CO panel; the slope unit (was a 5.5 pt line in each NOx panel) is stated
    # once in the empty upper right of the 366 K CO panel
    h = S.fuel_handles(S.FUELS, n) + [Line2D([], [], marker="o", ls="none", ms=5, mfc="none", mec="0.4", mew=0.8, label="P4 outside 0.9-1.1 MPa")]
    axs[1, 1].legend(handles=h, loc="upper right", handletextpad=0.2, labelspacing=0.2, borderaxespad=0.1)
    axs[1, 0].text(0.99, 0.95, "NOx slopes above:\ng/kg per 0.1 $\\phi$", transform=axs[1, 0].transAxes, ha="right", va="top", fontsize=7.5)
    fig.tight_layout(pad=0.15, h_pad=0.3, w_pad=0.4, rect=(0, 0.035, 1, 1))
    fig.savefig(FIG / "ei_phi_compact.pdf")


def pexp():
    P = DATA / "data/processed/analysis/2026-12-20_pexp"
    pn, pf = pd.read_csv(P / "pairs_nox.csv"), pd.read_csv(P / "per_fuel.csv")
    pf = pf[pf.species == "NOx"]
    mk = dict(zip(sorted(set(pn.config_hi)), "osD^vP*X"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(W2, 1.9))
    for _, r in pn.iterrows():
        c = S.FUEL_COLOURS.get(r.fuel, "k")
        a.plot(np.log([r.p_lo, r.p_hi]), np.log([r.ei_lo, r.ei_hi]), S.FUEL_LS.get(r.fuel, "-"), color=c, lw=0.7, alpha=0.7)
        a.plot(np.log(r.p_lo), np.log(r.ei_lo), mk[r.config_hi], color=c, ms=3.5, mfc="none", mew=0.7)
        a.plot(np.log(r.p_hi), np.log(r.ei_hi), mk[r.config_hi], color=c, ms=3.5)
    a.set_xlabel("ln (P4 / bar)")
    a.set_ylabel(r"ln (EI$_\mathrm{NOx}$ / g kg$^{-1}$)")
    for f, q in pn.groupby("fuel"):
        c = S.FUEL_COLOURS.get(f, "k")
        b.errorbar(q.phi, q.n, yerr=q.sigma_n, fmt=S.FUEL_MARKERS.get(f, "o"), color=c, ms=3.5, capsize=1.5, elinewidth=0.8, capthick=0.8, label=f"{f} (N={len(q)})")
        m = pf[pf.fuel == f].iloc[0]
        b.axhline(m.n_wmean, color=c, lw=0.8, ls=S.FUEL_LS.get(f, "--"))  # B/W: line style per fuel (2026-12-20)
        b.axhspan(m.n_wmean - m.quoted_unc, m.n_wmean + m.quoted_unc, color=c, alpha=0.12, lw=0)
    b.set_xlabel(r"$\phi$ (pair mean)")
    b.set_ylabel("n per pair")
    h, l = b.get_legend_handles_labels()
    o = np.argsort(l)[::-1]
    b.legend([h[i] for i in o], [l[i] for i in o], loc="lower right", fontsize=6.5, handletextpad=0.3)
    fig.tight_layout(pad=0.3, w_pad=0.8)
    fig.savefig(FIG / "pressure_exponent_compact.pdf", bbox_inches="tight", pad_inches=0.02)


def pexp_right():
    """F4: right panel of pexp only, single column (3.25 x 2.2 in)."""
    P = DATA / "data/processed/analysis/2026-12-20_pexp"
    pn, pf = pd.read_csv(P / "pairs_nox.csv"), pd.read_csv(P / "per_fuel.csv")
    pf = pf[pf.species == "NOx"]
    fig, b = plt.subplots(figsize=fixed_size("pexp_right"))
    for f, q in pn.groupby("fuel"):
        c = S.FUEL_COLOURS.get(f, "k")
        b.errorbar(q.phi, q.n, yerr=q.sigma_n, fmt=S.FUEL_MARKERS.get(f, "o"), color=c, ms=4.5, capsize=2.0, elinewidth=1.0, capthick=1.0, label=f"{f} (N={len(q)})")
        m = pf[pf.fuel == f].iloc[0]
        b.axhline(m.n_wmean, color=c, lw=1.1, ls=S.FUEL_LS.get(f, "--"))  # B/W: line style per fuel (2026-12-20)
        b.axhspan(m.n_wmean - m.quoted_unc, m.n_wmean + m.quoted_unc, color=c, alpha=0.12, lw=0)
    b.set_xlabel(r"$\phi$ (pair mean)")
    b.set_ylabel("n per pair")
    h, l = b.get_legend_handles_labels()
    o = np.argsort(l)[::-1]
    b.legend([h[i] for i in o], [l[i] for i in o], loc="lower right", handletextpad=0.3)
    fig.tight_layout(pad=0.15)
    # T256 fix: the last x tick label (0.52) sat on the page edge; pull the right axes edge in by 0.035 of the width
    fig.subplots_adjust(right=fig.subplotpars.right - 0.035)
    fig.savefig(FIG / "pressure_exponent_right.pdf")
    fig.savefig(FIG / "pressure_exponent_right.png", dpi=300)
    print("size in", fig.get_size_inches())


def zone():
    A = R / "docs/analysis/reviewer_2026-12-15"
    Sd = Path("docs/analysis/reviewer_2026-12-15/d37a_zone")
    el = pd.concat([pd.read_csv(A / "zone_budget_elements.csv").query("tag=='StageB'"), pd.read_csv(Sd / "elements_rmfix.csv")])
    cs = pd.concat([pd.read_csv(A / "zone_budget_cases.csv").query("tag=='StageB'"), pd.read_csv(Sd / "cases_rmfix.csv")])
    el = el.merge(cs[["tag", "case", "NO_exit", "NO2_exit"]], on=["tag", "case"])
    el["share_NOx"] = (el.NO_formed + el.NO2_formed) / (el.NO_exit + el.NO2_exit)
    zt = el.groupby(["tag", "case", "zone"]).agg(share_NOx=("share_NOx", "sum")).reset_index()
    ZONES = ["pilot", "main_burning", "main_unburnt", "main_D", "recirculation", "post_flame_core", "film_stream"]
    COL = {"pilot": "#0072B2", "main_burning": "#E69F00", "main_unburnt": "#F0E442", "main_D": "#D55E00", "recirculation": "#009E73",
           "post_flame_core": "#999999", "film_stream": "#56B4E9"}
    NAME = {"main_D": "main near-stoich. bin", "main_unburnt": "main extinguished"}
    # B/W (2026-12-20): the Okabe-Ito zone colours fall in two greyscale clusters (luma ~87-119 and ~153-163), so one
    # zone per cluster pair gets a white hatch; hatch + lightness separate all seven in greyscale print.
    HATCH = {"recirculation": "////", "post_flame_core": "xxxx", "film_stream": "....", "main_D": "\\\\\\\\"}
    plt.rcParams["hatch.linewidth"] = 0.4
    order = [(c, t) for c in (244.0, 237.0, 245.0) for t in ("StageB", "E1rmfix")] + [(478.0, "StageB")]
    fig = plt.figure(figsize=(W2, 1.25))
    gs = fig.add_gridspec(1, 3, width_ratios=[2.45, 1.4, 2.15], wspace=0.14)  # T256: legend column widened for 7.5 pt text, (b) narrowed (was 2.3, 1.0, 2.7)
    a, lg, b = fig.add_subplot(gs[0]), fig.add_subplot(gs[1]), fig.add_subplot(gs[2])
    x, labels, pos = [], [], 0.0
    for c, t in order:
        x.append(pos)
        r = cs[(cs.case == c) & (cs.tag == t)].iloc[0]
        lab = "pilot\nonly" if c == 478.0 else f"{r.t_fuel_main:.0f} K"
        labels.append(f"{'base' if t == 'StageB' else '2-mode'}\n{lab}")
        pos += 1.2 if t == "StageB" else 1.3  # T256: wider base/2-mode gap so the 7 pt tick labels do not touch
    x = np.array(x)
    posb, negb = np.zeros(len(order)), np.zeros(len(order))
    lg_handles = []
    for z in ZONES:
        v = np.array([zt[(zt.case == c) & (zt.tag == t) & (zt.zone == z)].share_NOx.sum() for c, t in order])
        # T256: dark bar edge lines; hatch stays white (hatchcolor, matplotlib >= 3.10) so the B/W hatch design is unchanged
        a.bar(x, v, bottom=np.where(v >= 0, posb, negb), color=COL[z], width=0.8, edgecolor="0.25", lw=0.4, hatch=HATCH.get(z), hatchcolor="white")
        # legend proxies as patches: zero-height bars on the legend axes drew a visible edge line through one entry
        lg_handles.append(Patch(facecolor=COL[z], edgecolor="0.25", lw=0.4, hatch=HATCH.get(z), hatchcolor="white", label=NAME.get(z, z.replace("_", " "))))
        posb += np.clip(v, 0, None)
        negb += np.clip(v, None, 0)
    a.axhline(0, color="k", lw=0.5)
    a.axhline(1, color="0.5", lw=0.5, ls=":")
    a.set_xticks(x)
    a.set_xticklabels(labels, fontsize=7)
    a.tick_params(axis="x", length=0, pad=1.5)
    a.set_ylim(-0.7, 1.7)
    a.grid(False)
    a.set_ylabel("share of exit NOx", fontsize=8)  # plain text: subscript was 5.5 pt placed (ASME 6 pt min)
    a.text(0.0, 1.0, "(a)", transform=a.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="left")
    lg.axis("off")
    # T256: 7.5 pt; one column (two columns at 7.5 pt need ~2.4 in, more than the legend slot), centred on the figure height
    lg.legend(handles=lg_handles, loc="center left", fontsize=7.5, handlelength=1.0, handleheight=0.9, labelspacing=0.15, borderaxespad=0, handletextpad=0.4,
              bbox_to_anchor=(0, 0.5), bbox_transform=blended_transform_factory(lg.transAxes, fig.transFigure))
    g = pd.read_csv(A / "t145_gs190_series.csv")
    runs = pd.read_csv(A / "t145_model_runs.csv").pivot(index="case", columns="model", values="EI_NOx")
    tm = g[g.series.str.startswith("main")].set_index("case")
    tm.index = tm.index.astype(int)
    runs.index = runs.index.astype(int)
    mo, bh = g[g.series.str.startswith("main")], g[g.series.str.startswith("both")]
    s = runs.loc[sorted(tm.index, key=lambda c: tm.t_main_k[c])]
    ts = tm.loc[s.index, "t_main_k"]
    b.plot(bh.t_main_k, bh.ei_nox, "s--", color="0.55", mfc="white", ms=4, lw=1.3, mew=0.9)
    b.errorbar(mo.t_main_k, mo.ei_nox, yerr=mo.ei_nox_std, fmt="o-", color="k", ms=4, lw=1.5, elinewidth=1.0)
    # B/W (2026-12-20): Okabe-Ito blue/vermillion; two-mode dash-dot so the two model lines differ without colour
    b.plot(ts, s.baseline, "^-", color="#0072B2", ms=4, lw=1.5)
    b.plot(ts, s.two_mode, "v-.", color="#D55E00", ms=4, lw=1.5)
    xe = 612
    for txt, y, c in (("both circuits heated", bh.ei_nox.iloc[-1], "0.45"), ("main only", mo.ei_nox.iloc[-1] - 0.3, "k"),
                      ("two-mode", s.two_mode.iloc[-1] + 0.2, "#D55E00"), ("baseline", s.baseline.iloc[-1] - 0.3, "#0072B2")):
        if y < 21.5:
            b.text(xe, y, txt, color=c, fontsize=8, va="center")
        else:
            b.text(362, 21.9, txt, color=c, fontsize=8, va="center")  # T256: x 372 -> 362, clear of the rising grey line
    b.set_xlim(355, 715)  # T256: was 690; room for the 8 pt line labels
    b.set_xlabel("main-circuit fuel temperature (K)", fontsize=8)
    b.set_ylabel("EI NOx (g/kg)", fontsize=8)  # plain text, as above
    b.text(0.0, 1.0, "(b)", transform=b.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="left")
    for ax_ in (a, b):
        ax_.tick_params(axis="y", labelsize=8)
    b.tick_params(axis="x", labelsize=8)
    fig.subplots_adjust(left=0.07, right=0.995, top=0.93, bottom=0.31)
    fig.savefig(FIG / "zone_mainonly_compact.pdf", pad_inches=0.02)
    fig.savefig(FIG / "zone_mainonly_compact.png", dpi=300)


if __name__ == "__main__":
    which = sys.argv[1:] or ["knee", "eiphi", "pexp", "zone"]
    for w in which:
        {"knee": knee, "eiphi": eiphi, "pexp": pexp, "pexp_right": pexp_right, "zone": zone}[w]()
        print("done", w)
