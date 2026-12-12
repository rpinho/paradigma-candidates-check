"""B1 on the SPOC/QLP/TESS-SPOC light-curve products for B (separate step, socket timeout)."""
import socket; socket.setdefaulttimeout(120)
import sys, os, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import lightkurve as lk
from astropy.timeseries import LombScargle
from astropy.coordinates import SkyCoord
import astropy.units as u
c = SkyCoord(110.921898 * u.deg, -36.682117 * u.deg)
sr = lk.search_lightcurve(c, radius=5)
prods = [f"{m}|{a}|{e}" for m, a, e in zip(sr.mission, sr.author, sr.exptime)]
print(prods)
res = dict(products=prods, per_product=[])
fgrid = np.linspace(1 / 5, 1 / 0.083, 400000)
T, Y = [], []
for i in range(len(sr)):
    if str(sr.author[i]) not in ("SPOC", "QLP", "TESS-SPOC"): continue
    try:
        lc = sr[i].download(download_dir=f"{D}/tess_lc").remove_nans().normalize()
        t = lc.time.value; y = lc.flux.value - 1
        seg = np.concatenate([[0], np.cumsum(np.diff(t) > 0.5)])
        for s in np.unique(seg):
            m = seg == s
            if m.sum() > 20: y[m] -= np.polyval(np.polyfit(t[m] - t[m].mean(), y[m], 3), t[m] - t[m].mean())
        p = LombScargle(t, y).power(fgrid[::5]); j = int(np.argmax(p))
        res["per_product"].append((prods[i], float(1 / fgrid[::5][j]), float(p[j])))
        T.append(t); Y.append(y)
    except Exception as e:
        res["per_product"].append((prods[i], "error " + repr(e)[:100]))
if T:
    T = np.concatenate(T); Y = np.concatenate(Y)
    p = LombScargle(T, Y).power(fgrid); j = int(np.argmax(p))
    res["combined"] = dict(P_best=float(1 / fgrid[j]), power=float(p[j]), rel_diff_claim=float(1 / fgrid[j] / 0.78047 - 1))
json.dump(res, open(f"{OUT}/B_target_lcproducts.json", "w"), indent=1)
print(json.dumps(res, indent=1))
