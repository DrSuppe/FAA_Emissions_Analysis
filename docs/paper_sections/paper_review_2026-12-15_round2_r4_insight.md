# Review 4 (insight), round 2 - GT2027 emissions draft, 2026-12-15

Read: round-1 review (paper_review_2026-12-14_r4_insight.md), main.tex (all 988 lines), main.pdf pp. 9-15 (Figs 4-9, Tables 5-6), t115_superheat.md, zone_no_budget.md, t93_2026-12-13/README.md. The p' covariate check is still running and is not in the text, so I do not judge it. Confidence tags per the project ladder. Anything from memory is [unverified].

## 1. Does the paper now say what it should be about?

Half. The body now argues the right story, and better than I asked for. Sec. 5.1 has the knee, the flash-boiling exclusion and the sensible-heat bound. Sec. 5.3 shows that the missing hot-fuel NOx sits where the pilot is lean. Sec. 5.5 has the zone budget and the two-mode test with honest limits. Together these say that heating the fuel ~200 K raises NOx by 65-87 %, four times what its enthalpy can explain, that the rise saturates above ~450 K, and that the extra NO cannot come from where a standard network puts it.

The frame has not caught up. The abstract still reads as a results list: one linear slope, the pressure exponent, and "within a factor of two for every case". It gives no knee, no "four times the sensible-heat effect" and no mechanism sentence. The intro's three contributions are still matrix, reduction and network. The finding is the fourth contribution and it is not listed. A reader who stops at the abstract will not learn the paper's most interesting result.

## 2. Round-1 conditions for "minor revision"

**(b) Within-day fuel-temperature slope: met.** [Verified against t115 and t93]
- Sec. 5.1 (p. 9): the slope is 0.041 +- 0.005 g/kg/K from a day bootstrap, "more than twice the pointwise error". The knee fit uses day offsets, and the bend is shown within the two largest single days (2026-10-22: break 443 K; 2026-10-15: 400 K).
- Sec. 5.5 bullets: the paired day bootstrap gives a model gain of 35 pts (26-48). Within-day ratios are 59/27 %. Era dependence (57/90/64/165 %) and the one dominant day on total misfit are stated. This is the honest version.
- Residual point: t115's day-FE circuit-sum slope is 0.043. The text quotes 0.041, 0.042 (narrow band) and Fig. 5 quotes 0.040 +- 0.002 (the pointwise error, i.e. the one the text says not to use). Pick one quoted number and one uncertainty.

**(a) Calibration and sampling-train claims filled or cut: partly met.**
- Calibration: handled well. Sec. 3 now says the CO2 span is "not on record for any campaign" and that a span error "cannot be excluded". The O2 channel is dropped, with reasons, and the campaign step (beta 0.84-0.88 to 1.07-1.14) is reported as unresolved. That is a cut done correctly.
- Sampling train: not met. Sec. 5.5, last paragraph, still has two "(value to be inserted)" for model NO2/NOx at the tip and for the homogeneous line change. The intro still claims "the sampling train treated explicitly". Either fill the values or cut the paragraph and the contribution claim to one sentence ("homogeneous line chemistry only; wall NO2 loss not modelled").
- Other placeholders a referee will see: the regression baseline "(to be inserted)" (Sec. 5.5), the Zeldovich rate "citation to be inserted", the model fuel-flow basis for HEFA/GS190 "to be inserted" (Sec. 4.3), probe hole diameter, vessel setpoint, Table 1 "will be checked against the drawings", acknowledgments. There is also a dangling "Refitting" at the end of the Sec. 5.1 first paragraph (p. 9).

## 3. The central claim after the new evidence

**What is now established** [Verified computations; Medium where the inputs are proxies]:
1. Sensible heat gives 12-19 % more near-stoichiometric thermal NO against 48-87 % measured, so a fifth to a quarter.
2. The response is concave. Below ~450 K the slope is 0.058 and above it 0.015, about a quarter. It is seen within single days, and a smooth saturation fits as well as a knee.
3. Bulk flash boiling is excluded at the knee: Jet A is 100-190 K subcooled at p4 [Medium: D86 proxies, h_v 250-300 kJ/kg]. The three fuels do not collapse in superheat.
4. The circuits cannot be separated in these data (within-day r 0.94-0.98).
5. The baseline network makes ~85 % of the NOx in the pilot and can raise it only there, and it gets 1/3 of the rise. In the phi sweeps the measured hot-fuel NOx the model misses is largest where the pilot is *lean* (phi 0.37: ~12 vs ~5 g/kg).

