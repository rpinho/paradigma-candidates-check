"""Candidate-B battery (B1-B4) per CRITERIA_FROZEN.md + AMENDMENTS I1-I4. Same code for controls and target.
usage: python -I b_pipeline.py NAME RA DEC --pclaim P_PHOT [--porb P] [--tref BJD] [--size 11]"""
import sys, os, json, argparse, glob, warnings
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import lightkurve as lk
from astropy.coordinates import SkyCoord
import astropy.units as u
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from scipy.optimize import least_squares
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
ap.add_argument("--pclaim", type=float, required=True); ap.add_argument("--porb", type=float); ap.add_argument("--tref", type=float)
ap.add_argument("--pephem", type=float, help="R1: frozen ephemeris half-period for B3 (separate from the B2 fold)")
ap.add_argument("--size", type=int, default=11); ap.add_argument("--no_lc", action="store_true")
a = ap.parse_args()
if a.tref is not None and a.pephem is None:
    ap.error('--tref requires --pephem (R2: B3 must use the frozen ephemeris period; no silent fallback)')
res = dict(name=a.name, ra=a.ra, dec=a.dec, pclaim=a.pclaim, porb=a.porb, tref=a.tref)
c = SkyCoord(a.ra * u.deg, a.dec * u.deg)
CD = f"{D}/tess/{a.name}"; os.makedirs(CD, exist_ok=True)

# ---------------- cutouts
files = sorted(glob.glob(f"{CD}/**/*.fits", recursive=True))
if not files:
    sr = lk.search_tesscut(c)
    res["tesscut_sectors_available"] = [str(m) for m in sr.mission]
    for i in range(len(sr)):
        for k in range(3):
            try:
                sr[i].download(cutout_size=a.size, download_dir=CD); break
            except Exception as e:
                print("dl err", sr.mission[i], e)
    files = sorted(glob.glob(f"{CD}/**/*.fits", recursive=True))
res["n_cutouts"] = len(files)

def gaussian_fit(img, x0, y0):
    ny, nx = img.shape; Y, X = np.mgrid[:ny, :nx]
    def f(p):
        A, xc, yc, s, b = p
        return (A * np.exp(-((X - xc) ** 2 + (Y - yc) ** 2) / (2 * s * s)) + b - img).ravel()
    A0 = img[int(round(y0)), int(round(x0))]
    r = least_squares(f, [A0, x0, y0, 0.9, 0], bounds=([-np.inf, x0 - 3, y0 - 3, 0.4, -np.inf], [np.inf, x0 + 3, y0 + 3, 3, np.inf]))
    J = r.jac; cov = np.linalg.pinv(J.T @ J) * np.sum(r.fun ** 2) / max(1, len(r.fun) - 5)
    return r.x, np.sqrt(np.diag(cov))

def detrend(t, f):
    seg = np.concatenate([[0], np.cumsum(np.diff(t) > 0.5)])
    out = np.full_like(f, np.nan)
    for s in np.unique(seg):
        m = seg == s
        if m.sum() < 20: continue
        tt = t[m] - t[m].mean()
        cf = np.polyfit(tt, f[m], 3); out[m] = f[m] - np.polyval(cf, tt)
    return out

