# CRITERIA_FROZEN: independent check of Paradigma's public "Mapping the Universe" candidates

Frozen 2026-12-12, before any light curve, epoch photometry or epoch astrometry of these targets was downloaded.
Claims come from the Flywheel node JSON saved in flywheel_nodes_1212/ (public read API, no login).
SHA-256 of this file goes in FREEZE.txt. Later changes go in AMENDMENTS.md with before/after verdicts, never silently.

## Scope
In: the candidates whose claims public data can test in days.
- **B:** Gaia DR4 5589555964705650048 / TIC 284736046, ellipsoidal binary, P_phot = 0.78047 d = P_orb/2.
- **C:** Gaia DR4 3788606324138190848, eclipsing WD+dM, P = 191.24548 min, ephemeris BJD 2461406.54764.
- **E:** Gaia DR4 3976098620318789888, halo WD, pm 843.8 mas/yr, plx 12.09 ± 1.36 mas.
Listed, not scored: the 16 Roman LMC variables (no independent public data at their depth; OGLE-IV only, noted as prior-art search),
and D (needs a new Roman-quality image to confirm; we only check that DR4 epoch astrometry shows the bend).

## Controls first (run before the targets, with the same code)
- B: a known TESS ellipsoidal variable with a published period, plus a constant star of similar G in the same TESS sectors.
- C: a known eclipsing WD+dM in ZTF (e.g. a published PCEB), plus a non-variable neighbour.
- E: a known high-pm WD with a published parallax, run through the same pm/parallax pipeline.
A control that fails voids that target's test until fixed (logged in AMENDMENTS.md).

## Tests and pass/fail
**Prior art (all):** SIMBAD, VSX, Gaia DR3 vari tables, ZTF periodic catalogues (Chen+2020), TESS EB catalogue, MWDD and
Gentile Fusillo WD catalogues, within 5". A prior identification of the same type and period counts as **PRIOR-KNOWN**
(it is credited, not a refutation of the physics).

**B (TESS FFI, all available sectors, pixel-level aperture photometry plus the SPOC/QLP light curve if present):**
- B1: the strongest periodogram peak lies within 0.1% of 0.78047 d, or that period's 2x alias (1.56094 d).
- B2: folded at 1.56094 d, the two minima are unequal and the maxima equal, as ellipsoidal variation predicts; amplitude 0.3–0.9%.
- B3: the minima fall within 0.05 d of BJD 2461406.607 + n·0.7804738 propagated across sectors.
- B4: contamination. No neighbour within 2 TESS pixels (42") with ΔTmag < 3 shows the same period in its own pixels.
Verdict: REPRODUCED if B1–B4 all pass; CHALLENGED if B1 or B3 fails or B4 shows a blend; else INCONCLUSIVE.

**C (ZTF DR public light curves g, r; Gaia DR4 epoch photometry):**
- C1: BLS or phase-dispersion minimum within 0.01% of 191.24548 min in ZTF.
- C2: in-eclipse points fall within ±3 min of the ephemeris, across the full ZTF baseline.
- C3: eclipse depth > 1.5 mag in ZTF r or Gaia G.
- C4: no power at 25.081 min after the eclipses are masked (report the FAP of that peak).
Verdict: REPRODUCED if C1–C3 pass; CHALLENGED if C1 or C2 fails; C4 is reported either way.

**E (Gaia DR4 astrometry plus Pan-STARRS1 / Legacy Survey positions):**
- E1: proper motion from catalogue positions spanning ≥ 10 yr, with no Gaia input, agrees with 843.8 mas/yr within 3σ.
- E2: DR4 parallax (catalogue, and our refit if epoch astrometry exists) agrees with 12.09 ± 1.36 within 3σ and is < 20 mas.
- E3: v_tan = 4.74·pm/plx, with its 68% interval; the halo claim survives if v_tan > 200 km/s at the 16th percentile.
Verdict: REPRODUCED if E1–E3 pass; CHALLENGED if E2 gives plx > 20 mas or E3 fails; else INCONCLUSIVE.

## Output
One scorecard row per candidate (claim, test, number, verdict, credit to Paradigma's node ID), then a blind clean-room
referee (up to 3 rounds; only FATAL blocks), then Zenodo. Each verdict can be posted as a reproduction or challenge node on
Flywheel only from Ricardo's own account (a sign-in is his).
