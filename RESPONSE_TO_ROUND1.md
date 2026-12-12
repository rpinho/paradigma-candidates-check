# Response to referee round 1 (MAJOR REVISION), 2026-12-12

All changes are in AMENDMENTS.md (R1-A8 to R1-A14) with before/after verdicts. The r0 report, amendments, B JSON,
figure and log are kept in out/r0/. CRITERIA_FROZEN.md is not edited (sha256 still f49fa64a...faf21).

**1 [FATAL] B3 clock. FIXED.** The referee is right: B3 used half the B2 fold period (0.7804700 d), not the frozen
0.7804738 d. This was a coding error. scripts/b_pipeline.py now has --pephem; B3 fits and predicts with
2 x 0.7804738 d, and B2 still folds at 1.56094 d. The r0 script is kept as scripts/b_pipeline_r0.py. After the rerun
the per-sector offsets match the referee's table to 1e-5 d: weighted mean -0.01156 +- 0.00122 d, chi2 65.87/8
(was -0.01822, 84.13/8). The mechanical verdict is unchanged (CHALLENGED; S61 -0.06994 d). Logged as R1-A8.

**2 [FATAL] Strength and scope of B's challenge. FIXED.** The scorecard now says S61 exceeds the limit by 0.0199 d,
0.90 formal sigma, and that S61's own strongest peak is 4.87 d. It gives the referee's sensitivity reductions
(-0.021, -0.013, -0.041, -0.074 d) and the clustered SE of 0.037 d, labelled sensitivity only and not adopted. It
states that the check does not show a violation of Paradigma's 3-sigma prediction, and that B would be INCONCLUSIVE
with B3 set aside. Logged as R1-A9.

**3 [FATAL] C passband and C2 readings. FIXED (disclosed).** c_pipeline.py was written at 15:13 local, before the
target ZTF file was fetched at 15:33, and used all ZTF bands by default. Including zi was never a logged decision,
although Paradigma's node (read before the freeze) already showed the target is mostly zi. Under the frozen g,r
alone, C1 has no result. Both C2 readings are now shown: literal pointwise +-3 min gives all-survey FAIL (Gaia -5.41,
+3.70) and ZTF-only PASS; I5 gives PASS. I5 is now described as an amendment, not a clarification. The verdict now
reads "REPRODUCED for the photometric claim under the expanded, amended analysis", and the report says the component
types were not tested. Logged as R1-A10 and R1-A11.

**4 [FATAL] C precision and Gaia tie. FIXED.** The report discloses the Gaia-only 95.62 / 191.245 min tie (equal
scores; refinement hid it) and withdraws the Gaia-only period as a unique detection. Grid digits are dropped (191.246
min ZTF, 191.2457 min combined). "Within a minute" is replaced by the half medians +0.83 / +0.75 min, range -5.41 to
+3.70 min and rms 2.3 min, labelled as sample offsets, not fitted centres. Logged as R1-A11.

**5 Integrity and scope. FIXED.** The "none yet" placeholder is superseded. REPORT now states that the hash and file
times show integrity against the local record only, not dating of I1-I7. It also delimits scope: Roman variables
and D were not examined.
Partly addressed: the original control runs were overwritten by later reruns. Only the first E target run (bug) and
the r0 B outputs were preserved. Invocations are recorded in AMENDMENTS. From now on, runs are kept under versioned
names.

**6 E. FIXED.** The guards (>= 4 detections, >= 1 yr, 0.1-5 "/yr after refit) and the original bug verdict
(CHALLENGED) are now stated. The final fit moves at 849.2 mas/yr. E2 is described as catalogue agreement only, with
DR4 unreliable_astrometry = true. The "would settle E1" guarantee is removed: DECam could extend the baseline, but
blending may prevent agreement. The outage attribution is corrected: Gaia's outage affected E2, Data Lab's affected
E1. The external-module import is disclosed. Speed alone is said not to establish halo membership or WD status. The
referee's independent pm (849.197 +- 5.19) and v_tan (299.6/333.3/375.4) agree with ours.

**7 Control scope. FIXED.** A per-test table now says what each control supports and does not. B4's formal score is
voided (both periodic controls failed B4), and the target centroid is kept as conditional localisation evidence. No
control exercised B3. C4 is reworded "no significant residual detected", with the shuffle test called uncalibrated
and the 20 zeroed singleton bins noted.
Not done in this round: injection tests through S61, a timed-binary control, and crowded stationary fields for E.
These are listed as untested, not claimed.

**8 Numerical labels. FIXED.** The B4 +-0.63" is replaced by coordinate SEs (0.46", 0.43"), and its distances are
called not calibrated rejection significances. B1 per-sector wording now reads "near the signal in 8/9, within 0.1%
in 5/9". The NN Ser 5.0 mag is labelled as the r maximum (g 5.43), and the neighbour's "< 0.01" as central-window
medians. The B2 sigmas are labelled harmonic proxies with white-noise errors.

**9 Credit and prior art. FIXED.** The report now says "no matching type and period found in the catalogues checked".
For E, prior identification is defined without a period. Gaia DR4's SB1 orbit and rotation period (B) and its ECL
classification with a 25-min timescale (C) are credited as prior entries. Paradigma's independent TESS analysis and
phase test are credited alongside the tidal hypothesis, and the Codex follow-up 7e6161f0 is credited for E's motion
check. The report notes that Keller+2022 and Zenodo record 15007293 were not checked, and draws no inference from
that. The extra faint fast star is framed as a question about the search's selection function, not as a finding
against candidate E.

Disputed: none.