sectors = []
for fn in files:
    tpf = lk.read(fn)
    sec = int(tpf.sector)
    q = (tpf.quality == 0)
    t = tpf.time.value[q]; fl = tpf.flux.value[q]
    ok = np.all(np.isfinite(fl.reshape(len(t), -1)), axis=1) & np.isfinite(t)
    t, fl = t[ok], fl[ok]
    if len(t) < 100: continue
    w = tpf.wcs
    px, py = w.world_to_pixel(c)
    ix, iy = int(round(float(px))), int(round(float(py)))
    mean = np.nanmedian(fl, axis=0)
    bkgmask = mean < np.nanpercentile(mean, 30)
    bkg = np.nanmedian(fl[:, bkgmask], axis=1)
    fl = fl - bkg[:, None, None]
    ap3 = np.zeros(mean.shape, bool); ap3[max(iy - 1, 0):iy + 2, max(ix - 1, 0):ix + 2] = True
    lc = fl[:, ap3].sum(axis=1)
    # bin to 30 min
    tb = np.floor((t - t[0]) / (30 / 1440)); df = pd.DataFrame(dict(b=tb, t=t, f=lc))
    pix = fl.reshape(len(t), -1)
    pdf = pd.DataFrame(pix); pdf["b"] = tb
    gb = df.groupby("b").agg(t=("t", "mean"), f=("f", "mean"), n=("f", "size"))
    pb = pdf.groupby("b").mean().values
    keep = gb.n.values >= 1
    tt, ff, pb = gb.t.values[keep], gb.f.values[keep], pb[keep]
    norm = np.nanmedian(ff)
    y = detrend(tt, ff / norm)
    m = np.isfinite(y)
    for _ in range(3):
        s = 1.4826 * np.nanmedian(np.abs(y[m] - np.nanmedian(y[m]))); m &= np.abs(y - np.nanmedian(y[m])) < 5 * s
    sectors.append(dict(sector=sec, t=tt[m], y=y[m], pix=pb[m], shape=mean.shape, ix=ix, iy=iy, px=float(px), py=float(py),
                        mean=mean, wcs=w, norm=norm, exptime_bin=30))
    print("sector", sec, len(tt), m.sum(), flush=True)
res["sectors"] = [s["sector"] for s in sectors]

# ---------------- B1 periodogram (0.083-5 d)
T = np.concatenate([s["t"] for s in sectors]); Y = np.concatenate([s["y"] for s in sectors])
fgrid = np.linspace(1 / 5, 1 / 0.083, 400000)
ls = LombScargle(T, Y); P = ls.power(fgrid)
i = int(np.argmax(P)); fb = fgrid[i]
ff = np.linspace(fb - 2e-4, fb + 2e-4, 4001); pf = LombScargle(T, Y).power(ff); fb = ff[np.argmax(pf)]
Pbest = 1 / fb
res["B1"] = dict(P_best=Pbest, power=float(pf.max()), n_points=int(len(T)), baseline_d=float(np.ptp(T)),
                 rel_diff_claim=float(Pbest / a.pclaim - 1), rel_diff_2x=float(Pbest / (2 * a.pclaim) - 1))
res["B1"]["pass"] = bool(min(abs(res["B1"]["rel_diff_claim"]), abs(res["B1"]["rel_diff_2x"])) < 1e-3)
per = []
for s in sectors:
    p = LombScargle(s["t"], s["y"]).power(fgrid[::20]); j = int(np.argmax(p)); per.append((s["sector"], float(1 / fgrid[::20][j]), float(p[j])))
res["B1"]["per_sector_peak"] = per
np.save(f"{D}/ls_{a.name}.npy", np.vstack([fgrid[::10], P[::10]]))

# ---------------- B2 shape at P_orb (fixed claim value if given, else 2x best)
Porb = a.porb if a.porb else 2 * Pbest
tref = (a.tref - 2457000) if a.tref else T.min()
th = 2 * np.pi * (T - tref) / Porb
X = np.column_stack([np.ones_like(T), np.cos(th), np.sin(th), np.cos(2 * th), np.sin(2 * th), np.cos(3 * th), np.sin(3 * th)])
b, *_ = np.linalg.lstsq(X, Y, rcond=None); rr = Y - X @ b
cov = np.linalg.inv(X.T @ X) * np.var(rr)
e = np.sqrt(np.diag(cov))
# rotate so that phase 0 = minimum of the 2nd harmonic
d2 = np.arctan2(b[4], b[3]); th_min = d2 / 2 + np.pi / 2
# 1st harmonic projected onto cos(theta - th_min): >0 means brighter at that minimum
c1 = b[1] * np.cos(th_min) + b[2] * np.sin(th_min); s1 = -b[1] * np.sin(th_min) + b[2] * np.cos(th_min)
e1 = np.hypot(e[1], e[2]) / np.sqrt(2)
A2 = float(np.hypot(b[3], b[4]))
res["B2"] = dict(Porb_used=Porb, A2_semi_aperture=A2, A2_err=float(np.hypot(e[3], e[4]) / np.sqrt(2)),
                 cos1_at_min=float(c1), sin1=float(s1), e_harm1=float(e1), A3=float(np.hypot(b[5], b[6])),
                 minima_unequal_sigma=float(abs(c1) / e1), maxima_unequal_sigma=float(abs(s1) / e1))
