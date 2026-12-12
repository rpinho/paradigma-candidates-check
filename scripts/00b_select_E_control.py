import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
q = """SELECT source_id, ra, dec, b, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe
 FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(175.67,20.34,15))
 AND phot_g_mean_mag BETWEEN 19.5 AND 20.7 AND pm > 500 AND parallax > 7 AND parallax_over_error > 6"""
e = esa_tap(q, "ctrl_E_region")
e["MG"] = e.phot_g_mean_mag + 5 * np.log10(e.parallax / 100)
e = e[e.MG > 14.8]
ids = ",".join(e.source_id.astype(str))
d3 = esa_tap(f"SELECT source_id, parallax AS dr3_plx, parallax_error AS dr3_plx_err, pmra AS dr3_pmra, pmdec AS dr3_pmdec FROM gaiadr3.gaia_source WHERE source_id IN ({ids})", "ctrl_E_region_dr3")
e = e.merge(d3, on="source_id", how="left")
print(e.sort_values("phot_g_mean_mag", ascending=False).to_string())
