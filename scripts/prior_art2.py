"""Prior-art retry: SIMBAD (Harvard mirror, sim-coo ASCII) + VizieR named catalogues + all-VizieR sweep, with retries.
E is also searched at its J2000 position (pm 843.8 mas/yr)."""
import sys, os, json, time, requests
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from astroquery.vizier import Vizier
import astropy.units as u
from astropy.coordinates import SkyCoord
V = Vizier(columns=["**"], row_limit=50, timeout=180); V.VIZIER_SERVER = "vizier.cfa.harvard.edu"
dt = 2000.0 - 2017.5
T = {"B": [(110.921898, -36.682117)], "C": [(166.677924, -4.170419)],
     "E": [(175.668889, 20.337766), (175.668889 + 183.768e-3 * dt / 3600 / np.cos(np.deg2rad(20.3378)), 20.337766 - 823.44e-3 * dt / 3600)]}
named = {"VSX": "B/vsx/vsx", "GaiaDR3_vari_summary": "I/358/vclassre", "GaiaDR3_vari_EB": "I/358/veb",
         "Chen2020_ZTF_periodic": "J/ApJS/249/18", "TESS_EB_Prsa2022": "J/ApJS/258/16", "GentileFusillo2021_WD": "J/MNRAS/508/3877",
         "ASASSN_vars": "II/366", "ATLAS_vars_Heinze2018": "J/AJ/156/241", "Rebassa_WDMS": "J/MNRAS/458/3808"}
def retry(fn, n=4):
    for k in range(n):
        try: return fn()
        except Exception as e:
            err = repr(e)[:200]; time.sleep(20 * (k + 1))
    return "error " + err
out = {}
for k, poss in T.items():
    o = {}
    for ip, (ra, dec) in enumerate(poss):
        c = SkyCoord(ra * u.deg, dec * u.deg); tag = "" if ip == 0 else "_J2000pos"
        def simbad():
            r = requests.get("https://simbad.harvard.edu/simbad/sim-coo", params={"Coord": f"{ra} {dec}", "Radius": 5, "Radius.unit": "arcsec",
                             "output.format": "ASCII"}, timeout=120, headers=UA)
            r.raise_for_status(); return r.text[:3000]
        o["SIMBAD" + tag] = retry(simbad)
        for lab, cat in named.items():
            o[lab + tag] = retry(lambda: [{kk: str(vv) for kk, vv in dict(row).items()} for t in V.query_region(c, radius=5 * u.arcsec, catalog=cat) for row in t][:5])
        o["all_vizier_tables" + tag] = retry(lambda: sorted({t.meta.get("name", "?") + " | " + str(t.meta.get("description", ""))[:90] for t in V.query_region(c, radius=5 * u.arcsec)}))
    out[k] = o
json.dump(out, open(f"{OUT}/prior_art2.json", "w"), indent=1, default=str)
for k, o in out.items():
    print("=====", k)
    for lab, v in o.items():
        print(f"  {lab}: {json.dumps(v, default=str)[:900]}")