# dilution from Gaia DR4 neighbours (RP flux, round Gaussian PRF sigma 0.8 px) summed over the 3x3 aperture, mean over sectors
try:
    nb = esa_tap(f"""SELECT source_id, ra, dec, phot_g_mean_mag, phot_rp_mean_mag, phot_rp_mean_flux,
      DISTANCE(POINT({a.ra},{a.dec}),POINT(ra,dec))*3600 AS sep FROM gaiadr4.gaia_source
      WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({a.ra},{a.dec},0.05)) AND phot_rp_mean_mag < 19""", f"B_{a.name}_gaia_nb")
    fr = []
    from scipy.special import erf
    def pixfrac(dx, dy, s=0.8):
        g = lambda d: 0.5 * (erf((d + 0.5) / (np.sqrt(2) * s)) - erf((d - 0.5) / (np.sqrt(2) * s)))
        return g(dx) * g(dy)
    for s_ in sectors:
        w = s_["wcs"]; tot = 0; tgt = 0
        for r_ in nb.itertuples():
            x_, y_ = w.world_to_pixel(SkyCoord(r_.ra * u.deg, r_.dec * u.deg))
            fl_ = sum(pixfrac(s_["ix"] + i - float(x_), s_["iy"] + j - float(y_)) for i in (-1, 0, 1) for j in (-1, 0, 1)) * r_.phot_rp_mean_flux
            tot += fl_
            if r_.sep < 1.0: tgt += fl_
        fr.append(tgt / tot if tot > 0 else np.nan)
    fr = float(np.nanmean(fr))
    res["B2"]["flux_fraction"] = fr
    res["B2"]["A2_semi_intrinsic"] = A2 / fr
except Exception as ex:
    res["B2"]["dilution_error"] = repr(ex)[:200]
res["B2"]["peak_to_peak_aperture"] = float(np.ptp(X[:2000] @ b) if len(X) else np.nan)
amp = res["B2"].get("A2_semi_intrinsic", A2)
res["B2"]["pass"] = bool(res["B2"]["minima_unequal_sigma"] > 3 and (res["B2"]["maxima_unequal_sigma"] < 3 or abs(s1) < 0.25 * A2)
                         and 0.003 <= amp <= 0.009)

