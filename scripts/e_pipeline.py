"""Candidate-E battery (E1-E3) per CRITERIA_FROZEN.md + AMENDMENTS I6/I7. Same code for controls and target.
usage: python -I e_pipeline.py NAME GAIA_SID [--claim_pm X --claim_plx Y --claim_plx_err Z]"""
import sys, os, json, argparse, io
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import numpy as np, pandas as pd, requests
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("sid", type=int)
ap.add_argument("--claim_pm", type=float); ap.add_argument("--claim_plx", type=float); ap.add_argument("--claim_plx_err", type=float)
ap.add_argument("--radius", type=float, default=30.0)
a = ap.parse_args()
rng = np.random.default_rng(20261212)
res = dict(name=a.name, sid=a.sid)
MAS = 3.6e6

# ---------------- Gaia DR4 / DR3 catalogue rows
g = esa_tap(f"""SELECT source_id, ra, dec, ref_epoch, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, pm,
 ruwe, phot_g_mean_mag, bp_rp, astrometric_n_good_obs_al, visibility_periods_used, astrometric_excess_noise
 FROM gaiadr4.gaia_source WHERE source_id = {a.sid}""", f"E_{a.name}_dr4")
g3 = esa_tap(f"SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec FROM gaiadr3.gaia_source WHERE source_id = {a.sid}", f"E_{a.name}_dr3")
r = g.iloc[0]
res["dr4"] = {k: (None if pd.isna(v) else float(v)) for k, v in r.items() if k != "source_id"}
res["dr3"] = {k: (None if pd.isna(v) else float(v)) for k, v in g3.iloc[0].items() if k != "source_id"} if len(g3) else None
ra0, dec0 = float(r.ra), float(r.dec)
cosd = np.cos(np.deg2rad(dec0))

# ---------------- ground-based detections (no Gaia proper motion used)
def ps1():
    p = f"{D}/E/{a.name}_ps1.csv"; os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        url = (f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra={ra0}&dec={dec0}&radius={a.radius/3600}"
               "&columns=%5BobjID,detectID,obsTime,ra,dec,psfFlux,psfFluxErr,filterID,psfQfPerfect%5D&pagesize=50000")
        rr = requests.get(url, timeout=300, headers=UA); rr.raise_for_status(); open(p, "wb").write(rr.content)
    t = pd.read_csv(p)
    t = t[(t.psfFlux > 0) & (t.psfFluxErr > 0)]
    snr = t.psfFlux / t.psfFluxErr
    t = t[snr > 5]
    return pd.DataFrame(dict(mjd=t.obsTime, ra=t.ra, dec=t.dec, sig=np.maximum(0.05, 1.0 / (snr[snr > 5])), survey="PS1",
                             night=np.floor(t.obsTime - 0.3).astype(int)))
def sdss():
    p = f"{D}/E/{a.name}_sdss.csv"
    if not os.path.exists(p):
        cmd = (f"SELECT p.objID, p.ra, p.dec, p.raErr, p.decErr, p.mjd, p.psfMag_r, p.psfMagErr_r, p.mode FROM PhotoObjAll p "
               f"JOIN dbo.fGetNearbyObjEq({ra0},{dec0},{a.radius/60}) n ON n.objID=p.objID")
        rr = requests.get("https://skyserver.sdss.org/dr16/SkyServerWS/SearchTools/SqlSearch", params=dict(cmd=cmd, format="csv"), timeout=300, headers=UA)
        rr.raise_for_status(); open(p, "w").write(rr.text.split("\n", 1)[1])
    t = pd.read_csv(p)
    t = t[(t.psfMagErr_r > 0) & (t.psfMagErr_r < 0.25)]
    sig = np.maximum(0.05, np.hypot(t.raErr.clip(0, 5), t.decErr.clip(0, 5)) / np.sqrt(2))
    return pd.DataFrame(dict(mjd=t.mjd.astype(float) + 0.5, ra=t.ra, dec=t.dec, sig=sig, survey="SDSS", night=t.mjd.astype(int)))
