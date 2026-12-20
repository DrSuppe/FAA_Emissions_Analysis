# Codex instance 1, final referee read of the imported Overleaf version (2026-12-20, read-only, high effort)

Note: Codex recomputed several numbers from the stored reduction and calibration files; its data-consistency findings (pressure pairs 12 vs 14, GS190 and lean case counts 19/21 and 43/44, 90 vs 92 CO cases, H/C 1.89 vs 1.8995) are NOT yet verified by the architect and are listed as user decisions in the pass synthesis.

**Referee recommendation — major revision as written, potentially minor revision after a focused cleanup.** I see no reason to reject the experimental contribution. The biggest remaining risks are reproducibility, inconsistent case selection and a stronger mechanistic interpretation than the evidence supports.

I read the full manuscript and supplement, checked the bibliography and rendered figures, and independently checked several numbers against the stored reduction and calibration results. No files were modified.

Line numbers below refer to `main.tex`. **S** denotes `supplement.tex`, **B** denotes `references.bib`.

## 1. Findings that could trigger major revision

### 1.1 The network cannot be reconstructed from the paper

**L324, S324–338, S342–345**

> “The flow-field inputs \(r_p\), \(b\) and the zone volumes are assumed from literature brackets.”

These are among the most influential inputs in the sensitivity analysis, yet their actual values are missing from both documents.

**Fix:** Add one sentence to S3 using the configured values I checked.

> The flame zone occupies 40% of the window volume, split between recirculation, main, primary pilot and secondary pilot in proportions 0.40, 0.30, 0.15 and 0.15. We set \(r_p=b=0.50\) and the window and metal wall temperatures to 900 and 600 K.

Also state that pilot air is allocated in proportion to pilot fuel flow.

### 1.2 The pilot comparison changes two things simultaneously

**L456, also L120, 171, 493**

> “The two fits therefore bracket the attribution, 57% above and about 40% below.”

The shared-pilot fit holds \(r_m=0.082\). The constant-pilot fit frees it and obtains 0.097 (S389). The difference cannot be attributed uniquely to pilot unmixedness. Moreover, S393 says the latter fit was never evaluated for pilot-only NOₓ or lean CO.

**Fix:** Call these *two sensitivity cases*, explain the simultaneous change in \(r_m\), and remove “bracket the attribution.” Retain the approximately 2 g/kg contribution as a conditional zone-budget observation.

### 1.3 The pressure-pair count is inconsistent with the stated selection rule

**L395, S670–672**

> “Of the 16 cases near 2 MPa, 12 have such a match.”

Applying the published tolerances to the current 262-case reduction gives **14 matches**. GS190 cases 309 and 311 match cases 295 and 297, respectively. Those two low-pressure partners were absent from the older analysis inventory.

The GS190 exponent changes from 0.428 to 0.426, so the rounded result survives.

**Fix:** Either explicitly document the earlier inventory and exclusions or update the count, GS190 uncertainty and pressure figures. Also distinguish individual partner matches from averages per high-pressure case.

### 1.4 The central sensible-heat attribution is too categorical

**L491, also L120, 371, 376, S653–657**

> “Between one third and two fifths of this increase comes from the fuel's sensible heat.”

The calculation compares a local stoichiometric thermal-NO rate sensitivity with an integrated exhaust NOₓ emission index. S657 explicitly calls that comparison indicative. It also gives alternative sensitivities reaching about half or more of the measured rise.

**Fix:** Throughout, use “A stoichiometric thermal-NO estimate gives about one third to two fifths of the observed increase.” Replace “The remainder must come from” at L371 with “The remaining increase suggests changes in where and how the fuel burns.”

### 1.5 The sampling history needs one more disclosure

**L220, 224, 255, 259**

> “The probe was a water-cooled blunt-body probe with five 0.38 mm (0.015 in) holes at the sampling plane.”

