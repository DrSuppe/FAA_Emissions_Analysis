# Changes for Overleaf, 2026-12-22 final (against your a6a563c)

Diff: `diff_for_overleaf_2026-12-22d.diff` (22 hunks). Supersedes 2026-12-22c. Build: 13 pages, 0 undefined references,
REFERENCES on p. 12 with no float after it, no supplement. Every change below was checked against a record before it
went in; the record is named in docs/paper_sections/quorum_2026-12-22.md and docs/paper_tracking/decisions.md D50.

## From the follow-up note b (unchanged)
PDF metadata and black links; "of??" typo; Table 2 footnote on the four substituted temperatures; "softplus funtion.It";
the 0.072 slope sentence completed.

## From the external review (D50)
- Sec. 5.4: "ln EI_NOx rises by 0.21-0.29 per 100 K" (no %, these are ln units).
- Sec. 4.3: after "q = 2": "The configured wall areas are 2.54 times smaller than the geometric ones (Table 5), so this
  equals a multiplier of 0.79 on the geometric areas."
- 58 % on the 89 common cases in the abstract, Sec. 5.7 and the conclusion (Table 6 keeps 57 on the 92-case set once).
- Abstract, Sec. 5.2, conclusion: "By a stoichiometric thermal-NO estimate, the response to the fuel's sensible heat
  corresponds to about 30 to 40 % of this increase."
- Sec. 5.3 and conclusion: the "20 to 45 % would transfer to another day" claim withdrawn; "Only one test day holds
  both temperature levels, so how much of this fall transfers to other days is not established." The margin sentence
  is now conditional ("Were the fall only 20 % ...").
- "apparent" pressure exponent in the abstract, Sec. 5.5 ("uncorrected for the T3 difference") and the conclusion.
- Conference dates June 21-25, 2027 (ASME event page). Typos: HEFA-SPK, "the heating values are", "a factor of ten"
  -> see below, "consistent with the measurements".
- Two garbled sentences in your 22:30 text repaired: Sec. 2.2 "In the same order with a range o heating values" and
  Sec. 5.2 "oxygen atoms almost double the activation temperature, with a range ofrmal-NO rate" (a stray paste).

## From the Codex quorum (two independent reads against the data and records)
- Sec. 2.2: HEFA heating value "44.02 (2025) or 44.108 (2026)" instead of 44.064 (their mean); sensitivity
  "< 0.001 percentage points against the reference values of Table 1".
- Sec. 2.2: "sparged with nitrogen" (McDonald 2021: at least 30 minutes, so not "briefly").
- Sec. 2.4: "Each FTIR window holds typically 30 spectra at 1 Hz, most between 20 and 100." replaces "Samples were
  collected over 54-143 s" (that range is the stand-log file length of the 2025-2026 days, F2).
- Sec. 3: flag-removal check "(not for GS190, whose windows all hold fewer than 30 spectra)".
- Sec. 4.1: unmixedness "interpolated linearly in the fuel temperature of each section" (the code evaluates the law per
  section); "about ten times below the measured values" instead of "below the detection threshold" (the record is a
  model/measured CO ratio of 0.107).
- Sec. 4.3: one sentence: "The reacting air itself carries the logged ambient humidity, whereas the reduction assumes
  dry air." (the network uses the logged humidity, 0.3 to 2.6 mol % water).
- Sec. 5.1: "With the drift-flagged and short-window cases removed, 62 cases ..." (all five flags leave 54 cases);
  UHC "stays small, with a median of 0.035 g/kg in the matched band" (the old 0.03-0.08 range held 30 of 92 cases).
- Sec. 5.5: "Sixteen cases near 2 MPa were recorded on three test days at the 589 K level, two Jet A days with different
  facility configuration codes and one GS190 day, and matched to 1 MPa cases from other days." (no 1 MPa case was run
  on those days; the CONFIG codes have no legend, so "injector" is gone); "day and configuration code".
- Sec. 5.7: baseline "reproduces the measured levels on the calibration set"; "mass-flow-weighted pilot fuel temperature
  stayed between 312 and 345 K"; "at about the same phi"; Table 6 "measured +7.2" (carbon-balance values of cases 244
  and 245); "screening reference of 1.26 (the two-mode parameters with the bin switched off)"; "1.49 ... a value that
  includes the one 2 MPa case in the hot bin"; Table 5 "kappa_d within about 4 %".

## Open for you (board)
T264 page count; T265 CRITICAL: were the 2021 "Jet A" days really Jet A (McDonald 2021 burned GS190 at matching
conditions)?; T266 hardware statements with no record; T261 what the CONFIG codes mean; T251 Murdock vs subcooled;
T267-T269 analyst recomputes and model-description details (no text yet).

## Back to 13 pages (no content change)
- About twenty sentences in Secs. 5.5 to 6 joined or trimmed of connective words (no number, qualifier, citation or
  claim removed; checked by a number-multiset and citation comparison against the previous version).
- Figs. 4 and 6 set at 0.9 of the column width (their lettering stays above 7 pt).
- Two Table 6 row labels shortened; the Table 5 lean-end pointer to Sec. 5.3 dropped (the section number follows).
