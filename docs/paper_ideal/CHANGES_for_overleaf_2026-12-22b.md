# Follow-up after your merge, 2026-12-22 (against a6a563c, "hamburg 22:30")

Your merged main.tex compiles as it is: 13 pages, 0 undefined references, REFERENCES on p. 12 with no
float after it, no supplement pointers. The six figures and the bibliography on Overleaf match ours.
The ideal is now your text; the only differences are the six hunks of `diff_for_overleaf_2026-12-22b.diff`:

1. PDF metadata: full author list and the final title in `pdfauthor` / `pdftitle`; `\hypersetup{hidelinks}`
   so links print black. Title: "High-Pressure Swirl-Stabilized" (hyphens). Optional but recommended.
2. Intro typo: "how much of?? it can be attributed" -> "how much of it".
3. Table 2 footnote: the four cases whose main-line temperature (291-292 K) stands in for the missing
   mass-flow-weighted value, one of them in the 92-case slope set (content, from the data check T230).
4. Sec. 4.2: "softplus funtion.It is" -> "softplus function. It is".
5. Sec. 5.1: the 0.072 slope sentence completed and attributed to the saturating exponential (your version
   was a fragment: "... is 0.072. Calculating a day adjusted 95 % interval of 0.065-0.092.").

Adopted from your merge, no action: the author line "Ethan Labianca-Campbell", your wording in all
rewritten passages, the acknowledgments without the FAA disclaimer and the AI-use disclosure (T237
closed as struck), no FloatBarrier (not needed, verified by compiling your file).
