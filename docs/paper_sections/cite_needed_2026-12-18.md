# CITE-NEEDED research T218 (2026-12-18)

## 1. Ballal and Lefebvre 1973

### What the paper's equation is
main.tex l.333-338: Eq. (entrain) e_C(x) = 1 - exp[-(x - x_slot)/L_e], an exponential entrainment of core flow into the N2 wall film. The text already says "the growth law ... is our assumption". Ballal and Lefebvre do NOT give this law (checked below). What they give is film effectiveness vs x/s, mass-velocity ratio m, viscosity ratio and lip thickness. So the cite supports "slot-film physics / near-slot effectiveness", not the exponential form.

### Verified source (read in full text): Cranfield Report SME No. 4
- D. R. Ballal and A. H. Lefebvre, "A Proposed Method for Calculating Film-Cooled Wall Temperatures in Gas Turbine Combustion Chambers", Cranfield Institute of Technology, Report SME No. 4, June 1973. No DOI. [Verified: title page of the TU Delft repository copy, https://repository.tudelft.nl/file/File_da5cd719-5b58-4006-88f5-d3caf217f390 , fetched and run through pdftotext; page reads "Cranfield Report SME No. 4 ... June 1973".]
- Content verified in that text: near-slot region defined as x/s < 50; Nu correlations eqs (3)-(6); lip-thickness effectiveness eq (8) for 0.5<m<1.3: eta = 1.10 m^0.65 (mu_c/mu_m)^0.15 (x/s)^-0.2 (t/s)^-0.2 [exponent on m is OCR-garbled in my text ("mO"), prior note says 0.65, unconfirmed]; eq (9) for 1.3<m<4.0: eta = 1.28 (mu_c/mu_m)^0.15 (x/s)^-0.2 (t/s)^-0.2. A grep for "entrain" returned no hit. So the report carries the effectiveness-vs-x/s correlation, not an exponential entrainment law. Same finding as docs/literature/crn_architecture_citations.md l.9.
- Its reference 1 is "Ballal, D.R. and Lefebvre, A.H., The prediction of film cooling effectiveness in the near-slot region. To be published." (the clean-slot correlation lives there, see next).

### Verified journal paper (existence and metadata via Crossref; text not read, paywalled, ASME page returned 403)
- D. R. Ballal and A. H. Lefebvre, "Film-Cooling Effectiveness in the Near-Slot Region", ASME Journal of Heat Transfer 95(2), 265-266, May 1973 (2-page technical brief), DOI 10.1115/1.3450039. [Verified: Crossref API https://api.crossref.org/works/10.1115/1.3450039 returned this title, journal, pages 265-266, date 1973-05; and ASME listing https://asmedigitalcollection.asme.org/heattransfer/article-abstract/95/2/265/416705 appeared in search.]
- The candidate DOI 10.1115/1.3450041 in the brief is WRONG: Crossref resolves 10.1115/1.3450041 to "Similar Solutions for Laminar Film Condensation with Adverse Pressure Gradients", JHT pp. 268-270, a different paper [Verified, Crossref API]. Use .3450039.
- Abstract not retrieved, so which paper "carries the correlation" for the clean slot is [unverified] by text; by inference the SME 4 reference 1 points to a "near-slot" paper, which is probably this brief (title differs slightly: "prediction of" vs none) [Medium].
- Not found: 1972 ASME paper 72-WA/HT-24 under that title. The title you listed ("A proposed method for calculating film-cooled wall temperatures...") is the title of Cranfield SME 4 (1973), per the title page. I did not find a 72-WA/HT-24 record [unverified, not searched in depth].

### Which to cite
For "slot-film physics" the nearest verified sources are the Cranfield report (read) and the JHT brief (metadata only). The exponential growth law cites neither; keep "our assumption".

### BibTeX
```bibtex
@techreport{ballalProposedMethodCalculating1973,
  author      = {Ballal, D. R. and Lefebvre, A. H.},
  title       = {A Proposed Method for Calculating Film-Cooled Wall Temperatures in Gas Turbine Combustion Chambers},
  institution = {Cranfield Institute of Technology},
  type        = {Cranfield Report},
  number      = {SME No. 4},
  year        = {1973},
  month       = jun
}

@article{ballalFilmCoolingEffectivenessNearSlot1973,
  author  = {Ballal, D. R. and Lefebvre, A. H.},
  title   = {Film-Cooling Effectiveness in the Near-Slot Region},
  journal = {ASME Journal of Heat Transfer},
  year    = {1973},
  month   = may,
  volume  = {95},
  number  = {2},
  pages   = {265--266},
  doi     = {10.1115/1.3450039}
}
```

### Internal trail
- docs/specs/crn_stage_a.md l.188, 306, 434 (cites "Ballal & Lefebvre 1973", "citations doc A"; growth law "our assumption").
- docs/literature/crn_architecture_citations.md l.9, 31, 43; docs/literature/comrad_library.bib l.144 already has key ballal1973film (techreport SME No. 4); not in paper_ideal/references.bib.
- Search hits (Google-style snippets, not independent evidence): Cranfield SME 4 abstract matches the title page.

## 2. McDonald et al. and Philo et al.

### references.bib
- l.542 `mcdonaldEffectFuelTemperature2021`: @inproceedings, McDonald, Philo, Shahin, Gejji, Slabaugh, Lucht; "Effect of Fuel Temperature on Emissions and Structure of a Swirl-Stabilized Flame"; AIAA Propulsion and Energy 2021 Forum; year 2021; note "AIAA 2021-3480"; DOI 10.2514/6.2021-3480. Published conference paper with DOI. (Prior-work note confirms Aug 2021 virtual forum.)
- l.446 `philoEffectFuelTemperature2023`: @article, Philo, Shahin, McDonald, Gejji, Lucht, Slabaugh; "Effect of Fuel Temperature on the Structure of a High-Pressure Liquid-Fueled Swirl Flame"; Fuel 354, pp. 1-14, Dec 2023; DOI 10.1016/j.fuel.2023.129142. Published journal paper with DOI. (I did not re-verify the DOI online.)
- No bib entry exists for the manuscript.

### The two CITE-NEEDED comments (main.tex)
- l.340: Ballal and Lefebvre 1973 (section 1 above).
- l.359 (E1 bin, softplus term): "McDonald et al. manuscript citability (same flag as Sec. results_pm)". The text on that page cites only the programme report ascent67annual2022. The "manuscript" is the unpublished draft references/McDonald_EmissionSensitivity_FuelTemperature.txt, "Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature" (McDonald, Lucht, Shahin, Philo, Gejji, Slabaugh; Purdue; ASCENT 67). docs/literature/mcdonald_prior_work.md 1b: no journal, year, DOI or "in review" mark, with placeholders ("X.X ms", "XXX K", "Figs. 1(a) and ??"), so a draft. Content used: main-only heating results and the spray-pattern hypothesis. The "Sec. results_pm" flag was not located by grep of "CITE-NEEDED" in main.tex (only these two exist); it may sit in a section file.
- Status of facts: the 2021 AIAA paper is citable on its face; the manuscript is an unpublished draft, no DOI, no venue.

### ASME guidance
- Turbo Expo / ASME conference reference guide (https://www.asme.org/publications-submissions/proceedings/author-guidelines/elements-of-a-paper/references): fetched, lists formats for journal, book, chapter, conference, thesis, report; contains NO sentence on unpublished, submitted, in-press or private-communication references.
- ASME journal references page (https://www.asme.org/publications-submissions/journals/information-for-authors/journal-guidelines/references): fetched, no such sentence either.
- Only verbatim sentence found, from an old ASME information-for-authors copy hosted by Virginia Tech (https://scholar.lib.vt.edu/ejournals/JFE/ASME.htm, ASME J. Fluids Eng. era, undated, likely decades old, not current policy): "Acceptable references include: journal articles, dissertations, published conference proceedings, numbered paper preprints from conferences, books, reports available for the U.S. Government, submitted articles if the journal is identified, and private communications."
- The Turbo Expo author-resource pages (secure-platform) and the current "ASME Guide for Journal Authors" PDF were not opened. Current policy therefore [unverified].

## Open question for the user (2 lines)
1. Is the McDonald draft headed for submission with a journal named (so it could be cited "submitted to <journal>"), or is it internal only (cite the AIAA 2021-3480 paper and drop the draft)?
2. For the film paragraph, cite SME 4 (read, no DOI) plus the JHT 1973 brief (DOI), or keep the textbook only?