# ---------------- B3 per-sector minima vs ephemeris
if a.tref:
    P3 = 2 * a.pephem   # R1 fix: B3 clock = frozen ephemeris period (R2: required with --tref)
    res["B3_period_used_half"] = P3 / 2
    rows = []
    for s in sectors:
        th = 2 * np.pi * (s["t"] - tref) / P3
        Xs = np.column_stack([np.ones_like(th), np.cos(th), np.sin(th), np.cos(2 * th), np.sin(2 * th)])
        bs, *_ = np.linalg.lstsq(Xs, s["y"], rcond=None); rs = s["y"] - Xs @ bs
        cs = np.linalg.inv(Xs.T @ Xs) * np.var(rs)
        d2s = np.arctan2(bs[4], bs[3])
        # phase of minimum (in units of P3) modulo 1/2
        phmin = ((d2s / 2 + np.pi / 2) / (2 * np.pi)) % 0.5
        # error on d2 -> on time
        A = np.hypot(bs[3], bs[4]); ed = np.sqrt(cs[3, 3] + cs[4, 4]) / np.sqrt(2) / A
        tmid = s["t"].mean()
        n = np.round((tmid - tref) / (P3 / 2))
        tmin_pred = tref + n * P3 / 2
        tmin_obs = tref + (np.floor((tmid - tref) / P3)) * P3 + phmin * P3
        dtm = ((tmin_obs - tmin_pred + P3 / 4) % (P3 / 2)) - P3 / 4
        rows.append(dict(sector=s["sector"], tmid_btjd=float(tmid), dt_min_d=float(dtm), err_d=float(ed / (4 * np.pi) * P3), A2=float(A)))
    res["B3"] = dict(rows=rows, max_abs_dt=float(max(abs(r["dt_min_d"]) for r in rows)))
    res["B3"]["pass"] = bool(res["B3"]["max_abs_dt"] < 0.05)
    dd = np.array([r_["dt_min_d"] for r_ in rows]); ee = np.array([r_["err_d"] for r_ in rows]); ww = 1 / ee ** 2
    mu = float((dd * ww).sum() / ww.sum())
    res["B3"].update(wmean_d=mu, wmean_se_d=float(1 / np.sqrt(ww.sum())), chi2=float((((dd - mu) / ee) ** 2).sum()), dof=len(dd) - 1)

# ---------------- B4 amplitude-map centroid at the signal frequency (2/Porb)
fsig = 2 / Porb
cent = []
for s in sectors:
    th = 2 * np.pi * fsig * (s["t"] - tref)
    Xs = np.column_stack([np.ones_like(th), np.cos(th), np.sin(th)])
    by, *_ = np.linalg.lstsq(Xs, s["y"], rcond=None); ph = np.arctan2(by[2], by[1])
    pix = s["pix"]
    seg = np.concatenate([[0], np.cumsum(np.diff(s["t"]) > 0.5)])
    amps = np.zeros(pix.shape[1])
    for k in range(pix.shape[1]):
        p = pix[:, k].copy()
        if not np.all(np.isfinite(p)):
            amps[k] = np.nan; continue
        for sg in np.unique(seg):
            m = seg == sg
            if m.sum() < 10: continue
            tt = s["t"][m] - s["t"][m].mean(); p[m] = p[m] - np.polyval(np.polyfit(tt, p[m], 3), tt)
        bk, *_ = np.linalg.lstsq(Xs, p, rcond=None)
        amps[k] = bk[1] * np.cos(ph) + bk[2] * np.sin(ph)   # signed, in phase with the aperture signal
    amap = amps.reshape(s["shape"]); amap = np.where(np.isfinite(amap), amap, 0.0)
    try:
        pfit, perr = gaussian_fit(amap, s["px"], s["py"])
        ra_, de_ = s["wcs"].pixel_to_world_values(pfit[1], pfit[2])
        cent.append(dict(sector=s["sector"], dx_pix=float(pfit[1] - s["px"]), dy_pix=float(pfit[2] - s["py"]), sigma=float(pfit[3]),
                         ra=float(ra_), dec=float(de_), A=float(pfit[0])))
        s["amap"] = amap
    except Exception as ex:
        print("gfit fail", s["sector"], ex)
cd = pd.DataFrame(cent)
cosd = np.cos(np.deg2rad(a.dec))
cd["dra_as"] = (cd.ra - a.ra) * cosd * 3600; cd["dde_as"] = (cd.dec - a.dec) * 3600
mra, mde = cd.dra_as.mean(), cd.dde_as.mean()
era, ede = cd.dra_as.std(ddof=1) / np.sqrt(len(cd)), cd.dde_as.std(ddof=1) / np.sqrt(len(cd))
res["B4"] = dict(per_sector=cent, mean_offset_as=(float(mra), float(mde)), err_as=(float(era), float(ede)),
                 offset_as=float(np.hypot(mra, mde)), z_target=float(np.hypot(mra / era, mde / ede)))
