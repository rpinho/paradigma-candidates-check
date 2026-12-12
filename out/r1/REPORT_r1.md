# Independent check of three Paradigma "Mapping the Universe" candidates (B, C, E): revision R1

Internal report, 2026-12-12. Revised after blind referee round 1 (MAJOR REVISION); answers are in
`RESPONSE_TO_ROUND1.md`, and the r0 versions are in `out/r0/`. `CRITERIA_FROZEN.md` (sha256 `f49fa64a…faf21` =
`FREEZE.txt`) is unedited. The hash and file times show integrity against the local record only: they do not
independently date the I1–I7 definitions or prove execution order. Interpretations and deviations, including ones
disclosed only after review, are in `AMENDMENTS.md` (I1–I7, A0–A7, R1-A8–A14) with before/after verdicts.

**Scope.** Only B, C and E. The 16 Roman LMC variables and candidate D (frozen lines 12–13) were not examined. Public
data only, no sign-ins, nothing posted.

Claims are credited to Paradigma (Paradigma Discovery Well), Flywheel nodes B `99013a64-ebf0-4d1e-af87-f961e836c6e5`
(search `58f0a847-…`), C `60e81894-f77c-4acb-8f51-a12bc036a525` (search `e6b9c8c5-…`) and E
`6ced4565-6493-471d-911a-14ff8765317d` (search `d86ce245-…`). E's independent motion check is Codex follow-up
`7e6161f0-8220-4dfc-bd6e-e93a44a645ee`. Our reductions are independent, but they use largely the same observations.

## Scorecard

