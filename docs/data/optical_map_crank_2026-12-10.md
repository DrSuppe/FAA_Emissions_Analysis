# Optical data map, FAA-HFC (2026-12-10)
- /Volumes/depot is NOT mounted; only /Volumes/crank was scanned.
- 2020-2022 day folders (incl. 20220816/17) hold only Emissions (+LF). No image folders. Only 20220119 has CL/PLIF.
- OH* chemiluminescence: folder OHCL exists on only 2 days (20251022: F165.cine; 20261012: F176-179). Not on "every test" in the day folders; all other days have no OH* folder. Names are F-numbers, not tests.
- LII: 20251022/29, 20251110, 20251112 have LII/TestNNN/N.cine (maps by name). 2026 days have no LII folder.
- OH-PLIF (20261015, 19 N/S, 22) and fuel PLIF (20261022): raw cine named F### (Phantom counter) and DaVis-corrected tif; NOT name-mapped to tests. 20261022 SHEET/Raw has Test001-035.cine (laser-sheet correction, maps by name).
- DSLR: 20251110, 20251112 per-test folders.
- DaVis/ folder is empty. 
Counts of FTIR cases (256 total, all days) with name-mappable files: OH* 0; OH-PLIF 0; fuel-PLIF 0; LII 54 (20251022: 8/9, 1029: 13/13, 1110: 15/15, 1112: 18/24); DSLR 34; SHEET-by-TestNNN 33 (20261022). See ftir_counts_by_day.csv.
- Mapping F### to tests would need the lab notebook / cine header timestamps (file mtimes are copy times) or the SCOPE lnb/index (not parsed).
- PIV verdict: not found (see piv_search.md). cases.csv flags 8 older days as PIV/Mie but those folders are absent.

## Architect additions (2026-12-10)
- /Volumes/crank/restored holds only two inventory files of a restore on 2026-02-18. The unrecoverable list contains 314
  FAA-HFC files: 20251022 LII 288, HF 11, LF_Cameras 5, OHCL 1; 20251112 OHCL 9. So part of the 2025 LII and OH*
  record was lost in that incident; the rest of the gaps below are not explained by it.
- The days cases.csv flags as PIV days (2021-06-08, 06-15, 07-30, 08-05, 09-13; 2022-02-11, 03-15; Mie 2022-04-25) have
  no folders under FAA-HFC and none in the restore lists: the PIV data must live elsewhere (another share, a
  workstation, or under the Philo project). Question to the user (T88).
- OH* on every test (user) but OHCL folders only on 20251022 and 20261012 on crank: the per-test OH* files must be
  elsewhere or under another name. Question to the user (T88).
- OH-PLIF and fuel-PLIF files are named by camera file number (F###), not test number; the mapping needs the run log /
  lab notebook (T88).
