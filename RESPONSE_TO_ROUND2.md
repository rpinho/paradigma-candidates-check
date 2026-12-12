# Response to referee round 2 (MAJOR REVISION), 2026-12-12

Changes are logged in AMENDMENTS.md as R2-A15 to R2-A18, dated. The r1 report and the pre-R2 amendments are kept in
out/r1/. CRITERIA_FROZEN.md is not edited (sha256 f49fa64a...faf21).

**1 [FATAL] C is PRIOR-KNOWN. FIXED, accepted in full.** Our saved SIMBAD record (out/prior_art2.json, C) already
listed TIC 53206761 and bibcode 2026ApJ..1009L..39C. We read the object type (WD*) and did not follow the bibcode.
The miss is ours, and AMENDMENTS says the referee found it.
The C verdict is now "PRIOR-KNOWN, photometry independently reproduced under the amended analysis". Cavalier et al.
2026 (ApJL 1009 L39; arXiv:2606.03850, 2 June 2026) are credited for the earlier identification. Paradigma is
credited for the Gaia/ZTF analysis, the sample-based ephemeris and the comparison with Gaia DR4's short timescale.
The report says plainly that Paradigma's node describes a limited search and that there is no basis to infer copying.
The scorecard, prior-art section, "Changed in R2", amendments (R2-A15) and plain summary are updated. The AMENDMENTS
header now corrects its blanket "every deviation is logged" claim.
Not verified: we checked the SIMBAD cross-identification and the bibcode in our own record, but did not re-read the
paper's table. The paper's period and T0 are as quoted by the referee.

**2 Two ephemerides. FIXED.** R2-A16 and the C row now report the 6.07-min offset between the published T0 propagated
by 2552 cycles (BJD_TDB 2461406.54342) and Paradigma's 2461406.54764. No significance is given, because the epoch
conventions and covariances are not available on a common definition. No period evolution is inferred. C2 is
unaffected. The plain summary says the two schedules should be reconciled before follow-up.

**3 --pephem guard. FIXED.** scripts/b_pipeline.py exits with an error if --tref is given without --pephem. The full
target invocation is in R2-A17. Outputs are unchanged. The B numbers match the referee's table: −0.011560 ±
0.001217 d, chi2 65.87/8. The B1 wording now reads "within 0.1% in 5/9, near the signal in 8/9" in the scorecard and
plain summary.

**4 Labels. FIXED.** The scorecard says the 3.568/3.286 scores are for ZTF i+r (N = 67), and the tie is described as
"Gaia-only BLS". Precision stays at 191.246 (ZTF) and 191.2457 min (combined).

**5 E. No change needed beyond attribution.** The unreliable_astrometry flag is now attributed to node 6ced4565.
The 4.74047 vs 4.74 factor is logged in R2-A18 (negligible).

**6 Provenance wording. FIXED.**
- REPORT now says "according to the run record, controls ran first within each battery".
- AMENDMENTS header corrected.
- The r0 "Verdict notes" are marked HISTORICAL.
- The sensitivity reference now points to arena_1212/paradigma_referee/r1/_referee_audit/b.txt.
- R2-A18 states that the surviving E control logs postdate the first target run and that the original E controls
  cannot be verified unchanged.
- R2-A18 withdraws round 1's "invocations are recorded"; they are recorded only where written in AMENDMENTS.
- R2-A18 states that raw JSON booleans (B4.pass, the Gaia C1 selected peak) are not adjudicated scores.

**7 Control coverage. FIXED.** In the controls table, B4 now reads "tested, failed validation". C4's negative claim
is restricted to the residual test (masked, orbit subtracted, no injection calibration) and says nothing about the
unmasked data. R2-A18 notes the similar unmasked Gaia LS powers near 25.08 and 191.24 min. Injection, timed-binary
and stationary-field tests remain undone and are listed as untested.

**8 B and E prior-art statements.** Retained as limited statements. No change.

Disputed: none.
