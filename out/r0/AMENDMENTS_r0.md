# AMENDMENTS to CRITERIA_FROZEN.md (sha256 f49fa64a...)

CRITERIA_FROZEN.md is not edited. Every interpretation or deviation is logged here with its reason and,
where it could change an outcome, the verdict before and after.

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
(none yet)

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

### Verdict notes (no change to rules)
- B: the frozen rule gives CHALLENGED (B3: sector 61 at -0.077 +- 0.022 d against a 0.05-d limit). Sensitivity
  only, not adopted: excluding S61, or allowing 2 sigma, B3 passes, and B would be INCONCLUSIVE (B2 fails on unequal
  maxima, and B2's shape part has no passing control).
- E: INCONCLUSIVE because E1's span is 9.72 yr (< 10). The pm agrees (z = +1.06). It becomes REPRODUCED if NSC/DECam
  epochs extend the span and agreement holds (E2/E3 already pass).