def nsc():
    p = f"{D}/E/{a.name}_nsc.csv"
    if not os.path.exists(p) or os.path.getsize(p) < 50:
        q = (f"SELECT mjd, ra, dec, raerr, decerr, filter, mag_auto FROM nsc_dr2.meas WHERE q3c_radial_query(ra,dec,{ra0},{dec0},{a.radius/3600})")
        rr = requests.get("https://datalab.noirlab.edu/tap/sync", params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), timeout=300, headers=UA)
        if rr.status_code != 200 or rr.text.startswith("<?xml"):
            raise RuntimeError("NSC TAP unavailable: " + rr.text[:200])
        open(p, "w").write(rr.text)
    t = pd.read_csv(p)
    sig = np.maximum(0.03, np.hypot(t.raerr, t.decerr) / np.sqrt(2))
    return pd.DataFrame(dict(mjd=t.mjd, ra=t.ra, dec=t.dec, sig=sig, survey="NSC", night=np.floor(t.mjd - 0.3).astype(int)))
parts = []
for fn in (ps1, sdss, nsc):
    try:
        parts.append(fn())
    except Exception as e:
        res.setdefault("source_errors", {})[fn.__name__] = repr(e)[:300]
det = pd.concat(parts, ignore_index=True)
det["yr"] = 2000.0 + (det.mjd - 51544.5) / 365.25
det["x"] = (det.ra - ra0) * cosd * 3600; det["y"] = (det.dec - dec0) * 3600   # arcsec, tangent approx
res["n_detections"] = {s: int((det.survey == s).sum()) for s in det.survey.unique()}

# blind straight-track search: RANSAC over detection pairs >= 1 yr apart; moving tracks only (|v| 0.1-5 "/yr)
TOL = 0.4
best = None
idx = np.arange(len(det)); t = det.yr.values; x = det.x.values; y = det.y.values
for _ in range(60000):
    i, j = rng.choice(idx, 2, replace=False)
    dt = t[j] - t[i]
    if abs(dt) < 1.0: continue
    vx, vy = (x[j] - x[i]) / dt, (y[j] - y[i]) / dt
    v = np.hypot(vx, vy)
    if not (0.1 < v < 5.0): continue
    rx = x - (x[i] + vx * (t - t[i])); ry = y - (y[i] + vy * (t - t[i]))
    inl = np.hypot(rx, ry) < TOL
    nn = det.night.values[inl]; score = len(np.unique(nn))
    if best is not None and score <= best[0]: continue
    # A5: the track must still be moving after refitting on its own inliers (a slow pair line can otherwise
    # lock onto a stationary source detected every night)
    if inl.sum() < 4 or np.ptp(t[inl]) < 1: continue
    vfx = np.polyfit(t[inl], x[inl], 1)[0]; vfy = np.polyfit(t[inl], y[inl], 1)[0]
    if not (0.1 < np.hypot(vfx, vfy) < 5.0): continue
    if best is None or score > best[0]:
        best = (score, inl.copy(), vx, vy)
res["track_nights"] = int(best[0]) if best else 0

def fit(sel, w=True):
    tt = t[sel] - 2015.5
    A = np.column_stack([np.ones(sel.sum()), tt])
    W = 1 / det.sig.values[sel] if w else np.ones(sel.sum())
    bx, *_ = np.linalg.lstsq(A * W[:, None], x[sel] * W, rcond=None)
    by, *_ = np.linalg.lstsq(A * W[:, None], y[sel] * W, rcond=None)
    return bx, by

sel = best[1].copy()
for it in range(5):   # iterative 3-sigma clipping (normalised residuals) among track points within 1"
    bx, by = fit(sel)
    rx = x - (bx[0] + bx[1] * (t - 2015.5)); ry = y - (by[0] + by[1] * (t - 2015.5))
    rn = np.hypot(rx, ry) / det.sig.values
    cand = np.hypot(rx, ry) < 1.0
    s_rob = 1.4826 * np.median(rn[sel])
    sel = cand & (rn < 3 * max(s_rob, 1.0))
