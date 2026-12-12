"""Candidate-C test battery (C1-C4) per CRITERIA_FROZEN.md + AMENDMENTS I5. Same code for controls and target.
usage: python -I c_pipeline.py NAME RA DEC GAIA_SID P_DAYS T0_BJD [--neighbour]"""
import sys, os, json, argparse
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import numpy as np, pandas as pd
from astropy.timeseries import BoxLeastSquares, LombScargle
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
ap.add_argument("sid", type=int); ap.add_argument("P", type=float); ap.add_argument("T0", type=float)
ap.add_argument("--neighbour", action="store_true"); ap.add_argument("--fgrid", type=int, default=100)
a = ap.parse_args()
rng = np.random.default_rng(20261212)
res = dict(name=a.name, ra=a.ra, dec=a.dec, gaia_sid=a.sid, P_claim_d=a.P, P_claim_min=a.P * 1440, T0=a.T0)

# ---------------- data
z = ztf_lc(a.ra, a.dec, a.name)
res["ztf_rows_raw"] = int(len(z))
z = z[(z.catflags == 0)].copy()
z["bjd"] = bjd_tdb(z.mjd.values + 15 / 86400, a.ra, a.dec)     # mid-exposure (30 s)
z["band"] = z.filtercode.astype(str)
z["key"] = z.band + "_" + z.oid.astype(str)
# drop tiny per-oid sets
z = z.groupby("key").filter(lambda g: len(g) >= 5)
z["dm"] = z.mag - z.groupby("key").mag.transform("median")
res["ztf_points"] = {b: int((z.band == b).sum()) for b in sorted(z.band.unique())}
res["ztf_baseline_d"] = float(z.bjd.max() - z.bjd.min()) if len(z) else 0

g = None
try:
    from gaia_bulk_ep import fetch
    gp = fetch(a.sid)
    if gp is not None and len(gp):
        g = gp
except Exception as e:
    res["gaia_ep_error"] = repr(e)

def explode_gaia(gp):
    """Gaia DR4 epoch photometry: one row per FoV transit. g_obs_time = BJD(TCB) - 2455197.5."""
    t = gp.g_obs_time.values.astype(float); m = gp.g_mag.values.astype(float)
    ok = np.isfinite(t) & np.isfinite(m)
    bjd = t[ok] + 2455197.5
    bjd = bjd - 1.550519768e-8 * (bjd - 2443144.5003725)  # TCB -> TDB (linear), ~20 s
    return pd.DataFrame(dict(bjd=bjd, mag=m[ok], band="G")), int((~ok).sum())

gdf = None
if g is not None:
    try:
        gdf, nbad = explode_gaia(g); res["gaia_nonfinite"] = nbad; gdf["dm"] = gdf.mag - gdf.mag.median(); gdf["key"] = "G"
        res["gaia_points"] = int(len(gdf)); res["gaia_cols"] = list(g.columns)
    except Exception as e:
        res["gaia_ep_error"] = repr(e); res["gaia_cols"] = list(g.columns)

# ---------------- C1: BLS on ZTF (dips: magnitude increases)
def bls_search(t, dm, P0, tag):
    T = t.max() - t.min()
    fmin, fmax = 1 / 1.0, 1 / 0.05
    nf = int((fmax - fmin) * T * a.fgrid)
    f = np.linspace(fmin, fmax, nf)
    bls = BoxLeastSquares(t, -dm)
    durs = np.array([5, 8, 12, 16]) / 1440
    pw = bls.power(1 / f, durs, objective="snr")
    i = int(np.argmax(pw.power))
    Pbest = 1 / f[i]
    # refine around the best peak
    ff = np.linspace(f[i] - 3 / (T * a.fgrid), f[i] + 3 / (T * a.fgrid), 4001)
    pr = bls.power(1 / ff, durs, objective="snr"); j = int(np.argmax(pr.power)); Pref = 1 / ff[j]
    # top 5 distinct peaks
    order = np.argsort(pw.power)[::-1]; peaks = []
    for k in order:
        if all(abs(f[k] - f[q]) > 0.002 for q in peaks):
            peaks.append(k)
        if len(peaks) == 5: break
    out = dict(n=len(t), baseline_d=float(T), n_freq=nf, P_best_d=float(Pref), P_best_min=float(Pref * 1440),
               snr_best=float(pr.power[j]), rel_diff=float((Pref - P0) / P0),
               top5=[(float(1440 / f[k]), float(pw.power[k])) for k in peaks])
    out["pass_0.01pct"] = bool(abs(out["rel_diff"]) < 1e-4)
    # phase-dispersion check: fold at claim and best, binned scatter
    np.save(f"{D}/bls_{a.name}_{tag}.npy", np.vstack([f, pw.power]))
    return out

