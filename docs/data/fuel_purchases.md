# Fuel purchases and certificates of analysis (ToDo T103)

Source folder (read-only): `/Volumes/projects/FAA-HFC/Purchasing/PurdueAviation/`. Extracted 2026-12-13.
Text-layer PDFs (read with pdftotext): `Fuel_20240320.pdf`, `PurdueAviation_20220913.pdf`.
Scanned PDFs (no text layer, no OCR installed; read by eye from page renders, so transcription error is possible, [Medium]): both COAs, `PurdueAviation_20251106.pdf`, `PurdueAviation_20261012.pdf`.
All fuel bought is "Fuel - Jet A w/additive" from Purdue Aviation, 1630 Aviation Drive, West Lafayette IN, billed to Zucrow Lab. No HEFA purchase appears in this folder (HEFA in `cases.csv` comes from elsewhere).

## Table 1: deliveries

| Delivery date | Fuel | Quantity | Lot/batch | Vendor | Unit price (adj. incl. IN excise) | Total | Meter (truck 20-2/24-1) start - end | Source file (page) |
|---|---|---|---|---|---|---|---|---|
| 2022-04-20 16:31 | Jet A w/additive | 150.00 gal | none shown | Purdue Aviation | $6.29/gal ($6.09 + $0.20 tax) | $943.50 | 523015 - 523165 | PurdueAviation_20220913.pdf (invoice 2022-76287) |
| 2022-07-05 10:50 | Jet A w/additive | 100.00 gal | none shown | Purdue Aviation | $6.96/gal | $696.00 | 541875 - 541975 (tail N80) | PurdueAviation_20220913.pdf (invoice 2022-85369) |
| 2024-03-20 15:56 | Jet A w/additive | 131.00 gal | none shown | Purdue Aviation | $5.37/gal ($5.17 + $0.20) | $703.47 | 683612 - 683743 | Fuel_20240320.pdf p1 (invoice 2024-153871) |
| 2025-10-29 10:37 | Jet A w/additive | 200.00 gal (handwritten ticket "~200 gallons") | none shown | Purdue Aviation | $4.82/gal ($4.62 + $0.20) | $964.00 | 964541 - 964741 (ticket agrees) | PurdueAviation_20251106.pdf p2 (invoice 2025-224384), p3 (fuel ticket), p1 cover |
| 2026-10-12 10:55 | Jet A w/additive | 200.00 gal (ticket "~175-200 gal") | none shown | Purdue Aviation | $7.32/gal ($7.12 + $0.20) | $1,464.00 | 5236811 - 5237011 (meter 24-1; ticket agrees) | PurdueAviation_20261012.pdf p1 (invoice 2026-264227), p2 (ticket), p3 (request email 2026-10-12) |

Other files: `PurdueAviation_20240422.xlsx` is a Purdue requisition form whose filled cells repeat the 2024-03-20 purchase (Jet-A, 131 gal, $5.17, $677.27 subtotal, form date serial 45404 = 2024-04-22). `PurdueAviation_20261012.xlsx` repeats 2026-10-12 (200 gal, $7.32, $1,464.00, date serial 46308 = 2026-10-13). `PurdueAviation_20220913.xlsx` repeats the two 2022 charges ($943.50, $696.00). Spreadsheet quantity cells were read as raw numbers, not as rendered form.
Account-balance hint: the 2025-10-29 invoice states "Balance: $2,097.57 as of 10/29/25"; after this $964.00 that leaves $1,133.57 unexplained by any file here (the 2024-03-20 invoice showed a $1,276.57 balance), so one or more other deliveries between 2024-04 and 2025-10 may exist but are not documented in this folder [Low]. This matters for the 2025 totaliser check.

## Table 2: COA values (AmSpec LLC, Plainfield IL; Phillips 66 pipeline-terminal tank, not a Purdue lot)

Both COAs certify the terminal tank Z61 (Buckeye Pipeline, Indianapolis), not the truck or the Purdue tank filled. Linkage to the deliveries above is by date and supplier chain only, not by any lot number shared with the invoices [Medium].

