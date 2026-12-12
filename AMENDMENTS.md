# AMENDMENTS to CRITERIA_FROZEN.md (sha256 f49fa64a...)

CRITERIA_FROZEN.md is not edited. Interpretations and deviations are logged here with their reason and, where they
could change an outcome, the verdict before and after. [R2 correction: not every deviation was logged at the time.
The C passband expansion (R1-A10) and the B3 clock error (R1-A8) were found by the round-1 referee, and the C
prior identification (R2-A15) by the round-2 referee.]

## Pre-measurement operational definitions (written 2026-12-12 before any control or target data was downloaded)
These fix wording in the criteria that admits more than one reading. They are not changes of threshold.

- **I1 (B2 amplitude).** "Amplitude 0.3-0.9%" is read as the semi-amplitude of the twice-per-orbit (cos 2phi)
  Fourier term, corrected for aperture dilution with a Gaia-based flux fraction (the same quantity as the claim's
  "intrinsic semi-amplitude ~5.6 ppt"). The raw aperture semi-amplitude and the peak-to-peak are also reported.
- **I2 (B2 shape).** A 3-harmonic Fourier series is fitted at P_orb = 1.56094 d. "Minima unequal" = the cos(phi)
  term (phi = 0 at minimum light) is non-zero at > 3 sigma. "Maxima equal" = the sin(phi) term is consistent with 0
  within 3 sigma, or its amplitude is < 25% of the cos(2phi) term.
- **I3 (B3).** Per sector, the time of minimum of the fitted cos(2phi) term nearest the sector mid-time is compared
  with the nearest BJD 2461406.607 + n*0.7804738. Pass if every sector is within 0.05 d.
- **I4 (B4).** "Shows the same period in its own pixels" is tested with a per-pixel amplitude map at the signal
  period: a 2-D Gaussian is fitted to the amplitude map in each sector, and the mean centre is compared with the
  target and with each Gaia/TIC neighbour within 42" with dTmag < 3. Pass if the centre is consistent with the
  target (< 3 sigma) and > 3 sigma from every such neighbour. If a neighbour has its own SPOC/QLP light curve it is
  also searched.
- **I5 (C2).** "In-eclipse" = a ZTF/Gaia point more than 0.75 mag fainter than the out-of-eclipse median.
  Pass if (a) the median O-C of in-eclipse points is within +-3 min, separately in the first and last half of the
  baseline, and (b) no in-eclipse point lies further than half the claimed minimum width (5.5 min) + 3 min = 8.5 min
  from the predicted mid-eclipse.
- **I6 (E1).** sigma for E1 = quadrature sum of our proper-motion error and Gaia's. The cone that collects
  ground-based detections is centred on the Gaia position (a locate step only); the track is found by a blind
  line search with no Gaia proper motion.
- **I7 (E3).** v_tan percentiles from 100,000 Monte Carlo draws: parallax normal with the larger of the catalogue,
  our refit and the claimed 1.36 mas error; proper motion normal with our ground-based error.

## Deviations during the run
(See A0-A7 below; the "none yet" placeholder written at freeze time is superseded.)

### A0 (control input, C): NN Ser ephemeris
First control run used T0 = BJD 2447344.525768 recalled from memory for the Brinkworth+2006 ephemeris; in-eclipse
points then centred at -3.9 min. Checked against a published mid-eclipse time (BMJD(TDB) 55307.4003018, cycle 61219,
ULTRACAM, quoted in the NN Ser timing literature, arXiv:1310.1391): the recalled T0 was ~5 min off. Control rerun
with T0 = BJD_TDB 2455307.9003018, P = 0.13008017141 d. Not a change to the criteria. No target data touched yet.

### A1 (C3, control-driven fix, before targets)
C3 as first coded took the median of points within +-4 min of predicted mid-eclipse. On the NN Ser control (true
eclipse > 4 mag in g/r) this gave zr 0.72 mag (FAIL) because the window catches ingress/egress and the ephemeris
residual. Per the criteria a failing control voids the test until fixed. Fixed to the claim's own definition:
median of in-eclipse points (I5: dm > 0.75 and |O-C| < 8.5 min) minus out-of-eclipse median, per band (a lower
limit). The window version is still reported. Verdict impact on targets: decided before target data were fetched.

