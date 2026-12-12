# Three Paradigma "Mapping the Universe" candidates: an independent check (2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25137353.svg)](https://doi.org/10.5281/zenodo.25137353)

v1.0: doi:10.5281/zenodo.25137354 (the badge's concept DOI resolves to the latest version).

An independent check of three of the 20 astronomy candidates that [Paradigma](https://paradigma.inc) released on
its Flywheel platform on 2026-12-12 (problem "Mapping the Universe"). These are the three that public TESS, ZTF,
Gaia DR4, SDSS and Pan-STARRS data can test in days. The tests were frozen before any target data was downloaded,
and controls ran first. Every candidate is credited to its Paradigma node. Skydex follow-ups: [macrogrants/skydex#919](https://github.com/macrogrants/skydex/pull/919).

## Result

| Candidate | Paradigma's claim | Verdict |
|---|---|---|
| **B** Gaia DR4 5589555964705650048 / TIC 284736046 | Ellipsoidal binary, TESS period 0.78047 d = half the Gaia orbit, minima at Gaia conjunctions | **CHALLENGED, weakly.** The period reproduces (0.7804739 d over 9 TESS sectors). Under the frozen timing rule one sector (61, the noisiest) misses the 0.05 d limit by 0.0199 d, which is 0.9 formal sigma. With that test set aside the verdict would be INCONCLUSIVE. This does not show a violation of Paradigma's own 3-sigma prediction. |
| **C** Gaia DR4 3788606324138190848 / TIC 53206761 | Eclipsing white dwarf + M dwarf, P = 191.24548 min | **PRIOR-KNOWN, photometry reproduced.** Cavalier et al. (2026, ApJL 1009, L39; arXiv:2606.03850) already list this star as an eclipsing white dwarf + cool M dwarf with P = 191.24549 min. Our ZTF + Gaia analysis reproduces the period, the eclipse timing and the 2.8 mag eclipse depth in Gaia G, under an amended analysis (ZTF i added, timing read by medians). Paradigma's ephemeris and the published one differ by about 6 min at 2027. |
| **E** Gaia DR4 3976098620318789888 | Halo white dwarf, proper motion 843.8 mas/yr, v_tan 331 km/s | **INCONCLUSIVE.** Every measured number agrees: ground-only proper motion 849.2 ± 5.1 mas/yr, DR4 parallax 12.08 ± 1.05 mas, v_tan 300 / 334 / 376 km/s (16/50/84%). The ground epochs span 9.72 yr, short of the 10 yr the test required. |

The full scorecard, with every test number, is in [`REPORT.md`](./REPORT.md).

Two notes for Paradigma:
- For C, credit for the identification goes to Cavalier et al. Paradigma's node describes a limited search, and
  nothing here suggests copying. Their Gaia/ZTF analysis and the comparison with Gaia's 25-min timescale are their own.
- Gaia DR4 4003208934927443584, one of our E controls, passes every cut printed on Paradigma's halo-WD search node and
  is not among its five stars. That is a question about the selection function, not a problem with E.

## Credit

- **Paradigma** and **@SinatrasC** (who posted these three on Skydex with Paradigma's Discovery Well) for the candidates and the claims tested here: Flywheel nodes B `99013a64-ebf0-4d1e-af87-f961e836c6e5`,
  C `60e81894-f77c-4acb-8f51-a12bc036a525`, E `6ced4565-6493-471d-911a-14ff8765317d`, and the follow-up on E,
  `7e6161f0-8220-4dfc-bd6e-e93a44a645ee`. Their node JSON is in `flywheel_nodes_1212/`.
- **Cavalier et al. (2026)** for the earlier identification of C.
- **Gaia DPAC** for DR4, including B's orbit and photometric period and C's eclipsing classification.
- TESS (MAST), ZTF (IRSA), SDSS and Pan-STARRS1 for the public data.

## The tests

Frozen in [`CRITERIA_FROZEN.md`](./CRITERIA_FROZEN.md) (SHA-256 in `FREEZE.txt`). Every later change is in
[`AMENDMENTS.md`](./AMENDMENTS.md) with its reason and the verdict before and after.

| Test | What it checks |
|---|---|
| B1–B4 | TESS period; ellipsoidal shape and amplitude; minimum timing against Paradigma's ephemeris, per sector; contamination by neighbours |
| C1–C4 | Period in ZTF and Gaia epoch photometry; eclipse timing over the full baseline; eclipse depth; any leftover 25-min signal |
| E1–E3 | Proper motion from ground positions only, over at least 10 yr; parallax; tangential velocity |
| Prior art | SIMBAD, VSX, Gaia DR3/DR4 variability tables, ZTF and TESS eclipsing-binary catalogues, within 5 arcsec |

**Controls** (same code, run before the targets): two known ellipsoidal variables and a constant star for B; NN Ser and
a non-variable neighbour for C; two fast white dwarfs for E.

## Limitations

Each point is in REPORT.md, with numbers.

- B's challenge rests on one sector at 0.9 sigma, and no control exercised the timing test.
- C needed two changes to the frozen plan (ZTF i, median timing). Under the strict frozen g,r inputs there is no result.
- E's epoch refit from Gaia per-transit data was not possible: the Gaia DataLink service was down all day, as was
  NOIRLab Data Lab (DECam).
- The prior-art search was incomplete (MWDD and some VizieR sweeps failed). The referee found the C paper.
- Our reductions are independent, but they use largely the same observations as Paradigma's.
- The 16 Roman LMC candidates and candidate D were not examined.
- This was checked by three rounds of blind AI referee review (round 1 and 2 major revision, round 3 accept). It is
  not peer-reviewed.

## Contents

- `REPORT.md`: scorecard, controls, prior art, limitations.
- `CRITERIA_FROZEN.md`, `FREEZE.txt`, `AMENDMENTS.md`: the frozen tests and every later change.
- `RESPONSE_TO_ROUND1.md`, `RESPONSE_TO_ROUND2.md`: our answers to the referee.
- `referee/`: the three referee reports, the round-1 prompt and each round's audit scripts and outputs.
- `out/`: per-candidate and per-control JSON, figures and logs; `out/r0/`, `out/r1/` hold earlier rounds.
- `data/`: ZTF light curves, Gaia DR4 tables and epoch photometry, SDSS/PS1 positions, prior-art queries.
  The TESS cutouts (about 0.8 GB) are not included; `scripts/b_pipeline.py` fetches them from MAST.
- `scripts/`: the pipelines.

## Reproduce

```bash
python -I scripts/b_pipeline.py targetB_5589555964705650048 110.921898 -36.682117 --pclaim 0.78047 --porb 1.56094 --tref 2461406.607 --pephem 0.7804738
python -I scripts/c_pipeline.py targetC_3788606324138190848 166.677924 -4.170419 3788606324138190848 0.1328093611111111 2461406.54764
python -I scripts/e_pipeline.py targetE_3976098620318789888 3976098620318789888 --claim_pm 843.8 --claim_plx 12.09 --claim_plx_err 1.36
```

They need numpy, scipy, pandas, astropy, astroquery, lightkurve, pyvo, pyarrow and requests.

## How this was made

I directed the work. AI agents (Claude) wrote the code and ran the analysis, and a separate blind AI referee
re-derived the numbers in three rounds. All data are public. Corrections are welcome as issues.

License: CC-BY-4.0.