bx, by = fit(sel)
res["track_moving_check_masyr"] = float(np.hypot(bx[1], by[1]) * 1000)
nights = np.unique(det.night.values[sel])
boots = []
for _ in range(2000):
    pick = rng.choice(nights, len(nights), replace=True)
    m = np.concatenate([np.where(sel & (det.night.values == n))[0] for n in pick])
    mm = np.zeros(len(det), bool); 
    tt = t[m] - 2015.5; A = np.column_stack([np.ones(len(m)), tt]); W = 1 / det.sig.values[m]
    if np.ptp(tt) < 1: continue
    bbx, *_ = np.linalg.lstsq(A * W[:, None], x[m] * W, rcond=None); bby, *_ = np.linalg.lstsq(A * W[:, None], y[m] * W, rcond=None)
    boots.append((bbx[1], bby[1]))
boots = np.array(boots) * 1000
pmra, pmdec = bx[1] * 1000, by[1] * 1000
pm = np.hypot(pmra, pmdec); pm_b = np.hypot(boots[:, 0], boots[:, 1])
e_pm = float(np.std(pm_b))
span = float(t[sel].max() - t[sel].min())
res["E1"] = dict(pmra=pmra, pmdec=pmdec, pm=pm, e_pmra=float(np.std(boots[:, 0])), e_pmdec=float(np.std(boots[:, 1])), e_pm=e_pm,
                 n_used=int(sel.sum()), n_nights=int(len(nights)), span_yr=span, epoch_min=float(t[sel].min()), epoch_max=float(t[sel].max()),
                 by_survey={s: int((sel & (det.survey.values == s)).sum()) for s in det.survey.unique()})
# per-survey-subset fits (diagnostic)
for lab, m in [("pre2015.5", sel & (t < 2015.5)), ("no_NSC", sel & (det.survey.values != "NSC"))]:
    if m.sum() > 4 and np.ptp(t[m]) > 2:
        fx, fy = fit(m); res["E1"][f"pm_{lab}"] = (fx[1] * 1000, fy[1] * 1000, float(np.hypot(fx[1], fy[1]) * 1000), float(np.ptp(t[m])))
gpm = float(r.pm) if not pd.isna(r.pm) else float(np.hypot(r.pmra, r.pmdec))
gpm_e = float(np.hypot(r.pmra * r.pmra_error, r.pmdec * r.pmdec_error) / gpm)
ref_pm = a.claim_pm if a.claim_pm else gpm
res["E1"].update(gaia_pm=gpm, gaia_pm_err=gpm_e, ref_pm=ref_pm, z=float((pm - ref_pm) / np.hypot(e_pm, gpm_e)),
                 frac=float(pm / ref_pm))
res["E1"]["pass"] = bool(abs(res["E1"]["z"]) < 3 and span >= 10)

# ---------------- E2: parallax (catalogue + refit from epoch astrometry when the DataLink service delivers)
res["E2"] = dict(cat_plx=float(r.parallax), cat_plx_err=float(r.parallax_error))
refit = None
try:
    ep = datalink(a.sid, "EPOCH_ASTROMETRY", "astro")
    if ep is not None and len(ep):
        sys.path.insert(0, os.environ.get("DR4_BATTERY_DIR", "."))  # battery.py from doi:10.5281/zenodo.25108959 (not used in this run: DataLink was down)
        import battery
        battery.C = f"{D}/epoch"
        d = battery.load_transits(a.sid)
        X5 = battery.design5(d, (2017.5 - 2010.0) * 365.25)
        Wv = 1 / d["sig"]
        b, *_ = np.linalg.lstsq(X5 * Wv[:, None], d["w"] * Wv, rcond=None)
        cov = np.linalg.inv((X5 * Wv[:, None]).T @ (X5 * Wv[:, None]))
        rr_ = d["w"] - X5 @ b; chi2r = float(np.sum((rr_ * Wv) ** 2) / (len(rr_) - 5))
        bs = []
        vis = d["visit"]; uv = np.unique(vis)
        for _ in range(1000):
            pk = rng.choice(uv, len(uv)); m = np.concatenate([np.where(vis == u)[0] for u in pk])
            bb, *_ = np.linalg.lstsq(X5[m] * Wv[m, None], d["w"][m] * Wv[m], rcond=None); bs.append(bb[2])
        refit = dict(n_transits=int(len(d["t"])), plx=float(b[2]), plx_err_formal=float(np.sqrt(cov[2, 2] * max(chi2r, 1))),
                     plx_err_boot=float(np.std(bs)), pmra=float(b[3]), pmdec=float(b[4]), chi2r=chi2r)
    else:
        res["E2"]["refit_error"] = "DataLink EPOCH_ASTROMETRY returned no data"
