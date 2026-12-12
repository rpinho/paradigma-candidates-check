"""Prior-art search within 5 arcsec for B, C, E (criteria 'Prior art'). Catalogue queries only."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from astroquery.vizier import Vizier
from astroquery.simbad import Simbad
import astropy.units as u
from astropy.coordinates import SkyCoord
V = Vizier(columns=["**"], row_limit=50); V.VIZIER_SERVER = "vizier.cfa.harvard.edu"
T = {"B": ("5589555964705650048", 110.921898, -36.682117), "C": ("3788606324138190848", 166.677924, -4.170419),
     "E": ("3976098620318789888", 175.668889, 20.337766)}
named = {"VSX": "B/vsx/vsx", "GaiaDR3_vari_summary": "I/358/vclassre", "GaiaDR3_vari_EB": "I/358/veb",
         "Chen2020_ZTF_periodic": "J/ApJS/249/18", "TESS_EB_Prsa2022": "J/ApJS/258/16", "GentileFusillo2021_WD": "J/MNRAS/508/3877",
         "ASASSN_vars": "II/366", "ATLAS_vars_Heinze2018": "J/AJ/156/241", "Rebassa_WDMS": "J/MNRAS/458/3808"}
out = {}
for k, (sid, ra, dec) in T.items():
    c = SkyCoord(ra * u.deg, dec * u.deg); o = {}
    # E has 0.84"/yr: widen to 5" + motion over 2000-2017 (~15") only for the all-VizieR sweep note
    for lab, cat in named.items():
        try:
            r = V.query_region(c, radius=5 * u.arcsec, catalog=cat)
            o[lab] = [{kk: str(vv) for kk, vv in dict(row).items()} for t in r for row in t][:5]
        except Exception as e:
            o[lab] = f"error {e!r}"[:200]
    try:
        r = V.query_region(c, radius=5 * u.arcsec)
        o["all_vizier_tables"] = sorted({t.meta.get("name", "?") + " | " + str(t.meta.get("description", ""))[:80] for t in r})
    except Exception as e:
        o["all_vizier_tables"] = f"error {e!r}"[:200]
    try:
        s = Simbad(); s.add_votable_fields("otype", "ids")
        r = s.query_region(c, radius=5 * u.arcsec)
        o["SIMBAD"] = [] if r is None else [{kk: str(vv) for kk, vv in dict(row).items()} for row in r]
    except Exception as e:
        o["SIMBAD"] = f"error {e!r}"[:200]
    for tab in ["vari_summary", "vari_rotation_modulation", "vari_eclipsing_binary", "vari_short_timescale", "vari_compact_companion",
                "vari_classifier_result", "nss_two_body_orbit"]:
        try:
            t = esa_tap(f"SELECT * FROM gaiadr4.{tab} WHERE source_id = {sid}", f"prior/{k}_{tab}")
            o["GaiaDR4_" + tab] = t.dropna(axis=1, how="all").to_dict("records")
        except Exception as e:
            o["GaiaDR4_" + tab] = f"error {e!r}"[:200]
    out[k] = o
os.makedirs(f"{D}/prior", exist_ok=True)
json.dump(out, open(f"{OUT}/prior_art.json", "w"), indent=1, default=str)
for k, o in out.items():
    print("=====", k)
    for lab, v in o.items():
        s = json.dumps(v, default=str)
        print(f"  {lab}: {s[:700]}")