# neighbours within 42" with dTmag < 3 (TIC)
try:
    from astroquery.mast import Catalogs
    tic = Catalogs.query_region(c, radius=42 * u.arcsec, catalog="TIC").to_pandas()
    tic = tic.sort_values("dstArcSec")
    t0 = tic.iloc[0]
    res["B4"]["tic_target"] = dict(ID=str(t0.ID), Tmag=float(t0.Tmag), sep=float(t0.dstArcSec))
    nbs = tic[(tic.dstArcSec > 2) & (tic.Tmag < t0.Tmag + 3)]
    out = []
    for r_ in nbs.itertuples():
        dxa = (r_.ra - a.ra) * cosd * 3600; dya = (r_.dec - a.dec) * 3600
        z = float(np.hypot((mra - dxa) / era, (mde - dya) / ede))
        out.append(dict(TIC=str(r_.ID), Tmag=float(r_.Tmag), sep_as=float(r_.dstArcSec), z_from_centroid=z))
    res["B4"]["neighbours"] = out
    res["B4"]["pass"] = bool(res["B4"]["z_target"] < 3 and all(o["z_from_centroid"] > 3 for o in out))
except Exception as ex:
    res["B4"]["tic_error"] = repr(ex)[:200]

# ---------------- SPOC / QLP / TESS-SPOC light curves, if any
if not a.no_lc:
    try:
        sr = lk.search_lightcurve(c, radius=5)
        res["lc_products"] = [f"{m}|{au}|{e}" for m, au, e in zip(sr.mission, sr.author, sr.exptime)]
        tl, yl = [], []
        for i in range(len(sr)):
            if str(sr.author[i]) not in ("SPOC", "QLP", "TESS-SPOC"): continue
            try:
                lc = sr[i].download(download_dir=f"{D}/tess_lc", quality_bitmask="default").remove_nans().normalize()
                tt = lc.time.value; yy = lc.flux.value - 1
                yy = detrend(tt, yy); m = np.isfinite(yy)
                tl.append(tt[m]); yl.append(yy[m])
            except Exception as ex:
                print("lc err", ex)
        if tl:
            tl = np.concatenate(tl); yl = np.concatenate(yl)
            pl = LombScargle(tl, yl).power(fgrid); j = int(np.argmax(pl))
            res["B1_lcproducts"] = dict(P_best=float(1 / fgrid[j]), power=float(pl[j]), n=int(len(tl)),
                                        rel_diff_claim=float(1 / fgrid[j] / a.pclaim - 1), rel_diff_2x=float(1 / fgrid[j] / (2 * a.pclaim) - 1))
    except Exception as ex:
        res["lc_error"] = repr(ex)[:200]

# ---------------- figures
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
ax[0].plot(1 / fgrid[::10], P[::10], "k-", lw=.5); ax[0].set_xscale("log"); ax[0].axvline(a.pclaim, c="r", ls=":"); ax[0].set_xlabel("P (d)")
ph = ((T - tref) / Porb) % 1
bins = np.linspace(0, 1, 51); idx = np.digitize(ph, bins) - 1
med = [np.median(Y[idx == k]) if np.any(idx == k) else np.nan for k in range(50)]
ax[1].plot(ph, Y * 1e3, ",", c="0.7"); ax[1].plot(bins[:-1] + 0.01, np.array(med) * 1e3, "ko-", ms=3)
ax[1].set_ylim(-12, 12); ax[1].set_xlabel(f"phase at P_orb={Porb:.5f} d"); ax[1].set_ylabel("ppt")
if "amap" in sectors[0]:
    ax[2].imshow(sectors[0]["amap"], origin="lower"); ax[2].plot(sectors[0]["px"], sectors[0]["py"], "r+", ms=12)
    ax[2].set_title(f"amplitude map S{sectors[0]['sector']} (+ = target)")
fig.suptitle(a.name); fig.tight_layout(); fig.savefig(f"{OUT}/B_{a.name}.png", dpi=110)
json.dump(res, open(f"{OUT}/B_{a.name}.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in res.items() if k not in ("tesscut_sectors_available",)}, indent=1, default=float)[:6000])