| Property (method) | Units | Spec | COA A: 2024 sample | COA B: 2025 composite (sample -013) |
|---|---|---|---|---|
| Source file, page | | | PurdueAviation_COA_20240320.pdf p1 | PurdueAviation_COA_pg1_20251029.pdf p1 and ..._pg2_... p2 |
| Job no., report no. | | | 136-24-00358 / 3003674 | 136-25-01543 / 4217239 |
| Vessel, client ref. | | | Z61 (BPL-con-182-071-W), Phillips 66 - 227433 | Tk Z61 (BPL-con-182-262), Phillips 66 / TBD |
| Date sampled / tested | | | 03/05/24 (version 05 Mar 2024 23:28) | 10/02/25 (version 02 Oct 2025 22:52) |
| Density @15 C (D4052) | kg/m3 | 775-840 | 813.0 | 813.6 (p2); layer samples upper 813.5, middle 813.6, lower 813.6 (p1) |
| API gravity @15 C (D4052) | deg | 37-51 | 42.4 | 42.2 (composite); layers 42.3, 42.2, 42.3 |
| Total aromatics (D6379) | %vol | max 26.5 | 16.5 | 16.7 (p1) |
| Total sulfur (D4294) | %wt | max 0.30 | 0.0112 | < 0.0017 (p1) |
| Mercaptan sulfur (D3227) | mass% | max 0.003 | < 0.0003 | < 0.0003 (p1) |
| Distillation 10 / 50 / 90 / FBP (D86) | deg C | 10%: max 205; FBP max 300 | 176.0 / 214.1 / 259.8 / 280.8 | 179.6 / 220.3 / 264.5 / 288.6 (p1) |
| Residue / recovery / loss (D86) | %vol | max 1.5 / - / max 1.5 | 1.5 / 98.3 / 0.2 | 1.2 (p1) / 98.1 / 0.7 (p2) |
| Flash point TCC (D56) | deg C | min 38 | 42.0 | 43.0 (p2) |
| Freezing point (D5972) | deg C | max -40 | -46.7 | -47.9 (p2) |
| Viscosity @ -20 C (D7042) | cSt | max 8.0 | 5.320 | 5.870 (p2) |
| Net heat of combustion (D3338) | MJ/kg | min 42.8 | 43.227 | 43.243 (p2) |
| Smoke point (D1322) | mm | min 18 | 21.6 | 20.1 (p2) |
| Naphthalenes (D1840) | %vol | max 3.0 | 0.63 | 0.16 (p2) |
| Acid number (D3242) | mg KOH/g | max 0.1 | 0.001 | < 0.001 (p1) |
| Copper corrosion (D130) | rating | - | 1B | 1A (p2) |
| Existent gum (IP 540) | mg/100 ml | max 7 | 3 | 5 (p2) |
| JFTOT (D3241) dP / tube rating | mm Hg / nm | 25 / 85 | 0 / 5 | 0 / 12 (p2) |
| MSEP (D3948) | rating | min 85 | 96 | 100 (p2) |
| H/C ratio or hydrogen content | - | - | not listed | not listed |

Not on either COA: hydrogen mass fraction, H/C, carbon content, additive package, lot number matching a delivery. The carbon-closure fuel composition therefore cannot be checked against COA hydrogen; only density, net heat of combustion and aromatics are available.

## Reading for the drift question (F19: +4.6 % step in carbon-closure phi at 2025-09-30)

1. Density: COA A (sampled 2024-03-05) 813.0 kg/m3 vs COA B (sampled 2025-10-02) 813.6 kg/m3: +0.6 kg/m3 = +0.07 % (arithmetic from the two COA pages). Net heat of combustion 43.227 vs 43.243 MJ/kg (+0.04 %). A +4.6 % step is about 60 times larger than the density change, so the certified bulk properties do not explain it [High, on the numbers].
2. Timing: the only 2025 COA is sampled 2025-10-02, two days after 2025-09-30, and it describes a terminal tank, not the Z61 tank-to-lab chain on 09-30. No COA exists for the fuel in use on 09-30 or earlier in September, so a lot change at 09-30 can be neither shown nor excluded from these files [Medium]. No lot number appears on any invoice.
3. No 2025 delivery is documented before 2025-10-29, yet `cases.csv` has Jet A tests on 2025-09-30, 10-07 and 10-22. Those tests burned fuel bought earlier than any file here (see the $1,133.57 balance hint above), so a lot change near 09-30 is plausible but undocumented [Low]. Asking Purdue Aviation for the invoice history 2024-04 to 2025-10 would settle it.
4. Aromatics 16.5 vs 16.7 %vol and distillation shifted +3.6 to +5.8 C (10-90 %, COA A vs B): a slightly heavier cut in 2025, small, consistent with the +0.6 kg/m3 [Medium]. If the closure code uses a fixed fuel H/C or LHV, a lot-to-lot change of this size moves it by well under 1 % [Low, no calculation done here].
5. Totaliser check, quantities: purchased in the 2025 campaign (2025-09-18 to 2025-11-12): 200 gal documented (2025-10-29), which is after four of the seven test days; 2026 campaign (2026-10-12 to 10-22): 200 gal documented, delivered 10-12 at 10:55, the same morning as the first test day. Test days 2025: 09-18, 09-30, 10-07, 10-22, 10-29, 11-10, 11-12; 2026: 10-12, 10-15, 10-19, 10-22 (`data/processed/cases.csv` column `test_date`). HEFA days (2025-11-10, 11-12; 2026-10-19) use fuel not purchased through this folder.
6. Could it support a totaliser check? Only coarsely. The 2026 delivery is a clean, bracketed 200 gal (truck meter 5236811 to 5237011) for four test days that include one HEFA day, so it bounds total Jet A use per campaign (about 757 L) but not per day, and needs the tank level before and after, which these files do not give. The 2025 case fails because the 09-30 to 10-22 tests predate the only documented delivery. Delivered volume is the truck meter reading (to 1 gal), and the tickets say "~175-200 gal" while invoices say 200.00, so uncertainty is at least a few percent [Medium]. A campaign-level mass-balance check of order 5-10 % is the realistic ceiling, which is larger than the 4.6 % being chased.