if len(z) > 30:
    res["C1_ztf"] = bls_search(z.bjd.values, z.dm.values, a.P, "ztf")
if gdf is not None and len(gdf) > 30:
    res["C1_gaia"] = bls_search(gdf.bjd.values, gdf.dm.values, a.P, "gaia")
if gdf is not None and len(z) > 30:
    allp = pd.concat([z[["bjd", "dm", "key"]], gdf[["bjd", "dm", "key"]]])
    res["C1_ztf+gaia"] = bls_search(allp.bjd.values, allp.dm.values, a.P, "both")

# ---------------- C2/C3: ephemeris and depth
def oc_min(t):
    ph = ((t - a.T0) / a.P + 0.5) % 1 - 0.5
    return ph * a.P * 1440, np.round((t - a.T0) / a.P)

frames = [z[["bjd", "dm", "band"]]] + ([gdf[["bjd", "dm", "band"]]] if gdf is not None else [])
A = pd.concat(frames, ignore_index=True)
A["oc"], A["E"] = oc_min(A.bjd.values)
ine = A[A.dm > 0.75].copy()
res["C2"] = dict(n_in_eclipse=int(len(ine)))
if len(ine):
    tmid = A.bjd.min() + (A.bjd.max() - A.bjd.min()) / 2
    e1, e2 = ine[ine.bjd < tmid], ine[ine.bjd >= tmid]
    res["C2"].update(median_oc_min=float(ine.oc.median()), max_abs_oc_min=float(ine.oc.abs().max()),
                     median_oc_first_half=float(e1.oc.median()) if len(e1) else None, n_first=int(len(e1)),
                     median_oc_second_half=float(e2.oc.median()) if len(e2) else None, n_second=int(len(e2)),
                     rms_oc_min=float(np.sqrt(np.mean(ine.oc ** 2))),
                     by_band={b: int((ine.band == b).sum()) for b in ine.band.unique()},
                     points=[(float(r.bjd), r.band, float(r.dm), float(r.oc)) for r in ine.itertuples()])
    ok_a = all(v is not None and abs(v) <= 3 for v in [res["C2"]["median_oc_first_half"], res["C2"]["median_oc_second_half"]])
    ok_b = res["C2"]["max_abs_oc_min"] <= 8.5
    res["C2"]["pass"] = bool(ok_a and ok_b and len(e1) > 0 and len(e2) > 0)
else:
    res["C2"]["pass"] = False
# C3 (amended A1): depth = median of in-eclipse points (dm > 0.75, the I5 definition) minus out-of-eclipse median,
# per band; a lower limit. The +-4 min window version is still reported (it failed on the NN Ser control).
cen = A[A.oc.abs() < 4]
res["C3"] = dict(n_central=int(len(cen)), by_band={})
for b in sorted(A.band.unique()):
    ib = A[(A.band == b) & (A.dm > 0.75) & (A.oc.abs() < 8.5)]; cb = cen[cen.band == b]; ob = A[(A.band == b) & (A.oc.abs() > 15)]
    if len(ib) or len(cb):
        res["C3"]["by_band"][b] = dict(n_in=int(len(ib)), median_depth=float(ib.dm.median() - ob.dm.median()) if len(ib) else None,
                                       max_depth=float(max(ib.dm.max() if len(ib) else -9, cb.dm.max() if len(cb) else -9) - ob.dm.median()),
                                       n_window4=int(len(cb)), window4_median_depth=float(cb.dm.median() - ob.dm.median()) if len(cb) else None,
                                       n_out=int(len(ob)), out_rms=float(ob.dm.std()))
