# Independent check of three Paradigma "Mapping the Universe" candidates (B, C, E)

Internal report. Run 2026-12-12 under `CRITERIA_FROZEN.md` (sha256 `f49fa64a…faf21`, matches
`FREEZE.txt`; file not edited). Every interpretation and deviation is in `AMENDMENTS.md` with reason and, where it
mattered, the verdict before and after. Public data only, no sign-ins, nothing posted. Not yet refereed (the
clean-room referee step in the criteria has not been run).

Claims credited to Paradigma (Paradigma Discovery Well), Flywheel nodes:
- **B** `99013a64-ebf0-4d1e-af87-f961e836c6e5` (search node `58f0a847-4861-4927-93cd-54d20e495ae2`)
- **C** `60e81894-f77c-4acb-8f51-a12bc036a525` (search node `e6b9c8c5-da49-4a28-a2d4-ad7137d66594`)
- **E** `6ced4565-6493-471d-911a-14ff8765317d` (search node `d86ce245-a453-43f8-940e-aa0940a6ec78`; Codex follow-up `7e6161f0-8220-4dfc-bd6e-e93a44a645ee`)

## Scorecard

| Cand. | Claim (Paradigma node) | Test results (ours) | Verdict |
|---|---|---|---|
| **B** Gaia DR4 5589555964705650048 / TIC 284736046 | Ellipsoidal binary, P_phot = 0.78047 d = P_orb/2, minima at Gaia conjunctions (`99013a64`) | **B1 PASS**: strongest peak 0.7804739 d over 9 TESS FFI sectors (7, 33, 34, 61, 87, 88, 108, 109, 110), rel. diff 5.0e-6 (limit 1e-3); top peak in 8/9 sectors (S61 noisy). **B2 FAIL**: dilution-corrected semi-amplitude 0.61% (aperture 0.305%, flux fraction 0.50) is inside 0.3–0.9%, and minima are unequal at 3.2 sigma, but maxima are unequal at 15.6 sigma (sin-phi term 0.089% in aperture = 29% of the cos-2phi term; limit 25%). B2's unequal-minima part had no passing control (A3/A3b), so B2 is reported, not scored. **B3 FAIL (one sector)**: minima vs BJD 2461406.607 + n·0.7804738: 8 sectors within 0.031 d; sector 61 −0.077 ± 0.022 d (limit 0.05). **B4 PASS**: amplitude-map centre 0.60" ± 0.63" from target (z = 1.4); the near-twin neighbour TIC 284736056 (22.6", dTmag 0.14) is excluded at z = 50, and TIC 284736063 (31", dTmag 1.5) at z = 71. | **CHALLENGED** under the frozen rule (B3 fails, on S61 only). In substance: period, source pixel and phase in 8/9 sectors reproduce. The period is already in Gaia DR4 (as rotation), not as ellipsoidal |
| **C** Gaia DR4 3788606324138190848 (WDJ110642.75-041013.25) | Eclipsing WD+dM, P = 191.24548 min, T0 = BJD_TDB 2461406.54764, not Gaia's 25.081 min (`60e81894`) | **C1 PASS**: ZTF-only BLS best 191.24625 min (rel. diff 4.0e-6; limit 1e-4). Gaia DR4 epoch photometry alone gives 191.24585 min (1.9e-6), ZTF+Gaia 191.24572 min (1.3e-6). **C2 PASS**: 13 in-eclipse points (7 ZTF zi, 6 Gaia G), 2014.6–2024.4: median O−C +0.83 min (first half) and +0.75 min (second half), max abs. 5.4 min (limit 8.5), rms 2.3 min. **C3 PASS**: Gaia G in-eclipse median depth 2.81 mag (max 2.84); ZTF zi 1.40 mag; no ZTF r point falls in eclipse (only 8 r points). **C4 (report only)**: with eclipses masked and the orbit removed, no power at 25.081 min: shuffle FAP 0.81 (ZTF), 0.50 (Gaia). | **REPRODUCED** (not PRIOR-KNOWN: Gaia DR4 lists it as ECL at 25.081 min; no catalogue has 191 min) |
| **E** Gaia DR4 3976098620318789888 | Halo WD candidate, pm 843.8 mas/yr, plx 12.09 ± 1.36 mas, v_tan 331 (+42/−33) km/s (`6ced4565`) | **E1 not met (span)**: ground-only pm (SDSS DR16 + PS1 DR2, blind moving-track search, 62 detections on 30 nights) is 849.2 ± 5.1 mas/yr, (pmra, pmdec) = (+187.8 ± 6.7, −828.2 ± 5.6), z = +1.06 against 843.8. But the epochs span 9.72 yr (2005.36–2015.08), short of the required 10 yr, because DECam/NSC epochs could not be fetched (Data Lab down all day). **E2 PASS (catalogue only)**: DR4 plx 12.077 ± 1.049 mas, z = −0.01 against the claim, < 20 mas; our epoch refit could not run (Gaia DataLink HTTP 500 all day). **E3 PASS**: v_tan 334 km/s, 68% interval 300–376 km/s (Monte Carlo with plx sigma 1.36 mas); 16th percentile 300 > 200. | **INCONCLUSIVE** (only E1's 10-yr baseline is missing; every measured number agrees with the claim) |

PRIOR-KNOWN rule: "prior identification of the same type and period". None of the three meets it (see prior art).

## Key numbers
- **B:** P = 0.7804739 d (claim 0.78047; Gaia DR4 rotation-modulation segment 0.78047325 d). Intrinsic semi-amplitude 0.61% (claim ≈ 0.56%). Minima offsets vs the claimed ephemeris, in d: −0.030, −0.027, −0.006, **−0.077 (S61)**, −0.003, −0.022, −0.021, −0.022, −0.002. Weighted mean −0.018 ± 0.001 d; chi2 84 for 8 dof (scatter beyond the formal errors). Centroid 0.60" from the target; neighbour at 22.6" excluded.
- **C:** P = 191.24572 min (ZTF+Gaia, 3741 d), 191.24625 (ZTF, 67 points, 2130 d), 191.24585 (Gaia, 78 transits, 1966 d). Depth G 2.81 mag, zi 1.40 mag. Median O−C +0.8 min.
- **E:** pm 849.2 ± 5.1 mas/yr (ground, no Gaia) over a 9.72-yr span. DR4 plx 12.077 ± 1.049 mas. v_tan 300 / 334 / 376 km/s (16/50/84%).

## Controls (run before each target with the same code)
| Target | Control | Result |
|---|---|---|
| C | NN Ser (Gaia DR4 1191504471436192512; P = 0.13008017141 d, T0 = BMJD(TDB) 55307.4003018) | C1 PASS (ZTF 187.31557 min, rel. diff 6.6e-7). C2 PASS (in-eclipse O−C medians +0.3 / +1.2 min, max 6.6). C3 PASS after fix A1 (zr in-eclipse median depth 1.73 mag, G 1.79, max 5.0). C4 null (FAP 0.70) after fix A2. Gaia-only BLS misses NN Ser's period (1 G point in eclipse), so Gaia alone is not a C1 instrument at this duty cycle |
| C | Non-variable neighbour of NN Ser (Gaia DR4 1191503715521671552, G 17.25) | No false positive: BLS best 1294 min, 0 in-eclipse points, depth < 0.01 mag |
| B | BESTII F20a_17756 (VSX ELL, 0.8121 d) | B1 PASS (0.81211 d, 8 sectors). The light curve is a single sinusoid, so the B2 shape can't be tested on it (A3) |
| B | Gaia DR4 vari_compact_companion 5592748499798420608 (P_orb 5.9167 d) | B1 PASS (2.95860 d = P_orb/2, rel. diff 8.5e-5; QLP 2.95830 d). B2 minima difference not detected (0.5 sigma): B2's unequal-minima part is uncontrolled |
| B | Gaia DR4 vari_compact_companion 5536054209932406784 | Unusable: a Tmag 4.8 star 38" away swamps the aperture (flux fraction 0.001) |
| B | Constant star Gaia DR4 5589556342662762240 (G 13.19, 2.8' from B) | No false positive: best peak 4.97 d, power 0.012; 2nd-harmonic amplitude 0.002 ± 0.004% |
| E | WD Gaia DR4 3905335598144227200 (DR3 plx 26.68 ± 0.35) | E1 PASS: 525.4 ± 5.8 vs Gaia 519.2 mas/yr (z = 1.05) over 12.3 yr. E2: DR4 vs DR3 parallax z = −0.48. E3 correctly negative (v_tan 94 km/s, disc) |
| E | Faint WD-like Gaia DR4 4003208934927443584 (G 20.69) | pm 615.0 ± 7.1 vs Gaia 616.3 (z = −0.18). Span 9.8 yr, the same SDSS-then-PS1 limit as E. Recovers the Gaia pm at E's brightness |

On the target, E1's code first locked onto a stationary source (pm 12 mas/yr). The controls had not exposed this
bug. Fix A5 was made after seeing the target and is logged with before/after verdicts; the controls were rerun and
did not change.

## Prior-art search (5", plus E's J2000 position)
- **B:**
  - SIMBAD: no object.
  - Nothing in VSX, Gaia DR3 vari, Chen+2020, TESS EB (Prša+2022), ASAS-SN, ATLAS or GF21.
  - Gaia DR4 `nss_two_body_orbit`: SB1 with P = 1.5608999 ± 0.0000199 d, K1 = 120.0 km/s.
  - Gaia DR4 `vari_rotation_modulation`: best period 0.78087 d, segment period 0.78047325 d, `rv_period` 1.5609 d. Classifier: SOLARLIKE (p = 0.87, p_ELL = 0.0002).
  - So Gaia DR4 already publishes the period and the orbit, reading the signal as rotational modulation. Paradigma's node says so. Same period, different type, so not PRIOR-KNOWN under the rule.
- **C:**
  - SIMBAD: 2MASS J11064277-0410123, type WD*, not listed as variable.
  - GF21: WDJ110642.75-041013.25, P_WD = 0.89.
  - Nothing in VSX, Chen+2020, Gaia DR3 vari/EB, ATLAS, ASAS-SN, TESS EB or Rebassa-Mansergas WDMS.
  - Gaia DR4 `vari_short_timescale`: frequency 57.413 /d (25.081 min), amplitude 2.77 mag. Classifier: ECL, p = 0.998.
  - A web search found no publication. The Keller+2022 ZTF eclipsing-WD table could not be located on VizieR, so it was not checked.
  - Not PRIOR-KNOWN.
- **E:**
  - SIMBAD: nothing at the 2017.5 or the J2000 position.
  - Nothing in GF21 (DR3 had no parallax), VSX or the other tables.
  - MWDD was not queried directly (no API; GF21 is its main input).
  - Not PRIOR-KNOWN.
- The all-VizieR sweeps for C and E failed (CfA mirror timeouts; CDS VizieR/SIMBAD returned 404 all day). The named catalogues and SIMBAD (Harvard mirror) did run. Results are in `out/prior_art.json` and `out/prior_art2.json`.

## What could not be run, and why
- **Gaia DataLink** (epoch astrometry and photometry) returned HTTP 500 "Unable to create connection to database" all day. So there is no E2 parallax refit. C's Gaia epoch photometry came from the public DR4 bulk parquet store instead, read by HTTP range at row-group level, so the per-file MD5 could not be checked.
- **NOIRLab Data Lab TAP** (NSC DR2 / DECam) returned a JDBC pool error all day. This is the only reason E1's baseline is 9.72 yr rather than ≥ 10 yr. Rerunning `scripts/e_pipeline.py` when Data Lab is back would settle E1. Paradigma's own caveat applies: the DECam 2015–19 epochs pass 1" from a background galaxy.
- **B's SPOC/QLP light-curve cross-check** (`scripts/b_lcproducts.py`) hung twice on MAST reads and was stopped. B1 rests on our FFI pixel photometry only.

## Notes on Paradigma's nodes
- **B, maxima.** The folded light curve has clearly unequal maxima: a once-per-orbit sin term of about 0.18% intrinsic. That is roughly the size Doppler beaming gives for K1 = 120 km/s, but spots on a synchronised star (Gaia DR4's reading) would also do it; the sign was not checked. Minima scatter beyond their formal errors (chi2 84/8). Both keep the spot alternative alive, which Paradigma also concedes.
- **C, data.** ZTF has almost no g/r photometry at this position (59 zi, 8 zr, 0 zg points, the same as Paradigma's). The ZTF BLS peak is the highest but by a modest margin (SNR 3.57 against 3.29 for the next peak). The Gaia epochs are the stronger leg.
- **E, search completeness.** The faint control Gaia DR4 4003208934927443584 passes every cut stated on search node `d86ce245`: G 20.69, pm 616 mas/yr, plx 10.01 ± 1.09, M_G 15.7, RUWE 1.01, b = +80°. Its v_tan is about 291 (263–327) km/s. It is not among that node's five stars. Either an unstated cut removed it or the search is incomplete. Worth asking before relying on the false-positive simulation.

## Figures (out/)
- `B_targetB_5589555964705650048.png`: periodogram, fold at 1.56094 d, amplitude map.
- `C_targetC_3788606324138190848_fold.png`
- `E_targetE_3976098620318789888_track.png`
- One figure per control: `B_ctrl*`, `C_ctrl*`, `E_ctrl*`.
- Full numbers are in `out/*.json`. Scripts are in `scripts/` (b_pipeline.py, c_pipeline.py, e_pipeline.py, gaia_bulk_ep.py, prior_art*.py).

## Plain summary
We re-measured three of Paradigma's public candidates with our own code, running controls first, against criteria
frozen beforehand.

The white-dwarf + M-dwarf eclipser C reproduces cleanly. ZTF and Gaia DR4 epochs each give the 191.2455-min period
to a few parts per million. Eclipses land within a minute of Paradigma's ephemeris across ten years and are 2.8 mag
deep in Gaia G. There is no trace of Gaia's catalogued 25-min period.

For the fast white dwarf E, every number we could measure agrees with the claim: a ground-only proper motion of
849 ± 5 mas/yr, the DR4 parallax, and a tangential speed of 300–376 km/s. But the ground epochs span 9.7 years, not
the 10 we required, because the DECam archive and the Gaia epoch service were down. So E is INCONCLUSIVE, not refuted.

For the TESS ellipsoidal candidate B, the 0.78047-d signal, its source pixel and its phase reproduce in 8 of 9
sectors. Under the pre-registered rule it is formally CHALLENGED, because one noisy sector's minimum sits
0.077 ± 0.022 d off the ephemeris against a 0.05-d limit. The folded light curve also shows unequal maxima. Gaia DR4
already publishes both the period (as starspot rotation) and the orbit, so B's new content is the ellipsoidal
reading, and that stays open.
