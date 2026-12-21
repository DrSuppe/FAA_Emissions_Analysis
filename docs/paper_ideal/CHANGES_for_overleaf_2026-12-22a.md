# Remaining changes for Overleaf, 2026-12-22 (against your 741e416, "Hamburg 21:30")

Base: your Overleaf main.tex at 741e416. Diff: `diff_for_overleaf_2026-12-22a.diff` (18 hunks). This is
the whole remaining difference; your merged wording of the earlier hunks is kept everywhere, and the
few places where my earlier diff had reworded a sentence of yours for style are reverted to your text
(film stations "about 100 / 180 / 220 / 500 mm", "only plays a role", the Fig. 5, Fig. 6 and Fig. 7
captions). Build: 13 pages, 0 undefined references, REFERENCES on p. 12 with no float after it.

## What the 18 hunks contain
1. Front matter: `pdfauthor` (all authors), `pdftitle`, `\hypersetup{hidelinks}` (links print black), title
   "High-Pressure Swirl-Stabilized". Nomenclature: the unused `EI_f` entry removed.
2. Supplement dropped (D49): every remaining "Supplement ..." pointer removed or converted (Table 1 caption
   sentence, Sec. 2.4 flag sentence, Sec. 3 reduction and era sentences, Table 2 caption, Sec. 4.1 precedent
   sentence now cites Novosselov 2006 and Fichet 2010, Sec. 4.3 "(not shown)", Sec. 4.4 pointers, Sec. 5.1
   pointers, "Supplement Fig. S3 shows ..." deleted, Sec. 5.6 full-table sentence deleted, Table 5
   pointers, Sec. 5.7 pointers). Your duplicated flag sentence in Sec. 2.4 (old and new version both
   present) is reduced to your new one. One availability sentence at the end of Sec. 4.4.
3. Table 2 (test matrix) footnote on the four substituted fuel temperatures (291-292 K).
4. Sec. 3: the fragment "With a range of 0.24 to 0.52 % from the ambient CO2 that ..." completed.
5. Sec. 4.2: "softplus funtion.It is" -> "softplus function. It is".
6. Sec. 5.1: "They rise to 35-60 % for the exponential" -> "They are 35-60 % ..." (two different fits, not a
   rise); "the baselines own value" -> "the straight line's own value" (baseline means the network
   elsewhere); the 0.072 slope attributed to the saturating exponential and its bootstrap interval
   sentence completed; "therfore" fixed. Fig. 3 caption: pointer sentence to Fig. 4 dropped.
7. Sec. 5.2: Zeldovich rate cited to Baulch 2005 only (Zeldovich 1946 and Lavoie 1970 dropped for the page
   count; the sentence loses nothing). Sec. 5.3: "increment" -> "slope". Sec. 5.4: "about 1.5 standard
   errors" (not deviations). Sec. 5.5: "and with 0.4-0.8" removed (it was McDonald 2021's value).
8. Sec. 5.6: "Its level" -> "The NOx level", "This RMS error", "The regression"; Table 4 caption tightened,
   Table 4 in footnotesize.
9. Table 5: `[t]`, caption shortened, long cells sparsened (every number kept), share row as three cells.
10. Sec. 5.7: new Table 6 (tab:mechanism) and the compacted prose, as in the earlier note; the duplicated
    pilot-alone sentence removed; surgical subject fixes.
11. `\FloatBarrier` before the Acknowledgments; the two acknowledgment proposals (FAA disclaimer with the
    AI-use disclosure, McDonald and Philo thanks): still yours to keep or strike (T237).

## Also upload
- The six figures (legibility pass, same sizes): crn.pdf, t115_knee_jetA.png, t164c_knee_compact.pdf,
  ei_phi_compact.pdf, pressure_exponent_right.pdf, zone_mainonly_compact.pdf (all differ from Overleaf).
- references.bib: optional. Yours already has the two new entries; ours differs only by the Undavalli
  article number `pages = {V03BT04A012}` and bib comments.
- No supplement.
