# LAUNCH_FACTS: Paradigma candidates check (2026-12-12)

Facts for anyone announcing this result. Each line is checked against the files here.

- What: an independent, pre-registered check of 3 of the 20 astronomy candidates Paradigma released on Flywheel on 2026-12-12 ("Mapping the Universe"). Posted on Skydex by @SinatrasC with Paradigma's Discovery Well.
- Why these 3: the only ones public TESS, ZTF, Gaia DR4, SDSS and Pan-STARRS data can test in days. The 16 Roman LMC variables and candidate D were not examined.
- Method: tests frozen before any target data (SHA-256 f49fa64a...faf21 in FREEZE.txt); controls first; every change logged in AMENDMENTS.md.
- Referee: blind clean-room AI referee, 3 rounds. R1 MAJOR REVISION (4 FATAL, fixed), R2 MAJOR REVISION (1 FATAL: C prior-known, fixed), R3 ACCEPT. Not peer-reviewed.
- B (Gaia DR4 5589555964705650048 / TIC 284736046, ellipsoidal binary): period 0.7804739 d reproduces over 9 TESS sectors. Sector 61 misses the frozen 0.05 d timing limit by 0.0199 d = 0.9 sigma. Verdict CHALLENGED (weak); INCONCLUSIVE without that test. Not a violation of Paradigma's own 3-sigma forecast.
- C (Gaia DR4 3788606324138190848 / TIC 53206761, eclipsing WD + M dwarf): PRIOR-KNOWN. Cavalier et al. 2026, ApJL 1009, L39 (arXiv:2606.03850, 2 June 2026), P = 191.24549 min. Our photometry reproduces period, timing and 2.81 mag Gaia G depth (amended analysis: ZTF i added, timing by medians). No basis to infer copying.
- E (Gaia DR4 3976098620318789888, halo WD): INCONCLUSIVE. pm 849.2 +/- 5.1 mas/yr (ground only), plx 12.077 +/- 1.049 mas (DR4), v_tan 300/334/376 km/s, all agree; ground baseline 9.72 yr < 10 yr required.
- Side note: Gaia DR4 4003208934927443584 passes Paradigma's printed halo-WD cuts but is not in their five (a selection-function question).
- Links: repo https://github.com/rpinho/paradigma-candidates-check ; DOI 10.5281/zenodo.25137354 (concept 10.5281/zenodo.25137353) ; Skydex follow-ups https://github.com/macrogrants/skydex/pull/919
- Do not say: "refuted", "debunked", "Paradigma copied", "confirmed". Say "already published" for C and "weak challenge" for B.
- How made: Ricardo directed; AI agents (Claude) wrote code and ran analysis; blind AI referee.