**Best reading now.** Heating changes where main fuel burns, through a property whose temperature dependence saturates around 450 K, and the extra NO is formed somewhere that does not need a near-stoichiometric pilot. Item 5 is the strongest existing-data argument against a pilot-only explanation, but it is inferred through the model's structure, not measured [Medium]. A physical candidate for the saturation that the paper does not name: liquid kerosene viscosity falls steeply from 300 to ~450 K and then flattens, and SMD scales with viscosity to a positive power. The droplet heat-up stage also shrinks to nothing once the injection temperature approaches the droplet's wet-bulb temperature at 1 MPa. Both predict a concave response [Low-Medium, from memory; viscosity-temperature curves are in the CRC handbook / NJFCP property reports, unverified]. This is the version of "spray change" that is consistent with the knee and the flash-boiling exclusion.

**Competing explanations, status:**
- *Flash boiling*: closed at the knee [Medium]. Light-end flashing is possible only at the 589 K level, i.e. above the knee, where the curve is already flat. The same-day coincidence knee 449 K = atmospheric T10 451 K should stay a footnote.
- *Spray momentum / penetration (density)*: weakened by the shape. Density falls roughly linearly with T and steepens toward the pseudo-critical region, so at fixed mass flow the momentum flux (proportional to 1/rho) grows *faster* above 450 K. A momentum-dominated mechanism predicts convex, not concave [Medium]. It is not excluded as a co-factor.
- *Flame anchoring / main-flame shift* (Philo 2023): survives, untested. It is distinguishable if Philo's flame-position shift saturates at the same temperature [unverified whether their data resolve this].
- *Combustion dynamics*: survives, and it is **missing from the paper's list of alternatives** (Sec. 5.5 lists four, none is p'). Progressive suppression of the Hodge 2025 instability would also give a saturating curve. The running p' check is the cheapest way to close or confirm it. If p'rms falls to its floor near 450 K, this becomes the leading alternative.
- *Pilot share*: open in the measurement (collinear circuits). It is disfavoured only through the model-based phi-sweep argument above.
- *Broader main distribution vs second mode*: open. S_589 is not identified.

**Single most decisive next measurement (unchanged, now sharper).** Circuit-selective heating on one day: hold the pilots at 366 K and step the main 366 -> 478 -> 589 K at fixed phi and split, repeat with only the pilots heated, and log p' throughout. It separates pilot vs main (the one thing the data cannot do), tests whether the knee follows the main circuit, and gives the dynamics covariate in the same run. Add one 2 MPa point at each end and you also get the paper's own prediction, n at 366 vs 589 K (Sec. 5.4).

## 4. New problems the revision introduced

- **Internal contradiction on flash boiling.** Sec. 5.1 says flash boiling "does not explain the bend". Sec. 5.5 "First, the spray may change near the fuel's boiling range ... whether the spray flashes is not established", citing the atmospheric FBP 562 K. The Conclusion lists "vaporisation near the boiling range" as open. Rewrite the first alternative as atomisation/heat-up (property-driven, below the boiling range) and drop the FBP argument.
- **The headline slope contradicts the knee.** The abstract, Sec. 5.1 and the Conclusion quote one linear slope over 291-596 K. t115 explicitly says not to without the caveat. "11 g/kg over the 285 K range" is the linear extrapolation of a curve that is a quarter as steep above 450 K.
- **The two-mode element is linear in T while the data saturate.** f = kappa_d (T_fm - 366) cannot reproduce a knee. The 478 K bias of -0.08 is what remains of that misfit. This is not fatal, but say it, and note that a saturating f is the obvious next form. "Tests the linear form against an effect that saturates" (bullet 3) now has an answer from the data, and the text does not give it.
- **Overreach.** Sec. 5.1, p. 9: "The reactor network locates a mechanism that can" carry the rise. Later the text says "sufficient, not demonstrated". Use the second wording in both places. "Genuine transfer" for HEFA/GS190 at 109/115 % rests on 3 days each, with a GS190 measured slope the text itself gives three different ways (below). Conclusion: "Fuel heating is the main lever" vs Sec. 5.1 "as strong a lever as phi, over the tested ranges". Keep the qualified one.
- **Numbers that disagree.**
  - GS190 slope: 0.016 (3 cases, Sec. 5.1 and Fig. 5), 0.026 (8 cases, phi 0.51-0.56), and t115 uses 9 cases.
  - Jet A slope: 0.040 / 0.041 / 0.042 / 0.043 (see 2b).
  - Richest main bin: "about 0.55 at most" (Sec. 4.2) vs 0.46 (zone budget). Probably different case sets; say which.
  - Pilot-only NOx over-prediction: 1.5 (median, text) vs exp(0.48) = 1.6 (mean, Table 6). Fine if labelled.
  - Round-1 legend counts are fixed (Fig. 9 now 52/19/38/19).
