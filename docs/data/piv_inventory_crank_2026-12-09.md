# PIV Data Inventory for FAA-HFC Emissions Tests

## Summary

Inventory of 32 test day folders (YYYYMMDD format) on `/Volumes/crank/data/FAA-HFC/` matched against the emissions test days from `cases.csv`.

**Key Findings:**
- 32 day folders found on crank volume
- 29 days matched to emissions test dates (cases.csv)
- 3 days not in emissions database
- **No explicit PIV data detected** using standard LaVision/Lavision DaVis formats (.im7, .vc7, .set)
- **Optical diagnostics present** in recent tests: .cine files (Photron high-speed camera), OHPLIF, PLIF, chemiluminescence folders
- Recent tests (2025-2026) show comprehensive diagnostic setup with multiple optical channels (HF/LF, LII, OHPLIF, SHEET/DSLR)

## Days with Both Emissions Data and Optical Diagnostics

The most recent tests (2025-2026) have both FTIR cases and evidence of multiple optical diagnostic systems:

| Day | FTIR Cases | Fuel | Diagnostics | Evidence |
|-----|-----------|------|-------------|----------|
| 20261022 | 33 | Jet A | SHEET, OHPLIF, FUELPLIF, LII, HF/LF | .cine video files; multiple PLIF channels |
| 20261019 | 26 | HEFA | SHEET, OHPLIF_NORTH/SOUTH, HF/LF | Stereo PLIF setup (north/south); .cine files |
| 20261015 | 34 | Jet A | SHEET, OHPLIF, SCOPE, HF/LF/LFV | Highest FTIR count; .cine files |
| 20251112 | 24 | HEFA | DSLR, EMISSIONS_V2, HF/LF, LII | Highest FTIR count in 2025; LII data |
| 20251110 | 15 | HEFA | DSLR, EMISSIONS_V2, HF/LF/LFV, LII | Multiple optical channels |
| 20251029 | 13 | Jet A | HF/LF/LFV, LII | LII laser diagnostics |
| 20251022 | 9 | Jet A | HF/LF, LII, LF_Cameras, OHCL | LII + chemiluminescence |

## Important Notes

### No PIV Data Found in Standard Format
- Searches for LaVision/DaVis formats (.im7, .vc7, .set, .cxd) at depth ≤2 found **no matches**
- Searches for .tif/.tiff pairs also found **no matches**
- PIV processing may be: (a) stored elsewhere on the network, (b) not yet processed for these tests, or (c) stored in an alternate format

### Optical Diagnostics Present
- **SHEET**: High-speed video (Photron .cine format) of fuel spray sheet and chemiluminescence
- **OHPLIF/OHCL**: Planar laser-induced fluorescence and OH chemiluminescence imaging
- **LII**: Laser-induced incandescence (soot diagnostics)
- **DSLR**: DSLR photography for flame structure
- **HF/LF/LFV**: Fuel flow conditions (High Fuel, Low Fuel, Low Fuel Video)
- **SCOPE**: Likely oscilloscope data or high-speed instrument traces

### Network Volume Limitations
- `/Volumes/crank` is READ-ONLY and **very slow** for directory traversal
- Deep file searches (find, du, tree walk) experienced timeouts even at depth ≤2
- Some folder sizes could not be determined due to timeout
- Inventory is based on folder structure and first-level directory listing

## Total Data Size Estimate
Could not determine total size due to network volume slowness; `du -sh` operations timed out on most folders.

## Recommendations
1. If PIV data exists for these tests, check: 
   - Different storage location (not under `/Volumes/crank/data/FAA-HFC/<YYYYMMDD>/`)
   - Network-attached storage elsewhere (DaVis project server, local workstations)
   - Archive or backup locations
2. The recent tests (2025-2026) have high FTIR counts (24-34 cases) paired with comprehensive optical diagnostics
3. SHEET folder in recent tests contains raw high-speed video that may be convertible to PIV format or useful for validation


## Architect note (2026-12-09)
The scout found no LaVision-format PIV files (.im7/.vc7/.set) at depth <= 2, but `du` and deep `find` timed out on the
network volume, so this is "not seen", not "absent". The 2025-2026 days carry `HF`, `LF`, `LFV` folders of Photron
`.cine` streams; on this rig the PIV raw data are Photron high-speed image streams (Philo et al. 2021, 100 kHz PIV), so
these folders are the probable PIV raw data [Medium]. The scout's reading of HF/LF as "fuel flow conditions" is not
supported. Open to the user (T69): which folder names denote the PIV cameras (HF = high-frequency PIV? LF = low-frequency?
LFV = ?), and which days have processed vector fields anywhere (DaVis project, workstation). Nothing was copied.
