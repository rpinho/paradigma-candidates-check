"""Pick controls from catalogues only (no light curves of targets)."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
from astroquery.vizier import Vizier
import astropy.units as u
from astropy.coordinates import SkyCoord
V = Vizier(columns=["**"], row_limit=-1); V.VIZIER_SERVER = "vizier.cfa.harvard.edu"
# B control: VSX ellipsoidal variables within 8 deg of B, V 10-15
cB = SkyCoord(110.921898, -36.682117, unit="deg")
t = V.query_region(cB, radius=8 * u.deg, catalog="B/vsx/vsx")[0].to_pandas()
ell = t[t.Type.astype(str).str.strip().isin(["ELL", "ELL:"]) & (t["max"] < 14.5) & (t["max"] > 10)]
ell = ell.assign(sep=SkyCoord(ell.RAJ2000.values, ell.DEJ2000.values, unit="deg").separation(cB).deg)
print(ell[["Name", "RAJ2000", "DEJ2000", "Type", "max", "min", "Period", "sep"]].sort_values("sep").head(20).to_string())
ell.to_csv(f"{D}/ctrl_B_vsx_ell.csv", index=False)

# B constant-star control: DR4 neighbours of B with similar G, 2-6 arcmin away, no variability flag
q = """SELECT source_id, ra, dec, phot_g_mean_mag, phot_rp_mean_mag, phot_variable_flag, ruwe,
 DISTANCE(POINT(110.921898,-36.682117),POINT(ra,dec))*60 AS sep_arcmin
 FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(110.921898,-36.682117,0.1))
 AND phot_g_mean_mag BETWEEN 12.75 AND 13.75"""
nb = esa_tap(q, "ctrl_B_field")
print(nb.sort_values("sep_arcmin").to_string())
# E control: faint, fast, Gaia-DR3-parallax white dwarfs
q = """SELECT TOP 40 g.source_id, g.ra, g.dec, g.b, g.parallax, g.parallax_error, g.pmra, g.pmdec, g.phot_g_mean_mag, g.bp_rp, g.ruwe,
 d3.parallax AS dr3_plx, d3.parallax_error AS dr3_plx_err, d3.pmra AS dr3_pmra, d3.pmdec AS dr3_pmdec
 FROM gaiadr4.gaia_source AS g JOIN gaiadr3.gaia_source AS d3 ON d3.source_id = g.source_id
 WHERE g.phot_g_mean_mag BETWEEN 19.8 AND 20.6 AND SQRT(g.pmra*g.pmra+g.pmdec*g.pmdec) > 600
 AND g.parallax BETWEEN 8 AND 20 AND g.parallax_over_error > 8 AND g.dec BETWEEN -25 AND 60 AND ABS(g.b) > 30
 AND d3.parallax_over_error > 5 AND g.phot_g_mean_mag + 5*LOG10(g.parallax/100) > 14.8
 ORDER BY g.parallax_over_error DESC"""
e = esa_tap(q, "ctrl_E_candidates")
print(e.to_string())