except Exception as e:
    res["E2"]["refit_error"] = repr(e)[:300]
res["E2"]["refit"] = refit
if a.claim_plx:
    ce = a.claim_plx_err
    res["E2"]["z_cat_vs_claim"] = float((r.parallax - a.claim_plx) / np.hypot(ce, r.parallax_error))
    ok = abs(res["E2"]["z_cat_vs_claim"]) < 3 and r.parallax < 20
    if refit:
        res["E2"]["z_refit_vs_claim"] = float((refit["plx"] - a.claim_plx) / np.hypot(ce, max(refit["plx_err_formal"], refit["plx_err_boot"])))
        ok = ok and abs(res["E2"]["z_refit_vs_claim"]) < 3 and refit["plx"] < 20
    res["E2"]["pass"] = bool(ok)
if res["dr3"] and res["dr3"]["parallax"] is not None:
    res["E2"]["z_dr4_vs_dr3"] = float((r.parallax - res["dr3"]["parallax"]) / np.hypot(r.parallax_error, res["dr3"]["parallax_error"]))

# ---------------- E3: v_tan Monte Carlo (I7)
errs = [float(r.parallax_error)] + ([a.claim_plx_err] if a.claim_plx_err else []) + ([max(refit["plx_err_formal"], refit["plx_err_boot"])] if refit else [])
pe = max(errs)
N = 100000
plx_s = rng.normal(float(r.parallax), pe, N); pm_s = rng.normal(pm, e_pm, N)
good = plx_s > 0
v = 4.74047 * pm_s[good] / plx_s[good]
q = np.percentile(v, [16, 50, 84])
res["E3"] = dict(plx_used=float(r.parallax), plx_err_used=pe, pm_used=pm, v16=float(q[0]), v50=float(q[1]), v84=float(q[2]),
                 v_point=float(4.74047 * pm / r.parallax), frac_nonpos_plx=float(1 - good.mean()))
res["E3"]["pass"] = bool(q[0] > 200)

# ---------------- figure
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for s, c in [("SDSS", "g"), ("PS1", "b"), ("NSC", "orange")]:
    m = det.survey.values == s
    ax[0].plot(t[m], x[m], ".", c=c, alpha=.25, ms=3); ax[1].plot(t[m], y[m], ".", c=c, alpha=.25, ms=3)
    m2 = m & sel
    ax[0].plot(t[m2], x[m2], "o", c=c, ms=4, label=s); ax[1].plot(t[m2], y[m2], "o", c=c, ms=4)
tt = np.linspace(t[sel].min(), t[sel].max(), 10)
ax[0].plot(tt, bx[0] + bx[1] * (tt - 2015.5), "k-"); ax[1].plot(tt, by[0] + by[1] * (tt - 2015.5), "k-")
ax[0].plot(tt, (r.pmra / 1000) * (tt - r.ref_epoch), "r--", lw=1, label="Gaia DR4 pm (not fitted)")
ax[1].plot(tt, (r.pmdec / 1000) * (tt - r.ref_epoch), "r--", lw=1)
ax[0].set_ylabel('dRA* (")'); ax[1].set_ylabel('dDec (")'); ax[0].legend(fontsize=7)
ax[0].set_ylim(-15, 15); ax[1].set_ylim(-15, 15)
fig.suptitle(f"{a.name}: ground pm {pm:.1f}+-{e_pm:.1f} mas/yr (Gaia {gpm:.1f})"); fig.tight_layout()
fig.savefig(f"{OUT}/E_{a.name}_track.png", dpi=110)
json.dump(res, open(f"{OUT}/E_{a.name}.json", "w"), indent=1, default=float)
print(json.dumps({k: res[k] for k in res if k not in ("dr4", "dr3")}, indent=1, default=float))