- **Buried result that deserves the headline.** The sensible-heat paragraph and the knee should be in the abstract. The phi-sweep finding (missing NOx sits at lean pilot) is the best mechanism clue in the paper and sits in a paragraph about model testing. The pressure-section prediction (n falls with heating if NO is in-pocket, rises if post-flame) is a sharp, falsifiable statement. Put it in the Conclusion as the proposed test.
- **Length: 18 pages.** That is long for a Turbo Expo paper [unverified: no hard ASME limit that I know of, but most GT papers are 10-14 pp]. The narrative is diluted, not just too long. Move to an appendix or supplement: steady windows and flags, validation (2e-14), numerical closure, the Morris screening detail, the four film-mixing assumptions, and the pilot-only CO bound paragraph. Cut the sampling-train paragraph if its values are not filled. That recovers ~3-4 pages without losing a result. Fig. 9 axis tick labels overlap (x-axis, left panel).

## 5. Updated verdicts

**Turbo Expo: accept after minor revision.** It is decided by three points.
1. The within-day condition is met convincingly, and the knee is a robust, new observation.
2. The remaining blockers are editorial but mandatory: placeholders filled or cut (sampling train especially), the flash-boiling contradiction removed, and one consistent slope with the knee caveat.
3. The abstract has to carry the finding (65-87 % rise, a quarter from sensible heat, saturation above ~450 K), not the factor-of-two bar.

**Journal (JEGTP / C&F / PROCI): major revision, but now a credible one.** It is decided by three points.
1. The mechanism is still "sufficient, not demonstrated". The paper itself names the alternatives that its data cannot close (pilot share, flame shift, broader distribution), and it omits dynamics.
2. The model element that supports it is misspecified in shape (linear vs saturating), and it is identified on 8 calibration cases at 589 K with S_589 unidentified.
3. The physical argument (enthalpy bound, concave response, flash boiling excluded, lean-pilot residual) is a real journal narrative *if* it is paired with one discriminating data set: circuit-selective heating with p', or the p' covariate alone if it is decisive. My recommendation is to keep the conference paper as data + reduction + network, and write the journal paper around the knee and its mechanism.

## 6. Paths forward, reprioritised

1. **Circuit-selective heating with p' (new runs, ~half a day).** Question: does the rise and its knee follow the main circuit? Need: main-only and pilot-only heating at fixed phi/split on one day, high-rate pressure logged. Beyond this rig: it locates the NO source in a staged injector, which is the design lever for fuel-cooled engines.
2. **Dynamics covariate (running; data in hand).** Question: does p'rms fall across the same 400-460 K band? Need: p'rms and dominant frequency per case, added as a day-FE covariate next to T_fuel, and the knee refit. Beyond: instability-NOx coupling in liquid staged injectors is under-reported, and a heated-fuel suppression mechanism would matter for engine operability as well as emissions.
3. **Property-based shape test (new; data in hand; replaces the superheat collapse, which came out negative).** Question: which fuel property's temperature curve (viscosity, surface tension, density, or a correlation-based SMD) has a knee near 450 K and best collapses the three fuels? Need: per-fuel property-temperature curves from certificates/NJFCP data, then regress EI_NOx on each with day offsets. Beyond: it gives designers a fuel-property scaling for heated-fuel NOx, which is the SAF-blend question.
4. **Pressure exponent at 366 K (kept from round 1, now with the paper's own prediction).** Question: does n fall (in-pocket NO) or rise (post-flame NO) with fuel heating? Need: matched 1/2 MPa pairs at 366 K, ideally also with HEFA. Beyond: pressure scaling of heated-fuel NOx to engine conditions is what certification extrapolation uses.
5. **Network: saturating f(T) plus a finite-length mixer (modified from round 1).** Question: does a property-driven, saturating near-stoichiometric share plus post-flame residence recover the knee, the slope and n together? Need: f tied to item 3's property, and one mixing element (it also fixes pilot-only CO). Beyond: it shows which minimum structure a reactor network for staged liquid injectors needs to respond to fuel conditioning.

Dropped: the superheat collapse (done; no collapse, flash boiling excluded at the knee). The circuit-split regression on existing data (done; collinear). The 8-12-node beta PDF (superseded: the budget shows the lean bank is not the issue, and the missing NO needs a hot home, not a wider tail).