### A2 (C4, before targets)
On NN Ser the raw shuffle test put FAP 0.003 on a ZTF peak at 24.96 min, an artefact of the strong reflection
effect leaking through the window function (shuffling removes all signal, so the null is too easy). C4 now removes
the orbital signal (40-bin phase-median model at P) before the Lomb-Scargle; FAP still by 300 shuffles. C4 is
report-only, so no verdict depends on it.

### A3 (B controls, before the B target was downloaded)
ELL control BESTII F20a_17756 (VSX type ELL, P = 0.8121 d, 4.6 deg from B): B1 recovers 0.81211 d (rel. diff 1.6e-5,
PASS) in 8 sectors; but its TESS light curve is a near-pure single sinusoid at 0.8121 d (semi-amplitude 1.75% in
the sin(phi) term, 2nd harmonic only 0.07%), so a folded ellipsoidal shape cannot be tested on it and B2 "fails"
on the control. The ground-survey ELL label is probably wrong (spots or a 1.62 d orbit with equal minima); this is
a control-selection problem, not a code failure. A second ellipsoidal control is added from Gaia DR4's own
ellipsoidal sample (vari_compact_companion) within 6 deg of B, same code. B4 on this control: amplitude-map centre
0.56" from the star (z = 0.49); a TIC neighbour at 3.0" (dTmag 2.1) cannot be excluded (z = 2.5), which sets the
resolution of B4 at a few arcsec. B's relevant neighbour is at 22.5".
Constant-star control (Gaia DR4 5589556342662762240, G 13.19, 2.8' from B, NON_VARIABLE): B1 strongest peak 4.97 d,
power 0.012 (no peak at 0.78/1.56 d), B2 2nd-harmonic 0.002% +- 0.004%: no false positive.

### A4 (E controls)
Gaia DataLink (EPOCH_ASTROMETRY, EPOCH_PHOTOMETRY) returned HTTP 500 "Unable to create connection to database"
throughout 2026-12-12; the epoch-astrometry parallax refit of E2 could not run for controls or target. E2 uses the
DR4 catalogue parallax only (criteria: "our refit if epoch astrometry exists"). NOIRLab Data Lab TAP (NSC DR2,
DECam epochs) returned a JDBC pool error all day, so E1 uses SDSS DR16 + Pan-STARRS1 DR2 detections only.
Gaia DR4 epoch photometry for C came from the public bulk parquet store by HTTP range reads (row-group level, so
the per-file MD5 could not be checked).

### A3b (B controls, continued, before the B target)
Gaia DR4 ellipsoidal sample (vari_compact_companion, 5 deg cone, G 11-14.5) gave two stars.
- 5536054209932406784 (P = 0.938 d): TESS aperture swamped by a Tmag 4.8 star 38" away (target flux fraction 0.001);
  no signal recovered. Unusable as a control (contamination, not a code fault).
- 5592748499798420608 (P_orb = 5.9167 d, G 13.5): B1 recovers 2.95860 d = P_orb/2 (rel. diff 8.5e-5) in pixels and
  2.95830 d in QLP: PASS. B2 shape: minima-difference 0.5 sigma (1st-harmonic error 0.19%, set by red noise at this
  long period), so the unequal-minima part of B2 is not demonstrated by any control.
Status: B1 controlled (2 of 2 true ELL-period recoveries, 1 constant-star null). B4 controlled for its resolution
(a few arcsec). B2's amplitude part is a direct measurement; B2's unequal-minima part has no passing control, so per
the criteria it is voided (reported, not scored) unless a better control is found. Targets B was run after this note.

### A5 (E1 track search, TARGET-DRIVEN fix; logged with before/after)
First target run: the blind line search returned pm = 12.5 +- 8.6 mas/yr, i.e. it locked onto a stationary source.
Cause: a candidate line from a pair moving > 0.1"/yr was scored by inliers within 0.4", and a slow line stays
within 0.4" of a stationary object detected on ~30 PS1 nights. The controls (no bright stationary source on the
track) did not expose it. Fix: a candidate track must still move (0.1-5 "/yr) after refitting on its own inliers.
Controls rerun with the fixed code: WD 3905335598144227200 525.4 +- 5.8 vs Gaia 519.2 (unchanged); faint
4003208934927443584 615.0 +- 7.1 vs 616.3 (unchanged). Run 1 kept in out/E_target_run1_stationary_lock.*.
Verdict before: E1 FAIL (pm 12 mas/yr), E3 FAIL (v16 = 1.5 km/s) -> CHALLENGED. After: E1 pm 849.2 +- 5.1
(z = +1.06) but span 9.72 yr < 10 yr; E3 v16 = 300 km/s -> INCONCLUSIVE (see report). The "before" verdict was a
pipeline bug, not a property of the star.

### A6 (B target run)
The first B target run hung for > 20 min on an un-timed MAST read in the optional SPOC/QLP light-curve step after all
pixel work was done. Rerun with --no_lc (same cached cutouts, same code otherwise); the SPOC/QLP check is run
separately with a timeout.

### A7 (B SPOC/QLP cross-check abandoned)
scripts/b_lcproducts.py hung on MAST reads (socket timeout did not cover the astroquery path) and was killed after
> 15 min. B1 rests on the pixel photometry alone. No verdict depends on it.

### Verdict notes (no change to rules) [HISTORICAL, r0 numbers from the wrong B3 clock; superseded by R1-A8/R1-A9]
- B: the frozen rule gives CHALLENGED (B3: sector 61 at -0.077 +- 0.022 d against a 0.05-d limit). Sensitivity
  only, not adopted: excluding S61, or allowing 2 sigma, B3 passes, and B would be INCONCLUSIVE (B2 fails on unequal
  maxima, and B2's shape part has no passing control).
- E: INCONCLUSIVE because E1's span is 9.72 yr (< 10). The pm agrees (z = +1.06). It becomes REPRODUCED if NSC/DECam
  epochs extend the span and agreement holds (E2/E3 already pass).

---------------------------------------------------------------------------------------------------------------
## Round 1 revisions (2026-12-12, after the blind referee report r1, MAJOR REVISION). r0 outputs kept in out/r0/.

### R1-A8 (B3 clock, FATAL 1): code error corrected
r0 B3 fitted and predicted minima with half the B2 fold period (1.56094/2 = 0.7804700 d), not the frozen
0.7804738 d of CRITERIA_FROZEN.md. The 3.8e-6 d difference accumulates to 0.014 d by sector 7. This was a coding error,
not a choice. Fix: scripts/b_pipeline.py now takes --pephem 0.7804738 and B3 uses 2*pephem for both the per-sector
fit and the prediction; B2 still folds at 1.56094 d. r0 script kept as scripts/b_pipeline_r0.py.
Before: offsets -0.030, -0.027, -0.006, -0.077, -0.003, -0.022, -0.021, -0.022, -0.002 d; wmean -0.01822 +- 0.00122 d,
chi2 84.13/8; S61 -0.0769 d. After: -0.01598, -0.01663, +0.00407, -0.06994, +0.00078, -0.01842, -0.02024, -0.02123,
-0.00139 d; wmean -0.01156 +- 0.00122 d, chi2 65.87/8 (identical to the referee's independent reduction).
Verdict before: CHALLENGED (B3, S61). After: CHALLENGED (B3, S61 at |dt| 0.06994 d, 0.01994 d = 0.90 formal sigma
beyond the 0.05-d limit). Mechanical verdict unchanged.

### R1-A9 (B3 strength and scope, FATAL 2): reporting only, no rule change
Sensitivity only, NOT adopted (no reduction is selected after inspection). Values are from the referee's b.txt
(arena_1212/paradigma_referee/r1/_referee_audit/b.txt) for S61 under the frozen ephemeris:
- same aperture, 5th-degree segment detrending: -0.02086 +- 0.01627 d (inside the limit)
- 7th-degree: -0.01313 +- 0.01326 d
- central pixel, cubic: -0.04104 +- 0.02030 d
- 5x5 aperture, cubic: -0.07384 +- 0.02979 d
- adjacent-residual correlation 0.971; a one-day-cluster SE of 0.037 d against the formal 0.022 d
S61's own strongest periodogram peak is 4.870 d. The B3 test compares overlapping TESS data with a schedule extrapolated
from Paradigma's TESS minima, without the schedule's covariance (epoch error 0.011 d, period error 3.1e-6 d in node
99013a64) and without a new Gaia conjunction fit. It does not show a violation of Paradigma's own 3-sigma prediction.
If B3 were set aside, B would be INCONCLUSIVE under frozen line 31 (B2 fails on unequal maxima; B4 is conditional,
see R1-A12).

### R1-A10 (C passband, FATAL 3): retroactive disclosure of an unlogged deviation
CRITERIA_FROZEN.md names ZTF g, r for C. scripts/c_pipeline.py (written 15:13 local, before any C target data; target
ZTF file fetched 15:33) used every ZTF band from the start, with no logged decision. For the NN Ser control g, r and i
all exist; for the target only 8 clean r, 0 g and 59 i points survive, and every ZTF in-eclipse point is i. Under g, r
alone C1 has no result (8 points < the 30-point minimum), C2 has no ZTF in-eclipse points, and C3 relies on Gaia G.
The i band was not consciously chosen at any time before the target run: it was included by default. It was known
from Paradigma's node, read before the freeze, that the target's ZTF data are mostly zi. A strict g,r verdict cannot
be certified. Verdict wording changed from "REPRODUCED" to "REPRODUCED for the photometric claim under the expanded,
amended analysis (ZTF i added; I5 timing reading)".

### R1-A11 (C2 readings and C1 precision, FATAL 3-4)
C2 under the frozen wording read pointwise (every in-eclipse sample within +-3 min of predicted mid-eclipse):
all surveys FAIL (Gaia samples at -5.408 and +3.700 min); ZTF only PASS (7 zi samples, max |O-C| 2.830 min).
Under I5 (medians of halves within +-3 min, envelope 8.5 min): PASS. Both readings are now shown. I5 was written
before data, but it widens the frozen condition and is an amendment, not a clarification.
C1, Gaia leg: in the Gaia-only BLS grid, 95.6226 and 191.2451 min have identical scores (6.0365), with three
equal maxima near the half period and eight near the full period. Refinement around the first maximum hid this tie.
The Gaia-only "191.24585" is therefore not a unique Gaia detection of the full period. The ZTF leg prefers full over
half (3.568 vs 3.286, uncalibrated BLS SNR). Periods are now quoted as 191.246 min (ZTF) and 191.2457 min (combined),
without grid digits. C1 verdict unchanged (ZTF-only within 1e-4), but its basis is the ZTF i data.

### R1-A12 (control scope and B4, non-fatal 7)
B4: both useful periodic B controls had B4.pass false (nearest-neighbour z 2.48 and 1.68). The passing ones were the
swamped and constant controls, which have no detected variability. B4's formal score is voided pending a successful
control. The target centroid result is kept as conditional localisation evidence: it strongly favours B over the two
named neighbours, but a one-source fit cannot exclude a second varying contributor. No B control had a tref, so no
control exercised B3. C4 is now worded "no significant residual detected": the shuffle test is uncalibrated, and 20 of
53 ZTF residuals were zeroed by singleton phase bins.

### R1-A13 (E wording, non-fatal 6)
The A5 guards are now stated in REPORT: a track must contain at least 4 detections, span at least 1 yr, and move at
0.1-5 "/yr after refitting on its own inliers. The guard is applied before final clipping; the final fit moves at
849.2 mas/yr. Original (bug) verdict CHALLENGED stated. E2 is catalogue agreement only (DR4 unreliable_astrometry =
true, as Paradigma disclosed). "Rerunning when Data Lab is back would settle E1" is replaced: DECam could extend the
baseline, but blending with the background galaxy may prevent agreement. Gaia's outage affected E2, not E1. The
refit path imports a module from another local project (dr4_dark_companion_audit_1211/scripts/battery.py); it never
ran.

### R1-A14 (scope, prior art, credit; non-fatal 5, 8, 9)
Scope: the report covers B, C, E only. The 16 Roman LMC variables and D (frozen lines 12-13) were not examined. The
freeze hash and file times show integrity relative to the local record only: they do not independently date I1-I7 or
prove execution order. Prior-art wording: "no matching type and period found in the catalogues checked". Gaia DR4's
SB1 orbit and rotation period (B) and its ECL classification with a 25-min timescale (C) are credited as prior entries.
The extra faint fast star (control 4003208934927443584) is framed as a question about the search's selection function.

---------------------------------------------------------------------------------------------------------------
## Round 2 revisions (2026-12-12, after blind referee report r2, MAJOR REVISION). r1 report kept in out/r1/.

### R2-A15 (C prior art, FATAL): C is PRIOR-KNOWN. Found by the referee, not by us.
Cavalier et al. 2026, ApJL 1009, L39 (doi:10.3847/2041-8213/aea69c; preprint arXiv:2606.03850, 2 June 2026) list
TIC 53206761 = Gaia DR3/DR4 3788606324138190848 as an eclipsing white dwarf + cool M dwarf binary studied with TESS
and SPECULOOS, with P = 0.13280937 +- 0.000000045 d = 191.24549 +- 0.00006 min. ID, type and period all match. Under
CRITERIA_FROZEN.md lines 22-24 this is PRIOR-KNOWN. Our own SIMBAD record (out/prior_art2.json, C) already listed
TIC 53206761 and bibcode 2026ApJ..1009L..39C. We read only the object type (WD*) and did not follow the bibcode.
That was our miss. The coordinator relayed the paper details from the referee; we checked the SIMBAD
cross-identification and bibcode in our own saved record, but did not re-read the paper.
Verdict before: REPRODUCED for the photometric claim under the expanded, amended analysis. After: PRIOR-KNOWN,
photometry independently reproduced under the amended analysis. Credit: Cavalier et al. for the earlier
identification; Paradigma for the Gaia/ZTF analysis, sample-based ephemeris and comparison with Gaia DR4's
short timescale. Paradigma's node describes a limited search (Zenodo, arXiv, OpenAlex by Gaia ID; SIMBAD; VSX etc.).
There is no basis to infer copying.

### R2-A16 (C ephemerides, non-fatal 2)
Cavalier et al. give T0 = BMJD_TDB 61067.11391 +- 0.00082. Propagated by 2552 cycles of 0.13280937 d, this predicts
BJD_TDB 2461406.54342, 6.07 min earlier than Paradigma's 2461406.54764 (referee check.txt). Reported without a
significance: the epoch conventions and fit covariances were not available on a common definition of mid-eclipse. No
period evolution is inferred. This does not change C2, which tests Paradigma's prediction on largely the same data
used to build it. Anyone planning follow-up should reconcile the two schedules first.

### R2-A17 (code guard, non-fatal 3)
scripts/b_pipeline.py now errors if --tref is given without --pephem, so B3 can no longer silently fall back to the B2
fold period. Outputs are unchanged. The target invocation used is: b_pipeline.py targetB_5589555964705650048
110.921898 -36.682117 --pclaim 0.78047 --porb 1.56094 --tref 2461406.607 --pephem 0.7804738 --no_lc.

### R2-A18 (labels and provenance, non-fatal 4, 6, 7)
- The full/half BLS scores 3.568/3.286 are for ZTF i+r (N = 67). The tie at 95.62/191.245 min is in the Gaia-only BLS.
- Wording: "controls first within each battery, according to the run record". The surviving E control logs are reruns
  made after the first target run (A5), so it cannot be verified that the original E controls were unchanged. Exact
  command history was not archived for every run. RESPONSE_TO_ROUND1 overstated that "invocations are recorded"; they
  are recorded only where written here.
- Raw JSON booleans are not adjudicated scores. In particular, the B4.pass = true in the target JSON is voided (R1-A12),
  and the Gaia C1 selected peak is not a unique detection (R1-A11).
- B4 is described as "tested, failed validation" (both periodic controls failed B4). C4's negative claim is restricted
  to the residual test after eclipse masking and orbital subtraction. In the unmasked Gaia magnitudes the local LS powers
  near 25.08 and 191.24 min are similar (0.208 vs 0.206, referee). The residual test has no injection calibration.
- E3 used 4.74047 instead of the frozen 4.74. This is negligible (referee: 299.6/333.3/375.4 vs our 299.8/333.5/375.9)
  and is logged here. The unreliable_astrometry flag is attributed to node 6ced4565; our DR4 query did not fetch it.

## R3-A19 (2026-12-12, after the round-3 referee: ACCEPT, no FATAL) — wording only, no verdict change
- REPORT.md plain summary: the reason for including ZTF i now follows R1-A10 (all bands by default in code written before the target
  data; counts already in node 60e81894), kept because almost no g/r data survive.
- B control cone: the two Gaia ellipsoidal controls lie 4.331 and 6.720 deg from B (data/ctrl_B_vcc_pos.csv); the 6.720 deg one is the
  discarded swamped object. "within 6 deg" / "5 deg cone" above are approximate, not the exact query. I4's separate neighbour
  product searches were not run as separate queries (only target-centred searches exist in the scripts): treat I4 as omitted.
- The B3 sensitivity table cited in R1-A9 is now deposited as referee/round1_b_sensitivity.txt.
- B3 had no timed control; this is stated beside the B verdict.