The cited [2022 ASCENT report, p. 5](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf#page=5) describes replacing an earlier probe because of concerns about choking and condensation. Your database starts in 2020.

**Fix:** Identify which retained campaigns used which probe, or explicitly state that old-probe measurements were excluded. The newly added uniformity caveat addresses spatial sampling but leaves this historical issue open.

## 2. Abstract, introduction and conclusion

| Lines | Problem | Concrete fix |
|---|---|---|
| **120, 491 vs 346** | The 44–48% rise reads like a direct measurement. Raw means give 29%, day-adjusted means 42%, smooth fits 44–48%. | Say “day-adjusted smooth fits give a 44–48% increase.” |
| **120, 491 vs 364, 376** | The lean 35–45% CO fall immediately follows a rate per 100 K, implying the same denominator. | Add “over 366–589 K” to the lean result. |
| **120, 171, 493 vs 452** | The 71–81% recovery sounds like a general result. It comes from four GS190 points on one day, evaluated above 427 K. | Add “on one GS190 main-only series above 427 K.” |
| **171, 493 vs 324, 476** | The introduction drops the provisional qualification. The conclusion attaches it grammatically to the 31% baseline alone. | State once in each that **all network results are provisional**. |
| **495 vs 120, 395** | The conclusion again loses the 589 K pressure qualification. | Write “the Jet A pressure exponent of 0.5–0.6 measured at 589 K.” |
| **120, 171 vs 263, 344, 383** | “Differ … only within the measurement uncertainty” suggests equivalence. GS190 also uses a different \(\phi\) band. | Say “No fuel difference was resolved against same-era Jet A.” |
| **163 vs 165, 169** | “No study at matched equivalence ratio has compared Jet A with a HEFA-SPK” is far too broad, especially given the cited soot study and [Griebel et al.](https://elib.dlr.de/212814/1/2024_Griebel_GTP-24-1406_author_final.pdf). | Restrict novelty to **fuel-temperature-dependent gaseous emissions** at matched global equivalence ratio in this injector class. |
| **163 vs B38–45** | “A drop-in fuel therefore has to satisfy these limits” assigns engine certification requirements to the fuel. | Write “The engine must continue to meet these limits when operated on a drop-in fuel.” See [14 CFR §34.23](https://www.law.cornell.edu/cfr/text/14/34.23). |
| **169 vs 167, 224** | Calling previous measurements from this same rig “independent” invites questions about overlapping data. | Separate external studies from earlier COMRAD results and disclose any reused campaigns. |
| **491 vs 348** | “Across the fitted response functions” includes the straight line, which gives 38%, outside the quoted 50–70%. | Change to “Across the nonlinear fits.” |
| **493 vs 452, 458** | The final explanation for why the mechanism is unproven misses the strongest reason. Main-only heating cannot identify the underlying main-side mechanism. | End with “The main-only series identifies a main-side response but cannot distinguish near-stoichiometric pockets from other changes in the main flame.” |

## 3. Numerical and nomenclature inconsistencies

### Numerical findings

| Lines | Problem | Concrete fix |
|---|---|---|
| **424, 426, S607–610** | Two-mode bias/RMS use 21 GS190 and 44 lean cases alongside baseline counts of 19 and 43. | On the common cases, I obtain **−0.22 / 0.24** for GS190 and **−0.39 / 0.48** for lean. Update both tables and dependent text, or give separate counts. |
| **194–211, S122–146** | The stored reduction uses Jet A \(H/C=1.89952\) and LHV 43.18 MJ/kg. The table reports 1.89 and 43.243. HEFA also uses 44.02 for 39 cases. | Distinguish certificate properties from actual reduction inputs. Explain the small legacy-property difference without implying a recalculation. |
| **235, 241, 244 vs 214, S437** | Five temperatures are marked unavailable, yet four have recovered main-line temperatures near 291 K and enter later analyses. | Keep the five missing logged averages, but disclose the four main-line substitutions in the footnote. |
| **338, 344–348, S437–439** | The stated 204-case pressure band excludes two of the four hot Jet A points used for the raw means. The pooled slope also includes one 2 MPa case. | Identify the 204-case descriptive set, 92-case pooled slope and 89-case day-offset fit separately. State the pressure exception explicitly. |
| **344, 353, 364, S437** | “90 with a CO value” conflicts with the current reduction, which contains positive CO for all 92 slope cases. | Name the two analytical exclusions. Identify the CO sample separately in Fig. 3. |
| **224 vs 344, S177, S458** | The main text defines a flag as drift. The 62-case sensitivity test excludes drift **or short windows**. | Write “After excluding drifting cases and windows with fewer than 30 valid spectra…” |
| **348, 360, S487 vs Fig. 4** | Text gives 443 K. The plotted annotation says **444 K**. | Harmonize to 444 K or use approximately 445 K throughout. |
| **311 vs 471** | The softplus gives \(f=0.0017\) at 366 K and remains positive below it. Table 5 says exactly zero by construction. | Replace both occurrences of “zero” in that row with “negligible.” |
| **376 vs S718, S731** | The lean CO argument deducts a sensible-heat factor of 0.883. Table S10 gives 0.88 for nominal cases but **0.99 for the lean case**. | Label 0.883 as an assumed transfer from nominal conditions and identify the lean sensitivity. |
| **383 vs 263, 277, S249** | A log CO excess of 0.15 lies outside the quoted ±0.10 one-standard-error budget. | Replace “lie inside the uncertainty budget” with “are not statistically resolved.” |
| **435, 454 vs S399, Fig. 7a** | The zone-budget pair is described as 366–589 K but actually uses 363–588 K. | Write “nominally 366–589 K (actual 363–588 K).” |
| **395 vs S670–674** | The 0.011 maximum \(\Delta\phi\) describes averaged partners. Individual accepted pairs reach approximately 0.0146. | Specify partner averaging in S6 and the meaning of Fig. 6 error bars. |
| **479, S707 vs 348** | The 100–190 K subcooling margin is presented without its essential 450 K reference temperature. | Insert “at 450 K.” |

Two smaller but real numerical issues deserve attention:

- **L376** — The \(0.7f\) CO estimate requires the original main stream to contribute 70% of total CO. A 70% fuel share alone does not establish that. Use \(f\,EI_{\mathrm{CO,main\,contribution}}/EI_{\mathrm{CO,total}}\), or retain the conservative upper limit \(f\).
- **S235** — The quoted exhaust ranges of 77–268 ppm NO and 26–431 ppm CO are plainly narrower than the recorded extrema. Identify the population and percentile range used.

### Nomenclature and definitions

| Lines | Problem and fix |
|---|---|
| **134, 163** | HEFA-SPK expansion changes hyphenation. Use “synthetic paraffinic kerosene from hydroprocessed esters and fatty acids” consistently. |
| **136, 141, 156, 257** | Two global equivalence-ratio symbols and inconsistent total-fuel subscripts. Keep \(\phi\) and use \(\dot m_{f,total}\) consistently. |
| **140 vs 186, 214** | “Mass-fraction-weighted” versus “mass-flow-weighted.” Use the latter throughout. |
| **149, 289, Fig. 2** | The diagram still uses \(S_0,S_1\) and \(r_{\mathrm{back,main}}\). The text uses \(S_{366},S_{589}\) and \(b\). Define the mapping in the caption if redrawing is impractical. |
| **Fig. 2, S266–274** | Diagram shows three main bins. The quadrature includes three burning nodes and an extinguished node. Label these “3 burning bins” and explain the additional tail node. |
| **110, 169, 294–299, 332** | CRN and CFD are unexpanded. \(x_{\mathrm{slot}}\) and \(J\) lack explicit definitions at first use. Expand the acronyms and define the slot coordinate and mean Huber objective. |
| **253 vs S170** | The NOₓ mass convention appears only in the supplement. | Add “NOₓ is reported as NO₂ equivalent” to L253. |

## 4. Structural and editorial slips

- **L83** — “High- Pressure Swirl Stabilized Flames.” Change to **“High-Pressure Swirl-Stabilized Flames.”** Synchronize the different PDF title at L50.
- **L117–120** — The abstract exceeds the template's stated 200-word target. Cut roughly 40–50 words by combining the short mechanism sentences.
- **L216–220** — Delete `\subsection{Combustor}` at L218. It leaves Diagnostics empty and duplicates L175.
- **L220** — **“(setpoint to be added)” remains in the submission.** Supply the verified vessel temperature or remove the placeholder. The 191 °C line temperature does not establish the vessel setpoint.
- **L220, 253 vs B594–610** — The SAE references exist in the bibliography but are never cited. Add `\cite{saeARP1256}` and `\cite{saeARP1533}`.
- **L311** — Duplicate “fuel” and duplicate definition of \(T_{fm}\). Rewrite below.
- **L332** — “It leaves \(S_{589}\) unidentified” follows the sentence about recovering the baseline, where that parameter *is* identified. Replace “It” with “The fitted two-mode network.”
- **L366** — “The remaining exhaust species follow the NOₓ increase” immediately precedes several decreasing trends. Replace with “The NOₓ increase accompanies changes in the other exhaust species.”
- **L373–376** — “What the Data Alone Show” includes a fitted share and a model-derived sensible-heat correction. Rename to “Measurement Constraints on the Mechanism.”
- **L452 vs B838–845** — “As the programme concluded” overstates agreement. [The cited presentation, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8), assigns an approximately 2 g/kg offset to pilot heating. Distinguish that offset from your unresolved slope difference. The 72% summary is on slide 25, not 24.
- **L462 vs S528–543** — Table S7 is described as the “complete limits list” but omits several limitations in Table 5. Change to “Additional limitations appear in Supplement Table S7.”
- **L500** — The acknowledgment credits high-speed imaging equipment, although no high-speed imaging measurements are described in this paper. Clarify whether this refers to the illustrative image in Fig. 1.
- **S121–147** — Table S1 visibly runs past the bottom of printed page 10, cutting off fuel-property footnotes. Make it a `table*` or shorten the caption substantially. I verified this in the rendered :codex-file-citation{path="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/docs/paper_ideal/supplement.pdf" purpose="source"}.

## 5. Three length-neutral rewrites

### L120 — Abstract, network result

> In the provisionally calibrated network (wall-area correction pending), the near-stoichiometric main-fuel share increases Jet A slope recovery from 31 to 57% with shared pilot unmixedness and to about 40% in a constant-pilot refit.

### L311 — Definition immediately after Eq. (2)

> of the main fuel burns in a single bin at \(\phi=1\), with its stoichiometric air requirement and the main bank's residence time and recycle fraction. Here \(T_{fm}\) denotes the main-circuit fuel temperature.

### L456 — Zone-budget comparison

> Between the two budget cases, the near-stoichiometric bin contributes about 2 g/kg in both fits (2.2 of 3.05 g/kg with separate pilot unmixedness and 1.9 of 4.83 with shared unmixedness). The pilot contribution falls from 3.0 to 0.9 g/kg, compared with 2.2 in the baseline.

## TOP 5 for the last hour

| Rank | Action | Effort |
|---|---|---:|
| **1** | Reconcile pressure-pair selection, hold-out denominators and the 92/89-case populations. | 15 min |
| **2** | Supply missing network inputs and qualify the simultaneous pilot and recirculation changes. | 10 min |
| **3** | Reconcile actual reduction properties, temperature substitutions and probe history with the methods. | 10 min |
| **4** | Tighten abstract and conclusion around the fitted rise, sensible-heat estimate, lean CO interval, GS190 test and 589 K pressure exponent. | 15 min |
| **5** | Remove the empty heading and placeholder, repair Eq. (2)'s prose, correct Fig. 2 terminology and fix the clipped supplement table. | 10 min |

**Total: 60 minutes.** I would spend the hour on these corrections and leave the network recalibration for the next revision.