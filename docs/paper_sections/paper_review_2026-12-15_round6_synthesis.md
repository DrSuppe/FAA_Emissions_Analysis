# Round 6 quorum (2026-12-15 night, text @ 646f40e with the GS190 main-only series as the mechanism test): synthesis

Reviewers: r1 experimental (Sonnet), r2 modeling (Opus), r4 insight (Opus), Codex (gpt-5.x, verified snapshot).

## Verdicts
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r1 experimental | accept with minor revision | major, smaller than round 5 |
| r2 modeling | accept after minor revision | major (JEGTP); not yet for Combustion and Flame |
| r4 insight | accept after minor revision | major, "the path is shorter" |
| Codex | major revision | no |

## What this round established (all verified, recorded as findings)
- F43: the networks' pilot channel is about twice too strong. On the GS190 main-only series the two-mode network gives +1.71 g/kg with the
  pilots cold (measured +2.41) but +4.65 with the pilots heated, while the data show no pilot contribution above ~430 K. The near-stoichiometric
  element alone reproduces 71 % of the rise (85 % in log terms); the shared-unmixedness pilot channel is the artefact. The queued separate
  pilot unmixedness fit (S_pilot) is the model fix.
- F44 (Codex): the lean-end cells mixed 1 and 2 MPa cases; at 1 MPa the measured lean rise is 4.4 g/kg, not 7.9, and the lean hold-out numbers
  split 35 (1 MPa: bias -0.34, 94 % within x2) / 8 (2 MPa: -0.71, 50 %).
- Codex 1 (attribution): the paper may say the extension raised the reproduced Jet A slope from 31 to 57 % with both pilot and main changing,
  not that the mechanism carries more than half. Adopted (WP19), together with F43's sentence that the main-only data support the element and not
  the pilot channel.
- The main-only series is a frozen-model test on held-out cases, not a blind test (the programme's 2023 presentation drew the same conclusion
  from it); it separates the circuit, not the mechanism from the other main-side alternatives; it covers 427-603 K, above the knee.

## Being applied (WP19)
The Codex attribution wording; the main-only wording (four clean cases, "indistinguishable", ln recovery, case 288, circuit not mechanism);
the 1 MPa lean-end numbers and the hold-out pressure split; the leftovers (Table 4 sd, per-era shares "not determined", "mean composition of a
fully mixed film", flashing "unlikely", line-test orphan, contribution 1 "quantifies", the abstract's last sentence, "heated together or nearly
so", the 2.2 g/kg pilot level gap, "85 % conditional on the assumed inputs", "consistent in sign with the low exponent"); a sentence that the
calibration will be repeated with the corrected wall areas.

## Still open and who owns it
User (dashboard): T119 placeholders (probe hole diameter, vessel setpoint, acknowledgments, page limit), T144 (main-only series provenance, the
72 % source), T146 (title; three consistency edits), T118, T131, T113, T98.
Compute (queued, D39 + T143; then the wall-area refit D38): H-PO in CAL; saturating share; separate pilot unmixedness (now the key run, F43);
LOO x2; r_m + S_589 held; corrected wall areas with q rescaled, then a refit (Codex 2).
Analysis with data in hand: the modelled CO slope on the matched band (r1); efficiency and CO vs fuel temperature at phi < 0.42 at 1 MPa (r1,
r4); the two continuous-sweep days alone for the knee (r1); the sensible-heat decomposition as an explicit appendix (Codex 5); a measurement
uncertainty budget beyond repeatability (Codex 4).
Experiments (future testing): a Jet A main-only / pilot-only pair across the knee with T3 held at phi 0.37 and 0.49, with high-rate pressure
(X1 + X2); the pressure exponent at 366 K (X3).

## Reading
Conference: three of four accept-after-minor; Codex's major rests on three items of which two are fixed in WP19 (attribution wording, lean-end
pressure) and one is compute (wall-area refit, queued). Journal: unanimous major; the round-6 discovery (the model's pilot channel is wrong)
is good news for the journal paper because it names the next model change precisely, and the GS190 series gives one fuel's circuit test
without a new rig day. The decisive new experiment is unchanged: Jet A circuit-selective heating across the knee with T3 held.