dep = [v["median_depth"] for b, v in res["C3"]["by_band"].items() if b in ("zr", "G") and v["median_depth"] is not None]
res["C3"]["pass"] = bool(len(dep) and max(dep) > 1.5)

# ---------------- C4: power at 25.081 min with eclipses masked
f25 = 1440 / 25.081
def c4(t, y, tag):
    ls = LombScargle(t, y); fgrid = np.linspace(0.5, 80, 400000)
    p = ls.power(fgrid); win = np.abs(fgrid / f25 - 1) < 0.005
    obs = float(p[win].max()); fpk = float(fgrid[win][np.argmax(p[win])])
    sh = []
    for _ in range(300):
        ys = rng.permutation(y); sh.append(LombScargle(t, ys).power(fgrid[win]).max())
    fap = (1 + np.sum(np.array(sh) >= obs)) / 301
    gi = int(np.argmax(p))
    return dict(n=len(t), power_at_25min=obs, f_peak_in_window=fpk, P_peak_min=1440 / fpk, shuffle_FAP=float(fap),
                global_peak_P_min=float(1440 / fgrid[gi]), global_peak_power=float(p[gi]),
                ls_FAP_at_25=float(ls.false_alarm_probability(obs, minimum_frequency=0.5, maximum_frequency=80)))
M = A[A.oc.abs() > 15].copy()
# A2: remove the orbital (reflection/ellipsoidal) signal with a 40-bin phase-median model at P, per band
M["ph"] = ((M.bjd - a.T0) / a.P) % 1
M["bin"] = (M.ph * 40).astype(int)
M["dm"] = M.dm - M.groupby(["band", "bin"]).dm.transform("median")
res["C4"] = {}
zz = M[M.band != "G"]
if len(zz) > 30: res["C4"]["ztf"] = c4(zz.bjd.values, zz.dm.values, "ztf")
gg = M[M.band == "G"]
if len(gg) > 30: res["C4"]["gaia"] = c4(gg.bjd.values, gg.dm.values, "gaia")

# ---------------- figure
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for b, c in [("zg", "g"), ("zr", "r"), ("zi", "k"), ("G", "b")]:
    s = A[A.band == b]
    if len(s):
        ph = ((s.bjd - a.T0) / a.P + 0.5) % 1 - 0.5
        ax[0].plot(ph, s.dm, ".", ms=3, c=c, label=f"{b} ({len(s)})")
        ax[1].plot(s.oc, s.dm, ".", ms=4, c=c)
ax[0].invert_yaxis(); ax[1].invert_yaxis(); ax[1].set_xlim(-30, 30)
ax[0].set_xlabel("phase (claimed ephemeris)"); ax[1].set_xlabel("O-C (min)"); ax[0].set_ylabel("dm (mag)")
ax[0].legend(fontsize=7); fig.suptitle(f"{a.name}: P={a.P*1440:.5f} min")
fig.tight_layout(); fig.savefig(f"{OUT}/C_{a.name}_fold.png", dpi=110)
for k in list(res.get("C2", {}).keys()):
    pass
json.dump(res, open(f"{OUT}/C_{a.name}.json", "w"), indent=1, default=str)
short = {k: v for k, v in res.items() if k not in ("gaia_cols",)}
if "C2" in short and "points" in short["C2"]:
    short["C2"] = {k: v for k, v in short["C2"].items() if k != "points"}
print(json.dumps(short, indent=1, default=str))
