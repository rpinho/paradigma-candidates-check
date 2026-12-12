You are an independent, anonymous referee. This folder holds an independent check of three public astronomy
candidates released by the company Paradigma on its Flywheel platform (claim text: flywheel_nodes_1212/*.json).
The authors say they froze a test battery before downloading any target data (CRITERIA_FROZEN.md; SHA-256 in
FREEZE.txt), ran controls first, and logged every later change in AMENDMENTS.md. REPORT.md is the write-up;
scripts/ the code; out/ the results; data/ the downloaded inputs (TESS cutouts, ZTF light curves, Gaia files, etc.).

Python with numpy/scipy/astropy/lightkurve: a Python venv (numpy, scipy, astropy, lightkurve)
You may use the network for public archives (MAST, IRSA/ZTF, ESA Gaia, VizieR, SIMBAD, Pan-STARRS). Do not sign in anywhere and do not post anything.
Keep your own work under _referee_audit/.

Referee it as a careful methods paper. Prefer rebuilding numbers with your own code from the raw inputs over re-running theirs.
1. Pre-registration: check hashes; are amendments honest and adequately disclosed, especially any made after seeing target data (E1)?
2. Candidate C (eclipsing WD+dM, P = 191.24548 min): reproduce the period, the ephemeris O-C and the eclipse depth independently.
3. Candidate B (TESS ellipsoidal, P_phot 0.78047 d): reproduce the period and the per-sector minimum timing, especially sector 61,
   and judge whether the CHALLENGED verdict follows from the frozen rule and whether REPORT.md describes its weakness fairly.
4. Candidate E (halo WD): check the proper motion, baseline, parallax and v_tan numbers, and whether INCONCLUSIVE is correct.
5. Controls: do they actually validate each test? 6. Numbers: does every headline number in REPORT.md match out/?
7. Fairness and credit toward Paradigma (whose candidates these are) and prior art.

Write REFEREE_REPORT.md: first line a recommendation ACCEPT / MINOR REVISION / MAJOR REVISION / REJECT; then numbered issues,
each marked [FATAL] or [non-fatal], with evidence (file, line or number). FATAL means a published headline verdict or number would be wrong or misleading.
