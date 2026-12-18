# Compact figures 4-7 (T213), 2026-12-18

Code: `scripts/paper_figures/fig_compact.py` (one file, `knee|eiphi|pexp|zone`; imports `_style.py`; no model runs). Heights measured with `\sbox`/`\ht` in a one-page ASME test file (class, options and preamble copied from main.tex; since deleted). Layout widths in main.tex: `\textwidth` = 542.0 pt (7.50 in), `\columnwidth` = 257.3 pt (3.56 in). Figures are drawn at 6.75 in / 3.25 in and scaled by 1.11 / 1.10 on the page, same as the old ones. Figure numbering in main.pdf not checked via text search (labels: knee_days, ei_phi, pressure_exponent, zone_mainonly; the task numbers them 4-7).

| Fig | Old height (in, on page) | New height (in) | Change | Proposed line |
|---|---|---|---|---|
| 4 knee | 2.01 (figure*, 7.5 wide) | 1.91 (one column, 3.56 wide) | half the page area | `\begin{figure}[t]` ... `\includegraphics[width=\columnwidth]{Figures/t164c_knee_compact.png}` |
| 5 ei_phi | 4.00 | 2.36 | -41 % | `\begin{figure*}[t]` ... `\includegraphics[width=\textwidth]{Figures/ei_phi_compact.pdf}` |
| 6 pressure_exponent | 3.57 | 2.10 | -41 % | `\begin{figure*}[t]` ... `\includegraphics[width=\textwidth]{Figures/pressure_exponent_compact.pdf}` |
| 7 zone_mainonly | 2.34 | 1.39 | -41 % | `\begin{figure*}[t]` ... `\includegraphics[width=\textwidth]{Figures/zone_mainonly_compact.png}` (PDF twin also written) |

Total: figure* height drops 1.64 + 1.47 + 0.95 = 4.06 in, plus Fig 4 moving from a 2.0 in full-width slot to 1.9 in in one column (about 1.0 in of full-width height). Saving about 5 in of page height, roughly half a page. [Medium: depends on float placement.]

## Panels
- Fig 4: the two day panels merged into one (both days overlaid, colours = day, same as histogram), histogram kept. Nothing dropped; the 68 % bands, breaks (400, 444 K, recomputed with seed 0 and asserted equal to the stored `t164c_knee_sweepdays.csv`) and linear fits are all still drawn. Days overlap in the same T range, so the overlay is busier; if too busy, use full width at 1.1 in instead (say so and I make it).
- Fig 5: all six panels kept (NOx and CO each at three levels; each adds data). Shared axes, titles tightened, legend moved inside the CO/478 panel, slope numbers coloured by fuel at the lower right of the NOx panels.
- Fig 6: both panels kept (left shows the raw ln-ln pairs, right the exponent and its scatter; left is arguably redundant with right since the slope of each line is the right-panel value, so panel (a) could be cut to reach a single column at 3.5 in x 2.0 in if you want, not done). Panel titles removed (caption already describes them).
- Fig 7: both panels kept. Panel titles removed (caption covers them). Legend in a column between the panels; panel (b) legend replaced by direct line labels. x tick labels shortened ("base", "2-mode"). Panel (b) now uses the `_style` fonts, not the default matplotlib ones, so it matches figures 1-3. Panel (a) input includes the d37a rmfix CSVs under `~/.claude/jobs/c4ca384d/tmp/d37a_zone` (outside the repo; copy them in if that directory is cleaned).

## Proposed captions (main.tex untouched)
- Fig 4: "Jet A NO\textsubscript{x} against fuel temperature at $\phi$ = 0.47--0.51 on the two continuous sweep days (left; solid: two-segment fit, dashed: straight line, shaded: 68 % interval of the break) and distribution of the break from resampling cases within each day and pooled (right). Breaks fall near 400 and 443~K and move between days, so this shows a flattening, not a located transition."
- Fig 5: "Measured EI\textsubscript{NOx} and EI\textsubscript{CO} against equivalence ratio at three fuel-temperature levels. Lines are fits to the filled points (p\textsubscript{4} 0.9--1.1~MPa) with slopes in g/kg per 0.1~$\phi$; open markers lie outside this pressure band and are not fitted." (original was one line; this adds what the legend lost, shorten if wanted)
- Fig 6: caption can stay as is, minus "Left panel / Right panel" wording only if you like; it still applies exactly.
- Fig 7: unchanged apart from the labels: legend entries read "main only", "both circuits heated", "two-mode", "baseline" in (b); the caption's first sentence of (a) is unaffected. Possible trim: drop the last sentence of (b) into the text (Sec. results_model already says it).

## Checks and caveats
- Smallest text is 5.5 pt as drawn, about 6.1 pt on the page (Fig 5 slope numbers, Fig 7 labels). ASME has no hard minimum I could verify; the single-column and 8 pt target of the brief is met only by Fig 4 (6-8 pt drawn). [Low: not checked against ASME guidance.]
- Fig 4 recomputation takes about 1.5 min of CPU (bootstrap only, stored inputs).
- Confidence: heights [Verified by TeX \ht]; legibility judged from 200 dpi renders only [Medium].

## Fig 6 right panel only (F4)

- Mode: `.venv/bin/python scripts/paper_figures/fig_compact.py pexp_right` (same data, fonts, colours, markers as `pexp`; legend 7 pt).
- Files: `docs/paper_ideal/Figures/pressure_exponent_right.pdf` and `.png` (300 dpi).
- Drawn size: 3.25 x 2.2 in canvas, 3.23 x 2.16 in after tight bbox (PNG 969 x 649 px). Checked visually: nothing clipped.
- Proposed LaTeX (replaces the figure* block at main.tex line ~454-459):

```latex
\begin{figure}[t]
\centering
\includegraphics[width=\columnwidth]{Figures/pressure_exponent_right.pdf}
\caption{Pressure exponent of NO\textsubscript{x} per matched 2~MPa case at $T_\mathrm{fuel}$ = 589~K, against the pair-mean $\phi$. Colour indicates fuel. The dashed line is the fuel mean, and the band is the formal uncertainty.}
\label{fig:pressure_exponent}
\end{figure}
```

Note: the text cites the figure for the matched cases (injector configuration, open markers); with the left panel gone, those details live only in the text.
