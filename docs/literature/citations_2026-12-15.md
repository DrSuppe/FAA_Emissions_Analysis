# Citations for T130, read 2026-12-15

Tags: [Verified] = seen in a fetched source today; [unverified] = recall or not seen.

## 1. Thermal NO (Zeldovich) rate

- Zeldovich, Ya. B. (1946), "The Oxidation of Nitrogen in Combustion and Explosions", Acta Physicochimica URSS 21, 577-628. Title, volume, pages [unverified] (recall). No DOI for the original. Crossref lists the English reprint in Selected Works of Y. B. Zeldovich, Vol. I (Princeton UP, 1992), chapter 25, DOI 10.1515/9781400862979.364; chapter 26 has a near-identical title (possibly the later monograph), so check the book before citing the DOI [unverified]. bib key `zeldovich1946acta`.
- Rate source: Baulch et al. (2005), J. Phys. Chem. Ref. Data 34(3), 757-1397, DOI 10.1063/1.1748524 [Verified: Crossref; PDF at https://srd.nist.gov/jpcrdreprint/1.1748524.pdf, text extracted]. Data sheet for O + N2 -> NO + N recommends
  k = 3.0e-10 exp(-38400/T) cm3 molecule-1 s-1, 1700-4000 K, uncertainty +-0.15 in log10 k [Verified]. Activation temperature **38,400 K** (E/R).
  The sheet's compilation: Monat/Hanson/Kruger 1979 38,370 K; Thielen/Roth 1984 38,300 K; Hanson and Salimian 1984 3.0e-10 exp(-38370/T), 2000-4000 K; CEC 1994 3e-10 exp(-38300/T) [Verified]. So "about 38,000 K" is fair; quote 38,400 K with Baulch. Hanson and Salimian itself was not opened (only via this table); I did not verify its book DOI, so I did not add a bib entry for it.
- Lavoie, Heywood, Keck (1970), Combust. Sci. Technol. 1(4), 313-326, "Experimental and Theoretical Study of Nitric Oxide Formation in Internal Combustion Engines", DOI 10.1080/00102206908952211 [Verified: Crossref]. Already in the bib as `lavoie1970cst`; no new entry. (Issue date Feb 1970.)

## 2. Fletcher and Heywood 1971

- Exists, DOI 10.2514/6.1971-123 [Verified: Crossref; 9th Aerospace Sciences Meeting, 25 Jan 1971; Crossref title is "A model for nitric oxide emission from aircraft gas turbine engines", singular "emission"]. Already in docs/paper_ideal/references.bib as `fletcherModelNitricOxide1971` without a DOI: add `doi = {10.2514/6.1971-123}`.
- NO2 formation in sampling probes: I found no Fletcher/Heywood reference on this. Not found in the searches run (one web search, one Crossref query); that is absence of evidence, not proof. Existing bib entries sae_arp1256 and sae_air4068 (probe factors) cover the sampling side.

## 3. GT2027 page limit

- Not found in the current kit. Pages read 2026-12-15: Turbo Expo 2027 Publication Schedule (https://dmd.secure-platform.com/a/page/Publication_Schedule: abstract 15 Oct 2026, full-length paper 21 Dec 2026, final 22 Mar 2027, conference 20-25 Jun 2027, Calgary), author resources index, Paper Quality Standards (https://aces.secure-platform.com/a/page/Help/author_resources/paper_quality), the GT2027 information-and-templates page, and the ASME author guidelines landing page. None states a number. The Paper Quality page only says "Keep the paper within the applicable ASME page limit and submission requirements" [Verified]. The fetch tool returns summaries, so a number may sit in a linked PDF/section I did not reach.
- A search snippet said "12 printed pages", unattributed to a page I could open [unverified]. ASME journal charge: excess beyond 12 journal pages at $200 per page (asme.org Publication Charges) is a journal rule, not a Turbo Expo conference rule [unverified for conference].
- asmeconf template (papers/2027_TurboExpo_Kayser_Emissions/asmeconf.cls, v1.43, 2025/04/21, "requirements as represented on ASME's conference web pages in 2025"): grep finds no page-limit setting or text. It only formats.
- Action: read the "Full-Length Paper Preparation" section in the GT2027 author portal in a browser, or ask the track organizer, before Dec 21.

## 4. ASTM D3343 hydrogen content (added T159, 2026-12-16)

- ASTM D 3343-95 (Reapproved 2000), "Standard Test Method for Estimation of Hydrogen Content of Aviation Fuels", ASTM International; local copy references/D3343.PDF [Verified: read in full 2026-12-16]. Underlying correlation: Bert and Painter, Chevron Research Co., 12 Jan 1973 (footnote 5 of the standard) [not read]. DOI not known.
- Taken: Eq. 1 (section 3.1, p. 1) with constant 10.56 and the G V term; Eq. 2 SI form (p. 2); worked examples 6.1/6.2 (13.93/13.94); Table 1 training means (section 4.1, p. 2); repeatability 0.03, reproducibility 0.10 (7.1), standard error 0.20 / 0.16 aviation (7.2, p. 3). Applied in scripts/fuel_hydrogen_d3343.py and docs/data/fuel_hydrogen_d3343.md (Jet A, HEFA, GS190 H/C). Edition is 1995(2000), not D3343-22.

## 5. Verification notes moved out of the bib (WP27, 2026-12-16)

The `note` fields below printed in the paper's reference list, so they were removed from docs/paper_ideal/references.bib and are kept here. They are open verification items, not resolved.

- `lu2020gt`: Author initials not read; confirm.
- `zeldovich1946acta`: Volume/pages from recall, not seen in a primary listing. English reprint: Selected Works of Y. B. Zeldovich, Vol. I, Princeton Univ. Press, 1992, DOI 10.1515/9781400862979.364 (Crossref title match, chapter 25; unverified that this is the same text).
- `baulch2005jpcrd`: O + N2 -> NO + N: k = 3.0e-10 exp(-38400/T) cm3 molecule-1 s-1, 1700--4000 K, uncertainty +-0.15 in log10 k. Author list beyond Cox from recall; check.