| Cand. | Claim (Paradigma node) | Test results (ours) | Verdict |
|---|---|---|---|
| **B** Gaia DR4 5589555964705650048 / TIC 284736046 | Ellipsoidal binary; P_phot 0.78047 d = P_orb/2; minima at Gaia conjunctions (`99013a64`) | **B1 PASS:** strongest combined peak 0.7804739 d over 9 TESS FFI sectors (rel. diff 5.0e-6, limit 1e-3). Per sector, the strongest peak is near the signal in 8/9 and within 0.1% in 5/9 (S61's own peak is 4.87 d). **B2 FAIL (reported, not scored):** dilution-corrected cos-2phi semi-amplitude 0.61% (aperture 0.305%, flux fraction 0.50) is inside 0.3–0.9%. Minima are unequal at 3.2 formal sigma, but maxima are unequal at 15.6 sigma (sin-phi term = 29% of cos-2phi; limit 25%). These are harmonic proxies with white-noise errors, and no control validates the shape test. **B3 FAIL (one sector):** against the frozen BJD 2461406.607 + n·0.7804738 (corrected clock, R1-A8), offsets are −0.0160, −0.0166, +0.0041, **−0.0699 (S61)**, +0.0008, −0.0184, −0.0202, −0.0212, −0.0014 d. Weighted mean −0.01156 ± 0.00122 d, chi2 65.9/8. S61 exceeds the 0.05-d limit by **0.0199 d = 0.90 formal sigma**. Sensitivity only, not adopted: other S61 reductions give −0.021 / −0.013 / −0.041 / −0.074 d, and the correlated-residual SE is 0.037 d. This does **not** show a violation of Paradigma's own 3-sigma prediction, which was a forward schedule with its own covariance and was not refit here. **B4 conditional (formal score voided, R1-A12):** amplitude-map centre 0.60" from the target (coordinate SEs 0.46", 0.43"). It strongly favours B over TIC 284736056 (22.6", dTmag 0.14) and TIC 284736063 (31.3"), but these distances are not calibrated rejection significances. | **CHALLENGED** under the frozen rule, on B3 via S61 alone, at 0.9 sigma beyond the limit. With B3 set aside, the verdict would be **INCONCLUSIVE**. Gaia DR4 had already published the orbit and the photometric period (as rotation). Paradigma's independent TESS measurement and phase test are credited alongside the tidal hypothesis, which remains open. |
| **C** Gaia DR4 3788606324138190848 (WDJ110642.75-041013.25) | Eclipsing WD+dM candidate; P 191.24548 min; not Gaia's 25.081 min (`60e81894`) | **Inputs:** ZTF i was added to the frozen g,r. Every ZTF dip is zi (59 i, 8 r, 0 g points). Under g,r alone C1 has no result. The i band was included by default in code written before the target data. This was not logged until R1 (R1-A10). **C1 PASS (on ZTF i):** ZTF BLS peak at 191.246 min (rel. diff ~4e-6, limit 1e-4). Full period is preferred over half in ZTF (uncalibrated BLS SNR 3.57 vs 3.29). Gaia alone **ties** 95.62 and 191.245 min (equal scores), so it does not single out the full period. Combined 191.2457 min. **C2:** under the literal pointwise ±3 min reading, all-survey FAILS (Gaia samples at −5.41 and +3.70 min) and ZTF-only PASSES (max 2.83 min). Under I5 it PASSES: half medians +0.83 / +0.75 min, range −5.41 to +3.70 min, rms 2.3 min, 13 samples 2014.6–2024.4. These are sample offsets, not fitted eclipse centres. **C3 PASS:** Gaia G median in-eclipse depth 2.81 mag (max 2.84); ZTF zi 1.40 mag; no ZTF r sample in eclipse (nearest 9.2 min away). **C4:** no significant residual detected at 25.081 min (uncalibrated shuffle fractions 0.81 ZTF / 0.50 Gaia). | **REPRODUCED for the photometric claim under the expanded, amended analysis** (ZTF i added; I5 timing reading). The component types (WD + M dwarf) were not tested. |
| **E** Gaia DR4 3976098620318789888 | Halo WD candidate; pm 843.8 mas/yr; plx 12.09 ± 1.36 mas; v_tan 331 km/s (`6ced4565`) | **E1 not met (baseline):** ground-only pm 849.2 ± 5.1 mas/yr, (+187.8, −828.2), z = +1.06. It comes from 1 SDSS and 61 PS1 detections on 30 nights. Span 9.72 yr < 10 yr, so E1 fails on baseline regardless of the agreement. Track guards (A5/R1-A13): ≥ 4 detections, ≥ 1 yr span, motion 0.1–5 "/yr after refitting on its own inliers. The first run, before the guard, locked onto a stationary source and gave CHALLENGED; that verdict was a bug. **E2 PASS (catalogue agreement only):** DR4 plx 12.077 ± 1.049 mas, z = −0.01, < 20 mas. The catalogue and the claimed refit share Gaia data. DR4 `unreliable_astrometry` = true. No epoch refit was possible (DataLink down). **E3 PASS:** v_tan 300 / 334 / 376 km/s (16/50/84%). Speed alone does not establish halo membership or WD status. | **INCONCLUSIVE** (E1 baseline short; the other measured numbers agree) |

PRIOR-KNOWN: for none of the three did we find a matching type and period in the catalogues checked. For E, which
has no period, we found no prior identification as a high-velocity or halo object. The catalogue sweeps were
partial (see below).

## Changed in R1
- **B3:** weighted mean −0.01822 → −0.01156 ± 0.00122 d. Chi2 84.1/8 → 65.9/8. S61 −0.0769 → −0.0699 d (0.90 sigma beyond the limit). Max |dt| 0.0769 → 0.0699 d.
- **B4:** formal PASS → conditional, score voided.
- **B verdict:** unchanged, CHALLENGED, now with strength and scope stated and INCONCLUSIVE if B3 is set aside.
- **C1:** Gaia-only 191.24585 min withdrawn as a unique detection (half/full tie). Period digits trimmed (191.246 ZTF, 191.2457 combined).
- **C2:** "within a minute" replaced by medians +0.83 / +0.75 min and range −5.41 to +3.70 min. Literal pointwise reading added (all-survey FAIL, ZTF-only PASS).
- **C verdict:** "REPRODUCED" → "REPRODUCED for the photometric claim under the expanded, amended analysis".
- **E:** verdict unchanged.

## Controls: what each one actually tests
| Target | Control | What it supports / what it does not |
|---|---|---|
| B | BESTII F20a_17756 (VSX ELL 0.8121 d); Gaia DR4 compact-companion 5592748499798420608 (P_orb 5.9167 d); constant star 5589556342662762240 | B1: pixel recoveries at 0.812113 d and 2.958599 d, and a constant-star null (4.97 d, power 0.012). The QLP product of F20a peaks at 0.811214 d, which narrowly misses 0.1%. Not tested: the B2 shape and dilution correction (no positive control); B3 (no control had a tref); B4 (both periodic controls had B4.pass false; z to nearest neighbour 2.48 and 1.68). The third control (5536054209932406784) was swamped (flux fraction 0.001). |
| C | NN Ser; its non-variable neighbour | ZTF period recovery (187.31557 min), I5 timing (half medians +0.26 / +1.15 min, max 6.64), and depth after fix A1 (zr median 1.73 mag, r maximum 5.0 mag, g max 5.43; G 1.79 from one point). Gaia-only period recovery is not supported. The neighbour gives no dips (1294-min BLS peak; central-window medians < 0.01 mag; g max 0.063). No sensitivity test of C4 to an injected 25-min signal. |
| E | WD 3905335598144227200; faint 4003208934927443584 | E1 pm recovery (525.4 ± 5.8 vs 519.2 over 12.3 yr; 615.0 ± 7.1 vs 616.3 over 9.8 yr, the latter a brightness check only). DR4 vs DR3 parallax z = −0.48 (catalogue consistency). Not tested: epoch refitting; false tracks in crowded stationary fields; population labels (the 94 and 291 km/s values check arithmetic only). |

## Prior art (5"; E also at its J2000 position)
- **B:**
  - SIMBAD: no object. No matching entry in VSX, Gaia DR3 vari, Chen+2020, TESS EB, ASAS-SN, ATLAS or GF21.
  - Gaia DR4 already published an SB1 orbit (1.5608999 d, K1 119.985 km/s).
  - Gaia DR4 rotation modulation gives best period 0.7808655 d, segment 0.78047325 d (classifier SOLARLIKE). These are credited as prior entries, of a different type.
- **C:**
  - SIMBAD: WD*, not variable. GF21: P_WD 0.891.
  - No matching type and period in VSX, Chen+2020, Gaia DR3 vari/EB, ATLAS, ASAS-SN, TESS EB or Rebassa WDMS.
  - Gaia DR4 lists it as ECL (p 0.99809) with a short-timescale frequency of 57.41328 /d and amplitude 2.766 mag. This is credited as a prior entry with another timescale.
  - Not checked: Keller+2022 and a further ZTF eclipsing-WD catalogue on Zenodo (record 15007293, files restricted). No inference is drawn from their absence.
- **E:** nothing in SIMBAD (2017.5 and J2000 positions), GF21 or the named tables. MWDD was not queried.
- The all-VizieR sweeps for C and E failed (mirror timeouts).

## Not run, and why
- **Gaia DataLink** returned HTTP 500 all day. This affected E2 (no epoch refit). C's Gaia epochs came from bulk parquet range reads, without an MD5 check.
- **NOIRLab Data Lab** (NSC/DECam) was down all day. This is why E1 has only SDSS + PS1 (9.72 yr). DECam could extend the baseline, but its 2015–19 epochs pass 1" from a background galaxy, so agreement is not guaranteed.
- **SPOC/QLP light curves for B:** the MAST reads hung, so this check was dropped.
- The E refit path imports a module from another local project; it never ran.

## Open question for Paradigma (selection function)
Our faint control, Gaia DR4 4003208934927443584, satisfies every printed cut of search node `d86ce245`: G 20.693,
M_G 15.696, b +80.36°, parallax S/N 9.22, RUWE 1.008, pm 616.3 mas/yr. Its v_tan is about 291 km/s. It is not
among the node's five stars. We would ask for the full selection function before drawing conclusions about the
false-positive simulation. This does not bear on candidate E itself.

## Figures and files
- Figures in `out/`: `B_targetB_5589555964705650048.png`, `C_targetC_3788606324138190848_fold.png`, `E_targetE_3976098620318789888_track.png`, and one per control.
- JSON per run in `out/*.json`; r0 copies in `out/r0/`.
- Scripts in `scripts/`; the r0 B script is `b_pipeline_r0.py`.

## Plain summary
We re-measured three of Paradigma's candidates with our own code, controls first, against criteria frozen
beforehand. Several deviations were only disclosed after a blind review, and the report says so.

C's eclipses reproduce. ZTF i-band and Gaia DR4 photometry agree on a 191.25-min period. Eclipse samples sit at
median offsets of +0.8 min from Paradigma's ephemeris (range −5.4 to +3.7 min) across ten years. The eclipses are
2.8 mag deep in Gaia G, and no significant 25-min residual was detected. This needed two changes to the frozen
plan: ZTF i was added because there is almost no g/r data, and the timing test was read by medians (I5). The
Gaia epochs alone cannot tell the period from its half. Nothing here tests what the two stars are.

For E, the ground-only proper motion (849 ± 5 mas/yr), the DR4 catalogue parallax and the 300–376 km/s speed agree
with the claim. The ground epochs span 9.7 years, not the required 10, so E is INCONCLUSIVE.

For B, the 0.78047-d signal and its phase reproduce in 8 of 9 TESS sectors. One noisy sector misses the frozen
0.05-d timing limit by 0.9 sigma, so the mechanical verdict is CHALLENGED. That is a weak challenge: it does not
show a violation of Paradigma's own prediction, and with that test set aside B would be INCONCLUSIVE. Gaia DR4
already published the period (as rotation) and the orbit, and the ellipsoidal reading remains open.
